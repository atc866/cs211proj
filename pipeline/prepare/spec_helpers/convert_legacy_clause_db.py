#!/usr/bin/env python3
"""Convert a single-version clause DB into the clause-epoch JSONL format.

`evolution_graph_construction/construct_spec_db.py` produces one JSON snapshot
of one specification version (`spec_db/ts_138321v160700p.json`,
`schema: clause_conclusion_db/2.0`). The workflow now reads the epoch format
written by `s05_generate_summaries.py` (`clause_summary.jsonl`, one row per
(clause, validity window)). This script bridges the two, so a spec for which
only one version's .docx is available still has a usable database:

    python convert_legacy_clause_db.py \\
        --in  .../spec_db/ts_138321v160700p.json \\
        --out .../spec_db/38321_db.jsonl

Field mapping (every epoch field is either carried over or explained):

    clause_num, clause_title, level, is_leaf   <- clause, title, level, is_leaf
    summary                                    <- conclusion  (same text)
    key_endpoints, key_endpoints_status        <- carried over verbatim
    conclusion_status, conclusion_source_model <- carried over verbatim
    body_chars                                 <- own_char_count
    spec, release_from                         <- ts, release
    status                                     <- "void" for a clause titled
                                                  "Void", else "active"
    entities                                   <- regex tokens from the summary,
                                                  plus the key-endpoint labels
    valid_from                                 <- the snapshot's own version
    valid_until                                <- null  (see below)
    born_in                                    <- valid_from (see below)
    content_hash                               <- null: the snapshot DB stores
                                                  no clause body, so no body
                                                  hash can be computed
    changed_by_versions                        <- []
    needs_summary                              <- true (the summary is generated)
    summary_stale                              <- false

WHAT THIS DATABASE CANNOT DO. It knows exactly one version. Consumers select an
epoch with `valid_from <= V and (valid_until is null or V < valid_until)`, so
with the defaults (`valid_from` = the snapshot version, `valid_until` = null):

  * a CR at the snapshot version or later resolves every clause;
  * a CR at an EARLIER version resolves nothing - every clause reports
    NOT_YET_INTRODUCED, because this file genuinely has no evidence about the
    specification before that version;
  * `born_in` is the snapshot version, not the version the clause was really
    introduced in, and no clause-level history exists: `changed_by_versions` is
    empty and nothing is ever marked `summary_stale`.

Use `--valid-from` to widen the left edge deliberately (e.g. `--valid-from
15.0.0` makes the snapshot answer for every version from Rel-15 on, at the
price of presenting 16.7.0 text as if it had always been in force), and
`--valid-until` to close the right edge.

Every row carries `source_db` / `source_schema` / `source_version` so a
downstream audit can tell converted rows from real epochs.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import endpoint_vocab as EV              # noqa: E402
from speclib import load_config, clause_sort_key   # noqa: E402

VOID_RE = re.compile(r"^\s*\(?void\)?\s*$", re.I)

# Same intent as config.yaml `entities.patterns`; used when no config is given.
DEFAULT_ENTITY_PATTERNS = [
    r"\b[a-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)+\b",
    r"\b[a-z]+(?:[A-Z][a-z0-9]+)+\b",
    r"\b(?:[A-Z][a-zA-Z]*\s){1,4}(?:MAC CE|Timer|Window|Procedure)\b",
]
DEFAULT_MAX_ENTITIES = 40


def spec_id_of(ts, explicit=None):
    """`38.321` -> `38321`; the epoch DB and spec_db/<spec>/ use the digits."""
    if explicit:
        return explicit
    digits = re.sub(r"[^0-9]", "", str(ts or ""))
    return digits or None


def extract_entities(text, labels, patterns, cap):
    """Lexical tokens for the BM25 channel.

    The snapshot DB has no clause body, so the summary is the only text
    available; the key-endpoint labels are added because they are exactly the
    identifiers a lexical query is expected to hit.
    """
    out, seen = [], set()
    for value in labels:
        key = str(value).strip().lower()
        if value and key not in seen:
            seen.add(key)
            out.append(str(value).strip())
    for pat in patterns:
        for m in re.finditer(pat, text or ""):
            tok = m.group(0)
            if tok.lower() not in seen:
                seen.add(tok.lower())
                out.append(tok)
    return out[:cap]


def convert(db, spec_id, valid_from, valid_until, patterns, cap, source_path,
            vocab=None):
    rows, problems = [], []
    for c in db.get("clauses") or []:
        num = c.get("clause")
        if not num:
            problems.append("a record has no clause number; skipped")
            continue
        title = c.get("title") or ""
        endpoints = c.get("key_endpoints") or []
        if vocab is not None:
            for ep in endpoints:
                etype, sub = ep.get("type"), ep.get("subtype")
                valid = vocab.is_type(etype) and (
                    vocab.is_entity_subtype(sub) if etype == EV.ENTITY_TYPE
                    else sub == etype)
                if not valid:
                    problems.append("%s: endpoint %r has type/subtype %s/%s "
                                    "outside the current vocabulary"
                                    % (num, ep.get("canonical_label"), etype, sub))
        summary = c.get("conclusion")
        rows.append({
            "spec": spec_id,
            "clause_num": num,
            "clause_title": title,
            "level": c.get("level"),
            "is_leaf": c.get("is_leaf"),
            "valid_from": valid_from,
            "valid_until": valid_until,
            "born_in": valid_from,
            "status": "void" if VOID_RE.match(title) else "active",
            "release_from": db.get("release"),
            "content_hash": None,
            "body_chars": c.get("own_char_count"),
            "changed_by_versions": [],
            "needs_summary": True,
            "summary": summary,
            "summary_stale": False,
            "entities": extract_entities(
                summary or "",
                [ep.get("canonical_label") for ep in endpoints],
                patterns, cap),
            "key_endpoints": endpoints,
            "key_endpoints_status": c.get("key_endpoints_status")
                                    or ("OK" if endpoints else "PENDING"),
            "conclusion_status": c.get("conclusion_status")
                                 or ("OK" if summary else "PENDING"),
            "conclusion_source_model": c.get("conclusion_source_model"),
            # provenance: these rows are a converted snapshot, not real epochs
            "source_db": str(source_path),
            "source_schema": db.get("schema"),
            "source_version": db.get("version"),
        })
    rows.sort(key=lambda r: clause_sort_key(r["clause_num"]))
    return rows, problems


def main():
    ap = argparse.ArgumentParser(
        description=__doc__.splitlines()[0],
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="src", required=True,
                    help="single-version clause DB (clause_conclusion_db/*.json)")
    ap.add_argument("--out", dest="dst", required=True,
                    help="output clause-epoch JSONL")
    ap.add_argument("--spec-id", default=None,
                    help="spec digits, e.g. 38321 (default: from the DB's `ts`)")
    ap.add_argument("--valid-from", default=None,
                    help="left edge of the validity window (default: the DB's "
                         "own `version`). Widen it only deliberately: it makes "
                         "the snapshot answer for versions it has no evidence "
                         "about.")
    ap.add_argument("--valid-until", default=None,
                    help="exclusive right edge (default: null = still current)")
    ap.add_argument("--config", default=None,
                    help="config.yaml to take the entity regexes from "
                         "(default: this script's built-in equivalents)")
    ap.add_argument("--audit-config", default=EV.DEFAULT_CONFIG_PATH,
                    help="audit_config.json holding vocab_path, used to check "
                         "the carried-over endpoint typing")
    args = ap.parse_args()

    src = Path(args.src)
    if not src.is_file():
        sys.exit("[convert] input not found: %s" % src)
    db = json.loads(src.read_text(encoding="utf-8"))
    if not db.get("clauses"):
        sys.exit("[convert] %s has no `clauses`" % src)

    spec_id = spec_id_of(db.get("ts"), args.spec_id)
    if not spec_id:
        sys.exit("[convert] cannot derive the spec id; pass --spec-id")
    valid_from = args.valid_from or db.get("version")
    if not valid_from:
        sys.exit("[convert] the DB has no `version`; pass --valid-from")

    patterns, cap = DEFAULT_ENTITY_PATTERNS, DEFAULT_MAX_ENTITIES
    if args.config:
        cfg = load_config(args.config)
        patterns = cfg["entities"]["patterns"]
        cap = cfg["entities"]["max_entities_per_clause"]

    vocab = None
    try:
        vocab = EV.load_endpoint_vocab(args.audit_config)
    except EV.VocabError as exc:
        print("[convert] WARNING: endpoint typing not checked (%s)" % exc,
              file=sys.stderr)

    rows, problems = convert(db, spec_id, valid_from, args.valid_until,
                             patterns, cap, src, vocab)

    dst = Path(args.dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    with dst.open("w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    active = sum(1 for r in rows if r["status"] == "active")
    with_eps = sum(1 for r in rows if r["key_endpoints"])
    n_eps = sum(len(r["key_endpoints"]) for r in rows)
    print("[convert] %s (%s v%s, %s)\n"
          "          -> %s\n"
          "          %d rows (%d active, %d void), %d with key endpoints "
          "(%d endpoints total)\n"
          "          validity window: [%s, %s)"
          % (src.name, db.get("ts"), db.get("version"), db.get("release"), dst,
             len(rows), active, len(rows) - active, with_eps, n_eps,
             valid_from, args.valid_until or "current"))
    if vocab is not None:
        print("          endpoint vocabulary checked against %s (%s)"
              % (vocab.path, vocab.vocab_hash))
    if problems:
        print("[convert] %d issue(s):" % len(problems), file=sys.stderr)
        for p in problems[:20]:
            print("            " + p, file=sys.stderr)
        if len(problems) > 20:
            print("            ... and %d more" % (len(problems) - 20),
                  file=sys.stderr)
    print("[convert] NOTE: this database knows ONE version. A CR against a "
          "version earlier than %s resolves no clause (NOT_YET_INTRODUCED); "
          "`born_in` is the snapshot version, not the real one; there is no "
          "clause history." % valid_from)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
