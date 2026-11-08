# Week 7: path-aware retrieval and weakness screening

This is the first end-to-end pipeline for the project's Week 7 analysis. It
uses deterministic sparse matching and keeps every automated category and
finding marked as a draft. It covers the combined 6,968-record inventory so
message fields in the project's example can be retrieved; the 899 indexed
Week 4 candidates are tagged separately from supporting/message/UE-variable
records whose project scope still needs review.

## Run

From the repository root:

```sh
python3 week7_tool/build_pipeline.py --top-k 8
```

Fetch one candidate's top evidence:

```sh
python3 week7_tool/query.py --candidate W4-72b94dcab2cfb182
```

Fetch candidates contained under a parent or branch:

```sh
python3 week7_tool/query.py --parent RRCReconfiguration --limit 25
```

Fetch a category queue:

```sh
python3 week7_tool/query.py --category Operational --limit 25
```

## Pipeline stages

1. **Candidate registry and category drafts.** Reads all candidate IDs,
   structures, nested paths, datatypes, source scope, and available descriptions.
   It seeds the existing 54 evidence-scoped Week 4 suggestions. Other rows use
   explainable sparse lexical role cues and direct field-description text; weak
   evidence becomes `Unresolved`. Each row records confidence and evidence
   basis. Functional, Operational, and Unresolved CSVs support separate fetches.
2. **Containment graph.** Preserves every available JSON `matching_path` for a
   candidate instead of assuming one structure per parameter. For unconnected
   message/variable records, it builds a labeled fallback from inventory
   structure and field path. `parent_child_edges.csv` links fields whose named
   datatype is another candidate structure. `branch_membership.csv` supports
   top-down parent queries.
3. **Sparse top-k retrieval.** A single Aho-Corasick pass finds exact field,
   release-suffix, structure, and source-entry mentions in the 704 indexed
   clause bodies. Retrieval ranks field definitions/usages first, then parent
   branch contexts, procedure clauses, and source locations. Each pack keeps
   at most K snippets, with full text available from the Week 5 lookup.
4. **Co-use and influence graph.** In procedure clauses 5.x and 11.x, bounded
   local windows collect parameter pairs appearing together. It records shared
   containment branches, clause locations, text between mentions, and
   conditional/modal cues such as `if`, `unless`, `otherwise`, `ignore`, and
   `shall`. A shared path means co-contained, not automatically concurrent; the
   user must check CHOICE, optionality, and procedure applicability.
5. **Initial weakness screening.** Sparse TF-IDF proposes within-container
   lexical overlaps; reused names with divergent descriptions are flagged for
   scope review. Co-use and intervening text remain available in the influence
   graph, but are not automatically called conflicts. The deck's documented
   eRedCap barring conflict is emitted as a seed result with clauses 6.2.2 and
   5.2.2.4.2 so the retrieval path can be checked against a known example.
   Findings are candidates for manual comparison, not confirmed defects.

## Outputs

- `output/candidate_classifications.csv` and the three category-specific CSVs
- `output/containment_paths.jsonl`, `output/parent_child_edges.csv`, and
  `output/branch_membership.csv`
- `output/evidence_packs.jsonl` (one row per candidate, top K snippets)
- `output/parameter_interactions.csv`
- `output/weakness_candidates.csv`
- `output/build_report.json`

All generated outputs are ignored by Git to keep the repository reviewable.
Commit the source and instructions; collaborators can recreate category lists,
findings, evidence packs, and branch data by running the builder.

For current counts, initial review leads, and agent handoff context, see
[`HANDOFF.md`](HANDOFF.md).

## Current limits

- **Classification is provisional.** The complete set is split into
  Functional/Operational/Unresolved drafts, but only 54 rows seed prior
  evidence-scoped interpretations. Other categories come from transparent
  sparse cues and must be reviewed. This does not satisfy Week 4 human review.
- **Scope is mixed.** The combined inventory includes 6,069 supporting,
  message, or UE-variable rows beyond the 899-row indexed Week 4 scope. Use
  `scope_status` before claiming those rows belong to the project's target set.
- **Paths are incomplete for unconnected rows.** Fallback paths are not proven
  ASN.1 containment. Multiple JSON paths are retained when available.
- **Influence is lexical.** Parameter pairs are found by nearby field mentions
  in procedural clauses. Textual proximity and cue words do not establish that
  both conditions can hold simultaneously.
- **Weakness findings are screening candidates.** TF-IDF is lexical rather
  than semantic; word similarity does not establish redundancy. Check full
  clauses, definitions, applicability, exceptions, and referenced specs before
  calling anything an ambiguity, conflict, or redundancy.
