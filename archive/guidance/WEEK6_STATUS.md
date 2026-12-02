# Week 6 status: retrieval and cross-reference work

## Work completed

1. **Expanded candidate coverage.** The current source inventory contains
   6,968 records; Week 6 now creates an evidence pack and summary row for every
   record.
2. **Indexed TS 38.331 v19.3.0.** The repaired DOCX parser recognizes deep,
   unspaced Heading 6 clause identifiers. The lookup database contains 710
   unique clause numbers (711 extracted records, including a duplicate).
3. **Matched declarations and usages.** Week 5 reports structural matches
   for 6,900 candidates and name-only matches for 68. Week 6 records direct
   usage and definition links, plus incoming clause references.
4. **Resolved internal and external clause citations.** Exact local clause
   targets are linked. External citations are classified against TS 38.331
   bibliography/specification identifiers so they are not mistaken for local
   clauses. Citations absent from the supplied local snapshot retain their
   source excerpt and nearest local context.
5. **Built cross-reference evidence.** The latest report covers all 6,968
   candidates, with 15,325 direct usage links, 6,902 definition links, 495
   candidates with incoming references, and 1,740 with external references.
   The TS 24.501 v19.8.0 snapshot has exact-name lexical matches for 72
   candidates.

## Remaining reference cases

The resolver reports only **two distinct unresolved local target numbers**,
found in three candidate evidence packs: `5.3.5.16.1.3` and
`5.8.9.1a.3.1`. Neither has a heading/target in the supplied TS 38.331
snapshot. Their nearest existing context is retained in
`week6_tool/output/clause_reference_resolution.csv`; these are source-snapshot
gaps, not silently guessed resolutions. The other citations detected by the
parser resolve either to exact local clauses or to cited external
specifications.

External bibliography mapping does not load every external specification.
Only TS 24.501 has a local snapshot, and its exact-name hits are lexical leads;
version alignment and semantic applicability still need review. References
without explicit detectable clause or bibliography syntax may remain
undetected.

## Rebuild and artifacts

```sh
python3 week6_tool/build_evidence_packs.py
```

The script writes `week6_tool/output/build_report.json`,
`candidate_evidence_summary.csv`, `clause_reference_resolution.csv`, and the
full `evidence_packs.jsonl`. The detailed pack is large and ignored by Git; all
tracked inputs and the builder are sufficient to recreate it.
