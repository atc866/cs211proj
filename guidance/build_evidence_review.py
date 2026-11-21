#!/usr/bin/env python3
"""Refresh the guidance field review with current Week 7 procedure text.

The original review data is embedded as compressed JSONL in the HTML artifact.
This rebuild keeps that reviewed baseline and joins the current generated
Week 7 procedure descriptions by candidate ID.
"""
from __future__ import annotations

import base64
import csv
import gzip
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "guidance" / "CS211_V5_Evidence_Review.html"
PROCEDURES = ROOT / "week7_tool" / "output" / "procedure_descriptions.csv.gz"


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
    if len(records) != 6968 or len(procedures) != len(records):
        raise SystemExit(
            f"Record count mismatch: review={len(records)}, procedures={len(procedures)}"
        )
    for record in records:
        record["current_procedure_description"] = procedures[record["candidate_id"]]

    payload = base64.b64encode(
        gzip.compress("\n".join(json.dumps(row, ensure_ascii=False) for row in records)
                      .encode("utf-8"), compresslevel=9, mtime=0)
    ).decode("ascii")
    page = page[:data_match.start(2)] + payload + page[data_match.end(2):]

    hook = "x+=group('Original packet and PDF locators'"
    procedure_panel = (
        "x+=group('Current Week 7 procedure text',"
        "'<pre>'+esc(r.current_procedure_description||'No procedure text available.')+'</pre>');"
    )
    if procedure_panel not in page:
        if hook not in page:
            raise SystemExit("Could not find field detail insertion point in the HTML")
        page = page.replace(hook, procedure_panel + hook, 1)
    HTML.write_text(page, encoding="utf-8")
    print(f"Updated {HTML} with {len(records):,} field records")


if __name__ == "__main__":
    main()
