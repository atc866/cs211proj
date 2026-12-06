# ROUND 3 — Connection release and resume

Copied from the completed analysis presented in chat. These are classifications of potential consequences under the stated scenarios, not estimates of occurrence frequency. Confidence describes the causal reasoning and assumptions. Clause references are to TS 38.331 V19.3.0 unless otherwise specified.

An inactive device keeps a suspended connection context so it can resume quickly. An idle device has discarded that retained connection context.

## Classification

| Finding | Main potential impact | Severity | Confidence |
|---|---|---|---|
| Codex RL-01 | Dedicated frequency steering is lost | Medium | High |
| Codex RL-02 | Duplicate reset of signalling delivery state | Low | High |
| Codex RL-05 | Accepted positioning activation does not start | Medium | High |
| Codex RS-01 | Intermittent failures appear consecutive | Medium | High |
| Codex RS-03 | Generic measurement-availability flag repeats subtype information | Informational | High |
| Codex RS-04 | Same transition produces different internal release causes | Low | High |
| Codex RS-06 | Conditional cross-network diagnostic/location disclosure | High | Medium |
| Gemini VER-REL-003 | Overlaps RL-02’s duplicate reset | Low | High |
| Gemini VER-RES-001 | Positioning initiation or emergency treatment is missed | High | Medium |
| Gemini VER-RES-002 | Positioning requests bypass access barring | High | Medium |
| Gemini VER-RES-003 | Cell movement skips positioning cleanup/update | Medium | High |
| Gemini VER-RES-004 | Valid retained diagnostic history is erased | Medium | High |
| Gemini VER-RES-005 | Reporting preferences survive or disappear unexpectedly | Low | High |
| Gemini VER-XPROC-001 | Relay-connected device cannot perform the required identity update | High | Medium |
| Gemini VER-XPROC-002 | Positioning activation excludes required message/cause variants | High | Medium |
| Gemini VER-XPROC-003 | Timing handoff prevents connection completion or uplink data | High | Medium |
| Gemini VER-XPROC-004 | Device/network authenticate different source identities | High | High |

## 1. The device can authenticate a different connection history from the network — VER-XPROC-004

**Normally:** A resuming device sends a short authentication token calculated from its retained security context and specified cell/device identities.

**The weakness:** Re-suspension updates stored identifiers to the cell handling that exchange, while the authentication-input definition still refers to the cell where the device was connected before suspension.

**Scenario:**

1. The device was connected in A, using identifier 0x1234.
2. It is suspended.
3. It moves to B and requests an update.
4. B returns it to inactive without entering connected state, replacing stored identifiers with B’s values.
5. At the next resume, the device uses A’s literal pre-suspension tuple while the network uses B’s updated tuple.

**Why it matters:** Even with the correct shared key, the parties can calculate different authentication values. When the truncated values differ, a legitimate request fails verification. Outgoing data or a response to paging can be delayed or fail until fresh setup succeeds.

Different inputs do not guarantee different truncated outputs; the scenario explicitly concerns a mismatch. The consequence is authentication-related availability loss, not established forgery or key compromise.

*Clauses: §5.3.8.3; §5.3.13.3; §7.4, VarResumeMAC-Input.*

## 2. A relay-connected device is instructed to use an identifier it does not possess — VER-XPROC-001

**Normally:** A remote device communicating through another device’s relay retains relay-appropriate identity information for its next resume.

**The weakness:** For the supported non-area-update response, the remote-identity field must be absent. Its absence selects a branch requiring a direct-radio identifier.

**Scenario:** A relay-only device resumes for outgoing data and is returned to inactive. It has no direct device/base-station C-RNTI, but the selected branch requires that value to update its context.

**Why it matters:** The device cannot perform the specified update using an identity from its actual connection. If it and the network subsequently retain different authentication tuples, its next resume can fail.

A new setup or usable direct path can restore service. The undefined update does not prescribe one inevitable device response, which makes the end-to-end confidence Medium.

*Clauses: §§5.3.8.2–5.3.8.3; §6.2.2, L2RemoteUE; §§5.3.13.3 and 7.4.*

## 3. Timing permission can be lost while the connection is being restored — VER-XPROC-003

**Normally:** A timer records how long a device may rely on its uplink timing alignment. Moving from configured-grant small-data transmission to a normal connection requires a coherent timing handoff.

**The weakness:** The procedure can need a dedicated timing-group identifier and timer before the relevant configuration has been restored—or after it has been discarded.

**Scenario:**

1. The device has valid same-cell configured-grant small-data resources.
2. Its special small-data timing permission is valid; the ordinary timing timer is not running.
3. The network returns setup fallback or the supported full-configuration resume.
4. The special timer is stopped.
5. The procedure reaches the ordinary-timer start before the needed dedicated configuration is available.
6. Incoming replacement configuration is applied later.

**Why it matters:** The device can progress toward connected state without ordinary uplink permission. Expected completion signalling or application data may not be transmitted.

MAC rules restrict uplink transmission when the applicable timing timers are not running, with specified exceptions such as random access. A later timing-advance exchange can therefore restore progress.

The non-running ordinary timer is essential: if an earlier exchange already refreshed it, this particular harmful handoff may not arise.

*Clauses: §§5.3.3.4, 5.3.13.3–5.3.13.4; §5.3.5.11; §6.3.2, timing-group configuration. Supplement: [TS 38.321 V19.1.0 §5.2](https://www.etsi.org/deliver/etsi_ts/138300_138399/138321/19.01.00_60/ts_138321v190100p.pdf).*

## 4. The network accepts positioning, but the activation instruction is not reached — RL-05, VER-XPROC-002

**Normally:** An inactive device can activate preconfigured positioning signals without maintaining a full active connection.

These SRS signals are known transmissions that network receivers measure to help locate the device.

**The weakness:** The activation guard recognizes one request name and one cause value. Other rules can require a different message format or the emergency cause.

**Scenario:**

1. The device has a valid positioning preconfiguration.
2. The cell requires the full-identifier request, RRCResumeRequest1.
3. The network accepts activation and returns release-with-suspension.
4. The activation clause names RRCResumeRequest, so an exact-name interpretation does not start positioning.

The Gemini finding also covers emergency operation: the required cause is emergency, while activation tests for the positioning-specific cause.

**Why it matters:** The network can reserve measurement resources and expect signals that never start. Area-specific SRS activation is a network-coordinated positioning service, so missing transmissions can deprive it of the required observations.

RL-05’s ordinary full-identifier case is Medium. The broader Gemini case is High when timely emergency location depends on this path and adequate alternatives are unavailable. That does not establish failure of the emergency call itself.

*Clauses: §§5.3.13.2–5.3.13.3; §5.3.8.3; §5.7.20. Supplement: [TS 38.305 V19.1.0 §§7.14.3–7.14.4](https://www.etsi.org/deliver/etsi_ts/138300_138399/138305/19.01.00_60/ts_138305v190100p.pdf).*

## 5. Positioning requests can miss their purpose assignment or receive emergency treatment too late — VER-RES-001

**Normally:** Before accessing the network, the device selects the appropriate access treatment and explains why it is requesting service.

**The weakness:** Positioning triggers appear among radio-layer-initiated events, but their cause-setting instructions are nested under the upper-layer-triggered branch. In that branch, an access check can also precede emergency-category selection.

**Scenario:** A positioning request follows the radio-layer path and never reaches its required cause assignment. Alternatively, an emergency-related request is checked using an initially barred category and exits before reaching the instruction selecting the allowed emergency category.

**Why it matters:** Positioning can fail before configuration or activation begins. For a time-critical service depending on those measurements, this can become serious service unavailability.

If upper layers already provide the emergency category, that particular ordering scenario does not occur.

*Clause: §5.3.13.2; mandatory request cause under §6.2.2.*

## 6. Positioning-driven movement can bypass the network’s congestion control — VER-RES-002

**Normally:** Unified Access Control lets the network bar selected attempts during congestion while allowing others.

**The weakness:** A positioning cell-change branch selects the access category but omits the explicit check and barred-attempt exit.

**Scenario:** Many non-exempt inactive devices move into cells requiring positioning updates. Category 8 is configured with a legal factor that bars those attempts. Under literal execution without the check, they nevertheless send resume requests.

**Why it matters:** Requests that the network intended to suppress can consume a shared access or processing bottleneck.

A simple conditional capacity argument is B ≤ C < B+N. Here, B is ordinary allowed demand, C the service interval’s capacity, and N the otherwise-barred positioning demand. The added requests can push the shared resource beyond capacity, delaying legitimate traffic beyond its deadline.

This is a congestion-control bypass, not subscriber-authentication bypass. Separate capacity, spare headroom, or later rejection controls can limit it.

*Clauses: §§5.3.13.2 and 5.3.13.6; §§5.3.14.2 and 5.3.14.5.*

## 7. Clearing access barring can skip positioning cleanup at the same cell change — VER-RES-003

**Normally:** Moving outside a positioning validity area stops or updates the old configuration.

**The weakness:** An exclusive branch first handles a running barring timer, preventing later positioning branches from executing.

**Scenario:** The device has active positioning in area A and a running T390 barring timer from an unrelated attempt. It reselects to B outside positioning area A but inside its notification area. The branch stops T390 and skips positioning cleanup/update.

**Why it matters:** The device retains stale positioning state and the network can miss the intended movement notification and new resource allocation.

Continued physical transmission is a further condition, not an automatic consequence. MAC timing and signal-change validation can still suppress positioning transmissions.

*Clauses: §5.3.13.6; §5.3.14.4. Supplement: TS 38.321 V19.1.0 §§5.26.1–5.26.2.*

## 8. Old-network diagnostic history can survive into another network’s reporting — RS-06, VER-RES-004

**Normally:** A device retains several failure reports, with network identities, so the appropriate network can retrieve its diagnostic history.

**The weakness:** Consecutive network-identity conditions and one clearing action leave the clearing connector and access-mode scope unclear.

There are two different impact scenarios.

**Diagnostic-loss scenario:** Valid same-network history is cleared, leaving only the newest failure. The network loses the earlier pattern across cells. This is the Medium impact emphasized by VER-RES-004.

**Conditional privacy scenario:**

1. The retained list contains failures from network P.
2. The device registers on Q and experiences another resume timeout.
3. Under the non-clearing interpretation, P’s entries survive.
4. The newly created single report belongs to Q.
5. After reconnection, Q requests the failure history.
6. Under the ordinary alternative-gate interpretation of the retrieval clause, Q’s current report satisfies the matching-network gate.
7. The copying sequence contains no explicit per-entry network filter, allowing the old list to accompany it.

**Why it matters:** The retained records can contain old cell identities, elapsed times, neighbour measurements, and optional detailed location information.

The privacy consequence requires Q not to be authorized to receive P’s records. Different network identifiers alone do not establish that boundary: shared infrastructure, common ownership, or an authorized arrangement can change the conclusion.

It also depends on the stated retrieval-guard interpretation. Those dependencies are why the High potential privacy impact has Medium confidence.

Separately, stale entries can consume the four-entry list and reduce capacity for useful newer history.

*Clauses: §5.3.13.5; §5.7.10.3; §5.3.3.7; §§6.2.2 and 6.4.*

## 9. Network steering preferences can disappear immediately — RL-01

**Normally:** A release message can tell the inactive/idle device which frequencies to prefer for future access.

**The weakness:** One rule stores the newly supplied list, while another deletes dedicated priorities on a state change.

**Scenario:** Dedicated priorities prefer frequency A for five minutes, but broadcast priorities prefer B. A retaining device chooses A; a deleting device follows B.

**Why it matters:** If A was intended to relieve congestion on B, the network’s steering fails and later access can encounter more delay. Both frequencies can remain suitable, so loss of coverage is not inherent.

TS 38.304 specifies the dedicated-priority lifetime and state-change deletion behavior underlying this interaction.

*Clauses: §§5.3.8.3, 5.3.11 and 5.3.13.9. Supplement: [TS 38.304 V19.3.0 §5.2.4.1](https://www.etsi.org/deliver/etsi_ts/138300_138399/138304/19.03.00_60/ts_138304v190300p.pdf).*

## 10. Intermittent failures can look like an uninterrupted streak — RS-01

**Normally:** A diagnostic field reports consecutive connection failures in the same cell.

**The weakness:** Its count can survive intervening successful connections and be incremented later.

**Scenario:** Failure → success → failure → success → failure. The latest genuine streak is one, but the retained count can become three and eventually reach its saturation value of eight.

**Why it matters:** Network staff or optimization logic can mistake intermittent failures for persistent inability to connect and prioritize the wrong corrective action. The report error does not itself cause the original failures.

*Clauses: §6.2.2, numberOfConnFail; §5.3.13.5; §5.7.10.3.*

## 11. Duplicate signalling reset — RL-02, VER-REL-003

The procedure resets SRB1’s delivery entity in a general loop and then resets it again. With no intervening traffic or state change, the second operation acts on already-reset buffers, timers, and variables.

The consequence is redundant work and implementation complexity, rather than a second independent packet-loss event. RLC re-establishment’s reset actions are explicitly defined in TS 38.322.

*Clause: §5.3.8.3. Supplement: [TS 38.322 V19.1.0 §5.1.2](https://www.etsi.org/deliver/etsi_ts/138300_138399/138322/19.01.00_60/ts_138322v190100p.pdf).*

## 12. Same movement, different internal release cause — RS-04

During an outstanding NR resume, reselection to LTE can invoke both a resume-failure cause and an other cause.

Both routes discard the inactive context. The additional weakness is disagreement in the explanation passed to upper software, which can affect diagnosis or cause-dependent policies. A particular mandatory retry difference has not been established.

*Clauses: §§5.3.13.3, 5.3.13.6 and 5.3.13.12; §5.3.11.*

## 13. Assistance-reporting permissions can unexpectedly survive — VER-RES-005

Two reporting preferences can remain in stored inactive state under one reading and be removed under another.

After resume, the network can therefore receive unexpected preferences or fail to receive ones it anticipated. These reports can affect scheduling or power-saving decisions, but they are preferences—not permission for the device to disregard scheduled radio operation.

*Clauses: §§5.3.8.3 and 5.3.13.2–5.3.13.3; §§5.7.4.2–5.7.4.3.*

## 14. A generic availability flag repeats subtype information — RS-03

In the supported message scope, Bluetooth/WLAN measurement-availability flags already imply generic logged-measurement availability.

The repeated fact adds schema and processing complexity, but no material connection or security consequence was identified.

*Clauses: §5.3.13.4; §6.2.2, RRCResumeComplete; §6.3.4.*

## Strongest combinations from the chat analysis

- **Resume-authentication failure + timing-handoff failure:** Setup fallback is a recovery opportunity, but can encounter the timing weakness if its separate conditions also apply.
- **Missed positioning update + activation guard mismatch:** A later positioning attempt may encounter another failure stage rather than reliably repairing stale state.

Further specification work concerns per-entry diagnostic authorization and the recovery paths that remain available in each severe scenario.
