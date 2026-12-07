# 100-claim weakness audit

This batch checks 100 saved candidate records from the Week 9 agent weakness-analysis rounds against the local TS 38.331 V19.3.0 clause index. It is an additional review pass, separate from the project's main result totals.

## What was checked

- All 100 records had at least one cited clause located in the local index.
- The conservative quote locator matched an excerpt fragment in 32 records. In the other 68, it did not find the excerpt text exactly; this can happen with shortened, paraphrased, or differently formatted excerpts and is **not** a finding that the cited clause is absent or that the claim is false.
- The batch contains 99 distinct exact source-candidate-ID groupings; one grouping appears more than once.
- 76 records have at least one source ID represented in the prior manual review. The remaining 24 were manually checked here. Source-ID overlap is only a deduplication hint, not proof that a claim was previously adjudicated.

## Manual dispositions for the 24-record sample

| Disposition | Records | Interpretation |
|---|---:|---|
| Supported, narrowly scoped | 3 | Two plausible specification issues and one duplicated reporting indication. The reporting indication is not counted as a service-impact weakness. |
| Rejected/resolved | 6 | Full clause context resolves the alleged gap, invalidates a premise, or shows a duplicate claim. |
| Hold | 15 | The evidence needs external-spec semantics, full conditional-presence tracing, or further procedure-state analysis. These are not confirmed. |

The two plausible issue cases are B100-016 (overlapping release-cause rules during inter-RAT reselection with T319 running) and B100-018 (whether two configured reporting fields are also released from stored inactive context). Neither has a demonstrated outage or security consequence in this audit. B100-015 is a potentially redundant indication in one message, not an availability or security finding.

The six rejected/resolved records are B100-010, B100-013, B100-017, B100-020, B100-022, and B100-023. B100-022 and B100-023 describe the same unsupported L2 remote UE premise.

## Files

- [`source_location_checks.csv`](source_location_checks.csv) contains every row, the parsed citations, quote-locator result, overlap flag, and the manual disposition/note for the 24 sampled records.
- [`audit_weakness_batch.py`](../../../pipeline/review/audit_weakness_batch.py) recreates the deterministic batch and evidence-location checks from the saved candidate CSVs.

Run `python3 pipeline/review/audit_weakness_batch.py` from the project root to rebuild the CSV. The script does not call an LLM and does not claim to semantically adjudicate the 76 rows marked `not_assessed_by_locator`.
