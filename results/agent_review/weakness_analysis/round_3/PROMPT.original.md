# Round 3 RRC specification review

## Weakness analysis along two tracks

- **Functional track:** Compare related parameters for inconsistent meanings, incompatible constraints, unclear interpretations, and duplicated information.
- **Operational track:** Compare related rules for conflicting actions, unclear execution order, inconsistent state handling, and repeated or unnecessary operations.
- **Cross-track checks:** Examine whether operational rules can satisfy the functional requirements.

## What qualifies as a weakness

- **Conflict:** Two applicable rules impose incompatible requirements under the same valid scenario.
- **Ambiguity:** The specification leaves multiple materially different interpretations or actions possible without sufficient guidance to resolve them. Explicitly permitted implementation choices are not automatically weaknesses.
- **Redundancy:** A parameter, representation, or operation duplicates another or adds no independent effect within the stated scope. Similar names or descriptions alone do not establish redundancy.

Give each reviewer and the verifier both rubric sections above verbatim in their task instructions. The track determines what to compare. The weakness type determines what the evidence must establish. Each reviewer may identify any of the three weakness types.

## Inputs and scope

Run this review on the two local CSVs beside this prompt, `rrc_connection_release.csv` and `rrc_connection_resume.csv`. Use both files as supplied. Each row includes original field evidence, primary and secondary labels, and an inclusion reason. Some rows supply context through a parent, a shared name, or another message. Check which message, field and procedure the cited rule actually governs.

Review TS 38.331 v19.3.0 §5.3.8 (RRC connection release) and §5.3.13 (RRC connection resume), including their subclauses. Read the full procedure text in `procedure_packets/packets/5.3.8/clauses.md` and `procedure_packets/packets/5.3.13/clauses.md` beside the CSVs. Follow relevant field definitions and normative references, including steps delegated to other procedures. Record any missing reference or unresolved condition. The same candidate ID can appear in both inputs. Keep both procedure contexts when comparing its uses.

Run three independent first-pass reviewers in parallel. Give each reviewer both CSVs and access to all evidence. Use the following models if available, and disclose any substitution.

1. **Functional reviewer — GPT-6.2 Sol, high.** Start with functional in either label column. For each comparison, name the parameters, the information each conveys, who interprets it, and where their scopes overlap. Trace the identifiers supplied in `suspendConfig` to the identity field in each resume request format. Check who chooses the format, which value the UE supplies, and whether each representation carries independent information under the applicable conditions.
2. **Operational reviewer — GPT-6.2 Sol, high.** Start with operational in either label column. Follow release with and without suspension, then the applicable resume initiation, response and failure branches. For timer and state-handling comparisons, record the initial state, governing conditions, order of actions and resulting state. Check whether two obligations can actually apply to the same UE at the same point.
3. **Cross-track reviewer — GPT-6.2 Astra, high.** Consider every row, including rows with insufficient classification evidence. Begin with a cited functional requirement. Follow one item of state at a time from an RRCRelease carrying `suspendConfig`, through RRC_INACTIVE, to its next use. Compare successful RRCResume (§5.3.13.4) with the RRCSetup fallback (§5.3.13.7) and follow any delegated steps. Identify what is stored, what each branch needs, what is restored or discarded, and when. Check that the required value is available at the point of use. Compare only obligations whose conditions hold. Explore other evidence-backed comparisons in both procedures.

Stream the CSVs with Python’s csv module and an increased field-size limit. First scan candidate IDs, field paths, labels and inclusion reasons. Start the close reading with the 35 release and 116 resume rows whose inclusion reason contains `Direct field reference`, plus the procedure message and state structures. Use the wider set to follow each comparison. Fetch full evidence for the IDs under review in small groups and follow the parent conditions in the clause files. Distinguish rows screened from rows whose full evidence was examined when reporting coverage. Use scripts for explicit structural or value comparisons, and read the full passages for interpretation. Work through related fields together. A label or inclusion reason is a routing aid.

## Evidence required for each candidate

Record the comparison and a short `rubric_evidence` explanation in the candidate row. Apply the test for the proposed weakness type:

- **Conflict:** Cite both requirements, establish why both apply in one valid scenario, and show why satisfying one prevents satisfying the other.
- **Ambiguity:** Give two readings grounded in the text and a concrete outcome for each. Identify the missing guidance that would select between them. Check whether the specification explicitly delegates the choice.
- **Redundancy:** Name the duplicated information or operation and its counterpart. Explain what the receiver would still know, or what state or output would still result, if one copy were absent within the stated scope. Check whether it serves a distinct purpose on update, release, fallback, or in a different message. Distinguish information already implied by the configuration from permission to omit a mandatory field on the wire.

After all three reviewers finish, run a fourth, independent verifier using GPT-6.2 Astra on high. Reapply the corresponding rubric test to the cited text. Check the exact spec version, scenario validity, parent conditions, and the strongest clause that might resolve the claim. For cross-track findings, verify both the functional requirement and the operational trace. In the verdict reason, identify the specific part of the test that the evidence establishes, contradicts, or leaves open. Merge duplicates and retain every source candidate ID. Assign supported, resolved_by_spec, insufficient_evidence, or data_or_classification_issue. An absent CSV excerpt alone cannot establish a weakness.

Keep candidate files separate until independent verification. Write a header-only CSV for a track with zero candidates. Save functional_candidates.csv, operational_candidates.csv, cross_track_candidates.csv, and verified_findings.csv in a new round_3_results/ folder beside the inputs. For each finding include a stable finding ID, procedure family, reviewer, weakness type, source candidate IDs and field paths, valid scenario, claim, concrete consequence, clause references and short supporting excerpts. In the verified file include the merged finding IDs, verdict, reason, and resolving clause where applicable. Report the rows considered per procedure and track, raw and deduplicated candidate counts, and verdict totals. Zero supported findings is valid.
