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

There are 6,968 parameter records and 6,931 screening leads. The 6,931 generated leads currently include **1 confirmed, 57 rejected, and 6,873 unresolved**. A separate source audit found two more confirmed cases, so the current total is three confirmed findings across the screen and source audit. The unresolved leads need semantic and pair-specific clause review. No security or handshake failure is confirmed.

## How the project is organized

- `run_pipeline.py` is the normal way to run the project.
- `pipeline/prepare/` creates the candidate inventory and searchable source index.
- `pipeline/retrieve/` gathers clause, procedure, and cross-reference context.
- `pipeline/analyze/` classifies parameters and finds possible interactions.
- `pipeline/review/` records the evidence-based decision for each lead.
- `results/` holds the searchable evidence review and latest generated results.
- `docs/` explains the method, findings, and limits.
- `data/source/` holds the supplied specification and inventory inputs.
- `deliverables/` holds the [project presentation](deliverables/projectj.pptx).
- `archive/` holds superseded notes and material kept for reference.

Most people only need this page, [the results](docs/RESULTS.md), and the `run_pipeline.py` command. The pipeline folders contain implementation details.

## Agent-reviewed classifications

The [agent review archive](results/agent_review/README.md) preserves the separate 2,617-field batch classification, calibration artifacts, source evidence, and audit flags. Read its [process README](results/agent_review/classification/README.md) for the method and scope. These results are not yet consumed by `run_pipeline.py`.

The archive also includes [agent weakness-analysis results](results/agent_review/weakness_analysis/README.md) from the pilot and rounds 2–3, with separate Codex/Gemini run counts and supporting evidence.
