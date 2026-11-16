# Week 8 review status

## Work completed

1. Ran the Week 7 tool over the complete 6,968-candidate inventory. Updated its
   procedure matcher to skip bare generic aliases such as `one`, `start`, and
   `time`, which were causing accidental text-co-occurrence leads. Exact
   versioned names remain matchable.
2. Rebuilt the candidate findings and reran the Week 7 consistency audit.
3. Applied the deck's weakness definitions to every generated screening row
   and created a reviewed findings table plus a detailed evidence-chain record
   for each row.

## Current dispositions

The latest build contained 7,106 screening rows:

| Disposition | Count | Basis |
|---|---:|---|
| Confirmed | 1 | eRedCap barring rules checked against clauses 6.2.2 and 5.2.2.4.2 |
| Rejected | 3,029 | 48 reused-name leads, 200 distinct-path similarity leads, and 2,781 cross-container domain-difference leads did not establish a weakness under the project definitions |
| Unresolved | 4,076 | 3,967 functional/operational co-use leads and 109 ordering/exception leads need a specific applicability and semantic comparison |

Each table row records the affected parameters, candidate scenario or the
reason a scenario is not established, source clauses/passages, reasoning,
potential consequence, review basis, and a link to a detailed evidence-chain
record. For redundancy leads, it records the merge/removal decision and what
branch-specific behavior must be preserved.

The confirmed item is the only lead with direct conflicting behavior shown by
the present evidence. The unresolved status is not a claim that a defect
exists; it means the available text and automated relationship are
insufficient to confirm or reject the issue. This is an AI-assisted review,
not a 3GPP expert certification.

## Rebuild and inspect

```sh
python3 week6_tool/build_evidence_packs.py
python3 week7_tool/build_pipeline.py --top-k 8
python3 week7_tool/audit_outputs.py
python3 week8_tool/review_findings.py
```

Open `week8_tool/output/reviewed_findings.csv` in a spreadsheet for all rows.
Use its `finding_id` to locate the matching record in
`week8_tool/output/review_evidence.jsonl.gz`. `review_report.json` summarizes
counts by status and finding type.

## Known source limits

- The local specification is TS 38.331 v19.3.0. All external references are
  not loaded as full text; TS 24.501 has only lexical matching support.
- Two detected internal citations (`5.3.5.16.1.3` and `5.8.9.1a.3.1`) have no
  target heading in the supplied source snapshot. Their nearest parents and
  source excerpts are recorded in the Week 6 resolver output.
- The 4,076 unresolved leads remain in the table with evidence chains and
  hypothetical consequences. The current data does not support marking them
  confirmed.
