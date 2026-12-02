"""Match scoped field names to numbered condition-and-action branches."""
from __future__ import annotations
from collections import defaultdict
from dataclasses import dataclass, field
import re

from source_index import STEP, TOKEN, Span, base


CONDITION = re.compile(r"^(?:if|when|unless|upon|in case|otherwise|else)\b", re.I)
GUARD_JOIN = re.compile(r"[;,]\s*(?:or|and)\s*$", re.I)
ELSE = re.compile(r"^(?:otherwise|else)\b", re.I)
WRAPPER = re.compile(r"\bSetupRelease\s*\{\s*([A-Za-z][A-Za-z0-9-]*)\s*\}")


def name_key(name):
    return base(name).casefold()


@dataclass(eq=False)
class Step:
    span: Span
    depth: int
    text: str
    parent: "Step | None"
    otherwise_of: Span | None = None
    children: list = field(default_factory=list)
    notes: list = field(default_factory=list)
    preceding_guards: tuple = ()
    next_guard: 'Step | None' = None

    @property
    def is_condition(self):
        return bool(CONDITION.match(self.text))


def clause_steps(clause, lines):
    """Build the indentation tree and preserve the condition paired with else."""
    stack = []
    steps = []
    last_at_depth = {}
    for line, text in enumerate(lines, 1):
        match = STEP.match(text.strip())
        if not match:
            if stack and re.match(r"^NOTE(?:\s|:)", text.lstrip()):
                stack[-1].notes.append(Span(clause, line, line))
                continue
            if (stack and line == stack[-1].span.end + 1 and text.strip()
                    and not text.lstrip().startswith(("NOTE", "--", "Editor"))):
                previous = stack[-1]
                if previous.text.endswith((".", ";", ":")):
                    stack.clear()
                    last_at_depth.clear()
                else:
                    previous.span = Span(clause, previous.span.start, line)
                    previous.text += " " + text.strip()
            continue
        depth = int(match[1])
        while stack and stack[-1].depth >= depth:
            stack.pop()
        if depth > 1 and (not stack or stack[-1].depth != depth - 1):
            stack.clear()
            last_at_depth.clear()
            continue
        parent = stack[-1] if stack else None
        previous = last_at_depth.get(depth)
        body = text.strip()[match.end():]
        otherwise_of = None
        if (ELSE.match(body) and previous and previous.parent is parent
                and previous.is_condition):
            otherwise_of = previous.span
        step = Step(Span(clause, line, line), depth, body, parent, otherwise_of)
        if (previous and previous.parent is parent and previous.is_condition
                and step.is_condition and GUARD_JOIN.search(previous.text)):
            step.preceding_guards = (*previous.preceding_guards, previous)
            previous.next_guard = step
        if parent:
            parent.children.append(step)
        stack.append(step)
        steps.append(step)
        last_at_depth[depth] = step
        for stale in tuple(last_at_depth):
            if stale > depth:
                del last_at_depth[stale]
    return steps


def ancestors(step):
    chain = []
    parent = step.parent
    while parent:
        chain.append(parent)
        parent = parent.parent
    return tuple(reversed(chain))


def conditions_for(step):
    return tuple(guard for parent in (*ancestors(step), step)
                 for guard in (*parent.preceding_guards, parent))


def action_branches(step, conditions):
    """Yield the actions for each nested decision separately."""
    actions = []
    for child in step.children:
        if child.is_condition:
            if actions:
                yield conditions, tuple(actions)
                actions.clear()
            yield from action_branches(child, (*conditions, *child.preceding_guards, child))
        else:
            actions.append(child)
            if child.children:
                yield conditions, tuple(actions)
                actions.clear()
                yield from action_branches(child, (*conditions, *child.preceding_guards, child))
    if actions:
        yield conditions, tuple(actions)


class ProcedureBranches:
    def __init__(self, nodes, parents, source, span):
        self.nodes = nodes
        self.parents = parents
        self.source = source
        self.span = span
        self.fields = defaultdict(list)
        self.scopes = {}
        self.carriers = defaultdict(list)
        self.entries = {decl.span: decl.entry for records in source.definitions.values()
                        for decl in records}
        types = defaultdict(list)
        for key, node in nodes.items():
            decl = span(node["declaration"])
            spec = source.clauses[decl.clause]["specification"]
            if node["kind"] == "type":
                types[spec, node["label"]].append(key)
            elif node["kind"] == "field":
                name = node["label"].rsplit(" / ", 1)[-1].rsplit(".", 1)[-1]
                self.fields[spec, name_key(name)].append((key, name))
        for fields in self.fields.values():
            for key, _ in fields:
                node = nodes[key]
                for edge in node["edges"]:
                    if edge["relation"] == "declared type" and edge["target"]:
                        self.carriers[edge["target"]].append(key)
                decl = span(node["declaration"])
                wrapper = WRAPPER.search(source.quote(decl))
                if wrapper:
                    spec = source.clauses[decl.clause]["specification"]
                    options = types[spec, wrapper[1]]
                    if len(options) == 1:
                        self.carriers[options[0]].append(key)
        for fields in self.fields.values():
            for key, _ in fields:
                self.scopes[key] = self.scope(key)
        self.steps = {}
        self.matches = defaultdict(list)
        self.leads = defaultdict(list)
        for clause, meta in source.clauses.items():
            if meta["clause_num"].startswith(("5.", "11.")):
                self.index_clause(clause, meta["specification"])

    def names(self, key):
        node = self.nodes[key]
        names = {name_key(node["label"].rsplit(" / ", 1)[-1].rsplit(".", 1)[-1])}
        entry = self.entries.get(self.span(node["declaration"]))
        if entry:
            names.add(name_key(entry))
        return names

    def scope(self, key):
        immediate = set()
        outer = set()
        parent = self.parents.get(key)
        if parent:
            parent_key = parent[0]
            immediate = self.names(parent_key)
            for carrier in self.carriers.get(parent_key, ()):
                outer.update(self.names(carrier))
                if carrier in self.parents:
                    outer.update(self.names(self.parents[carrier][0]))
        return immediate, outer - immediate

    def index_clause(self, clause, spec):
        for step in clause_steps(clause, self.source.lines[clause]):
            for line in range(step.span.start, step.span.end + 1):
                self.steps[clause, line] = step
            if not step.is_condition or not step.children:
                continue
            words = list(dict.fromkeys(TOKEN.findall(step.text)))
            local = {name_key(word) for word in words}
            enclosing = {name_key(word) for parent in ancestors(step) for word in TOKEN.findall(parent.text)}
            for word in words:
                key_name = name_key(word)
                fields = self.fields.get((spec, key_name), ())
                candidates = []
                for field_key, declared in fields:
                    exact = word == declared
                    if not exact and word.casefold() != base(declared).casefold():
                        continue
                    immediate, outer = self.scopes[field_key]
                    # Leave the matched word out so it cannot qualify its own occurrence.
                    nearby = local - {key_name}
                    score = (len(nearby & immediate), len(enclosing & immediate),
                             len((nearby | enclosing) & outer))
                    distinctive = "-" in word or bool(re.search(r"[a-z][A-Z]", word))
                    if any(score) or (exact and len(fields) == 1 and distinctive):
                        candidates.append((score, exact, field_key))
                if candidates:
                    best = max(item[:2] for item in candidates)
                    winners = [key for score, exact, key in candidates if (score, exact) == best]
                    if len(winners) == 1:
                        self.matches[winners[0]].append(step)
                        continue
                else:
                    winners = [key for key, _ in fields]
                # Keep only meaningful possible matches. Ordinary words rarely
                # identify a field without scoped context.
                if len(winners) and (candidates or "-" in word):
                    for key in winners:
                        self.leads[key].append((step.span, word))

    def branches(self, roots):
        seen = set()
        for root in roots:
            matches = self.matches.get(root, ())
            matched = {step.span for step in matches}
            for step in matches:
                above = ancestors(step)
                if any(parent.span in matched for parent in above):
                    continue
                terminal = step
                while terminal.next_guard:
                    terminal = terminal.next_guard
                for conditions, actions in action_branches(terminal, conditions_for(terminal)):
                    branch = tuple(row.span for row in (*conditions, *actions))
                    if branch in seen:
                        continue
                    seen.add(branch)
                    yield root, step, conditions, actions

