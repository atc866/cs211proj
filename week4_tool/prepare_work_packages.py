#!/usr/bin/env python3
"""Create three disjoint, balanced Week 4 work packages from indexed candidates."""
import csv
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "output" / "classification_drafts.csv"  # Week 4 README's indexed scope
OUT = ROOT / "work_packages"

with SOURCE.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

# Keep each containing structure intact. Greedy balancing makes three packages
# close in size without splitting sibling fields across reviewers.
groups = defaultdict(list)
for row in rows:
    groups[row["structure"]].append(row)
packages = [[], [], []]
for structure, members in sorted(groups.items(), key=lambda item: (-len(item[1]), item[0])):
    target = min(range(3), key=lambda i: len(packages[i]))
    packages[target].extend(members)

OUT.mkdir(exist_ok=True)
for i, package in enumerate(packages, 1):
    package.sort(key=lambda r: (r["structure"], r["parameter"], r["candidate_id"]))
    path = OUT / f"section_{i}.csv"
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(package[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(package)

ids = [r["candidate_id"] for pkg in packages for r in pkg]
assert len(ids) == len(set(ids)) == len(rows)
assert all(len(pkg) for pkg in packages)
print(json.dumps({"source": str(SOURCE), "total": len(rows), "packages": [len(p) for p in packages], "structures": [len(set(r['structure'] for r in p)) for p in packages]}, indent=2))
