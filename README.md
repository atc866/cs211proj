# Project J: specification weakness analysis

This repository builds a traceable screen for possible weaknesses in 3GPP TS 38.331. It organizes field records, retrieves nearby clause and procedure context, compares related parameters, and records review decisions. A screening lead is not automatically a defect: a weakness must have an applicable scenario and evidence of a real ambiguity, conflict, or redundancy.

## Current results

The inventory contains **6,968 parameter records** (899 original indexed records plus 6,069 added records). The latest screen produced **6,931 leads**. After review, **1 is confirmed, 3,892 are unresolved, and 3,038 are rejected**. These are lead dispositions, not counts of verified weaknesses. The current high-impact result is scenario-specific cell-access barring; no security or handshake failure is confirmed. See [the weakness analysis](guidance/WEAKNESS_ANALYSIS.md) and [Week 8 review notes](guidance/WEEK8_REVIEW.md).

## Run the current pipeline

Use Python 3.11 or newer from the repository root. Rebuild the source snapshot, clause index, and evidence in order:

```sh
python3 parser_test/rebuild_38331_snapshot.py
python3 week5_tool/lookup.py build
python3 week6_tool/build_evidence_packs.py
python3 week7_tool/build_pipeline.py --top-k 8
python3 week7_tool/audit_outputs.py
python3 week8_tool/review_findings.py
```

The commands rebuild the searchable clause database and current review outputs. The Week 7 builder assigns Functional or Operational labels, retrieves sparse top-K evidence, follows parent-child paths, assembles procedure context, creates comparison groups, and emits potential interaction leads. Week 8 applies review rules and manual dispositions while retaining evidence chains. No network or model API call is needed.

Open `week8_tool/output/reviewed_findings.csv` to review the full lead list. Each row separates category, disposition, impact domain, severity, and manual-check status. The matching detailed record is in `week8_tool/output/review_evidence.jsonl.gz`.

## Project map

- `week4_tool/`: original candidate extraction and the combined-inventory build step.
- `week5_tool/`: clause index creation and lookup.
- `week6_tool/`: evidence packs and internal-reference resolution.
- `week7_tool/`: classification, sparse retrieval, comparisons, and lead generation.
- `week8_tool/`: review rules, manual overrides, impact classification, and evidence chains.
- `tree_tool/`: linked field and procedure evidence browser.
- `guidance/`: current pipeline, review, and weakness-analysis instructions.
- `archive/`: superseded group guides and status documents retained for reference.

The input snapshot is TS 38.331 v19.3.0. Some cross-specification source texts are not included, so external references and full end-to-end impacts remain to be checked before claiming broader effects. Future extensions such as deeper semantic retrieval remain out of scope for this pass.
