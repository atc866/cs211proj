# Project J

Project J looks for possible weaknesses in 3GPP TS 38.331. It finds parameter relationships, gathers the relevant specification clauses, and checks whether any relationship points to a real conflict, ambiguity, or redundancy.

## Start here

1. Read [the current results](docs/RESULTS.md).
2. To rebuild the analysis, use Python 3.9 or newer and run this from the project folder:

   ```sh
   python3 run_pipeline.py
   ```

3. Open the [searchable evidence review](results/evidence_review.html) to browse field-by-field context, or open [results/](results/README.md) for the summary and complete findings list.

The run command handles the pipeline stages in order, refreshes the searchable evidence review with current procedure context, and puts shareable outputs in `results/`. Add `--browse` to also build the optional offline field evidence browser. Add `--skip-source-refresh` only when you want to reuse the parsed source snapshot already on disk.

## Current finding count

There are 6,968 parameter records and 6,931 generated leads. The generated screen now has **2 confirmed, 6,929 rejected, and 0 unresolved** leads. A separate source audit and the Week 9 procedure pilot add eight further confirmed cases, for **10 confirmed cases across 9 issue patterns**. The RedCap and eRedCap cell-barring findings are related manifestations of one pattern. The procedure pilot still has nine unresolved issue groups, including beam-failure cases that depend on external specifications. No security compromise or handshake failure is confirmed.

## How the project is organized

- `run_pipeline.py` is the normal way to run the project.
- `pipeline/prepare/` creates the candidate inventory and searchable source index.
- `pipeline/retrieve/` gathers clause, procedure, and cross-reference context.
- `pipeline/analyze/` classifies parameters and finds possible interactions.
- `pipeline/review/` records the evidence-based decision for each lead.
- `results/` holds the searchable evidence review, generated lead table, and the Week 9 procedure-pilot findings.
- `docs/` explains the method, findings, and limits.
- `data/source/` holds the supplied specification and inventory inputs.
- `deliverables/` holds the [project presentation](deliverables/projectj.pptx).
- `archive/` holds superseded notes and material kept for reference.

Most people only need this page, [the results](docs/RESULTS.md), and the `run_pipeline.py` command. The pipeline folders contain implementation details.
