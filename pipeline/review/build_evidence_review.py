#!/usr/bin/env python3
"""Refresh the searchable field evidence review with current procedure context."""
from __future__ import annotations

import base64
import csv
import gzip
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
HTML = ROOT / "results" / "evidence_review.html"
PROCEDURES = ROOT / "pipeline" / "analyze" / "output" / "procedure_descriptions.csv.gz"


def main() -> None:
    csv.field_size_limit(50_000_000)
    page = HTML.read_text(encoding="utf-8")
    data_match = re.search(
        r'(<script type="application/octet-stream" id="data">)(.*?)(</script>)',
        page,
        re.DOTALL,
    )
    if not data_match:
        raise SystemExit(f"Could not find embedded review data in {HTML}")

    baseline = gzip.decompress(base64.b64decode(data_match.group(2))).decode("utf-8")
    records = [json.loads(line) for line in baseline.splitlines() if line.strip()]
    procedures = {}
    with gzip.open(PROCEDURES, "rt", encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            procedures[row["candidate_id"]] = row["procedure_description"]
    missing = {record["candidate_id"] for record in records} - set(procedures)
    if len(records) != 6968 or len(procedures) != len(records) or missing:
        raise SystemExit(
            f"Record mismatch: review={len(records)}, procedures={len(procedures)}, "
            f"missing={len(missing)}"
        )
    for record in records:
        record["current_procedure_description"] = procedures[record["candidate_id"]]

    payload = base64.b64encode(
        gzip.compress("\n".join(json.dumps(row, ensure_ascii=False) for row in records)
                      .encode("utf-8"), compresslevel=9, mtime=0)
    ).decode("ascii")
    page = page[:data_match.start(2)] + payload + page[data_match.end(2):]
    page = page.replace("CS211 · v5 field evidence review", "Project J · field evidence review")
    page = page.replace("V5 field evidence review", "Field evidence review")
    page = page.replace("Current Week 7 procedure text", "Current procedure context")
    HTML.write_text(page, encoding="utf-8")
    print(f"Updated {HTML} with {len(records):,} parameter records and current procedure context")


if __name__ == "__main__":
    main()
