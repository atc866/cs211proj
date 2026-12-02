# Latest run

These files are created or refreshed by `python3 run_pipeline.py` so the findings are easy to locate.

Open the [searchable evidence review](evidence_review.html) for the field-by-field reader. It contains all 6,968 records, cited evidence, and current procedure context.

- `evidence_review.html`: searchable field-by-field evidence viewer, including current procedure context.
- `findings.csv.gz`: one row per screening lead with its category, resolved decision, evidence references, impact fields, and resolution method. Decompress it before opening in a spreadsheet.
- `summary.json`: total leads, confirmed and rejected decisions, category counts, impact assignments, and the evidence threshold used.

Current total: **6,931 leads, 1 confirmed, 6,930 rejected as not substantiated by cited evidence, and 0 unresolved**. Rejected leads did not meet the confirmation threshold; that status is not whole-spec expert certification. See [`../docs/RESULTS.md`](../docs/RESULTS.md) for the breakdown, impact review, and remaining limits. For the method, read [`../docs/METHOD.md`](../docs/METHOD.md).
