# Week 7 pipeline guide

## One-command build

From the repository root:

```sh
python3 week7_tool/build_pipeline.py --top-k 8
```

The default reads the 6,968-record source inventory but processes only the 899
records marked as indexed Week 4 candidates. The other 6,069 rows remain in the
inventory and are excluded. To intentionally expand scope later, pass
`--include-extras`.

The builder uses the standard Python library and the existing Week 5 SQLite
clause index. It regenerates the ignored `week7_tool/output/` directory.

## Classification rule

- **Functional:** identifies, describes, selects, or carries a capability,
  resource, measurement, or configuration value.
- **Operational:** governs execution, timing, conditions, procedures, states,
  or control behavior.

Classification uses available field-specific description text and the field
name, but not the containing structure's name. Direct procedure/control cues
outweigh data cues. If those cues tie or no useful definition is available,
the classifier assigns Functional: ASN.1 information elements usually encode
data/configuration, and Operational requires positive evidence that the field
governs behavior or procedure. Every in-scope row receives exactly one
category. There is no unresolved queue.

This deterministic rule resolves the inventory consistently and keeps manual
work small. It is an operational project convention, not an assertion that an
expert has validated every semantic interpretation. Revisit the definition
only if the group or advisor changes the intended meanings.

## Pipeline stages

1. **Filter scope.** Retain the indexed 899 and exclude supporting,
   message/UE-variable and other extras. They remain noted in the report.
2. **Classify each candidate.** Extract a field-specific definition where
   available, compare operational and functional cues, apply the documented
   Functional tie-break, and record the rationale and confidence.
3. **Build containment.** Keep each matching nested path, infer datatype-based
   parent-child edges, and create branch membership for top-down retrieval.
4. **Retrieve specification context.** Scan the Week 5 clause corpus once with
   exact multi-pattern matching and rank up to K definition, direct-use, parent
   context, and procedure snippets for each candidate.
5. **Build co-use/influence links.** Record parameters mentioned near each
   other in procedure clauses, the shared clauses and branches, text between
   mentions, and conditional/action cues. This does not claim concurrency.
6. **Screen for weaknesses.** Generate lexical overlap and reused-name leads.
   These are investigation candidates, not confirmed specification defects.

## Queries

```sh
python3 week7_tool/query.py --candidate W4-72b94dcab2cfb182
python3 week7_tool/query.py --parent RRCReconfiguration --limit 25
python3 week7_tool/query.py --category Functional --limit 25
```

Parent lookup prefers exact path segments. A short substring such as `RC` is
ambiguous and should not be used for a broad parent fetch.

## Generated files

- `candidate_classifications.csv`: all 899 in-scope rows and rationale.
- `functional_candidates.csv`, `operational_candidates.csv`: category fetch
  lists.
- `containment_paths.jsonl`, `parent_child_edges.csv`,
  `branch_membership.csv`: hierarchy artifacts.
- `evidence_packs.jsonl`: up to K relevant specification snippets per row.
- `parameter_interactions.csv`: procedural co-use and intervening influence.
- `weakness_candidates.csv`: initial ambiguity/redundancy leads and any
  in-scope known example.
- `build_report.json`: counts, category rule, scope, and limitations.

The compact classification files, findings, and build report are tracked so
the group can share the results directly. Large retrieval and branch files are
ignored by Git and recreated by the command above. For continuation notes and
current counts, see
[`WEEK7_AI_HANDOFF.md`](WEEK7_AI_HANDOFF.md).
