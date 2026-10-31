# Broad inventory and classification preparation

This is an expanded working inventory from the supplied TS 38.331 V19.3.0 Markdown. It is not a claim that all listed items must be classified or that the Markdown contains every relevant 3GPP parameter.

- `review.html`: searchable view of 6,304 extracted field records. The original 899-field output is unchanged in `../output`.
- `inventory.json`: field records, nested paths, source locations, evidence and JSON matching details. `indexed_candidate` marks the original indexed set.
- `classification_drafts.csv`: exported field table. No classifications have been generated yet.
- `other_inventory_items.csv`: 118 core IE entries, 1,244 named types, 34 messages, 14 UE variables and 502 constraints, with source line numbers. These categories overlap and must not be added as unique parameter counts.
- `coverage_report.json`: independent checks of indexed source rows and section 7 type headings, plus extraction limitations.
- `prompts/`: 1,646 prepared batches covering each of the 6,304 field records exactly once. JSON task files are compatible with the existing `apply` command; matching Markdown files are readable prompts. No model calls were made.
- `standalone_type_batches.jsonl`: 70 preparation batches for the 420 named types with no fields extracted. These may include scalar types, aliases, empty structures or extraction limitations. They need relevance and evidence assessment; the existing `apply` command does not import these batches.

Coverage: 1,285 indexed Markdown rows have linked evidence in the broad inventory, and all 1,244 section 7 named-type headings appear in the type catalog. Different source rows may refer to the same field record. This check does not establish that every nested ASN.1 field was parsed correctly. Section 9 message fields and section 10 variable fields are not separately extracted by the existing helper; their entries remain listed in `other_inventory_items.csv`, with source locations for future extraction. Constraint rows are context, not presumed classification targets.

Source entry descriptions and exact source quotes are available where extracted. An LLM should mark a classification unresolved when the supplied evidence does not establish its direct role. These are prepared batches only, not finished or automatically reviewed classifications.

Rebuild using `week4.py extract --scope all --out output_all`; then run `audit_full_inventory.py`, `prepare_standalone_batches.py`, and `week4.py prompts --out output_all --limit 10000 --batch-size 6`. Runs do not call a model unless the separate `classify` command is used with credentials.

## Fields from sections 9 and 10 and Markdown section locations

Run `python extract_message_fields.py` to regenerate `fields_with_sections.csv`, `fields_with_sections.json`, and `sections_9_10_report.json`. These are separate from `inventory.json` and `review.html`: the existing search page and earlier classification prompts have not been updated with the new records. The CSV is the combined list.

The `markdown_sections` column records matching structured declarations or field-index rows in sections 5, 6, 7, 9 and 10. It does not list every passing name mention or prose description, such as section 8. Source locations include section, line and entry for each matched occurrence. A match uses the named structure and nested field path, not just the field name; identical paths in reused type names do not guarantee semantic identity. Records retain each source occurrence for inspection.

The script found 1,566 section 9 field occurrences and 50 section 10 occurrences. It added 664 structure-and-field-path records, giving 6,968 combined records. Inclusion of fields from carrier messages and UE variables does not establish that all are project classification targets. The extractor is not a complete ASN.1 compiler.
