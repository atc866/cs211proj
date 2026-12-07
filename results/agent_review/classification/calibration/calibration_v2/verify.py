#!/usr/bin/env python3
"""Check classification coverage and exact quotes, then write a comparison CSV."""

import argparse
import csv
import itertools
import json
from pathlib import Path


CATEGORIES = {"functional", "operational"}
INSUFFICIENT = "insufficient_evidence"
RESULT_KEYS = {"candidate_id"} | {
    f"{role}_{field}"
    for role, field in itertools.product(
        ("primary", "secondary"), ("category", "rationale", "source", "quote")
    )
}
SUMMARY_COLUMNS = ("primary_category", "secondary_category", "primary_rationale",
                   "primary_source", "primary_quote", "secondary_rationale",
                   "secondary_source", "secondary_quote")


def index_rows(path):
    rows = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{path.name}: expected a nonempty JSON array")
    indexed = {}
    for row in rows:
        candidate_id = row.get("candidate_id") if isinstance(row, dict) else None
        if not isinstance(candidate_id, str) or not candidate_id.strip():
            raise ValueError(f"{path.name}: every row needs a candidate_id")
        if candidate_id in indexed:
            raise ValueError(f"{path.name}: repeated candidate ID {candidate_id}")
        indexed[candidate_id] = row
    return indexed


def validate_role(row, role, sources):
    category, rationale, source, quote = (
        row[f"{role}_{field}"] for field in ("category", "rationale", "source", "quote")
    )
    if role == "secondary" and category is None:
        if any(value is not None for value in (rationale, source, quote)):
            raise ValueError("unused secondary fields must all be null")
        return
    allowed = CATEGORIES | {INSUFFICIENT} if role == "primary" else CATEGORIES
    if not isinstance(category, str) or category not in allowed:
        raise ValueError(f"invalid {role} category")
    if not isinstance(rationale, str) or not rationale.strip():
        raise ValueError(f"missing {role} rationale")
    if category == INSUFFICIENT and source is None and quote is None:
        return
    if not isinstance(source, str) or source not in sources:
        raise ValueError(f"{role} source is not available for this candidate: {source}")
    if not isinstance(quote, str) or not quote.strip() or quote not in sources[source]["text"]:
        raise ValueError(f"{role} quote is not an exact substring of {source!r}")


def validate_results(path, candidates):
    results = index_rows(path)
    missing = candidates.keys() - results.keys()
    extra = results.keys() - candidates.keys()
    if missing or extra:
        raise ValueError(f"{path.name}: missing {sorted(missing)}, unexpected {sorted(extra)}")

    errors = []
    for candidate_id, row in results.items():
        try:
            if row.keys() != RESULT_KEYS:
                raise ValueError("incorrect result fields")
            primary = row["primary_category"]
            secondary = row["secondary_category"]
            if secondary is not None and primary in (secondary, INSUFFICIENT):
                raise ValueError("secondary category requires a different, resolved primary")
            for role in ("primary", "secondary"):
                validate_role(row, role, candidates[candidate_id]["sources"])
        except ValueError as exc:
            errors.append(f"{path.name} / {candidate_id}: {exc}")
    if errors:
        raise ValueError("\n".join(errors))
    return results


def write_comparison(path, candidates, runs):
    columns = ["candidate_id", "structure", "field_path", "primary_agreement"]
    columns.extend(f"{run}_{column}" for run in runs for column in SUMMARY_COLUMNS)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        for candidate_id, candidate in candidates.items():
            decisions = {run: rows[candidate_id] for run, rows in runs.items()}
            agreement = len({decision["primary_category"] for decision in decisions.values()}) == 1
            row = {key: candidate[key] for key in ("candidate_id", "structure", "field_path")}
            row["primary_agreement"] = "yes" if agreement else "no"
            for run, decision in decisions.items():
                for column in SUMMARY_COLUMNS:
                    value = decision[column]
                    if column.endswith("_source") and value is not None:
                        value = candidate["sources"][value]["locator"]
                    row[f"{run}_{column}"] = value
            writer.writerow(row)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidates", type=Path)
    parser.add_argument("results", type=Path, nargs="+")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        candidates = index_rows(args.candidates)
        if len({path.stem for path in args.results}) != len(args.results):
            raise ValueError("result file names must be distinct")
        runs = {path.stem: validate_results(path, candidates) for path in args.results}
        output = args.output or args.results[0].parent / "comparison.csv"
        if output.resolve() in {path.resolve() for path in [args.candidates, *args.results]}:
            raise ValueError("comparison output must differ from the input files")
        write_comparison(output, candidates, runs)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(1, f"{exc}\n")
    print(f"Validated {len(candidates)} rows per worker across {len(runs)} files.")
    print(f"Comparison: {output}")


if __name__ == "__main__":
    main()
