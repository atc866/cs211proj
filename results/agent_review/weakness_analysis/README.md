# Agent weakness analysis

## Scope and evidence

This collection preserves the separate agent/LLM weakness review against TS 38.331 v19.3.0. The pilot covered measurement reporting and beam failure recovery. Round 2 covered radio bearer configuration (§5.3.5.6) and conditional reconfiguration (§5.3.5.13), including applicable reception steps in §5.3.5.3. Round 3 covered RRC connection release (§5.3.8) and resume (§5.3.13). Round 4 adds RLF-report and recovery claims; its files are preserved under `round_4/` and summarized in the separate impact-analysis archive.

The inputs combine original field evidence, agent-assigned primary and secondary roles, and inclusion reasons. A row can supply indirect context rather than a direct rule for the selected field. [Procedure packets](procedure_packets/README.md) contain full locally indexed clause text, routed fields, and possible context links. Their historical README explains routing and evidence limitations. The [coverage index](procedure_packets/coverage.csv) and [field catalog](procedure_packets/field_catalog.csv) are useful starting points.

| Evidence input | Rows | Unique candidate IDs |
|---|---:|---:|
| [beam_failure_recovery.csv.gz](inputs/beam_failure_recovery.csv.gz) | 95 | 95 |
| [conditional_reconfiguration.csv.gz](inputs/conditional_reconfiguration.csv.gz) | 1211 | 1211 |
| [measurement_reporting.csv.gz](inputs/measurement_reporting.csv.gz) | 473 | 473 |
| [radio_bearer_configuration.csv.gz](inputs/radio_bearer_configuration.csv.gz) | 122 | 122 |
| [rrc_connection_release.csv.gz](inputs/rrc_connection_release.csv.gz) | 308 | 308 |
| [rrc_connection_resume.csv.gz](inputs/rrc_connection_resume.csv.gz) | 1494 | 1494 |

Inputs overlap: neither rows nor unique-ID counts should be added to claim distinct field coverage. Inclusion and supplied evidence do not establish that every row received a full semantic reading. The round 3 prompt explicitly distinguishes screened rows from closely examined evidence.

## Review process

Three first-pass tracks proposed claims: functional comparisons examined meanings, constraints and independent information; operational comparisons traced conditions, execution order and state; cross-track comparisons checked whether operational steps could satisfy functional requirements. In the retained round 2 and 3 prompts, a fourth independent verifier was instructed to check scenario validity, exact applicability, source version, exceptions and the strongest potentially resolving clause, merge duplicates within the run, and preserve source candidate IDs.

The [round 2 instructions](round_2/PROMPT.original.md) and [round 3 instructions](round_3/PROMPT.original.md) are original run records. They request GPT-6.2 Sol for functional/operational reviewers and GPT-6.2 Astra for cross-track review and verification, with high reasoning. These are requested settings; actual per-worker serving metadata was not retained. The Gemini directories identify the separately saved comparison outputs, but no Gemini model version or complete execution log is preserved. The pilot retains candidate and verifier files; its exact original launch prompt is not retained, so the later prompts should not be treated as proof of the pilot's precise configuration.

No agent was rerun during consolidation. Original candidate and verifier CSV bytes are preserved, even where column schemas differ between runs. The pilot Gemini CSVs were given consistent filenames here; [provenance.json](provenance.json) records their original names. Its original text exports are retained under `pilot/gemini/original_exports/`.

## Weakness tests and verdicts

- **Conflict:** two requirements both apply in one valid scenario and impose incompatible behavior.
- **Ambiguity:** two text-grounded readings produce materially different outcomes without a rule selecting between them; explicitly permitted choices do not suffice.
- **Redundancy:** duplicated information or an operation adds no independent effect in the stated scope; check fallback, update, release and other messages before claiming this.

The saved verifier uses `supported`, `resolved_by_spec`, `insufficient_evidence`, and `data_or_classification_issue`. `supported` is a verdict within that review and evidence set, not independent standards validation or automatic admission to the pipeline's confirmed findings. Missing excerpts alone do not establish a weakness. For each result, read its scenario, clauses, excerpts, resolving evidence and limitations.

## Saved run index

| Run | Verified rows | Supported | Resolved by spec | Insufficient evidence | Data/classification issue | File |
|---|---:|---:|---:|---:|---:|---|
| pilot/codex | 16 | 8 | 6 | 1 | 1 | [results](pilot/codex/verified_findings.csv) |
| pilot/gemini | 17 | 4 | 7 | 5 | 1 | [results](pilot/gemini/verified_findings.csv) |
| round_2/codex | 20 | 14 | 2 | 3 | 1 | [results](round_2/codex/verified_findings.csv) |
| round_2/gemini | 18 | 16 | 1 | 1 | 0 | [results](round_2/gemini/verified_findings.csv) |
| round_3/codex | 11 | 7 | 3 | 1 | 0 | [results](round_3/codex/verified_findings.csv) |
| round_3/gemini | 12 | 10 | 1 | 1 | 0 | [results](round_3/gemini/verified_findings.csv) |
| round_4/codex | 13 | 11 | 2 | 0 | 0 | [results](round_4/codex/verified_findings.csv) |
| round_4/gemini | 11 | 10 | 1 | 0 | 0 | [results](round_4/gemini/verified_findings.csv) |

Each Round 2–4 run directory also contains `functional_candidates.csv`, `operational_candidates.csv`, and `cross_track_candidates.csv`. These are first-pass claims rather than extra confirmed findings. [summary.json](summary.json) records their per-track counts and each verifier's verdict totals.

Counts are per run. Findings may overlap between Codex and Gemini and between rounds, so no combined unique-weakness total is asserted. Reconcile the claims and adjudicate evidence before adding anything to the [pipeline's confirmed findings](../../../docs/RESULTS.md).

## Reading and tracing evidence

1. Choose a run and open its `verified_findings.csv`; IDs are local to that run. Follow retained source/merged finding IDs to the candidate files in the same directory.
2. Match the cited candidate IDs and field paths to [the classification review](../classification/README.md), then inspect the [input evidence](inputs/) and exact procedure packet clauses.
3. Read the complete applicability branches and relevant external references before accepting an implementation-impact claim.

Round 4 contains 13 Codex and 11 Gemini verifier rows (11 and 10 `supported`, respectively); these round-level rows can overlap across providers and do not represent unique weaknesses. See [the manual source review](../../../docs/MANUAL_SAMPLE_REVIEW.md) for independently checked examples, deduplication, and caveats.

The six large input CSVs are stored losslessly as gzip, including the original 145 MiB resume and 132 MiB conditional-reconfiguration files. From the repository root, use `gzip -dc results/agent_review/weakness_analysis/inputs/rrc_connection_resume.csv.gz > /tmp/rrc_connection_resume.csv`, or stream with Python's `gzip.open(..., 'rt', encoding='utf-8-sig', newline='')` and `csv.DictReader` after increasing `csv.field_size_limit(100_000_000)`. The same command pattern applies to every `.csv.gz` input.

Historical prompts reference uncompressed input filenames beside the original prompt. For a future rerun, supply the corresponding decompressed input files, current procedure-packet paths, exact prompt version, and separately recorded model settings. Do not execute a historical prompt assuming its old relative paths still exist. The original prompt and result content is preserved for provenance.

These artifacts do not alter `run_pipeline.py`, its 6,968 deterministic classifications, its 6,931 screening leads, or its three separately recorded confirmed cases. Gzip files were verified against source SHA-256 hashes; structural validation does not re-adjudicate the claims.
