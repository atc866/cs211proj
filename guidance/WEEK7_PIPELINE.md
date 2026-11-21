# Week 7 pipeline

## Build

From the repository root:

```sh
python3 week7_tool/build_pipeline.py --top-k 8
```

By default the pipeline includes all **6,968 records** in
`week4_tool/output_complete/inventory.json`: 899 original indexed records and
6,069 additional records. `--indexed-only` selects only the earlier 899-row
subset. Results are generated in `week7_tool/output/` from the Week 4
inventory and Week 5 SQLite clause index.

## Classification

- **Functional:** identifies, describes, selects, or carries a capability,
  resource, measurement, or configuration value.
- **Operational:** governs execution, timing, conditions, procedures, states,
  or control behavior.

The classifier uses field-specific evidence and field names, not the parent
container name. Procedure/control evidence must be positive to classify a
record as Operational. Ties and sparse evidence default to Functional. Every
record receives a category and rationale; the result is a consistent
automated project classification, not expert validation.

## Procedure descriptions

`procedure_descriptions.csv` and `.jsonl` contain one row per candidate. For
each row the builder preserves all direct field mentions found in sections
5.x/11.x, and adds the strongest available ancestor/container match for each
procedure clause where a direct mention is absent. The description quotes the
source context and distinguishes direct evidence from inherited context. If
no procedure mention is found, it says so and uses a retrieved definition or
context excerpt as a fallback when available. `procedure_status` makes the
evidence level explicit. These descriptions are bounded by the indexed
TS 38.331 v19.3.0 clause text.

For numbered procedure text, the excerpt keeps the full enclosing condition
block and chained `else` / `else if` alternatives with their nested actions.
This prevents a clipped excerpt from ending at a bare step marker such as
`1>` or separating a condition from its alternative. Non-numbered context
uses a bounded excerpt. The complete clause remains the source of truth.

## Comparison groups and analysis tracks

Every record can belong to multiple reproducible groups: containing ASN.1 IE,
inventory source entry/topic, suggested inventory groups, and clauses where
procedure context is shared. Membership and group summaries are emitted in
`comparison_group_membership.csv` and `comparison_group_summary.csv`, with
Functional, Operational, and mixed cross-track group lists. Hierarchy and
branch membership allow top-down queries from parent containers to children.

The analysis produces three pairwise comparison files:

1. **Functional:** compare definitions, domains, requirements, and constraints
   for possible ambiguity, redundancy, or inconsistent meaning.
2. **Operational:** compare action, conditions, order, exceptions, and state
   effects in shared procedure contexts.
3. **Cross-track:** check whether operational conditions/actions satisfy the
   related functional meaning, domain, or capability.

The underlying co-use graph records nearby mentions and intervening influence
cues. Co-occurrence is not proof of concurrent applicability; check optional
fields, CHOICE alternatives, conditions, and full clauses before treating a
pair as a conflict. Sparse TF-IDF and name/domain comparisons are candidate
generators, not semantic verdicts.

To reduce false links from ordinary words used as field names, the procedure
and co-use matcher skips bare aliases such as `one`, `start`, and `time`;
versioned exact field names remain eligible. These records still receive
classification, declaration, and parent-context retrieval.

## Other stages

1. Parse and index the specification once, retaining clause text and source
   identity.
2. Classify every inventory row and preserve its declaration/domain evidence.
3. Build containment paths, parent-child links, and comparison-group
   memberships.
4. Retrieve up to K ranked contextual clauses per record.
5. Resolve internal and cited external clause references in Week 6 artifacts.
6. Extract complete per-record procedure evidence and build the three Week 7
   comparison tracks.
7. Emit ambiguity, redundancy, domain mismatch, ordering/exception, and
   cross-track leads as review candidates.

Run the post-build audit with:

```sh
python3 week7_tool/audit_outputs.py
```

This re-applies the documented classification rule to every record and checks
that classifications, group memberships, procedure descriptions, evidence
packs, and referenced clauses line up with the inputs. It writes
`candidate_review_checklist.csv` and `quality_audit.json`. A record marked
checked has passed these reproducibility and completeness checks; sparse
evidence remains visible, and the audit does not certify semantic truth.

## Queries

```sh
python3 week7_tool/query.py --candidate W4-72b94dcab2cfb182
python3 week7_tool/query.py --parent RRCReconfiguration --limit 25
python3 week7_tool/query.py --category Functional --limit 25
```

Use an exact parent segment when possible; short strings such as `RC` can
match multiple branches.

## Main outputs

- `candidate_classifications.csv`, `functional_candidates.csv`,
  `operational_candidates.csv`: all in-scope records and rationales.
- `procedure_descriptions.csv.gz`: compressed, shareable copy of the full CSV;
  `procedure_descriptions.csv` / `.jsonl`: one procedure evidence record per
  candidate, retaining all matched direct excerpts and inherited context.
- `comparison_group_membership.csv`, `comparison_group_summary.csv`, and
  track-specific group files: multi-membership grouping for comparisons.
- `functional_track_comparisons.csv`, `operational_track_comparisons.csv`,
  `cross_track_checks.csv`: pairwise Week 7 comparison work.
- `containment_paths.jsonl`, `parent_child_edges.csv`, `branch_membership.csv`:
  hierarchy for top-down fetches.
- `evidence_packs.jsonl`, `parameter_interactions.csv`: top-K source evidence
  and co-use/influence context.
- `weakness_candidates.csv`, `build_report.json`: screening leads and counts.
- `candidate_review_checklist.csv`, `quality_audit.json`: checked per-record
  completeness and rule consistency, including sparse-evidence flags.

Most generated files are reproducible and ignored by Git; the compact
classification and summary outputs are tracked. Check the report for exact
scope, procedure coverage, comparison counts, and known limitations after each
build.
