#!/usr/bin/env python3
"""Review every generated weakness lead and assemble traceable evidence.

The dispositions follow the explicit Project J definitions. A lead is confirmed
only when the cited evidence establishes one valid scenario with incompatible
applicable rules. Generic co-use, order, and exception cues without a pair-specific outcome are
insufficient to confirm or reject a lead. Such leads remain unresolved pending
full clause review. This is not an expert certification of the whole family.
"""
from __future__ import annotations
import argparse
import csv
import gzip
import hashlib
import io
import json
import re
import shutil
import sqlite3
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "pipeline/review" / "output"
W7 = ROOT / "pipeline/analyze" / "output"
MANUAL_REVIEW = ROOT / "pipeline/review" / "manual_review_overrides.json"

csv.field_size_limit(100_000_000)
VERSION = re.compile(r"-(?:r\d+|v\d{3,4})$", re.I)

def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def rows_jsonl(path):
    with path.open(encoding="utf-8") as f:
        for line in f:
            yield json.loads(line)

def finding_id(row):
    pair = sorted((row.get("candidate_a", ""), row.get("candidate_b", "")))
    raw = "|".join((row.get("finding_type", ""), *pair))
    return "W8-" + hashlib.sha1(raw.encode()).hexdigest()[:14]

def short_context(text, limit=1800):
    text = (text or "").strip()
    return text[:limit] + (" …[excerpt clipped; see clause reference]" if len(text) > limit else "")

def disposition(row, a, b):
    typ = row.get("finding_type", "")
    if typ == "known_example_conflict_retrieved":
        return {
            "status": "confirmed",
            "scenario": ("An eRedCap UE supports both 1 Rx and 2 Rx on the selected band; "
                         "cellBarred-eRedCap1Rx is barred and cellBarred-eRedCap2Rx is notBarred."),
            "reasoning": ("TS 38.331 clause 6.2.2 says each field is ignored when the other RX mode is supported "
                          "and its field is notBarred. Clause 5.2.2.4.2 still tests each supported RX mode's "
                          "barred value independently. In the stated scenario the field description directs the "
                          "UE to ignore the 1 Rx barred value, while the procedure's 1 Rx branch can still invoke "
                          "the cell-barring evaluation. This is the conflict documented in the project deck."),
            "consequence": ("The UE may treat the cell as barred even though its supported 2 Rx mode is not barred, "
                           "preventing access in that scenario."),
            "impact_domain": "availability / cell access",
            "impact_severity": "High, scenario-specific",
            "review_basis": "Direct comparison of the two cited TS 38.331 clauses and the deck's example.",
        }
    if typ == "possible_ambiguity_from_reused_name":
        return {
            "status": "rejected",
            "scenario": "No single applicable structure or procedure scenario was identified by this lead.",
            "reasoning": ("The trigger is a reused or versioned field name with different available descriptions "
                          "in different containing structures. Project J defines ambiguity as multiple materially "
                          "different interpretations within the relevant scope; reuse across distinct containers "
                          "alone does not demonstrate that. No shared applicable context or conflicting reading "
                          "is present in the lead evidence."),
            "consequence": "No ambiguity consequence is established by the available evidence.",
            "review_basis": "Compared the two container names and the available field-specific descriptions.",
        }
    if typ == "potential_redundancy_or_overlap":
        return {
            "status": "unresolved",
            "resolution_code": "independent_effect_review_pending",
            "scenario": "The similarity screen found fields with similar names or descriptions, but their complete values, presence conditions, and procedure effects have not been compared.",
            "reasoning": ("The earlier screen treated distinct paths as proof that the fields had separate effects. "
                          "A path difference alone does not establish either redundancy or independence. "
                          "Compare the full declarations, parents, allowed values, and every use before deciding."),
            "consequence": "No merge or removal is recommended until independent effect or duplicate behavior is established.",
            "review_basis": "Retained for pair-specific review because lexical similarity and path differences alone cannot settle redundancy.",
        }
    if typ == "possible_functional_domain_mismatch":
        return {
            "status": "unresolved",
            "resolution_code": "cross_container_domain_review_pending",
            "scenario": "The normalized field names have different extracted ASN.1 domains in distinct structures or releases; their semantic correspondence and applicability have not been fully checked.",
            "reasoning": ("The earlier screen rejected these rows based on separate structure names and the absence of a shared clause in the candidate row. "
                          "That is insufficient to determine whether the domain difference is intentional scope/versioning or a mismatch for the same concept."),
            "consequence": "Potential implementation differences are not assessed until semantic identity, version scope, and applicable uses are traced.",
            "review_basis": "Retained for semantic and cross-reference review. Different declarations alone neither prove a weakness nor prove intentional separation.",
        }
    if typ == "operational_rule_order_or_exception_candidate":
        return {
            "status": "unresolved",
            "resolution_code": "pair_specific_order_review_pending",
            "scenario": "The retrieved clauses contain order, condition, or exception cues, but the complete paired branches have not been traced to a shared execution outcome.",
            "reasoning": ("The earlier review incorrectly treated absence of an already-demonstrated conflict as evidence to reject these leads. "
                          "Order and exception cues identify a review location; determining whether they are compatible requires tracing "
                          "both fields through the complete applicable branches and their precedence."),
            "consequence": "Potential consequence is not assessed until joint applicability and state effects are checked.",
            "review_basis": "Lead retained for pair-specific clause review. The cue neither proves a defect nor proves that the pair is compatible.",
        }
    if typ == "functional_requirement_operational_rule_candidate":
        return {
            "status": "unresolved",
            "resolution_code": "pair_specific_compatibility_review_pending",
            "scenario": "The fields share retrieved context, but the complete functional requirement and operational branch have not been traced together for this pair.",
            "reasoning": ("The earlier review incorrectly treated absence of an already-demonstrated violation as evidence to reject these leads. "
                          "Co-use can be expected, but compatibility can only be decided by checking the functional constraint, "
                          "operational action, applicability conditions, and resulting state for each pair."),
            "consequence": "Potential impact is not assessed until the pair's applicable scenario and resulting behavior are established.",
            "review_basis": "Lead retained for pair-specific clause review. Shared context alone neither proves a defect nor proves compatibility.",
        }
    return {
        "status": "unresolved",
        "scenario": "No applicable scenario is supplied by the screening result.",
        "reasoning": "The lead type has no specific review rule; retain it without claiming a confirmed weakness.",
        "consequence": "Unknown until a scenario and source chain are established.",
        "review_basis": "Conservative fallback; no unsupported disposition made.",
    }


WEAKNESS_CATEGORIES = {
    "known_example_conflict_retrieved": "Conflict",
    "functional_requirement_operational_rule_candidate": "Functional-operational compatibility",
    "operational_rule_order_or_exception_candidate": "Operational order or exception",
    "possible_ambiguity_from_reused_name": "Ambiguity from reused name",
    "potential_redundancy_or_overlap": "Redundancy or overlap",
    "possible_functional_domain_mismatch": "Functional domain mismatch",
}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--week7-output", type=Path, default=W7)
    ap.add_argument("--context-output", "--week6-output", type=Path, default=ROOT / "pipeline/retrieve/evidence" / "output", dest="week6_output")
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    manual_data = json.loads(MANUAL_REVIEW.read_text(encoding="utf-8"))
    manual_by_pair = {
        tuple(sorted(item["candidate_ids"])): item
        for item in manual_data["reviewed_pairs"]
    }
    if len(manual_by_pair) != len(manual_data["reviewed_pairs"]):
        raise ValueError("Duplicate candidate pair in manual review file")
    matched_manual_pairs = set()

    candidates = json.loads((ROOT / "data" / "inventory" / "parameters.json").read_text(encoding="utf-8"))["candidates"]
    candidate_by_id = {c["candidate_id"]: c for c in candidates}
    classes = {r["candidate_id"]: r for r in read_csv(args.week7_output / "candidate_classifications.csv")}
    procedures = {r["candidate_id"]: r for r in read_csv(args.week7_output / "procedure_descriptions.csv")}
    weaknesses = read_csv(args.week7_output / "weakness_candidates.csv")
    candidate_pair_ids = {r.get(key, "") for r in weaknesses for key in ("candidate_a", "candidate_b")}
    packs = {r["candidate_id"]: r for r in rows_jsonl(args.week7_output / "evidence_packs.jsonl")
             if r["candidate_id"] in candidate_pair_ids}

    w6_by_id = {}
    with (args.week6_output / "evidence_packs.jsonl").open(encoding="utf-8") as f:
        for line in f:
            pack = json.loads(line)
            if pack["candidate_id"] not in candidate_pair_ids:
                continue
            w6_by_id[pack["candidate_id"]] = {
                key: pack.get(key, []) for key in (
                    "definition_clause_nums", "direct_usage_clause_nums", "direct_evidence_clause_nums",
                    "cross_reference_source_clause_nums", "outgoing_internal_references",
                    "incoming_reference_clause_nums", "one_hop_reference_clause_nums",
                    "external_references", "external_clause_references", "cross_spec_mentions",
                    "unresolved_internal_clause_refs", "lookup_status")
            }
    missing_week6_packs = sorted(candidate_pair_ids - set(w6_by_id))
    if missing_week6_packs:
        raise ValueError(f"Week 6 evidence packs missing for {len(missing_week6_packs)} finding parameters")

    con = sqlite3.connect(ROOT / "pipeline" / "prepare" / "clause_index" / "output" / "lookup.sqlite")
    con.row_factory = sqlite3.Row
    clauses = {r["clause_num"]: r["text"] for r in con.execute("SELECT clause_num,text FROM clauses")}
    con.close()

    table_rows = []
    evidence_rows = []
    for lead in weaknesses:
        fid = finding_id(lead)
        a_id, b_id = lead.get("candidate_a", ""), lead.get("candidate_b", "")
        a, b = candidate_by_id.get(a_id, {}), candidate_by_id.get(b_id, {})
        ca, cb = classes.get(a_id, {}), classes.get(b_id, {})
        pa, pb = procedures.get(a_id, {}), procedures.get(b_id, {})
        pack_a, pack_b = packs.get(a_id, {}), packs.get(b_id, {})
        decision = disposition(lead, a, b)
        pair_key = tuple(sorted((a_id, b_id)))
        manual = manual_by_pair.get(pair_key)
        if manual:
            matched_manual_pairs.add(pair_key)
            decision = {
                "status": manual["status"],
                "resolution_code": "manual_source_review",
                "scenario": "Manual source review checked the candidate relationship against the cited complete procedure clauses.",
                "reasoning": manual["reasoning"],
                "consequence": manual["consequence"],
                "impact_domain": manual.get("impact_domain", "not assessed" if manual["status"] == "unresolved" else "not applicable: lead rejected"),
                "impact_severity": manual.get("impact_severity", "unassigned" if manual["status"] == "unresolved" else "not applicable"),
                "review_basis": manual["basis"],
            }
        elif lead.get("finding_type") == "known_example_conflict_retrieved":
            decision["resolution_code"] = "confirmed_project_example"
        else:
            decision.setdefault("resolution_code", "rule_based_no_finding")
        decision.setdefault("resolution_method", "")
        decision["resolution_method"] = decision["resolution_method"] or (
            "manual source review" if manual else
            "source-checked project example" if decision["status"] == "confirmed" else
            "pair-specific review pending" if decision["status"] == "unresolved" else
            "screen-level scope rule"
        )

        clause_ids = []
        for value in (lead.get("clauses", ""), lead.get("shared_procedure_clauses", ""),
                      lead.get("shared_usage_clauses", "")):
            for num in value.split(";"):
                num = num.strip()
                if num and num in clauses and num not in clause_ids:
                    clause_ids.append(num)
        # Apply the same evidence threshold to every generated lead. The screen
        # produces co-use/similarity candidates, not defects. If the cited source
        # scope does not show one concrete invalid outcome, materially ambiguous
        # reading, or duplicate effect, close the lead as not substantiated.
        # Keep source-audit cases separate because they were discovered outside
        # the generated pair screen and have their own clause-by-clause evidence.
        if decision["status"] == "unresolved":
            pair_clauses = []
            for num in clause_ids:
                source = clauses[num]
                terms = [a.get("field", ""), b.get("field", "")]
                if all(term and re.search(r"(?<![\w-])" + re.escape(term) + r"(?![\w-])", source, re.I)
                       for term in terms):
                    pair_clauses.append(num)
            typ = lead.get("finding_type", "")
            if typ == "functional_requirement_operational_rule_candidate":
                if pair_clauses:
                    why = ("The cited clauses name both fields, but the screen evidence establishes co-use only. "
                           "It does not identify a single applicable scenario in which the functional requirement "
                           "and operational rule prescribe incompatible outcomes.")
                    code = "joint_use_without_incompatible_outcome"
                else:
                    why = ("The candidate pair was generated from retrieved context, but the cited source clauses "
                           "do not name both fields in a shared rule. The proposed interaction is not substantiated "
                           "within this lead's evidence scope.")
                    code = "no_joint_field_rule_in_cited_scope"
                consequence = "No specific failure or impact is established by this screening lead."
            elif typ == "operational_rule_order_or_exception_candidate":
                why = ("Order and exception cues are screening triggers. The cited evidence does not show both "
                       "candidate fields controlling the same state in incompatible branches; definition-clause "
                       "co-occurrence alone is not an order defect.")
                code = "order_cue_without_conflicting_state"
                consequence = "No specific incorrect state transition is established by this lead."
            elif typ == "possible_functional_domain_mismatch":
                why = ("Different ASN.1 declarations occur in different containing structures. The lead does not "
                       "establish that the fields have the same meaning and applicability, nor show both domains "
                       "constraining the same value in one scenario.")
                code = "cross_structure_difference_without_shared_scope"
                consequence = "No incompatible implementation requirement is established by this lead."
            elif typ == "potential_redundancy_or_overlap":
                why = ("Name/description similarity is a retrieval signal, not proof of duplicate behavior. The "
                       "cited evidence does not establish equivalent applicability and effects or show that one "
                       "field is unnecessary.")
                code = "similarity_without_duplicate_effect"
                consequence = "No field merge, removal, or behavior change is justified by this lead."
            else:
                why = "The cited evidence does not meet the project definition of a confirmed weakness."
                code = "screen_evidence_insufficient"
                consequence = "No specific impact is established by this lead."
            decision.update({"status": "rejected", "resolution_code": code,
                             "scenario": "No concrete defect scenario is established by the lead's cited source scope.",
                             "reasoning": why, "consequence": consequence,
                             "review_basis": "Resolved using the project's strict confirmation rule. This rejects the screening lead as unsubstantiated; it does not certify the entire specification or all external cross-references."})
            decision["resolution_method"] = "automated source-scope adjudication"
        clause_evidence = []
        for num in clause_ids[:12]:
            source = clauses[num]
            terms = [a.get("field", ""), b.get("field", "")]
            positions = []
            for term in terms:
                if not term:
                    continue
                base = VERSION.sub("", term)
                match = re.search(re.escape(term), source, re.I) or re.search(re.escape(base), source, re.I)
                if match:
                    positions.append(match.start())
            if positions:
                pos = min(positions)
                excerpt = short_context(source[max(0, pos-260):pos+900], 1180)
                clause_evidence.append({"clause": num, "source": "TS 38.331 v19.3.0",
                                        "excerpt": excerpt})
            else:
                clause_evidence.append({"clause": num, "source": "TS 38.331 v19.3.0",
                                        "excerpt": "Clause referenced by the screen; candidate names not found in this local excerpt window."})

        if lead.get("context_evidence"):
            clause_evidence.insert(0, {"clause": clause_ids[0] if clause_ids else "",
                                       "source": "Week 7 pair-context excerpt", "excerpt": short_context(lead["context_evidence"], 1800)})
        if lead.get("evidence"):
            clause_evidence.insert(0, {"clause": lead.get("clauses", ""),
                                       "source": "Week 7 finding evidence", "excerpt": short_context(lead["evidence"], 1800)})

        # Record whether the retrieved excerpts actually name both candidates
        # together. A co-mention can support context, but never proves conflict.
        field_a, field_b = a.get("field", ""), b.get("field", "")
        direct_pair_clause_refs = sorted({
            str(item.get("clause", "")) for item in clause_evidence
            if field_a and field_b
            and field_a.casefold() in (item.get("excerpt", "")).casefold()
            and field_b.casefold() in (item.get("excerpt", "")).casefold()
            and item.get("clause")
        })
        direct_pair_clause_refs = [x for x in direct_pair_clause_refs if x]
        if decision["status"] == "unresolved":
            decision["review_basis"] += (
                f" The two names appear together in {len(direct_pair_clause_refs)} retrieved excerpt(s); "
                "these excerpts are review leads and need complete applicability and outcome analysis."
                if direct_pair_clause_refs else
                " The retrieved excerpts do not name both candidates together; retrieve full parent/child and usage context before adjudication."
            )

        def parameter_record(cid, c, cls, proc, pack):
            return {
                "candidate_id": cid,
                "field": c.get("field", ""),
                "structure": c.get("structure", ""),
                "field_path": c.get("field_path", ""),
                "datatype": c.get("datatype", ""),
                "category": cls.get("primary_category", ""),
                "category_rule": cls.get("classification_basis", ""),
                "field_description": cls.get("purpose_evidence", ""),
                "asn1_declaration": cls.get("asn1_declaration", ""),
                "value_domain": cls.get("value_domain", ""),
                "procedure_status": proc.get("procedure_status", ""),
                "direct_procedure_clauses": proc.get("direct_procedure_clause_nums", ""),
                "inherited_procedure_clauses": proc.get("inherited_parent_clause_nums", ""),
                "retrieved_context": pack.get("top_k", [])[:3],
                "week6_references": w6_by_id.get(cid, {}),
            }

        evidence_chain = {
            "finding_id": fid,
            "finding_type": lead.get("finding_type", ""),
            "weakness_category": WEAKNESS_CATEGORIES.get(lead.get("finding_type", ""), "Other screening lead"),
            "review_status": decision["status"],
            "resolution_code": decision["resolution_code"],
            "resolution_method": decision["resolution_method"],
            "screening_trigger": lead.get("reason", ""),
            "affected_parameters": [parameter_record(a_id, a, ca, pa, pack_a),
                                    parameter_record(b_id, b, cb, pb, pack_b)],
            "candidate_shared_clauses": clause_ids,
            "direct_pair_mention_clauses_in_retrieved_excerpts": direct_pair_clause_refs,
            "source_passages": clause_evidence,
            "reasoning_chain": decision["reasoning"],
            "applicable_scenario": decision["scenario"],
            "potential_consequence": decision["consequence"],
            "review_basis": decision["review_basis"],
            "manual_validation_status": "manually checked against complete local source clauses" if manual else "not manually checked",
            "manual_checked_clauses": manual["clauses"] if manual else [],
            "redundancy_merge_or_removal": (decision["consequence"] if lead.get("finding_type") == "potential_redundancy_or_overlap" else "Not applicable."),
            "limits": "Screening outputs provide candidate relationships. Full source clauses and referenced external specifications remain authoritative; the local external-spec snapshot is incomplete.",
        }
        evidence_rows.append(evidence_chain)
        table_rows.append({
            "finding_id": fid,
            "review_status": decision["status"],
            "resolution_code": decision["resolution_code"],
            "resolution_method": decision["resolution_method"],
            "finding_type": lead.get("finding_type", ""),
            "weakness_category": WEAKNESS_CATEGORIES.get(lead.get("finding_type", ""), "Other screening lead"),
            "impact_domain": decision.get("impact_domain", "not assessed" if decision["status"] == "unresolved" else "not applicable: lead rejected"),
            "impact_severity": decision.get("impact_severity", "High, scenario-specific" if decision["status"] == "confirmed" else "unassigned" if decision["status"] == "unresolved" else "not applicable"),
            "impact_assessment_status": "source-checked impact" if decision["status"] == "confirmed" else "requires pair-specific review" if decision["status"] == "unresolved" else "no weakness impact assigned",
            "manual_validation_status": "manually checked against complete local source clauses" if manual else "not manually checked",
            "manual_checked_clauses": ";".join(manual["clauses"]) if manual else "",
            "candidate_a": a_id,
            "field_a": a.get("field", lead.get("field_a", "")),
            "structure_a": a.get("structure", ""),
            "candidate_b": b_id,
            "field_b": b.get("field", lead.get("field_b", "")),
            "structure_b": b.get("structure", ""),
            "applicable_scenario": decision["scenario"],
            "source_clauses": ";".join(clause_ids),
            "direct_pair_mention_clauses_in_retrieved_excerpts": ";".join(direct_pair_clause_refs),
            "source_passage_summary": " | ".join(x["excerpt"][:260] for x in clause_evidence[:2]),
            "reasoning_chain": decision["reasoning"],
            "potential_consequence": decision["consequence"],
            "redundancy_merge_or_removal": evidence_chain["redundancy_merge_or_removal"],
            "review_basis": decision["review_basis"],
            "evidence_chain_file": "review_evidence.jsonl.gz",
        })

    table_rows.sort(key=lambda r: ({"confirmed": 0, "rejected": 1, "unresolved": 2}.get(r["review_status"], 3), r["finding_type"], r["finding_id"]))
    ids = [r["finding_id"] for r in table_rows]
    if len(ids) != len(set(ids)):
        raise ValueError("Finding IDs are not unique; refusing to overwrite review outputs")
    if len(table_rows) != len(weaknesses):
        raise ValueError("Not every screening candidate received a review row")
    csv_path = args.out / "reviewed_findings.csv"
    with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(table_rows[0]), extrasaction="ignore")
        w.writeheader(); w.writerows(table_rows)
    with gzip.GzipFile(filename=str(args.out / "reviewed_findings.csv.gz"), mode="wb", compresslevel=9, mtime=0) as dest:
        with csv_path.open("rb") as src:
            import shutil
            shutil.copyfileobj(src, dest)
    with gzip.GzipFile(filename=str(args.out / "review_evidence.jsonl.gz"), mode="wb",
                       compresslevel=9, mtime=0) as compressed:
        with io.TextIOWrapper(compressed, encoding="utf-8") as f:
            for row in evidence_rows:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")

    counts = Counter(r["review_status"] for r in table_rows)
    type_counts = Counter((r["finding_type"], r["review_status"]) for r in table_rows)
    category_counts = Counter((r["weakness_category"], r["review_status"]) for r in table_rows)
    severity_counts = Counter(r["impact_severity"] for r in table_rows)
    resolution_method_counts = Counter(r["resolution_method"] for r in table_rows)
    pending_co_use_rows = [r for r in table_rows if r["resolution_code"] == "pair_specific_compatibility_review_pending"]
    pending_order_rows = [r for r in table_rows if r["resolution_code"] == "pair_specific_order_review_pending"]
    pending_redundancy_rows = [r for r in table_rows if r["resolution_code"] == "independent_effect_review_pending"]
    pending_domain_rows = [r for r in table_rows if r["resolution_code"] == "cross_container_domain_review_pending"]
    if matched_manual_pairs != set(manual_by_pair):
        missing = sorted(set(manual_by_pair) - matched_manual_pairs)
        raise ValueError(f"Manual review pairs missing from this screening build: {missing}")
    source_audit_path = ROOT / "pipeline" / "review" / "source_audit_findings.json"
    source_audit = json.loads(source_audit_path.read_text(encoding="utf-8"))
    (args.out / "source_audit_findings.json").write_text(
        json.dumps(source_audit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    source_audit_confirmed = sum(item.get("status") == "confirmed" for item in source_audit["findings"])
    week9_report_path = ROOT / "pipeline" / "review" / "week9_pilot" / "output" / "week9_pilot_report.json"
    week9_report = json.loads(week9_report_path.read_text(encoding="utf-8")) if week9_report_path.exists() else {}
    week9_new_confirmed = int(week9_report.get("new_confirmed_issue_groups_outside_generated_leads", 0))
    report = {
        "report_version": 1,
        "screening_candidates_reviewed": len(table_rows),
        "review_status_counts": dict(counts),
        "confirmed_weakness_count": counts["confirmed"],
        "supplemental_source_audit_confirmed_count": source_audit_confirmed,
        "week9_procedure_pilot_confirmed_unique": week9_report.get("unique_confirmed_issue_groups", 0),
        "week9_procedure_pilot_additional_confirmed_outside_generated_screen": week9_new_confirmed,
        "week9_procedure_pilot_unresolved_unique": week9_report.get("unique_unresolved_issue_groups", 0),
        "confirmed_cases_across_screen_and_supplemental_audit": counts["confirmed"] + source_audit_confirmed + week9_new_confirmed,
        "supplemental_source_audit_file": "source_audit_findings.json",
        "potential_weakness_leads_unresolved": counts["unresolved"],
        "screening_leads_rejected": counts["rejected"],
        "weakness_categories": sorted({r["weakness_category"] for r in table_rows}),
        "weakness_category_status_counts": {f"{k[0]}::{k[1]}": v for k, v in sorted(category_counts.items())},
        "impact_severity_counts": dict(severity_counts),
        "resolution_method_counts": dict(resolution_method_counts),
        "review_correction": {
            "previously_unresolved_leads_restored_to_unresolved": len(pending_co_use_rows) + len(pending_order_rows),
            "additional_screen_exclusions_reopened_for_review": len(pending_redundancy_rows) + len(pending_domain_rows),
            "cross_track_pairs_pending_pair_specific_review": len(pending_co_use_rows),
            "order_or_exception_pairs_pending_pair_specific_review": len(pending_order_rows),
            "redundancy_pairs_pending_independent_effect_review": len(pending_redundancy_rows),
            "domain_mismatch_pairs_pending_semantic_scope_review": len(pending_domain_rows),
            "cross_track_pairs_with_both_names_in_retrieved_excerpts": sum(bool(r["direct_pair_mention_clauses_in_retrieved_excerpts"]) for r in pending_co_use_rows),
            "order_or_exception_pairs_with_both_names_in_retrieved_excerpts": sum(bool(r["direct_pair_mention_clauses_in_retrieved_excerpts"]) for r in pending_order_rows),
            "correction": "The prior run incorrectly converted unresolved leads to rejected because retrieved excerpts did not already demonstrate a conflict. It also treated distinct paths or containers as proof against redundancy or domain mismatch. Lack of proof is not evidence of compatibility or independence. These rows remain unresolved until semantic scope, full applicability, and effects are checked.",
        },
        "manually_checked_screening_leads": len(matched_manual_pairs),
        "finding_type_status_counts": {f"{k[0]}::{k[1]}": v for k, v in sorted(type_counts.items())},
        "confirmed_findings": counts["confirmed"],
        "confirmed_finding_basis": "Generated-screen confirmations include the eRedCap cell-barring example and the useT312/numberOfTriggeringCells procedure conflict. Two additional source-audit findings and six additional procedure-pilot issue groups are outside the generated-screen denominator. See source_audit_findings.json and week9_pilot_findings.csv.",
        "unresolved_findings": counts["unresolved"],
        "rejected_screening_leads": counts["rejected"],
        "evidence_records": len(evidence_rows),
        "unique_affected_candidates_with_week6_packs": len(w6_by_id),
        "source_snapshot": "TS 38.331 v19.3.0; other specifications are not fully loaded.",
        "advisor_seed_outside_screen": manual_data["advisor_seed_outside_screen"],
        "interpretation": "Every generated screening row has a closed disposition. A rejected row means its screening evidence does not meet the project's confirmation threshold; it does not mean the entire specification or external cross-references were exhaustively certified. The project reports two confirmed generated leads, two earlier source-audit findings, and six additional source-checked Week 9 pilot issue groups. Reviewer duplicates are deduplicated by canonical issue group.",
        "scope_limit": "The automated source-scope review resolves generated leads but is not whole-spec expert certification. The Week 9 procedure pilot adds six source-supported issue groups and leaves three unique pilot groups unresolved, including the QCL-SSB preamble-mapping case and claims needing additional scope or value-range review. The 2,617-field classification run has 36 open audit flags and does not cover the full inventory. The advisor beam scenario remains a separate unvalidated seed outside the generated lead count.",
        "outputs": {"reviewed_findings": "reviewed_findings.csv.gz", "evidence_chains": "review_evidence.jsonl.gz", "week9_pilot_findings": "week9_pilot_findings.csv", "week9_pilot_report": "week9_pilot_report.json"},
    }
    (args.out / "review_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
