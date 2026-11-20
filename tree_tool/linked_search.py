"""Index source-backed ASN.1 relationships and passages for field search."""
from collections import defaultdict
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "week6_tool_local"))
from source_index import COND, IDENT, TOKEN, SourceIndex, Span, base, flags


FIELD_REF = re.compile(rf"\b({IDENT})\s+field\b|\bfield\s+({IDENT})\b")


def build_graph(clauses, candidates, passages, annotations):
    source = SourceIndex({key: {
        **c, "clause_num": c["number"], "clause_title": c["title"],
    } for key, c in clauses.items()}, next(iter(clauses.values()))["specification"])
    forward, _ = source.structural_links()
    by_span = {Span(*value[:3]): key for key, value in passages.items()}

    def passage_id(span):
        if span not in by_span:
            key = len(passages)
            by_span[span] = key
            passages[key] = [span.clause, span.start, span.end, flags(source.quote(span))]
        return by_span[span]

    # A parser declaration is qualified by its source occurrence and path.
    # Candidate IDs carry the pack but can have more than one declaration.
    membership = defaultdict(list)
    roots = {key: [] for key in candidates}
    for key, candidate in candidates.items():
        for passage, annotation in candidate["evidence"]:
            if annotations[annotation][0] == "declaration":
                clause, line, _, _ = passages[passage]
                membership[clause, line, candidate["structure"], candidate["path"]].append(key)

    nodes, field_nodes, definition_nodes = {}, {}, {}
    fields_by_type = {}
    for (spec, _), definitions in source.definitions.items():
        for decl in definitions:
            definition = f"type:{decl.span.clause}:{decl.span.start}"
            definition_nodes[decl.span] = definition
            nodes[definition] = node("type", decl.name, passage_id(decl.span))
            fields = {}
            fields_by_type[decl.span] = fields
            for field in decl.fields:
                path = field["field_path"]
                span = Span(decl.span.clause, field["line"], field["end_line"])
                key = f"field:{span.clause}:{span.start}:{decl.name}:{path}"
                pack_ids = membership[span.clause, span.start, decl.name, path]
                nodes[key] = node("field", f"{decl.name} / {path}", passage_id(span), pack_ids)
                for pack_id in pack_ids:
                    roots[pack_id].append(key)
                fields[path] = key
                field_nodes[decl.span, path] = key
            for path, key in fields.items():
                parent = fields.get(path.rpartition(".")[0], definition)
                add_edge(nodes[parent], "contains", path.rsplit(".", 1)[-1],
                         nodes[key]["declaration"], [key])

    for owner, links in forward.items():
        for name, span, path, kind, targets in links:
            origin = field_nodes.get((owner, path)) if kind == "field type" else definition_nodes[owner]
            if origin is not None:
                add_edge(nodes[origin], "declared type" if kind == "field type" else kind,
                         name, passage_id(span), [definition_nodes[t.span] for t in targets])

    global_names = {}
    for (spec, name), hits in source.field_hits.items():
        global_names[spec, name] = {field_nodes[d.span, f["field_path"]] for d, f in hits}

    for (spec, _), definitions in source.definitions.items():
        for decl in definitions:
            fields = fields_by_type[decl.span]
            if not fields:
                continue
            names = defaultdict(list)
            owned_text = defaultdict(list)
            for field in decl.fields:
                path = field["field_path"]
                names[field["field"]].append(path)
                key = fields[path]
                graph_node = nodes[key]
                field_span = Span(decl.span.clause, field["line"], field["end_line"])
                add_text(graph_node, "Declaration", "ASN.1 field declaration", field_span, "On this field",
                         source, passage_id)
                descriptions = source.descriptions.get((decl.span.clause, field["line"], decl.name, path), ())
                for span in descriptions:
                    add_text(graph_node, "Definition", "Scoped field description", span, "On this field",
                             source, passage_id)
                conditions = [span for label in COND.findall(field["declaration"])
                              for span in source.conditions.get((decl.span.clause, decl.entry, label), ())]
                for span in conditions:
                    add_text(graph_node, "Applicability", "Condition named in the declaration", span,
                             "On this field", source, passage_id)
                for span in [*descriptions, *conditions]:
                    owned_text[span].append(path)

            # Limit nearby matching to text in the same IE entry or attached to its fields.
            intro = (span for span in source.entry_intro.get((spec, decl.entry), ())
                     if span.clause == decl.span.clause)
            for span in intro:
                owned_text.setdefault(span, [])
            for span, paths in owned_text.items():
                words = set(TOKEN.findall(source.quote(span)))
                for name in sorted(words.intersection(names)):
                    if len(names[name]) != 1:
                        continue
                    related = names[name][0]
                    same_level = [path for path in paths if path != related
                                  and path.rpartition(".")[0] == related.rpartition(".")[0]]
                    if related not in paths and (not paths or same_level):
                        add_text(nodes[fields[related]], "Nearby rule", "Names the field within its IE",
                                 span, "Around this field", source, passage_id)
                        for path in same_level:
                            add_edge(nodes[fields[path]], "shared text", related, passage_id(span), [fields[related]])
                            add_edge(nodes[fields[related]], "shared text", path, passage_id(span), [fields[path]])

            for field in decl.fields:
                path, name = field["field_path"], field["field"]
                key = fields[path]
                graph_node = nodes[key]
                # Search the full extracted procedure index beyond the pack's retrieval cap.
                for span in dict.fromkeys(source.prose.get((spec, name), ())):
                    if not clauses[span.clause]["number"].startswith("5."):
                        continue
                    text = source.quote(span)
                    if text.strip() == name or text.startswith(("NOTE", "Editor")):
                        continue
                    context = (*source.steps.get(span, ()), span)
                    tokens = set(TOKEN.findall(" ".join(source.quote(s) for s in context)))
                    if decl.name in tokens and len(names[name]) == 1:
                        add_text(graph_node, "Usage",
                                 "Field name and containing ASN.1 type occur in the procedure context",
                                 span, "Procedure search", source, passage_id)
                    elif global_names[spec, name] == {key} and len(name) >= 5:
                        add_text(graph_node, "Lead", "Exact name in procedure; verify its containing type",
                                 span, "Procedure search", source, passage_id)

                link_explicit_references(key, graph_node, decl, name, spec, source, global_names,
                                         definition_nodes, nodes, passage_id, passages)

    return {"nodes": nodes, "roots": roots}


def node(kind, label, declaration, candidates=()):
    return {"kind": kind, "label": label, "declaration": declaration,
            "candidates": list(candidates), "edges": [], "text": []}


def add_edge(origin, relation, label, citation, targets):
    edge = {"relation": relation, "label": label, "citation": citation,
            "target": targets[0] if len(targets) == 1 else None,
            "alternatives": targets if len(targets) > 1 else []}
    if edge not in origin["edges"]:
        origin["edges"].append(edge)


def add_text(origin, kind, basis, span, zone, source, passage_id):
    parents = source.steps.get(span, ())
    item = [passage_id(span), kind, basis, zone, [passage_id(parent) for parent in parents]]
    if item not in origin["text"]:
        origin["text"].append(item)


def link_explicit_references(origin_id, origin, owner, field_name, spec, source, field_names, definitions, nodes,
                             passage_id, passages):
    for passage, kind, _, zone, _ in list(origin["text"]):
        if kind in {"Declaration", "Lead"}:
            continue
        span = Span(*passages[passage][:3])
        for line_span, link in source.references_in(span):
            if link.kind != "clause":
                continue
            targets = []
            for clause in link.locations:
                key = f"clause:{clause}:{origin_id}"
                if key not in nodes:
                    target = cited_clause_node(clause, owner, field_name, origin_id, source, field_names,
                                               passage_id)
                    if target is None:
                        continue
                    nodes[key] = target
                targets.append(key)
            add_edge(origin, "cited clause", link.target + " (" + link.status + ")",
                     passage_id(line_span), targets if link.status == "resolved" or len(targets) > 1 else [])

        for link, targets in source.named_references_in(span):
            targets = [t for t in targets if t.span != owner.span]
            if targets or link.status != "resolved":
                add_edge(origin, "explicit IE reference", link.target, passage,
                         [definitions[t.span] for t in targets])

        # Field references require an explicit field label and a resolved clause,
        # or a unique field within the current ASN.1 declaration.
        for line in range(span.start, span.end + 1):
            line_span = Span(span.clause, line, line)
            text = source.quote(line_span)
            targets_by_clause = {location for link in source.links.get(line_span, ())
                                 if link.kind == "clause" and link.status == "resolved"
                                 for location in link.locations}
            for match in FIELD_REF.finditer(text):
                name = match[1] or match[2]
                matches = field_names.get((spec, name), ())
                matches = [key for key in matches if (
                    passages[nodes[key]["declaration"]][0] in targets_by_clause
                    if targets_by_clause else
                    zone != "Procedure search" and nodes[key]["label"].startswith(owner.name + " / ")
                    and passages[nodes[key]["declaration"]][0] == owner.span.clause
                )]
                if matches and any(nodes[key] is not origin for key in matches):
                    add_edge(origin, "explicit field reference", name, passage_id(line_span), sorted(matches))



def cited_clause_node(clause, owner, field_name, origin_id, source, field_names, passage_id):
    if not source.lines[clause][0] and len(source.lines[clause]) == 1:
        return None
    record = source.clauses[clause]
    spec = record["specification"]
    citation = passage_id(Span(clause, 1, 1))
    target = node("clause", f"{spec} {record['clause_num']}", citation)
    for span in dict.fromkeys(source.prose.get((spec, field_name), ())):
        if span.clause != clause:
            continue
        text = source.quote(span)
        if text.strip() == field_name or text.startswith(("NOTE", "Editor")):
            continue
        context = (*source.steps.get(span, ()), span)
        tokens = set(TOKEN.findall(" ".join(source.quote(s) for s in context)))
        if owner.name in tokens and field_names.get((spec, field_name)) == {origin_id}:
            add_text(target, "Usage", "Field and containing type named in the cited clause",
                     span, "Cited clause", source, passage_id)
        else:
            add_text(target, "Lead", "Field name in a cited clause; verify its scope",
                     span, "Cited clause", source, passage_id)
    return target