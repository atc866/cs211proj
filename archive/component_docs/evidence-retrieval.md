# Week 6 evidence retrieval and cross-reference inventory

`build_evidence_packs.py` joins the Week 4 candidate inventory to the Week 5
TS 38.331 v19.3.0 clause index. It writes one JSONL record per candidate with
structural definition locations, exact field-name occurrence snippets, explicit
internal clause citations, incoming references, one-hop context, and bracketed
external reference numbers. It keeps full clause text in the Week 5 SQLite
database to avoid duplicating large source text in every pack. For repeated
field mentions within one clause, the pack retains up to four context snippets
and records any additional occurrence count; the clause ID still signals that
the field occurs in that clause.

For field-mention clauses that cite bibliography entry `[23]` (TS 24.501), the
builder also searches the supplied parsed TS 24.501 v19.8.0 snapshot at
`parser_test/24501-j80.jsonl` for exact field-name occurrences. These are
lexical matches only, and the snapshot version is recorded because it differs
from the TS 38.331 v19.3.0 source. Other referenced specifications are mapped to
their bibliography entries but are not loaded.

Run from the repository root:

```sh
python3 week6_tool/build_evidence_packs.py
```

Outputs are `week6_tool/output/evidence_packs.jsonl`,
`candidate_evidence_summary.csv`, and `build_report.json`. The JSONL pack is
about 55 MiB and is ignored by Git; it is reproducible from the tracked
Week 4/5 inputs and builder. The compact summary and build report are suitable
for version control.
Open `week5_tool/output/lookup.html` or query `week5_tool/output/lookup.sqlite`
with a clause number from a pack to inspect complete source text.

This is deterministic retrieval, not semantic interpretation. Exact field-name
occurrences can include sibling mentions, and a structural declaration does not
prove purpose or project relevance. Explicit internal clause citations resolve
only when the cited clause number exists in the indexed TS 38.331 snapshot.
Bracketed references are recorded and mapped to bibliography entries. Only
TS 24.501 has a local cross-spec snapshot; other specifications and version
selection remain review items. Shorthand citations, inferred relationships, and
indirect semantic dependencies remain review items.
