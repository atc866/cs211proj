"""Attach procedure excerpts to the field or structure that triggered retrieval."""
from collections import defaultdict, deque
from dataclasses import dataclass
import re

from source_index import Span
from procedure_branches import action_branches, conditions_for, name_key


MATCH_ROLES = {
    "field mention": "selected_field",
    "qualified field mention": "possible",
    "linked field context": "linked_field",
    "structure context": "enclosing_structure",
    "entry context": "enclosing_structure",
    "lookup lead": "possible",
    "name-only lead": "possible",
    "type lead": "possible",
}
MATCH_NAME = re.compile(r"(?:Exact mention of |source mention of )([A-Za-z][A-Za-z0-9-]*)")
STRUCTURAL_LINK = re.compile(r"(.+?) → (.+?) \(([^:]+): (.+)\)$")
CITATION_ORIGIN = re.compile(r"Reached from (.+), line (\d+)$")


@dataclass(frozen=True)
class ProcedureMatch:
    span: Span
    subject: str
    kind: str
    basis: str
    provenance: str
    context: tuple = ()
    route: tuple = ()
    alternative_routes: tuple = ()
    origin: str = ""


def is_procedure(source, span):
    return source.clauses[span.clause]["clause_num"].startswith(("5.", "11."))


def pack_relationships(structure, matched, kind, links):
    """Find the path recorded by Week 6, using the matched name as the endpoint."""
    if kind not in {"enclosing_structure", "linked_field"}:
        return ()
    queue = deque([(structure, (), frozenset({structure}))])
    found = []
    while queue and len(found) < 4:
        current, path, visited = queue.popleft()
        if kind == "enclosing_structure" and name_key(current) == name_key(matched):
            found.append(path)
            continue
        for parent, field, relation, span in links.get(current, ()):
            route = (*path, (relation, parent, field, span))
            if kind == "linked_field" and name_key(field.rsplit(".", 1)[-1]) == name_key(matched):
                found.append(route)
                if len(found) >= 4:
                    break
                continue
            if parent not in visited:
                queue.append((parent, route, visited | {parent}))
    return tuple(dict.fromkeys(found))


def pack_procedures(pack, annotations, span_for, source):
    parents = defaultdict(list)
    links = defaultdict(list)
    entries = []
    for passage, annotation in pack["evidence"]:
        role, basis = annotations[str(annotation)]
        span = span_for(passage)
        if role == "enclosing procedure step":
            line = basis.rpartition(" for line ")[2]
            if line.isdigit():
                parents[span.clause, int(line)].append(span)
        elif role == "structural link":
            link = STRUCTURAL_LINK.fullmatch(basis)
            if link:
                parent, child, relation, field = link.groups()
                links[child].append((parent, field, relation, span))
        elif role in MATCH_ROLES and is_procedure(source, span):
            entries.append((span, role, basis))
    for span, role, basis in entries:
        kind = MATCH_ROLES[role]
        name = MATCH_NAME.search(basis)
        if not name:
            # Untyped lookup hits can be inspected, but carry no named relationship.
            kind = "possible"
        subject = name[1] if name else "Unresolved field or structure"
        route, *alternatives = pack_relationships(pack["structure"], subject, kind, links) or [()]
        yield ProcedureMatch(span, subject, kind, basis or role, "week6",
                             tuple(parents[span.clause, span.start]), route, tuple(alternatives))


def branch_rows(conditions, actions, match, legacy_context=()):
    """Preserve exact source order and label notes, conditions, and matched steps."""
    rows = {span: (span, "enclosing step", None) for span in legacy_context}
    for group, default in ((conditions, "enclosing step"), (actions, "action")):
        for step in group:
            row_role = "condition" if step.is_condition and default == "enclosing step" else default
            role = "matched step" if step.span.start <= match.start <= step.span.end else row_role
            rows[step.span] = (step.span, role, step.otherwise_of)
            rows.update({note: (note, "note", None) for note in step.notes})
    return [rows[span] for span in sorted(rows)]


def numbered_branches(index, match):
    """Expand the anchor without cutting an action away from its conditions."""
    step = index.get((match.span.clause, match.span.start))
    if not step:
        rows = [(span, "enclosing step", None) for span in sorted(set(match.context))
                if span.end < match.span.start]
        yield [*rows, (match.span, "matched step", None)]
        return
    terminal = step
    while terminal.next_guard:
        terminal = terminal.next_guard
    conditions = conditions_for(terminal)
    branches = list(action_branches(terminal, conditions)) or [(conditions, ())]
    for guards, actions in branches:
        yield branch_rows(guards, actions, match.span, match.context)


