#!/usr/bin/env python3
"""Create a conservative, evidence-quoted first-pass draft for scoped rows.

Only rows with a source-scoped JSON description are included. This is a
model-generated interpretation, not a reviewed classification.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "output" / "classification_drafts.csv"
OUT = ROOT / "output" / "assisted_drafts_source_scoped.csv"

# Decisions below are keyed by candidate ID so repeated field names cannot be
# accidentally conflated. Functional = object/content supplied; Operational =
# direct control of execution, timing, coordination, or state.
FUNCTIONAL = {
    "W4-8c9b884f09b3c6fb", "W4-ec203116f9a98a5c", "W4-bb504744423000b8",
    "W4-75c40e9633cc4175", "W4-e3c2d5f42053806f", "W4-fbf41d6ef994f7bb",
    "W4-5bd54d571f57f49c", "W4-6b275c7d1f776049", "W4-7aa9f4012a6f42dc",
    "W4-060520c0db1061bc", "W4-cb1bb42001c402d9", "W4-74ae46c107e493de",
    "W4-8837ce421fa119af", "W4-e26c545aab0d0fb7", "W4-414268c0a31125c8",
    "W4-fb5af2ea30fa0399", "W4-08d22823f5064e1e", "W4-4d35ae72c055d036",
}
OPERATIONAL = {
    "W4-86c15f2319f2051e", "W4-bde7028b8164b9cd", "W4-0804ccdcea49ac61",
    "W4-4c9fa31716cdc1c1", "W4-c3f78dbab3ab8842", "W4-41baa5bab5db4d0a",
    "W4-f8f2d7958b6f7193", "W4-d492d8f1c851875a", "W4-e30c2b829a8d3cc2",
    "W4-a0550304ce3d7387", "W4-258a17e742b7a31e", "W4-2c825d6315a3a2db",
    "W4-40f922f5bd9cb269", "W4-8e0c03cfbe913a55", "W4-89e6ed921936d5bc",
    "W4-c8bfe5607ed9c83b", "W4-d94655577ae4e861", "W4-c6bf244d467f3918",
    "W4-cd75c51a0ebb5124", "W4-78fcef50ad4a9873", "W4-3c1e495f20e408d2",
    "W4-56185a2843f398f1", "W4-d0cc1625a5e5f676", "W4-e11d6fea7586be9f",
    "W4-ef4a6bee56433165", "W4-83eabfe8be2925b2", "W4-6164b4a5e992b258",
}
BOTH = {"W4-e26c545aab0d0fb7", "W4-56185a2843f398f1", "W4-d0cc1625a5e5f676"}

def main():
    rows = list(csv.DictReader(SOURCE.open(encoding="utf-8-sig", newline="")))
    selected = [r for r in rows if r["json_description_status"] == "source-scoped description"]
    assert len(selected) == 45
    output = []
    for r in selected:
        cid = r["candidate_id"]
        if cid in FUNCTIONAL:
            primary = "Functional"
            role = "Operational" if cid in BOTH else "None"
            basis = "The description identifies the information, resource, identity, or object represented by the field."
        elif cid in OPERATIONAL:
            primary = "Operational"
            role = "Functional" if cid in BOTH else "None"
            basis = "The description directly specifies how an action is selected, timed, triggered, coordinated, or performed."
        else:
            raise ValueError(f"Unclassified scoped row: {cid} {r['parameter']}")
        output.append({
            "candidate_id": cid, "structure": r["structure"], "parameter": r["parameter"],
            "purpose_draft": r["json_description"], "procedure_or_function": r["clause"],
            "primary_category_draft": primary, "secondary_role_draft": role,
            "rationale_draft": basis + (" It also contributes to the secondary role because it identifies the security object/algorithm/key whose use it controls." if cid in BOTH else "") + " This interpretation uses the supplied field-scoped description; check it against full clause conditions and the project's intended scope.",
            "evidence_quote": r["json_description"], "source_location": f"TS 38.331 v19.3.0 clause {r['clause']}; {r['source_locations']}",
            "confidence": "medium", "review_status": "Draft; human review required",
            "review_note": "No conflict/ambiguity/redundancy finding inferred from classification alone."
        })
    fields = list(output[0])
    with OUT.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader(); w.writerows(output)
    counts = {name: sum(r["primary_category_draft"] == name for r in output) for name in ("Functional", "Operational")}
    (OUT.with_suffix(".report.json")).write_text(json.dumps({
        "source": str(SOURCE), "output": str(OUT), "row_count": len(output),
        "primary_category_counts": counts, "all_are_unreviewed_drafts": True,
        "scope": "Only the 45 Week 4 indexed candidates with source-scoped supplied JSON descriptions.",
        "method": "Conservative interpretation of field-scoped descriptions under the project definitions; no automated string-only classification was applied.",
        "limitations": ["Not comprehensive: remaining indexed candidates were not classified.",
                        "Human reviewers must verify purposes against full clause text and applicable conditions.",
                        "Classification does not establish a weakness, conflict, ambiguity, or redundancy."]
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"rows": len(output), "categories": counts, "output": str(OUT)}, indent=2))

if __name__ == "__main__":
    main()
