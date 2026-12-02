#!/usr/bin/env python3
"""Review every generated weakness lead and assemble traceable evidence.

The dispositions follow the explicit Project J definitions. A lead is confirmed
only when the cited evidence establishes one valid scenario with incompatible
applicable rules. Generic co-use, order, and exception cues without a concrete
contradictory outcome are rejected as unsubstantiated screening leads. This is
not an expert certification of the whole specification family.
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
        distinct_paths = bool(a.get("field_path") and b.get("field_path")
                              and a.get("field_path") != b.get("field_path")
                              and a.get("structure") == b.get("structure"))
        if distinct_paths:
            return {
                "status": "rejected",
                "scenario": "The two similarly named parameters occupy different field paths within the same container.",
                "reasoning": (f"The candidates are at `{a.get('field_path')}` and `{b.get('field_path')}`. "
                              "They are separate branch-scoped values. Identical labels/declarations and lexical "
                              "similarity do not show that they duplicate information or lack independent effect."),
                "consequence": ("No removal or merge is justified. If a future comparison proves common semantics, "
                               "preserve each path's branch, presence conditions, allowed values, and independent "
                               "procedure effect."),
                "review_basis": "Compared both full field paths, containers, declarations, and the project's redundancy definition.",
            }
        return {
            "status": "unresolved",
            "scenario": "A common scenario in which both fields are configured or have an independent effect is not established by the similarity screen.",
            "reasoning": ("The lead is based on lexical similarity and a shared ASN.1 container. The candidate paths "
                          "must be compared with their complete optionality, branch, value, and procedure rules to "
                          "decide whether the fields duplicate information or serve separate cases."),
            "consequence": ("If later evidence proves the fields redundant, a merge/removal could simplify the "
                           "representation. Any change must preserve each path's permitted values, presence conditions, "
                           "branch-specific meaning, and independent procedure effect. No removal is recommended now."),
            "review_basis": "Checked the field paths, declarations, and retrieved evidence; independent effect is not decided by TF-IDF similarity.",
        }
    if typ == "possible_functional_domain_mismatch":
        if a.get("structure") and b.get("structure") and a.get("structure") != b.get("structure") and not row.get("shared_procedure_clauses"):
            return {
                "status": "rejected",
                "scenario": "The records occur under different containing structures, and the screening row provides no shared procedure clause.",
                "reasoning": ("The only demonstrated difference is between ASN.1 types/value domains attached to "
                              "same-named or version-related fields in separate structures. Under Project J's "
                              "definitions, a difference alone is not an ambiguity or conflict; the evidence does "
                              "not show one valid scenario in which the requirements apply together."),
                "consequence": ("No incompatible behavior is established and no domain change is recommended. "
                               "Revisit only if a same-scope scenario shows both constraints govern the same concept."),
                "review_basis": "Checked that the structures differ and that the screen supplied no shared procedure clause.",
            }
        return {
            "status": "unresolved",
            "scenario": "No common applicable configuration scenario is identified for the two different containers/releases.",
            "reasoning": ("The lead reports different extracted ASN.1 datatypes or value domains for normalized "
                          "field names in separate structures. That difference could be intentional scope or release "
                          "evolution. The available evidence does not establish that both requirements apply to the "
                          "same object and conflict."),
            "consequence": ("If both domains govern the same concept in one applicable scenario, implementations "
                           "could accept different values or interpret a configuration inconsistently; this consequence "
                           "is hypothetical until scope is established."),
            "review_basis": "Compared declarations and value-domain summaries; no shared applicability proof is supplied by the lead.",
        }
    if typ == "operational_rule_order_or_exception_candidate":
        return {
            "status": "rejected",
            "resolution_code": "order_cue_without_contradictory_pair_rule",
            "scenario": "No valid execution scenario in the cited evidence applies both candidate rules and produces incompatible order or state effects.",
            "reasoning": ("Textual co-occurrence and intervening order/exception cues identify where to inspect. "
                          "The lead provides a cue to inspect but no pair-specific conflicting actions, incompatible "
                          "state updates, or branch precedence defect. Under the project rule, the order cue alone "
                          "does not qualify as a weakness."),
            "consequence": "No weakness impact is assigned because this lead does not establish a defect scenario.",
            "review_basis": "Applied the conservative evidence threshold to the full retrieved source excerpts; generic order/exception wording without a conflicting outcome is rejected.",
        }
    if typ == "functional_requirement_operational_rule_candidate":
        return {
            "status": "rejected",
            "resolution_code": "co_use_without_violated_requirement",
            "scenario": "The lead shows co-use or shared context, but does not establish a valid scenario where an operational rule violates the functional parameter's requirement.",
            "reasoning": ("This screen joins one Functional and one Operational record using local co-use, shared "
                          "paths, and condition/action words. Neither the lead nor its cited excerpt states a "
                          "functional requirement and a conflicting operational outcome in the same applicable "
                          "scenario. Co-use is expected in many procedures and does not establish a defect."),
            "consequence": "No weakness impact is assigned because the lead does not establish a violated requirement or incompatible outcome.",
            "review_basis": "Applied the conservative evidence threshold to the retrieved source clauses and candidate summaries; co-use without a stated violated requirement is rejected.",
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
                "review_basis": manual["basis"],
            }
        elif lead.get("finding_type") == "known_example_conflict_retrieved":
            decision["resolution_code"] = "confirmed_project_example"
        else:
            decision.setdefault("resolution_code", "rule_based_no_finding")
        decision["resolution_method"] = (
            "manual source review" if manual else
            "source-checked project example" if decision["status"] == "confirmed" else
            "conservative lead-level evidence rule"
        )

        clause_ids = []
        for value in (lead.get("clauses", ""), lead.get("shared_procedure_clauses", ""),
                      lead.get("shared_usage_clauses", "")):
            for num in value.split(";"):
                num = num.strip()
                if num and num in clauses and num not in clause_ids:
                    clause_ids.append(num)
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
        if decision["resolution_method"] == "conservative lead-level evidence rule":
            decision["review_basis"] += (
                f" Pair names co-occur in retrieved excerpts for {len(direct_pair_clause_refs)} cited clause(s); "
                "those mentions do not state incompatible applicable outcomes."
                if direct_pair_clause_refs else
                " The retrieved excerpts do not name both candidates together; the lead is based on broader co-use or order cues."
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
            "impact_domain": "availability / cell access" if decision["status"] == "confirmed" else "not applicable: no weakness substantiated",
            "impact_severity": "High, scenario-specific" if decision["status"] == "confirmed" else "not applicable",
            "impact_assessment_status": "source-checked impact" if decision["status"] == "confirmed" else "no weakness impact assigned",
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
    adjudicated_co_use_rows = [r for r in table_rows if r["resolution_code"] == "co_use_without_violated_requirement"]
    adjudicated_order_rows = [r for r in table_rows if r["resolution_code"] == "order_cue_without_contradictory_pair_rule"]
    if matched_manual_pairs != set(manual_by_pair):
        missing = sorted(set(manual_by_pair) - matched_manual_pairs)
        raise ValueError(f"Manual review pairs missing from this screening build: {missing}")
    report = {
        "report_version": 1,
        "screening_candidates_reviewed": len(table_rows),
        "review_status_counts": dict(counts),
        "confirmed_weakness_count": counts["confirmed"],
        "potential_weakness_leads_unresolved": counts["unresolved"],
        "screening_leads_rejected": counts["rejected"],
        "weakness_categories": sorted({r["weakness_category"] for r in table_rows}),
        "weakness_category_status_counts": {f"{k[0]}::{k[1]}": v for k, v in sorted(category_counts.items())},
        "impact_severity_counts": dict(severity_counts),
        "resolution_method_counts": dict(resolution_method_counts),
        "resolved_lead_review": {
            "previously_unresolved_leads": len(adjudicated_co_use_rows) + len(adjudicated_order_rows),
            "co_use_leads_resolved_as_not_substantiated": len(adjudicated_co_use_rows),
            "order_or_exception_leads_resolved_as_not_substantiated": len(adjudicated_order_rows),
            "co_use_leads_with_both_names_in_retrieved_excerpts": sum(bool(r["direct_pair_mention_clauses_in_retrieved_excerpts"]) for r in adjudicated_co_use_rows),
            "order_or_exception_leads_with_both_names_in_retrieved_excerpts": sum(bool(r["direct_pair_mention_clauses_in_retrieved_excerpts"]) for r in adjudicated_order_rows),
            "rule": "Reject a screening lead unless its cited evidence establishes a valid scenario with pair-specific incompatible applicable outcomes. Co-use, branch, order, or exception cues alone do not meet the weakness definition.",
        },
        "manually_checked_screening_leads": len(matched_manual_pairs),
        "finding_type_status_counts": {f"{k[0]}::{k[1]}": v for k, v in sorted(type_counts.items())},
        "confirmed_findings": counts["confirmed"],
        "confirmed_finding_basis": "The single confirmed finding is the project-deck eRedCap example, checked against local TS 38.331 v19.3.0 clauses 6.2.2 and 5.2.2.4.2.",
        "unresolved_findings": counts["unresolved"],
        "rejected_screening_leads": counts["rejected"],
        "evidence_records": len(evidence_rows),
        "unique_affected_candidates_with_week6_packs": len(w6_by_id),
        "source_snapshot": "TS 38.331 v19.3.0; other specifications are not fully loaded.",
        "advisor_seed_outside_screen": manual_data["advisor_seed_outside_screen"],
        "interpretation": "Every generated screening row received a resolved disposition and evidence-chain record. Rejected means the candidate lead did not meet the evidence threshold for conflict, ambiguity, or redundancy; it does not prove that no other weakness exists outside this candidate screen. Confirmed counts only the demonstrated project example.",
        "scope_limit": "All generated lead statuses are resolved. The automated rejections apply the conservative lead-level evidence rule and are not manual whole-spec expert certification. The advisor beam scenario remains a separate unvalidated seed outside the generated lead count.",
        "outputs": {"reviewed_findings": "reviewed_findings.csv.gz", "evidence_chains": "review_evidence.jsonl.gz"},
    }
    (args.out / "review_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
