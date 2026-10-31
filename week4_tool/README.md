# Week 4 parameter helper

Start by opening **output/review.html** in your browser. It is a searchable,
read-only table: search a name, then click its parameter button to inspect the
structure, source text, location and any draft classification. It works offline.
Two earlier example classifications for `SecurityAlgorithmConfig` remain saved in
`drafts.json`. After adding JSON context they are marked **Previous draft needs
recheck**, rather than presented as current answers. No additional classifications
have been generated. These examples are not human-approved or completed Week 4 work.

## Connect the supplied JSON files (no API key)

The tool now uses `index.json` to look up field names, `ie.json` to check their
specification, containing structure/nested path and datatype, and `definition.json`
to look up relevant terms and abbreviations. It makes no LLM or network calls.

To update an existing extraction:

```powershell
.\Run-Week4.ps1 enrich
```

`extract` now connects the JSON files automatically, looking beside the Markdown
inventory. Use `--json-dir "C:\path\to\reference-files"` for another location, or
`extract --skip-json` to explicitly extract Markdown only. The three original JSON
files are read-only inputs.

Current indexed-scope results:

- 899 field rows preserved; 802 have one contextual JSON match and 97 need a context check.
- 45 source-scoped JSON descriptions are attached as classification evidence.
- 236 possible descriptions are retained for inspection but excluded from classification
  evidence because the JSON merges occurrences or does not establish description scope.
- 468 fields have glossary lookups. Glossary definitions retain their own source and
  version and do not establish the behavior of an individual field.
- 312 suggested groups based on the same structure, source entry or declared named type.
  These overlap and are not 312 separate procedures or semantically reviewed groups.

The review page has a **JSON connection** filter. Click a parameter to see matching
notes, descriptions, glossary explanations and the suggested groups it belongs to.
“Matched” means the field identity passed contextual checks; it does not mean a
description exists or that its version is always recorded. Read the version notes.

Matching never borrows a description from another specification merely because a
name matches. For example, the 5G `t304` field is connected to its TS 38.331 record;
the available LTE TS 36.331 description is excluded. A missing description stays missing.
Repeated/merged JSON fields retain their aggregated relationship warning. Ambiguous
or unsupported links are shown for inspection without being used as evidence.

`output/json_match_report.json` contains counts, source-file hashes and limitations.
`output/suggested_groups.csv` and `.json` list the groups, reasons and member IDs.
Review-note fingerprints now include all connected source files. Existing review
notes survive reruns; changed source hashes indicate that a review needs checking.

## What this does

1. Extracts fields from the supplied Markdown inventory, preserving their structure
   and nested path. A repeated field name under another structure stays separate.
2. Connects fields to the inventory's descriptions and supplied JSON records/glossary.
3. Can ask an LLM to draft purpose, functional/operational category, rationale,
   secondary role and a comparison group.
4. Validates IDs and exact source quotations before importing a classification.
5. Exports a table and keeps your review notes separate from generated content.

It does not detect specification conflicts, parse the PDFs, or replace your review.
No extra Python packages are needed (Python 3.10 or newer).

## Candidate scope: please read

The inventory is broader than an approved parameter list. It contains structures,
individual fields, supporting types, carrier messages, internal variables and
constraints. The script cannot settle the instructor's intended boundary for you.

**Default `indexed` scope:** use the fields explicitly indexed in Sections 5 and 6.
This currently produces **899 distinct structure + field-path rows**. It is a
manageable starting set, not a claim of complete project coverage.

**Optional `all` scope:** include every field extracted from the Section 7 catalog
as well as the Section 5/6 index fields: currently **6,304 rows**. This deliberately
includes supporting and potentially unrelated sibling fields. Review relevance.

Root scalar types and list aliases are not falsely turned into field rows. The
separate `structure_catalog.csv` lists all 1,244 catalog types, including those
without fields, so they are not silently lost. If a scalar IE itself is in your
assigned scope, add/classify it explicitly during scope review.

Sections 9–11 are not recursively expanded into more candidate fields. Their
messages/variables/constraints need a separate scope decision. This is extraction
for Week 4, not a formal ASN.1 compiler or an exhaustive specification checker.

## Files to use

| File | Meaning |
|---|---|
| `output/review.html` | Searchable view of generated data. Click a parameter for evidence. |
| `output/classification_drafts.csv` | Generated table; can be opened in Excel. Regenerated on export. |
| `output/my_review.csv` | Your own category, review status and notes. These columns survive reruns. |
| `output/structure_catalog.csv` | List of containing/supporting types, including scalar types. |
| `output/inventory.json` | Full extracted records and preserved source context. |
| `output/extraction_report.json` | Scope, counts, extraction warnings and limitations. |
| `output/drafts.json` | Saved LLM answers with source fingerprints and model labels. |
| `output/prompts/` | Small evidence bundles and prompts for a chat or model. |
| `output/json_match_report.json` | Match counts, description checks, input-file hashes and limitations. |
| `output/suggested_groups.csv` | Proposed groups and their field IDs; not reviewed classifications. |

Do not edit the generated drafts CSV expecting changes to survive export. Put your
decisions in `my_review.csv`. A reviewed row should have your category, rationale
in your notes, and `review_status` set to `Reviewed` or `Unresolved`. Copy its
`current_source_hash` into `reviewed_source_hash` to record which source you checked.
If these hashes differ after a source update, recheck that review. This program
does not automatically declare a classification reviewed.

## Run it on Windows

Open a PowerShell terminal in this `week4_tool` folder. The launcher uses the
bundled Python runtime on this computer, or an installed Python if available.

Extract the default starting set (no network or model calls):

```powershell
.\Run-Week4.ps1 extract
```

For another inventory location:

```powershell
.\Run-Week4.ps1 extract --inventory "C:\path\to\inventory.md" --json-dir "C:\path\to\reference-files"
```

To inspect the broader set without replacing the default output:

```powershell
.\Run-Week4.ps1 extract --scope all --out .\output_all
```

If PowerShell blocks scripts, run `week4.py` with your installed Python instead:
`py -3 week4.py extract`. On this computer the bundled executable is also at
`C:\Users\atchu\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`.

## Option A: classify using a chat (no API key)

Generate one small group:

```powershell
.\Run-Week4.ps1 prompts --contains ReconfigurationWithSync --limit 1
```

Open the printed `.md` prompt and give its full contents to an LLM in a chat. Ask
for the JSON response in the requested format. Save the answer as `answer.json`.
Then import it using the matching task `.json` printed by the command:

```powershell
.\Run-Week4.ps1 apply --task .\output\prompts\TASK-REPLACE-WITH-ACTUAL-ID.json --results .\answer.json --model "chat model name"
```

The ID above is a placeholder. Use the actual generated filename. Import rejects
unknown/duplicate/missing IDs, invented quotes, unsupported resolved categories,
and stale/edited source evidence. It checks quotation fidelity, not whether the
model's interpretation is correct. Human review remains necessary.

## Option B: automatic OpenAI model requests

The `classify` command sends selected Markdown excerpts to OpenAI. It needs an
API key in `OPENAI_API_KEY` and an API model ID supplied via `--model` or
`OPENAI_MODEL`. Set the key locally; do not put it in project files or chat.
The model must support the Responses API and JSON-object output.

```powershell
# After setting OPENAI_API_KEY in your terminal environment:
.\Run-Week4.ps1 classify --model YOUR_API_MODEL_ID --contains ReconfigurationWithSync --limit 1
```

Start with one batch and inspect its output. Raise `--limit` only when ready;
each run can make up to that many model requests (plus transient-error retries).
Each batch contains up to six fields from one structure. Completed batches are
saved immediately, and reruns skip current drafts. Changed source context or
classification instructions invalidate the old draft automatically. To deliberately
reclassify with a different model, use a separate output folder and extract first.

The request integration follows the [official Responses API reference](https://developers.openai.com/api/reference/python/resources/responses/methods/create).
Live API calls require credentials and were not exercised during the offline tests.

## Evidence limitations

The full source-entry description is preserved in `inventory.json`. Prompts use
up to six name-matching windows, with 2 preceding and 23 following lines, merging
overlaps. These windows can omit longer conditions or include descriptions of
siblings. Exact matches and locations are retained, but a human must check context.
Some fields have no matching English description in the supplied extract at all;
those must stay unresolved unless additional evidence is supplied. `t304` is one
such example in the current source entry: the script does not invent its purpose.

Printed page numbers are the parent's starting page, not necessarily the field's
exact page. Use the original specification to resolve uncertainties.

## Checks

```powershell
py -3 -m unittest -v
```

Tests cover nested choices, enumerations versus fields, repeated names, actual
source lines, missing descriptions, rejecting invented citations, resuming drafts,
preserving review notes, mocked API responses, JSON matching, version/specification
exclusion, ambiguous fields, unscoped descriptions, glossary links and group membership.
