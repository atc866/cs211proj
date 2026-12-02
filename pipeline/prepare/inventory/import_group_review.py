#!/usr/bin/env python3
"""Validate and optionally import a human-reviewed section response.

Default mode is read-only validation. --apply updates my_review.csv only after
the returned CSV contains exactly the section's candidate IDs and every row is
explicitly marked Reviewed or Unresolved by a human reviewer.
"""
import argparse
import csv
import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PACKAGES = ROOT / "work_packages"
REVIEW = ROOT / "output" / "my_review.csv"
ALLOWED_CATEGORIES = {"functional": "Functional", "operational": "Operational", "unresolved": "Unresolved"}

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--section", type=int, choices=(1,2,3), required=True)
    ap.add_argument("--results", type=Path, required=True, help="human-checked CSV returned by the section reviewer")
    ap.add_argument("--apply", action="store_true", help="write accepted decisions into output/my_review.csv")
    ap.add_argument("--replace-reviewed", action="store_true", help="allow replacing previously reviewed rows in this section")
    args = ap.parse_args()

    expected_rows = read_csv(PACKAGES / f"section_{args.section}.csv")
    expected = {r["candidate_id"] for r in expected_rows}
    results = read_csv(args.results)
    required = {"candidate_id", "primary_category", "rationale", "evidence_quote", "source_location", "review_status"}
    missing_cols = required - set(results[0].keys() if results else [])
    if missing_cols:
        raise SystemExit(f"Results missing columns: {', '.join(sorted(missing_cols))}")
    ids = [r["candidate_id"].strip() for r in results]
    duplicates = sorted({x for x in ids if ids.count(x) > 1})
    received = set(ids)
    missing = sorted(expected - received)
    extra = sorted(received - expected)
    bad = []
    for row in results:
        cat = ALLOWED_CATEGORIES.get(row["primary_category"].strip().lower())
        status = row["review_status"].strip().lower()
        if cat is None:
            bad.append(f"{row['candidate_id']}: invalid primary_category={row['primary_category']!r}")
        if status not in {"reviewed", "unresolved"}:
            bad.append(f"{row['candidate_id']}: review_status must be Reviewed or Unresolved, not {row['review_status']!r}")
        if status == "reviewed" and cat == "Unresolved":
            bad.append(f"{row['candidate_id']}: Reviewed rows need Functional or Operational category")
        if status == "unresolved" and cat != "Unresolved":
            bad.append(f"{row['candidate_id']}: Unresolved status requires Unresolved category")
        status = row["review_status"].strip().lower()
        if not row["rationale"].strip() or not row["source_location"].strip():
            bad.append(f"{row['candidate_id']}: rationale and source_location are required")
        if status == "reviewed" and not row["evidence_quote"].strip():
            bad.append(f"{row['candidate_id']}: Reviewed rows need an exact evidence quote")
    report = {"section": args.section, "expected_rows": len(expected), "received_rows": len(results),
              "missing_ids": missing[:20], "extra_ids": extra[:20], "duplicate_ids": duplicates[:20],
              "row_errors": bad[:30], "valid": not (missing or extra or duplicates or bad), "apply_requested": args.apply}
    print(report)
    if not report["valid"]:
        raise SystemExit("Validation failed; no file was changed.")
    if not args.apply:
        print("Validation only. After a person checks every row, rerun with --apply to import.")
        return

    reviews = read_csv(REVIEW)
    existing = {r["candidate_id"]: r for r in reviews}
    already = [cid for cid in expected if existing[cid]["review_status"] != "Not reviewed"]
    if already and not args.replace_reviewed:
        raise SystemExit(f"Rows already reviewed ({len(already)}). Use --replace-reviewed only if replacing them is intended; no file was changed.")
    backup = REVIEW.with_suffix(f".csv.backup-{datetime.now().strftime('%Y%m%d-%H%M%S')}")
    shutil.copy2(REVIEW, backup)
    for row in results:
        cid = row["candidate_id"].strip()
        item = existing[cid]
        status = row["review_status"].strip().lower()
        item["review_status"] = "Reviewed" if status == "reviewed" else "Unresolved"
        item["my_category"] = ALLOWED_CATEGORIES[row["primary_category"].strip().lower()]
        evidence = row["evidence_quote"].strip() or "No sufficient field-specific quotation; unresolved after source check."
        notes = ["Human-reviewed section response.", "Rationale: " + row["rationale"].strip(),
                 "Evidence: " + evidence, "Source: " + row["source_location"].strip()]
        if row.get("secondary_role", "").strip():
            notes.append("Secondary role: " + row["secondary_role"].strip())
        if row.get("comparison_group", "").strip():
            notes.append("Comparison group: " + row["comparison_group"].strip())
        if row.get("unresolved_question", "").strip():
            notes.append("Unresolved question: " + row["unresolved_question"].strip())
        item["my_notes"] = "\n".join(notes)
        item["reviewed_source_hash"] = item["current_source_hash"]
    with REVIEW.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(reviews[0]), lineterminator="\n")
        w.writeheader(); w.writerows(reviews)
    print(f"Imported {len(results)} rows. Backup: {backup}")

if __name__ == "__main__":
    main()
