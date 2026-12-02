#!/usr/bin/env python3
"""Promote only unique JSON definition candidates whose container is exact."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INV = ROOT / "output" / "classification_drafts.csv"
IE = ROOT.parent / "ie.json"
OUT = ROOT / "output" / "assisted_drafts_container_scoped.csv"

CATEGORIES = {
    "W4-a673237ffa3c40e1": ("Functional", "None", "The field identifies the CSI-IM resources used as interference-measurement inputs."),
    "W4-2e28c2d69c915ee8": ("Functional", "None", "The field identifies NZP-CSI-RS resources used as interference-measurement inputs."),
    "W4-ac00f0ceb2242717": ("Operational", "None", "The field selects a timing occasion for paging monitoring."),
    "W4-94da8aa42a7fa974": ("Operational", "None", "The field selects a monitoring occasion in the paging execution schedule."),
    "W4-3ffc792c380b6f8c": ("Operational", "None", "The field sets the time-domain recurrence pattern for rate matching."),
    "W4-800aece9f2b16b7d": ("Functional", "Operational", "The field carries an authentication token; it also participates in the authentication procedure."),
    "W4-d4d8b0871d6a2e50": ("Operational", "None", "The field selects which channel-access procedure governs operation."),
    "W4-c872e5a925074f68": ("Operational", "None", "The field selects the event-trigger criteria that control when reporting occurs."),
    "W4-8a16e1d8d4ede566": ("Operational", "Functional", "The field selects the type of measurement report; that type also identifies the report content."),
}

def main():
    entries = json.load(IE.open(encoding="utf-8"))["entries"]
    rows = list(csv.DictReader(INV.open(encoding="utf-8-sig", newline="")))
    output = []
    for row in rows:
        if row["candidate_id"] not in CATEGORIES:
            continue
        rel = json.loads(row["json_relationships"])
        idx = int(rel["record_pointer"].rsplit("/", 1)[1])
        item = entries[idx]
        definitions = item.get("definition_candidates") or []
        matching = [d for d in definitions if d.get("container") == row["structure"]]
        if len(matching) != 1:
            raise ValueError(f"Scope condition changed for {row['candidate_id']}")
        primary, secondary, rationale = CATEGORIES[row["candidate_id"]]
        pointer = f"ie.json#/entries/{idx}/definition_candidates/0"
        output.append({
            "candidate_id": row["candidate_id"], "structure": row["structure"],
            "parameter": row["parameter"], "purpose_draft": matching[0]["definition"],
            "procedure_or_function": row["clause"], "primary_category_draft": primary,
            "secondary_role_draft": secondary,
            "rationale_draft": rationale + " The JSON occurrence has a single definition candidate whose container exactly matches this candidate's containing structure; verify against the full clause.",
            "evidence_quote": matching[0]["definition"],
            "source_location": f"TS 38.331 v19.3.0 clause {matching[0].get('clause', row['clause'])}; {pointer}",
            "scope_basis": "Unique matching definition candidate; exact containing-structure match",
            "review_status": "Draft; human review required"
        })
    if set(r["candidate_id"] for r in output) != set(CATEGORIES):
        raise ValueError("Expected candidate set was not found")
    with OUT.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(output[0]), lineterminator="\n")
        w.writeheader(); w.writerows(output)
    report = {"row_count": len(output), "primary_category_counts": {x: sum(r["primary_category_draft"] == x for r in output) for x in ("Functional", "Operational")},
              "all_are_unreviewed_drafts": True,
              "selection_rule": "Include only records with exactly one definition candidate whose container exactly matches candidate.structure; other occurrences in an aggregate are excluded.",
              "limitations": ["This recovers only 9 of 236 possible-description records.", "Review the full clause before accepting a category.", "No conflict, ambiguity, or redundancy conclusion is implied."]}
    OUT.with_suffix(".report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(json.dumps({"rows": len(output), **report}, indent=2))

if __name__ == "__main__":
    main()
