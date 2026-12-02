# Agent batch classification

## Results and entry points

The saved run contains **2,617 unique fields in 105 batches** (25 fields per batch, with 17 in the last batch). There are **1,276 functional**, **1,331 operational**, and **10 insufficient_evidence** primary decisions. Secondary roles are recorded for **279 fields** (204 functional, 75 operational). The [audit](classification_audit_findings.csv) records **36 follow-up flags**; those suggestions have not been applied to the results.

- [classifications.csv](classifications.csv) combines the original results in batch and source-row order, adding only `source_batch`.
- [results/](results/) preserves the 105 original result CSVs byte-for-byte.
- [inputs/](inputs/) holds each matching evidence batch as a losslessly compressed `.csv.gz`.
- [Original full-run instructions](CLASSIFICATION_PROMPT.original.md) preserve the rubric and expected schema.
- [Calibration archive](calibration/) contains the initial 100-field pilot, two calibration sets with independent worker outputs, and a later 100-field wave with its saved 16-case spot check.
- [summary.json](summary.json) gives counts and comparison with the main baseline; [provenance.json](provenance.json) records source and stored hashes.

## Source and scope

The evidence came from the field-review export and locally indexed TS 38.331 v19.3.0 specification in the original checkout. Each row retains the field identity, structure/path, declaration, definition evidence, procedure passages, and evidence gaps. The 105 batches reproduce the ordered 2,617 candidate IDs and source columns from the retained `parameter_review.csv`; the much larger combined input is not stored again. The underlying [full inventory](../../../data/inventory/parameters.json) contains 6,968 records.

The exact selection/export settings that reduced the full inventory to the 2,617-row review were not retained with this run. This collection documents the available subset rather than claiming that all 6,968 records received agent review. Downloads and Documents held identical copies of the classification artifacts; one copy is retained here.

## Process

1. The initial pilot tested the rubric on four 25-field batches. Two smaller calibration sets then had independent workers classify the same evidence. The saved prompts, outputs, comparisons, and pre-run references show how borderline role decisions were checked. Agreement measures consistency rather than independent truth.
2. The rubric was refined to distinguish a reported preference from the recipient's possible response, resource selection from direct control, and primary content from a distinct evidenced secondary role. A second 100-field wave and a 16-case spot check preceded the larger review.
3. The full-run prompt assigned one agent per batch, running batches in waves when concurrency was limited. It requested **GPT-6 Luna with high reasoning effort when available**. This is a recorded request, not proof of the actual model serving every batch; per-worker execution metadata was not retained.
4. Workers started with `declaration`, `purpose_evidence`, and `field_specific_evidence`. They consulted procedure evidence when needed, checked the exact owner, message and branch, and wrote one structured result per input row.
5. Each batch was required to preserve ordered candidate IDs, structures and field paths, use the defined categories, and provide rationales and source references. The consolidation rechecked those structural properties and retained the separate audit flags without applying them.

## Classification rubric

- **functional:** identifies or describes what a procedure operates on or provides, including resources, capabilities, measurements, and reported preferences.
- **operational:** directly controls whether, when, or how an action executes or how protocol state is created, changed, or removed.
- **insufficient_evidence:** the supplied evidence does not establish the field's direct role; the rationale states the gap.

Judge the exact field in its applicable procedure, not its name alone. A secondary category requires a distinct source-supported role and a separate explanation. The original nine-column result schema is preserved; the combined CSV adds `source_batch` for traceability.

## Reading compressed evidence

From the repository root, inspect a batch without creating an uncompressed copy:

```python
import csv, gzip
csv.field_size_limit(100_000_000)
with gzip.open('results/agent_review/classification/inputs/batch_001.csv.gz',
               'rt', encoding='utf-8-sig', newline='') as stream:
    for row in csv.DictReader(stream):
        print(row['candidate_id'], row['structure'], row['field_path'])
```

To extract one file locally, use `gzip -dc results/agent_review/classification/inputs/batch_001.csv.gz > /tmp/batch_001.csv`. Match `candidate_id` and `source_batch` to the original result file and consult the stored source passages. Old prompts name `week8_tool/output/...`; the corresponding current paths are the directories linked above. Calibration scripts are historical helpers; their original relative data layout is preserved within `calibration/`.

## Relationship to the automated pipeline

The pipeline still uses [its deterministic classifications](../../../pipeline/analyze/output/candidate_classifications.csv). Within the reviewed subset, 999 formerly functional fields were labeled operational, 146 formerly operational fields were labeled functional, and 10 formerly functional fields were marked insufficient evidence. These 1,155 differences are saved review outcomes, not automatically accepted corrections. Resolve the audit flags and reconcile the differences before switching the pipeline to agent labels. Review quality and source-reference correctness require semantic checking beyond CSV validation.
