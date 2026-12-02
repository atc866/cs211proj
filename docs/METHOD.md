# How the analysis works

The pipeline turns the specification and parameter inventory into a shortlist of possible issues. The automated steps organize and retrieve evidence; a lead is only a weakness when its actual conditions and effects are supported by the source.

## Four stages

1. **Prepare:** read the parameter inventory and build a searchable index of the local TS 38.331 clauses.
2. **Retrieve:** gather each parameter's definition, likely usage clauses, parent/child path, procedure branches, and explicit cross-references. Retrieval is sparse and capped at the top eight clauses per record for the main comparisons.
3. **Analyze:** assign one project label, Functional or Operational, to each record. Compare related records within and across those labels. Shared words or containers produce review leads, not proof that two rules apply at the same time.
4. **Review:** attach evidence to each lead and resolve its status. Confirm only when cited rules create incompatible outcomes in one valid scenario, a materially ambiguous reading, or unsupported duplicate behavior. Generic co-use, order, branch, or exception cues alone do not establish a weakness. Current rejected statuses mean the cited evidence did not substantiate a weakness; they are not whole-spec expert certification.

## What counts as a weakness

- **Conflict:** two applicable requirements demand incompatible behavior in the same valid situation.
- **Ambiguity:** the text allows materially different interpretations and gives no rule to choose between them.
- **Redundancy:** a repeated rule adds no independent effect in its scope.

Different names, similar names, close-by text, or two parameters inside the same structure do not establish any of these on their own. Check full conditions, optionality, alternatives, order, and references.

## Reading the outputs

`results/findings.csv.gz` contains the complete reviewed lead list. The `status` column is the decision; category describes why the screen produced a lead; impact and severity are assigned only when the scenario and consequence have support. `results/summary.json` provides totals. The full evidence chains and rebuildable intermediate files remain under `pipeline/`.

## Limits

The main source snapshot is TS 38.331 v19.3.0. Some referenced specifications are not included in full, and the automated comparison is a candidate finder rather than an expert interpretation. The review notes identify which scenarios were checked and what evidence is still missing.
