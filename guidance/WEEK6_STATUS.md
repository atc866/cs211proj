# Week 6 status: retrieval and cross-reference work

## Work completed

1. **Set a reproducible source baseline.** The existing Week 5 index uses
   TS 38.331 v19.3.0 and contains the full parsed text for 704 clauses. It
   indexes 6,968 candidate field records from the combined inventory.
2. **Matched candidates to specification declarations.** The Week 5 build
   reports 6,900 structural matches using containing type, nested field path,
   and datatype. Another 68 candidates have exact field-name matches only and
   remain weaker, unresolved matches.
3. **Retrieved candidate usages.** The Week 6 builder searches candidate field
   names across the indexed clauses and stores direct clause locations with
   short surrounding snippets. It produced 15,315 candidate-to-usage-clause
   links. Full clause text remains available in the Week 5 lookup database.
4. **Added deterministic clause-reference retrieval.** Explicit internal
   clause citations resolve to indexed clause numbers where possible. Packs
   record the source and target clauses, one-hop context, and incoming clauses
   that cite candidate evidence clauses. The current report counts 3,413
   candidates with incoming-reference clauses.
5. **Mapped external reference numbers.** Bracketed citations are linked to
   bibliography entries in TS 38.331 clause 2. For usage clauses that cite
   `[23]` (TS 24.501), the builder also searches the supplied TS 24.501 v19.8.0
   extraction for exact field-name mentions; it found such matches for 72
   candidate records.
6. **Produced reusable outputs.** The builder writes one evidence-pack row per
   candidate, a 6,968-row summary CSV, and a JSON build report. Rebuild with:

   ```sh
   python3 week6_tool/build_evidence_packs.py
   ```

## What remains

- This is deterministic retrieval, not semantic resolution. A field-name hit
  can refer to a sibling occurrence, and a clause match does not prove purpose,
  relevance, or behavior.
- The report has 1,472 candidates with unresolved internal clause-reference
  numbers. Citations expressed in shorthand or without an explicit clause
  number may not be detected.
- TS 24.501 exact-name hits are lexical leads from v19.8.0. Their meaning and
  version alignment with TS 38.331 v19.3.0 have not been established.
- Other referenced specifications are mapped to bibliography entries but their
  texts have not been loaded. Cross-specification dependencies and incoming
  IE-to-IE references still need evidence review.
- Applicability conditions, dependencies, and lifecycle rules are not yet
  semantically assembled or human-validated into complete evidence chains.

## Artifacts

- Week 5 searchable lookup: `week5_tool/output/lookup.html`
- Week 6 builder and methodology: `week6_tool/build_evidence_packs.py` and
  `week6_tool/README.md`
- Compact outputs committed with the project: `week6_tool/output/build_report.json`
  and `week6_tool/output/candidate_evidence_summary.csv`
- Full `evidence_packs.jsonl` output is about 55 MiB and intentionally excluded
  from Git. Rebuild it using the command above; its inputs are tracked.
