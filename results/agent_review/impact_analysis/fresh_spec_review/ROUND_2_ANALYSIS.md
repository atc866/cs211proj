# ROUND 2 — Bearer configuration and conditional reconfiguration

Copied from the completed analysis presented in chat. These are classifications of potential consequences under the stated scenarios, not estimates of occurrence frequency. Confidence describes the causal reasoning and assumptions. Clause references are to TS 38.331 V19.3.0 unless otherwise specified.

A bearer is a configured communication pipe: a DRB carries application data, while an SRB carries control messages or reports. A device can have a main connection, the master cell group, and an additional secondary cell group.

Conditional mobility lets the network prepare a move ahead of time. The device later executes it when configured conditions become true.

## Classification

| Finding | Main potential impact | Severity | Confidence |
|---|---|---|---|
| Codex RB-01 | Redundant default-bearer/header information | Informational | High |
| Codex RB-02 | Ignored duplication Boolean | Informational | High |
| Codex RB-03 | Duplication-state bit for a nonexistent path | Informational | High |
| Codex RB-04 | Ignored base multicast-channel identifier | Informational | High |
| Codex RB-05 | Redundant signalling-bearer identifier | Informational | High |
| Codex RB-07 | Required base timer overridden by an extension | Informational | High |
| Codex RB-08 | Explicitly selecting the only eligible alternative path | Informational | High |
| Codex RB-10 | Target signalling configuration differs from what was sent | Low | High |
| Codex CR-01 | Successful move disables the next prepared move | High | High |
| Codex CR-02 | Same dependency loss in secondary-managed mobility | High | High |
| Codex CR-03 | Complete replacement retains stale bearer configuration | Medium | High |
| Codex CR-05 | Unused radio-reference selector in a time-only condition | Informational | High |
| Codex CR-09 | Secondary-only change removes master-connection bearers | High | High |
| Codex CR-10 | Prepared recovery followed by conflicting fallback | High | High |
| Gemini VER-RB-001 | Multicast traffic remains associated with the previous session | Medium | High |
| Gemini VER-RB-003 | Overlaps RB-02’s redundant duplication information | Informational | High |
| Gemini VER-RB-004 | Available indirect path cannot be used as intended | Medium | Medium |
| Gemini VER-RB-005 | Overlaps RB-10’s signalling-configuration mismatch | Low | High |
| Gemini VER-RB-006 | Session receives a release notification without matching restoration | High | Medium |
| Gemini VER-RB-007 | Extra packet-state reset disrupts report continuity | Medium | Medium |
| Gemini VER-CR-001 | Overlaps the measurement-cleanup failures | High | High |
| Gemini VER-CR-002 | Future prepared route loses dormant measurement dependencies | High | Medium |
| Gemini VER-CR-003 | Overlaps CR-09’s master-bearer scope problem | High | High |
| Gemini VER-CR-004 | Combined move starts before its secondary-cell condition passes | High | High |
| Gemini VER-CR-005 | Overlaps CR-03’s incomplete update of the completeness flag | Medium | High |
| Gemini VER-CR-006 | Immediate execution uses old configuration/key-selection state | High | Medium |
| Gemini VER-CR-007 | Retained bearers miss required key and recovery operations | High | Medium |
| Gemini VER-CR-008 | Key-change comparison evaluates the new value against itself | High | High |
| Gemini VER-CR-009 | Target lookup misses the configuration inside its message wrapper | High | High |
| Gemini VER-CR-010 | Updating conditions retains stale conditions or removes necessary ones | High | Medium |

## 1. A successful move silently disables the next prepared move — CR-01, CR-02, VER-CR-001

**Normally:** The network prepares moves to several secondary cells. After reaching A, the device keeps candidate B and watches the measurement condition for moving there.

**The weakness:** It keeps B’s instructions but deletes the measurement binding needed to evaluate them—like keeping an alarm while disconnecting its sensor.

**Scenario:**

1. The device completes a move to secondary cell A.
2. Candidate B remains stored.
3. B’s next condition references measurement identity 7.
4. That identity is required by conditional mobility but not by the separate LTM mobility feature.
5. Cleanup deletes identity 7 because its removal test uses “not used by conditional mobility OR not used by LTM.”

A dependency used by only one feature therefore gets removed.

**Why it matters:** When A later deteriorates, the device may have B’s saved configuration but no usable condition evaluation telling it when to move. If its application traffic depends on the secondary connection, that traffic can stop even while the master control connection remains alive.

The first move can report success, concealing the lost preparedness until the next move is needed. Another measurement update or ordinary network reconfiguration can repair it.

CR-01 and CR-02 cover different master-managed and secondary-managed cases; VER-CR-001 covers the broader cleanup mechanism.

*Clauses: §5.3.5.3; §5.3.5.13.4; §5.5.3.1.*

## 2. A future return route loses its instructions before they become active — VER-CR-002

**Normally:** A prepared route can contain conditions for later stages, such as A → B → C → B.

**The weakness:** Cleanup considers currently active references but misses dependencies stored inside future-transition lists.

**Scenario:** Measurement identity 9 is needed only after reaching C, to decide when to return to B. Cleanup during A → B deletes it, while retaining the future route entry. Assume the intervening move does not reinstall it.

**Why it matters:** Several moves can work before the hidden defect becomes visible. At C, the device discovers that its prepared escape route refers to missing measurement information. If C then becomes unusable, application service can be interrupted.

This differs from the previous finding: repairing only the currently active conditions does not necessarily repair dormant future dependencies.

*Clauses: §5.3.5.3; §§5.3.5.13.3–5.3.5.13.4; §6.3.2, SubsequentCondReconfig.*

## 3. A secondary-only change can remove the main connection’s communication pipes — CR-09, VER-CR-003

**Normally:** The secondary node can adjust its connection without rebuilding the master connection.

**The weakness:** Some instructions explicitly limit their scope to the secondary group, but bearer-clearing and release instructions refer to the unqualified “current UE configuration.”

**Scenario:**

- SRB1 carries master control messages.
- DRB1 carries master-only application traffic.
- DRB2 belongs to the secondary connection.
- A secondary-node candidate describes DRB2 but does not replace SRB1 or DRB1.

Under the global interpretation, cleanup reaches all three bearers. The final release step can remove SRB1 and DRB1 because they are absent from the secondary candidate/reference.

**Why it matters:** An adjustment intended only for the additional connection can remove both application service and the main control path normally available to repair secondary problems.

The master network has not issued those releases and may still believe the bearers exist. Good radio reception alone does not restore a deleted logical communication pipe.

*Clauses: §5.3.5.1; §5.3.5.13.1; §5.3.5.13.8.*

## 4. Prepared recovery can be dismantled by a second recovery procedure — CR-10

**Normally:** After connection failure, the device can use a suitable cell’s already prepared conditional-handover configuration.

**The weakness:** The procedure orders that recovery, then reaches a separate mobility-feature test whose else orders ordinary re-establishment too.

**Scenario:** A suitable prepared handover candidate is selected. Conditional-handover recovery is enabled; LTM recovery is not. The device applies the prepared configuration, then enters fallback that resets radio state, suspends bearers, removes conditional entries, and sends an ordinary re-establishment request.

**Why it matters:** The device can remove the configuration supporting the recovery it just started. The target network receives a different recovery transaction from the one expected.

Ordinary re-establishment may succeed, but otherwise the device can experience a longer interruption or lose its old connection context. This mechanism overlaps round 4’s VER-REEST-001.

*Clauses: §§5.3.7.1–5.3.7.3; §5.3.5.3.*

## 5. A session is announced as unavailable while its replacement bearer is being created — VER-RB-006

**Normally:** Replacing one bearer with another for the same data session should leave a coherent final session state.

**The weakness:** One message can process several bearer containers sequentially. Cleanup after the first can announce resource release before the second installs the replacement.

**Scenario:**

1. Session P has only DRB1.
2. The first container releases DRB1.
3. Cleanup removes the now-unused session adaptation entity and tells upper layers that P’s resources were released.
4. The next container creates DRB2 for P.
5. Its establishment-notification test looks back to before the whole message, when P already existed.
6. The device can therefore produce release without a matching establishment notification.

**Why it matters:** Software above the radio layer can believe the session remains unavailable even though its replacement radio bearer exists. If that software uses the notifications to gate traffic, the user can lose session service.

The sustained consequence depends on that upper-layer behavior. A layer that reconciles the final state may experience only a transient disturbance.

*Clauses: §5.3.5.3; §5.3.5.6.1; §§5.3.5.6.5 and 5.3.5.6.7.*

## 6. A combined move can start before the secondary target is usable — VER-CR-004

**Normally:** A prepared move containing both main and secondary cells checks the required conditions for both.

**The weakness:** An independently scoped branch can initiate execution when either of two main-cell events passes, bypassing the additional secondary-cell requirement.

**Scenario:** One main-cell event passes, but the secondary target remains below its required signal threshold. The paired-condition branch correctly waits; the independent mixed-NES branch nevertheless initiates execution.

NES is the energy-saving-related event feature involved in this branch.

**Why it matters:** If the secondary target is genuinely unusable, the device attempts access prematurely and can lose secondary-carried service. If the master path remains usable, it may contain and repair the failure; whole-connection loss requires additional conditions.

An unmet threshold alone does not prove access must fail. The severe scenario explicitly assumes inadequate target conditions.

*Clauses: §§5.3.5.13.1, 5.3.5.13.4–5.3.5.13.5; §5.3.5.8.3.*

## 7. An immediately ready candidate can execute using old reference and key state — VER-CR-006

**Normally:** One message supplies a mutually consistent set of candidate instructions, shared reference configuration, security counters, and security-set identity.

**The weakness:** Candidate processing can invoke execution before the remaining fields from that same message have been stored.

**Scenario:**

- Old reference: R0; old unused counters: [100,101].
- Newly delivered reference: R1; new counters: [200,201].
- The candidate’s condition is already satisfied, with a legal zero triggering delay.
- Candidate processing runs first and executes using R0 and counter 100.
- The target network is provisioned for R1 and counter 200.

**Why it matters:** Access can fail because the radio configuration is stale. Even if radio access succeeds, the device and network can derive or install different security state, making protected bearer traffic unusable.

A later counter position can also remain out of step if the two sides consider different counters consumed. A non-immediate condition, identical old/new values, or explicit reconfiguration can avoid or repair the mismatch.

*Clauses: §§5.3.5.13.1 and 5.3.5.13.3–5.3.5.13.8; §5.3.5.7.*

## 8. A retained bearer can survive the move without receiving its new key — VER-CR-007

**Normally:** A partial candidate inherits unchanged bearers from a shared reference. Those retained bearers still need execution-time security and recovery treatment.

**The weakness:** Retention considers both candidate and reference, but post-procedure loops name bearers in the candidate configuration.

**Scenario:** DRB1 exists only in the reference. A move selects a fresh secondary key. The literal candidate-only loop does not visit DRB1, but the final retention rule keeps it.

**Why it matters:** The bearer looks present while its operational security state remains old. If the target uses the new key, integrity checks or deciphering fail, and application traffic becomes unusable.

The effective merged-candidate interpretation supplies the missing operations. Explicitly including the bearer also avoids this particular omission.

*Clause: §5.3.5.13.8, including its reference handling, post-procedure loops, and notes.*

## 9. A key-change comparison can compare the new value against itself — VER-CR-008

**Normally:** Changing a bearer from master-key protection to secondary-key protection should trigger corresponding operational updates.

**The weakness:** A deferred condition compares the candidate against the “current” configuration after that configuration may already have been overwritten.

| Evaluation point | Comparison |
|---|---|
| Before applying candidate | Secondary versus master: different |
| After applying candidate | Secondary versus secondary: equal |

If the security-set identity is unchanged, the alternative new-counter condition can also be false.

**Why it matters:** Required key installation and packet-state transitions can be skipped. The configured selection says “secondary,” while the bearer’s operational protection still uses the previous state. A successful-looking reconfiguration can therefore leave an active application without a usable data path.

*Clauses: §5.3.5.13.8; §5.3.5.3; §5.3.5.6.5.*

## 10. The target exists inside the message, but the lookup does not reach it — VER-CR-009

**Normally:** A master-managed secondary-cell change carries the secondary configuration inside an embedded message.

**The weakness:** The target lookup checks a different nesting location.

**Scenario:** The target appears inside: secondary-group wrapper → embedded RRC message → secondary cell group → synchronization configuration.

The literal lookup checks for the secondary cell group directly in the outer message. Neither applicable-cell branch finds the target.

**Why it matters:** The network believes a prepared move exists, while the device cannot evaluate or execute it. If the current secondary connection later deteriorates and carries the application’s only bearer, service can stop despite a prepared alternative.

For a first secondary addition, the consequence can instead be failure to obtain the intended capacity.

*Clauses: §6.2.2, relevant message nesting; §5.3.5.3; §5.3.5.13.4.*

## 11. A condition update can retain an obsolete trigger or erase its necessary companion — VER-CR-010

**Normally:** Updating a candidate replaces the intended condition while retaining conditions meant to coexist.

**The weakness:** A shared replacement rule does not distinguish alternative condition fields from coexisting main/secondary fields.

**Scenarios:**

- Switching condition sources leaves an old secondary condition present; evaluation continues using that stale condition.
- Updating only a secondary condition clears its necessary main-cell companion, or vice versa.

**Why it matters:** The device can miss a needed escape from a deteriorating cell or execute without the intended joint evidence. The severe consequences require the missed move to become necessary or the prematurely chosen connection to be unusable.

*Clauses: §§5.3.5.13.3–5.3.5.13.4; §6.3.2, execution-condition fields.*

## 12. A complete replacement can retain stale bearers — CR-03, VER-CR-005

**Normally:** A complete candidate stands on its own; a partial candidate inherits from a reference.

**The weakness:** A modification updates the payload but can fail to store the flag saying the replacement is complete.

**Scenario:** A reference contains bearer R. A new complete candidate intentionally omits R. If the completeness flag is stored, R is released. If the old absent flag survives, R is inherited and retained.

**Why it matters:** The device and network disagree about which pipes and session resources exist. That can leave stale traffic paths or resource state. The mismatch alone does not establish disclosure or loss of unrelated bearers, hence Medium severity.

*Clauses: §5.3.5.13.3; §5.3.5.13.8; §6.3.2.*

## 13. Multicast content can remain attached to its previous session — VER-RB-001

**Normally:** A multicast bearer is associated with the service whose packets it carries.

**The weakness:** A permitted modification supplies a new session identity, but the existing-bearer procedure omits the corresponding reassociation action.

**Scenario:** MRB1 belonged to session A. The network modifies it to B. One reading updates the association; another leaves it attached to A while B’s content arrives.

**Why it matters:** B can be unavailable, or content can reach the wrong application-session context. Whether an application accepts that content depends on its own checks; unauthorized intelligible disclosure is not established by this association mismatch alone.

*Clauses: §5.3.5.6.7; §5.3.5.6.1; §6.3.2, MRB-ToAddMod.*

## 14. An available indirect path may not help drain queued traffic — VER-RB-004

**Normally:** A multipath device can supplement a direct path with an indirect route. A threshold controls eligibility to use the extra path.

**The weakness:** The field description covers the supported multipath arrangement, but its presence condition describes a different topology.

**Scenario:** The intended threshold is 1,600 bytes. One interpretation accepts it; another leaves the effective default at infinity. Traffic arrives faster than the direct path can drain it, but within combined-path capacity.

**Why it matters:** Queues can grow, uploads can be delayed, and packets can be discarded despite a usable additional route. A finite threshold permits additional-path use; it does not guarantee a particular split.

*Clause: §6.3.2, ul-DataSplitThreshold and related presence conditions.*

## 15. A report bearer can reset packet state where continuity was intended — VER-RB-007

**Normally:** Execution-time logic decides whether SRB5 needs a key-changing re-establishment or only buffered-data discard.

**The weakness:** A generic preconfigured flag can independently order re-establishment.

**Scenario:** A reusable candidate contains that flag for a key-changing arrival, but is reached from the same security set. The generic path resets state while execution-time logic selects the continuity-preserving case.

**Why it matters:** Reports can be rejected, discarded, or delayed because packet-numbering state differs. PDCP re-establishment resets signalling-bearer transmit state, whereas ordinary discard does not specify that same reset.

A confidentiality exploit is not established: §5.3.1.2 separately prohibits same-key COUNT reuse and assigns network responsibility for avoiding it.

*Clauses: §6.3.2, reestablishPDCP; §§5.3.5.6.3 and 5.3.5.13.8. Supplement: [TS 38.323 V19.1.0 §§5.1.2 and 5.3](https://www.etsi.org/deliver/etsi_ts/138300_138399/138323/19.01.00_60/ts_138323v190100p.pdf).*

## 16. A handover can retain a parameter the network changed — RB-10, VER-RB-005

**Normally:** The target signalling entity receives its updated configuration during DAPS handover, which temporarily supports source and target protocol stacks.

**The weakness:** The target is copied from the source, but the update branch omits dedicated SRB4/6 fields.

**Scenario:** The network changes a reordering timer from 20 to 40 ms; the target retains 20 ms.

**Why it matters:** The two sides hold different configuration baselines. However, this particular timer affects device-side reception, while the relevant SRB4/6 reports are uplink messages. The timer example therefore does not, by itself, establish loss of those reports. Its grounded consequence is Low-severity configuration divergence.

*Clauses: §§5.3.5.6.1–5.3.5.6.3; §§6.2.2–6.3.2.*

## The nine Informational source records

These have an identifiable redundancy, but no independent service failure in their stated valid scenarios.

| Findings | Normal purpose and concrete redundancy | Why it matters |
|---|---|---|
| RB-01 | defaultDRB=true already forces the separately encoded uplink-header choice | Repeats determined configuration information |
| RB-02; VER-RB-003 | For more than two duplication paths, the newer state vector controls activation and the legacy Boolean’s value is ignored | Adds encoding and configuration coupling |
| RB-03 | With three total paths, only two non-primary paths exist, but the fixed vector encodes three secondary-path bits | One bit describes no actual path |
| RB-04 | An extended multicast-channel identity supersedes the required base identity | Two identifiers are sent, but only one selects the channel |
| RB-05 | The versioned SRB4/5/6 identity supersedes the required legacy identity | Repeats bearer-identification information |
| RB-07 | A 2,000 ms extended discard timer overrides a required base timer | The base value adds no effective duration |
| RB-08 | The topology leaves only one eligible opposite-group path, but explicitly names it again | Adds no selection in that topology |
| CR-05 | A time-only condition carries a radio-reference selector that does not affect its scoped decision | Adds unused decision information |

The current schema still requires the relevant fields. These findings do not authorize omitting them.

## Strongest combinations from the chat analysis

- **Immediate execution ordering + reference-only bearer omission:** Execution can select stale key state while retained bearers also miss the operations intended to install the correct state.
- **Secondary-service failure + global bearer release:** The same secondary change can remove the master control path normally available to repair the secondary problem.

Further specification work concerns transaction ordering, old-versus-new state snapshots, bearer ownership, and the recovery paths that remain available in each severe scenario.
