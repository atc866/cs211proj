# Current results

## Generated weakness screen

The inventory contains **6,968 parameter records** and the automated pair screen produced **6,931 leads**. Every generated lead has a disposition. A lead is a possible relationship from co-use, similarity, name reuse, or a value-domain difference, not automatically a specification weakness.

| Decision | Count |
|---|---:|
| Confirmed in generated screen | 2 |
| Rejected as unsubstantiated screening lead | 6,929 |
| Unresolved | 0 |

The confirmed generated findings are the project eRedCap cell-barring example and the `useT312` / `numberOfTriggeringCells` procedure conflict. The latter was absent from the earlier source-audit list because the generator's pair evidence did not show both labels in the same retrieved passage. The procedure-pilot review traced both fields through the full count-based branch in clause 5.5.4.1 and the field definition in clause 6.3.2.

A rejected screen lead means its cited evidence did not establish a valid scenario with incompatible outcomes, material ambiguity, or duplicate behavior. It does not certify the entire specification or every external reference.

## Source-checked findings

The source audit and Week 9 procedure pilot report **10 confirmed cases** across **9 issue patterns**. Two RedCap/eRedCap cell-barring cases are related manifestations of the same pattern.

| Case | Type | Direct evidence | Impact assessment |
|---|---|---|---|
| eRedCap 1Rx/2Rx cell barring (r18) | Conflict | TS 38.331 clauses 6.2.2 and 5.2.2.4.2: cross-ignore descriptions coexist with independent procedure tests. | High, scenario-specific cell-access impact. |
| RedCap 1Rx/2Rx cell barring (r17) | Conflict | Same cross-ignore wording and procedure pattern in clauses 6.2.2 and 5.2.2.4.2. | High, scenario-specific cell-access impact. |
| MUSIM aperiodic-gap field presence | Ambiguity / inconsistent presence condition | Clause 6.3.2 gives optionality wording that differs from the conditional-presence table for the shared field. | Moderate, scenario-specific interoperability risk. |
| SCell beam ranking | Conflict | Clause 5.5.5.2 uses RSRP for SCell activation when available, while the activation configuration says `reportQuantityRS-Indexes` determines the sort quantity. | Moderate, could report a different beam than the configured RSRQ ranking. |
| Altitude-based SSB bitmap selection | Ambiguity | Clause 6.3.2 allows hysteresis to extend altitude-range membership and applies a bitmap per range, without a priority rule for overlapping active ranges. | Moderate, measurement coverage and mobility reporting may differ. |
| Event D2 moving-reference selection | Ambiguity | Clause 5.5.4.15a uses optional `eventD2PhysCellId` to select among configured moving reference locations, but the clauses do not state which applies if it is absent and multiple locations exist. | Moderate, event triggering and mobility reporting may differ. |
| n2 best-cell history with `maxReportCells=1` | Conflict | Clauses 5.5.4.1 and 5.5.5.1 compare the best two cells but allow the report to retain only one prior neighbour. | Moderate, the UE may not reliably apply the n2 change-suppression condition. |
| T312 with count-triggered events | Conflict | Clause 5.5.4.1's `numberOfTriggeringCells` branch starts reporting without the T312 action; clause 6.3.2 says `useT312=TRUE` requires use of T312. | Moderate, scenario-specific timer and recovery behavior. |
| Tied H1 reporting triggers | Ambiguity | Clause 5.5.5.1 retains the event with the smallest altitude-threshold difference but gives no tie-break rule when two events have the same minimum. | Low to moderate, the retained measurement identity and timer can differ. |
| n1 best-cell suppression on a subsequent trigger | Conflict | The field description limits sending to best-cell changes, but clause 5.5.4.1 initiates reporting for a subsequent triggering cell without applying that check. | Low to moderate, can cause extra reports and bypass suppression. |

The [Week 9 pilot review table](../results/week9_pilot_findings.csv) preserves all 33 reviewer findings, the original verdicts, our merged dispositions, cited clauses, scenarios, impacts, and unresolved limits. Four reviewer rows remain unresolved, representing three issue groups after deduplication; these include one QCL-SSB resource-mapping premise and several scope or value-range questions. Nineteen reviewer rows were rejected as resolved by the cited rules or as data/classification leads. Reviewer duplicates are counted once in the 10-case total.

The [3GPP CR 4554 submission](https://portal.3gpp.org/DesktopModules/CRs/CrDetails.aspx?CrId=517773) also describes the MUSIM presence discrepancy. The portal marks it NotPursued, so it corroborates the report but is not an adopted correction.

## Classification results from the branch pilot

The branch's classification run covers **2,617 fields** in 105 batches, not the full 6,968-record inventory. The results label 1,276 functional, 1,331 operational, and 10 insufficient-evidence records, with 279 secondary-role labels. A separate audit lists **36 open flags**, including proposed primary-label changes and cases needing clearer evidence. Treat the batch classifications as a reviewed subset, not final whole-inventory totals.

## Remaining limits

The Week 9 procedure pilot's input consisted of 473 measurement-reporting fields and 95 beam-failure-recovery fields. Its 33 reviewer rows are candidate findings, not a census of every possible defect. The pilot's T312 and measurement-reporting results were checked against the local TS 38.331 v19.3.0 clauses. Cross-spec checks against TS 38.321 and TS 38.213 resolved the no-dedicated-resource fallback and CSI-RS threshold claims; the QCL-SSB dangling-resource premise remains open because configuration validity is not established. The advisor's beam/handover scenario also remains separate and unvalidated.

No security compromise or handshake failure is confirmed. The project has not demonstrated broader service interruption for the Week 9 reporting cases.

## Files

- [`results/evidence_review.html`](../results/evidence_review.html): searchable field-level reader for all 6,968 records.
- [`results/findings.csv.gz`](../results/findings.csv.gz): all 6,931 generated leads and their dispositions.
- [`results/week9_pilot_findings.csv`](../results/week9_pilot_findings.csv): merged Week 9 procedure-pilot findings and evidence.
- [`results/summary.json`](../results/summary.json): generated-screen and source-audit totals.
- [`results/week9_pilot_summary.json`](../results/week9_pilot_summary.json): pilot verdicts, deduplicated issues, and classification audit totals.
- [`results/source_audit_findings.json`](../results/source_audit_findings.json): the two earlier findings outside the generated screen.

See [`METHOD.md`](METHOD.md) for the pipeline and decision rule.
