# Manual sample review for presentation

**Source checked:** local TS 38.331 V19.3.0 clause index. These are sample-level checks of agent-supported findings, not a full review of every round. A source-level conflict supports the specification claim; impact still depends on the stated scenario. Do not add the cases to the main confirmed total until cross-round IDs and overlaps are reconciled.

## Results at a glance

| Canonical issue | Source review | Presentation impact | Notes |
|---|---|---|---|
| SCell activation beam sorting (pilot Codex MR-01) | Supported under the stated RSRQ-only, one-index scenario. | Medium; possible service-quality or mobility delay, conditional on network use of the reported index. | Not a demonstrated connection outage or security issue. |
| Best-cell n1 report bypass (pilot Codex MR-10; teammate’s “MR-02”) | Supported for a subsequent neighbor entering while the prior best remains unchanged. | Medium; repeated report/counter resets can add signalling and battery load. Availability impact is indirect and conditional. | Do not confuse with pilot Codex MR-02, which is the altitude-range bitmap case. |
| Subsequent CPAC measurement ID removed (Round 2 CR-01) | Supported: the procedure copies the retained candidate’s subsequent condition, then cleanup can remove its `measId` when it is not also referenced by LTM. | Potential mobility availability loss if the retained candidate is the only prepared route and no alternate measurement path remains. | Strong candidate for a worked scenario; ultimate failure depends on the remaining recovery options. |
| CHO recovery followed by LTM fallback cleanup (Round 2 CR-10 / Round 4 VER-REEST-001) | Supported as one control-flow issue: the CHO block applies the stored reconfiguration, then the separate LTM test’s `else` branch performs fallback cleanup in a CHO-only configuration. | Potential connection interruption or extra recovery exchange. | Deduplicate these two reviewer IDs; they describe the same underlying branch interaction. |
| SNPN shortMAC target identity mismatch (Round 4 VER-REEST-005) | Source-supported for a shared PLMN/SNPN cell where selected-SNPN and first-PLMN cell identities differ. | Security-related authentication-input inconsistency; a legitimate re-establishment can be rejected, affecting availability. | No key leak or cryptographic bypass is shown. The impact scenario assumes the different inputs yield different 16-bit MAC-I values. NPN-only cells are explicitly constrained to matching identity values. |

## Source traces

### SCell beam sorting

- §6.3.2 says `ReportOnScellActivation.reportQuantityRS-Indexes` selects the per-RS quantity used for sorting.
- §5.5.5.2 places this report type in the branch that prefers a trigger quantity, then RSRP, then RSRQ. Activation reports have no event trigger quantity.
- §5.5.3.1 provides serving-cell RSRP and RSRQ measurements in the stated configuration, and §5.5.5.1 invokes the beam report. With RSRQ requested, opposite RSRP/RSRQ rankings, and one report index, the two instructions select different beams.

### Best-cell n1 report bypass

- §6.3.2 describes `reportOnBestCellChange=n1` as restricting reports to cases where the best neighbour changes, for applicable neighbour events and `reportAmount` other than `r1`.
- §5.5.4.1’s subsequent-cell branch resets `numberOfReportsSent`, adds the new cell, and initiates reporting without an n1 check. The best-cell check appears under periodical-timer expiry.
- The valid scenario requires an event such as A3, no `numberOfTriggeringCells`, a second cell entering while the original best remains best, and enough report budget. This supports a reporting-rule conflict; the direct effect is extra reporting, not a proven dropped connection.

### Subsequent CPAC measurement ID cleanup

- §5.3.5.3 copies `subsequentCondExecutionCondSCG` from the selected candidate’s `subsequentCondReconfig` into the retained candidate’s `condExecutionCondSCG`.
- In the same procedure, measurement cleanup removes a `measId` when it is not indicated by the retained CHO conditions **or** it is not indicated by an LTM condition. If it is used by the retained CHO condition but not LTM, the second disjunct still makes the removal condition true.
- This can leave the retained candidate without the measurement identity it needs. Service impact requires that this be the only usable prepared route and no alternate reporting or recovery path succeeds.

### CHO recovery / LTM fallback interaction

- §5.3.7.3 first has a top-level CHO recovery condition that applies the stored `condRRCReconfig` for a selected CHO candidate.
- A separate top-level LTM recovery test follows. Its `else` branch performs fallback cleanup when the LTM conditions are false; that branch also applies when `attemptCondReconfig` is configured.
- With CHO enabled, LTM disabled, and a selected cell satisfying the CHO conditions, both the CHO application and the later fallback path are reached in the numbered procedure. The result is a control-flow conflict. Round 2 CR-10 and Round 4 VER-REEST-001 are overlapping reports of this issue, not two weaknesses.

### SNPN shortMAC identity

- §5.2.2.4.2 directs the UE, for a selected SNPN, to use the `cellIdentity` from the corresponding `npn-IdentityInfoList` entry in the remainder of the procedure.
- §7.4 defines `VarShortMAC-Input.targetCellIdentity` as the `cellIdentity` of the first PLMN entry broadcast in SIB1. §5.3.7.4 calculates `shortMAC-I` over that variable.
- The two sources can disagree on a shared PLMN/SNPN cell if their cell-identity values differ. TS 38.331 explicitly requires equality for NPN-only cells, so the scenario must use a shared cell and distinct allowed identities. A differing shortMAC output could make valid re-establishment fail; this is an authentication consistency problem, not evidence that a key is exposed.

## Presentation recommendation

For a short presentation, use the two human-verified measurement examples as concrete cases and select **one** additional scenario from the three manually checked items above. Label the SNPN example “authentication consistency / availability,” not “key theft.” Label the CHO/LTM case once after deduplication. Keep all High/Medium severity figures as provisional impact assessments until unique issue counts and the T312 severity difference are reconciled.
