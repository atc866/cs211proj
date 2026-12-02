"""Build, inspect, and export offline Week 6 evidence packs."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
from contextlib import closing
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import sys
from uuid import uuid4

from source_index import PROJECT, COND, Span, SourceIndex, TOKEN, base, flags

ROOT = Path(__file__).resolve().parent
LOOKUP = PROJECT / "pipeline/prepare/clause_index" / "output" / "lookup.sqlite"
NAS_SNAPSHOT = PROJECT / "pipeline/prepare/parsing" / "24501-j80.jsonl"
OUT = ROOT / "output"
PARENT_DEPTH = 8
PARENT_LIMIT = 24
PROSE_LIMIT = 24
LEAD_LIMIT = 8
INCOMING_LIMIT = 8
USAGE_PRIORITY = {"field mention": 0, "qualified field mention": 0, "linked field context": 1,
                  "structure context": 2, "entry context": 3}


def dump(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def digest(path):
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def read_db(path):
    return sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)


def load_lookup(path):
    with closing(read_db(path)) as db:
        metadata = json.loads(db.execute("SELECT record_json FROM metadata").fetchone()[0])
        clauses = {}
        for key, number, body, record in db.execute(
                "SELECT clause_id,clause_num,text,record_json FROM clauses ORDER BY rowid"):
            clause = json.loads(record)
            if clause["clause_num"] != number or clause["text"] != body:
                raise ValueError(f"Inconsistent Week 5 source record for {key}")
            clauses[key] = clause
        candidates = [json.loads(row[0]) for row in db.execute(
            "SELECT record_json FROM candidates ORDER BY structure,field_path,candidate_id")]
    if len(candidates) != metadata["candidate_count"] or len(clauses) != metadata["clause_count"]:
        raise ValueError("Week 5 database counts disagree with its manifest")
    return metadata, clauses, candidates


def nas_records(path):
    if path.suffix.lower() == ".jsonl":
        with path.open(encoding="utf-8-sig") as stream:
            yield from (json.loads(line) for line in stream if line.strip())
        return
    sys.path.insert(0, str(PROJECT / "pipeline/prepare/spec_helpers"))
    from s02_parse_snapshots import parse_docx

    config = {"parsing": {"heading_style_prefix": "Heading", "max_heading_level": 9,
                          "skip_before_first_match": True, "void_title_pattern": r"(?i)^\(?void\)?$"}}
    yield from parse_docx(path, config)


def add_nas(clauses, path):
    for record in nas_records(path):
        key = f"24.501:{record['clause_num']}@{record['number_occurrence']}"
        clauses[key] = dict(record, clause_id=key, specification="TS 24.501", version="19.8.0")


class PackBuilder:
    def __init__(self, source):
        self.source = source
        self.forward, self.reverse = source.structural_links()
        self.passage_ids = {}
        self.passages = []
        self.reference_ids = {}
        self.references = []
        self.annotation_ids = {}
        self.annotations = []

    def passage_id(self, span):
        if span not in self.passage_ids:
            self.passage_ids[span] = len(self.passages)
            self.passages.append([span.clause, span.start, span.end, flags(self.source.quote(span))])
        return self.passage_ids[span]

    def reference_id(self, link):
        if link not in self.reference_ids:
            self.reference_ids[link] = len(self.references)
            self.references.append(link.record())
        return self.reference_ids[link]

    def annotation_id(self, role, basis):
        key = (role, basis)
        if key not in self.annotation_ids:
            self.annotation_ids[key] = len(self.annotations)
            self.annotations.append(key)
        return self.annotation_ids[key]

    def build(self, candidate):
        spec = self.source.primary
        field = candidate["field"]
        structure = candidate["structure"]
        items, refs, issues = {}, {}, Counter()
        procedure_clauses = set()

        def add(span, role, basis=""):
            items[span, role, basis] = None

        def ref(span, link, direction="outgoing"):
            refs[span, link, direction] = None

        week5_locations = {(h["clause_id"], line) for h in candidate["hits"]
                           for line in h["declaration_lines"]}
        same_name = self.source.field_hits.get((spec, field), [])
        declarations = [(decl, record) for decl, record in same_name
                        if decl.name == structure and record["field_path"] == candidate["field_path"]
                        and record["datatype"] == candidate["datatype"]
                        and (decl.span.clause, record["line"]) in week5_locations]
        if not declarations:
            issues["field identity unresolved"] += 1
        if len({decl.span for decl, _ in declarations}) > 1:
            issues["multiple matching declaration locations"] += 1
        recovered = {(decl.span.clause, record["line"]) for decl, record in declarations}
        if missing := week5_locations - recovered:
            issues["Week 5 declaration location requires source verification"] += len(missing)
            for key, line in sorted(missing):
                add(Span(key, line, line), "lookup lead", "Week 5 structural match; Week 6 could not reconstruct this declaration")

        terms = {}
        exact_direct = len({(decl.name, record["field_path"]) for decl, record in same_name}) == 1
        for decl, record in declarations:
            span = Span(decl.span.clause, record["line"], record["end_line"])
            add(span, "declaration", f"{decl.name} → {record['field_path']}")
            add(Span(decl.span.clause, decl.span.start, decl.span.start), "declaration owner", decl.name)
            description_key = (span.clause, span.start, decl.name, record["field_path"])
            for desc in self.source.descriptions.get(description_key, ()):
                add(desc, "field description", "Unique field label inside its ASN.1 entry (release suffix can be omitted)")
            for desc in self.source.entry_context.get((decl.span, field), ()):
                add(desc, "name-only lead", "Field label occurs more than once inside the source entry")
            for condition in COND.findall(record["declaration"]):
                matches = self.source.conditions.get((span.clause, decl.entry, condition), ())
                for match in matches:
                    add(match, "conditional presence", f"Explicit Cond {condition} annotation")
                if not matches:
                    issues[f"conditional presence row unavailable ({condition})"] += 1
            for name, link_span, path, _, targets in self.forward.get(decl.span, ()):
                if path != record["field_path"] or link_span != span:
                    continue
                for target in targets:
                    add(target.span, "type declaration" if len(targets) == 1 else "type lead", name)
                    if len(targets) == 1:
                        for description in self.source.entry_intro.get((spec, target.entry), ()):
                            if target.name == target.entry or target.name.startswith(target.entry + "-r"):
                                add(description, "type context", name)
                if not targets:
                    issues[f"named type unavailable ({name})"] += 1
                elif len(targets) > 1:
                    issues[f"ambiguous named type ({name})"] += 1
            self.parents(decl, terms, add, issues)

        if declarations and exact_direct and (re.search(r"[A-Z0-9-]", field) or len(field) > 10):
            terms[field] = "field mention"
        if declarations and base(field) != field:
            if self.unique_field(base(field), ignore_release=True):
                terms[base(field)] = "qualified field mention"
            elif "." in candidate["field_path"]:
                terms[base(field)] = "qualified field mention"
        if not declarations:
            # Type or procedure mentions remain search leads without a scoped field match.
            terms[structure] = "lookup lead"

        usage = {}
        for term, role in terms.items():
            if len(term) < 4:
                continue
            for span in self.source.prose.get((spec, term), ()):
                if self.source.clauses[span.clause]["clause_num"] == "2":
                    continue
                line = self.source.quote(span)
                if role == "qualified field mention" and not self.unique_field(term, ignore_release=True):
                    parents = [base(part) for part in candidate["field_path"].split(".")[:-1]]
                    if not set(parents).issubset(TOKEN.findall(line)):
                        continue
                if line == term or line.startswith((f"{term} field descriptions", f"{term} information element", f"{term} message")):
                    continue
                if span not in usage or USAGE_PRIORITY.get(role, 4) < USAGE_PRIORITY.get(usage[span][1], 4):
                    usage[span] = (term, role)
        ranked = sorted(usage, key=lambda span: self.usage_priority(span, usage[span][1]))
        if len(ranked) > PROSE_LIMIT:
            issues["additional prose matches beyond retrieval limit"] += len(ranked) - PROSE_LIMIT
        for span in ranked[:PROSE_LIMIT]:
            term, role = usage[span]
            basis = f"Exact mention of {term}"
            if role == "qualified field mention":
                basis = f"Release suffix omitted in source mention of {term}; matched by uniqueness or enclosing field names"
            add(span, role, basis)
            if role != "lookup lead" and self.source.clauses[span.clause]["clause_num"].startswith("5."):
                procedure_clauses.add(span.clause)
                for parent in self.source.steps.get(span, ()):
                    add(parent, "enclosing procedure step", f"Numbered parent step for line {span.start}")

        declaration_set = {(d.span.clause, f["line"]) for d, f in declarations}
        leads = []
        for decl, record in same_name:
            span = Span(decl.span.clause, record["line"], record["end_line"])
            if (span.clause, span.start) not in declaration_set:
                leads.append((span, f"Same name in {decl.name} → {record['field_path']}"))
        # Recover bare mentions from Week 5 that the structure/prose indexes did not classify.
        known = {(span.clause, span.start) for span, _ in leads} | declaration_set
        for hit in candidate["hits"]:
            for line in hit["lines"]:
                span = Span(hit["clause_id"], line, line)
                if ((span.clause, line) not in known and span not in usage
                        and not any(s.clause == span.clause and s.start <= line <= s.end
                                    for s, role, _ in items if role == "field description")):
                    leads.append((span, "Exact field name only; relationship undetermined"))
        for span, basis in leads[:LEAD_LIMIT]:
            add(span, "name-only lead", basis)
        if len(leads) > LEAD_LIMIT:
            issues["additional name-only leads beyond retrieval limit"] += len(leads) - LEAD_LIMIT

        reference_sources = {span for span, role, _ in items if role not in {"name-only lead", "lookup lead", "type lead"}}
        for span in sorted(reference_sources):
            for location, link in self.source.references_in(span):
                ref(location, link)
            if not self.source.quote(span).startswith("--"):
                for link, targets in self.source.named_references_in(span):
                    ref(span, link)
                    if len(targets) == 1:
                        add(targets[0].span, "referenced IE declaration", link.target)

        linked_clauses = procedure_clauses | {span.clause for span, role, _ in items
                                             if role in {"declaration", "field description", "type declaration"}}
        incoming = [(source_span, target) for target in sorted(linked_clauses)
                    for source_span in dict.fromkeys(self.source.incoming.get(target, ()))
                    if source_span.clause != target and (target in procedure_clauses
                        or set(TOKEN.findall(self.source.quote(source_span))).intersection(terms))]
        incoming.sort(key=lambda pair: (not set(TOKEN.findall(self.source.quote(pair[0]))).intersection(terms), pair))
        for span, target in incoming[:INCOMING_LIMIT]:
            for location, link in self.source.references_in(span):
                if link.kind == "clause" and link.locations == (target,):
                    ref(location, link, "incoming")
        if len(incoming) > INCOMING_LIMIT:
            issues["additional incoming references beyond retrieval limit"] += len(incoming) - INCOMING_LIMIT

        for (origin, link, direction) in list(refs):
            if link.status != "resolved":
                issues[link.status] += 1
            elif direction == "outgoing" and link.kind == "clause":
                target = link.locations[0]
                if target == origin.clause:
                    continue
                target_lines = self.source.lines[target]
                scoped = [span for span in usage if span.clause == target]
                excerpts = sorted(scoped, key=lambda span: self.usage_priority(span, usage[span][1]))[:3]
                if not excerpts and target_lines[0]:
                    excerpts = [Span(target, 1, min(3, len(target_lines)))]
                for excerpt in excerpts:
                    add(excerpt, "referenced clause context", f"Reached from {origin.clause}, line {origin.start}")

        roles = {role for _, role, _ in items}
        if "field description" not in roles:
            issues["no scoped field description retrieved"] += 1
        if not procedure_clauses:
            issues["no linked procedure passage retrieved"] += 1
        return {
            "candidate": {k: v for k, v in candidate.items() if k != "hits"},
            "items": [[self.passage_id(span), self.annotation_id(role, basis)] for span, role, basis in items],
            "references": [[self.passage_id(span), self.reference_id(link), direction]
                           for span, link, direction in refs],
            "issues": dict(sorted(issues.items())),
            "coverage": {"declaration": "declaration" in roles, "description": "field description" in roles,
                         "procedure": bool(procedure_clauses),
                         "resolved_reference": any(link.status == "resolved" for _, link, _ in refs),
                         "unresolved_reference": any(link.status != "resolved" for _, link, _ in refs)},
        }

    def parents(self, root, terms, add, issues):
        queue = deque([(root, 0)])
        visited = {root.span}
        while queue:
            decl, depth = queue.popleft()
            terms.setdefault(decl.name, "structure context")
            if decl.entry:
                terms.setdefault(decl.entry, "entry context")
                for span in self.source.entry_intro.get((self.source.primary, decl.entry), ()):
                    add(span, "entry context", f"Description of {decl.entry}")
            for parent, child, span, path, kind in self.reverse.get(decl.span, ()):
                if parent.span not in visited and (depth >= PARENT_DEPTH or len(visited) >= PARENT_LIMIT):
                    issues["structural links beyond traversal limit"] += 1
                    continue
                add(span, "structural link", f"{parent.name} → {child} ({kind}: {path})")
                if kind == "field type":
                    self.add_parent_context(parent, span, path, add)
                field = path.rsplit(".", 1)[-1]
                if kind == "field type" and field not in {
                    "nonCriticalExtension", "criticalExtensions", "message", "setup", "release"
                }:
                    if self.unique_field(field):
                        terms.setdefault(field, "linked field context")
                    if base(field) != field and self.unique_field(base(field), ignore_release=True):
                        terms.setdefault(base(field), "linked field context")
                if parent.span not in visited:
                    visited.add(parent.span)
                    queue.append((parent, depth + 1))

    def unique_field(self, name, ignore_release=False):
        index = self.source.base_field_hits if ignore_release else self.source.field_hits
        hits = index.get((self.source.primary, name), ())
        return len({(d.name, f["field_path"]) for d, f in hits}) == 1

    def add_parent_context(self, parent, span, path, add):
        for desc in self.source.descriptions.get((span.clause, span.start, parent.name, path), ()):
            add(desc, "linked field context", f"Field description for {parent.name} → {path}")
        for condition in COND.findall(self.source.quote(span)):
            for match in self.source.conditions.get((span.clause, parent.entry, condition), ()):
                add(match, "linked field context", f"Cond {condition} on {parent.name} → {path}")

    def usage_priority(self, span, role):
        clause = self.source.clauses[span.clause]
        return (not clause["clause_num"].startswith("5."), USAGE_PRIORITY.get(role, 4),
                clause["specification"] != self.source.primary, span)


SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE metadata(report TEXT NOT NULL);
CREATE TABLE clauses(clause_id TEXT PRIMARY KEY, source TEXT NOT NULL);
CREATE TABLE passages(id INTEGER PRIMARY KEY, clause_id TEXT NOT NULL REFERENCES clauses,
                      start_line INTEGER NOT NULL, end_line INTEGER NOT NULL, flags TEXT NOT NULL);
CREATE TABLE reference_targets(id INTEGER PRIMARY KEY, target TEXT NOT NULL);
CREATE TABLE annotations(id INTEGER PRIMARY KEY, role TEXT NOT NULL, basis TEXT NOT NULL);
CREATE TABLE packs(candidate_id TEXT PRIMARY KEY, structure TEXT NOT NULL, field_path TEXT NOT NULL,
                   candidate TEXT NOT NULL, issues TEXT NOT NULL, coverage TEXT NOT NULL);
CREATE TABLE pack_passages(candidate_id TEXT NOT NULL REFERENCES packs, position INTEGER NOT NULL,
                           passage_id INTEGER NOT NULL REFERENCES passages,
                           annotation_id INTEGER NOT NULL REFERENCES annotations,
                           PRIMARY KEY(candidate_id, position)) WITHOUT ROWID;
CREATE TABLE pack_references(candidate_id TEXT NOT NULL REFERENCES packs, position INTEGER NOT NULL,
                             passage_id INTEGER NOT NULL REFERENCES passages,
                             reference_id INTEGER NOT NULL REFERENCES reference_targets,
                             direction TEXT NOT NULL, PRIMARY KEY(candidate_id, position)) WITHOUT ROWID;
"""


def write_database(db, clauses, builder, packs, report):
    with db:
        db.executescript(SCHEMA)
        db.execute("INSERT INTO metadata VALUES (?)", (dump(report),))
        db.executemany("INSERT INTO clauses VALUES (?,?)", ((key, dump(c)) for key, c in clauses.items()))
        db.executemany("INSERT INTO passages VALUES (?,?,?,?,?)",
                       ((i, c, a, b, dump(f)) for i, (c, a, b, f) in enumerate(builder.passages)))
        db.executemany("INSERT INTO reference_targets VALUES (?,?)",
                       ((i, dump(ref)) for i, ref in enumerate(builder.references)))
        db.executemany("INSERT INTO annotations VALUES (?,?,?)",
                       ((i, role, basis) for i, (role, basis) in enumerate(builder.annotations)))
        for pack in packs:
            candidate = pack["candidate"]
            key = candidate["candidate_id"]
            db.execute("INSERT INTO packs VALUES (?,?,?,?,?,?)", (
                key, candidate["structure"], candidate["field_path"], dump(candidate),
                dump(pack["issues"]), dump(pack["coverage"])))
            db.executemany("INSERT INTO pack_passages VALUES (?,?,?,?)",
                           ((key, i, *item) for i, item in enumerate(pack["items"])))
            db.executemany("INSERT INTO pack_references VALUES (?,?,?,?,?)",
                           ((key, i, *ref) for i, ref in enumerate(pack["references"])))


def make_report(lookup, metadata, clauses, candidates, builder, packs, nas):
    issues = Counter()
    coverage = Counter()
    examples = defaultdict(list)
    reference_status = Counter(ref["status"] for ref in builder.references)
    unresolved = defaultdict(set)
    for pack in packs:
        key = pack["candidate"]["candidate_id"]
        coverage.update({name: int(value) for name, value in pack["coverage"].items()})
        for issue in pack["issues"]:
            category = issue.split(" (", 1)[0]
            issues[category] += 1
            if len(examples[category]) < 5:
                examples[category].append(key)
        for _, index, _ in pack["references"]:
            if builder.references[index]["status"] != "resolved":
                unresolved[index].add(key)
    grouped = [
        dict(builder.references[index], affected_packs=len(keys), examples=sorted(keys)[:5])
        for index, keys in sorted(unresolved.items(), key=lambda item: (
            -len(item[1]), builder.references[item[0]]["specification"], builder.references[item[0]]["target"]))
    ]
    source_counts = Counter(f"{c['specification']} v{c['version']}" for c in clauses.values())
    return {
        "candidate_count": len(candidates), "pack_count": len(packs),
        "clause_sha256": metadata.get("clause_sha256"),
        "week5_match_counts": metadata["status_counts"], "packs_with": dict(coverage),
        "shared_passages": len(builder.passages), "unique_reference_targets_by_status": dict(reference_status),
        "packs_with_issue": dict(issues), "example_ids_by_issue": dict(examples),
        "unresolved_references": grouped,
        "sources": {"clauses_by_specification": dict(source_counts),
                    "week5_database": lookup.name, "week5_database_sha256": digest(lookup),
                    "primary_clause_sha256": metadata["clause_sha256"],
                    "nas_word_source": nas.name if nas else None,
                    "nas_word_source_sha256": digest(nas) if nas else None},
        "retrieval_limits": {"parent_depth": PARENT_DEPTH, "parents_per_root": PARENT_LIMIT,
                             "prose_per_pack": PROSE_LIMIT, "name_only_leads_per_pack": LEAD_LIMIT,
                             "incoming_per_pack": INCOMING_LIMIT, "referenced_clause_hops": 1},
    }


def publish(database, out, html, report_text):
    lock = out / ".publish-lock"
    lock.mkdir()
    previous = {}
    try:
        for name, content in (("evidence.html", html), ("coverage_report.json", report_text)):
            current = out / name
            previous[current] = current.read_bytes() if current.exists() else None
            current.write_text(content, encoding="utf-8")
        # Publish the database last. SQLite commits the backup as a single
        # transaction and does not need to replace the existing Windows file.
        current = out / "evidence.sqlite"
        if current.exists():
            with closing(read_db(database)) as source, closing(sqlite3.connect(current)) as target:
                source.backup(target)
        else:
            database.rename(current)
    except (OSError, sqlite3.Error):
        for current, content in previous.items():
            if content is not None:
                current.write_bytes(content)
            else:
                current.unlink(missing_ok=True)
        raise
    finally:
        lock.rmdir()


def build(lookup, out, nas=None, pilot=False):
    metadata, clauses, candidates = load_lookup(lookup)
    if nas:
        add_nas(clauses, nas)
    source = SourceIndex(clauses, metadata["specification"])
    builder = PackBuilder(source)
    if pilot:
        examples = {
            ("AffectedCarrierFreq-r16", "carrierFreq-r16"),
            ("SecurityAlgorithmConfig", "cipheringAlgorithm"),
            ("ApplicabilityInfoReport-r19", "applicabilityInfoReportId-r19.csi-ReportConfigId-r19"),
        }
        name_only = next(c for c in candidates if c["status"] == "name matches only")
        candidates = [c for c in candidates if (c["structure"], c["field_path"]) in examples
                      or c["candidate_id"] == name_only["candidate_id"]]
    packs = [builder.build(candidate) for candidate in candidates]
    report = make_report(lookup, metadata, clauses, candidates, builder, packs, nas)
    out.mkdir(parents=True, exist_ok=True)
    staging = out / f".build-{uuid4().hex}"
    staging.mkdir()
    database = staging / "evidence.sqlite"
    try:
        with closing(sqlite3.connect(database)) as db:
            write_database(db, clauses, builder, packs, report)
        payload = dump({"report": report, "clauses": clauses, "passages": builder.passages,
                        "reference_targets": builder.references, "annotations": builder.annotations,
                        "packs": packs}).replace("<", "\\u003c")
        template = (ROOT / "evidence_template.html").read_text(encoding="utf-8")
        html = template.replace("__EVIDENCE_DATA__", payload)
        report_text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        publish(database, out, html, report_text)
    finally:
        for name in ("evidence.sqlite", "evidence.sqlite-journal"):
            (staging / name).unlink(missing_ok=True)
        staging.rmdir()
    print(f"Built {len(packs):,} packs with {len(builder.passages):,} shared passages in {out}")


def export_pack(db, key):
    pack = db.execute("SELECT candidate,issues,coverage FROM packs WHERE candidate_id=?", (key,)).fetchone()
    if not pack:
        raise ValueError(f"Unknown candidate ID: {key}")
    candidate, issues, coverage = map(json.loads, pack)
    clauses = {}

    def passage(clause_id, start, end, flags_json):
        if clause_id not in clauses:
            clause = json.loads(db.execute("SELECT source FROM clauses WHERE clause_id=?", (clause_id,)).fetchone()[0])
            clauses[clause_id] = (clause, clause["text"].split("\n"))
        clause, lines = clauses[clause_id]
        return {"specification": clause["specification"], "version": clause["version"], "clause_id": clause_id,
                "clause_number": clause["clause_num"], "clause_title": clause["clause_title"],
                "start_line": start, "end_line": end, "text": "\n".join(lines[start - 1:end]),
                "flags": json.loads(flags_json)}

    items = [
        dict(passage(c, a, b, f), role=role, basis=basis)
        for c, a, b, f, role, basis in db.execute(
            "SELECT clause_id,start_line,end_line,flags,role,basis FROM pack_passages "
            "JOIN passages p ON passage_id=p.id JOIN annotations a ON annotation_id=a.id "
            "WHERE candidate_id=? ORDER BY position", (key,))
    ]
    refs = [
        dict(json.loads(target), direction=direction, source=passage(c, a, b, f))
        for c, a, b, f, target, direction in db.execute(
            "SELECT p.clause_id,p.start_line,p.end_line,p.flags,r.target,x.direction FROM pack_references x "
            "JOIN passages p ON x.passage_id=p.id JOIN reference_targets r ON x.reference_id=r.id "
            "WHERE candidate_id=? ORDER BY x.position", (key,))
    ]
    return {"candidate": candidate, "coverage": coverage, "issues": issues, "passages": items, "references": refs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    rebuild = commands.add_parser("build")
    rebuild.add_argument("--lookup", type=Path, default=LOOKUP)
    rebuild.add_argument("--out", type=Path, default=OUT)
    rebuild.add_argument("--nas-snapshot", type=Path, default=NAS_SNAPSHOT if NAS_SNAPSHOT.is_file() else None,
                         help="Local TS 24.501 v19.8.0 parsed JSONL source")
    rebuild.add_argument("--nas-docx", type=Path, help="Optional TS 24.501 v19.8.0 Word source override")
    rebuild.add_argument("--skip-nas", action="store_true")
    rebuild.add_argument("--pilot", action="store_true", help="Build four pilot records in a separate folder")
    query = commands.add_parser("query")
    query.add_argument("search")
    query.add_argument("--out", type=Path, default=OUT)
    export = commands.add_parser("export")
    export.add_argument("candidate_id")
    export.add_argument("--out", type=Path, default=OUT)
    export.add_argument("--file", type=Path, help="Write UTF-8 JSON to a file")
    args = parser.parse_args()
    if args.command == "build":
        out = ROOT / "pilot_output" if args.pilot and args.out == OUT else args.out
        build(args.lookup, out, None if args.skip_nas else (args.nas_docx or args.nas_snapshot), args.pilot)
        return
    with closing(read_db(args.out / "evidence.sqlite")) as db:
        if args.command == "query":
            for key, structure, field in db.execute(
                    "SELECT candidate_id,structure,field_path FROM packs "
                    "WHERE instr(lower(structure || ' ' || field_path || ' ' || candidate_id), lower(?)) > 0 "
                    "ORDER BY structure,field_path LIMIT 50", (args.search,)):
                print(f"{key}\t{structure}\t{field}")
        else:
            try:
                pack = export_pack(db, args.candidate_id)
            except ValueError as error:
                parser.error(str(error))
            output = json.dumps(pack, ensure_ascii=not args.file, indent=2) + "\n"
            if args.file:
                args.file.write_text(output, encoding="utf-8")
            else:
                print(output, end="")


if __name__ == "__main__":
    main()
