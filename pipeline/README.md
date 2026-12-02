# Pipeline internals

Most users should run `python3 run_pipeline.py` from the repository root. The implementation is grouped by purpose:

- `prepare/`: parameter inventory, source parsing, and searchable clause index.
- `retrieve/`: context packs, local reference index, and optional evidence browser.
- `analyze/`: Functional/Operational labels, comparisons, and screening leads.
- `review/`: dispositions, manual review decisions, and evidence chains.

Use the root README for the normal workflow. This folder contains implementation details and generated intermediate files.
