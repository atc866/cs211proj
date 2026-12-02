# Week 4 inventory inputs

The active Week 4 output used by the project is `output_complete/inventory.json` (6,968 records). To rebuild the combined inventory from the extraction source, first regenerate `output_all/inventory.json` and `output_all/fields_with_sections.json` using the Week 4 extraction workflow, then run:

```sh
python3 week4_tool/build_complete_inventory.py
```

The checked-in combined inventory is the input for the current Week 5–8 pipeline. Earlier per-group prompts, draft classifications, and review pages were removed from the active tree; their superseded instructions and work packages are in `archive/`.

See the root [README](../README.md) for the supported end-to-end rebuild commands and interpretation of the results.
