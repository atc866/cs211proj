# Project J repository handoff

## Read first

- Project scope and task definitions: repository `README.md` and the supplied
  `projectj.pptx`.
- Week 7 method and output guide: [`WEEK7_PIPELINE.md`](WEEK7_PIPELINE.md).
- Current counts and interpretation notes:
  [`WEEK7_AI_HANDOFF.md`](WEEK7_AI_HANDOFF.md).
- Week 6 reference resolution status: [`WEEK6_STATUS.md`](WEEK6_STATUS.md).
- Historical Week 4 group workflow: [`WEEK4_GROUP_GUIDE.md`](WEEK4_GROUP_GUIDE.md).

## Current state

- The combined Week 4 inventory has 6,968 records: 899 original indexed
  candidates plus 6,069 additional records.
- Week 5 indexes TS 38.331 v19.3.0. The parser was extended to recognize
  deep, unspaced Heading 6 clause IDs in the DOCX source.
- Week 6 retrieves candidate evidence and classifies internal and cited
  external clause references; two local citation targets remain absent from
  the supplied source snapshot.
- Week 7 now defaults to all 6,968 records. It assigns Functional/Operational
  labels, produces per-record procedure descriptions, comparison groups,
  hierarchy and top-K evidence, and Functional, Operational, and cross-track
  comparison outputs.
- Week 8 assigns a disposition and evidence-chain record to every Week 7
  screening lead. The current review has 1 confirmed example, 3,029 rejected
  leads that did not meet the project definitions, and 3,901 unresolved
  co-use leads requiring a specific semantic/applicability chain.
- Automated labels and screening rows are reproducible leads, not
  expert-validated ground truth. The broad comparison outputs are meant to be
  filtered by source context and comparison group before presenting a
  suspected issue.

## Rebuild

```sh
python3 week6_tool/build_evidence_packs.py
python3 week7_tool/build_pipeline.py --top-k 8
python3 week7_tool/audit_outputs.py
python3 week8_tool/review_findings.py
```

Generated artifacts are under `week7_tool/output/`; most are intentionally
ignored by Git because the detailed procedure and pairwise context files are
large. Compact classification/report files are tracked. Use
`week7_tool/output/build_report.json` for the exact latest counts.
