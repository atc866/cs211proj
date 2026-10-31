#!/usr/bin/env python3
"""Step 1 - Discover version files and write the ordered version manifest.

Scans  {specs_root}/{spec}/vXX_XX_XX.docx , sorts versions numerically,
and writes  {db_root}/{spec}/versions.json :

    {"spec": "38321",
     "versions": [{"tag": "v16_07_00", "dotted": "16.7.0",
                   "release": "Rel-16", "file": ".../v16_07_00.docx"}, ...]}

`--from-snapshots` discovers the version list from an already-parsed
`{db_root}/{spec}/snapshots/vXX_XX_XX/clauses.jsonl` tree instead of the
`.docx` files. That is the path to use when a database was parsed on another
machine and shipped without its sources: stage 2 has nothing left to do, but
stages 3-5 still re-run from the snapshots. The manifest then records `file`
as the snapshot path, and `source` as "snapshot" rather than "docx".

Usage:  python s01_discover_versions.py [--config config.yaml] [--from-snapshots]
"""
import argparse
import json
import sys
from pathlib import Path

from speclib import (load_config, db_paths, parse_version_filename,
                     version_tag, version_dotted, release_of)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=Path(__file__).parent / "config.yaml")
    ap.add_argument("--from-snapshots", action="store_true",
                    help="discover versions from the parsed snapshots tree "
                         "instead of the .docx sources (use when the docx "
                         "files are not available on this machine)")
    args = ap.parse_args()

    cfg = load_config(args.config)
    paths = db_paths(cfg)
    source = "docx"

    found = []
    if args.from_snapshots:
        source = "snapshot"
        snap_root: Path = paths["snapshots"]
        if not snap_root.is_dir():
            print(f"[s01] ERROR: snapshots dir not found: {snap_root}",
                  file=sys.stderr)
            return 1
        for d in sorted(snap_root.iterdir()):
            if not d.is_dir():
                continue
            v = parse_version_filename(d.name + ".docx")
            if v is None:
                print(f"[s01] WARN: snapshot dir not matching vXX_XX_XX, "
                      f"skipped: {d.name}")
                continue
            clauses = d / "clauses.jsonl"
            if not clauses.is_file():
                print(f"[s01] WARN: no clauses.jsonl in {d}, skipped")
                continue
            found.append((v, clauses))
        if not found:
            print(f"[s01] ERROR: no version snapshots in {snap_root}",
                  file=sys.stderr)
            return 1
    else:
        specs_dir: Path = cfg["_specs_dir"]
        if not specs_dir.is_dir():
            print(f"[s01] ERROR: specs dir not found: {specs_dir}", file=sys.stderr)
            return 1

        for f in specs_dir.iterdir():
            v = parse_version_filename(f.name)
            if v is not None:
                found.append((v, f))
            elif f.suffix.lower() == ".docx":
                print(f"[s01] WARN: docx not matching vXX_XX_XX.docx, skipped: {f.name}")

        if not found:
            print(f"[s01] ERROR: no version files in {specs_dir}", file=sys.stderr)
            return 1

    found.sort(key=lambda t: t[0])
    manifest = {
        "spec": cfg["spec_number"],
        "versions": [
            {"tag": version_tag(v), "dotted": version_dotted(v),
             "release": release_of(v), "file": str(f), "source": source}
            for v, f in found
        ],
    }

    out = paths["versions"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print(f"[s01] spec {cfg['spec_number']}: {len(found)} versions "
          f"({manifest['versions'][0]['tag']} .. {manifest['versions'][-1]['tag']})")
    print(f"[s01] wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
