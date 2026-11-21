import csv
import json
from pathlib import Path

csv.field_size_limit(100_000_000)

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent

CLASSIFICATIONS = ROOT / "week7_tool" / "output" / "candidate_classifications.csv"
PROCEDURES = ROOT / "week7_tool" / "output" / "procedure_descriptions.csv"
EVIDENCE = ROOT / "tree_tool" / "output" / "field_evidence.jsonl"
DESTINATION = SCRIPT_DIR / "output" / "parameter_review.csv"


def require_files(*paths):
    missing = [str(path) for path in paths if not path.is_file()]
    if missing:
        raise SystemExit(
            "Required input file(s) not found:\n  " + "\n  ".join(missing)
        )


def read_csv_by_id(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return {
            row["candidate_id"]: row
            for row in csv.DictReader(stream)
        }


def read_evidence(path):
    records = {}
    with path.open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            if not line.strip():
                continue
            record = json.loads(line)
            candidate_id = record.get("candidate_id")
            if not candidate_id:
                raise ValueError(f"{path}:{line_number}: missing candidate_id")
            records[candidate_id] = record
    return records


def source_sort_key(source_id):
    if source_id.startswith("S") and source_id[1:].isdigit():
        return (0, int(source_id[1:]))
    return (1, source_id)


def render_source(packet, source_id):
    source = packet.get("sources", {}).get(source_id)
    if not source:
        return f"[Source {source_id} not found in packet]"

    location = (
        f"{source.get('specification', '')} "
        f"{source.get('clause', '')}, "
        f"lines {source.get('start_line', '?')}-{source.get('end_line', '?')}"
    )
    title = source.get("title", "")
    text = source.get("text", "")
    truncated = " [excerpt truncated]" if source.get("text_truncated") else ""
    return f"[{location} — {title}]{truncated}\n{text}".strip()


def render_evidence_roles(packet, roles):
    passages = []
    for item in packet.get("evidence", []):
        if item.get("role") not in roles:
            continue

        header = (
            f"{item.get('role', '')}: {item.get('subject', '')}\n"
            f"{item.get('why', '')}"
        ).strip()
        passage = render_source(packet, item.get("source", ""))
        passages.append(f"{header}\n{passage}".strip())

    return "\n\n".join(passages)


def render_declarations(packet):
    passages = [
        render_source(packet, source_id)
        for source_id in packet.get("declarations", [])
    ]
    return "\n\n".join(passages)


def render_all_sources(packet):
    sources = packet.get("sources", {})
    return "\n\n".join(
        render_source(packet, source_id)
        for source_id in sorted(sources, key=source_sort_key)
    )


def main():
    require_files(CLASSIFICATIONS, PROCEDURES, EVIDENCE)

    classifications = read_csv_by_id(CLASSIFICATIONS)
    procedures = read_csv_by_id(PROCEDURES)
    evidence = read_evidence(EVIDENCE)

    candidate_ids = set(classifications)
    for name, records in (
        ("procedure descriptions", procedures),
        ("field evidence packets", evidence),
    ):
        if set(records) != candidate_ids:
            missing = len(candidate_ids - set(records))
            extra = len(set(records) - candidate_ids)
            raise SystemExit(
                f"{name} do not match classifications: "
                f"{missing} missing, {extra} unexpected candidate IDs"
            )

    field_description_roles = {
        "direct field description",
        "field applicability",
        "nearby field rule",
        "member description",
        "declared type description",
        "linked description",
        "linked rule",
    }
    enclosing_purpose_roles = {"enclosing structure purpose"}

    rows = []
    for candidate_id, classification in classifications.items():
        packet = evidence[candidate_id]
        procedure = procedures[candidate_id]

        rows.append({
            "candidate_id": candidate_id,
            "field": classification.get("field", ""),
            "structure": classification.get("structure", ""),
            "field_path": classification.get("field_path", ""),
            "datatype": classification.get("datatype", ""),
            "scope_status": classification.get("scope_status", ""),
            "primary_category": classification.get("primary_category", ""),
            "classification_confidence": classification.get("confidence", ""),
            "classification_basis": classification.get("classification_basis", ""),
            "operational_cues": classification.get("operational_cues", ""),
            "functional_cues": classification.get("functional_cues", ""),
            "purpose_evidence": classification.get("purpose_evidence", ""),
            "value_domain": classification.get("value_domain", ""),
            "declaration_match": packet.get("declaration_match", ""),
            "declaration": render_declarations(packet),
            "enclosing_purpose": render_evidence_roles(
                packet, enclosing_purpose_roles
            ),
            "field_specific_evidence": render_evidence_roles(
                packet, field_description_roles
            ),
            "procedure_status": procedure.get("procedure_status", ""),
            "procedure_description": procedure.get("procedure_description", ""),
            "procedure_branches_json": json.dumps(
                packet.get("procedure_branches", []), ensure_ascii=False
            ),
            "related_procedures_json": json.dumps(
                packet.get("related_procedures", []), ensure_ascii=False
            ),
            "evidence_gaps_json": json.dumps(
                packet.get("gaps", {}), ensure_ascii=False
            ),
            "all_packet_source_passages": render_all_sources(packet),
        })

    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0]) if rows else ["candidate_id"]
    with DESTINATION.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows):,} parameter rows to {DESTINATION}")


if __name__ == "__main__":
    main()