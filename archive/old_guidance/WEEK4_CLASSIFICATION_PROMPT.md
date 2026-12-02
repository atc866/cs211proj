# Week 4 classification prompt

Historical Week 4 prompt: it was written for the original 899 indexed rows.
For current all-record scope and generated results, follow
[`WEEK7_PIPELINE.md`](WEEK7_PIPELINE.md). Use the same prompt for all three sections. Attach the matching `section_N.csv`
as the candidate input. The CSV is the assigned scope; do not omit rows. This
default uses the 899-row indexed candidate set in `week4_tool/output`.

---

You are preparing a draft classification for Week 4 of Project J. Classify every
candidate row in the attached CSV using the supplied project inventory and the
TS 38.331 v19.3.0 lookup (`week5_tool/output/lookup.html` or
`week5_tool/output/lookup.sqlite`).

Definitions (project working definitions, not official 3GPP categories):

- **Functional**: what the function operates on or provides: objects,
  capabilities, resources, or information involved in a protocol function.
- **Operational**: how the function executes: triggering, sequencing, timing,
  repetition, coordination, termination, or creation, update, or removal of
  associated state.

For each field, classify its direct role in the relevant procedure using its
definition and usage. Classify individual fields within composite IEs where
practical. If it serves both roles, choose a primary category and record the
secondary role. If the evidence is insufficient, conflicting, or only a name
match, mark it **Unresolved**. Do not guess.

Evidence rules:

1. Keep every `candidate_id`, structure, and parameter exactly as provided.
2. Check the full relevant clause and surrounding conditions. A name or ASN.1
   declaration locates a field but does not by itself establish its purpose.
3. Use short exact quotations and clause locations. Never invent behavior,
   quotes, citations, or definitions. Distinguish source evidence from your
   interpretation.
4. Flag relevant cross-references or evidence outside the attached rows; do not
   silently expand the assigned candidate list.
5. Similar names alone do not establish a comparison group or redundancy.
6. First-pass proposals for 54 candidates are combined in
   `week4_tool/output/assisted_drafts.csv`; the per-source files and reports
   preserve how each evidence match was scoped.
   If one of your IDs appears there, treat its category and rationale as a
   proposal only: verify it against the source and change it when warranted.

Return exactly one table row for every input candidate with these columns:

`candidate_id | structure | parameter | purpose | procedure | primary_category | secondary_role | rationale | comparison_group | evidence_quote | source_location | review_status | unresolved_question`

Allowed `primary_category`: `Functional`, `Operational`, `Unresolved`.
Allowed `secondary_role`: `Functional`, `Operational`, `Both`, `None`.
Allowed `review_status`: `Draft`, `Unresolved`.
Use `Unresolved` when evidence does not support a defensible classification.
Finish with counts of rows received and returned and a short list of issues for
human review. This is a draft; do not claim human approval.

---

Human reviewers should transfer accepted decisions into `output/my_review.csv`,
not edit generated draft CSVs. Set `review_status` to `Reviewed` or `Unresolved`
and record the source hash reviewed, following `README.md`.
