"""Index source passages and explicit 3GPP references for Week 6."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
import re
import sys

PROJECT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(PROJECT / "pipeline/prepare/inventory"))
from week4 import parse_fields

IDENT = r"[A-Za-z][A-Za-z0-9-]*"
TOKEN = re.compile(IDENT)
TYPE = r"[A-Z][A-Za-z0-9-]*"
ASSIGN = re.compile(rf"^({TYPE})\s*::=")
ENTRY = re.compile(rf"^[–—-]\s*({TYPE})$")
DESC = re.compile(rf"^({TYPE}(?:\s*,\s*{TYPE})*)\s+field descriptions?\s*$", re.I)
LABEL = re.compile(rf"{IDENT}(?:\s*,\s*{IDENT})*")
COND = re.compile(r"--\s*Cond\s+([A-Za-z0-9-]+)")
STEP = re.compile(r"^(\d+)>\s*")
RELEASE = re.compile(r"(?:-r\d+|-v\d{3,})$")
SPEC = re.compile(r"(?<![\w.])(TS|TR)\s+(\d{2}\.\d{3}(?:-\d+)?)\b", re.I)
SPEC_VERSION = re.compile(r"^\s*[\[(]?\s*(?:V(?:ersion)?\s*)?(\d+\.\d+\.\d+)\b", re.I)
NUM = r"(?:\d+[a-z]?(?:\.\d+[a-z]?)*|[A-Z]\.\d+(?:\.\d+)*)"
CLAUSE = re.compile(rf"\b(?:sub-?clauses?|clauses?|sections?|in\s+accordance\s+with|(?:as|see)\s+(?:specified|described|defined)\s+in)\s+({NUM})(?![\w-]|\.\d)", re.I)
CLAUSE_LIST = re.compile(rf"\s*(?:,\s*(?:and\s+)?|and\s+|or\s+)({NUM})(?![\w-]|\.\d)", re.I)
ANNEX = re.compile(r"\b[Aa]nnex\s+([A-Z])\b")
BIB = re.compile(r"^\[(\d+)\]")
BIB_USE = re.compile(r"\[(\d+)\]")
IE_REF = re.compile(rf"\b(?:IE\s+({TYPE})|({TYPE})\s+IE\b)")
CONDITION = re.compile(r"\b(?:if|when|unless|upon|provided that|in case|only if|otherwise)\b", re.I)
LIFECYCLE = re.compile(r"\b(?:set|stor(?:e|es|ed|ing)|creat\w*|updat\w*|releas\w*|remov\w*|delet\w*|retain\w*|discard\w*|initializ\w*|initiat\w*|clear\w*|reset\w*|maintain\w*|replac\w*|expir\w*)\b", re.I)


def base(name):
    return RELEASE.sub("", name)


@dataclass(frozen=True, order=True)
class Span:
    clause: str
    start: int
    end: int


@dataclass
class Declaration:
    name: str
    span: Span
    entry: str
    block: tuple
    fields: list


@dataclass(frozen=True)
class Link:
    spec: str
    target: str
    status: str
    locations: tuple = ()
    kind: str = "clause"

    def record(self):
        return {"specification": self.spec, "target": self.target, "status": self.status,
                "locations": list(self.locations), "kind": self.kind}


class SourceIndex:
    def __init__(self, clauses, primary):
        self.clauses = clauses
        self.primary = primary
        self.lines = {key: c["text"].split("\n") for key, c in clauses.items()}
        self.by_number = defaultdict(list)
        self.by_spec = defaultdict(list)
        self.bibliography = {}
        self.definitions = defaultdict(list)
        self.base_definitions = defaultdict(list)
        self.field_hits = defaultdict(list)
        self.base_field_hits = defaultdict(list)
        self.entry_intro = defaultdict(list)
        self.descriptions = defaultdict(list)
        self.conditions = defaultdict(list)
        self.entry_context = defaultdict(list)
        self.prose = defaultdict(list)
        self.steps = {}
        self.links = {}
        self.incoming = defaultdict(list)
        for key, clause in clauses.items():
            spec, number = clause["specification"], clause["clause_num"]
            self.by_number[spec, number.lower()].append(key)
            self.by_spec[spec].append(key)
            if number == "2":
                for i, line in enumerate(self.lines[key], 1):
                    match = BIB.match(line)
                    if match:
                        external = SPEC.search(line)
                        self.bibliography[spec, match[1]] = (
                            self.spec_name(external) if external else None, Span(key, i, i)
                        )
        for key, lines in self.lines.items():
            self.index_clause(key, lines)

    @staticmethod
    def spec_name(match):
        return f"{match[1].upper()} {match[2]}"

    def quote(self, span):
        return "\n".join(self.lines[span.clause][span.start - 1:span.end])

    def index_clause(self, key, lines):
        spec = self.clauses[key]["specification"]
        entry, active, intro = "", [], True
        in_description = False
        labels = {}
        step_stack = []
        pending_descriptions = []
        rows = {row['start_line']: row for row in self.clauses[key].get('source_blocks', ())
                if row['kind'] == 'table_row' and row.get('owner')
                and row['start_line'] != row.get('heading_line')}
        i = 0
        while i < len(lines):
            line = lines[i]
            line_number = i + 1
            heading = ENTRY.fullmatch(line)
            if heading:
                entry, active, intro = heading[1], [], True
                in_description, labels = False, {}
                i += 1
                continue
            if line == "-- ASN1START":
                stop = next((j for j in range(i + 1, len(lines))
                             if lines[j] == "-- ASN1STOP"), len(lines))
                active.extend(self.index_block(spec, key, lines, i + 1, stop, entry, line_number))
                intro = in_description = False
                i = stop + 1
                continue
            if ASSIGN.match(line):
                # Some clauses have declarations outside the normal marker pairs.
                stop = i + 1
                while stop < len(lines) and not (ENTRY.fullmatch(lines[stop])
                      or DESC.fullmatch(lines[stop]) or lines[stop] == "-- ASN1START"):
                    stop += 1
                active.extend(self.index_block(spec, key, lines, i, stop, entry, line_number))
                i = stop
                continue
            description = DESC.fullmatch(line)
            if description:
                owners = {base(name.strip()).casefold() for name in description[1].split(",")}
                # A table can cover an entire entry, or one or more named types in it.
                entry_table = len(owners) == 1 and (not entry or base(entry).casefold() in owners)
                scoped = active if entry_table else [
                    decl for decl in active if base(decl.name).casefold() in owners
                ]
                in_description = bool(scoped)
                labels = defaultdict(list)
                if in_description:
                    for decl in scoped:
                        for field in decl.fields:
                            labels[field["field"]].append((decl, field))
                            if base(field["field"]) != field["field"]:
                                labels[base(field["field"])].append((decl, field))
                i += 1
                continue
            if line_number in rows:
                row = rows[line_number]
                stop = row["end_line"]
                label = row.get("label")
                if in_description and label and self.has_label(label, labels):
                    pending_descriptions.append((label, Span(key, line_number, stop), labels))
                for row_index in range(i, stop):
                    self.index_prose(Span(key, row_index + 1, row_index + 1),
                                     set(TOKEN.findall(lines[row_index])))
                i = stop
                continue
            if line.lower().startswith(("conditional presence", "condition |", "cond |")):
                in_description = False
            tokens = set(TOKEN.findall(line))
            span = Span(key, line_number, line_number)
            if intro and entry and line.startswith(("The ", "This ")):
                self.entry_intro[spec, entry].append(span)
            if "|" in line and active:
                label, value = map(str.strip, line.split("|", 1))
                if value and LABEL.fullmatch(label):
                    condition_names = {name for decl in active for field in decl.fields
                                       for name in COND.findall(field["declaration"])}
                    if label in condition_names:
                        end = i + 1
                        while end < len(lines) and lines[end] and not (
                                "|" in lines[end] or ENTRY.fullmatch(lines[end])
                                or DESC.fullmatch(lines[end]) or lines[end].startswith("-- ASN1")):
                            end += 1
                        self.conditions[key, entry, label].append(Span(key, line_number, end))
                    elif in_description and self.has_label(label, labels):
                        pending_descriptions.append((label, span, labels))
            if in_description and self.has_label(line, labels):
                stop = i + 1
                while stop < len(lines) and lines[stop] and not (
                    stop + 1 in rows or self.has_label(lines[stop], labels) or ENTRY.fullmatch(lines[stop])
                    or DESC.fullmatch(lines[stop]) or "|" in lines[stop]
                    or lines[stop].startswith(("-- ASN1", "Conditional Presence", "Conditional presence"))
                    or ASSIGN.match(lines[stop])
                ):
                    stop += 1
                if stop > i + 1:
                    pending_descriptions.append((line, Span(key, line_number, stop), labels))
                    for row in range(i + 1, stop):
                        self.index_prose(Span(key, row + 1, row + 1), set(TOKEN.findall(lines[row])))
                    i = stop
                    continue
            if not line.startswith("--") and not (self.clauses[key]["clause_num"] == "2" and BIB.match(line)):
                self.index_prose(span, tokens)
                if step := STEP.match(line):
                    depth = int(step[1])
                    while step_stack and step_stack[-1][0] >= depth:
                        step_stack.pop()
                    self.steps[span] = tuple(parent for _, parent in step_stack)
                    step_stack.append((depth, span))
                elif not line or (not line.startswith(("- ", "NOTE")) and step_stack):
                    step_stack.clear()
            i += 1

        for label, span, labels in pending_descriptions:
            for name in label.split(","):
                exact = labels.get(name.strip(), [])
                if len(exact) == 1:
                    decl, field = exact[0]
                    key_for_field = (decl.span.clause, field["line"], decl.name, field["field_path"])
                    self.descriptions[key_for_field].append(span)
                elif exact:
                    for decl, field in exact:
                        self.entry_context[decl.span, field["field"]].append(span)

    @staticmethod
    def has_label(line, labels):
        return LABEL.fullmatch(line) and any(name.strip() in labels for name in line.split(","))

    def index_block(self, spec, key, lines, start, stop, entry, block_start):
        assignments = [(i, ASSIGN.match(lines[i])) for i in range(start, stop)]
        assignments = [(i, match[1]) for i, match in assignments if match]
        results = []
        for j, (i, name) in enumerate(assignments):
            end = assignments[j + 1][0] if j + 1 < len(assignments) else stop
            while end > i + 1 and (not lines[end - 1] or lines[end - 1].startswith("--")):
                end -= 1
            if "{" not in lines[i] and i + 1 < end and not lines[i + 1].startswith(("{", "(", "OF ")):
                end = i + 1
            span = Span(key, i + 1, end)
            fields = parse_fields(self.quote(span), i + 1)
            decl = Declaration(name, span, entry, (key, block_start), fields)
            self.definitions[spec, name].append(decl)
            self.base_definitions[spec, base(name)].append(decl)
            for field in fields:
                self.field_hits[spec, field["field"]].append((decl, field))
                self.base_field_hits[spec, base(field["field"])].append((decl, field))
            results.append(decl)
        return results

    def structural_links(self):
        forward, reverse = defaultdict(list), defaultdict(list)
        for (spec, _), declarations in self.definitions.items():
            for decl in declarations:
                uses = []
                if not decl.fields:
                    rhs = self.quote(decl.span).partition("::=")[2]
                    alias = re.match(rf"\s*({TYPE})\s*$", rhs)
                    sequence = re.match(rf"\s*SEQUENCE\b.*?\bOF\s+({TYPE})\b", rhs, re.S)
                    if alias or sequence:
                        match = alias or sequence
                        uses.append((match[1], decl.span, decl.name, "list element" if sequence else "alias"))
                for field in decl.fields:
                    span = Span(decl.span.clause, field["line"], field["end_line"])
                    for name in self.field_types(field):
                        uses.append((name, span, field["field_path"], "field type"))
                for name, span, path, kind in uses:
                    targets = self.definition_targets(spec, name, decl)
                    forward[decl.span].append((name, span, path, kind, targets))
                    if len(targets) == 1:
                        reverse[targets[0].span].append((decl, name, span, path, kind))
        return forward, reverse

    @staticmethod
    def field_types(field):
        names = [field["datatype"]]
        declaration = field["declaration"].split("--", 1)[0]
        if names[0] == "SEQUENCE":
            if match := re.match(rf"{IDENT}\s+SEQUENCE\b[^{{}}]*?\bOF\s+({TYPE})", declaration, re.S):
                names.append(match[1])
        if names[0] == "OCTET":
            if match := re.search(rf"\bCONTAINING\s+({TYPE})", declaration):
                names.append(match[1])
        if names[0] in {"BIT", "OCTET", "SEQUENCE", "CHOICE", "BOOLEAN", "INTEGER",
                        "ENUMERATED", "NULL", "SET", "REAL", "IA5String", "UTF8String",
                        "VisibleString", "PrintableString", "NumericString", "OBJECT", "ANY",
                        "GeneralizedTime", "UTCTime", "RELATIVE-OID"}:
            names.pop(0)
        return tuple(dict.fromkeys(names))

    def definition_targets(self, spec, name, owner=None):
        choices = self.definitions.get((spec, name), [])
        if len(choices) > 1 and owner:
            local = [decl for decl in choices if decl.block == owner.block]
            if local:
                return local
        return choices

    def index_prose(self, span, tokens):
        spec = self.clauses[span.clause]["specification"]
        for token in sorted(tokens):
            self.prose[spec, token].append(span)
        if not tokens:
            return
        for link in self.find_references(spec, self.quote(span)):
            self.links.setdefault(span, []).append(link)
            if link.kind == "clause" and link.status == "resolved":
                self.incoming[link.locations[0]].append(span)

    def find_references(self, source_spec, line):
        # Associate citations inside the same sentence/semicolon-delimited unit.
        # Multiple coordinated specifications remain ambiguous when their clause
        # qualifier cannot be assigned to a unique target.
        references = {}
        for unit in re.split(r";\s*|\.\s+(?=[A-Z])", line):
            specs = list(SPEC.finditer(unit))
            spec_names = tuple(dict.fromkeys(self.spec_name(m) for m in specs))
            links = []
            assigned = set()
            for match in CLAUSE.finditer(unit):
                end = match.end()
                numbers = [match[1]]
                while extra := CLAUSE_LIST.match(unit, end):
                    numbers.append(extra[1])
                    end = extra.end()
                after = unit[end:]
                explicit = re.match(r"\s+(?:of|in)\s+(?:3GPP\s+)?", after, re.I)
                external = SPEC.match(after, explicit.end()) if explicit else None
                if external:
                    names = [self.spec_name(external)]
                elif explicit and (bibliography_id := BIB_USE.match(after, explicit.end())):
                    cited = self.bibliography.get((source_spec, bibliography_id[1]))
                    names = [cited[0]] if cited and cited[0] else []
                elif explicit and re.match(r"\s+of\s+(?:this|the present)\b", after, re.I):
                    names = [source_spec]
                else:
                    # A citation elsewhere in the sentence does not qualify a
                    # local clause. Accept a preceding list only when adjacent.
                    before = unit[:match.start()]
                    previous = [citation for citation in specs if citation.end() <= len(before)]
                    if previous and re.fullmatch(r"\s*(?:\[\d+\])?\s*[,:(]?\s*", before[previous[-1].end():]):
                        names = list(spec_names)
                    else:
                        names = [source_spec]
                ambiguous = len(names) != 1
                for number in numbers:
                    if ambiguous:
                        links.append(Link(", ".join(names) or source_spec, number,
                                          "ambiguous specification for clause"))
                    else:
                        spec = names[0]
                        version = self.cited_version(unit, specs, spec)
                        links.append(self.resolve_clause(spec, number, version))
                        assigned.add(spec)
            for match in ANNEX.finditer(unit):
                names = spec_names or (source_spec,)
                if len(names) == 1:
                    links.append(self.resolve_clause(names[0], match[1],
                                                     self.cited_version(unit, specs, names[0])))
                    assigned.add(names[0])
                else:
                    links.append(Link(", ".join(names), match[1], "ambiguous specification for annex"))
            for name in spec_names:
                if name not in assigned:
                    links.append(self.resolve_document(name, self.cited_version(unit, specs, name)))
            for match in BIB_USE.finditer(unit):
                citation = self.bibliography.get((source_spec, match[1]))
                if citation and citation[0] and citation[0] not in spec_names and citation[0] not in assigned:
                    links.append(self.resolve_document(citation[0]))
            for link in links:
                references[link] = None
        return references

    def cited_version(self, text, matches, spec):
        for match in matches:
            if self.spec_name(match) == spec and (version := SPEC_VERSION.match(text[match.end():])):
                return version[1]
        return None

    def resolve_document(self, spec, version=None):
        keys = self.by_spec.get(spec, [])
        if not keys:
            return Link(spec, "specification", "source unavailable", kind="specification")
        if version and not any(self.clauses[key]["version"] == version for key in keys):
            return Link(spec, f"version {version}", "cited version unavailable", kind="specification")
        return Link(spec, f"v{version or self.clauses[keys[0]]['version']}", "document available; clause unspecified",
                    tuple(self.by_number.get((spec, "1"), keys[:1])), "specification")

    def resolve_clause(self, spec, number, version=None):
        document = self.resolve_document(spec, version)
        if not document.locations:
            return Link(spec, number if not version else f"{number} (v{version})", document.status)
        keys = tuple(key for key in self.by_number.get((spec, number.lower()), ())
                     if not version or self.clauses[key]["version"] == version)
        if not keys:
            return Link(spec, number, "clause unavailable")
        if len(keys) > 1:
            return Link(spec, number, "duplicate clause number", keys)
        if self.clauses[keys[0]].get("status") == "void":
            return Link(spec, number, "target clause is void", keys)
        return Link(spec, number, "resolved", keys)

    def references_in(self, span):
        for line in range(span.start, span.end + 1):
            location = Span(span.clause, line, line)
            yield from ((location, link) for link in self.links.get(location, ()))

    def named_references_in(self, span):
        spec = self.clauses[span.clause]["specification"]
        text = self.quote(span)
        names = dict.fromkeys(match[1] or match[2] for match in IE_REF.finditer(text)
                              if not re.search(r"(?:^|\n)The $", text[:match.start()]))
        for name in names:
            targets = self.definition_targets(spec, name)
            if not targets:
                targets = [d for d in self.base_definitions.get((spec, name), ())
                           if d.entry == name]
            if not targets and not re.search(r"[A-Z0-9-]", name[1:]):
                continue
            if len(targets) == 1:
                status = "resolved"
            elif targets:
                status = "ambiguous named IE"
            else:
                status = "named IE declaration unavailable"
            yield Link(spec, name, status, tuple(d.span.clause for d in targets), "named IE"), targets


def flags(text):
    result = []
    if CONDITION.search(text):
        result.append("condition wording")
    if LIFECYCLE.search(text):
        result.append("state or lifecycle wording")
    return result
