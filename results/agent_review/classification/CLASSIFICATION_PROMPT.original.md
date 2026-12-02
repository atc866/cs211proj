# Batch classification prompt

Set `N` and `START_BATCH` for each run. The values below start with batch 005.

```text
Classify N batches from week8_tool/output/classification_batches/.

N = 4
START_BATCH = 005

Process N consecutive batch files starting with START_BATCH. Assign one
subagent to each batch. Use GPT-6 Luna with high reasoning effort when
available. If concurrency is limited, run the requested batches in waves.
Each subagent reads its assigned batch and writes one result for it.

Classify the direct role of the exact field in its named structure and
relevant procedure:
- functional: Identifies or describes what the procedure operates on or
  provides, such as a resource, capability, measurement, or reported
  preference.
- operational: Controls whether, when, or how an action runs, or how
  protocol state is created, updated, or removed.
- insufficient_evidence: The available evidence leaves the role unresolved.

Apply these rules to related cases:
- A resource index or list that specifies which resources an existing
  action uses is generally functional. For example, a preamble index
  identifies the preamble to use for beam failure recovery.
- A mode switch, timing or backoff setting, or waveform instruction that
  controls how an existing action runs is operational. For example,
  ra-OccasionType-r19 selects between two configured PRACH occasion sets,
  ra-PrioritizationTwoStep-r16 configures power ramping and backoff scaling,
  and cyclicPrefix selects the extended or normal prefix. For a composite
  field, inspect its members to establish what that field directly controls.
- A received field that carries configuration and directly gates a separate
  action in the receiving procedure is operational primary and functional
  secondary. Name the condition and resulting action.
- A reported field that conveys information and also determines whether
  another field is included is functional primary and operational
  secondary. A reported preference is functional in the reporting procedure.
- A list or identifier that supplies a resource can have an operational
  secondary role if the spec defines a separate fallback on omission.
  For example, refLocList-r19 supplies reference locations, and its absence
  when closestLocsToReport is signalled makes the UE use the SIB19 list if
  available.

Start with declaration, purpose_evidence, and field_specific_evidence.
Check the procedure passages when the role is unclear or a distinct
secondary role is plausible. Prefer evidence for the exact field and
message or event. Use a short source reference and a one-sentence rationale
for each assigned role. For an operational label, name the specific action,
condition, or setting. Use a short verbatim excerpt when it helps establish
a borderline role. For insufficient_evidence, state what is missing.

Use Python's csv module to handle quoted multiline input fields. Write
one output row per input row, in source order, to
week8_tool/output/classification_batches/results/batch_NNN_results.csv.

Output columns:
candidate_id,structure,field_path,primary_category,primary_rationale,primary_reference,secondary_category,secondary_rationale,secondary_reference

Leave secondary columns blank when the evidence supports one role. Before
marking a batch complete, read it back and verify the ordered candidate IDs,
structures, field paths, row count, and valid categories against the input.
Save each completed batch so it can be reused on restart after validation.
Report completed batches, row totals by category, and any open batches.
```
