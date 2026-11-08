# Project J handover for Week 4–6 work

Last updated: 2026-11-05

This file is the shared context for another group member or agent continuing the
work. It records what the repository contains, what was generated, and what
still needs a human decision or review.

## Read first

- Project goals and definitions: `projectj.pptx`, especially slides 2, 4, 7–9.
- How group members should use, check, and return their section: `WEEK4_GROUP_GUIDE.md`.
- Week 4 extraction and review workflow: `week4_tool/README.md`.
- Week 5 lookup: `week5_tool/README.md`.
- Week 6 retrieval builder: `week6_tool/README.md`.
- Week 6 task-by-task summary and advisor-ready scope: `WEEK6_STATUS.md`.
- Candidate allocation and shared prompt: `week4_tool/work_packages/`.

## Work completed in this pass

- Week 4: generated three disjoint work packages from the documented **899-row
  indexed scope**, keeping each containing structure intact. The package sizes
  are 300, 300, and 299 rows. These are CSVs and can be assigned one per person.
- Week 4: wrote one standardized draft-classification prompt in
  `week4_tool/work_packages/PROMPT.md`. Each reviewer uses it with their
  corresponding `section_N.csv`.
- Week 4: added a safe section importer. It validates exact IDs and requires
  human-checked status, rationale, evidence quotation, and source location; by
  default it does not write. See `week4_tool/import_group_review.py`.
- Week 4 analysis: created a separate, explicitly unreviewed first-pass
  classification for the 45 rows with field-scoped supplied JSON descriptions:
  18 Functional and 27 Operational. This is a useful seed for human review,
  not completion of the 899-row table. Recreate with
  `python3 week4_tool/draft_source_scoped.py`.
- Week 4 analysis: identified 9 more rows among the 236 possible-description
  records where exactly one definition candidate names the candidate's exact
  containing structure. Drafts are in `assisted_drafts_container_scoped.csv`
  (3 Functional, 6 Operational); other possible descriptions remain excluded
  pending context review. Recreate with
  `python3 week4_tool/draft_container_scoped.py`.
- The two draft sources are also combined into
  `week4_tool/output/assisted_drafts.csv` (54 unique candidates: 21 Functional,
  33 Operational). Rebuild that review aid with
  `python3 week4_tool/merge_assisted_drafts.py`.
- Week 5: existing searchable offline lookup is indexed against TS 38.331
  v19.3.0. It reports 6,900 structural matches and 68 name-only matches for
  6,968 combined records. See `week5_tool/output/build_report.json`.
- Week 6: added `week6_tool/build_evidence_packs.py`, a deterministic builder
  for candidate definition locations, exact field-name occurrence snippets,
  explicit internal clause links, incoming links, one-hop clause context, and
  bibliography-number lookups. It also searches the supplied TS 24.501 v19.8.0
  extraction for exact field-name mentions when a direct usage clause cites
  bibliography entry `[23]`. Full clause text stays in the Week 5 SQLite DB.
- Week 6: generated per-candidate evidence packs and a compact CSV index under
  `week6_tool/output/`. The 55 MiB JSONL is git-ignored and reproducible;
  summary CSV/report are committed. Rebuild with
  `python3 week6_tool/build_evidence_packs.py`.

## Current status and limitations

- Week 4 classification itself is **not complete**. All 6,968 rows in the
  combined review file are still marked `Not reviewed`; generated work packages
  and the separate 54-row assisted drafts do not count as reviewed
  classifications. Have people inspect the source evidence, resolve
  disagreements, and record decisions in `week4_tool/output/my_review.csv`
  (not in a generated draft CSV).
- The 899-row indexed scope is the Week 4 README's default starting set. The
  deck says “provided candidates,” but the repository also contains 6,304-row
  broad and 6,968-row combined inventories. Confirm the intended classification
  scope with the instructor/group before treating the 899 rows as final.
- Week 5's main deliverable exists. Browser automation was not available to
  visually verify the page in the prior project notes; matching also locates
  syntax and does not establish meaning or project scope.
- Week 6 packs are retrieval aids, not semantic evidence judgments. Explicit
  cross-clause citations resolve only when exact clause numbers are found.
  Bracketed citations map to bibliography entries from TS 38.331 clause 2 when
  available; other referenced specification texts and version-specific text
  have not been loaded.
  TS 24.501 exact-name mentions are included from the local v19.8.0 extraction,
  but are lexical matches and the version differs from TS 38.331 v19.3.0.
  Cross-reference following starts from field-mention clauses outside matched
  structural definition clauses, so broad IE-catalog citations are not
  attributed to every field in that catalog.
  Some internal citations use shorthand or clause-number forms this detector
  will not resolve. Clause-level links can include unrelated neighboring text.

## Decisions or help still needed

1. Confirm whether the Week 4 classification target is the 899 indexed
   candidates or a different provided list.
2. Supply/confirm which external specification versions should be included for
   Week 6 cross-specification reference resolution. The repository includes
   TS 24.501 and TS 38.331 files, but the project may require additional specs.
3. Assign the three CSV sections and have each person return checked results;
   an LLM's answer is only a draft and cannot mark itself reviewed.

## Useful files

- `week4_tool/work_packages/section_1.csv`
- `week4_tool/work_packages/section_2.csv`
- `week4_tool/work_packages/section_3.csv`
- `week4_tool/work_packages/PROMPT.md`
- `WEEK4_GROUP_GUIDE.md`
- `week4_tool/import_group_review.py`
- `week4_tool/output/assisted_drafts_source_scoped.csv`
- `week4_tool/output/assisted_drafts_source_scoped.report.json`
- `week4_tool/output/assisted_drafts_container_scoped.csv`
- `week4_tool/output/assisted_drafts_container_scoped.report.json`
- `week4_tool/output/assisted_drafts.csv`
- `week4_tool/output/assisted_drafts.report.json`
- `week5_tool/output/lookup.html`
- `week5_tool/output/lookup.sqlite`
- `week6_tool/output/evidence_packs.jsonl`
- `week6_tool/output/candidate_evidence_summary.csv`
- `week6_tool/output/build_report.json`
- `WEEK6_STATUS.md`
