#!/usr/bin/env python3
"""Run the Project J analysis from source documents through reviewed results."""
from __future__ import annotations
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
LOG = RESULTS / "run.log"

def run(label: str, *args: str) -> None:
    print(f"{label}...", flush=True)
    with LOG.open("a", encoding="utf-8") as log:
        log.write(f"\n== {label} ==\n$ {sys.executable} {' '.join(args)}\n")
        log.flush()
        try:
            subprocess.run([sys.executable, *args], cwd=ROOT, stdout=log,
                           stderr=subprocess.STDOUT, check=True)
        except subprocess.CalledProcessError:
            lines = LOG.read_text(encoding="utf-8", errors="replace").splitlines()
            print("The pipeline stopped. Last log lines:")
            print("\n".join(lines[-50:]))
            print("Full log: results/run.log")
            raise
    print("  done", flush=True)

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skip-source-refresh", action="store_true",
                        help="Reuse the parsed TS 38.331 snapshot already on disk")
    parser.add_argument("--browse", action="store_true",
                        help="Also build the optional offline field evidence browser")
    args = parser.parse_args()
    RESULTS.mkdir(exist_ok=True)
    LOG.write_text("Project J pipeline run\n", encoding="utf-8")

    if not args.skip_source_refresh:
        run("Prepare source clauses", "pipeline/prepare/parsing/rebuild_38331_snapshot.py")
    run("Build searchable clause index", "pipeline/prepare/clause_index/lookup.py", "build")
    run("Retrieve field and reference context", "pipeline/retrieve/evidence/build_evidence_packs.py")
    run("Classify and compare parameters", "pipeline/analyze/build_pipeline.py", "--top-k", "8")
    run("Check generated coverage", "pipeline/analyze/audit_outputs.py")
    run("Review Week 9 procedure pilot results", "pipeline/review/build_week9_pilot_review.py")
    run("Review potential weaknesses", "pipeline/review/review_findings.py")
    run("Refresh searchable evidence review", "pipeline/review/build_evidence_review.py")

    if args.browse:
        run("Build linked evidence browser data", "pipeline/retrieve/local_context/evidence.py", "build")
        run("Build field evidence tree", "pipeline/retrieve/browser/build_tree.py")
        run("Export searchable evidence viewer", "pipeline/retrieve/browser/export_evidence.py",
            "--all", "--output", "pipeline/retrieve/browser/output/field_evidence.jsonl",
            "--viewer", "pipeline/retrieve/browser/output/field_evidence.html")

    review_output = ROOT / "pipeline" / "review" / "output"
    week9_output = ROOT / "pipeline" / "review" / "week9_pilot" / "output"
    for source, target in (
        (review_output / "reviewed_findings.csv.gz", RESULTS / "findings.csv.gz"),
        (review_output / "review_report.json", RESULTS / "summary.json"),
        (review_output / "source_audit_findings.json", RESULTS / "source_audit_findings.json"),
        (week9_output / "week9_pilot_findings.csv", RESULTS / "week9_pilot_findings.csv"),
        (week9_output / "week9_pilot_report.json", RESULTS / "week9_pilot_summary.json"),
    ):
        shutil.copy2(source, target)
    print("\nDone. Open results/README.md for the findings; details are in results/run.log.", flush=True)

if __name__ == "__main__":
    main()
