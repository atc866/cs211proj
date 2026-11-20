# Linked evidence search

Open [tree.html](tree.html) directly in a browser. Search for `W4-f8dcb1053d0a0ff7` to try the cross-clause example. Under **New evidence through links**, expand the remaining results if needed to find the `RadioBearerConfig / securityConfig` description. Open **How this passage was reached** to see each link and its source. Click a linked field to search from it.

To regenerate `tree.json` and `tree.html`, run `python tree_tool/build_tree.py` from the project folder with Python 3.11+. The generator reads the existing Week 6 SQLite database in read-only mode and reuses the Week 6 ASN.1 parser to index its extracted clauses. Use `--database` or `--output` to select a different input or destination.

## How the search works

- A node represents a specific field or named type at its declaration location. Candidate IDs link back to Week 6 packs. The graph includes fields found in the source outside the candidate inventory, so the search can reach their descriptions too.
- The search checks the field’s own description and presence rules, same-level text naming the field, nested members, and resolved type or reference links. The procedure scan searches the extracted clause index for exact field names and checks for the containing type in the local procedure context. Name-only matches appear as leads.
- Depth controls how far the search travels beyond the selected field. The default is two field steps and the highest setting is six. The viewer reports when the depth or 350-node limit leaves branches to explore. Multiple routes to a node are visited once, and a repeated node stops expanding along the same visual branch.
- Passages describe the field or definition where the search found them. Applicability to the starting field still needs review. An excerpt is labeled new when its source range is absent from that candidate’s Week 6 pack. The original pack remains available for comparison.
- Coverage is bounded by the extracted specifications and resolvable source links. Ambiguous links remain visible without being followed. Procedure matches and attached descriptions can require reading the full clause before using them for classification.

## Verified examples

| Case | Search | Result |
|---|---|---|
| Cross-clause type member | `W4-f8dcb1053d0a0ff7` | The declaration of `AS-Config.sourceRB-SN-Config` in 11.2.2, line 101, points to `RadioBearerConfig`. The search crosses to clause 6.3.2 and reaches `securityConfig`, whose description at lines 13370–13371 explains what that member configures. The excerpt is absent from the starting Week 6 pack. |
| Same-level rule | `W4-820695461b34048f` | The rule for a sibling names `CFRA.occasions` and explains the sibling’s presence when `occasions` is present. The rule at 6.3.2, line 13046, is absent from the starting pack. |
| Inline descendant and distant procedure | `W4-c872e5a925074f68` | Expand `eventId → eventA1` and search from that member. The passage in 5.5.4.1 mentions the report configuration. The enclosing procedure steps can be opened alongside it. |
| Scoped procedure search | `W4-d0d94afa6027d703` | The statement in 5.7.4.3, line 11, explicitly names both `reducedMaxBW-FR1` and the `OverheatingAssistance` IE. The viewer attaches the captured enclosing procedure steps. |
| Same-name field | `W4-5dbf3c4adca39f06` | The UTRA-FDD `carrierFreq-r16` follows `ARFCN-ValueUTRA-FDD-r16`. A same-name NR field does not add an NR type link to this branch. |
| Ambiguous definition | `W4-4ebd0fd1bb8172a1` | The two `PLMN-IdentityInfoList` definition locations are visible. The search leaves both unexpanded. |

The generated graph contains all 6,968 candidate IDs, 68 with unresolved declarations, and 17,860 source nodes with 22,778 relationship records. The data checks verified target IDs and source ranges and matched the HTML’s embedded data to the JSON. The four existing Week 6 evidence tests passed.

**Rebuild status checked 2026-11-19:** the checked-in graph and viewers are
available, but the commands above cannot currently regenerate them from this
checkout. `build_tree.py`, `linked_search.py`, and the evidence exporter import
`source_index`, which is not present in the repository. In addition,
`build_tree.py` expects `week6_tool/output/evidence.sqlite`; the Week 6 README
documents `build_evidence_packs.py`, which creates JSONL/CSV/report outputs
but not that SQLite database. Restore the missing module and add a documented
database preparation step before treating the tree build as reproducible.
The browser and data checks recorded above describe the checked-in artifacts;
they do not remove this rebuild gap.

An automated Chrome run with networking disabled verified selection, same-level and linked evidence, citation routes, enclosing conditions, restarting from a linked field, ambiguity, repeated names, depth controls, and stopping expansion when a node repeats on the current branch.

## Evidence packets and viewer

Open [the field evidence viewer](output/field_evidence.html) in a current browser. It runs offline with all packets embedded. Search by candidate ID, field path, or enclosing structure. Use **Added by the tree only** to compare against the original Week 6 source coverage. Open a passage's route to see why it was included, or download the selected packet as JSON.

From the project directory, with Python 3.11 or newer:

```powershell
python tree_tool/export_evidence.py --all --output tree_tool/output/field_evidence.jsonl --viewer tree_tool/output/field_evidence.html
python tree_tool/export_evidence.py --candidate W4-f8dcb1053d0a0ff7 --output tree_tool/output/example.jsonl
```

The exporter reads the existing tree JSON and the Week 6 source index. Use the tree option to select a different tree snapshot. The output gives each evidence excerpt a role, the field or structure it describes, and a source ID. Look up that ID in the packet's sources for the exact excerpt, clause, version, and line range in the extracted spec. Routes and enclosing procedure steps use the same source IDs.

The default search is two field steps and 350 nodes. It selects up to 24 primary excerpts per packet, with required declarations, field descriptions, applicability rules, and enclosing purpose statements retained if they exceed that limit. Route citations and enclosing procedure steps travel with the selected passages. Longer excerpts carry a truncation flag and the full cited line range. Ambiguous links, missing descriptions, and limits appear under **Evidence gaps and search limits**. The exporter gathers evidence for later review and makes no classification.


### Procedure branches

Procedure branch retrieval matches names in numbered conditions and checks the enclosing message or type before accepting a release-suffix-free name. Each result carries the conditions above the match and the actions under it. Referenced clauses open from the branch in the viewer. Scope ambiguities appear among the possible matches in the evidence gaps.

Search for W4-0018aae5198428fc to see the four steps for the SCG configuration in clause 5.3.5.3, lines 146–149, and open clause 5.3.5.18.1 from that branch. The parent W4-25a40eb19dbe0db6 also shows the separate SK-counter and release branches. The default is 12 branches per record, outside the general excerpt limit. Raise it with the procedure branch limit option.



### Procedure evidence in JSON and HTML

The viewer shows field-specific procedures, related procedures, and possible matches. Each result names what matched, highlights the matching step, and shows the enclosing steps and available subordinate actions. For broader matches the declaration path shows how the retrieved subject connects to the selected field when the index has that path. An unavailable path is identified in the viewer.

In the version 2 JSON, use the procedure_branches array for procedures tied to the selected field. The related_procedures and possible_procedures arrays retain broader and unresolved matches with citations and their scope. The sources map holds the matched and surrounding text. Week 6 enclosing steps are included with their matched line rather than exported as standalone evidence cards.



### Cited paths for all evidence

Version 3 adds scope, subject, why_included, and a path rooted in the selected ASN.1 declaration. Each path hop has a source ID. Alternate supported paths are recorded when the exporter recovers them. A name-only match can remain a possible match when it can point to the exact competing occurrence. Legacy excerpts without an established connection are counted in gaps.unconnected_by_role.

Use procedure_branches for field-specific procedures, related_procedures for wider context, and followed_citations for destinations reached from a verified citing line. A followed citation includes the citing line and its available branch context. Numbered procedure evidence includes the applicable branch, including alternate conditions or notes captured by the outline parser. The viewer also embeds full clauses for on-demand reading. If parsing yields only an excerpt or no indexed action for a condition, check branch_status and the full clause.



### Shared Week 6 as a second input

Build the shared evidence packs with the Week 6 builder, then run the existing tree exporter command. The exporter automatically uses week6_tool/output/evidence_packs.jsonl when present. It falls back to candidate_evidence_summary.csv for clause leads. Use the week6 option to specify either input explicitly. The tree snapshot remains the source of declaration paths and source text.

The version 4 JSON records input coverage under shared_week6. Verified new passages appear under shared_week6_passages, and ambiguous same-name occurrences appear under shared_week6_leads. Evidence already recovered by the tree is annotated with retrieved_by and a source ID when shared Week 6 corroborates the same occurrence. A same-numbered clause in another specification fails the source lookup. Verified internal citations from the shared JSONL can appear with the other references. Incoming and external references are counted and do not assert a field-level relationship.

For Event A1 hysteresis, open clause 5.5.4.2 under Field-specific procedures. The numbered instructions, both inequalities, and variable definitions appear together. Event A2 has its own cited rule even though shared Week 6 reports many of the same lexical matches for both fields.



### Source fidelity and declaration repair

To rebuild from the supplied specification, run these from the project root:

```powershell
python parser_test/rebuild_38331_snapshot.py
python week5_tool/lookup.py build
python week6_tool/build_evidence_packs.py
python week6_tool_local/evidence.py build
python tree_tool/build_tree.py
python tree_tool/export_evidence.py --all --output tree_tool/output/field_evidence.jsonl --viewer tree_tool/output/field_evidence.html
```

For a staged rebuild, use the parser's out option, the Week 5 clauses and out options, the shared Week 6 db and out options, the local Week 6 lookup and out options, the tree database and output options, and the exporter tree and week6 options. Use one staged clause snapshot throughout. The exporter checks the shared Week 6 fingerprint against the tree. The local builder uses the checked-in TS 24.501 parsed snapshot by default and accepts a Word override.

The version 5 packet includes the inventory field path, resolved ASN.1 path, and declaration match status. Related descriptions cite the other declaration and its description table. A same-name description is context for another declaration. It carries no field-specific claim about the selected field. Equations from native Word math are retained in the clause text. Four embedded-object expressions are keyed to the verified Word file hash and their PDF page.

