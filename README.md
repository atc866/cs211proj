# Project J: parameter classification and specification analysis

This repository contains the Week 4–7 work for classifying candidate
parameters in 3GPP TS 38.331 and retrieving their specification context.

## Current classification scope

The default scope is the **899 indexed Week 4 candidates**. Supporting fields,
message/UE-variable records, and other inventory extras are kept out of the
current analysis. The combined inventory has 6,069 such extras; they remain
available in the source inventory and can be included explicitly later.

Every in-scope candidate is assigned one primary category by the Week 7
pipeline:

- **Functional:** identifies, describes, selects, or carries a capability,
  resource, measurement, or configuration value.
- **Operational:** governs execution, timing, conditions, procedures, states,
  or control behavior.

The automated classifier compares direct field names and available
field-specific definitions. It does not classify from the parent container's
name. When the evidence is tied or sparse, it assigns Functional by default
because ASN.1 information elements usually carry data/configuration; an
Operational assignment needs positive behavior/procedure cues. These are
consistent project classifications, not expert-validated ground truth.

## Run the current pipeline

From the repository root:

```sh
python3 week7_tool/build_pipeline.py --top-k 8
```

This creates shareable classification and summary files plus reproducible
retrieval artifacts in `week7_tool/output/`, including separate Functional and
Operational lists, containment paths, parent-child links, top-k specification
evidence, co-use/influence links, and weakness screening candidates. Large
retrieval artifacts are ignored by Git. To query a parent branch or category:

```sh
python3 week7_tool/query.py --parent RRCReconfiguration --limit 25
python3 week7_tool/query.py --category Operational --limit 25
```

The 6,069 extras stay out of scope by default. `--include-extras` exists only
for a later scope expansion.

## Repository map

- `week4_tool/`: candidate inventory, group work packages, and import helpers.
- `week5_tool/`: searchable local specification clause index.
- `week6_tool/`: candidate evidence and cross-reference retrieval.
- `week7_tool/`: in-scope classification, hierarchy, top-k retrieval, influence,
  and weakness screening code.
- `guidance/`: human instructions, project/AI handoffs, status summaries, and
  reference notes.
- `guidance/reference/TS38331_Security_Handover_IE_Inventory.md`: source
  inventory used by the Week 4 extraction scripts.

Start with [`guidance/WEEK7_PIPELINE.md`](guidance/WEEK7_PIPELINE.md) for the
current process and [`guidance/WEEK7_AI_HANDOFF.md`](guidance/WEEK7_AI_HANDOFF.md)
for exact output counts, methods, and continuation notes. Week-specific
historical status is in `guidance/WEEK6_STATUS.md`.

## Scope note for later

The combined inventory also contains 6,069 supporting, message, and
UE-variable records. These were useful during earlier retrieval experiments,
but are excluded from the default current pipeline so the group can focus on
the indexed 899. Do not mix them into results unless project scope is expanded.
