# Week 8: review and evidence chains

Week 8 applies the Week 7 screening results to the full candidate inventory,
assigns a disposition to every reported lead, and preserves the evidence for
each decision.

## Rebuild

From the repository root:

```sh
python3 week6_tool/build_evidence_packs.py
python3 week7_tool/build_pipeline.py --top-k 8
python3 week7_tool/audit_outputs.py
python3 week8_tool/review_findings.py
```

The Week 8 script reads the Week 7 candidate leads, classification and
procedure data, retrieved context, Week 6 cross-reference packs, and the local
clause index.

## Outputs

- `output/reviewed_findings.csv.gz`: one reviewed row for every Week 7
  screening lead, with status, affected parameters, scenario, source clauses,
  reasoning, consequence, and redundancy disposition.
- `output/review_evidence.jsonl.gz`: detailed evidence chain for each finding,
  keyed by `finding_id`. It includes parameter paths and declarations, Week 6
  references, retrieved context, source passages, decision reasoning, and
  stated limits.
- `output/review_report.json`: counts by disposition and finding type.

The uncompressed CSV is also produced locally for easy spreadsheet use but is
kept out of Git; the compact compressed results are tracked.

The script assigns a reasoned disposition to every lead using type-specific
rules grounded in the project definitions and available source evidence. A
large unresolved count is kept explicit where the tool found a relationship
but did not establish a complete semantic scenario. Those rows still include
the exact candidate IDs, clauses and contexts that would be needed for a later
deeper check.

## Disposition rules

- **Confirmed:** evidence directly demonstrates incompatible applicable
  behavior. The current confirmed item is the deck's eRedCap barring example,
  checked against TS 38.331 clauses 6.2.2 and 5.2.2.4.2.
- **Rejected:** the screen's evidence does not meet the project's weakness
  definition. Current examples are name reuse across separate structures,
  repeated labels under separate field paths, and cross-container domain
  differences without a common procedure scenario.
- **Unresolved:** the candidate has relevant co-use or behavior evidence, but
  applicability, semantic compatibility, or a contradictory outcome is not
  established. Consequences in these rows are explicitly hypothetical.

For redundancy leads the table states whether any merge/removal is justified
and what path-specific behavior must remain if a future semantic comparison
supports consolidation. No changes to the specification are proposed.

This is an AI-assisted evidence review using the explicit project definitions.
The evidence chains make the decisions auditable; they are not an independent
3GPP expert certification. The supplied source is TS 38.331 v19.3.0. External
specification texts are not all loaded, and two local clause targets have no
heading in the source snapshot; both gaps are called out in the Week 6 status.
