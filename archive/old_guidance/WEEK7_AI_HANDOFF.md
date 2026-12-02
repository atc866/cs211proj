# Week 7 AI and group handoff

Read [`WEEK7_PIPELINE.md`](WEEK7_PIPELINE.md) for the method and
`week7_tool/build_pipeline.py` for the reproducible implementation. All Week 7
outputs can be rebuilt from tracked Week 4/5 inputs:

```sh
python3 week7_tool/build_pipeline.py --top-k 8
python3 week7_tool/audit_outputs.py
```

## Current scope and rule

- Default: all 6,968 inventory records (899 original indexed + 6,069
  supporting/message/variable/other records). `--indexed-only` selects the
  historical 899 subset.
- Every candidate gets one primary classification. Functional covers
  capability, resource, measurement, identity, or configuration content;
  Operational covers execution, timing, conditions, procedure, state, or
  control. Sparse/tied evidence defaults to Functional. These are automated
  labels under the project convention, not expert-validated ground truth.
- Procedure records preserve direct field-use excerpts and the best available
  inherited container context per clause. No-match records are labeled and
  include a definition/context fallback when available.
- Comparison groups support multiple memberships and top-down parent/child
  queries. Functional, Operational, and cross-track comparisons are separate
  outputs.

## Latest reproducible build

`week7_tool/output/build_report.json` is authoritative; regenerate it after
changing inputs or code. The latest build processed all 6,968 records and
assigned 6,035 Functional / 933 Operational. It retrieved top-K context for
all records, generated 6,968 procedure descriptions, 3,340 comparison groups
with 61,400 memberships, 26,214 screened interaction pairs, and 1 documented
eRedCap seed conflict. Procedure evidence statuses were 2,418 direct,
2,513 inherited-container, and 2,037 no procedure match in indexed clause
text. The no-match status means the bounded corpus did not yield a procedure
hit; it is not evidence that the parameter has no procedure.

The build generated 25,253 Functional comparisons, 615 Operational
comparisons, 4,516 cross-track checks, and 6,931 weakness-screening rows.
These intentionally include broad candidate pairs and are not confirmed
defects. Narrow them by comparison-group membership, clauses, and source
context before reporting a concrete problem.

The follow-up audit passed all 6,968 records: it reproduced each assigned
category under the documented rule, matched group links to the membership
table, found a procedure description and top-K pack for each candidate, and
verified that procedure clause IDs exist in the lookup. It also records sparse
definition evidence per candidate. These checks establish completeness and
reproducibility, not expert semantic validation.

Week 8 dispositions for every screening row and detailed evidence chains are
in `week8_tool/output/` after running `python3 week8_tool/review_findings.py`.
The latest report has 1 confirmed finding, 3,029 rejected screening leads, and
3,901 unresolved leads.

## Interpretation limits

- A shared path means co-contained, not necessarily simultaneously present;
  verify optionality, CHOICE alternatives, and conditions.
- Co-use is local textual proximity, not proof of concurrent applicability.
- Sparse TF-IDF/name/domain differences are leads, not semantic conclusions.
- The clause snapshot is TS 38.331 v19.3.0. External references resolved to
  bibliography/spec identifiers are not the same as loading and analyzing
  those external specifications.
- Consult the Week 6 status for the two unresolved local references and
  external-reference coverage.
