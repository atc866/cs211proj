# Current results

## Count

The inventory contains **6,968 parameter records**. The screen generated **6,931 candidate leads**. A lead is a relationship flagged for review, not a proven weakness. Current dispositions are:

| Decision | Count | Share of leads |
|---|---:|---:|
| Confirmed | 1 | 0.01% |
| Rejected | 57 | 0.8% |
| Unresolved | 6,873 | 99.2% |

The screen categories and their current dispositions are:

| Category | Confirmed | Rejected | Unresolved | Total |
|---|---:|---:|---:|---:|
| Conflict | 1 | 0 | 0 | 1 |
| Functional/operational compatibility | 0 | 3 | 3,789 | 3,792 |
| Operational order or exception | 0 | 6 | 103 | 109 |
| Ambiguity from reused name | 0 | 48 | 0 | 48 |
| Redundancy or overlap | 0 | 0 | 200 | 200 |
| Functional domain mismatch | 0 | 0 | 2,781 | 2,781 |

These are screening categories. The project’s weakness types are conflict, ambiguity, and redundancy. A confirmed weakness requires evidence supporting a conflict, materially ambiguous reading, or redundant behavior. A rejection requires evidence for a screen-level exclusion or a targeted manual finding. Missing evidence leaves the lead unresolved.

## Additional source-audit findings

The 6,931-row generated screen contains one confirmed eRedCap conflict seed. A separate direct source audit confirmed two additional findings that the generator had not emitted:

| Finding | Type | Evidence | Supported impact |
|---|---|---|---|
| RedCap 1Rx/2Rx cell barring (r17) | Conflict | The same cross-ignore field descriptions and independent 1Rx/2Rx procedure disjuncts appear in clauses 6.2.2 and 5.2.2.4.2 as in the eRedCap r18 case. | High, scenario-specific cell-access impact. |
| MUSIM aperiodic-gap field presence | Ambiguity / inconsistent presence condition | Clause 6.3.2 says `musim-Starting-SFN-AndSubframe` is optional for aperiodic gap preference, while its conditional-presence table makes it mandatory for aperiodic configuration and absent otherwise. The same MUSIM-GapInfo is used in assistance and configuration contexts. A 3GPP CR submission describes the same inconsistency and possible UE/network presence disagreement; it was not pursued, so it is corroborating analysis rather than an adopted correction. | Moderate, scenario-specific interoperability risk for MUSIM gap signaling; broader service effects are not established. |

These two findings are recorded in [`pipeline/review/source_audit_findings.json`](../pipeline/review/source_audit_findings.json) and copied to `results/source_audit_findings.json`. They are outside the 6,931 generated-lead denominator. Thus the current source-audited total is **3 confirmed findings**, while the generated screen still has 1 confirmed, 57 rejected, and 6,873 unresolved leads. The [3GPP CR 4554 submission](https://portal.3gpp.org/DesktopModules/CRs/CrDetails.aspx?CrId=517773) identifies the MUSIM presence inconsistency and its interworking concern; the portal marks it NotPursued.

## What the review missed

The previous review changed **3,892 unresolved leads to rejected** because the retrieved excerpts did not already show incompatible outcomes. That was an error: lack of proof in a short excerpt is not proof that the complete rules are compatible. I restored the **3,789 functional/operational compatibility leads** and **103 order/exception leads** to unresolved status pending full pair-specific branch and outcome review.

A second problem was treating different field paths or containers as proof against redundancy or domain mismatch. A path difference alone does not establish independent behavior, and a different ASN.1 domain under a separate structure does not establish whether two versioned fields keep the same semantic meaning. I reopened another **2,981 leads**: 200 redundancy/overlap leads and 2,781 functional domain mismatch leads. The pipeline now keeps all 6,873 pending leads open until the missing semantic scope, applicability, and behavior are checked.

Both field names appear together in retrieved excerpts for 378 compatibility leads and 9 order/exception leads. These co-mentions help locate source passages but do not determine whether the complete rules conflict. The 200 redundancy leads need a check of declarations, parent/child paths, presence conditions, allowed values, and independent procedure effects. The 2,781 domain leads need semantic matching across structures/releases and comparison of their valid uses.

The **57 rejected leads** consist of 48 reused-name screen exclusions and 9 manually reviewed cases. Reused names across separately named ASN.1 structures are not, by themselves, ambiguous because the field paths identify separate scopes. The nine manual reviews cover PDCP branches, RLF timers, MIB values, and wait time/cell reselection priority. The single confirmed lead is the project eRedCap case.

## Highest-impact cases checked

| Case | Possible impact | Decision |
|---|---|---|
| eRedCap 1Rx/2Rx cell barring | A UE that supports both modes may treat a cell as barred even though its supported 2Rx mode is allowed, preventing access to that cell. | **Confirmed** for the scenario in TS 38.331 clauses 6.2.2 and 5.2.2.4.2. High, scenario-specific impact. |
| Beam measurement and handover | If a needed neighbor report is missing and the serving link fails first, service could be interrupted. | **Unvalidated advisor scenario**, outside the 6,931 leads. The source distinguishes `ssb-ToMeasure` (what to measure) from `includeBeamMeasurements` (whether per-beam values are reported). The exact configuration and alternate measurement/report paths still need checking. |
| MIB SSB/PDCCH values | Inconsistent values could affect SIB1 acquisition. | **Rejected lead after manual review.** The cited procedure applies both values together; this pair did not show competing requirements. |
| PDCP re-establishment and recovery | A wrong branch could affect bearer state or packet delivery. | **Six leads rejected after manual review.** The local procedures select explicit `else, if` branches or involve different bearer scopes. No security compromise was established. |

The RLF timer pair was also rejected after manual review: setup, release, absence, and DAPS cases specify which timer source applies. It did not establish a conflict.

## Impact and security

The three source-audited findings have two high, scenario-specific cell-access impacts and one moderate, scenario-specific MUSIM interoperability risk. Impact remains **unassigned for 6,873 unresolved leads** because their scenarios and consequences still need review. The 57 rejected leads have no weakness impact assigned. No security compromise or handshake failure is confirmed. The beam/handover scenario remains a separate unvalidated hypothesis, not part of the confirmed count.

These totals describe generated leads against the current TS 38.331 v19.3.0 source snapshot. Next, group the 6,873 unresolved leads by parent, procedure, and retrieved clause; then compare complete rule applicability, allowed values, branch precedence, cross-references, and resulting behavior. Other specifications and external references are not fully loaded. The advisor’s beam scenario still needs checks against TS 38.215, TS 38.133, and the complete applicable measurement-report configuration and network criteria.

## Files

- [`results/evidence_review.html`](../results/evidence_review.html): searchable field-by-field reader with cited evidence and procedure context for all 6,968 records.
- `results/findings.csv.gz`: complete lead list with category, disposition, impact, severity, and review method.
- `results/summary.json`: generated-lead totals by status and category, impact counts, review-correction notes, and the separate source-audit count.
- `results/source_audit_findings.json`: two additional source-audited findings outside the generated-lead denominator.
- `pipeline/review/manual_review_overrides.json`: the nine manually checked cases and separate advisor scenario.
- `pipeline/review/output/review_evidence.jsonl.gz`: source passages and reasoning for each lead.

See [how the analysis works](METHOD.md) for definitions and the review rules.

## Separate agent review archive

The [agent classification process](../results/agent_review/classification/README.md) and [weakness-analysis run index](../results/agent_review/weakness_analysis/README.md) preserve the 2,617-field agent review and the pilot plus rounds 2–4 for Codex and Gemini. These saved review outputs have independent scopes and verdicts. They have not been reconciled into the generated screening or source-audit counts on this page.


## Week 9 procedure pilot (separate review)

The imported Week 9 pilot contains 33 reviewer rows from measurement-reporting and beam-failure-recovery procedures. Our separate adjudication marked 9 rows confirmed, 20 rejected, and 4 unresolved; after deduplication these represent 7 confirmed issue groups and 3 unresolved groups. Six confirmed groups are outside the generated leads; one group overlaps a generated lead. This pilot has not been reconciled against the newer main-branch screening and agent rounds, so do not add its counts to the source-audited total above. See [`week9_pilot_findings.csv`](../results/week9_pilot_findings.csv) and [`week9_pilot_summary.json`](../results/week9_pilot_summary.json).

## New agent impact analyses

The latest agent archive contains 80 source-supported reviewer rows across the pilot and Rounds 2–4. Its impact analysis assigns 29 High, 27 Medium, 11 Low, and 13 Informational ratings. These are row-level ratings, not unique weakness counts: providers repeat claims, and some causes recur across rounds. The impact reports classify possible consequences of the original claims; they do not revalidate the underlying weaknesses. In particular, Round 2 CR-10 and Round 4 VER-REEST-001 describe the same conditional-handover recovery control-flow issue and should be presented as one issue pending the cross-round deduplication. See [`fresh impact analysis index`](../results/agent_review/impact_analysis/fresh_spec_review/README.md) and [`manual sample review`](MANUAL_SAMPLE_REVIEW.md).
