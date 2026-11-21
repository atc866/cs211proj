import base64
import csv
import gzip
import json
import re
from pathlib import Path

csv.field_size_limit(100_000_000)

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent

CLASSIFICATIONS = ROOT / "week7_tool" / "output" / "candidate_classifications.csv"
PROCEDURES = ROOT / "week7_tool" / "output" / "procedure_descriptions.csv"
EVIDENCE = ROOT / "tree_tool" / "output" / "field_evidence.jsonl"
V5_REVIEW = ROOT / "guidance" / "CS211_V5_Evidence_Review.html"
DESTINATION = SCRIPT_DIR / "output" / "parameter_review.csv"

TARGET_V5_STATUS = "Direct support found"


def require_files(*paths):
    missing = [str(path) for path in paths if not path.is_file()]
    if missing:
        raise SystemExit(
            "Required input file(s) not found:\n  " + "\n  ".join(missing)
        )


def read_csv_by_id(path):
    records = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            candidate_id = row["candidate_id"]
            if candidate_id in records:
                raise ValueError(f"{path}: duplicate candidate ID {candidate_id}")
            records[candidate_id] = row
    return records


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
            if candidate_id in records:
                raise ValueError(f"{path}:{line_number}: duplicate candidate ID {candidate_id}")
            records[candidate_id] = record
    return records


def read_v5_review_statuses(path):
    page = path.read_text(encoding="utf-8")
    match = re.search(
        r'<script type="application/octet-stream" id="data">(.*?)</script>',
        page,
        re.DOTALL,
    )
    if not match:
        raise ValueError(f"Could not find embedded review data in {path}")

    content = gzip.decompress(base64.b64decode(match.group(1))).decode("utf-8")
    statuses = {}
    for line_number, line in enumerate(content.splitlines(), start=1):
        if not line.strip():
            continue
        record = json.loads(line)
        candidate_id = record.get("candidate_id")
        if not candidate_id:
            raise ValueError(f"{path}: embedded record {line_number} has no candidate_id")
        if candidate_id in statuses:
            raise ValueError(f"{path}: duplicate embedded candidate ID {candidate_id}")
        statuses[candidate_id] = record.get("status", "")
    return statuses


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


def require_same_ids(reference_ids, name, records):
    if set(records) != reference_ids:
        missing = len(reference_ids - set(records))
        extra = len(set(records) - reference_ids)
        raise SystemExit(
            f"{name} do not match classifications: "
            f"{missing} missing, {extra} unexpected candidate IDs"
        )


def main():
    require_files(CLASSIFICATIONS, PROCEDURES, EVIDENCE, V5_REVIEW)

    classifications = read_csv_by_id(CLASSIFICATIONS)
    procedures = read_csv_by_id(PROCEDURES)
    evidence = read_evidence(EVIDENCE)
    v5_statuses = read_v5_review_statuses(V5_REVIEW)

    candidate_ids = set(classifications)
    require_same_ids(candidate_ids, "procedure descriptions", procedures)
    require_same_ids(candidate_ids, "field evidence packets", evidence)
    require_same_ids(candidate_ids, "V5 review records", v5_statuses)

    selected_ids = {
        candidate_id
        for candidate_id, status in v5_statuses.items()
        if status == TARGET_V5_STATUS
    }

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
        if candidate_id not in selected_ids:
            continue

        packet = evidence[candidate_id]
        procedure = procedures[candidate_id]

        rows.append({
            "candidate_id": candidate_id,
            "field": classification.get("field", ""),
            "structure": classification.get("structure", ""),
            "field_path": classification.get("field_path", ""),
            "datatype": classification.get("datatype", ""),
            "scope_status": classification.get("scope_status", ""),
            "v5_review_status": v5_statuses[candidate_id],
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

    print(
        f"Wrote {len(rows):,} parameters with V5 status "
        f"{TARGET_V5_STATUS!r} to {DESTINATION}"
    )


if __name__ == "__main__":
    main()