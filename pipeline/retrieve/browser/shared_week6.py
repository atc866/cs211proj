"""Join shared Week 6 retrieval leads to the tree's source snapshot."""
from collections import defaultdict
import csv
import json
import re

from measurement_events import EVENT, TITLE, source_names
from source_index import Span, base


SPEC = "TS 38.331"
VERSION = "19.3.0"
MATCH_LIMIT = 4
FORMULA = re.compile(r"^(?:Inequality\b|The variables in the formula\b)", re.I)
HEADING = re.compile(r"^(?:\d+>|-- ASN1|NOTE\b|[–—]\s+)")


class SharedWeek6:
    def __init__(self, path, clauses, clause_sha256=None):
        self.format = path.suffix.lower().lstrip(".") if path else None
        self.rows = {}
        self.clauses = defaultdict(list)
        for key, row in clauses.items():
            self.clauses[row["specification"], row["version"], row["number"]].append(key)
        if not path:
            return
        with path.open(encoding="utf-8-sig", newline="") as stream:
            if self.format == "csv":
                for row in csv.DictReader(stream):
                    self.add(row["candidate_id"], row["structure"], row["parameter"], None,
                             SPEC, VERSION, row["direct_usage_clauses"].split(";"), {},
                             (), row["incoming_reference_clauses"].split(";"),
                             row["external_reference_numbers"].split(";"))
            elif self.format == "jsonl":
                for line in stream:
                    row = json.loads(line)
                    pack_hash = row.get("clause_sha256")
                    if clause_sha256 and pack_hash and clause_sha256 != pack_hash:
                        raise ValueError("Shared Week 6 packs and the tree reference different spec snapshots")
                    mentions = row["mentions"] if not clause_sha256 or pack_hash == clause_sha256 else {}
                    self.add(row["candidate_id"], row["structure"], row["field"], row["field_path"],
                             row["specification"], row["version"], row["direct_usage_clause_nums"],
                             mentions, row["outgoing_internal_references"],
                             row["incoming_reference_clause_nums"], row["external_references"])
            else:
                raise ValueError("Shared Week 6 input must be a .jsonl pack or .csv summary")

    def add(self, candidate, structure, field, path, spec, version, clauses, mentions,
            outgoing, incoming, external):
        if candidate in self.rows:
            raise ValueError(f"Repeated candidate ID in shared Week 6 input: {candidate}")
        # Keep only occurrence offsets instead of duplicating the upstream snippets.
        offsets = {number: tuple((item["start"], item["end"]) for item in values["field_occurrences"]
                                 if "start" in item) for number, values in mentions.items()}
        self.rows[candidate] = {
            "structure": structure, "field": field, "field_path": path,
            "specification": spec, "version": version,
            "clause_numbers": tuple(dict.fromkeys(num for num in clauses if num)),
            "offsets": offsets,
            "outgoing": {(ref["source_clause"], ref["target_clause"]) for ref in outgoing},
            "incoming_count": sum(bool(ref) for ref in incoming),
            "external_count": sum(bool(ref) for ref in external),
        }

    def joined(self, candidate, pack):
        row = self.rows.get(candidate)
        if not row:
            return None, "candidate_not_in_input" if self.format else "input_unavailable"
        path = pack["path"]
        if (row["structure"] != pack["structure"] or row["field"] != path.rsplit(".", 1)[-1]
                or (row["field_path"] is not None and row["field_path"] not in {
                    path, pack.get("inventory_field_path", path)})):
            return None, "candidate_identity_mismatch"
        return row, "matched"

    def resolve(self, row, number):
        keys = self.clauses[row["specification"], row["version"], number]
        return keys[0] if len(keys) == 1 else None


def occurrences(text, name, offsets=()):
    """Validate offsets against this snapshot and re-find exact tokens if necessary."""
    pattern = re.compile(r"(?<![\w-])" + re.escape(name) + r"(?![\w-])")
    verified = []
    for start, end in offsets:
        match = pattern.match(text, start)
        if match and match.end() == end:
            verified.append(text.count("\n", 0, start) + 1)
    if verified and len(verified) == len(offsets):
        return tuple(dict.fromkeys(verified))
    result = []
    for match in pattern.finditer(text):
        line = text.count("\n", 0, match.start()) + 1
        if not result or result[-1] != line:
            result.append(line)
        if len(result) == MATCH_LIMIT:
            break
    return tuple(result)


def event_code(path):
    for segment in reversed(path.split(".")):
        match = EVENT.fullmatch(base(segment))
        if match:
            return match[1].casefold()
    return None


def incompatible_event(path, title):
    selected = event_code(path)
    heading = TITLE.match(title)
    return selected is not None and heading is not None and selected != heading[1].casefold()


def surrounding_block(clause, lines, line):
    """Keep the source paragraph, table block, or compact formula with its anchor."""
    if (len(lines) <= 40 and sum(len(text) for text in lines) <= 12000
            and any(FORMULA.match(text.strip()) for text in lines)):
        return Span(clause, 1, len(lines)), "formula_block"
    here = lines[line - 1]
    if "|" in here:
        first = last = line
        while first > 1 and "|" in lines[first - 2]:
            first -= 1
        while last < len(lines) and "|" in lines[last]:
            last += 1
        while last < len(lines) and lines[last].strip().startswith(("NOTE", "Footnote")):
            last += 1
        # Keep the header and matched row for a large table.
        if last - first >= 20:
            spans = tuple(dict.fromkeys((Span(clause, first, first), Span(clause, line, line))))
            return spans, "table_header_and_matched_row"
        return Span(clause, first, last), "table_block"
    first = last = line
    while first > 1 and line - first < 4 and lines[first - 2].strip() and not HEADING.match(lines[first - 2].strip()):
        first -= 1
    while last < len(lines) and last - line < 4 and lines[last].strip() and not HEADING.match(lines[last].strip()):
        last += 1
    return Span(clause, first, last), "prose_excerpt"


def qualifier_paths(root, peers, contexts, text):
    """Accept a repeated name only if cited local names distinguish this declaration."""
    tokens = source_names(text) - {"setup", "release", "choice", "sequence", "information"}
    candidates = {peer: {name: value for name, value in contexts(peer).items() if name in tokens}
                  for peer in peers}
    own = candidates.get(root, {})
    if not own:
        return []
    unique = own.keys() - {name for peer, names in candidates.items() if peer != root for name in names}
    # A span explicitly naming a different peer's context is ambiguous even if
    # it also names a qualifier unique to the selected field.
    if any((names.keys() - own.keys()) for peer, names in candidates.items() if peer != root):
        return []
    return [(own[name][1], own[name][2]) for name in sorted(unique)
            if own[name][2]]
