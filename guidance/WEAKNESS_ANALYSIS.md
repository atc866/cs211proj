# Weakness classification and impact review

## What the count means

The Week 7 screen generated **6,931 candidate leads** from 6,968 parameter records. A lead is a pair or relationship worth checking. It is not a confirmed weakness. After the current review, the project has **1 confirmed weakness**, **3,892 unresolved leads**, and **3,038 rejected leads**.

The 9 newly manual-checked leads are included in those totals. They were rejected after checking the complete local TS 38.331 v19.3.0 branches and field paths. The confirmation count remains 1.

## Category totals

| Screening category | Confirmed | Unresolved | Rejected | Total |
|---|---:|---:|---:|---:|
| Conflict | 1 | 0 | 0 | 1 |
| Functional-operational compatibility | 0 | 3,789 | 3 | 3,792 |
| Operational order or exception | 0 | 103 | 6 | 109 |
| Ambiguity from a reused name | 0 | 0 | 48 | 48 |
| Redundancy or overlap | 0 | 0 | 200 | 200 |
| Functional domain mismatch across containers/releases | 0 | 0 | 2,781 | 2,781 |
| **Total** | **1** | **3,892** | **3,038** | **6,931** |

These categories describe why the screen emitted a lead; conflict, ambiguity, and redundancy are the project’s weakness types, while domain/co-use/order labels are lead-generation families. They do not mean that 6,931 weaknesses exist. The project uses the deck’s definitions: a conflict requires incompatible rules in the same valid scenario; ambiguity requires materially different readings with no way to choose; redundancy requires no independent effect in the stated scope.

## Impact scale

- **Critical:** a demonstrated broad security or network failure, or loss of essential service across the stated scope.
- **High:** a demonstrated failure of access or mobility continuity in a valid but bounded scenario.
- **Moderate:** a demonstrated loss of a procedure feature or material degradation without broad service loss.
- **Low:** a demonstrated limited reporting or configuration effect.
- **Unassigned:** the screen has not established one applicable scenario and a direct consequence.

The current table assigns **High, scenario-specific** to the one confirmed cell-access finding, which is 0.01% of the leads (rounded). The 3,892 unresolved leads are 56.2%, and the 3,038 rejected leads are 43.8%. It leaves all 3,892 unresolved leads unassigned. It assigns no severity or impact to rejected leads. This avoids turning a possible consequence into a claimed effect.

## Highest-impact cases checked

| Case | Impact if the scenario holds | Review result |
|---|---|---|
| eRedCap 1Rx/2Rx cell barring | A UE that supports both modes can treat the cell as barred even though its supported 2Rx mode is not barred. This can prevent access to that cell. | **Confirmed** in the project’s TS 38.331 example, clauses 6.2.2 and 5.2.2.4.2. High impact in the stated scenario. |
| Advisor’s beam-measurement / handover scenario | Missing a useful neighbor report could delay a handover decision; if the serving link fails first, service could be interrupted. | **Unvalidated seed outside the 6,931 generated leads.** TS 38.331 distinguishes `ssb-ToMeasure` (which SSBs to measure) from `includeBeamMeasurements` (whether per-beam values are included in results). The cited local clauses do not establish that the UE lacks valid SSB1 measurements or that no alternate measurement/report path exists. Do not count this as a weakness yet. |
| `ssb-SubcarrierOffset` with `pdcch-ConfigSIB1` | An inconsistent MIB could make SIB1 acquisition fail, affecting access to system information. | **Rejected lead.** Clause 5.2.2.4.1 applies both received MIB values together; clause 5.5.5.1 reports both together when MIB indicates SIB1 is not broadcast. The pair itself shows expected joint use, not incompatible requirements. |
| PDCP re-establishment with recovery | Applying the wrong branch could affect bearer state or packet delivery. | **Six leads rejected.** The local procedure selects re-establishment first and tests recovery in an explicit `else, if` branch for the same bearer. Other pairs crossed SRB, DRB, and MRB scopes. No security compromise or same-bearer conflict was found. |

The RLF timer pair was also checked. Clauses 5.3.5.5.6 and 5.3.5.5.7 select configured timers for setup and SIB1 values for release or absent configuration. The DAPS cases are stated separately. This lead was rejected as an explicit fallback, not counted as an RLF weakness.

## Manual review of the advisor’s beam scenario

The scenario should be retained for follow-up, but the current wording joins two different controls:

1. `ssb-ToMeasure` controls which SS blocks are measured in the applicable configuration. Its field description says that when it is absent in `VarMeasIdleConfig`, the UE measures all SS blocks.
2. `includeBeamMeasurements` controls whether per-beam measurement results are included in the measurement report/results. It does not itself say that the UE stops measuring a beam.
3. TS 38.331 clauses 5.5.3.1 and 5.5.5.2 distinguish cell measurement derivation from optional per-beam report content.

The proposed impact chain is plausible only if the applicable bitmap excludes SSB1, the configured measurement object and state cover this UE, no other SSB/CSI-RS/cell-level route can satisfy the reporting criteria, and the network actually needs the missing report to select the handover. Then a serving-link failure before handover could interrupt service. Those links are not yet established. TS 38.215 and TS 38.133 and the exact RRC configuration need a separate check; neither is fully included in the local source set. The seed is stored in `week8_tool/manual_review_overrides.json`, outside the automated lead total.

## Current conclusion and next review order

- Confirmed weaknesses: **1**.
- Unresolved leads: **3,892**. None has an assigned severity because the screen has not supplied a verified common scenario and direct consequence.
- Rejected leads: **3,038**, including 9 checked against full local branches in this pass.
- Security impact: **none confirmed**. The PDCP control leads reviewed here did not establish key disclosure or a security failure.
- Prioritize unresolved leads only after joining field applicability, full condition/exception branches, and relevant cross-references. Start with leads that can be traced to cell access, handover, radio-link failure, or security state, then assign an impact only after the complete scenario survives manual review.

Use `week8_tool/output/reviewed_findings.csv` for all 6,931 classified rows. Each row now separates the screening category, review disposition, impact domain, severity, and manual-validation status. The checked pairs retain clause numbers and reasoning in `review_evidence.jsonl.gz`.
