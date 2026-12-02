# Project J: final status and presentation plan

**V5 rebuild update.** The missing parser and database builder described in
this earlier status report are now included. See the [rebuild commands and
v5 evidence review](../README.md#review-and-rebuild-v5) for the current handoff.


**Andrew’s proposed change for Section 5.** When a field matches a numbered
procedure step in TS 38.331 Section 5, include the full text of the specific
clause containing that step in the field’s evidence packet. For example, the
`p-Max-r19` packet would include the `1>` and `2>` conditions that govern the
`3> apply the p-Max in sib1-RequestConfig for UL;` action. This is proposed
for the next packet build.

**Proposed handling of fields with insufficient evidence.** The v5 review
marked 2,631 fields as “Field role needs stronger evidence.” After the parser
fixes and proposed Section 5 full-clause change, rebuild the packets and
reassess those fields. Send fields with sufficient evidence through LLM
reclassification. For the rest, keep each field and its packet in the
inventory, mark its status as “Insufficient evidence for field role,” and skip
classification and manual review for this pass.

## What is complete

- The Week 4 inventory covers 6,968 records: 899 original indexed candidates
  and 6,069 supporting, message, and UE-variable records.
- Week 5 provides a searchable TS 38.331 v19.3.0 clause index. Week 6 creates
  source-linked evidence packs and records internal and external references.
- Week 7 labels every inventory record Functional or Operational, builds
  comparison groups and parent/child links, retrieves top-K context, and
  screens related records for possible weaknesses. Numbered procedure excerpts
  retain the complete enclosing condition chain, else/else-if alternatives,
  and their nested actions.
- Week 8 assigns a disposition and evidence chain to all 6,931 screening
  leads. Current statuses are 1 confirmed, 3,029 rejected, and 3,901
  unresolved. The confirmed eRedCap example is checked against TS 38.331
  clauses 6.2.2 and 5.2.2.4.2. The unresolved rows are not claims that a
  defect exists.
- The new tree viewer connects all 6,968 candidate IDs to source passages,
  declarations, linked fields, and procedure context. Its checked-in HTML
  can be opened offline.

## Current verification

The Week 7 audit passes for all 6,968 records. It checks classification-rule
consistency, comparison-group links, procedure records, top-K evidence, and
clause IDs. The Week 8 output has one review row and one evidence-chain record
for each of the 6,931 leads. The Week 7 rebuild keeps complete numbered
condition chains and else/else-if actions in procedure excerpts.

The tree source index and database builder are now included under
`week6_tool_local/`. The root README documents the ordered rebuild. After
rebuilding, rerun the tree checks if the parser or source snapshot changes.

## Results to present

1. **Question:** Can parameters or rules conflict, remain ambiguous, or
   duplicate behavior within a defined scenario?
2. **Scope:** 6,968 candidate records from TS 38.331 v19.3.0, including the
   original inventory and the additional supporting records.
3. **Method:** classify records by their direct role; retrieve definitions,
   procedure uses, parent/child context, and cross-references; compare within
   functional, operational, and cross-track groups.
4. **Evidence navigation:** show the tree viewer moving from one candidate to
   related declarations, source passages, and procedure context. Explain that
   retrieval supplies context and does not decide applicability by itself.
5. **Finding:** walk through the eRedCap 1 Rx/2 Rx example. State the joint
   support and barred/notBarred conditions, cite both TS 38.331 clauses, and
   explain the consequence described in the project deck.
6. **Review results:** report 1 confirmed example, 3,029 rejected leads, and
   3,901 unresolved leads. Explain that unresolved means evidence was not
   enough to prove or disprove a conflict.
7. **Limits and next steps:** the current source snapshot is one TS version;
   external specifications are incomplete; and two cited local targets are
   absent.

## Remaining project work

- Review unresolved Week 8 leads against full conditions, exceptions, and
  cited text; prioritize leads with specific scenarios and source chains.
- Decide whether the two absent local reference targets and the external
  specification gaps can be resolved with the project’s available sources.
- Turn the outline above into the final presentation and check its citations
  against the evidence files before presenting.
- Confirm the intended GitHub repository before pushing. The current `origin`
  is `atc866/cs211proj`.

## Advisor progress note draft

We completed the candidate inventory and the scripts for classifying
parameters, retrieving their specification context, and screening for
possible conflicts. We also added a linked evidence viewer and reviewed every
screening lead; one example is confirmed, 3,029 leads were rejected, and 3,901
remain unresolved because the available evidence does not establish whether
they are real problems. We are preparing the final presentation and the latest
retrieval now keeps complete numbered if/else branch context.
