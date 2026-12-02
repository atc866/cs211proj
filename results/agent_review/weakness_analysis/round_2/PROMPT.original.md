# Round 2 RRC specification review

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

Run this review on the two local CSVs beside this prompt, `radio_bearer_configuration.csv` and `conditional_reconfiguration.csv`. Use both files as supplied. Each row includes original field evidence, primary and secondary labels, and an inclusion reason. Some rows supply context through a parent, a shared name, or another message. Check which message, field and procedure the cited rule actually governs.

Review TS 38.331 §5.3.5.6 (Radio Bearer configuration) and §5.3.5.13 (Conditional Reconfiguration), including their subclauses. Read the applicable reception steps in §5.3.5.3. Full local clauses are beside the CSVs under `procedure_packets/packets/{5.3.5.3,5.3.5.6,5.3.5.13}/clauses.md`. Follow relevant field definitions, exceptions and normative references. Record any missing reference or unresolved configuration-validity condition.

Run three independent first-pass reviewers in parallel. Give each reviewer both CSVs and access to all evidence. Use the following models if available, and disclose any substitution.

1. **Functional reviewer — GPT-6.2 Sol, high.** Start with functional in either label column. For each comparison, name the parameters, the information each conveys, who interprets it, and where their scopes overlap. For example, when two entries identify a bearer or candidate cell, check whether their identities refer to the same object, their value constraints are compatible, and each representation conveys information the receiver needs.
2. **Operational reviewer — GPT-6.2 Sol, high.** Start with operational in either label column. For each comparison, state the initial state, the applicable rules, their required order if specified, and the resulting state. Follow addition, modification and release for radio bearers, and storage, replacement, removal, evaluation and execution for conditional reconfiguration. If an order is unclear, show whether reversing it changes the result. If an operation appears repeated, check what its second execution does.
3. **Cross-track reviewer — GPT-6.2 Astra, high.** Consider every row, including insufficient-evidence rows. Start each comparison with a cited functional requirement. Trace the operational steps that would satisfy it and compare their actual result under the same scenario with the required result. For example, if a stored candidate configuration is associated with an execution condition, follow the identity and condition through an update and subsequent evaluation. State which configuration the UE is required to apply and which one the steps select. Use these examples as starting points and follow the evidence.

Use Python’s csv module with an increased field-size limit to read multiline records. Use scripts for explicit structural or value comparisons, and read the full passages for interpretation. Work through related fields together. A label or inclusion reason is a routing aid.

## Evidence required for each candidate

Record the comparison and a short `rubric_evidence` explanation in the candidate row. Apply the test for the proposed weakness type:

- **Conflict:** Cite both requirements, establish why both apply in one valid scenario, and show why satisfying one prevents satisfying the other.
- **Ambiguity:** Give two readings grounded in the text and a concrete outcome for each. Identify the missing guidance that would select between them. Check whether the specification explicitly delegates the choice.
- **Redundancy:** Name the duplicated information or operation and its counterpart. Explain what the receiver would still know, or what state or output would still result, if one copy were absent within the stated scope. Check whether it serves a distinct purpose on update, release, fallback, or in a different message. Distinguish information already implied by the configuration from permission to omit a mandatory field on the wire.

After all three reviewers finish, run a fourth, independent verifier using GPT-6.2 Astra on high. Reapply the corresponding rubric test to the cited text. Check the exact spec version, scenario validity, parent conditions, and the strongest clause that might resolve the claim. For cross-track findings, verify both the functional requirement and the operational trace. In the verdict reason, identify the specific part of the test that the evidence establishes, contradicts, or leaves open. Merge duplicates and retain every source candidate ID. Assign supported, resolved_by_spec, insufficient_evidence, or data_or_classification_issue. An absent CSV excerpt alone cannot establish a weakness.

Save functional_candidates.csv, operational_candidates.csv, cross_track_candidates.csv, and verified_findings.csv in a new round_2_results/ folder beside the inputs. For each finding include a stable finding ID, procedure family, reviewer, weakness type, source candidate IDs and field paths, valid scenario, claim, concrete consequence, clause references and short supporting excerpts. In the verified file include the merged finding IDs, verdict, reason, and resolving clause where applicable. Report the rows considered per procedure and track, raw and deduplicated candidate counts, and verdict totals. Zero supported findings is valid.
