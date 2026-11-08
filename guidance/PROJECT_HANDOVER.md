# Project J repository handoff

## Read first

- Project scope and definition: repository `README.md` and the supplied
  `projectj.pptx`.
- Week 7 classification/retrieval method:
  [`WEEK7_PIPELINE.md`](WEEK7_PIPELINE.md).
- Agent continuation notes:
  [`WEEK7_AI_HANDOFF.md`](WEEK7_AI_HANDOFF.md).
- Historical Week 4 group workflow: [`WEEK4_GROUP_GUIDE.md`](WEEK4_GROUP_GUIDE.md).
- Week 6 task summary: [`WEEK6_STATUS.md`](WEEK6_STATUS.md).
- Tool-specific readmes are beside each tool in `week4_tool/` through
  `week7_tool/`.

## Current state

- Week 4 inventory and three group work packages exist for the 899 indexed
  candidates. Existing 54-row assisted drafts remain historical suggestions.
- Week 5 provides the local TS 38.331 v19.3.0 clause lookup (704 clauses).
- Week 6 evidence retrieval builder and outputs are present.
- Week 7 now defaults to exactly the indexed 899. It automatically assigns
  Functional or Operational with a documented tie-break, constructs the
  containment and co-use artifacts, and screens for possible ambiguity or
  redundancy leads.
- The 6,069 supporting/message/UE-variable extras stay outside current
  results. They remain available in the combined source inventory.

## Rebuild

```sh
python3 week7_tool/build_pipeline.py --top-k 8
```

All Week 7 generated files are ignored and reproducible under
`week7_tool/output/`. For the exact counts from the most recent build, inspect
`build_report.json` after rebuilding. Do not treat automated classifications or
weakness leads as expert-validated ground truth.
