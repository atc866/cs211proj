# ROUND 4 — Radio-link failure and re-establishment

Copied from the completed analysis presented in chat. These are classifications of potential consequences under the stated scenarios, not estimates of occurrence frequency. Confidence describes the causal reasoning and assumptions. Clause references are to TS 38.331 V19.3.0 unless otherwise specified.

Here, many findings arise after a connection has already failed. Their additional impact must be distinguished from that original failure.

## Classification

| Finding | Main potential impact | Severity | Confidence |
|---|---|---|---|
| Codex RLF-01 | Missing/inconsistent access-failure evidence | Medium | High |
| Codex RLF-02 | Secondary-link snapshot attributed to the wrong event | Medium | High |
| Codex RLF-03 | Simultaneous events receive an invented order | Low | High |
| Codex RLF-04 | Paired handover counted as ordinary handover | Medium | High |
| Codex RLF-05 | Empty candidate result lacks a present-list encoding | Low | High |
| Codex RLF-06 | Failure interval has an unclear endpoint | Low | High |
| Codex RLF-07 | Relay recovery report asks for a nonexistent secondary cell | Medium | High |
| Codex RE-03 | Repeated release of already released mobility state | Informational | High |
| Codex RE-04 | Shared-configuration deletion leaves a dangling measurement association | Medium | High |
| Codex RE-05 | Later relay failure contaminates an earlier report | Medium | High |
| Codex RE-06 | Later inter-system failure contaminates an earlier report | Medium | High |
| Gemini VER-RLF-001 | Overlaps RLF-01 | Medium | High |
| Gemini VER-RLF-002 | Overlaps RLF-04 | Medium | High |
| Gemini VER-RLF-003 | Overlaps RLF-02 | Medium | High |
| Gemini VER-RLF-004 | Overlaps RLF-06 | Low | High |
| Gemini VER-REEST-001 | Prepared recovery is dismantled by conflicting fallback | High | High |
| Gemini VER-REEST-002 | Relay recovery retains actionable old connection state | High | Medium |
| Gemini VER-REEST-003 | Relay-channel suspension differs between recovery routes | Medium | Medium |
| Gemini VER-REEST-004 | Overlaps RE-03 | Informational | High |
| Gemini VER-REEST-005 | Private-network authentication inputs disagree | High | High |
| Gemini VER-XPROC-001 | Fast-recovery timeout bypasses a prepared recovery option | High | High |

## 1. Prepared recovery can be immediately dismantled — VER-REEST-001

This is the same underlying control-flow subject as round 2’s CR-10.

**Normally:** After losing the main link, the device selects a suitable cell and applies a previously prepared conditional-handover configuration.

**The weakness:** Separate CHO and LTM if blocks followed by an else can order both prepared recovery and ordinary fallback.

**Scenario:**

1. The device enables CHO recovery, not LTM recovery.
2. Its original link fails.
3. It selects prepared target C before the search timer expires.
4. It applies C’s stored configuration.
5. The false LTM condition leads into fallback.
6. Fallback resets radio state, suspends bearers, removes prepared entries, and starts another recovery exchange.

**Why it matters:** A usable recovery option can be dismantled after selection. The network can receive an ordinary re-establishment request instead of completion of the prepared move.

If that exchange cannot verify context or obtain a timely response, the device can fall to idle or establish a new connection with the old bearer context released.

The original DOCX preserves the problematic branch levels; the finding is not caused by flattened extraction.

*Clauses: §§5.3.7.2–5.3.7.4; §5.3.5.3; §§5.3.7.7–5.3.7.8.*

## 2. Relay recovery can retain an old direct-cell move that becomes active at the wrong time — VER-REEST-002

**Normally:** A device changing from a failed direct connection to relay recovery needs a coherent cleanup and transition.

**The weakness:** Cleanup is deferred to preserve prepared recovery options, but the relay-selection branch omits the deferred cleanup performed by ordinary cell fallback.

**Scenario:**

1. The device has a stored direct-cell CHO candidate C.
2. Its main link fails.
3. Cleanup is deferred because prepared recovery is enabled.
4. It instead selects suitable relay R and sends a re-establishment request.
5. Assume the retained CHO entry remains evaluable.
6. Its conditions become true while the relay response is pending.
7. The device applies the direct-cell move.
8. C’s access fails—for example, downlink conditions pass but its uplink is unusable.

**Why it matters:** The device can abandon a viable relay recovery transaction to pursue an old direct-cell move that fails. This can prolong the outage or lead to another recovery cycle.

The High scenario requires retained state to become consequential; missing cleanup alone does not guarantee that continuation. Confidence is therefore Medium.

*Clauses: §§5.3.7.2, 5.3.7.3a and 5.3.7.4; §§5.3.5.13.4–5.3.5.13.5.*

## 3. Correct security keys can still fail private-network authentication — VER-REEST-005

**Normally:** During re-establishment, both sides calculate a short authentication value using the same old security context and target identity.

**The weakness:** One rule selects the first public-network entry’s cell identity; another directs subsequent procedures to use the selected private-network entry. A shared public/private cell can advertise different identities.

**Scenario:**

- Public entry: cell identity A.
- Selected private-network entry: cell identity B.
- A and B differ.
- Device and verifier otherwise agree on the source context, key, and algorithm.
- One calculates over A; the other over B.

**Why it matters:** A legitimate device with the correct key can fail verification of its existing context. The network may require fresh setup, releasing the old radio bearer context and interrupting continuity.

This is an authentication-input disagreement, not necessarily selection of the wrong secret key.

Different inputs also do not guarantee different 16-bit truncated outputs. The failure scenario explicitly assumes their tokens differ.

The scenario does not depend on the public identity list being absent; that list is mandatory in the relevant structure.

*Clauses: §5.2.2.4.2; §5.3.7.4; §7.4, VarShortMAC-Input; §6.3.2.*

## 4. A fast-recovery timeout can bypass the next prepared recovery option — VER-XPROC-001

**Normally:** A device whose main link fails can first attempt repair through its surviving secondary path. If that times out, it can attempt another recovery mechanism.

**The weakness:** Timeout is listed as a distinct initiation trigger, while later prepared-recovery actions refer to specific original failure causes.

**Scenario:**

1. Main-link failure starts fast recovery through the secondary path.
2. T316 expires without restoring the main connection.
3. Re-establishment begins.
4. A suitable prepared LTM target is found.
5. The root-cause interpretation permits prepared recovery because the chain began with main-link failure.
6. The immediate-trigger interpretation sees only T316 expiry and takes ordinary fallback.

**Why it matters:** The device can bypass a usable prepared switch and enter a different transaction that cannot verify the old context or times out. The user then experiences an additional interruption after already waiting through fast recovery.

If ordinary re-establishment succeeds, the consequence can be limited to changed recovery behavior or timing.

*Clauses: §5.3.10.3; §§5.7.3b.2, 5.7.3b.4–5.7.3b.5; §§5.3.7.2–5.3.7.6.*

## 5. Cleanup can leave a measurement association that later comes back to life — RE-04

**Normally:** Recovery removes obsolete measurement identities and their associated reporting configurations.

**The weakness:** Two identities share a reporting configuration. Cleanup deletes that shared configuration while still using it to decide which remaining identities qualify for deletion.

**Scenario:** Identity 1 is processed first and deletes shared configuration 1. An in-place lookup for identity 2 then cannot classify it, leaving a dangling association.

Later:

1. Recovery succeeds and the leftover state remains.
2. The network reuses reporting-configuration identifier 1.
3. The orphan identity now points to an existing configuration again.
4. If its measurement object remains usable, unintended evaluation or reports can occur.

**Why it matters:** A device can send reports for an association the network believes was removed, consume measurement resources, or produce information the network cannot correlate.

This does not establish that an unknown report necessarily drops the connection. The concrete consequence is persistent configuration disagreement that becomes operational upon reuse.

*Clauses: §5.3.7.3; §§5.5.2.3, 5.5.2.6–5.5.2.7; §§5.5.3.1 and 5.5.4.1.*

## 6. A relay’s forwarding channels can miss suspension — VER-REEST-003

**Normally:** A relay pauses its forwarding channels during recovery, then resumes or rebuilds them coherently.

**The weakness:** Immediate cleanup explicitly suspends network-facing relay channels; deferred cleanup omits that channel type.

**Scenario:** A relay defers cleanup for prepared recovery, then takes ordinary fallback to another cell. Its own bearers are suspended, but the omitted forwarding-channel state can remain unsuspended.

**Why it matters:** The relay and network can disagree about channel lifecycle during recovery. Multiple dependent devices may be affected by additional recovery inconsistency.

However, the relay’s original radio failure already disrupts service, remote devices must be notified, and the procedure releases the relay adaptation entity. Unsuspended lower-layer channels do not prove that a complete forwarding path remains active.

The additional impact is the inconsistent recovery state, not every interruption experienced by the relay’s dependents.

*Clauses: §§5.3.7.2–5.3.7.3; §5.3.10.3; §5.3.5.5.13.*

## 7. A later failure can rewrite the story of an earlier one — RE-05, RE-06

**Normally:** A retained failure report describes one event and its associated recovery outcome.

**The weakness:** A later recovery timeout can update the older report without checking event ownership.

**RE-05 scenario:** A direct-link failure successfully recovers, and its report remains stored. Later, a relay-link failure leads to an unsuccessful recovery search. The older direct-link report acquires “no suitable cell found.”

**RE-06 scenario:** An earlier NR failure successfully recovers. A later failed move to UTRA-FDD does not replace that report, but the later search outcome is written into it.

**Why they matter:** The network receives old cell identities and causes combined with another event’s failed-search result. It can investigate the wrong location or mechanism, or derive misleading coverage statistics.

The report contamination did not cause the later failure. Its impact is incorrect diagnosis and any consequential network decision based on that diagnosis.

*Clauses: §5.3.7.6; §5.3.10.5; §5.7.10.3; RE-05 additionally §5.8.9.3; RE-06 additionally §5.4.3.5.*

## 8. Access failure can lose its useful supporting evidence — RLF-01, VER-RLF-001

During listen-before-talk failure while random access is ongoing, the content procedure requires access history while the field-presence description excludes it.

The failure cause can still be reported, but information about attempted resources, blocked attempts, and beams can be missing or inconsistently accepted.

**Why it matters:** A network using those details to select corrective resource changes can address the wrong resources or leave ineffective ones unchanged. That downstream decision is a stated assumption; the diagnostic conflict does not itself cause the original radio failure.

*Clauses: §5.3.10.5; §6.2.2, ra-InformationCommon; §5.7.10.5.*

## 9. A healthy secondary-link snapshot can be interpreted as secondary-link failure evidence — RLF-02, VER-RLF-003

The report-building procedure requests secondary-cell measurements at a main-link failure, but the field description anchors them to a secondary failure or failed secondary-cell change.

**Scenario:** The main link fails while the secondary link remains healthy.

**Why it matters:** A consumer can place that healthy snapshot into the wrong failure population or omit useful evidence that the alternate link remained viable. If those populations guide configuration, the operator can change the healthy side rather than the failing one.

*Clauses: §5.3.10.5; §6.2.2, measResultLastServPSCell.*

## 10. A paired handover can be counted as an ordinary handover — RLF-04, VER-RLF-002

A move involving both main and secondary targets satisfies both a general conditional-handover category and a more specific paired category.

**Why it matters:** Assigning paired failures to the ordinary category can distort comparisons between the procedures. A network can reduce use of the wrong mechanism or miss coordination problems in paired moves.

This affects diagnostic classification, not the original execution itself.

*Clauses: §5.3.10.5; §6.2.2, lastHO-Type.*

## 11. Relay recovery is asked to identify a secondary cell that does not exist — RLF-07

A multipath device can have a direct path and a relay path without any secondary cell group. After fast recovery times out, the common reporting rule nevertheless asks it to identify its PSCell—the secondary group’s main cell.

**Why it matters:** The device cannot truthfully supply that identity, weakening topology and failure attribution. The recovery action is separately specified, so the assignment does not by itself establish that the device must remain stuck.

*Clauses: §5.3.10.3; §§5.7.3b.2–5.7.3b.5; §3.1.*

## The remaining Low and Informational findings

| Findings | Concrete consequence | Why the impact is bounded |
|---|---|---|
| RLF-03 | Two conditions become true simultaneously, but the report must identify one as first | Changes encoded ordering/statistics; it does not establish changed execution timing |
| RLF-05 | Excluding already reported candidates leaves an empty list, but a present list requires at least one entry | Construction ambiguity remains, but those candidates already appear elsewhere |
| RLF-06; VER-RLF-004 | A handover fails, while the interval definition names radio-link failure as its endpoint | Changes whether/how a diagnostic interval is supplied, not a direct recovery command |
| RE-03; VER-REEST-004 | LTM configuration is released again after it was already released | With no intervening configuration, there is no additional state to remove |

*Clauses: §5.3.10.5; §§6.2.2–6.3.2; §§5.3.7.2–5.3.7.3; §5.3.5.18.7.*

## Strongest combinations from the chat analysis

- **Recovery-path selection + private-network authentication mismatch:** Bypassing a prepared switch can send the device into ordinary re-establishment, where differing identity inputs prevent context verification.
- **Disrupted recovery + inaccurate diagnostics:** A real continuity problem can be followed by incomplete or misattributed evidence, making the underlying problem harder to identify.

Further specification work concerns transaction ordering, old-versus-new state snapshots, bearer ownership, per-entry diagnostic authorization, and the recovery paths that remain available in each severe scenario.
