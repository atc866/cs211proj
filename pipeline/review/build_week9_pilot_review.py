#!/usr/bin/env python3
"""Reconcile Week 9 procedure-pilot findings against the local 38.331 source."""
from __future__ import annotations
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "pipeline/review/week9_pilot"
SOURCE = BASE / "source"
OUT = BASE / "output"
RESULTS = ROOT / "results"

csv.field_size_limit(100_000_000)

def read_csv(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def load_inputs():
    codex = read_csv(SOURCE / "verified_findings.csv")
    gemini = read_csv(SOURCE / "gemini_verifiedfindings.csv")
    return [("Codex", r) for r in codex] + [("Gemini", r) for r in gemini]

def normalized(reviewer: str, source: dict, adjudication: dict):
    original_id = source.get("finding_id") or source.get("verified_finding_id") or ""
    if reviewer == "Codex":
        refs = "; ".join(filter(None, [source.get("clause_references", ""),
                                       source.get("checked_clause_references", ""),
                                       source.get("resolving_clause_references", "")]))
        excerpts = "\n".join(filter(None, [source.get("short_excerpts", ""),
                                             source.get("checked_short_excerpts", ""),
                                             source.get("resolving_short_excerpts", "")]))
        prior_reason = source.get("verdict_reason", "")
        candidates = source.get("source_candidate_keys", "")
    else:
        refs = "; ".join(filter(None, [source.get("supporting_clause_references", ""),
                                       source.get("resolving_clause", "")]))
        excerpts = "\n".join(filter(None, [source.get("supporting_excerpts", "")]))
        prior_reason = source.get("reason", "")
        candidates = source.get("merged_candidate_finding_ids", "")
    return {
        "pilot_finding_id": original_id,
        "canonical_issue_group": adjudication.get("group", ""),
        "reviewer_run": reviewer,
        "procedure_family": source.get("procedure_family", ""),
        "source_verdict": source.get("verdict", ""),
        "project_status": adjudication["status"],
        "weakness_type": adjudication.get("category", source.get("weakness_type", "")),
        "field_paths": source.get("field_paths", ""),
        "candidate_ids": source.get("candidate_ids", ""),
        "source_candidate_finding_ids": candidates,
        "valid_scenario": source.get("valid_scenario", ""),
        "specific_claim": source.get("specific_claim", ""),
        "source_references": refs,
        "source_excerpts": excerpts,
        "source_reviewer_reason": prior_reason,
        "project_adjudication": adjudication.get("review", ""),
        "impact_domain": adjudication.get("impact_domain", "unassigned"),
        "impact_severity": adjudication.get("impact_severity", "unassigned"),
        "impact_assessment": adjudication.get("impact", ""),
        "evidence_limitations": source.get("evidence_limitations", ""),
    }

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    adjudications = json.loads((BASE / "adjudications.json").read_text(encoding="utf-8"))["findings"]
    source_rows = load_inputs()
    seen = set()
    rows = []
    missing = []
    for reviewer, source in source_rows:
        fid = source.get("finding_id") or source.get("verified_finding_id") or ""
        if fid in seen:
            raise ValueError(f"Duplicate pilot finding ID: {fid}")
        seen.add(fid)
        decision = adjudications.get(fid)
        if decision is None:
            missing.append(fid)
            continue
        rows.append(normalized(reviewer, source, decision))
    extra = sorted(set(adjudications) - seen)
    if missing or extra:
        raise ValueError(f"Adjudication mapping mismatch. Missing={missing}; unused={extra}")

    counts = Counter(r["project_status"] for r in rows)
    group_status = {}
    for row in rows:
        group = row["canonical_issue_group"]
        status = row["project_status"]
        if group in group_status and group_status[group] != status:
            raise ValueError(f"Conflicting adjudications for canonical issue group {group}")
        group_status[group] = status
    confirmed_groups = {g for g, s in group_status.items() if s == "confirmed"}
    unresolved_groups = {g for g, s in group_status.items() if s == "unresolved"}
    generated_groups = {"W9-MR-T312-COUNT-BRANCH"} & confirmed_groups
    new_groups = confirmed_groups - generated_groups

    out_csv = args.out / "week9_pilot_findings.csv"
    with out_csv.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    classification_audit = read_csv(SOURCE / "classification_audit_findings.csv")
    classification_actions = Counter(r.get("review_action", "") for r in classification_audit)
    report = {
        "source_branch": "atc866/cs211proj:add-week9-output",
        "source_commit": (SOURCE / "BRANCH_SNAPSHOT.md").read_text(encoding="utf-8").split("commit `")[1].split("`")[0],
        "source_snapshot": "TS 38.331 v19.3.0",
        "procedure_pilot_input_field_records": {"measurement_reporting": 473, "beam_failure_recovery": 95},
        "reviewer_findings_received": len(rows),
        "reviewer_findings_by_verdict": dict(Counter(r["source_verdict"] for r in rows)),
        "reviewer_findings_by_project_status": dict(counts),
        "unique_confirmed_issue_groups": len(confirmed_groups),
        "new_confirmed_issue_groups_outside_generated_leads": len(new_groups),
        "confirmed_issue_group_also_present_in_generated_leads": len(generated_groups),
        "unique_unresolved_issue_groups": len(unresolved_groups),
        "classification_run": {
            "fields_classified": 2617,
            "batch_count": 105,
            "primary_category_counts": {"functional": 1276, "operational": 1331, "insufficient_evidence": 10},
            "secondary_role_count": 279,
            "audit_flags": len(classification_audit),
            "audit_actions": dict(classification_actions),
            "audit_file": "pipeline/review/week9_pilot/source/classification_audit_findings.csv",
        },
        "notes": [
            "The 473 and 95 counts are scoped procedure input records, not weakness findings or whole-spec coverage.",
            "The two reviewer output files overlap. Confirmed totals count canonical issue groups, not reviewer rows.",
            "Six source-supported pilot issue groups are additional to the 6,931 generated leads; the T312 group is linked to one generated lead.",
            "Three unique pilot issue groups remain unresolved after the cross-spec checks; duplicate reviewer rows are grouped together.",
            "The classification run covers 2,617 fields, not the full 6,968-record inventory. Its 36 audit flags remain open.",
        ],
        "outputs": {"findings": "week9_pilot_findings.csv"},
    }
    (args.out / "week9_pilot_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
