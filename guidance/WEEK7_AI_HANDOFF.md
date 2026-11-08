# Week 7 AI and group handoff

This is the compact continuation note for another agent or group member. Read
`WEEK7_PIPELINE.md` for the user-facing method; the builder and query script are
in `week7_tool/`.

## Current rules and scope

- Default scope: 899 records with `indexed_candidate=true` from
  `week4_tool/output_complete/inventory.json`.
- Excluded for now: 6,069 supporting/message/UE-variable and other inventory
  extras. They remain in the source inventory. Do not report them as part of
  the classified population. Later inclusion requires `--include-extras` and a
  deliberate scope expansion.
- Every in-scope record is assigned exactly one label. Functional is data,
  capability, resource, measurement, identity, or configuration content.
  Operational governs execution, timing, conditions, procedure, state, or
  control. Evidence ties or gaps default to Functional; container names are
  excluded from classification evidence.
- This is automated labeling under a transparent project convention. Avoid
  describing it as expert-reviewed ground truth.

## Build and query

```sh
python3 week7_tool/build_pipeline.py --top-k 8
python3 week7_tool/query.py --category Operational --limit 25
python3 week7_tool/query.py --parent RRCReconfiguration --limit 25
```

Compact classification/summary outputs are tracked; large evidence/graph
outputs are ignored under `week7_tool/output/`. The build reads 704
source clauses from the Week 5 SQLite index, retains multiple candidate paths,
and creates separate category lists, top-K evidence packs, parent/child and
branch files, procedural co-use/influence pairs, initial weakness leads, and a
build report.

## Interpretation cautions

- Co-use links are local textual co-occurrences, not a concurrency proof.
  Review optionality, CHOICE alternatives, condition clauses, and procedure
  scope if an interaction is later selected for deeper work.
- Lexical overlap and reused-name rows are ranked leads; verify definitions,
  scope, parent context, and exceptions before calling them actual redundancy
  or ambiguity.
- The project deck's known eRedCap example concerns message candidates outside
  the default 899 indexed set. It is therefore excluded from default findings;
  include extras only if the group deliberately expands scope.
- Input source versions are the existing Week 4 inventory and Week 5 TS 38.331
  v19.3.0 clause lookup. Do not silently mix later specification versions.

## Expected result accounting

Latest default build produced:

| Measure | Count |
|---|---:|
| In-scope candidates | 899 |
| Functional | 745 |
| Operational | 154 |
| Assigned Functional by sparse/tied-evidence rule | 455 |
| Excluded extras | 6,069 |
| Candidates with top-K context | 899 |
| Containment path records | 3,249 |
| Parent-child edges | 124 |
| Procedural co-use/influence pairs | 892 |
| Weakness review leads | 35 (28 overlap, 7 reused-name) |

These counts are reproducible, not hand-entered. After rebuilding, read
`week7_tool/output/build_report.json` for exact counts and require:

- candidate count = 899;
- Functional count + Operational count = 899;
- excluded extra count = 6,069;
- every candidate has a category, classification rationale, and status;
- output contains no `Unresolved` category;
- `functional_candidates.csv` + `operational_candidates.csv` cover the full
  classification table without overlaps.

If any of these conditions fails, inspect the build report and scope filter
before sharing results. No group member needs to reclassify rows unless the
project definition changes or they identify a concrete counterexample.
