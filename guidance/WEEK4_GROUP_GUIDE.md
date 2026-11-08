# Week 4 group guide

The original Week 4 work packages covered the 899 indexed candidates. The
current expanded Week 7 pipeline classifies all 6,968 inventory records,
including 6,069 additional records. Group members can use its category lists,
procedure descriptions, and comparison groups for targeted checks instead of
repeating the row-by-row assignment.

## Classification convention

- **Functional:** identifies/describes a capability, resource, measurement,
  identity, or configuration value.
- **Operational:** controls timing, execution, conditions, procedure, state, or
  protocol behavior.
- A parameter is assigned by its direct field name and available definition;
  its parent's name does not determine its category. A tie or weak evidence
  defaults to Functional under the project's data/configuration-first rule.

## Fetch and inspect

Build current results once from the repository root:

```sh
python3 week7_tool/build_pipeline.py --top-k 8
```

Use the separate category outputs in `week7_tool/output/`. To inspect one
parameter or its top-level context:

```sh
python3 week7_tool/query.py --candidate CANDIDATE_ID
python3 week7_tool/query.py --parent RRCReconfiguration --limit 25
```

The former common prompt is retained at
[`WEEK4_CLASSIFICATION_PROMPT.md`](WEEK4_CLASSIFICATION_PROMPT.md) for
historical review; it describes the earlier draft workflow and should not
override the current two-category pipeline rule.

The existing three Week 4 work-package CSVs can still be used for spot-checks.
If you find a concrete misclassification, report the candidate ID, the exact
definition/procedure clause, and why that direct role meets the opposite
category. That is more useful than redoing all rows. Change the rule only if
the project agrees that the category definitions themselves should change.

## Scope

The original Week 4 work packages still represent only the 899 indexed
candidates. For current expanded-scope work, use the 6,968-row Week 7 outputs;
do not mistake the historical Week 4 work packages for the complete population.
