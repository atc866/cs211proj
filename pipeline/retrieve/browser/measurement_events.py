"""Resolve event-specific ASN.1 fields to their measurement-event rules."""
from collections import defaultdict, deque
from functools import cache
import re

from source_index import Span, TOKEN, base

EVENT = re.compile(r"event([a-z]\d+(?:[a-z]\d+)?)$", re.I)
TITLE = re.compile(r"Event ([A-Z]\d+(?:[A-Z]\d+)?)\b")


def source_names(text):
    return {base(token).casefold() for token in TOKEN.findall(text)}


class MeasurementEvents:
    def __init__(self, nodes, parents, source, span):
        self.nodes = nodes
        self.parents = parents
        self.source = source
        self.span = span
        self.carriers = defaultdict(list)
        for field, node in nodes.items():
            for edge in node["edges"]:
                if edge["relation"] == "declared type" and edge["target"]:
                    self.carriers[edge["target"]].append((field, edge["citation"]))
        self.clauses = defaultdict(list)
        for clause, meta in source.clauses.items():
            event = TITLE.match(meta["clause_title"])
            if meta["specification"] == "TS 38.331" and event and meta["clause_num"].startswith("5."):
                self.clauses[event[1].casefold()].append(clause)

    def opening(self, node):
        decl = self.span(self.nodes[node]["declaration"])
        return Span(decl.clause, decl.start, decl.start) if self.nodes[node]["kind"] == "type" else decl

    @cache
    def contexts(self, event_node):
        """Walk containment and reverse declared-type links to the configuration name."""
        queue = deque([(event_node, ())])
        seen = {event_node}
        contexts = {}
        while queue:
            node, path = queue.popleft()
            label = self.nodes[node]["label"]
            name = base(label.rsplit(" / ", 1)[-1].rsplit(".", 1)[-1])
            if node != event_node:
                key = name.casefold()
                # Prefer a declaration using the name as a field over a case-folded type name.
                rank = self.nodes[node]["kind"] != "field", len(path)
                if key not in contexts or rank < contexts[key][0]:
                    contexts[key] = (rank, label, path)
            if len(path) >= 9:
                continue
            links = []
            if node in self.parents:
                parent, _ = self.parents[node]
                links.append((parent, "enclosing declaration", self.opening(parent)))
            links.extend((field, "uses this ASN.1 type", self.span(citation))
                         for field, citation in self.carriers[node])
            for related, relation, citation in links:
                if related not in seen:
                    seen.add(related)
                    queue.append((related, (*path, (relation, self.nodes[related]["label"], citation))))
        return contexts

    def rule_matches(self, root):
        if self.source.clauses[self.opening(root).clause]["specification"] != "TS 38.331":
            return
        node = root
        prefix = []
        while node in self.parents:
            label = self.nodes[node]["label"]
            event = EVENT.fullmatch(base(label.rsplit(" / ", 1)[-1].rsplit(".", 1)[-1]))
            if event:
                break
            node = self.parents[node][0]
            prefix.append(("enclosing declaration", self.nodes[node]["label"], self.opening(node)))
        else:
            return
        code = event[1].casefold()
        parameter = base(self.nodes[root]["label"].rsplit(".", 1)[-1]).casefold()
        contexts = self.contexts(node)
        for clause in self.clauses[code]:
            lines = self.source.lines[clause]
            for line, text in enumerate(lines, 1):
                names = source_names(text)
                if parameter not in names:
                    continue
                configs = [context for name, context in contexts.items() if name in names]
                if not configs:
                    continue
                shortest = min(len(path) for _, _, path in configs)
                # Keep alternative named configurations backed by actual ASN.1 links.
                chosen = [item for item in configs if len(item[2]) == shortest]
                routes = [(name, (*prefix, *path)) for _, name, path in chosen]
                yield clause, line, routes
                break
