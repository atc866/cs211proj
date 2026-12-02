#!/usr/bin/env python3
"""Step 2 - Parse every version .docx into a clause snapshot.

For each version in versions.json, walks the document paragraphs, detects
clause headings (paragraph style 'Heading N' whose text starts with a clause
number, or an Annex heading), collects each clause's own body text (text
between this heading and the next heading of ANY level), and writes

    {db_root}/{spec}/snapshots/{tag}/clauses.jsonl

one record per clause:
    {clause_num, clause_title, level, is_leaf, status, body_chars,
     content_hash, subtree_hash, parent, text}

Notes
-----
* `content_hash` covers the clause's OWN paragraphs only; `subtree_hash`
  additionally folds in all descendants (used to detect section-level moves).
* Tables inside a clause are serialized row-by-row (cell texts joined by
  ' | ') so MAC CE / LCID tables participate in hashing and diffing.
* A clause whose title matches the void pattern gets status='void'.
* Snapshots are skipped if the output already exists (use --force to rebuild).

Usage:  python s02_parse_snapshots.py [--config config.yaml] [--force]
"""
import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph

from speclib import (load_config, db_paths, CLAUSE_NUM_RE, ANNEX_RE,
                     normalize_text, content_hash, clause_sort_key, parent_of,
                     write_jsonl)


def iter_block_items(doc):
    """Yield Paragraph and Table objects in document order."""
    from docx.oxml.ns import qn
    body = doc.element.body
    for child in body.iterchildren():
        if child.tag == qn("w:p"):
            yield Paragraph(child, doc)
        elif child.tag == qn("w:tbl"):
            yield Table(child, doc)


def heading_level(par, prefix: str, max_level: int) -> int | None:
    style = (par.style.name or "") if par.style is not None else ""
    m = re.match(rf"^{re.escape(prefix)}\s*(\d+)$", style)
    if m and 1 <= int(m.group(1)) <= max_level:
        return int(m.group(1))
    return None


def parse_heading_text(text: str):
    """Return (clause_num, title) or None if the text is not a clause heading."""
    text = text.strip()
    m = CLAUSE_NUM_RE.match(text)
    if m:
        return m.group(1), m.group(2).strip()
    m = ANNEX_RE.match(text)
    if m:
        return m.group(1).upper(), (m.group(2).strip() or f"Annex {m.group(1)}")
    return None


def table_text(tbl: Table) -> str:
    rows = []
    for row in tbl.rows:
        cells = [c.text.strip() for c in row.cells]
        rows.append(" | ".join(cells))
    return "\n".join(rows)


def parse_docx(path: Path, cfg: dict) -> list[dict]:
    pcfg = cfg["parsing"]
    void_re = re.compile(pcfg["void_title_pattern"])
    doc = Document(str(path))

    clauses: list[dict] = []
    current: dict | None = None
    body_buf: list[str] = []
    seen_first = False

    def flush():
        nonlocal current, body_buf
        if current is not None:
            text = "\n".join(body_buf)
            current["text"] = normalize_text(text)
            clauses.append(current)
        current, body_buf = None, []

    for block in iter_block_items(doc):
        if isinstance(block, Paragraph):
            lvl = heading_level(block, pcfg["heading_style_prefix"],
                                pcfg["max_heading_level"])
            if lvl is not None:
                parsed = parse_heading_text(block.text)
                if parsed is not None:
                    flush()
                    seen_first = True
                    num, title = parsed
                    current = {
                        "clause_num": num,
                        "clause_title": title,
                        "level": lvl,
                        "status": "void" if void_re.match(title) else "active",
                    }
                    continue
                # IE entry titles are often unnumbered Word headings. They
                # belong to the current numbered clause; flushing here loses
                # the definition and all following paragraphs/tables.
                if current is not None:
                    body_buf.append(block.text)
                continue
            if seen_first or not cfg["parsing"]["skip_before_first_match"]:
                if current is not None:
                    body_buf.append(block.text)
        else:  # Table
            if current is not None:
                body_buf.append(table_text(block))
    flush()

    # Preserve every source heading, even if two headings have the same number.
    # The number is source text, not a unique identifier.
    counts = Counter(c["clause_num"] for c in clauses)
    occurrences = Counter()
    for c in clauses:
        num = c["clause_num"]
        occurrences[num] += 1
        c["number_occurrence"] = occurrences[num]
        c["duplicate_number"] = counts[num] > 1

    # tree post-processing: parent, is_leaf, hashes
    nums = {c["clause_num"] for c in clauses}
    children: dict[str, list[str]] = {}
    for c in clauses:
        p = parent_of(c["clause_num"])
        c["parent"] = p if p in nums else None
        if c["parent"]:
            children.setdefault(c["parent"], []).append(c["clause_num"])

    by_num = defaultdict(list)
    for c in clauses:
        by_num[c["clause_num"]].append(c)
    for c in clauses:
        c["is_leaf"] = c["clause_num"] not in children
        c["body_chars"] = len(c["text"])
        c["content_hash"] = content_hash(c["text"])

    def subtree_hash(c: dict) -> str:
        num = c["clause_num"]
        if c["is_leaf"]:
            return c["content_hash"]
        parts = [c["content_hash"]] + [
            subtree_hash(child) for k in sorted(set(children.get(num, [])),
                                                key=clause_sort_key)
            for child in by_num[k]]
        return content_hash("\n".join(parts))

    for c in clauses:
        c["subtree_hash"] = subtree_hash(c)

    clauses.sort(key=lambda c: clause_sort_key(c["clause_num"]))
    return clauses


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=Path(__file__).parent / "config.yaml")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    cfg = load_config(args.config)
    paths = db_paths(cfg)
    manifest = json.loads(paths["versions"].read_text(encoding="utf-8"))

    n_skipped = 0
    for v in manifest["versions"]:
        out = paths["snapshots"] / v["tag"] / "clauses.jsonl"
        if v.get("source") == "snapshot":
            # s01 --from-snapshots: the snapshot IS the source, there is no
            # .docx to parse. Nothing for this stage to do.
            if not out.is_file():
                print(f"[s02] ERROR: manifest says snapshot source but "
                      f"{out} is missing", file=sys.stderr)
                return 1
            n_skipped += 1
            continue
        if out.exists() and not args.force:
            print(f"[s02] {v['tag']}: snapshot exists, skipped")
            continue
        try:
            clauses = parse_docx(Path(v["file"]), cfg)
        except Exception as e:  # noqa: BLE001
            print(f"[s02] ERROR parsing {v['file']}: {e}", file=sys.stderr)
            return 1
        write_jsonl(out, clauses)
        duplicates = sorted({c["clause_num"] for c in clauses if c["duplicate_number"]}, key=clause_sort_key)
        if duplicates:
            print(f"[s02] WARNING: repeated clause numbers retained: {', '.join(duplicates)}. "
                  "Later pipeline stages may assume unique clause numbers.", file=sys.stderr)
        n_leaf = sum(c["is_leaf"] for c in clauses)
        n_void = sum(c["status"] == "void" for c in clauses)
        print(f"[s02] {v['tag']}: {len(clauses)} clauses "
              f"({n_leaf} leaves, {n_void} void) -> {out}")
    if n_skipped:
        print(f"[s02] {n_skipped} versions come from a pre-parsed snapshot "
              f"tree (no .docx source); nothing to parse")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
