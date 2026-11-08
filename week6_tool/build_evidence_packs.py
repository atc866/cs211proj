#!/usr/bin/env python3
"""Build traceable Week 6 candidate evidence packs from the Week 5 SQLite index.

The pack stores clause IDs and exact occurrence snippets; full parsed source
clauses remain in week5_tool/output/lookup.sqlite and are not duplicated.
"""
import argparse
import csv
import json
import re
import sqlite3
from collections import deque
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DB = ROOT / "week5_tool" / "output" / "lookup.sqlite"
DEFAULT_NAS = ROOT / "parser_test" / "24501-j80.jsonl"

def display_path(path):
    try:
        return Path(path).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)

# Internal clause citations are resolved against the indexed TS 38.331 clauses.
CLAUSE_REF = re.compile(r"(?i)\b(?:clause|clauses)\s+((?:\d+(?:\.\d+)+(?:\s*(?:,|and|or|to|–|-)?\s*)?)+)")
CLAUSE_NUM = re.compile(r"\d+(?:\.\d+)+")
EXT_REF = re.compile(r"\[(\d{1,3})\]")

def refs_in(text):
    internal = set()
    for m in CLAUSE_REF.finditer(text):
        internal.update(CLAUSE_NUM.findall(m.group(1)))
    return sorted(internal), sorted(set(EXT_REF.findall(text)), key=int)

def occurrences(text, name):
    # ASN.1 identifiers here are treated as complete tokens, including hyphens.
    pat = re.compile(r"(?<![A-Za-z0-9_-])" + re.escape(name) + r"(?![A-Za-z0-9_-])")
    out = []
    for m in pat.finditer(text):
        out.append({"start": m.start(), "end": m.end(),
                    "context": text[max(0, m.start()-180):min(len(text), m.end()+260)]})
    return out

def build_match_index(clauses, candidates):
    """Scan each clause once for all field/structure names (Aho-Corasick)."""
    trie = [{"next": {}, "fail": 0, "out": []}]
    patterns = set()
    for c in candidates:
        patterns.add(c["field"])
        patterns.add(c["structure"])
    for pattern in patterns:
        if not pattern:
            continue
        state = 0
        for ch in pattern:
            state = trie[state]["next"].setdefault(ch, len(trie))
            if state == len(trie):
                trie.append({"next": {}, "fail": 0, "out": []})
        trie[state]["out"].append(pattern)
    queue = deque()
    for state in trie[0]["next"].values():
        queue.append(state)
    while queue:
        state = queue.popleft()
        for ch, nxt in trie[state]["next"].items():
            queue.append(nxt)
            fail = trie[state]["fail"]
            while fail and ch not in trie[fail]["next"]:
                fail = trie[fail]["fail"]
            trie[nxt]["fail"] = trie[fail]["next"].get(ch, 0)
            trie[nxt]["out"].extend(trie[trie[nxt]["fail"]]["out"])
    index = defaultdict(lambda: defaultdict(list))
    for num, row in clauses.items():
        text = row["text"]
        state = 0
        for i, ch in enumerate(text):
            while state and ch not in trie[state]["next"]:
                state = trie[state]["fail"]
            state = trie[state]["next"].get(ch, 0)
            for pattern in trie[state]["out"]:
                start = i - len(pattern) + 1
                end = i + 1
                if start < 0:
                    continue
                if start and (text[start-1].isalnum() or text[start-1] in "_-"):
                    continue
                if end < len(text) and (text[end].isalnum() or text[end] in "_-"):
                    continue
                bucket = index[pattern][num]
                if len(bucket) < 4:
                    bucket.append({"start": start, "end": end,
                        "context": text[max(0,start-180):min(len(text),end+260)]})
                else:
                    # Keep total occurrence count while bounding repeated snippet size.
                    if len(bucket) == 4:
                        bucket.append({"additional_occurrences": 0})
                    bucket[4]["additional_occurrences"] += 1
    return index

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", type=Path, default=DEFAULT_DB)
    ap.add_argument("--nas-clauses", type=Path, default=DEFAULT_NAS,
                    help="optional parsed TS 24.501 v19.8.0 JSONL snapshot")
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parent / "output")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(args.db)
    con.row_factory = sqlite3.Row
    clauses = {r["clause_num"]: {"clause_id": r["clause_id"], "text": r["text"]}
               for r in con.execute("SELECT clause_id,clause_num,text FROM clauses")}
    id_to_num = {v["clause_id"]: k for k,v in clauses.items()}
    parsed = {}
    incoming = defaultdict(set)
    unresolved_refs = Counter()
    for num, row in clauses.items():
        ints, ext = refs_in(row["text"])
        resolved = [x for x in ints if x in clauses]
        missing = [x for x in ints if x not in clauses]
        parsed[num] = {"internal": ints, "external": ext, "resolved": resolved, "missing": missing}
        for ref in resolved:
            incoming[ref].add(num)
        unresolved_refs.update(ext)
    ref_catalog = {}
    for line in clauses.get("2", {}).get("text", "").splitlines():
        m = re.match(r"\s*\[(\d+)\]\s*(.*)", line)
        if m:
            ref_catalog[m.group(1)] = m.group(2).strip()

    candidates = list(con.execute("SELECT candidate_id,structure,field,field_path,record_json FROM candidates ORDER BY candidate_id"))
    match_index = build_match_index(clauses, candidates)
    nas_clauses = {}
    if args.nas_clauses.exists():
        with args.nas_clauses.open(encoding="utf-8") as f:
            for line in f:
                row = json.loads(line)
                nas_clauses[row["clause_num"]] = {"clause_id": f"TS 24.501:{row['clause_num']}", "text": row.get("text", "")}
    nas_match_index = build_match_index(nas_clauses, candidates) if nas_clauses else {}
    packs_path = args.out / "evidence_packs.jsonl"
    summary_path = args.out / "candidate_evidence_summary.csv"
    stats = Counter()
    with packs_path.open("w", encoding="utf-8") as out, summary_path.open("w", encoding="utf-8", newline="") as summary_file:
        summary = csv.writer(summary_file, lineterminator="\n")
        summary.writerow(["candidate_id", "structure", "parameter", "lookup_status", "definition_clauses", "direct_usage_clauses", "incoming_reference_clauses", "external_reference_numbers", "ts_24_501_match_clauses", "unresolved_internal_clause_refs"])
        for cand in candidates:
            cid, structure, field, field_path = cand["candidate_id"], cand["structure"], cand["field"], cand["field_path"]
            source = json.loads(cand["record_json"])
            hit_rows = list(con.execute("SELECT clause_id,structural_match,record_json FROM hits WHERE candidate_id=? ORDER BY structural_match DESC,clause_id", (cid,)))
            declarations = sorted({id_to_num[h["clause_id"]] for h in hit_rows if h["structural_match"] and h["clause_id"] in id_to_num})
            mention_map = {}
            for num, occ in match_index[field].items():
                mention_map[num] = {"field_occurrences": occ,
                                    "structure_occurrences": match_index[structure].get(num, [])[:4]}
            direct = sorted(set(declarations) | set(mention_map))
            # For cross-reference following, only use clauses with field-name
            # mentions outside the structural definition locations. Section
            # 6.3.2 often contains the whole IE catalog and its references are
            # not field-specific evidence for every field in that catalog.
            usage_sources = sorted(set(mention_map) - set(declarations))
            refs = set(); external = set(); unresolved = set()
            for num in usage_sources:
                refs.update((num, target) for target in parsed[num]["resolved"])
                external.update((num, target) for target in parsed[num]["external"])
                unresolved.update(parsed[num]["missing"])
            # Include incoming references to direct evidence clauses and one-hop referenced clauses.
            incoming_nums = sorted({src for target in direct for src in incoming[target]} - set(direct))
            indirect_refs = sorted({x for source, target in refs for x in parsed[target]["resolved"]} - set(direct))
            cross_spec = {}
            if "23" in {target for _, target in external}:
                for num, occ in nas_match_index[field].items():
                    cross_spec[num] = {"field_occurrences": occ,
                                       "structure_occurrences": nas_match_index[structure].get(num, [])[:4]}
            pack = {
                "candidate_id": cid, "structure": structure, "field": field,
                "field_path": field_path, "datatype": source.get("datatype"),
                "specification": "TS 38.331", "version": "19.3.0",
                "definition_clause_nums": declarations,
                "direct_usage_clause_nums": sorted(mention_map),
                "direct_evidence_clause_nums": direct,
                "cross_reference_source_clause_nums": usage_sources,
                "mentions": mention_map,
                "outgoing_internal_references": [{"source_clause": source, "target_clause": target}
                                                  for source, target in sorted(refs)],
                "incoming_reference_clause_nums": incoming_nums,
                "one_hop_reference_clause_nums": indirect_refs,
                "external_references": [{"source_clause": source, "reference_number": target,
                                          "bibliography_entry": ref_catalog.get(target)}
                                         for source, target in sorted(external, key=lambda x:(x[0],int(x[1])))],
                "cross_spec_mentions": {"specification": "TS 24.501", "version": "19.8.0",
                                        "basis": "Exact field-name occurrence in supplied local snapshot; lexical match only.",
                                        "clauses": cross_spec},
                "unresolved_internal_clause_refs": sorted(unresolved),
                "lookup_status": source.get("status"),
                "limits": ["Clause presence does not establish field-specific meaning or project scope.",
                           "Cross-reference edges are followed from field-mention clauses outside matched structural definition clauses; definition clause citations remain available in the Week 5 lookup.",
                           "External reference numbers are not resolved to other specifications.",
                           "Review complete source clauses and applicability conditions in the Week 5 lookup."]
            }
            out.write(json.dumps(pack, ensure_ascii=False) + "\n")
            summary.writerow([cid, structure, field, source.get("status"), ";".join(declarations),
                              ";".join(sorted(mention_map)), ";".join(incoming_nums),
                              ";".join(sorted({target for _, target in external}, key=int)),
                              ";".join(sorted(cross_spec)),
                              ";".join(sorted(unresolved))])
            stats["candidates"] += 1
            stats["no_direct_evidence"] += not bool(direct)
            stats["with_incoming_refs"] += bool(incoming_nums)
            stats["with_external_refs"] += bool(external)
            stats["with_ts_24_501_matches"] += bool(cross_spec)
            stats["with_unresolved_internal_refs"] += bool(unresolved)
            stats["direct_usage_links"] += len(mention_map)
            stats["definition_links"] += len(declarations)
    report = {
        "specification": "TS 38.331", "version": "19.3.0",
        "source_database": display_path(args.db), "candidate_count": len(candidates),
        "clause_count": len(clauses), "cross_spec_snapshot": display_path(args.nas_clauses) if nas_clauses else None,
        "cross_spec_version": "19.8.0" if nas_clauses else None,
        "pack_file": display_path(packs_path), "summary_csv": display_path(summary_path),
        "reference_detection": {"internal": "Explicit 'clause(s) N.N[.N...]' citations resolved by exact clause number; source clause is retained; shorthand inherited subclause references are not inferred.",
                                "external": "Bracketed numbers are mapped to bibliography entries in TS 38.331 clause 2 when available. Exact field-name search is performed in the supplied TS 24.501 snapshot only when usage text cites [23]."},
        "counts": dict(stats),
        "external_reference_number_frequency": dict(unresolved_refs),
        "known_gaps": ["This is deterministic retrieval, not semantic classification.",
                       "Only TS 24.501 has a local cross-spec snapshot; exact matches are lexical and its v19.8.0 snapshot does not establish version-aligned meaning with TS 38.331 v19.3.0.",
                       "References expressed without an explicit clause number or bracket citation may be missed."]
    }
    (args.out / "build_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(json.dumps({"candidate_count": len(candidates), "clause_count": len(clauses), "counts": dict(stats), "output": str(args.out)}, indent=2))

if __name__ == "__main__":
    main()
