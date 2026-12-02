#!/usr/bin/env python3
"""Merge the two conservative Week 4 draft sources into one review aid."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTDIR = ROOT / "output"
SOURCES = [
    (OUTDIR / "assisted_drafts_source_scoped.csv", "source-scoped supplied JSON description"),
    (OUTDIR / "assisted_drafts_container_scoped.csv", "unique exact-container description candidate"),
]
OUT = OUTDIR / "assisted_drafts.csv"
FIELDS = ["candidate_id", "structure", "parameter", "purpose_draft", "procedure_or_function",
          "primary_category_draft", "secondary_role_draft", "rationale_draft", "evidence_quote",
          "source_location", "evidence_scope_basis", "confidence", "review_status"]

def main():
    merged = []
    for path, basis in SOURCES:
        with path.open(encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                if row["review_status"] != "Draft; human review required":
                    raise ValueError(f"Unexpected review status in {path}")
                row["evidence_scope_basis"] = basis
                row.setdefault("confidence", "medium")
                merged.append({k: row.get(k, "") for k in FIELDS})
    ids = [r["candidate_id"] for r in merged]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate candidate ID across draft sources")
    with OUT.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n"); w.writeheader(); w.writerows(merged)
    report = {"row_count": len(merged), "by_evidence_scope": {basis: sum(r["evidence_scope_basis"] == basis for r in merged) for _, basis in SOURCES},
              "by_category": {cat: sum(r["primary_category_draft"] == cat for r in merged) for cat in ("Functional", "Operational")},
              "all_unreviewed": True,
              "instruction": "Use this as a review aid. Human reviewers must check each cited clause and put accepted decisions in my_review.csv."}
    OUT.with_suffix(".report.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"output": str(OUT), **report}, indent=2))

if __name__ == "__main__":
    main()
