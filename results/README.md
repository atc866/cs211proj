# Latest run

These files are created or refreshed by `python3 run_pipeline.py` so the findings are easy to locate.

Open the [searchable evidence review](evidence_review.html) for the field-by-field reader. It contains all 6,968 records, cited evidence, and current procedure context.

- `evidence_review.html`: searchable field-by-field evidence viewer, including current procedure context.
- `findings.csv.gz`: one row per screening lead with category, disposition, evidence references, impact fields, and review method. Decompress it before opening in a spreadsheet.
- `summary.json`: total leads, confirmed/rejected/unresolved counts, categories, impact assignments, and correction notes.

Current total: **6,931 leads, 1 confirmed, 57 rejected, and 6,873 unresolved**. The unresolved group includes 3,892 leads restored after the prior logic error and 2,981 leads reopened because path or container differences alone do not settle redundancy or domain mismatch. Read [`../docs/RESULTS.md`](../docs/RESULTS.md) for the corrected breakdown and next review steps. For the method, read [`../docs/METHOD.md`](../docs/METHOD.md).
