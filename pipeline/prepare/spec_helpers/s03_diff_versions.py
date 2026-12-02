#!/usr/bin/env python3
"""Step 3 - Diff every pair of consecutive version snapshots.

For each (v_i -> v_{i+1}) writes  {db_root}/{spec}/diffs/{tag_i}__{tag_j}.json:

    {"from": "v16_07_00", "to": "v16_08_00",
     "added":    [{"clause_num", "title"}],
     "removed":  [{"clause_num", "title"}],          # disappeared entirely
     "voided":   [{"clause_num"}],                   # active -> void
     "modified": [{"clause_num", "changed_lines", "title_changed"}],
     "renamed":  [{"from_num", "to_num", "similarity"}]}   # heuristic

`changed_lines` = insertions + deletions between normalized bodies (difflib);
this is the quantity the epoch builder compares to `regen_min_changed_lines`.

Rename detection: an added/removed pair whose titles match exactly, or whose
body similarity >= 0.85, is reported under "renamed" (and excluded from
added/removed). It is REPORTED ONLY - the epoch builder still treats it as
remove+add unless you confirm renames in a manual override file.

Usage:  python s03_diff_versions.py [--config config.yaml]
"""
import argparse
import difflib
import json
from pathlib import Path

from speclib import load_config, db_paths, read_jsonl


def changed_lines(a: str, b: str) -> int:
    sm = difflib.SequenceMatcher(a=a.splitlines(), b=b.splitlines(), autojunk=False)
    ins = del_ = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ("replace", "delete"):
            del_ += i2 - i1
        if tag in ("replace", "insert"):
            ins += j2 - j1
    return ins + del_


def body_similarity(a: str, b: str) -> float:
    return difflib.SequenceMatcher(a=a, b=b, autojunk=False).ratio()


def diff_pair(prev: list[dict], curr: list[dict]) -> dict:
    p = {c["clause_num"]: c for c in prev}
    c = {x["clause_num"]: x for x in curr}

    added = [n for n in c if n not in p]
    removed = [n for n in p if n not in c]
    voided, modified = [], []

    for n in c:
        if n not in p:
            continue
        pc, cc = p[n], c[n]
        if pc["status"] == "active" and cc["status"] == "void":
            voided.append(n)
        elif pc["content_hash"] != cc["content_hash"] or \
                pc["clause_title"] != cc["clause_title"]:
            modified.append({
                "clause_num": n,
                "changed_lines": changed_lines(pc["text"], cc["text"]),
                "title_changed": pc["clause_title"] != cc["clause_title"],
            })

    # Heuristic rename pairing. This is REPORTED ONLY: a paired clause stays
    # in `added`/`removed` so s04 still models it as remove+add and every
    # clause number that exists at `to` has an epoch opened for it. Pairing
    # each removed clause with at most one added clause keeps the report a
    # matching, but consuming the candidates must not consume the events.
    renamed = []
    unpaired = set(added)
    for rn in removed:
        best = None
        for an in sorted(unpaired):
            if p[rn]["clause_title"] == c[an]["clause_title"]:
                best = (an, 1.0)
                break
            sim = body_similarity(p[rn]["text"], c[an]["text"])
            if sim >= 0.85 and (best is None or sim > best[1]):
                best = (an, sim)
        if best:
            renamed.append({"from_num": rn, "to_num": best[0],
                            "similarity": round(best[1], 3)})
            unpaired.discard(best[0])

    return {
        "added": [{"clause_num": n, "title": c[n]["clause_title"]}
                  for n in sorted(added)],
        "removed": [{"clause_num": n, "title": p[n]["clause_title"]}
                    for n in sorted(removed)],
        "voided": [{"clause_num": n} for n in sorted(voided)],
        "modified": sorted(modified, key=lambda m: m["clause_num"]),
        "renamed": renamed,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=Path(__file__).parent / "config.yaml")
    args = ap.parse_args()

    cfg = load_config(args.config)
    paths = db_paths(cfg)
    manifest = json.loads(paths["versions"].read_text(encoding="utf-8"))
    versions = manifest["versions"]

    paths["diffs"].mkdir(parents=True, exist_ok=True)
    for a, b in zip(versions, versions[1:]):
        snap_a = read_jsonl(paths["snapshots"] / a["tag"] / "clauses.jsonl")
        snap_b = read_jsonl(paths["snapshots"] / b["tag"] / "clauses.jsonl")
        d = {"from": a["tag"], "to": b["tag"], **diff_pair(snap_a, snap_b)}
        out = paths["diffs"] / f"{a['tag']}__{b['tag']}.json"
        out.write_text(json.dumps(d, indent=2, ensure_ascii=False),
                       encoding="utf-8")
        print(f"[s03] {a['tag']} -> {b['tag']}: "
              f"+{len(d['added'])} -{len(d['removed'])} "
              f"void:{len(d['voided'])} mod:{len(d['modified'])} "
              f"ren?:{len(d['renamed'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
