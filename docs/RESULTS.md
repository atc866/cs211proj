# Current results

## Count

The inventory contains **6,968 parameter records**. The screen generated **6,931 candidate leads**. A lead is a relationship flagged for review, not a proven weakness. All lead statuses are now resolved:

| Decision | Count | Share of leads |
|---|---:|---:|
| Confirmed | 1 | 0.01% |
| Rejected as not substantiated by cited evidence | 6,930 | 99.99% |
| Unresolved | 0 | 0% |

The six lead categories are:

| Category | Confirmed | Rejected | Total |
|---|---:|---:|---:|
| Conflict | 1 | 0 | 1 |
| Functional/operational compatibility | 0 | 3,792 | 3,792 |
| Operational order or exception | 0 | 109 | 109 |
| Ambiguity from reused name | 0 | 48 | 48 |
| Redundancy or overlap | 0 | 200 | 200 |
| Functional domain mismatch | 0 | 2,781 | 2,781 |

These are screening categories. The project’s weakness types are conflict, ambiguity, and redundancy. A candidate was confirmed only when its cited evidence established a valid scenario where a pair of applicable rules led to incompatible outcomes. Co-use, branch, order, or exception cues by themselves were not enough.

## Resolution of the previously open leads

The 3,892 leads previously marked unresolved are now rejected as **not substantiated by the current cited evidence**: 3,789 functional/operational co-use leads and 103 order/exception leads. This resolved their screening status; it does not mean each row received a manual expert audit of every cross-reference in the standards.

We checked whether both field names appeared in retrieved source excerpts for these leads. Both names appeared together in 378 co-use leads and 9 order/exception leads. These mentions still did not show a specific incompatible outcome, so they did not meet the confirmation rule. The remaining 6,921 decisions used the same conservative lead-level evidence rule; nine other leads received manual source review, and the one confirmed case was checked against its source clauses.

## Highest-impact cases checked

| Case | Possible impact | Decision |
|---|---|---|
| eRedCap 1Rx/2Rx cell barring | A UE that supports both modes may treat a cell as barred even though its supported 2Rx mode is allowed, preventing access to that cell. | **Confirmed** for the scenario in TS 38.331 clauses 6.2.2 and 5.2.2.4.2. High, scenario-specific impact. |
| Beam measurement and handover | If a needed neighbor report is missing and the serving link fails first, service could be interrupted. | **Unvalidated advisor scenario**, outside the 6,931 leads. The source distinguishes `ssb-ToMeasure` (what to measure) from `includeBeamMeasurements` (whether per-beam values are reported). The exact configuration and alternate measurement/report paths still need checking. |
| MIB SSB/PDCCH values | Inconsistent values could affect SIB1 acquisition. | **Rejected lead.** The cited procedure applies both values together; this pair did not show competing requirements. |
| PDCP re-establishment and recovery | A wrong branch could affect bearer state or packet delivery. | **Six leads rejected.** The local procedures select explicit `else, if` branches or involve different bearer scopes. No security compromise was established. |

The RLF timer pair was also rejected: setup, release, absence, and DAPS cases specify which timer source applies. It did not establish a conflict.

## Impact and security

One confirmed weakness has a **high, scenario-specific cell-access impact**. The other 6,930 rejected leads have no impact assigned because the cited evidence did not substantiate a weakness. No security compromise or handshake failure is confirmed. The beam/handover scenario remains a separate unvalidated hypothesis, not part of the confirmed count.

These totals describe the generated lead set against the current TS 38.331 v19.3.0 source snapshot. Automated rejection is a consistent evidence-threshold decision, not whole-spec expert certification. Other specifications and external references are not fully loaded. The advisor’s beam scenario still needs checks against TS 38.215, TS 38.133, and the complete applicable measurement-report configuration and network criteria.

## Files

- [`results/evidence_review.html`](../results/evidence_review.html): searchable field-by-field reader with cited evidence and procedure context for all 6,968 records.
- `results/findings.csv.gz`: complete reviewed lead list with category, decision, impact, severity, and review method.
- `results/summary.json`: totals by status and category, impact counts, and resolution rule.
- `pipeline/review/manual_review_overrides.json`: the nine manually checked cases and separate advisor scenario.
- `pipeline/review/output/review_evidence.jsonl.gz`: source passages and reasoning for each lead.

See [how the analysis works](METHOD.md) for definitions and the four-stage process.
