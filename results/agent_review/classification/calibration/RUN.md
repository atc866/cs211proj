# Week 8 parameter classification pilot

The four `batch_*.csv` files contain 25 fields each from `parameter_review.csv`.
They retain every source column and add `pilot_evidence_group`. Each batch
contains 12 or 13 rows per group. The groups reflect whether the evidence
packet labels a passage as a direct field description.

## Codex prompt

Read this file. Spawn four subagents in parallel with model `gpt-6-luna`,
one per batch CSV. Use high reasoning effort. Give each worker its input CSV,
the path to this file, the local repository root, and a unique results path
under `results/` (for example, `results/batch_01_classifications.csv`).
Ask each worker to apply the instructions below to all 25 rows in its batch.
Wait for the workers to finish, then run `python3 review_batches.py merge`
from this folder and report the category counts.

When this folder is inside the repo, start the pilot from the repo root with:

```sh
codex exec --sandbox workspace-write 'Run the pilot in week8_tool/output/classification_pilot/RUN.md. Use the current repo as the local evidence source.'
```

## Worker instructions

**Functional parameters — what the function operates on or provides.**
Parameters that identify or describe the objects, capabilities, resources,
or information involved in a protocol function. They specify the subject
or content of an operation, such as the object to measure or the information
to report.

**Operational parameters — how the function is executed.**
Parameters that control the triggering, sequencing, timing, repetition,
coordination, or termination of protocol actions, or the creation, update,
and removal of associated state.

Classify each parameter by its direct role in the relevant procedure,
supported by its definition and usage. Classify individual fields within
composite IEs where practical. If a parameter serves both roles, record a
primary category and its secondary role, with a brief explanation of each.

Start with `declaration`, `purpose_evidence`, and `field_specific_evidence`.
If the definition establishes the field's direct role, cite the relevant
passage. Otherwise consult the procedure evidence and, where needed, the
applicable clause in the local spec. Check that the text applies to the
selected field, branch, and release. Evidence about an enclosing IE or
another field needs a source-backed connection to the selected field.
Use `insufficient_evidence` when the available evidence still leaves the
role unclear, and state what evidence is missing.

From this folder, `python3 review_batches.py show batch_01.csv` prints the
first-pass columns. To retrieve additional columns for one field, use
`python3 review_batches.py show batch_01.csv --id CANDIDATE_ID --columns procedure_status procedure_description`.
Read `procedure_branches_json`, `related_procedures_json`, or
`all_packet_source_passages` selectively when needed. The local repo's
`week5_tool/output/lookup.sqlite` and `tree_tool/tree.json` also contain
indexed clause text. The complete batch CSV remains the source for its rows.

Write one result per input `candidate_id`, with exactly these columns:

```text
candidate_id,primary_category,secondary_role,rationale,source_reference,procedure_lookup
```

Use `functional`, `operational`, or `insufficient_evidence` for the primary
category. Record a secondary role only when supported by the evidence.
Cite the specification, clause, and available lines or a specific passage
locator. Set `procedure_lookup` to `yes` if you consulted procedure evidence
beyond the three starting columns, otherwise use `no`. Write only your
assigned result CSV.
