# Spec Clause-Epoch Extraction Pipeline

Builds the version-aware clause database that backs `pool(b)` filtering for
the CR → affected-clause retrieval system. One run per spec; re-runs are
incremental (existing snapshots are reused, summary generation is resumable).

The output is an **epoch** database: one row per *(clause, validity window)*
rather than one row per *(clause, version)*. For TS 38.321 that is 2013 rows
covering 70 published versions, instead of the 327 × 70 = 22890 rows a
per-version table would need — without losing anything (see
[Verifying a built database](#verifying-a-built-database)).

## Directory contract

```
INPUT   {specs_root}/{spec}/vXX_XX_XX.docx      e.g. .../specs/38321/v16_07_00.docx
SCRIPTS .../design/scripts/spec_clause_summary_extraction/
OUTPUT  {db_root}/{spec}/                       e.g. .../design/spec_db/38321/
        ├── versions.json                       ordered version manifest
        ├── snapshots/{tag}/clauses.jsonl       per-version parsed clause tree
        │                                       (this is the only place the
        │                                        clause BODY TEXT is stored)
        ├── diffs/{tagA}__{tagB}.json           consecutive-version diffs
        ├── epochs.jsonl                        s04's epoch backbone
        ├── clause_summary.jsonl                THE clause-epoch database
        └── build_report.json                   counters, regen workload, warnings
```

`clause_summary.jsonl` is the file every consumer reads (`clause_db.py`,
`v3lib.py`, `load_inputs.py`, `s06_pool_query.py`) and the file
`audit_config.json → clause_epoch_db` should point at. **It carries no clause
body text** — only the summary, the typed key endpoints, the regex entities and
the `content_hash`. Anything that needs the raw normative text must read
`snapshots/{tag}/clauses.jsonl`.

`epochs.jsonl` is an intermediate: s04 writes it, s05 reads it *once*. After the
first s05 run, `epoch_input_path()` resumes from `clause_summary.jsonl` instead,
so a database shipped without `epochs.jsonl` still re-runs and resumes
correctly.

To process another spec: copy `config.yaml`, change `spec_number`, run
`./run_all.sh my_38331.yaml`. Paths, thresholds, regexes are all in the config.

**Not produced here.** `epochs_with_cr_metadata.jsonl`,
`clause_update_timeline.jsonl`, `cr_clause_changes.jsonl`,
`cr_version_update_summary.csv` and the other `cr_*` files that may sit in the
same directory come from `scripts/cr_affected_clause_prediction_model/`, a
separate pipeline that joins CR records onto this database. Nothing in this
folder reads or writes them.

## Steps

`./run_all.sh [config.yaml]` runs s01–s05 in order, then calls s06 as a sanity
check against the earliest version.

| # | Script | What it does | Flags |
|---|--------|--------------|-------|
| 1 | `s01_discover_versions.py` | Scan `vXX_XX_XX.docx` files, sort numerically, write `versions.json`. The **earliest present version is the seed** — no requirement to start at 16.7.0 or at a release boundary. | `--config` |
| 2 | `s02_parse_snapshots.py` | Parse each docx: detect `Heading N` paragraphs whose text starts with a clause number (or Annex headings); collect each clause's own body (tables serialized row-wise); compute `content_hash` (own text) and `subtree_hash`; mark Void clauses; derive parent / `is_leaf`. Writes one snapshot per version. Skips versions already parsed. | `--config --force` |
| 3 | `s03_diff_versions.py` | Diff consecutive snapshots by clause number: `added / removed / voided / modified` (+`changed_lines` from difflib) and heuristically paired `renamed` (report-only). | `--config` |
| 4 | `s04_build_epochs.py` | Seed epochs from the first version, then walk diffs: modified → close+reopen epoch (`needs_summary` iff `changed_lines ≥ regen_min_changed_lines`); added → new epoch (`born_in` recorded); voided → void placeholder epoch (never deleted); untouched → nothing. Verifies the contiguity invariant (each clause's epochs tile the timeline with no gaps/overlaps ⇒ `pool(b)` is single-valued). | `--config` |
| 5 | `s05_generate_summaries.py` | Regex-extract `entities` for all active epochs; generate the **summary and the typed `key_endpoints`** for `needs_summary` epochs; carry the previous epoch's summary *and endpoints* forward for small edits with `summary_stale=true`. Prompts, API client and endpoint validator are imported from `construct_spec_db.py` (see [Alignment](#alignment-with-construct_spec_dbpy)). Generation is **bottom-up**: a leaf from its own body, a parent from its own intro text plus its children's conclusions and endpoints *as of the parent epoch's `valid_from`* — this is what keeps a body-less parent such as `5.4.3.1` from degenerating into a bare title. Writes `clause_summary.jsonl`, checkpointed after every call. | `--config --mode --limit --only-clause --model --api-key --sleep --max-key-endpoints --audit-config --keep-stale-endpoints --regenerate-all` |
| 6 | `s06_pool_query.py` | The consumer API. `SpecPool.at(base)` returns active epochs with `valid_from ≤ base < valid_until`; `snap_base()` snaps an un-indexed base (e.g. `16.6.0`) to the nearest earlier indexed version; `serialize()` renders the retrieval document string. | `--db --base --leaves --clause` |

`--mode stub` is offline placeholders only (marked `conclusion_status="STUB"`,
no endpoints, loud warning). `--limit N` + re-run to resume. `--regenerate-all`
forces a full rebuild.

## Epoch record schema

`s04` writes the backbone to `epochs.jsonl`; `s05` fills it in and writes
`clause_summary.jsonl`.

```
spec, clause_num, clause_title, level, is_leaf,
valid_from, valid_until (exclusive; null = current), born_in,
status (active|void), release_from,
content_hash, body_chars, changed_by_versions,
needs_summary, summary, summary_stale, entities,
key_endpoints[]            {canonical_label, type, subtype}, typed against
                           audit_config.json -> vocab_path (schemas/vocab.json)
key_endpoints_status       OK | PENDING | FAILED | STALE_VOCAB
conclusion_status          OK | PENDING | FAILED | STUB
conclusion_source_model
```

Selection rule, applied identically at train / eval / inference time:

```text
an epoch is in view  <=>  valid_from <= b and (valid_until is null or b < valid_until)
                          and status == "active"
```

`valid_until` is exclusive, so one clause's windows tile the version axis
without overlap and exactly one epoch is selected per clause.

An epoch is regenerated unless **both** status fields are `OK`, which is the
same resume rule `construct_spec_db.py` uses. `STUB` rows are never treated as
finished; a database left over from the old stub-only mode is detected by its
summary template and regenerated automatically.

> **`summary_source_model` is a dead field.** Rows may carry
> `"summary_source_model": "stub"` left over from a pre-alignment s05. No
> current script writes or reads it, and it is *not* updated when a real
> summary is generated — in the shipped 38321 database all 2013 rows say
> `"stub"` while `conclusion_source_model` correctly says `claude-sonnet-4-6`.
> **Always read `conclusion_source_model`**; treat `summary_source_model` as
> noise.

## Carry-forward and `summary_stale`

`regen_min_changed_lines` (config, default 3) is the whole cost model. A
modified clause whose body changed by fewer than that many normalized lines
does **not** get a new LLM call: the new epoch inherits the previous epoch's
summary *and* its key endpoints verbatim, and is flagged `summary_stale=true`.

This is a deliberate trade, and it is measurable. In the shipped 38321
database, 649 of 2013 rows are stale, and **all 649 have a summary byte-identical
to their own previous epoch** (`build_report.n_carry_forward: 657`). Sliced at
v16.7.0, 75 of 187 clauses in view carry a stale summary — that is 40 % of the
retrieval pool described by text from an earlier body.

Lower `regen_min_changed_lines` to trade tokens for freshness; the cost is
visible in `build_report.n_needs_summary` before you spend anything (run
steps 1–4 first, read the report, then decide).

## Failure handling

s05 wraps each LLM call in `try/except Exception`. On failure it sets
`conclusion_status = "FAILED"` and `key_endpoints_status = "FAILED"`, leaves
`summary` as `null`, appends the row to `build_report.failed`, and continues.

**The exception text is printed to stderr only — it is not persisted.** If you
need to know *why* a row failed, capture stderr:

```bash
python3 s05_generate_summaries.py 2> s05.err
```

A failed row is retried automatically on the next run (the resume rule requires
both statuses to be `OK`). A failure on a clause's *first* epoch leaves
`summary: null` with no fallback, because carry-forward needs a predecessor.

`call_anthropic` retries only HTTP `429/500/502/503/529` and network errors
(5 attempts, exponential backoff). Any other HTTP status raises on the first
try. Failures scattered across versions of the same clause therefore indicate
transient API errors; failures concentrated on one huge clause (`Annex A`, the
Change history table) more likely indicate the reply hitting `max_tokens=1800`
and arriving as unclosed JSON.

## Vocabulary changes and the `STALE_VOCAB` trap

`build_report.json` records the `endpoint_vocab_hash` the endpoints were typed
against. On every run `mark_stale_vocab()` compares it to the current
`audit_config.json → vocab_path`:

- **hashes match** → nothing happens;
- **hashes differ** → every row with `key_endpoints_status == "OK"` is marked
  `STALE_VOCAB` and **regenerated**. On a full spec that is thousands of LLM
  calls;
- `--keep-stale-endpoints` keeps the old typing and only warns.

So before re-running s05 on a database built elsewhere, check the hashes:

```bash
python3 ../endpoint_vocab.py /home/wing/chenwei/OAIRan/CR_test/design/schemas/audit_config.json | grep vocab_hash
python3 -c "import json;print(json.load(open('/home/wing/chenwei/OAIRan/CR_test/design/spec_db/38321/build_report.json'))['endpoint_vocab_hash'])"
```

If they differ and you only meant to backfill a handful of failed rows, pass
`--keep-stale-endpoints`. If they differ because the vocabulary genuinely
changed, a full regeneration is the correct — and expensive — answer.

Nothing in this pipeline ever *writes* `vocab.json`; it is opened read-only
(`"rb"`, for hashing) by `endpoint_vocab.py`.

## Alignment with `construct_spec_db.py`

s05 imports the single-version builder as `CSD` rather than restating it, so
the two databases cannot drift on the parts that matter.

**Shared verbatim** (no duplicated code):

| Item | Used at |
|------|---------|
| `LEAF_PROMPT` / `PARENT_PROMPT` | `s05:377`, `s05:398` |
| `call_anthropic` | `s05:407` |
| `parse_llm_json` (strict: an out-of-vocabulary `type` is a hard error) | `s05:408` |
| `truncate` | `s05:380`, `s05:401` |
| `DEFAULT_MODEL`, `DEFAULT_MAX_KEY_ENDPOINTS` | `s05:216`, `s05:220` |

Both also load the endpoint ontology through `endpoint_vocab.load_endpoint_vocab
(audit_config)`, build the same `{vocab_path, type_hints, entity_subtypes,
type_union}` prompt block, use the same bottom-up order and the same
`children_block` format, and share the same resume rule.

**Deliberate differences** — know these before comparing two databases:

| # | Aspect | `construct_spec_db.py` | `s05` |
|---|--------|------------------------|-------|
| 1 | `entities` | **not produced at all** (only `key_endpoints`) | regex over the clause **body text**, from `config.yaml → entities.patterns` |
| 2 | prompt `version` / `release` | the whole spec's version from the filename | the **epoch's** `valid_from` / `release_from` |
| 3 | body truncation | `--max-clause-chars`, default **30000** | `summary.max_body_chars`, default **12000** |
| 4 | carry-forward | none (single version) | inherits the previous epoch below the regen threshold |

On difference 1: the `entities` in a database produced by
`convert_legacy_clause_db.py` are **not comparable** to s05's. The converter has
no clause body to work from, so it seeds `entities` with the key-endpoint
labels and then regexes the *summary* — in `38321_db.jsonl`, 94 of 187 rows have
`entities` byte-identical to their key-endpoint labels. s05's `entities` are a
genuine lexical channel over the normative text; a clause with no camelCase or
hyphenated identifiers (`1 Scope`) legitimately yields an empty list. Compare
`key_endpoints` across databases, never `entities`.

On difference 3: 230 of 2013 epochs in 38321 exceed 12000 body chars (46 exceed
30000), including `5.1.1`, `5.1.4`, `5.7`, `6.2.1` and `Annex A`. Set
`max_body_chars: 30000` if you want byte-for-byte comparability with a
single-version database.

## Verifying a built database

The epoch representation is only useful if it reproduces every version exactly.
Check that, rather than trusting the row count:

```python
import json
def vt(s): return tuple(int(x) for x in s.split('.'))
db   = "/home/wing/chenwei/OAIRan/CR_test/design/spec_db/38321"
vers = json.load(open(f"{db}/versions.json"))["versions"]
rows = [json.loads(l) for l in open(f"{db}/clause_summary.jsonl")]

pairs = missing = drift = 0
for v in vers:
    V = vt(v["dotted"])
    slice_ = {r["clause_num"]: r for r in rows
              if vt(r["valid_from"]) <= V
              and (r["valid_until"] is None or V < vt(r["valid_until"]))}
    for l in open(f"{db}/snapshots/{v['tag']}/clauses.jsonl"):
        s = json.loads(l)
        num = s["clause_num"]
        # snapshots key an annex "A", the epoch DB keys it "Annex A"
        e = slice_.get(num) or slice_.get(f"Annex {num}")
        pairs += 1
        if e is None:
            missing += 1
            print(f"MISSING {v['dotted']} {num}")
        elif e["content_hash"] != s["content_hash"]:
            drift += 1
            print(f"HASH DRIFT {v['dotted']} {num}")
print(f"{pairs} (clause, version) pairs: {missing} missing, {drift} hash drift")
```

For 38321 this reports **`14847 (clause, version) pairs: 0 missing, 0 hash
drift`** across all 70 versions. The `Annex` fallback in the lookup is needed
because the snapshots key an annex `A` while the epoch DB keys it `Annex A`; the
content hashes agree, so it is a naming difference only.

Also check `build_report.json`:

- `chain_overlaps` must be empty (otherwise `pool(b)` is not single-valued);
- `chain_gaps` lists clauses that disappeared and came back — review each;
- `n_incomplete` and `failed` list rows a re-run should backfill.

## Current 38321 database

Built 2026-09-06 from 70 docx versions (v15.0.0 … v19.3.0).

| Metric | Value |
|--------|-------|
| versions / epochs / distinct clause ids | 70 / 2013 / 327 |
| clauses in view at v16.7.0 | 187 |
| `n_needs_summary` / `n_carry_forward` / `n_open_current` | 1349 / 657 / 324 |
| `conclusion_status: OK` | 1995 |
| `key_endpoints_status: OK` | 1995 |
| `n_incomplete` (`FAILED`, retried on re-run) | 18 |
| `summary_stale` rows | 649 (75 of the 187 in view at v16.7.0) |
| summary model | `claude-sonnet-4-6` (1988 rows) |
| `chain_overlaps` / `chain_gaps` | 0 / 4 |
| key endpoints at v16.7.0 | 3701 over 187 clauses (mean 19.8) |

The 18 `FAILED` rows are `Annex A` × 11, `5.7` × 4, and `3.1@18.1.0`,
`4.4@15.0.0`, `5.11@15.0.0`. `5.11` has a single epoch spanning `15.0.0 → null`,
so its failure leaves `summary: null` with no carry-forward fallback — it is the
only clause with no summary at v16.7.0. Re-run s05 (with
`--keep-stale-endpoints`, see above) to backfill them.

The four `chain_gaps` are `5.22.1.4.0` (absent 17.0.0 … 17.1.0) and
`5.22.1.4.1.{1,2,3}` (absent 18.9.0 … 19.0.0).

`build_report.json` records `endpoint_vocab_path:
/mnt/d/Research/5G_QA/Change_Request/spec_clause_summary_extraction/vocab.json`
and hash `sha256:dc2f31fe…` — a different machine and a different vocabulary
file. The local `schemas/vocab.json` hashes differently (and is still being
edited), so see the `STALE_VOCAB` section before re-running stage 5.

## Design notes

- **Cost model:** LLM summary calls ≈ first-snapshot clause count + number of
  *large* modifications + additions. Untouched clauses (the vast majority per
  version step) cost nothing. `build_report.json` prints the exact workload
  before you spend tokens: run steps 1–4 first, read `n_needs_summary`, then
  decide the `regen_min_changed_lines` threshold and run step 5.
- **Void ≠ delete:** voided clauses stay as placeholder epochs so historical
  pools remain exactly what a CR author saw at that base. Their summary is
  deterministic (`"Clause X is void in this range."`), costs no LLM call, and
  carries `conclusion_source_model: null`.
- **Renames** are only reported (`diffs/*.json → renamed`). 3GPP renumbering
  is rare; review the report and, if a rename is real, merge the two epoch
  chains manually (or treat as remove+add, which is safe for retrieval).
- **Resumability:** s02 skips parsed versions; s05 skips epochs whose
  conclusion *and* endpoints are both `OK`, and checkpoints the whole file
  after every LLM call. Interrupt and re-run freely.
- **One ontology:** endpoint types/subtypes come from `endpoint_vocab.py`
  reading `audit_config.json -> vocab_path`. If that vocabulary changes, s05
  marks previously generated endpoints `STALE_VOCAB` and regenerates them
  (`--keep-stale-endpoints` to opt out), so the epoch DB never drifts away from
  the vocabulary its consumers validate against.
- **Downstream use:** training positives/negative mining/evaluation all call
  `SpecPool.at(cr.base)` — one selection rule everywhere, which is what makes
  the leakage guarantees of the retrieval spec hold.

## Fallback: only one version's `.docx` is available

`convert_legacy_clause_db.py` converts a single-version
`clause_conclusion_db/2.0` snapshot into the epoch JSONL format:

```bash
python3 convert_legacy_clause_db.py \
  --in  ../../spec_db/ts_138321v160700p.json \
  --out ../../spec_db/38321_db.jsonl \
  --config config.yaml
```

Flags: `--in --out --spec-id --valid-from --valid-until --config --audit-config`.

Its limits, because it knows exactly one version: a CR at an earlier version
resolves nothing (every clause reports `NOT_YET_INTRODUCED`) unless you widen
the window with `--valid-from`; `born_in` is the snapshot version, not the real
introduction version; `changed_by_versions` is empty; `content_hash` is null
(the snapshot DB stores no clause body); nothing is ever `summary_stale`; and
`entities` are labels + summary tokens, not body tokens (see difference 1
above). Every converted row carries `source_db` / `source_schema` /
`source_version` so an audit can tell converted rows from real epochs.
