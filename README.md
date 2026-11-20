# Project J: parameter classification and specification analysis

This repository contains the Week 4–9 workflow for organizing candidate
parameters from 3GPP TS 38.331, retrieving their specification context, and
screening for possible inconsistencies. The tree-based viewer adds a way to
follow declarations and relevant source context across linked fields and
clauses.

## Current scope

The default pipeline processes **all 6,968 records** in the combined Week 4
inventory: the original 899 indexed candidates plus 6,069 additional
supporting, message, and UE-variable records. Each record gets one consistent
Functional or Operational label, comparison-group memberships, and a
procedure description record. Automated labels and screening leads are
reproducible project-rule results, not expert-validated findings.

- **Functional:** identifies, describes, selects, or carries a capability,
  resource, measurement, or configuration value.
- **Operational:** governs execution, timing, conditions, procedures, states,
  or control behavior.

Sparse or tied evidence defaults to Functional; Operational requires positive
procedure/control cues. Run `--indexed-only` only to reproduce the earlier
899-record subset.

## Run the pipeline

From the repository root:

```sh
python3 week7_tool/build_pipeline.py --top-k 8
```

This rebuilds the Week 7 artifacts under `week7_tool/output/`. It creates
classification lists, top-K evidence, containment and parent/child paths,
comparison groups, complete per-record procedure descriptions, parameter
co-use/influence links, and three comparison tracks: Functional,
Operational, and Functional-to-Operational cross-track checks. The findings
are prompts for investigation, not confirmed specification defects.

Run the audit after building to re-check record coverage, category-rule
consistency, group links, procedure entries, and retrieved clause links:

```sh
python3 week7_tool/audit_outputs.py
```

It writes a per-record checklist and an audit report. A passed check means the
record is complete and follows the documented rule; sparse evidence remains
visible and the audit does not claim expert semantic validation.

Week 8 reviews each generated weakness lead and builds a traceable evidence
chain. After rebuilding Week 6 and Week 7 outputs, run:

```sh
python3 week8_tool/review_findings.py
```

The review table separates confirmed, rejected, and unresolved leads; read
[`guidance/WEEK8_REVIEW.md`](guidance/WEEK8_REVIEW.md) before interpreting them.

## Follow source links

Open [`tree_tool/tree.html`](tree_tool/tree.html) in a browser to navigate
candidate fields, linked declarations, field descriptions, cited clauses, and
procedure context. The companion
[`tree_tool/output/field_evidence.html`](tree_tool/output/field_evidence.html)
contains evidence packets for the full candidate set. The viewer labels
retrieved passages by source and route; retrieved context still needs an
applicability check before it supports a finding.

### Review and rebuild v5

Download [the field-by-field v5 evidence review](guidance/CS211_V5_Evidence_Review.html)
and open it in a browser to search the 6,968 fields, read cited clauses, or
export the review as CSV or JSONL. The report records the evidence gaps in
this baseline, including incomplete procedure context.

From the repository root, run the following with Python 3.11 or newer.
The commands use the supplied Word source and the tracked inventory and NAS
snapshot. Run them in order so both Week 6 builders use the same RRC snapshot.

```sh
python parser_test/rebuild_38331_snapshot.py
python week5_tool/lookup.py build
python week6_tool/build_evidence_packs.py
python week6_tool_local/evidence.py build
python tree_tool/build_tree.py
python tree_tool/export_evidence.py --all --output tree_tool/output/field_evidence.jsonl --viewer tree_tool/output/field_evidence.html
```

The final command writes one JSON line per inventory ID and an offline viewer.
The large full JSONL exports and local Week 6 database are generated locally.
For a quick export after building the tree, replace `--all` with
`--candidate W4-004d8dc7bf115b14` and choose separate output filenames.
This selects the SIB1 request configuration’s `p-Max-r19` field.

Useful lookups:

```sh
python3 week7_tool/query.py --parent RRCReconfiguration --limit 25
python3 week7_tool/query.py --category Operational --limit 25
```

See [`guidance/WEEK7_PIPELINE.md`](guidance/WEEK7_PIPELINE.md) for the stages,
outputs, and interpretation rules. `guidance/` contains the group and AI
handoff notes. The Week 4 inventory and Week 5 clause index are the reproducible
inputs; the source snapshot is TS 38.331 v19.3.0.

## Repository map

- `week4_tool/`: candidate inventory and import helpers.
- `week5_tool/`: searchable specification clause index and parser.
- `week6_tool/`: candidate evidence packs and cross-reference resolution.
- `week7_tool/`: all-record classification, retrieval, comparisons, and
  weakness screening.
- `week8_tool/`: review dispositions and evidence-chain assembly for every
  Week 7 screening lead.
- `tree_tool/`: linked evidence graph, browser viewers, and source-backed
  evidence packet exporter.
- `guidance/`: human instructions, handoff notes, and project context.

## Later scope note

Possible future work includes deeper semantic similarity, broader external
specification ingestion, and expert validation of automated findings. These
are recorded as future ideas, not requirements of the current pipeline.
