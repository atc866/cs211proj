# Week 7 pipeline handoff

This file is the compact shared context for another group member or agent. Start
with `README.md`, then run `python3 week7_tool/build_pipeline.py --top-k 8` from
the repository root to regenerate the ignored `week7_tool/output/` directory.

## What the pipeline currently does

- Reads the complete Week 4 inventory (6,968 records), not only the indexed
  899, and the Week 5 clause lookup (704 clauses).
- Draft-labels every record Functional, Operational, or Unresolved. The labels
  are separated into independent CSV fetch lists. The categories are not
  reviewed/approved classifications.
- Preserves multiple source `matching_paths` for each parameter and generates
  a containment path, parent-child edges, and top-down branch membership.
- Retrieves up to K source-clause snippets per parameter, prioritizing direct
  field definition/use and relevant container context. `query.py` fetches one
  candidate, category, or parent branch.
- Separately builds a procedural co-use/influence graph with shared clauses,
  path relationships, between-mention text, and conditional/modal cues. This
  is evidence for review, not proof of concurrency.
- Runs lexical sparse overlap screening and reused-name/scope screening. It
  retains a documented eRedCap barring example from the project deck as a
  retrieval check rather than claiming it discovered that example.

## Latest generated counts

From the latest full run (2026-11-08):

| Output measure | Count |
|---|---:|
| Candidate records | 6,968 |
| Functional draft | 2,855 |
| Operational draft | 1,621 |
| Unresolved draft | 2,492 |
| In indexed Week 4 scope | 899 |
| Supporting/message/variable scope needs review | 6,069 |
| Containment path records | 23,108 |
| Parent-child edges | 6,954 |
| Candidates with retrieved context | 6,968 |
| Filtered co-use/influence pairs | 28,911 |
| Lexical redundancy/overlap review leads emitted | 200 (from 1,963 screened) |
| Reused-name ambiguity review leads | 48 |
| Documented example conflict seed | 1 |
| Automated conflict claims | 0 |

## Initial weakness leads

1. The eRedCap example pairs `cellBarred-eRedCap1Rx-r18` with
   `cellBarred-eRedCap2Rx-r18`. Retrieved evidence includes clauses 6.2.2 and
   5.2.2.4.2. These clauses should be read in full before refining the issue;
   it is a known deck example, not an independent pipeline discovery.
2. The 200 lexical overlap rows are prioritized review candidates, not
   confirmed redundancies. Compare each field's definition, scope, parent
   branch, exceptions, and procedure before retaining it.
3. The 48 reused-name rows may be distinct meanings in separate structures.
   Review their structures and descriptions before calling them ambiguities.

## Known limitations and next human work

- Review and correct the 2,855/1,621 category drafts; leave the 2,492 low
  evidence cases unresolved until a person can classify them. In particular,
  confirm the category definitions agreed by the project group.
- Confirm project scope for the 6,069 non-indexed supporting/message/variable
  records. Do not present all 6,968 as the final target population without
  that decision.
- Check the source specification's ASN.1 OPTIONAL/CHOICE/SEQUENCE rules to
  decide which parent-child members can be simultaneously present. A shared
  path and lexical co-use alone do not establish concurrency.
- Inspect the `RRCReconfiguration` branch with
  `query.py --parent RRCReconfiguration` and use its definition clause as the
  parent context for children. Large parent branches are intentionally
  queryable without dumping every row into a prompt. The query prefers exact
  path segments and only falls back to substring matching when no exact label
  exists (`RC` alone is too broad).
- Manually review the 200 overlap and 48 name-scope leads, then record decisions
  and evidence in a reviewed file rather than editing generated outputs.
- The current first-pass retrieval uses exact aliases and sparse lexical
  ranking. It does not yet perform embedding/semantic retrieval or infer
  formal simultaneous satisfiability.

## Git hygiene

All generated Week 7 outputs are ignored by `.gitignore`; commit the scripts and
these instructions, not the 100+ MB reproducible data dump. The script can
recreate outputs from already tracked Week 4/5 inputs.
