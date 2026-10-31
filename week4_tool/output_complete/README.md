# Combined parameter inventory

Open `review.html` to search 6,968 structure-and-field-path records. Select a field to see its Markdown sections and source evidence. The section numbers identify matching field-index entries or structured declarations in sections 5, 6, 7, 9 and 10, not every prose mention. Matching repeated type names and field paths is a structural match, not proof of equivalent meaning. Broad message and UE-variable fields may be outside the project classification scope.

`classification_drafts.csv` and `inventory.json` contain the same 6,968 records. None have been classified. `prompts/` contains 1,806 prepared batches; all 6,968 IDs occur exactly once. Prompts use available field declarations and source-description windows. Where evidence is insufficient, the requested result is unresolved. No model calls were made.

The prior JSON match report covers the original 6,304 records only. The 664 additional records have not been connected to the supplied JSON files and show `Not connected`. The original indexed and broader outputs remain in `../output` and `../output_all`. Standalone named-type batches remain in `../output_all/standalone_type_batches.jsonl` and are not imported by the field batch workflow.

Rebuild using `extract_message_fields.py` followed by `build_complete_inventory.py`, then `week4.py prompts --out output_complete --limit 10000 --batch-size 6`. The original outputs remain independent. A rebuild recalculates the combined inventory and prompts; preserve any classification draft files you later create.
