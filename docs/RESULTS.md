# Current results

## Count

The inventory contains **6,968 parameter records**. The screen generated **6,931 leads**; each lead is a relationship for review, not a confirmed defect. Current dispositions are:

| Decision | Count | Share of leads |
|---|---:|---:|
| Confirmed | 1 | 0.01% |
| Unresolved | 3,892 | 56.2% |
| Rejected | 3,038 | 43.8% |

The six screen categories are conflict (1), functional/operational co-use (3,792), operational order or exception (109), reused-name ambiguity (48), redundancy or overlap (200), and cross-container domain difference (2,781). These are categories of leads. The project’s weakness types are conflict, ambiguity, and redundancy.

## Highest-impact cases checked

| Case | Possible impact | Decision |
|---|---|---|
| eRedCap 1Rx/2Rx cell barring | A UE that supports both modes may treat a cell as barred even though its supported 2Rx mode is allowed, preventing access to that cell. | **Confirmed** for the scenario in TS 38.331 clauses 6.2.2 and 5.2.2.4.2. High, bounded impact. |
| Beam measurement and handover | If a needed neighbor report is missing and the serving link fails first, service could be interrupted. | **Unvalidated advisor scenario**, outside the 6,931 leads. The source distinguishes `ssb-ToMeasure` (what to measure) from `includeBeamMeasurements` (whether per-beam values are reported). The exact configuration and alternate measurement/report paths still need checking. |
| MIB SSB/PDCCH values | Inconsistent values could affect SIB1 acquisition. | **Rejected lead.** The cited procedure applies both values together; this pair did not show competing requirements. |
| PDCP re-establishment and recovery | A wrong branch could affect bearer state or packet delivery. | **Six leads rejected.** The local procedures select explicit `else, if` branches or involve different bearer scopes. No security compromise was established. |

The RLF timer pair was also rejected: setup, release, absence, and DAPS cases specify which timer source applies. It did not establish a conflict.

## Impact and security

Only the confirmed cell-access case has a severity assigned: high in its stated scenario. All 3,892 unresolved leads remain unassigned because their complete applicability and effect have not been shown. No security or handshake failure is confirmed.

Nine generated leads were manually checked against the full relevant local TS 38.331 branches and rejected. This is a targeted review, not an expert certification of every cross-reference in the complete standards family. The advisor’s beam scenario remains a separate follow-up because the exact measurement configuration and related TS 38.215/38.133 evidence are not fully in the supplied source set.

## Files

- [`results/evidence_review.html`](../results/evidence_review.html): searchable field-by-field reader with current procedure context for all 6,968 records.

- `results/findings.csv.gz`: complete reviewed lead list, including category, decision, impact, severity, and manual-check status.
- `results/summary.json`: latest totals by status and category.
- `pipeline/review/manual_review_overrides.json`: the nine checked cases and the separate advisor scenario.
- `pipeline/review/output/review_evidence.jsonl.gz`: source passages and reasoning for each lead.

See [how the analysis works](METHOD.md) for definitions and the four-stage process.
