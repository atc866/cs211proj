# How the analysis works

The pipeline turns the specification and parameter inventory into a shortlist of possible issues. The automated steps organize and retrieve evidence; a lead is only a weakness when its actual conditions and effects are supported by the source.

## Main analysis and supplemental reviews

1. **Prepare:** read the parameter inventory and build a searchable index of the local TS 38.331 clauses.
2. **Retrieve:** gather each parameter's definition, likely usage clauses, parent/child path, procedure branches, and explicit cross-references. Retrieval is sparse and capped at the top eight clauses per record for the main comparisons.
3. **Analyze:** assign one project label, Functional or Operational, to each record. Compare related records within and across those labels. Shared words or containers produce review leads, not proof that two rules apply at the same time.
4. **Review:** attach source references and a reason to every lead. Confirm only when the source supports a valid scenario with incompatible outcomes, a materially ambiguous instruction, or duplicate behavior with no independent effect. The automated review closes screen-only leads as rejected when their cited evidence shows only co-use, similarity, name reuse, or cross-container domain differences without a demonstrated defect. Rejection means the lead did not meet the confirmation threshold; it is not whole-spec certification.
5. **Week 9 procedure pilot:** carry forward the measurement-reporting and beam-failure candidate sets, compare reviewer result files, merge duplicates within the pilot, and check selected claims against complete local TS 38.331 clauses. Keep unresolved claims where external rules or scope checks are missing. This is a separate sample, not part of the generated-screen totals.
6. **Agent impact summaries:** reports in `results/agent_review/impact_analysis/` classify possible consequences for supported reviewer rows. They do not revalidate the weakness claims, and their source-row severity counts include overlaps. Do not use them as unique weakness counts until claims are reconciled across providers and rounds.

## What counts as a weakness

- **Conflict:** two applicable requirements demand incompatible behavior in the same valid situation.
- **Ambiguity:** the text allows materially different interpretations and gives no rule to choose between them.
- **Redundancy:** a repeated rule adds no independent effect in its scope.

Different names, similar names, close-by text, or two parameters inside the same structure do not establish any of these on their own. Check full conditions, optionality, alternatives, order, and references.

## Reading the outputs

`results/findings.csv.gz` contains the complete reviewed lead list. The `status` column is the decision; category describes why the screen produced a lead; impact and severity are assigned only when the scenario and consequence have support. `results/summary.json` provides totals. The full evidence chains and rebuildable intermediate files remain under `pipeline/`.

`results/week9_pilot_findings.csv` contains each branch reviewer row, its source verdict, the project's adjudicated status, the canonical issue group used for deduplication, the scenario, citations, and impact assessment. `pipeline/review/week9_pilot/source/` preserves the imported branch outputs at a pinned commit. `classification_audit_findings.csv` lists the 36 open flags from the branch's 2,617-field classification run.

## Limits

The main source snapshot is TS 38.331 v19.3.0. Some referenced specifications are not included in full, and the automated comparison is a candidate finder rather than an expert interpretation. The review notes identify which scenarios were checked and what evidence is still missing.
