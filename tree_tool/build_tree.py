"""Build an offline evidence tree from the Week 6 SQLite database."""
import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3

from linked_search import build_graph


ROOT = Path(__file__).resolve().parent
DATABASE = ROOT.parent / "week6_tool_local" / "output" / "evidence.sqlite"
UNRESOLVED = "Unresolved declaration"
GROUPS = (
    "Field description and declaration",
    "Rules tied to this field",
    "Field usage",
    "Related source context",
    "Search leads",
)
ROLE_GROUPS = {
    "field description": 0,
    "declaration": 0,
    "conditional presence": 1,
    "field mention": 2,
    "qualified field mention": 2,

    "name-only lead": 4,
    "lookup lead": 4,
    "type lead": 4,
}
ROLE_ORDER = {
    "field description": 0,
    "declaration": 1,
    "field mention": 0,
    "qualified field mention": 1,

}


def evidence_order(item, passages, clauses, annotations):
    passage_id, annotation_id = item
    role, _ = annotations[annotation_id]
    clause_id, _, _, flags = passages[passage_id]
    procedure = clauses[clause_id]["number"].startswith("5.")
    return (
        ROLE_GROUPS.get(role, 3),
        ROLE_ORDER.get(role, 0),
        not procedure,
        not bool(flags),
    )


def build(db):
    clauses = {}
    for clause_id, raw in db.execute("SELECT clause_id, source FROM clauses ORDER BY rowid"):
        source = json.loads(raw)
        clauses[clause_id] = {
            "specification": source["specification"],
            "version": source["version"],
            "number": source["clause_num"],
            "title": source["clause_title"],
            "text": source["text"],
            "status": source.get("status"),
            "source_blocks": source.get("source_blocks", []),
        }
    passages = {
        passage_id: [clause_id, start, end, json.loads(flags)]
        for passage_id, clause_id, start, end, flags in db.execute(
            "SELECT id, clause_id, start_line, end_line, flags FROM passages ORDER BY id"
        )
    }
    targets = {
        key: json.loads(target)
        for key, target in db.execute("SELECT id, target FROM reference_targets ORDER BY id")
    }
    candidates = {}
    for key, raw, issues, coverage in db.execute(
        "SELECT candidate_id, candidate, issues, coverage FROM packs "
        "ORDER BY structure COLLATE NOCASE, field_path COLLATE NOCASE, candidate_id"
    ):
        source = json.loads(raw)
        candidates[key] = {
            "structure": source["structure"], "path": source["field_path"],
            "inventory_field_path": source.get("inventory_field_path", source["field_path"]),
            "resolved_field_path": source.get("resolved_field_path"),
            "declaration_match": source.get("declaration_match"),
            "unresolved_declaration_reason": source.get("unresolved_declaration_reason"),
            "datatype": source["datatype"], "issues": json.loads(issues),
            "coverage": json.loads(coverage), "evidence": [], "references": [],
        }

    annotations = {
        key: [role, basis]
        for key, role, basis in db.execute("SELECT id, role, basis FROM annotations ORDER BY id")
    }
    for key, passage, annotation in db.execute(
        "SELECT candidate_id, passage_id, annotation_id FROM pack_passages "
        "ORDER BY candidate_id, position"
    ):
        candidates[key]["evidence"].append([passage, annotation])

    for key, passage, target, direction in db.execute(
        "SELECT candidate_id, passage_id, reference_id, direction FROM pack_references "
        "ORDER BY candidate_id, position"
    ):
        candidates[key]["references"].append([passage, target, direction])

    # One candidate record can appear in several declaration clauses.
    by_clause = {clause_id: {} for clause_id in clauses}
    by_clause[UNRESOLVED] = {}
    for key, record in candidates.items():
        record["evidence"].sort(key=lambda item: evidence_order(item, passages, clauses, annotations))
        record["declarations"] = list(dict.fromkeys(
            passages[passage][0] for passage, annotation in record["evidence"]
            if annotations[annotation][0] == "declaration"
        ))
        for clause_id in record["declarations"] or [UNRESOLVED]:
            path = [record["structure"], *record["path"].split(".")]
            branch = by_clause[clause_id]
            for part in path:
                node = branch.setdefault(part, {"fields": [], "children": {}})
                branch = node["children"]
            node["fields"].append(key)

    tree = {}
    for clause_id, branch in by_clause.items():
        if not branch:
            continue
        if clause_id == UNRESOLVED:
            spec = UNRESOLVED
        else:
            clause = clauses[clause_id]
            spec = f"{clause['specification']} v{clause['version']}"
        tree.setdefault(spec, {})[clause_id] = branch

    report = json.loads(db.execute("SELECT report FROM metadata").fetchone()[0])
    if len(candidates) != report["pack_count"]:
        raise ValueError("Candidate count disagrees with the Week 6 report")

    return {
        "groups": GROUPS, "role_groups": ROLE_GROUPS, "unresolved": UNRESOLVED,
        "tree": tree, "candidates": candidates, "clauses": clauses,
        "passages": passages, "annotations": annotations, "reference_targets": targets,
        "graph": build_graph(clauses, candidates, passages, annotations),
        "clause_sha256": report.get("clause_sha256"),
    }


def write_outputs(data, output):
    output.mkdir(parents=True, exist_ok=True)
    content = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    template = (ROOT / "tree_template.html").read_text(encoding="utf-8")
    template = template.replace("LINKED_VIEW_PLACEHOLDER", (ROOT / "linked_view.js").read_text(encoding="utf-8"))
    # Keep source text inside the JSON element even if it contains HTML syntax.
    html = template.replace("TREE_DATA_PLACEHOLDER", content.replace("<", r"\u003c"))
    (output / "tree.json").write_text(content + "\n", encoding="utf-8")
    (output / "tree.html").write_text(html, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, default=DATABASE)
    parser.add_argument("--output", type=Path, default=ROOT)
    args = parser.parse_args()

    with closing(sqlite3.connect(args.database.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        data = build(db)
    write_outputs(data, args.output)
    print(f"Built {len(data['candidates']):,} candidates in {args.output.resolve()}")


if __name__ == "__main__":
    main()
