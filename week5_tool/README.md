# Week 5 parameter lookup

Open `output/lookup.html` in a browser. Search by field or containing structure, select a field, then expand Full clause. This is an offline page with no model calls or API key. It indexes 6,968 field records against 704 TS 38.331 version 19.3.0 clauses. The page includes Markdown section locations. The original classification page remains separate.

Matches: 6,900 field records have a matching ASN.1 containing named type, nested field path and datatype. Another 68 have exact field-name occurrences only. Name-only matches are explicitly unresolved, not silently promoted to definitions. A matching declaration locates syntax; it does not establish the field's purpose or whether it is in project scope. Descriptions and conditions are available in the complete extracted clause text. This tool does not automatically decide which prose belongs to each field. It does not follow references or perform classification.

Source text: all parsed clause bodies are copied unchanged into the database and page. A small preview is only for navigation. Full clause text, parent clause bodies and immediate subsection bodies can be expanded. Other conditions may occur elsewhere; cross-reference resolution remains future work. The upstream parser normalizes whitespace and serializes tables as rows, so visual table layout is not retained.

Important extraction correction: the supplied s02 parser originally discarded bodies after unnumbered IE headings. It now keeps those headings and bodies in their numbered clause. The TS 38.331 extraction was regenerated with this fix. The older TS 24.501 extraction has not been regenerated with this additional fix and is not used by this lookup.

Files: `output/lookup.sqlite` is the indexed database; `output/build_report.json` records input hashes, version and counts; `output/match_summary.csv` is the field-to-clause summary. `lookup.py` is the rebuild/query script. `test_lookup.py` covers repeated-name isolation, exact name boundaries, original text fidelity and retention of unnumbered headings/tables. Actual data checks verify all 704 clause bodies and all 6,968 IDs. Browser automation could not launch on this machine; visual browser behavior has not been verified.

Commands (use the bundled Python executable on this computer):

    python lookup.py build
    python lookup.py query --search SecurityAlgorithmConfig
    python lookup.py query --candidate W4-REPLACE-WITH-ACTUAL-ID
    python lookup.py query --clause 6.3.2
    python -m unittest -q test_lookup

Rebuilding uses `../week4_tool/output_complete/inventory.json` and `../parser_test/38331-j30.jsonl`. Keep those inputs alongside this folder. TS 24.501 is not mixed into these results.
