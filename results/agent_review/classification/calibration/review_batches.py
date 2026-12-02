#!/usr/bin/env python3
"""Read selected pilot evidence columns or validate and merge worker CSVs."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
BATCHES = [f"batch_{index:02}" for index in range(1, 5)]
EVIDENCE_COLUMNS = (
    "candidate_id", "pilot_evidence_group", "structure", "field_path",
    "declaration", "purpose_evidence", "field_specific_evidence",
)
RESULT_COLUMNS = (
    "candidate_id", "primary_category", "secondary_role", "rationale",
    "source_reference", "procedure_lookup",
)
CATEGORIES = {"functional", "operational", "insufficient_evidence"}
csv.field_size_limit(10_000_000)


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        columns = tuple(reader.fieldnames or ())
        rows = list(reader)
    if any(None in row or None in row.values() for row in rows):
        raise ValueError(f"{path.name}: row length differs from the header")
    return columns, rows


def show(path, candidate_id, columns):
    headers, rows = read_csv(path)
    unknown = set(columns) - set(headers)
    if unknown:
        raise ValueError(f"Unknown columns: {', '.join(sorted(unknown))}")
    selected = [row for row in rows if candidate_id is None or row["candidate_id"] == candidate_id]
    if not selected:
        raise ValueError(f"Candidate not found in {path.name}: {candidate_id}")
    for row in selected:
        print(json.dumps({key: row[key] for key in columns}, ensure_ascii=False))


def merge():
    combined = []
    seen = set()
    for batch in BATCHES:
        _, inputs = read_csv(HERE / f"{batch}.csv")
        result_path = HERE / "results" / f"{batch}_classifications.csv"
        headers, results = read_csv(result_path)
        if headers != RESULT_COLUMNS:
            raise ValueError(f"{result_path.name}: expected columns {', '.join(RESULT_COLUMNS)}")
        input_ids = {row["candidate_id"] for row in inputs}
        result_by_id = {row["candidate_id"]: row for row in results}
        if len(inputs) != 25 or len(results) != 25 or len(input_ids) != 25:
            raise ValueError(f"{batch}: expected 25 inputs and 25 results with unique candidate IDs")
        if input_ids != result_by_id.keys() or seen & input_ids:
            raise ValueError(f"{batch}: candidate IDs do not match the assigned batch")
        seen.update(input_ids)
        for row in inputs:
            result = result_by_id[row["candidate_id"]]
            category = result["primary_category"]
            if (category not in CATEGORIES or not result["rationale"].strip()
                    or result["procedure_lookup"] not in {"yes", "no"}
                    or (category != "insufficient_evidence" and not result["source_reference"].strip())):
                raise ValueError(f"{batch}: invalid result for {row['candidate_id']}")
            combined.append({
                "batch": batch,
                "pilot_evidence_group": row["pilot_evidence_group"],
                "structure": row["structure"],
                "field_path": row["field_path"],
                **result,
            })
    path = HERE / "results" / "classifications.csv"
    temp = path.with_suffix(".tmp")
    with temp.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=tuple(combined[0]))
        writer.writeheader()
        writer.writerows(combined)
    temp.replace(path)
    print(f"Wrote {len(combined)} results to {path}")
    print(dict(Counter(row["primary_category"] for row in combined)))
    print(f"Procedure lookups: {sum(row['procedure_lookup'] == 'yes' for row in combined)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(dest="command", required=True)
    read = subcommands.add_parser("show")
    read.add_argument("batch", choices=[f"{batch}.csv" for batch in BATCHES])
    read.add_argument("--id", dest="candidate_id")
    read.add_argument("--columns", nargs="+", default=EVIDENCE_COLUMNS)
    subcommands.add_parser("merge")
    args = parser.parse_args()
    try:
        if args.command == "show":
            show(HERE / args.batch, args.candidate_id, args.columns)
        else:
            merge()
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
