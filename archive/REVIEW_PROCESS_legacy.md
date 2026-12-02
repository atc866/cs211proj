# Week 8 review and evidence chains

Week 8 applies the Week 7 screening results to every emitted lead, assigns a reasoned disposition, and preserves the evidence behind the decision.

## Current dispositions

The latest screen contains **6,931 candidate leads**:

| Disposition | Count | Meaning |
|---|---:|---|
| Confirmed | 1 | One bounded conflict is supported by the current evidence. |
| Unresolved | 3,892 | A relationship was found, but applicability or a conflicting outcome is not established. |
| Rejected | 3,038 | The lead does not meet the project's weakness definition based on the reviewed evidence. |

The category breakdown and impact rubric are in [WEAKNESS_ANALYSIS.md](WEAKNESS_ANALYSIS.md). Nine specific leads were manually checked against complete local TS 38.331 branches and rejected. They are recorded in `pipeline/review/manual_review_overrides.json`. The advisor's beam-measurement scenario is tracked separately because it was not one of the generated leads and is not yet validated.

## Rebuild

From the repository root:

```sh
python3 pipeline/retrieve/evidence/build_evidence_packs.py
python3 pipeline/analyze/build_pipeline.py --top-k 8
python3 pipeline/analyze/audit_outputs.py
python3 pipeline/review/review_findings.py
```

## Outputs

- `pipeline/review/output/reviewed_findings.csv.gz`: compact table with one row per lead.
- `pipeline/review/output/reviewed_findings.csv`: uncompressed local convenience copy.
- `pipeline/review/output/review_evidence.jsonl.gz`: detailed evidence chain keyed by `finding_id`.
- `pipeline/review/output/review_report.json`: totals by disposition, category, and impact status.

A confirmed item requires evidence that incompatible applicable behavior occurs in one valid scenario. Ambiguity requires materially different interpretations without a rule to choose; redundancy requires no independent effect in the relevant scope. Similar names or cross-container differences alone are insufficient. Unresolved does not mean a defect exists, and hypothetical consequences are not assigned severity.

## Limits

The source snapshot is TS 38.331 v19.3.0. Other specification texts are not all loaded, and two internal reference targets lack headings in the supplied snapshot. The review is traceable but is not an independent 3GPP expert certification. See the weakness analysis for the specific external-source and scenario gaps.
