"""Export source-backed field evidence from the existing tree and Week 6 packs."""
from __future__ import annotations

import argparse
import base64
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import cache
import gzip
import heapq
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
# The local Week 6 evidence index may live beside the upstream Week 6 tools.
for folder in ("week6_tool", "week6_tool_local"):
    index_folder = ROOT.parent / folder
    if (index_folder / "source_index.py").is_file():
        sys.path.insert(0, str(index_folder))
        break
from source_index import ENTRY, SourceIndex, Span
from procedure_branches import ProcedureBranches, ancestors, name_key
from procedure_evidence import (CITATION_ORIGIN, MATCH_NAME, MATCH_ROLES, ProcedureMatch,
                                branch_rows, is_procedure, numbered_branches, pack_procedures)
from evidence_provenance import CitationOrigins, hop, proof
from measurement_events import MeasurementEvents
from shared_week6 import SharedWeek6, incompatible_event, occurrences, qualifier_paths, surrounding_block


RANK = (
    "field declaration", "direct field description", "field applicability",
    "nearby field rule", "direct procedure use", "field mention",
    "enclosing structure purpose", "declared type", "declared type description",
    "member description", "linked description",
    "linked rule", "linked procedure use", "linked declaration",
    "related context", "search lead",
)
RANK_ORDER = {role: rank for rank, role in enumerate(RANK)}
REQUIRED = {"field declaration", "direct field description", "field applicability",
            "enclosing structure purpose"}
CHUNK_SIZE = 32
EXCERPT_CHARS = 1800
REFERENCED_CLAUSE_CHARS = 10000
PROCEDURE_BRANCH_LIMIT = 12
MAX_CITATION_PATHS = 4


@dataclass(frozen=True)
class Hit:
    span: Span
    role: str
    subject: str
    basis: str
    origin: str = ""
    route: tuple = ()
    depth: int = 0
    context: tuple = ()


class Exporter:
    def __init__(self, tree, shared_week6_path=None):
        self.tree = tree
        self.nodes = tree["graph"]["nodes"]
        self.roots = tree["graph"]["roots"]
        self.clauses = tree["clauses"]
        self.passages = tree["passages"]
        self.annotations = tree["annotations"]
        self.parents = {}
        self.text_owners = defaultdict(set)
        self.prose_owners = defaultdict(set)
        for key, node in self.nodes.items():
            for passage, kind, _, _, _ in node["text"]:
                if kind in {"Definition", "Applicability"}:
                    span = self.span(passage)
                    self.text_owners[span].add(node["label"])
                    for line in range(span.start, span.end + 1):
                        self.prose_owners[span.clause, line].add(node["label"])
            for edge in node["edges"]:
                if edge["relation"] == "contains" and edge["target"]:
                    self.parents[edge["target"]] = (key, edge["citation"])
        clauses = {key: {**clause, "clause_num": clause["number"],
                         "clause_title": clause["title"]} for key, clause in self.clauses.items()}
        self.source = SourceIndex(clauses, next(iter(clauses.values()))["specification"])
        self.definitions = {decl.span: decl for declarations in self.source.definitions.values()
                            for decl in declarations}
        self.procedures = ProcedureBranches(self.nodes, self.parents, self.source, self.span)
        self.measurement_events = MeasurementEvents(self.nodes, self.parents, self.source, self.span)
        self.shared_week6 = SharedWeek6(shared_week6_path, self.clauses, tree.get('clause_sha256'))
        self.related_field_nodes = defaultdict(list)
        self.description_rows = {(clause, row['start_line'], row['end_line']): row
                                 for clause, record in self.clauses.items()
                                 for row in record.get('source_blocks', ())
                                 if row['kind'] == 'table_row' and row.get('label')}
        self.field_nodes = defaultdict(list)
        for key, node in self.nodes.items():
            if node["kind"] == "field":
                spec = self.clauses[self.span(node["declaration"]).clause]["specification"]
                name = node["label"].rsplit(" / ", 1)[-1].rsplit(".", 1)[-1]
                self.field_nodes[spec, name].append(key)
                self.related_field_nodes[spec, name_key(name)].append(key)

    def span(self, passage):
        return Span(*self.passages[str(passage)][:3])

    @cache
    def excerpt(self, span, max_chars=EXCERPT_CHARS):
        clause = self.clauses[span.clause]
        lines = self.source.lines[span.clause]
        if not 1 <= span.start <= span.end <= len(lines):
            raise ValueError(f"Invalid source range: {span}")
        text = self.source.quote(span)
        return {
            "specification": clause["specification"], "version": clause["version"],
            "clause": clause["number"], "clause_id": span.clause, "title": clause["title"],
            "start_line": span.start, "end_line": span.end,
            "text": text[:max_chars], "text_truncated": len(text) > max_chars,
        }

    @cache
    def entry_intro(self, key, include_outer):
        node = self.nodes[key]
        span = self.span(node["declaration"])
        clause = self.clauses[span.clause]
        label = node["label"]
        declaration = self.definitions.get(span)
        lines = self.source.lines[span.clause]
        entry = declaration.entry if declaration else None
        if not entry or (entry != label and not include_outer):
            return None
        headings = (index for index in range(span.start - 2, -1, -1)
                    if (heading := ENTRY.fullmatch(lines[index])) and heading[1] == entry)
        heading_line = next(headings, -1) + 1
        intros = self.source.entry_intro.get((clause["specification"], entry), ())
        preceding = [intro for intro in intros
                     if intro.clause == span.clause and heading_line < intro.start < span.start]
        if not preceding:
            return None
        last = preceding[-1]
        first = last
        for intro in reversed(preceding[:-1]):
            if intro.end + 1 != first.start:
                break
            first = intro
        # Retain adjoining prose while stopping at the ASN.1 block.
        end = last.end
        while end < span.start - 1 and lines[end] and not lines[end].startswith(("--", "–", "—", "-")):
            end += 1
        return entry, Span(span.clause, first.start, end)

    def enclosing_context(self, root):
        key = root
        route = []
        while key in self.parents:
            parent, citation = self.parents[key]
            route.append(("enclosing structure", parent, citation))
            if self.nodes[parent]["kind"] == "type":
                intro = self.entry_intro(parent, include_outer=True)
                if intro:
                    subject, span = intro
                    return Hit(span, "enclosing structure purpose", subject,
                               "Introduction to the enclosing spec entry",
                               root, tuple(route))
            else:
                for passage, kind, basis, _, _ in self.nodes[parent]["text"]:
                    if kind == "Definition":
                        return Hit(self.span(passage), "enclosing structure purpose",
                                   self.nodes[parent]["label"], basis, root, tuple(route))
            key = parent
        return None

    def neighborhood(self, roots, depth_limit, node_limit):
        # Match the viewer's cost model. Prefer fewer links for equal field depth.
        pending = [(0, 0, index, root, root, ()) for index, root in enumerate(roots)]
        best = {root: (0, 0) for root in roots}
        heapq.heapify(pending)
        sequence = len(roots)
        reached = {}
        beyond = {}
        ambiguous = []
        unresolved = []
        clipped_nodes = False
        while pending:
            depth, length, _, key, origin, route = heapq.heappop(pending)
            if key in reached or (depth, length) != best[key]:
                continue
            if len(reached) >= node_limit:
                clipped_nodes = True
                break
            reached[key] = (depth, origin, route)
            for edge in self.nodes[key]["edges"]:
                target = edge["target"]
                if not target:
                    issue = (key, edge, origin, route)
                    if edge["alternatives"]:
                        ambiguous.append(issue)
                    else:
                        unresolved.append(issue)
                    continue
                step = int(self.nodes[target]["kind"] != "type"
                           or edge["relation"] == "explicit IE reference")
                cost = (depth + step, length + 1)
                if target in best and cost >= best[target]:
                    continue
                if cost[0] > depth_limit:
                    beyond[target] = cost
                    continue
                best[target] = cost
                sequence += 1
                next_route = (*route, (edge["relation"], target, edge["citation"]))
                heapq.heappush(pending, (*cost, sequence, target, origin, next_route))
        return reached, ambiguous, unresolved, bool(beyond.keys() - best.keys()), clipped_nodes

    def graph_hits(self, reached):
        for key, (depth, origin, route) in reached.items():
            node = self.nodes[key]
            subject = node["label"]
            if node["kind"] == "type":
                is_declared = len(route) == 1 and route[-1][0] == "declared type"
                role = "declared type" if is_declared else "linked declaration"
                yield Hit(self.span(node["declaration"]), role, subject,
                          "ASN.1 type declaration", origin, route, depth)
                intro = self.entry_intro(key, include_outer=False)
                if intro:
                    name, span = intro
                    yield Hit(span, "declared type description" if is_declared else "linked description",
                              name, "Introduction to the named type", origin, route, depth)
            if node["kind"] == "field":
                declaration = self.span(node["declaration"])
                structure, path = subject.split(" / ", 1)
                stored = {self.span(passage) for passage, kind, *_ in node["text"]
                          if kind == "Definition"}
                member_route = all(step[0] in {"contains", "declared type"} for step in route)
                description_role = ("direct field description" if not route else
                                    "member description" if member_route else "linked description")
                for span in self.source.descriptions.get(
                    (declaration.clause, declaration.start, structure, path), ()
                ):
                    if span not in stored:
                        yield Hit(span, description_role, subject, "Scoped field description",
                                  origin, route, depth)
            for passage, kind, basis, _, context in node["text"]:
                if kind == "Lead":
                    role = "search lead"
                elif not route:
                    role = {"Definition": "direct field description",
                            "Applicability": "field applicability", "Usage": "direct procedure use",
                            "Nearby rule": "nearby field rule", "Declaration": "field declaration"}[kind]
                elif kind == "Definition" and all(step[0] in {"contains", "declared type"} for step in route):
                    role = "member description"
                else:
                    role = {"Definition": "linked description", "Applicability": "linked rule",
                            "Usage": "linked procedure use", "Nearby rule": "linked rule",
                            "Declaration": "linked declaration"}[kind]
                yield Hit(self.span(passage), role, subject, basis, origin, route, depth,
                          tuple(self.span(p) for p in context))

    def pack_hits(self, pack, subject, roots, omitted, graph_spans):
        for passage, annotation in pack["evidence"]:
            role, basis = self.annotations[str(annotation)]
            span = self.span(passage)
            if role == "enclosing procedure step" or (role in MATCH_ROLES and is_procedure(self.source, span)):
                continue
            if role in {"referenced clause context", "referenced IE declaration"}:
                continue  # Reconstructed from verified citing passages after the direct evidence.
            if span in graph_spans:
                continue
            name = MATCH_NAME.search(basis)
            if roots and name and role in {"field mention", "qualified field mention"}:
                label = "field mention" if role == "field mention" else "search lead"
                for root in roots:
                    yield Hit(span, label, subject, basis, root)
            else:
                omitted[role] += 1

    def graph_procedure(self, hit):
        roles = {"direct procedure use": "selected_field", "linked procedure use": "linked_field",
                 "search lead": "possible"}
        kind = roles.get(hit.role)
        if not kind or not is_procedure(self.source, hit.span):
            return None
        # A cited clause is a location. The field earlier in the route is the match subject.
        field_nodes = [node for _, node, _ in hit.route if self.nodes[node]["kind"] == "field"]
        key = field_nodes[-1] if field_nodes else hit.origin
        subject = self.nodes[key]["label"]
        if (kind == "linked_field" and key == hit.origin
                and all(self.nodes[node]["kind"] == "clause" for _, node, _ in hit.route)):
            kind = "selected_field"
        route = tuple((relation, self.nodes[node]["label"], None, self.span(citation))
                      for relation, node, citation in hit.route)
        return ProcedureMatch(hit.span, subject, kind, hit.basis, "tree", hit.context, route,
                              origin=hit.origin)

    def serialize_steps(self, rows, cite):
        steps = []
        for span, role, otherwise_of in rows:
            source = cite(span, max(EXCERPT_CHARS, len(self.source.quote(span))))
            item = {"role": role, "source": source}
            if otherwise_of:
                item["otherwise_of"] = cite(otherwise_of, max(
                    EXCERPT_CHARS, len(self.source.quote(otherwise_of))))
            steps.append(item)
        return steps

    def describe_procedure(self, match, cite, in_week6, rows, path, alternatives):
        steps = self.serialize_steps(rows, cite)
        step = self.procedures.steps.get((match.span.clause, match.span.start))
        if not step:
            status = "source_excerpt"
        elif step.is_condition and not any(role == "action" for _, role, _ in rows):
            status = "condition_without_indexed_action"
        else:
            status = "numbered_branch"
        relation = {
            "selected_field": "The procedure matched the selected field.",
            "linked_field": "The procedure matched a field reached through the cited declaration path.",
            "enclosing_structure": "The procedure matched an enclosing structure.",
            "possible": "The name match leaves the field identity uncertain.",
        }.get(match.kind)
        why = f"{relation} {match.basis}" if relation else match.basis
        return {
            **proof(match.kind, match.subject, why, path, alternatives),
            "branch_status": status, "matched_subject": match.subject,
            "provenance": match.provenance, "in_week6": in_week6(match.span),
            "matched_step": cite(match.span), "steps": steps, "references": [],
        }

    def measurement_event_rules(self, roots, cite):
        for root in roots:
            subject = self.nodes[root]["label"]
            declaration = cite(self.span(self.nodes[root]["declaration"]))
            for clause, line, routes in self.measurement_events.rule_matches(root):
                meta = self.clauses[clause]
                match = Span(clause, line, line)
                matched_source = cite(match)
                paths = [[hop("selected declaration", subject, declaration),
                          *(hop(relation, owner, cite(span)) for relation, owner, span in route),
                          hop("event rule names this parameter in the configuration", configuration,
                              matched_source)]
                         for configuration, route in routes]
                rows = []
                for number in range(1, len(self.source.lines[clause]) + 1):
                    role = "matched step" if number == line else "event rule"
                    rows.append((Span(clause, number, number), role, None))
                configuration = routes[0][0].rsplit(" / ", 1)[-1].rsplit(".", 1)[-1]
                why = (f"{meta['title']} defines this parameter in {configuration}. "
                       "The cited declarations connect that configuration to the selected event field. "
                       "The event rule includes the numbered instructions, equations, and variable definitions.")
                missing = [block["label"] for block in meta.get("source_blocks", ())
                           if block["kind"] == "unrecovered_equation"]
                yield {
                    **proof("selected_field", subject, why, paths[0], paths[1:]),
                    "unrecovered_equations": missing,
                    "display_title": meta["title"], "branch_status": "measurement_event_rule",
                    "matched_subject": subject, "matched_step": matched_source,
                    "starting_declaration": declaration, "provenance": "tree",
                    "steps": self.serialize_steps(rows, cite), "references": [],
                }

    def procedure_branches(self, roots, cite, limit):
        branches = []
        omitted = 0
        for root, matched, conditions, actions in self.procedures.branches(roots):
            if len(branches) >= limit:
                omitted += 1
                continue
            steps = self.serialize_steps(branch_rows(conditions, actions, matched.span), cite)
            references = []
            seen = set()
            for action in actions:
                for location, link in self.source.references_in(action.span):
                    key = location, link
                    if link.kind != "clause" or key in seen:
                        continue
                    seen.add(key)
                    target = None
                    if link.status == "resolved" and len(link.locations) == 1:
                        clause = link.locations[0]
                        span = Span(clause, 1, len(self.source.lines[clause]))
                        target = cite(span, REFERENCED_CLAUSE_CHARS)
                    references.append({"specification": link.spec, "clause": link.target,
                                       "status": link.status, "call_site": cite(location),
                                       "source": target})
            subject = self.nodes[root]["label"]
            declaration = cite(self.span(self.nodes[root]["declaration"]))
            path = [hop("selected declaration", subject, declaration),
                    hop("procedure explicitly names the selected field", subject, cite(matched.span))]
            why = "The procedure names this field and the surrounding conditions identify its declaration."
            for reference in references:
                label = f'{reference["specification"]} clause {reference["clause"]}'
                reference.update(proof(
                    "followed_citation", label, "An action in this field-specific branch cites this clause.",
                    [*path, hop("action cites clause", label, reference["call_site"]),
                     *([hop("referenced clause", label, reference["source"])] if reference["source"] else [])]))
            branches.append({
                **proof("selected_field", subject, why, path), "matched_subject": subject,
                "branch_status": "numbered_branch",
                "provenance": "tree", "starting_declaration": declaration,
                "matched_step": cite(matched.span), "matched_condition": cite(matched.span),
                "steps": steps, "references": references,
            })
        return branches, omitted

    def followed_references(self, pack, items, sources, cite, ref_limit, branch_limit, omitted):
        references = []
        locations = defaultdict(set)
        outgoing = defaultdict(list)
        named = defaultdict(list)
        for passage, target, direction in pack["references"]:
            origin = self.span(passage)
            reference = self.tree["reference_targets"][str(target)]
            references.append((origin, reference, direction))
            locations[origin.clause].add(origin.start)
            if direction != "outgoing":
                continue
            if reference["status"] == "resolved":
                for destination in reference["locations"]:
                    outgoing[origin.clause, origin.start, destination].append(reference)
                    if reference["kind"] == "named IE":
                        named[destination, reference["target"]].append((origin.clause, origin.start))
        origins = CitationOrigins(items, sources, locations)
        followed = []
        seen = set()
        branch_omissions = 0
        represented = set()
        for passage, annotation in pack["evidence"]:
            role, basis = self.annotations[str(annotation)]
            if role not in {"referenced clause context", "referenced IE declaration"}:
                continue
            span = self.span(passage)
            if role == "referenced clause context":
                origin = CITATION_ORIGIN.fullmatch(basis)
                keys = [(origin[1], int(origin[2]))] if origin else []
            else:
                keys = named[span.clause, basis]
            options = [(path, parent, clause, line) for clause, line in keys
                       if (clause, line, span.clause) in outgoing
                       for path, parent in origins.paths(clause, line)]
            if not options:
                omitted[role] += 1
                continue
            description = self.clauses[span.clause]
            label = (basis if role == "referenced IE declaration" else
                     f'{description["number"]} {description["title"]}')
            target_text = self.source.quote(span).casefold()

            def anchor_rank(option):
                path, parent, _, _ = option
                name = parent["subject"].rsplit(" / ", 1)[-1].rsplit(".", 1)[-1].casefold()
                return (name not in target_text, parent["scope"] != "selected_field", len(path))

            options.sort(key=anchor_rank)
            citations = []
            for parent_path, parent, clause, line in options:
                call_site = cite(Span(clause, line, line))
                path = [*parent_path, hop("citing line", label, call_site),
                        hop("cited passage", label, cite(span))]
                if all(path != existing[0] for existing in citations):
                    citations.append((path, parent, call_site))
                if len(citations) == MAX_CITATION_PATHS:
                    break
            path, parent, call_site = citations[0]
            via = parent["subject"]
            why = f"A passage connected through {via} cites this destination. The destination describes its own subject."
            match = ProcedureMatch(span, label, "followed_citation", why, "week6")
            for index, rows in enumerate(numbered_branches(self.procedures.steps, match)):
                if index >= branch_limit:
                    branch_omissions += 1
                    continue
                key = call_site, tuple(row[0] for row in rows)
                if key in seen:
                    continue
                seen.add(key)
                item = self.describe_procedure(match, cite, lambda _: True, rows, path,
                                               [other for other, _, _ in citations[1:]])
                item["citing_line"] = call_site
                item["citing_subject"] = via
                if parent.get("steps"):
                    item["citing_steps"] = parent["steps"]
                followed.append(item)
            represented.add((options[0][2], options[0][3], span.clause))

        retained = []
        excluded_by_limit = 0
        for span, reference, direction in references:
            options = list(origins.paths(span.clause, span.start))
            if not options:
                reason = ("incoming reference without a passage-level connection" if direction == "incoming"
                          else "reference without a citing evidence path")
                omitted[reason] += 1
                continue
            if reference["locations"] and any((span.clause, span.start, loc) in represented
                                               for loc in reference["locations"]):
                continue
            if len(retained) >= ref_limit:
                excluded_by_limit += 1
                continue
            label = f'{reference["specification"]} · {reference["target"]}'
            call_site = cite(span)
            paths = [[*path, hop("citing line", label, call_site)]
                     for path, _ in options[:MAX_CITATION_PATHS]]
            retained.append({
                **reference, **proof("citation", label,
                                     "A passage connected to the selected field contains this citation.",
                                     paths[0], paths[1:]),
                "direction": direction, "source": call_site,
                "locations": [{key: self.clauses[loc][key]
                               for key in ("specification", "version", "number", "title")}
                              for loc in reference["locations"] if loc in self.clauses],
            })
        return followed, retained, excluded_by_limit, branch_omissions

    def shared_passages(self, candidate, pack, roots, prior, sources, cite, limit):
        row, status = self.shared_week6.joined(candidate, pack)
        stats = {"input_format": self.shared_week6.format, "status": status}
        if not row:
            return [], [], stats, None
        counts = Counter(usage_clauses=len(row["clause_numbers"]),
                         incoming_references=row["incoming_count"], external_references=row["external_count"])
        field = row["field"]
        peers = self.field_nodes[row["specification"], field]
        declaration_lines = {(span.clause, line) for node in peers
                             for span in (self.span(self.nodes[node]["declaration"]),)
                             for line in range(span.start, span.end + 1)}
        covered = defaultdict(list)
        for item in prior:
            if item["scope"] != "selected_field":
                continue
            position = sources[item.get("matched_step", item.get("source"))]
            for number in range(position["start_line"], position["end_line"] + 1):
                covered[position["clause_id"], number].append(item)
        items, leads = [], []
        for number in row["clause_numbers"]:
            clause = self.shared_week6.resolve(row, number)
            if not clause:
                counts["unavailable_clauses"] += 1
                continue
            meta = self.clauses[clause]
            if incompatible_event(pack["path"], meta["title"]):
                counts["different_event_clauses"] += 1
                continue
            lines = self.source.lines[clause]
            for line in occurrences(meta["text"], field, row["offsets"].get(number, ())):
                if (clause, line) in declaration_lines:
                    continue
                anchor = Span(clause, line, line)
                if covered[clause, line]:
                    for item in covered[clause, line]:
                        retrieved = item.setdefault("retrieved_by", [])
                        if "shared_week6" not in retrieved:
                            retrieved.append("shared_week6")
                        item["shared_week6_match"] = cite(anchor)
                    counts["corroborated_matches"] += 1
                    continue
                if not roots:
                    counts["unresolved_without_declaration"] += 1
                    continue
                step = self.procedures.steps.get((clause, line))
                scope_text = (" ".join(item.text for item in (*ancestors(step), step))
                              if step else lines[line - 1])
                routes = []
                for root in roots:
                    if len(peers) == 1 and root == peers[0]:
                        routes.append((root, (), "The exact field name has a single declaration in the indexed tree."))
                    else:
                        for owner, path in qualifier_paths(root, peers, self.measurement_events.contexts, scope_text):
                            routes.append((root, path, f"The same rule names {owner}, which distinguishes this declaration."))
                group = items if routes else leads
                if len(group) >= limit:
                    counts["omitted_verified_matches" if routes else "omitted_name_matches"] += 1
                    continue
                context, kind = surrounding_block(clause, lines, line)
                block_spans = context if isinstance(context, tuple) else (context,)
                scope = "selected_field" if routes else "possible"
                reason = routes[0][2] if routes else "The source context does not identify the selected declaration."
                why = f"Shared Week 6 found this exact field name. {reason}"
                paths = []
                for root, route, _ in (routes or [(roots[0], (), reason)])[:MAX_CITATION_PATHS]:
                    label = self.nodes[root]["label"]
                    declaration = cite(self.span(self.nodes[root]["declaration"]))
                    paths.append([hop("selected declaration", label, declaration),
                                  *(hop(relation, owner, cite(span)) for relation, owner, span in route),
                                  hop("exact field-name occurrence" if routes else "same-name search lead",
                                      field, cite(anchor))])
                subject = self.nodes[routes[0][0]]["label"] if routes else field
                owners = self.prose_owners[clause, line]
                if routes and owners and subject not in owners:
                    subject = ", ".join(sorted(owners))
                    scope = "linked_field"
                    why += f" The spec attaches this passage to {subject}; it refers to the selected field."
                    for path in paths:
                        path.append(hop("passage describes", subject, cite(anchor)))
                match = ProcedureMatch(anchor, subject, scope, why, "shared_week6")
                if step:
                    sections = numbered_branches(self.procedures.steps, match)
                    kind = "numbered_branch"
                else:
                    sections = [[(span, "source block", None) for span in block_spans]]
                for section in sections:
                    if len(group) >= limit:
                        counts["omitted_verified_matches" if routes else "omitted_name_matches"] += 1
                        continue
                    group.append({
                        **proof(scope, subject, why, paths[0], paths[1:]),
                        "matched_subject": subject, "matched_step": cite(anchor),
                        "display_title": meta["title"], "steps": self.serialize_steps(section, cite),
                        "branch_status": kind, "provenance": "shared_week6",
                        "retrieved_by": ["shared_week6"], "references": [],
                    })
        stats.update(counts, verified_passages=len(items), name_match_leads=len(leads))
        return items, leads, stats, row

    def shared_references(self, row, items, prior, sources, cite, limit):
        """Carry forward only citations made by a verified passage in this packet."""
        if not row or not row["outgoing"]:
            return
        seen = {(item["source"], loc["number"]) for item in prior for loc in item["locations"]}
        for item in items:
            if item["scope"] != "selected_field":
                continue
            for ref in item.get("steps", ()):
                source = sources[ref["source"]]
                span = Span(source["clause_id"], source["start_line"], source["end_line"])
                for site, link in self.source.references_in(span):
                    if (link.kind != "clause" or link.status != "resolved" or len(link.locations) != 1
                            or (source["clause"], link.target) not in row["outgoing"]
                            or self.shared_week6.resolve(row, link.target) != link.locations[0]):
                        continue
                    citing = cite(site)
                    if (citing, link.target) in seen:
                        continue
                    seen.add((citing, link.target))
                    label = f'{link.spec} clause {link.target}'
                    path = [*item["path"], hop("citing line", label, citing)]
                    meta = self.clauses[link.locations[0]]
                    yield {
                        **proof("citation", label, "Shared Week 6 recorded a citation present in this verified passage.", path),
                        "specification": link.spec, "target": link.target, "source": citing,
                        "status": link.status, "direction": "outgoing", "provenance": "shared_week6",
                        "locations": [{key: meta[key] for key in ("specification", "version", "number", "title")}],
                    }
                    limit -= 1
                    if limit <= 0:
                        return

    def related_descriptions(self, roots, field, cite):
        if not roots:
            return []
        starting_node = self.nodes[roots[0]]
        declaration = self.span(starting_node["declaration"])
        spec = self.clauses[declaration.clause]["specification"]
        direct = {self.span(passage) for root in roots for passage, kind, *_ in self.nodes[root]["text"]
                  if kind == "Definition"}
        output = []
        seen = set()
        for key in self.related_field_nodes[spec, name_key(field)]:
            if key in roots:
                continue
            node = self.nodes[key]
            owner = node["label"]
            for passage, kind, _, _, _ in node["text"]:
                span = self.span(passage)
                if kind != "Definition" or span in direct or (owner, span) in seen:
                    continue
                seen.add((owner, span))
                source = cite(span, max(EXCERPT_CHARS, len(self.source.quote(span))))
                row = self.description_rows.get((span.clause, span.start, span.end))
                path = [
                    hop("selected declaration", starting_node["label"], cite(declaration)),
                    hop("same-name declaration", owner, cite(self.span(node["declaration"]))),
                ]
                if row and row.get("heading_line"):
                    heading = Span(span.clause, row["heading_line"], row["heading_line"])
                    path.append(hop("owning description table", row["owner"], cite(heading)))
                path.append(hop("field-description row", owner, source))
                explanation = ("The field name matches another declaration, allowing the specification's "
                               "release suffix to differ. This description belongs to that other declaration.")
                output.append({
                    **proof("same_name_other_declaration", owner, explanation, path),
                    "role": "related description", "source": source,
                    "table_owner": row.get("owner") if row else None,
                    "source_candidate_ids": node["candidates"],
                })
        return output

    def packet(self, candidate_id, depth_limit, node_limit, excerpt_limit, reference_limit,
               procedure_branch_limit=PROCEDURE_BRANCH_LIMIT):
        pack = self.tree["candidates"][candidate_id]
        subject = f'{pack["structure"]} / {pack["path"]}'
        roots = self.roots[candidate_id]
        reached, ambiguous, unresolved, more_depth, more_nodes = self.neighborhood(
            roots, depth_limit, node_limit)
        original = defaultdict(list)
        for passage, _ in pack["evidence"]:
            span = self.span(passage)
            original[span.clause].append(span)

        def from_week6(span):
            return any(s.start <= span.start and s.end >= span.end for s in original[span.clause])

        hits = []
        graph_matches = []
        for hit in self.graph_hits(reached):
            match = self.graph_procedure(hit)
            if match:
                graph_matches.append(match)
            else:
                hits.append(hit)
        unconnected = Counter()
        hits.extend(self.pack_hits(pack, subject, roots, unconnected, {hit.span for hit in hits}))
        for root in roots:
            enclosing = self.enclosing_context(root)
            if enclosing:
                hits.append(enclosing)
        hits.sort(key=lambda h: (RANK_ORDER[h.role], h.depth, len(h.route),
                                 not bool(h.origin), not bool(h.context), h.span))
        by_span = defaultdict(list)
        for hit in hits:
            if hit not in by_span[hit.span]:
                by_span[hit.span].append(hit)
        # Keep core evidence for every declaration and variety among optional excerpts.
        chosen = [span for span, variants in by_span.items()
                  if any(hit.role in REQUIRED for hit in variants)]
        selected = set(chosen)
        first_by_role = {}
        for span, variants in by_span.items():
            if span not in selected:
                first_by_role.setdefault(variants[0].role, span)
        for span in [*first_by_role.values(), *by_span]:
            if len(chosen) >= excerpt_limit:
                break
            if span not in selected:
                selected.add(span)
                chosen.append(span)

        sources = {}
        source_ids = {}

        def cite(span, max_chars=EXCERPT_CHARS):
            if span not in source_ids:
                ref = f"S{len(sources) + 1}"
                source_ids[span] = ref
                sources[ref] = self.excerpt(span, max_chars)
            else:
                ref = source_ids[span]
                if sources[ref]["text_truncated"] and len(sources[ref]["text"]) < max_chars:
                    sources[ref] = self.excerpt(span, max_chars)
            return ref

        def root_hop(root):
            return hop("selected declaration", self.nodes[root]["label"],
                       cite(self.span(self.nodes[root]["declaration"])))

        def route_for(route):
            return [hop(relation, self.nodes[target]["label"], cite(self.span(passage)))
                    for relation, target, passage in route]

        def describe(hit):
            source = cite(hit.span)
            owners = sorted(self.text_owners[hit.span] - {hit.subject}) if hit.role in {
                "nearby field rule", "linked rule"} else []
            actual = ", ".join(owners) or hit.subject
            if hit.role == "search lead":
                scope = "possible"
            elif hit.role == "enclosing structure purpose":
                scope = "enclosing_structure"
            elif hit.role.startswith("declared type"):
                scope = "declared_type"
            elif hit.role == "member description":
                scope = "type_member"
            elif hit.route or owners:
                scope = "linked_field"
            else:
                scope = "selected_field"
            path = [root_hop(hit.origin), *route_for(hit.route)]
            if hit.role != "field declaration" or path[-1]["source"] != source:
                path.append(hop(hit.role, actual, source))
            explanation = {
                "field declaration": "This is the selected field’s declaration.",
                "direct field description": "The specification attaches this description to the selected field.",
                "field applicability": "The selected field’s declaration names this presence condition.",
                "member description": "The declaration path reaches this member and its own description.",
                "declared type": "The selected field’s declaration refers to this type.",
                "declared type description": "This prose describes the field’s declared type.",
                "enclosing structure purpose": "This describes the structure or entry enclosing the selected field.",
            }.get(hit.role)
            if owners:
                explanation = f"The passage is attached to {actual} and explicitly names a field in the cited path."
            elif not explanation and hit.route:
                explanation = f"The tree reached {actual} through the cited relationships."
            why = f"{explanation} {hit.basis}" if explanation else hit.basis
            return {"role": hit.role, **proof(scope, actual, why, path), "source": source,
                    "depth": hit.depth, "source_subjects": owners}

        def link_issue(issue):
            key, edge, origin, route = issue
            label = self.nodes[key]["label"]
            source = cite(self.span(edge["citation"]))
            path = [root_hop(origin), *route_for(route), hop("unresolved link", edge["label"], source)]
            return {"relationship": edge["relation"], "label": edge["label"],
                    **proof("possible", label, "An explicit name or reference could not be resolved uniquely.", path),
                    "source": source,
                    "alternatives": [{"subject": self.nodes[target]["label"],
                                      "source": cite(self.span(self.nodes[target]["declaration"]))}
                                     for target in edge["alternatives"]]}

        evidence = []
        for span, variants in by_span.items():
            if span not in selected:
                continue
            primary, *others = variants
            relationships = {}
            for hit in others:
                key = (hit.role, hit.subject, hit.origin)
                if key != (primary.role, primary.subject, primary.origin):
                    relationships.setdefault(key, hit)
            evidence.append({**describe(primary), "in_week6": from_week6(span),
                             "other_matches": [describe(hit) for hit in relationships.values()]})
        procedure_branches, omitted_branches = self.procedure_branches(roots, cite, procedure_branch_limit)
        procedure_branches = [*self.measurement_event_rules(roots, cite), *procedure_branches]
        covered = {(sources[row["source"]]["clause_id"], sources[row["source"]]["start_line"])
                   for branch in procedure_branches for row in branch["steps"]}
        leads = list(dict.fromkeys(lead for root in roots for lead in self.procedures.leads.get(root, ())))
        matches = list(pack_procedures(pack, self.annotations, self.span, self.source))
        graph_matches = list(dict.fromkeys(graph_matches))
        graph_matches.sort(key=lambda match: match.kind != "selected_field")
        matches.extend(graph_matches[:excerpt_limit])
        matches.extend(ProcedureMatch(span, name, "possible",
                                      "The numbered condition could not be tied uniquely to this declaration.",
                                      "tree") for span, name in leads[:reference_limit])
        related_procedures = []
        possible_procedures = []
        seen_matches = set()
        for match in matches:
            location = match.span.clause, match.span.start
            actual = name_key(match.subject.rsplit(" / ", 1)[-1].rsplit(".", 1)[-1])
            key = (location, actual, match.kind)
            if key in seen_matches or (location in covered and match.kind in {"selected_field", "possible"}):
                continue
            seen_matches.add(key)
            if not roots or (match.kind in {"linked_field", "enclosing_structure"}
                             and not match.route and name_key(match.subject) != name_key(pack["structure"])):
                unconnected["procedure match"] += 1
                continue
            if match.subject == "Unresolved field or structure":
                unconnected["unnamed procedure lead"] += 1
                continue
            def match_path(root, route):
                path = [root_hop(root)]
                if match.provenance == "week6" and (route or match.kind == "enclosing_structure"):
                    owner = root
                    while owner in self.parents:
                        owner = self.parents[owner][0]
                    if owner != root:
                        declaration = self.span(self.nodes[owner]["declaration"])
                        opening = Span(declaration.clause, declaration.start, declaration.start)
                        path.append(hop("declared inside", self.nodes[owner]["label"], cite(opening)))
                path.extend(hop(relation, subject, cite(span), via)
                            for relation, subject, via, span in route)
                path.append(hop("possible name match" if match.kind == "possible" else "procedure match",
                                match.subject, cite(match.span)))
                return path
            root = match.origin or roots[0]
            path = match_path(root, match.route)
            alternatives = [match_path(root, route) for route in match.alternative_routes]
            if match.provenance == "week6":
                alternatives.extend(match_path(root, match.route) for root in roots[1:])
            group = (procedure_branches if match.kind == "selected_field" else
                     possible_procedures if match.kind == "possible" else related_procedures)
            for index, rows in enumerate(numbered_branches(self.procedures.steps, match)):
                if index >= procedure_branch_limit:
                    omitted_branches += 1
                    continue
                group.append(self.describe_procedure(match, cite, from_week6, rows, path, alternatives))
        for branch in procedure_branches:
            matched = sources[branch["matched_step"]]
            branch.setdefault("in_week6", from_week6(Span(matched["clause_id"],
                                                           matched["start_line"], matched["end_line"])))
        shared, shared_leads, shared_summary, shared_row = self.shared_passages(
            candidate_id, pack, roots, [*evidence, *procedure_branches], sources, cite, excerpt_limit)
        followed, refs, references_omitted, reference_branches_omitted = self.followed_references(
            pack, [*evidence, *procedure_branches, *related_procedures, *shared], sources, cite,
            reference_limit, procedure_branch_limit, unconnected)
        refs.extend(self.shared_references(shared_row, [*procedure_branches, *shared], refs,
                                          sources, cite, reference_limit))
        gaps = {
            "unconnected_by_role": dict(sorted(unconnected.items())),
            "procedure_branches_omitted": omitted_branches + reference_branches_omitted,
            "procedure_leads_omitted": max(0, len(leads) - reference_limit),
            "tree_procedure_matches_omitted": max(0, len(graph_matches) - excerpt_limit),
            "unresolved_declaration": not roots,
            "unresolved_declaration_reason": pack.get("unresolved_declaration_reason"),
            "no_direct_description_found": not any(h.role == "direct field description" for h in hits),
            "no_enclosing_purpose_found": not any(h.role == "enclosing structure purpose" for h in hits),
            "depth_limit_reached": more_depth, "node_limit_reached": more_nodes,
            "excerpts_omitted": len(by_span) - len(selected),
            "references_omitted": references_omitted,
            "ambiguous_links": [link_issue(issue) for issue in ambiguous[:reference_limit]],
            "unresolved_links": [link_issue(issue) for issue in unresolved[:reference_limit]],
            "link_issues_omitted": (max(0, len(ambiguous) - reference_limit)
                                    + max(0, len(unresolved) - reference_limit)),
        }
        return {
            "schema_version": 5, "candidate_id": candidate_id, "field": pack["path"].rsplit(".", 1)[-1],
            "structure": pack["structure"], "field_path": pack["path"], "datatype": pack["datatype"],
            "inventory_field_path": pack.get("inventory_field_path", pack["path"]),
            "resolved_field_path": pack.get("resolved_field_path"),
            "declaration_match": pack.get("declaration_match"),
            "clause_sha256": self.tree.get("clause_sha256"),
            "related_descriptions": self.related_descriptions(roots, pack["path"].rsplit(".", 1)[-1], cite),
            "declarations": [cite(self.span(self.nodes[root]["declaration"])) for root in roots],
            "search": {"depth": depth_limit, "nodes_visited": len(reached), "node_limit": node_limit,
                       "excerpt_limit": excerpt_limit, "reference_limit": reference_limit,
                       "week6_evidence_entries": len(pack["evidence"]),
                       "new_excerpts": sum(not item["in_week6"] for item in evidence)},
            "evidence": evidence, "procedure_branches": procedure_branches,
            "related_procedures": related_procedures, "possible_procedures": possible_procedures,
            "followed_citations": followed, "references": refs, "gaps": gaps, "sources": sources,
            "shared_week6": shared_summary, "shared_week6_passages": shared, "shared_week6_leads": shared_leads,
        }


def positive(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--candidate", action="append", help="Candidate ID. May be repeated.")
    selection.add_argument("--all", action="store_true", help="Export the entire inventory.")
    parser.add_argument("--tree", type=Path, default=ROOT / "tree.json")
    parser.add_argument("--week6", type=Path, help="Shared Week 6 JSONL or CSV. Defaults to the project outputs.")
    parser.add_argument("--output", type=Path, required=True, help="Destination JSON Lines file.")
    parser.add_argument("--viewer", type=Path, help="Also write a self-contained offline HTML viewer.")
    parser.add_argument("--depth", type=int, choices=range(7), default=2)
    parser.add_argument("--node-limit", type=positive, default=350)
    parser.add_argument("--excerpt-limit", type=positive, default=24)
    parser.add_argument("--reference-limit", type=positive, default=10)
    parser.add_argument("--procedure-branch-limit", type=positive, default=PROCEDURE_BRANCH_LIMIT)
    args = parser.parse_args()
    outputs = [args.output, *([args.viewer] if args.viewer else [])]
    template = ROOT / "evidence_viewer_template.html"
    if len({p.resolve() for p in [args.tree, template, *outputs]}) != len(outputs) + 2:
        parser.error("tree, viewer template, and output files must use different paths")

    tree = json.loads(args.tree.read_text(encoding="utf-8"))
    ids = sorted(tree["candidates"]) if args.all else list(dict.fromkeys(args.candidate))
    missing = set(ids) - tree["candidates"].keys()
    if missing:
        parser.error("unknown candidate IDs: " + ", ".join(sorted(missing)))
    week6_output = ROOT.parent / "week6_tool" / "output"
    default_inputs = (week6_output / "evidence_packs.jsonl", week6_output / "candidate_evidence_summary.csv")
    shared_input = args.week6 or next((path for path in default_inputs if path.is_file()), None)
    if shared_input and (not shared_input.is_file() or shared_input.resolve() in {p.resolve() for p in outputs}):
        parser.error("shared Week 6 input must exist and use a different path from the outputs")
    exporter = Exporter(tree, shared_input)
    for output in outputs:
        output.parent.mkdir(parents=True, exist_ok=True)
    catalog, chunks, batch = [], [], []
    new_count = description_count = 0
    with args.output.open("w", encoding="utf-8", newline="\n") as stream:
        for candidate_id in ids:
            packet = exporter.packet(candidate_id, args.depth, args.node_limit,
                                     args.excerpt_limit, args.reference_limit, args.procedure_branch_limit)
            line = json.dumps(packet, ensure_ascii=False, separators=(",", ":"))
            stream.write(line + "\n")
            new_count += bool(packet["search"]["new_excerpts"])
            description_count += not packet["gaps"]["no_direct_description_found"]
            if args.viewer:
                catalog.append([candidate_id, packet["structure"], packet["field_path"],
                                packet["search"]["new_excerpts"], len(chunks), len(batch)])
                batch.append(line)
                if len(batch) == CHUNK_SIZE:
                    chunks.append(encode_chunk(batch))
                    batch.clear()
    if args.viewer:
        if batch:
            chunks.append(encode_chunk(batch))
        payload = json.dumps({"catalog": catalog, "chunks": chunks,
                              "clauses": {key: clause["text"] for key, clause in tree["clauses"].items()}},
                             ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
        html = template.read_text(encoding="utf-8").replace("EVIDENCE_DATA_PLACEHOLDER", payload)
        args.viewer.write_text(html, encoding="utf-8")
    print(f"Exported {len(ids):,} packets. {new_count:,} contain new excerpts. "
          f"{description_count:,} have a direct field description.")


def encode_chunk(lines):
    compressed = gzip.compress("\n".join(lines).encode(), compresslevel=6, mtime=0)
    return base64.b64encode(compressed).decode("ascii")


if __name__ == "__main__":
    main()

