#!/usr/bin/env python3
"""Recheck Week 7 outputs against the inventory and the agreed category rule.

The audit checks completeness, ID consistency, source links, and reproducible
classification. It does not claim that an automated category is expert truth.
"""
from __future__ import annotations
import argparse
import csv
import json
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_pipeline as pipeline  # noqa: E402

DEFAULT_OUT = ROOT / "pipeline/analyze" / "output"
DEFAULT_INVENTORY = ROOT / "data" / "inventory" / "parameters.json"
DEFAULT_LOOKUP = ROOT / "pipeline/prepare/clause_index" / "output" / "lookup.sqlite"

csv.field_size_limit(100_000_000)

def csv_dicts(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def write_csv(path, rows):
    fields = list(rows[0]) if rows else ["candidate_id", "review_status"]
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--inventory", type=Path, default=DEFAULT_INVENTORY)
    args = ap.parse_args()

    inv, pool, source_candidates = pipeline.load_candidates(args.inventory)
    classes = csv_dicts(args.out / "candidate_classifications.csv")
    procedures = csv_dicts(args.out / "procedure_descriptions.csv")
    memberships = csv_dicts(args.out / "comparison_group_membership.csv")
    evidence_by_id = {}
    evidence_ids = []
    with (args.out / "evidence_packs.jsonl").open(encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            evidence_ids.append(row["candidate_id"])
            evidence_by_id[row["candidate_id"]] = row
    build_report = json.loads((args.out / "build_report.json").read_text(encoding="utf-8"))
    max_top_k = int(build_report.get("top_k", 8))

    con = sqlite3.connect(DEFAULT_LOOKUP)
    known_clause_nums = {r[0] for r in con.execute("SELECT DISTINCT clause_num FROM clauses")}
    con.close()

    class_by_id = {r["candidate_id"]: r for r in classes}
    procedure_by_id = {r["candidate_id"]: r for r in procedures}
    expected_ids = {c["candidate_id"] for c in source_candidates}
    errors = []
    checks = defaultdict(Counter)

    def compare_ids(label, actual_ids):
        actual = set(actual_ids)
        if len(actual_ids) != len(actual):
            errors.append(f"{label}: duplicate candidate IDs ({len(actual_ids)-len(actual)})")
        missing = expected_ids - actual
        extra = actual - expected_ids
        if missing or extra:
            errors.append(f"{label}: missing={len(missing)}, extra={len(extra)}")

    compare_ids("candidate classifications", [r["candidate_id"] for r in classes])
    compare_ids("procedure descriptions", [r["candidate_id"] for r in procedures])
    compare_ids("evidence packs", evidence_ids)

    groups_by_candidate = defaultdict(set)
    for row in memberships:
        cid = row["candidate_id"]
        groups_by_candidate[cid].add(row["group_id"])
        if cid not in expected_ids:
            errors.append(f"comparison membership references unknown candidate {cid}")

    all_names = {c.get("field", "") for c in source_candidates}
    all_aliases = {pipeline.VERSION.sub("", name) for name in all_names}
    checked_rows = []
    for c in source_candidates:
        cid = c["candidate_id"]
        row = class_by_id.get(cid, {})
        procedure = procedure_by_id.get(cid, {})
        pack = evidence_by_id.get(cid, {})

        category, confidence, basis, op_hits, fu_hits = pipeline.classify_parameter(
            c, pipeline.exact_context_description(c, pool, all_names, all_aliases)[0])
        rule_ok = (row.get("primary_category") == category
                   and row.get("confidence") == confidence
                   and row.get("classification_basis") == basis
                   and row.get("operational_cues", "").split(";") == (op_hits.split(";") if op_hits else [""])
                   and row.get("functional_cues", "").split(";") == (fu_hits.split(";") if fu_hits else [""]))
        if row.get("primary_category") not in {"Functional", "Operational"}:
            rule_ok = False
        if not rule_ok:
            errors.append(f"classification rule mismatch: {cid}")
        checks[cid]["classification_rule"] = int(rule_ok)

        assigned_groups = set(filter(None, row.get("comparison_group_ids", "").split(";")))
        group_ok = bool(assigned_groups) and assigned_groups == groups_by_candidate.get(cid, set())
        if not group_ok:
            errors.append(f"comparison group mismatch: {cid}")
        checks[cid]["comparison_groups"] = int(group_ok)

        procedure_ok = bool(procedure.get("procedure_description", "").strip()) and bool(procedure.get("procedure_status"))
        if not procedure_ok:
            errors.append(f"missing procedure description/status: {cid}")
        checks[cid]["procedure_record"] = int(procedure_ok)

        topk = pack.get("top_k", [])
        evidence_ok = (bool(topk) and len(topk) <= max_top_k
                       and all(str(x.get("clause", "")) in known_clause_nums for x in topk))
        if not evidence_ok:
            errors.append(f"missing or oversized top-K evidence: {cid}")
        checks[cid]["top_k_evidence"] = int(evidence_ok)

        has_purpose = bool(row.get("purpose_evidence", "").strip())
        evidence_level = "field-specific prose available" if has_purpose else "sparse field-specific prose"
        if row.get("confidence") == "defaulted":
            evidence_level += "; Functional tie-break applied"
        checked_rows.append({
            "candidate_id": cid,
            "field": c.get("field", ""),
            "structure": c.get("structure", ""),
            "primary_category": row.get("primary_category", ""),
            "classification_confidence": row.get("confidence", ""),
            "rule_recheck": "passed" if rule_ok else "failed",
            "group_link_check": "passed" if group_ok else "failed",
            "procedure_record_check": "passed" if procedure_ok else "failed",
            "top_k_evidence_check": "passed" if evidence_ok else "failed",
            "evidence_level": evidence_level,
            "review_status": "checked_by_reproducible_rule_and_completeness_audit" if rule_ok and group_ok and procedure_ok and evidence_ok else "audit_failed",
        })

    # Clause-reference status is checked against the resolver's complete
    # allowlist. True missing local clauses stay visible as known gaps.
    refs = csv_dicts(ROOT / "pipeline/retrieve/evidence" / "output" / "clause_reference_resolution.csv")
    ref_statuses = Counter(r.get("resolution_status", "") for r in refs)
    allowed_ref_statuses = {"external_clause_resolved_to_spec", "internal_clause_resolved_exact",
                            "broken_local_target_absent_from_source"}
    unknown_refs = [s for s in ref_statuses if s not in allowed_ref_statuses]
    if unknown_refs:
        errors.append("unknown clause-reference statuses: " + ", ".join(unknown_refs))

    expected_category_counts = Counter(r.get("primary_category", "") for r in classes)
    expected_evidence_counts = Counter(r.get("evidence_level", "") for r in checked_rows)
    group_summary = {r["group_id"]: int(r["member_count"]) for r in csv_dicts(args.out / "comparison_group_summary.csv")}
    group_counts = Counter(r["group_id"] for r in memberships)
    group_summary_ok = group_counts == Counter(group_summary)
    if not group_summary_ok:
        errors.append("comparison group summary membership counts do not match membership table")
    procedure_clause_ids = set()
    for row in procedures:
        procedure_clause_ids.update(filter(None, row.get("direct_procedure_clause_nums", "").split(";")))
        procedure_clause_ids.update(filter(None, row.get("inherited_parent_clause_nums", "").split(";")))
    missing_procedure_clauses = sorted(procedure_clause_ids - known_clause_nums)
    if missing_procedure_clauses:
        errors.append("procedure descriptions cite clause IDs absent from lookup: " + ", ".join(missing_procedure_clauses[:20]))
    report = {
        "inventory_candidate_count": len(source_candidates),
        "classification_rows": len(classes),
        "procedure_rows": len(procedures),
        "evidence_packs": len(evidence_by_id),
        "top_k_limit": max_top_k,
        "comparison_group_membership_rows": len(memberships),
        "comparison_group_summary_matches_membership": group_summary_ok,
        "procedure_clause_ids_checked": len(procedure_clause_ids),
        "procedure_clause_ids_missing_from_lookup": missing_procedure_clauses,
        "classification_counts": dict(expected_category_counts),
        "evidence_level_counts": dict(expected_evidence_counts),
        "automated_record_checks": {name: sum(v[name] for v in checks.values()) for name in
            ("classification_rule", "comparison_groups", "procedure_record", "top_k_evidence")},
        "reference_resolution_status_counts": dict(ref_statuses),
        "known_absent_local_reference_targets": sorted({r["target_clause"] for r in refs if r.get("resolution_status") == "broken_local_target_absent_from_source"}),
        "audit_status": "passed" if not errors else "failed",
        "errors": errors,
        "interpretation": "Passed checks establish completeness, consistent application of the project rule, and artifact traceability. The rule recheck repeats the documented deterministic rule; it does not establish expert-validated semantic truth or confirm a specification defect.",
    }
    write_csv(args.out / "candidate_review_checklist.csv", checked_rows)
    (args.out / "quality_audit.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    if errors:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
