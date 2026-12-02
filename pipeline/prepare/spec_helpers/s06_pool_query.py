#!/usr/bin/env python3
"""Step 6 - pool(b): version-filtered candidate pools over the epoch DB.

Library:
    from s06_pool_query import SpecPool
    pool = SpecPool("/path/to/spec_db/38321")
    docs = pool.at("16.7.0")                 # active epochs valid at base
    docs = pool.at("16.7.0", leaves_only=True)
    txt  = pool.serialize(docs[0])           # retrieval document string

Selection rule (identical at train / eval / inference):
    valid_from <= b < valid_until   and   status == "active"

CLI:
    python s06_pool_query.py --db .../spec_db/38321 --base 16.7.0 [--leaves]
    python s06_pool_query.py --db .../spec_db/38321 --base 16.7.0 --clause 5.7
"""
import argparse
import json
from pathlib import Path

from speclib import read_jsonl, parse_dotted


class SpecPool:
    def __init__(self, db_dir: str | Path):
        self.db_dir = Path(db_dir)
        # s05 writes `clause_summary.jsonl` (summaries + key endpoints); the
        # bare `epochs.jsonl` backbone from s04 is the fallback.
        src = self.db_dir / "clause_summary.jsonl"
        if not src.is_file():
            src = self.db_dir / "epochs.jsonl"
        self.source = src
        self.epochs = read_jsonl(src)
        manifest = json.loads((self.db_dir / "versions.json")
                              .read_text(encoding="utf-8"))
        self.spec = manifest["spec"]
        self.versions = [v["dotted"] for v in manifest["versions"]]

    def snap_base(self, base: str) -> str:
        """Nearest indexed version <= base (fallback when the exact base
        snapshot was not collected)."""
        b = parse_dotted(base)
        cands = [v for v in self.versions if parse_dotted(v) <= b]
        if not cands:
            raise ValueError(f"base {base} predates first indexed version "
                             f"{self.versions[0]}")
        return max(cands, key=parse_dotted)

    def at(self, base: str, leaves_only: bool = False,
           include_void: bool = False) -> list[dict]:
        b = parse_dotted(self.snap_base(base))
        out = []
        for e in self.epochs:
            if parse_dotted(e["valid_from"]) <= b and (
                    e["valid_until"] is None
                    or b < parse_dotted(e["valid_until"])):
                if not include_void and e["status"] != "active":
                    continue
                if leaves_only and not e["is_leaf"]:
                    continue
                out.append(e)
        return out

    def clause_at(self, base: str, clause_num: str) -> dict | None:
        for e in self.at(base, include_void=True):
            if e["clause_num"] == clause_num:
                return e
        return None

    def serialize(self, e: dict, spec_title: str = "") -> str:
        ents = ", ".join(e.get("entities") or [])
        return (f"{self.spec} {spec_title} | "
                f"Clause {e['clause_num']} {e['clause_title']} | "
                f"{e.get('summary') or ''}"
                + (f" | Entities: {ents}" if ents else ""))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True)
    ap.add_argument("--base", required=True, help="e.g. 16.7.0")
    ap.add_argument("--leaves", action="store_true")
    ap.add_argument("--clause", default=None)
    args = ap.parse_args()

    pool = SpecPool(args.db)
    if args.clause:
        e = pool.clause_at(args.base, args.clause)
        print(json.dumps(e, indent=2, ensure_ascii=False) if e
              else f"clause {args.clause} not in pool({args.base})")
        return 0

    docs = pool.at(args.base, leaves_only=args.leaves)
    snap = pool.snap_base(args.base)
    print(f"pool(base={args.base}) -> snapped to {snap}: "
          f"{len(docs)} {'leaf ' if args.leaves else ''}active clauses")
    for e in docs[:15]:
        stale = " [stale-summary]" if e.get("summary_stale") else ""
        print(f"  {e['clause_num']:<12} {e['clause_title'][:50]:<52}"
              f" epoch[{e['valid_from']},{e['valid_until'] or 'current'}){stale}")
    if len(docs) > 15:
        print(f"  ... and {len(docs) - 15} more")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        raise SystemExit(0)
