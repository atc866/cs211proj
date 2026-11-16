See [`../guidance/WEEK7_PIPELINE.md`](../guidance/WEEK7_PIPELINE.md) for build
instructions, classification rules, scope, and query examples. Agent handoff
notes are in [`../guidance/WEEK7_AI_HANDOFF.md`](../guidance/WEEK7_AI_HANDOFF.md).

Run `python3 week7_tool/audit_outputs.py` after a build to generate the
per-record `candidate_review_checklist.csv` and `quality_audit.json`. The audit
checks consistent project-rule assignments and completeness of context and
group links, while keeping sparse evidence and the limits of automated review
visible.
