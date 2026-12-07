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

## Additional manual checks (Round 3–4)

These checks use the complete matching local TS 38.331 v19.3.0 clauses in `lookup.sqlite`, rather than relying only on the saved reviewer excerpts. Cross-spec conditions remain conditional where noted. They are independent sample adjudications and are not yet merged into any official confirmed-count denominator.

| Canonical issue | Source check | Practical effect and confidence |
|---|---|---|
| RLF report includes RA details for LBT failure during RA (Round 4 RLF-01 / VER-RLF-001) | **Strong text conflict.** §5.3.10.5 directs `ra-InformationCommon` to be set for an LBT-caused RLF detected during random access. The §6.2.2 RLF-Report description allows it only for handover RA or RLF causes `randomAccessProblem` / `beamRecoveryFailure`, and says otherwise absent. The same case is independently reported in both reviewer files; count once. | Inconsistent report encoding or loss of requested diagnostics, depending on which instruction a UE follows. High confidence in the textual mismatch; this is reporting correctness, not a demonstrated outage or security exploit. Requires the NR-U/RA scenario in the saved finding. |
| `lastHO-Type` values overlap for CHO with candidate SCG (Round 4 RLF-04 / VER-RLF-002) | **Strong text conflict.** §6.2.2 says `cho` for a handover initiated by conditional reconfiguration and says `choWithCandidateSCG` when the last reconfiguration has both `condExecutionCond` and `condExecutionCondPSCell`. §5.3.10.5’s ordered `if` / `else if` uses the general CHO case before the candidate-SCG case. Both report rows describe this same issue; count once. | The procedure chooses the general value and shadows the specific one, so MRO reports can mislabel the handover type. High confidence in the labeling mismatch; downstream analytics impact is plausible but not measured. |
| Equal-time CHO execution conditions leave the “first fulfilled” field without a tie rule (Round 4 RLF-03) | **Supported as a narrow ambiguity.** §5.3.5.13.4 evaluates configured measurement events; §5.3.10.5 sets the two-valued `firstTriggeredEvent` in the report, and §6.3.2 defines its ASN.1 choices. The inspected clauses do not give a serialization rule for two applicable conditions satisfied on the same filtered sample with equal time-to-trigger. | The reported event order can differ for the same simultaneous trigger; likely affects diagnostic/MRO interpretation. This requires the stated equal-time scenario and is not an access failure. |
| Handover failure versus RLF endpoint for CHO timing field (Round 4 RLF-06 / VER-RLF-004) | **Supported as a narrow ambiguity.** §5.3.10.5’s condition includes “handover failure, or radio link failure,” but its elapsed-time assignment ends at “the RLF.” §6.3.2 describes the optional field as timing to failure “for MCG RLF and SCG RLF.” The two saved rows describe the same ambiguity; count once. | A UE may omit the optional timing on handover failure or report time to that failure. This changes diagnostic timing data; no direct service impact is established. |
| Fast MCG recovery T316 expiry requires a PSCell identity in MP without SCG (Round 4 RLF-07) | **Strong scoped inconsistency, conditional on feature combination.** §5.7.3b.2 permits the MP remote UE direct-path procedure with split SRB1, without requiring an SCG. The shared §5.7.3b.5 T316-expiry step nevertheless says to set `pSCellId` to the PSCell. In a valid MP case with no SCG, there is no PSCell identity to report. | The RLF report cannot contain a truthful PSCell ID for this trace, though the procedure still proceeds to connection re-establishment. Treat as a report-field consistency issue; feature support and no-SCG applicability need to be retained in any slide scenario. |
| SRS positioning resume trigger is introduced as AS-initiated but its assignment is nested under upper-layer trigger (Round 3 VER-RES-001) | **Strong control-flow conflict in the local text.** §5.3.13.2’s procedure-entry sentence explicitly includes the three SRS-positioning requests among AS triggers. The resume-cause and emergency Access Category assignment for those triggers is nested inside the `else if` branch for upper-layer-triggered resume. The separate cell-reselection branch handles only its own trigger set. Thus the stated AS-trigger case has no matching branch assigning the mandatory cause. | Positioning SRS configuration/activation resume may not be signaled with its required cause, so the requested positioning setup may fail. This is a strong source-level issue; exact end-to-end behavior should be confirmed with TS 38.455/24.501 before assigning a severe service rating. |
| T390 cell-reselection branch skips positioning-SRS cleanup/resume steps (Round 3 VER-RES-003) | **Supported priority/coverage gap.** §5.3.13.6 is one top-level `else if` chain. Cell reselection while T390 runs selects the T390 stop/access-control branch; the later branches that stop inactive SRS timing or resume when leaving the positioning validity area cannot also execute in that event. The T390 branch does not itself mention those positioning actions. | Potentially stale positioning-SRS configuration/timing or delayed resume after cell change. This is a plausible state-management/interoperability concern, not proof of radio-link failure; verify lower-layer timer behavior and the external positioning requirements before presenting as an availability issue. |

### Cases kept out of the supported set for now

- **Round 4 RLF-02:** the procedure requests PSCell measurements at MCG failure while the field description associates the measurement with an SCG failure. The field description is informative and does not clearly forbid this sample, so the saved “conflict” label is too strong. Present only as a possible logging-semantics question, not a confirmed conflict.
- **Round 4 RLF-05:** the candidate list is constrained to a non-empty ASN.1 list, while the procedure can yield an empty difference set. Because the containing IE is optional, omission may encode the empty result. The claim needs an ASN.1 presence/absence interpretation before it is promoted.
- **Round 3 VER-RES-002:** the cell-reselection SRS branch selects Access Category 2/8 without a visible local call to unified access control, unlike adjacent branches. The likely issue depends on access-control obligations in TS 24.501/TS 38.300, so the local 38.331 excerpt alone is insufficient to call it a conflict.
- **Round 3 VER-RES-004:** the CEF clearing condition has an apparent malformed/missing connector and SNPN-mode guard. It is a credible editorial ambiguity, but it should be checked against the published PDF layout and any corrigendum before use as a substantive weakness.

## Updated presentation candidates

The strongest new sample set is the RA-information presence conflict, the CHO `lastHO-Type` overlap, and the SRS-resume cause/control-flow mismatch. These have explicit conditions and competing/missing instructions in local text. Use the T390/SRS state-priority case as a secondary example with a conditional impact statement. Keep the simultaneous-event and timing-field cases in an appendix or “possible reporting ambiguity” slide. Do not add cross-reviewer duplicates as extra weaknesses, and do not combine these samples with the main pipeline’s 3 source-audited cases until the IDs and denominator are reconciled.

## Re-establishment samples (Round 4 RE)

| Candidate | Manual disposition | Reason and likely effect |
|---|---|---|
| RE-02: CHO recovery then ordinary re-establishment fallback | **Do not count as a new case.** The saved verifier marks this resolved using TS 38.300 §9.2.7, which is not in the local clause index. It says the release-matched overall procedure limits CHO recovery to one attempt on the eligible selected candidate; subsequent failure is a new event. | The surface-level `if`/`else` reading alone is not enough to sustain the conflict. Keep the previous CHO/LTM recovery sample separate unless the external resolution is reviewed against the correct TS 38.300 edition. |
| RE-03: repeated LTM release | **Reject this scenario as written.** §5.3.7.2 performs initial cleanup when neither recovery-attempt flag is configured. But the fallback cleanup in §5.3.7.3 is guarded by `attemptCondReconfig` or `attemptLTM-Switch`; with both absent, the alleged second cleanup does not execute. | The claimed duplicate operation is not demonstrated for this valid trace. This is a useful example of a verifier-supported claim failing a direct condition check. |
| RE-04: shared conditional `reportConfig` removed while iterating `measId`s | **Supported as a narrow order-dependent ambiguity.** §5.3.7.3 says, for each `measId` whose associated report configuration is conditional, remove that shared `reportConfigId`, then remove the `measId`. It does not say to snapshot the associations or define the iteration order. With two qualifying IDs sharing one conditional reportConfig, processing the first removes the configuration used to decide whether the second qualifies. | Depending on evaluation order, one `measId` may remain after its shared `reportConfig` has been deleted. This can leave inconsistent stored measurement state during recovery; further review is needed to show whether it changes later over-the-air behavior. |
| RE-05: T311 expiry updates an older Uu report after sidelink RLF | **Supported as a report-scope ambiguity.** §5.8.9.3 allows sidelink RLF to initiate §5.3.7 re-establishment. §5.3.7.6 says to set `noSuitableCellFound` for T311 expiry when the procedure began due to “radio link failure,” without limiting that phrase to the Uu failure that creates a `VarRLF-Report`. §5.3.10.5 permits the old report to remain for up to 48 hours. | A later sidelink recovery failure can alter an earlier Uu failure report, or the update may be understood as applying only to the event represented in that report. The effect is diagnostic record integrity, not a demonstrated loss of service. |
| RE-06: later UTRA handover failure updates an older NR RLF report | **Supported as a scoped report-consistency issue, but narrow.** The local procedure retains `VarRLF-Report` and permits T311 expiry after handover failure to set `noSuitableCellFound`. The saved scenario has an earlier NR report still stored, then a supported 5G-SRVCC transfer to UTRA fails before selection. The saved external-source check says this UTRA path does not create a replacement report. | The old NR report can then combine its cause and cell with a later event’s “no suitable cell” result. This is reporting/MRO contamination; it needs the rare feature combination and retained, undelivered report. |

These Round 4 checks add three plausible issues to the source-reviewed set (RE-04/05/06), reject RE-03 on its stated branch conditions, and hold RE-02 pending review of its external resolution. They are not yet added to the project's official totals.


## Release-path redundancy sample (Round 3)

| Candidate | Manual disposition | Reason and likely effect |
|---|---|---|
| Round 3 RL-02 / Gemini VER-REL-003: SRB1 RLC reset repeated during suspend with SDT | **Supported as narrowly scoped redundancy.** §5.3.8.3’s SDT setup resets every applicable unsuspended RLC entity, including SRB1 in the stated non-remote-UE case. Later in the same release procedure, the general Uu SRB1 handling re-establishes SRB1’s RLC entity again. With no intervening SRB1 traffic or state change, the second reset adds no distinct state change. These two reviewers describe one case. | This appears to be redundant procedure work, not a conflict or demonstrated service failure. Keep the no-intervening-traffic and non-remote-UE preconditions in the scenario; don’t claim the operation is redundant across other branches. |

This adds one independently checked issue group. The round 3 release claims concerning suspended ROHC state and other cross-spec priorities remain outside the supported set unless their full external rules are checked.
