# Procedure packets for the CS211 agent review

Start with `coverage.csv`. Each row gives the local TS 38.331 procedure or subprocedure number, its title, field counts, and the relative packet folder. The data covers 2,617 candidates. A field can occur in several packets. Unique field counts come from `field_catalog.csv`.

## What to give an agent

Open the packet’s `fields.csv` and `clauses.md` together. The functional reviewer selects rows with functional in either category column. The operational reviewer selects operational in either column. The cross-track reviewer uses the full packet. All reviewers can consult `context_leads.csv` for possible additional fields. For a lead, check the named field, its enclosing structure, the matched term, and the actual clause before treating the field as part of the procedure. The classification audit flag identifies rows flagged in the earlier review. Category counts reflect the saved classifier outputs.

The procedure source is the local TS 38.331 v19.3.0 clause tree. Each companion includes the full locally indexed text of the grouped clauses and applicable ancestor headings/text. Large families are split at numbered subprocedures, with the family’s General clause included where available. For related procedures use the cited clause numbers and coverage index. Source CSV line references come from the extraction used to produce those CSVs. Look up the clause and passage text when using another export with different line offsets.

## Which links are in the files?

- `field_procedure_index.csv` contains one row per candidate and exact section 5 clause. The packet clause is the grouping key. A direct link is a routing decision based on a selected-field branch, a field-specific reference to a local procedure, or an extracted field-name match that is unique in this dataset or corroborated by a branch or a classification citation. Labels and automatically retrieved mentions still need a contextual reading.
- `context_leads.csv` in each packet keeps indirect container matches, reused field names, and uncorroborated classification references for follow-up. A field can have a direct link to one clause and a lead for another clause in the same packet. A packet with zero direct fields is a leads-only packet.
- `inter_node_context.csv` preserves section 11 matches from the extracted procedure descriptions, including message and information-element definitions. These references support inter-node review without assigning every field in a definitions clause to a single procedure.
- `unmapped_fields.csv` contains every candidate without a direct section 5 assignment, sorted by enclosing structure. Rows with possible packet clauses can be reviewed there first. Blank candidate clauses mean the extraction supplied no section 5 link under these rules. A field may have a role in another specification.
- `field_catalog.csv` includes the classification, rationale, references, brief definition where available, declaration, and source batch for every candidate. For full row evidence or external-spec references, open the corresponding classification input batch or look up the candidate in the original parameter review.

The inputs were the 105 classification result CSVs in the Documents workspace and the parameter review and clause tree in the local Downloads checkout. This directory contains prepared inputs for review.
