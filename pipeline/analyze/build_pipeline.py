#!/usr/bin/env python3
"""Build sparse, path-aware Week 7 retrieval and weakness-screening artifacts.

Uses only the standard library and the tracked Week 4/5 source artifacts.
Classifications are deterministic project-rule assignments; weakness findings
remain screening candidates, not confirmed defects.
"""
from __future__ import annotations
import argparse
import csv
import gzip
import hashlib
import json
import math
import re
import sqlite3
import shutil
from collections import Counter, defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INVENTORY = ROOT / "data" / "inventory" / "parameters.json"
DEFAULT_LOOKUP = ROOT / "pipeline/prepare/clause_index" / "output" / "lookup.sqlite"
DEFAULT_OUT = Path(__file__).resolve().parent / "output"
WORD = re.compile(r"[A-Za-z][A-Za-z0-9-]*")
VERSION = re.compile(r"-(?:r\d+|v\d{3,4})$", re.I)
BOUNDARY_CHARS = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-")
INFLUENCE = re.compile(r"\b(if|when|unless|then|otherwise|ignore|shall|must|only|present|absent|provided|before|after|until|while|trigger|release|apply|applies)\b", re.I)
COUSE_EXCLUDE = {"setup","release","spare1","spare2","spare3","spare4","spare5","spare6","spare7","criticalExtensions","criticalExtensionsFuture","c1","c2","nothing"}
# Bare natural-language/ASN.1 choice labels create widespread accidental
# co-use hits. Exact versioned names remain eligible; only these bare aliases
# are suppressed in procedure and pair screening.
LOW_INFORMATION_ALIASES = {"one","two","three","four","five","six","seven","eight","nine","ten",
    "start","end","value","time","list","type","id","name","number","other","none","null"}

def skip_co_use_alias(term):
    return term in COUSE_EXCLUDE or term in LOW_INFORMATION_ALIASES

OP_CUES = {
    "timer": 3, "period": 2, "periodicity": 3, "offset": 3, "trigger": 3,
    "prohibit": 3, "schedule": 3, "monitoring": 2, "monitor": 2,
    "searchspace": 2, "request": 2, "activation": 2, "deactivation": 2,
    "reconfiguration": 2, "reestablish": 2, "reestablishment": 2,
    "release": 2, "addmod": 2,
    "sequence": 2, "state": 2, "condition": 2, "procedure": 2,
    "start": 2, "stop": 2, "end": 2, "switch": 2, "hopping": 2,
    "slot": 1, "occasion": 2, "reporting": 2,
    "mapping": 2, "enabled": 1, "disabled": 1, "cause": 1,
    "time": 2, "periodic": 2,
}
FUNC_CUES = {
    "identifier": 3, "identity": 2, "resource": 3, "list": 2,
    "capability": 3, "measurement": 2, "quantity": 2, "frequency": 2,
    "location": 2, "algorithm": 2, "key": 2, "cell": 2, "band": 2,
    "signal": 2, "information": 1, "bitmap": 2, "value": 1,
    "name": 1, "type": 1, "index": 2, "number": 1, "reportquantity": 3,
    "servingcell": 2, "beam": 2, "rsrp": 2, "ssb": 2, "csi": 1,
}
STOPWORDS = set("a an and are as at be by for from in into is it of on or that the this to with if when shall will may can does used use field ie information parameter value optional present absent choice sequence enumerated integer null octet string setuprelease".split())

def clean_tokens(text):
    return [x.lower() for x in WORD.findall(text or "") if len(x) > 2 and x.lower() not in STOPWORDS]

def aliases_for(field):
    out = {field}
    base = VERSION.sub("", field)
    if len(base) >= 4:
        out.add(base)
    return out

def load_candidates(path):
    inv = json.loads(path.read_text(encoding="utf-8"))
    pool = inv.get("evidence_pool", {})
    candidates = inv.get("candidates", [])
    return inv, pool, candidates

def load_clauses(path):
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    out = {}
    for row in con.execute("SELECT clause_id,clause_num,text,record_json FROM clauses"):
        meta = json.loads(row["record_json"])
        out[row["clause_num"]] = {"clause_id": row["clause_id"], "text": row["text"],
                                   "title": meta.get("clause_title", ""), "level": meta.get("level")}
    con.close()
    return out

def candidate_paths(c):
    paths = []
    je = c.get("json_enrichment") or {}
    for match in je.get("matched_records", []):
        for path in match.get("matching_paths", []):
            p = [str(x) for x in path if x]
            if p:
                paths.append(p)
    for path in je.get("matching_paths", []):
        if path:
            paths.append([str(x) for x in path if x])
    # Added message/variable records may have no JSON path. Preserve their
    # Markdown/index hierarchy as an explicitly weaker fallback path.
    fp = [x for x in (c.get("field_path") or c.get("field", "")).split(".") if x]
    fallback = [c.get("source_entry", ""), c.get("structure", ""), *fp]
    fallback = list(dict.fromkeys(str(x) for x in fallback if x))
    if fallback and fallback not in paths:
        paths.append(fallback)
    unique = []
    for p in paths:
        if p not in unique:
            unique.append(p)
    return unique

def exact_context_description(c, pool, all_field_names, all_field_aliases):
    je = c.get("json_enrichment") or {}
    desc = je.get("description", "").strip()
    if desc and je.get("description_status") == "source-scoped description":
        return desc, "source-scoped JSON definition"
    # Use a possible JSON definition only when its occurrence-specific
    # container exactly identifies this candidate's containing type.
    for match in je.get("matched_records", []):
        for record in match.get("definition_candidates", []):
            if record.get("container") == c.get("structure") and record.get("definition"):
                return record["definition"].strip(), "unique exact-container JSON definition"
    # Inventory entry contexts contain field-description tables. Extract a
    # definition only when this row's exact field label starts a table row.
    names = {c.get("field", ""), VERSION.sub("", c.get("field", ""))}
    names.discard("")
    for eid in c.get("evidence", []):
        ev = pool.get(eid, {})
        if ev.get("kind") != "entry_context":
            continue
        lines = (ev.get("text", "")).splitlines()
        for i, line in enumerate(lines):
            stripped = line.strip().strip("`").strip()
            label = next((n for n in sorted(names, key=len, reverse=True)
                          if stripped == n or stripped.startswith(n + " ")), None)
            if not label:
                continue
            first = stripped[len(label):].strip(" :|`\t")
            chunks = [first] if first else []
            for nxt in lines[i+1:i+12]:
                s = nxt.strip().strip("`").strip()
                if not s:
                    if chunks:
                        break
                    continue
                if re.match(r"^(?:Conditional Presence|ASN1START|ASN1STOP|[A-Z][A-Za-z0-9 -]{2,} information element)$", s):
                    break
                # A new field-description label is a stop marker.
                tokens = s.split(None, 1)
                if tokens and tokens[0].strip("`|:") not in {"Value", "The", "If", "When", "This", "For", "An", "A", "In", "It", "Otherwise", "NOTE:", "Network", "UE"}:
                    tok = tokens[0].strip("`|:")
                    if tok in all_field_names or VERSION.sub("", tok) in all_field_aliases:
                        break
                chunks.append(s)
            text = " ".join(x for x in chunks if x).strip()
            if len(text) >= 25:
                return text, "exact field label in associated description context"
    return "", "no field-scoped description"

def declaration_evidence(c,pool):
    for eid in c.get("evidence",[]):
        ev=pool.get(eid,{})
        if ev.get("kind")=="declaration":
            text=(ev.get("text") or "").strip()
            if c.get("field") in text: return text
    return ""

def value_domain(declaration,datatype):
    if not declaration:return ""
    patterns=(r"ENUMERATED\s*\{([^}]+)\}",r"INTEGER\s*\(([^)]+)\)",
              r"BIT\s+STRING\s*\(([^)]+)\)",r"OCTET\s+STRING\s*\(([^)]+)\)")
    for pat in patterns:
        m=re.search(pat,declaration,re.I)
        if m:return re.sub(r"\s+"," ",m.group(1).strip())
    return datatype or ""

def classify_parameter(c, description):
    # Exclude container names: a parameter under an RRCReconfiguration
    # structure is not automatically operational because of its parent.
    full = (c.get("field", "") + " " + description)
    def words(value):
        value = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", value)
        return re.findall(r"[A-Za-z]+|\d+", value.lower())
    tokens = words(full)
    def has_cue(cue):
        phrase = words(cue.replace("-", " "))
        key = "".join(phrase)
        return any("".join(tokens[i:i+width]) == key
                   for width in range(1, min(3, len(tokens))+1)
                   for i in range(len(tokens)-width+1))
    op_hits = [cue for cue in OP_CUES if has_cue(cue)]
    fu_hits = [cue for cue in FUNC_CUES if has_cue(cue)]
    op = sum(OP_CUES[cue] for cue in op_hits)
    fu = sum(FUNC_CUES[cue] for cue in fu_hits)
    # Definition prose is more informative than the ASN.1 representation type.
    if description:
        if re.search(r"\b(controls?|triggers?|timing|periodicity|offset|prohibit|procedure|sequence|monitoring occasion|shall ignore|release|re-establish)\b", description, re.I):
            op += 2
        if re.search(r"\b(identif(y|ies)|identifier|resource(s)?|capabilit(y|ies)|measurement(s)?|location|frequency|algorithm|key|cell identity|signal)\b", description, re.I):
            fu += 2
        confidence_base = "medium"
    else:
        confidence_base = "low"
    # ``supportedMaxAperiodic...`` names a capability quantity. Do not read
    # the substring "period" inside "aperiodic" as timing evidence.
    if tokens and tokens[0] in {"supported", "support", "supports"} and any(x in tokens for x in ("max", "maximum", "number", "quantity", "capability")):
        fu += 4
        fu_hits.append("supported capability/count override")
        op = max(0, op - 3)
    # Functional covers fields that identify, describe, select, or carry a
    # capability, resource, measurement, or configuration value. Operational
    # covers execution, timing, conditions, procedures, states, and control.
    # When cues tie or are absent, use Functional: ASN.1 information elements
    # usually encode data/configuration, while operational requires positive
    # evidence that a field governs behavior or procedure.
    if op > fu:
        return "Operational", confidence_base, "operational role cues outweigh functional cues", ";".join(op_hits), ";".join(fu_hits)
    if fu > op:
        return "Functional", confidence_base, "functional role cues outweigh operational cues", ";".join(op_hits), ";".join(fu_hits)
    return "Functional", "defaulted", "default: data/configuration field; no stronger operational evidence", ";".join(op_hits), ";".join(fu_hits)

class Aho:
    """Compact exact-token multi-pattern matcher."""
    def __init__(self, patterns):
        self.nodes = [{"next": {}, "fail": 0, "out": []}]
        for p in patterns:
            if not p:
                continue
            state = 0
            for ch in p:
                nxt = self.nodes[state]["next"].get(ch)
                if nxt is None:
                    nxt = len(self.nodes)
                    self.nodes[state]["next"][ch] = nxt
                    self.nodes.append({"next": {}, "fail": 0, "out": []})
                state = nxt
            self.nodes[state]["out"].append(p)
        q = deque(self.nodes[0]["next"].values())
        while q:
            s = q.popleft()
            for ch, nxt in self.nodes[s]["next"].items():
                q.append(nxt)
                fail = self.nodes[s]["fail"]
                while fail and ch not in self.nodes[fail]["next"]:
                    fail = self.nodes[fail]["fail"]
                self.nodes[nxt]["fail"] = self.nodes[fail]["next"].get(ch, 0)
                self.nodes[nxt]["out"].extend(self.nodes[self.nodes[nxt]["fail"]]["out"])

    def scan(self, text):
        state = 0
        found = defaultdict(list)
        for i, ch in enumerate(text):
            while state and ch not in self.nodes[state]["next"]:
                state = self.nodes[state]["fail"]
            state = self.nodes[state]["next"].get(ch, 0)
            for pat in self.nodes[state]["out"]:
                start = i - len(pat) + 1
                end = i + 1
                if start < 0:
                    continue
                if start and text[start-1] in BOUNDARY_CHARS:
                    continue
                if end < len(text) and text[end] in BOUNDARY_CHARS:
                    continue
                found[pat].append((start, end))
        return found

def path_records(candidates):
    paths_by_candidate = {}
    membership = defaultdict(set)
    graph_edges = set()
    rows = []
    for c in candidates:
        cid = c["candidate_id"]
        paths = candidate_paths(c)
        paths_by_candidate[cid] = paths
        for p in paths:
            path_id = hashlib.sha1(("/".join(p) + "|" + cid).encode()).hexdigest()[:14]
            for i, node in enumerate(p):
                membership[("/".join(p[:i+1]))].add(cid)
                if i:
                    graph_edges.add((p[i-1], node, "contains"))
            rows.append({"candidate_id": cid, "path_id": path_id, "path": p,
                         "root": p[0], "parent": p[-2] if len(p)>1 else "",
                         "path_basis": "matched JSON containment" if (c.get("json_enrichment") or {}).get("matched_records") else "inventory fallback"})
    return paths_by_candidate, membership, graph_edges, rows

def write_csv(path, fieldnames, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore", lineterminator="\n")
        w.writeheader(); w.writerows(rows)

PROCEDURE_STEP = re.compile(r"(?m)^(\d+)>\s*")
BRANCH_CONDITION = re.compile(r"^(?:if\b|when\b|unless\b|upon\b|in case\b|otherwise\b|else\b)", re.I)
ELSE_BRANCH = re.compile(r"^(?:otherwise\b|else\b)", re.I)
JOINED_GUARD = re.compile(r"(?:[,;]\s*)?(?:or|and)\s*$", re.I)


def procedure_step_index(text):
    """Index numbered steps and their indentation parents in one clause."""
    matches = list(PROCEDURE_STEP.finditer(text))
    steps = []
    stack = []
    children = defaultdict(list)
    for index, match in enumerate(matches):
        level = int(match[1])
        while stack and steps[stack[-1]]["level"] >= level:
            steps[stack.pop()]["end"] = match.start()
        parent = stack[-1] if stack and steps[stack[-1]]["level"] == level - 1 else None
        if parent is None and level > 1:
            for open_step in stack:
                steps[open_step]["end"] = match.start()
            stack.clear()
        line_end = text.find("\n", match.end())
        if line_end < 0:
            line_end = len(text)
        body = text[match.end():line_end].strip()
        steps.append({"start": match.start(), "end": len(text), "level": level,
                      "parent": parent, "body": body,
                      "condition": bool(BRANCH_CONDITION.match(body))})
        if parent is not None:
            children[parent].append(len(steps) - 1)
        stack.append(len(steps) - 1)
    return steps, children


def alternative_guard(previous, current):
    if not previous["condition"] or not current["condition"]:
        return False
    return bool(ELSE_BRANCH.match(current["body"]) or JOINED_GUARD.search(previous["body"]))


def quote_window(text, start, end, steps=None, children=None, before=360, after=760):
    """Return a complete enclosing condition chain, including its else actions.

    The old character window could end immediately after a numbered marker
    (for example ``1>``), dropping the following ``else:`` text and its actions.
    Procedure evidence is now expanded to the full indentation block for the
    enclosing guard and all directly chained else/else-if alternatives.
    """
    if steps:
        index = next((i for i in range(len(steps) - 1, -1, -1)
                      if steps[i]["start"] <= start < steps[i]["end"]), None)
        if index is not None:
            path = []
            current = index
            while current is not None:
                path.append(current)
                current = steps[current]["parent"]
            path.reverse()
            guards = [i for i in path if steps[i]["condition"]]
            root = guards[0] if guards else index
            parent = steps[root]["parent"]
            siblings = children.get(parent, []) if parent is not None else [
                i for i, step in enumerate(steps) if step["parent"] is None]
            position = siblings.index(root)
            first = position
            while first > 0 and alternative_guard(steps[siblings[first - 1]], steps[siblings[first]]):
                first -= 1
            last = first
            while last + 1 < len(siblings) and alternative_guard(
                    steps[siblings[last]], steps[siblings[last + 1]]):
                last += 1
            lo = steps[siblings[first]]["start"]
            hi = steps[siblings[last]]["end"]
            # Some source clauses encode a branch with a numbered continuation
            # marker at the boundary (for example ``3> else:\n4>``). Include
            # that continuation's complete indexed block so excerpts never
            # present a numbered marker without its instruction.
            while True:
                excerpt = text[lo:hi]
                marker = re.search(r"(?m)^[ \t]*(\d+)>[ \t]*$", excerpt.rstrip())
                if not marker:
                    break
                absolute_line_start = lo + marker.start(1)
                next_step = next((step for step in steps
                                  if step["start"] == absolute_line_start), None)
                if next_step is None or next_step["end"] <= hi:
                    break
                hi = next_step["end"]
            excerpt = text[lo:hi].strip()
            if re.search(r"(?m)^[ \t]*\d+>[ \t]*$", excerpt):
                # The source parser can contain unusual nested numbering that
                # makes a local block boundary ambiguous. Preserve the entire
                # source clause in that case rather than publish a dangling
                # step marker or a truncated if/else branch.
                return text.strip()
            return excerpt

    # Non-numbered text still gets a bounded exact-source excerpt.
    lo = max(0, start - before)
    hi = min(len(text), end + after)
    excerpt = text[lo:hi].strip()
    return text.strip() if re.search(r"(?m)^[ \t]*\d+>[ \t]*$", excerpt) else excerpt

def stable_id(prefix, value):
    return prefix.upper()+"-"+hashlib.sha1(value.encode("utf-8")).hexdigest()[:12]

def shared_branch_paths(paths_a, paths_b):
    out=set()
    for p1 in paths_a:
        for p2 in paths_b:
            n=0
            for x,y in zip(p1,p2):
                if x!=y: break
                n+=1
            if n>=2: out.add("/".join(p1[:n]))
    return out

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--inventory", type=Path, default=DEFAULT_INVENTORY)
    ap.add_argument("--lookup", type=Path, default=DEFAULT_LOOKUP)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--top-k", type=int, default=8)
    ap.add_argument("--indexed-only", action="store_true",
                    help="restrict processing to the original 899 indexed Week 4 records")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    stale_unresolved = args.out / "unresolved_candidates.csv"
    if stale_unresolved.exists(): stale_unresolved.unlink()
    inventory, pool, candidates = load_candidates(args.inventory)
    full_candidate_count = len(candidates)
    indexed_candidate_count = sum(bool(c.get("indexed_candidate")) for c in candidates)
    if args.indexed_only:
        candidates = [c for c in candidates if c.get("indexed_candidate")]
    clauses = load_clauses(args.lookup)
    procedure_steps = {
        num: procedure_step_index(clause["text"])
        for num, clause in clauses.items()
        if str(num).startswith(("5.", "11."))
    }

    # Candidate name aliases and type/path labels are indexed once, then every
    # clause is scanned once with Aho-Corasick rather than per-candidate scans.
    term_to_candidates = defaultdict(set)
    term_roles = defaultdict(set)
    for c in candidates:
        for alias in aliases_for(c.get("field", "")):
            term_to_candidates[alias].add(c["candidate_id"]); term_roles[alias].add("field")
        for term in (c.get("structure", ""), c.get("source_entry", "")):
            if len(term) >= 4:
                term_to_candidates[term].add(c["candidate_id"]); term_roles[term].add("container")
    patterns = set(term_to_candidates)
    matcher = Aho(patterns)
    clause_hits = {}
    for num, clause in clauses.items():
        clause_hits[num] = matcher.scan(clause["text"])
    parent_clause_hits=defaultdict(list)
    for num, terms in clause_hits.items():
        for term, spans in terms.items():
            if "container" in term_roles[term]:
                parent_clause_hits[term].append((num,spans))

    # Paths encode every JSON occurrence available, while fallback paths remain
    # explicitly weaker. They serve top-down parent/child queries.
    cpaths, path_members, graph_edges, path_rows = path_records(candidates)
    path_rows_json = args.out / "containment_paths.jsonl"
    with path_rows_json.open("w", encoding="utf-8") as f:
        for row in path_rows: f.write(json.dumps(row, ensure_ascii=False)+"\n")
    parent_edges = []
    by_type = defaultdict(list)
    for c in candidates: by_type[c.get("structure", "")].append(c)
    for p in candidates:
        dtype = (p.get("datatype") or "").strip()
        if dtype in by_type:
            for child in by_type[dtype]:
                parent_edges.append({"parent_candidate_id": p["candidate_id"], "child_candidate_id": child["candidate_id"],
                                     "parent_field": p["field"], "child_field": child["field"],
                                     "edge_basis": "named composite datatype equals child containing structure"})
    write_csv(args.out / "parent_child_edges.csv",
              ["parent_candidate_id","child_candidate_id","parent_field","child_field","edge_basis"], parent_edges)

    # Extract direct field-specific descriptions and produce category drafts.
    descs = {}; declarations={};domains={}; classifications = []
    all_field_names={c.get("field", "") for c in candidates}
    all_field_aliases={VERSION.sub("", x) for x in all_field_names}
    for c in candidates:
        desc, basis = exact_context_description(c, pool, all_field_names, all_field_aliases)
        descs[c["candidate_id"]] = (desc, basis)
        declaration=declaration_evidence(c,pool);declarations[c["candidate_id"]]=declaration
        domains[c["candidate_id"]]=value_domain(declaration,c.get("datatype",""))
        category, confidence, class_basis, op_hits, fu_hits = classify_parameter(c, desc)
        scope = "indexed" if c.get("indexed_candidate") else "supporting/message/variable candidate; included in expanded scope"
        classifications.append({"candidate_id": c["candidate_id"], "field": c.get("field"),
            "structure": c.get("structure"), "field_path": c.get("field_path"), "datatype": c.get("datatype"),
            "primary_category": category,
            "confidence": confidence, "classification_basis": class_basis,
            "operational_cues": op_hits, "functional_cues": fu_hits,
            "description_basis": basis, "purpose_evidence": desc[:800], "scope_status": scope,
            "asn1_declaration": declaration, "value_domain":domains[c["candidate_id"]],
            "classification_status": "Automatically classified under project rule"})
    write_csv(args.out / "candidate_classifications.csv", list(classifications[0]), classifications)
    for cat, filename in (("Functional","functional_candidates.csv"),("Operational","operational_candidates.csv")):
        subset = [r for r in classifications if r["primary_category"] == cat]
        write_csv(args.out / filename, list(classifications[0]), subset)
    classification_by_id={r["candidate_id"]:r for r in classifications}

    # Relevant snippets: direct field definitions/usages rank first, then
    # parents/branch roots. At most top_k chunks are retained per parameter.
    evidence_by_candidate = defaultdict(list)
    clause_names_by_candidate = defaultdict(set)
    candidate_by_id = {c["candidate_id"]: c for c in candidates}
    for num, terms in clause_hits.items():
        text = clauses[num]["text"]
        for term, spans in terms.items():
            role = "field" if "field" in term_roles[term] else "container"
            if role == "container" and len(term_to_candidates[term]) > 100:
                continue
            for cid in term_to_candidates[term]:
                c = candidate_by_id[cid]
                exact = term == c.get("field")
                base = VERSION.sub("", c.get("field", "")) == term
                if role == "field":
                    rank = 15 if exact else 11 if base else 8
                    kind = "direct_field_usage" if num != c.get("clause") else "definition_or_direct_usage"
                    if str(num).startswith(("5.","11.")): rank += 3
                    if str(num).startswith("6.") and num == c.get("clause"): rank += 3
                else:
                    rank = 3
                    kind = "container_or_branch_context"
                    if str(num).startswith(("5.","11.")): rank += 3
                    if term == c.get("source_entry"): rank += 1
                # If the paragraph also contains a path ancestor, boost only
                # this candidate's branch-scoped evidence.
                for p in cpaths[cid]:
                    if any(a in terms for a in p[:-1]):
                        rank += 1.5; break
                for start,end in spans[:3]:
                    lo=max(0,start-300); hi=min(len(text),end+500)
                    indexed_steps=procedure_steps.get(num)
                    snippet=(quote_window(text,start,end,steps=indexed_steps[0],children=indexed_steps[1])
                             if indexed_steps else text[lo:hi].strip())
                    evidence_by_candidate[cid].append({"clause": num, "clause_title": clauses[num]["title"],
                        "kind": kind, "matched_term": term, "match_start": start,
                        "score": round(rank,2), "quote": snippet})
                    clause_names_by_candidate[cid].add(num)
    # Ensure the inventory's declared clause/context is represented when the
    # clause exists even if a suffix alias did not match.
    for c in candidates:
        cid=c["candidate_id"]; num=str(c.get("clause", ""))
        # Add a small number of contexts from the containing branch/root. This
        # is what lets a child parameter retrieve a parent procedure clause
        # even where the procedure names only the parent IE.
        branch_terms=[]
        for p in cpaths[cid]:
            for term in (p[-2] if len(p)>1 else "", p[0], c.get("structure", ""), c.get("source_entry", "")):
                if term and term not in branch_terms: branch_terms.append(term)
        parent_candidates=[]
        for term in branch_terms[:10]:
            for pnum,spans in parent_clause_hits.get(term,[]):
                score=8 if pnum==num else 6 if str(pnum).startswith(("5.","11.")) else 3
                parent_candidates.append((score,pnum,term,spans))
        parent_candidates.sort(key=lambda x:(-x[0],x[1],x[2]))
        added=0
        for score,pnum,term,spans in parent_candidates:
            if added>=4: break
            if any(x["clause"]==pnum and x["matched_term"]==term for x in evidence_by_candidate[cid]): continue
            ptext=clauses[pnum]["text"]
            start,end=spans[0]
            indexed_steps=procedure_steps.get(pnum)
            evidence_by_candidate[cid].append({"clause":pnum,"clause_title":clauses[pnum]["title"],"kind":"parent_branch_context",
                "matched_term":term,"match_start":start,"score":score,
                "quote":quote_window(ptext,start,end,steps=indexed_steps[0],children=indexed_steps[1]) if indexed_steps
                        else ptext[max(0,start-350):min(len(ptext),end+500)].strip()})
            added+=1
        if num in clauses and not any(x["clause"]==num and x["kind"] in ("definition_or_direct_usage","direct_field_usage") for x in evidence_by_candidate[cid]):
            text=clauses[num]["text"]; term=c.get("structure") or c.get("field", ""); pos=text.find(term) if term else -1
            if pos>=0:
                indexed_steps=procedure_steps.get(num)
                evidence_by_candidate[cid].append({"clause":num,"clause_title":clauses[num]["title"],"kind":"declared_definition_clause",
                    "matched_term":term,"match_start":pos,"score":7,
                    "quote":quote_window(text,pos,pos+len(term),steps=indexed_steps[0],children=indexed_steps[1]) if indexed_steps
                            else text[max(0,pos-250):pos+700].strip()})
    evidence_path = args.out / "evidence_packs.jsonl"
    topk_map = {}
    with evidence_path.open("w", encoding="utf-8") as f:
        for c in candidates:
            cid=c["candidate_id"]
            # Deduplicate repeated hits from aliases within the same clause.
            best={}
            for h in evidence_by_candidate[cid]:
                key=(h["clause"],h["kind"],h["matched_term"])
                if key not in best or h["score"]>best[key]["score"]: best[key]=h
            chosen=sorted(best.values(),key=lambda x:(-x["score"],x["clause"],x["match_start"]))[:args.top_k]
            paths=cpaths[cid]
            pack={"candidate_id":cid,"field":c.get("field"),"structure":c.get("structure"),"field_path":c.get("field_path"),
                "datatype":c.get("datatype"),"primary_category":classification_by_id[cid]["primary_category"],
                "containment_paths":paths,"top_k":chosen,
                "source_clause":c.get("clause"),"source_entry":c.get("source_entry"),
                "description":descs[cid][0],"description_basis":descs[cid][1],
                "use_clause_count":len(clause_names_by_candidate[cid]),
                "note":"Retrieved context is evidence for review; a field-name hit is not proof of behavior or concurrency."}
            topk_map[cid]=chosen
            f.write(json.dumps(pack,ensure_ascii=False)+"\n")

    # Per-candidate procedure narratives are extractive and fully source-linked.
    # Direct 5.x/11.x mentions are retained for every candidate; when absent,
    # the closest sufficiently specific container procedure is inherited.
    path_owner_depth=defaultdict(dict)
    for c in candidates:
        cid=c["candidate_id"]
        for p in cpaths[cid]:
            for depth,node in enumerate(p[:-1],1):
                if len(node)>=4:
                    path_owner_depth[node][cid]=max(depth,path_owner_depth[node].get(cid,0))
    direct_proc=defaultdict(lambda:defaultdict(list))
    parent_proc=defaultdict(dict)
    for num,clause in clauses.items():
        if not str(num).startswith(("5.","11.")): continue
        text=clause["text"]; terms=clause_hits[num]
        clause_direct_ids=set()
        for term,spans in terms.items():
            if "field" in term_roles[term] and not skip_co_use_alias(term) and len(term_to_candidates[term])<=25:
                for cid in term_to_candidates[term]:
                    clause_direct_ids.add(cid)
                    for start,end in spans[:3]:
                        indexed_steps=procedure_steps.get(num)
                        quote=quote_window(text,start,end,steps=indexed_steps[0],children=indexed_steps[1]) if indexed_steps else quote_window(text,start,end)
                        item={"clause":num,"clause_title":clause["title"],"context_type":"direct_field_use",
                              "matched_term":term,"quote":quote}
                        if not any(x["matched_term"]==term and x["quote"]==quote for x in direct_proc[cid][num]):
                            direct_proc[cid][num].append(item)
        for term,spans in terms.items():
            owners=path_owner_depth.get(term)
            if not owners or len(owners)>300: continue
            for cid,depth in owners.items():
                if cid in clause_direct_ids: continue
                start,end=spans[0]
                score=depth*4+math.log((1+len(candidates))/(1+len(owners)))
                previous=parent_proc[cid].get(num)
                if previous is None or score>previous[0]:
                    parent_proc[cid][num]=(score,term,start,end,depth)
    procedure_rows=[];procedure_summary=[]
    for c in candidates:
        cid=c["candidate_id"]
        direct=[]
        for num,items in sorted(direct_proc[cid].items()): direct.extend(items)
        parents=[]
        for num,(score,term,start,end,depth) in sorted(parent_proc[cid].items(),key=lambda x:(-x[1][0],x[0])):
            text=clauses[num]["text"]
            indexed_steps=procedure_steps.get(num)
            parents.append({"clause":num,"clause_title":clauses[num]["title"],"context_type":"inherited_parent_procedure",
                "matched_term":term,"path_depth":depth,
                "quote":quote_window(text,start,end,steps=indexed_steps[0],children=indexed_steps[1])
                       if indexed_steps else quote_window(text,start,end)})
        status="direct_field_procedure_evidence" if direct else "inherited_container_procedure_evidence" if parents else "no_procedure_match_in_indexed_clause_text"
        parts=[]
        for x in direct:
            parts.append(f"[{x['clause']} {x['clause_title']}] Direct field use ({x['matched_term']}): {x['quote']}")
        for x in parents:
            parts.append(f"[{x['clause']} {x['clause_title']}] Parent/container context via {x['matched_term']}: {x['quote']}")
        if not parts:
            defs=topk_map.get(cid,[])
            fallback=next((x for x in defs if x.get("kind") in ("definition_or_direct_usage","declared_definition_clause","container_or_branch_context")),None)
            if fallback:
                parts.append(f"No field or sufficiently specific ancestor mention was found in sections 5.x/11.x. Best indexed definition/context [{fallback['clause']} {fallback.get('clause_title','')}]: {fallback.get('quote','')}")
            else:
                parts.append("No direct procedure or parent-container procedure text was found in the 710-clause TS 38.331 snapshot; source declaration and inventory location are retained for follow-up.")
        description="\n\n".join(parts)
        row={"candidate_id":cid,"field":c.get("field"),"structure":c.get("structure"),"procedure_status":status,
             "direct_procedure_clause_nums":sorted(direct_proc[cid]),
             "inherited_parent_clause_nums":[x["clause"] for x in parents],
             "procedure_description":description,
             "direct_contexts":direct,"inherited_parent_contexts":parents,
             "procedure_limits":"Direct excerpts are exact local context. Inherited excerpts describe a matched ancestor/container and are not attributed as a direct field rule."}
        procedure_rows.append(row)
        procedure_summary.append({"candidate_id":cid,"field":c.get("field"),"structure":c.get("structure"),
            "procedure_status":status,"direct_procedure_clause_nums":";".join(row["direct_procedure_clause_nums"]),
            "inherited_parent_clause_nums":";".join(row["inherited_parent_clause_nums"]),
            "procedure_description":description})
    with (args.out/"procedure_descriptions.jsonl").open("w",encoding="utf-8") as f:
        for row in procedure_rows:f.write(json.dumps(row,ensure_ascii=False)+"\n")
    write_csv(args.out/"procedure_descriptions.csv",list(procedure_summary[0]),procedure_summary)
    with open(args.out/"procedure_descriptions.csv","rb") as src:
        with gzip.GzipFile(filename=str(args.out/"procedure_descriptions.csv.gz"),mode="wb",
                           compresslevel=9,mtime=0) as dst:
            shutil.copyfileobj(src,dst)

    # Deterministic multi-membership comparison groups: containing IE,
    # inventory topic/source, supplied suggested groups, and shared procedure.
    group_meta={};group_members=defaultdict(set);candidate_groups=defaultdict(set)
    def add_group(cid,kind,label,basis,external_id=""):
        key=(kind,label.strip())
        if not key[1]: return
        gid=external_id or stable_id(kind,key[1])
        meta=group_meta.setdefault(gid,{"group_id":gid,"group_type":kind,"label":key[1],"basis":basis})
        group_members[gid].add(cid);candidate_groups[cid].add(gid)
    for c in candidates:
        cid=c["candidate_id"]
        add_group(cid,"containing_ie",c.get("structure",""),"same containing ASN.1 structure")
        add_group(cid,"source_entry",c.get("source_entry",""),"same inventory source entry; broad context group")
        add_group(cid,"inventory_topic",c.get("inventory_group",""),"same inventory topic; broad context group")
        for g in c.get("suggested_groups",[]) or []:
            add_group(cid,"suggested",g.get("label",""),g.get("basis","inventory suggestion"),g.get("group_id",""))
        for num in set(direct_proc[cid])|set(parent_proc[cid]):
            add_group(cid,"procedure_clause",num,"shared procedure clause text")
        if not candidate_groups[cid]:
            add_group(cid,"candidate_fallback",cid,"record-specific group; no common container label available")
    group_membership=[]
    for gid,members in group_members.items():
        meta=group_meta[gid]
        for cid in sorted(members):
            c=candidate_by_id[cid]
            group_membership.append({"group_id":gid,"group_type":meta["group_type"],"group_label":meta["label"],
                "candidate_id":cid,"field":c.get("field"),"structure":c.get("structure"),"primary_category":classification_by_id[cid]["primary_category"]})
    group_summary=[]
    for gid,members in group_members.items():
        meta=group_meta[gid];cats=Counter(classification_by_id[cid]["primary_category"] for cid in members)
        group_summary.append({**meta,"member_count":len(members),"functional_member_count":cats["Functional"],
            "operational_member_count":cats["Operational"],"members":";".join(sorted(members))})
    write_csv(args.out/"comparison_group_membership.csv",list(group_membership[0]),group_membership)
    write_csv(args.out/"comparison_group_summary.csv",list(group_summary[0]),group_summary)
    write_csv(args.out/"functional_comparison_groups.csv",list(group_summary[0]),
        [r for r in group_summary if r["functional_member_count"]>=2])
    write_csv(args.out/"operational_comparison_groups.csv",list(group_summary[0]),
        [r for r in group_summary if r["operational_member_count"]>=2])
    write_csv(args.out/"cross_track_comparison_groups.csv",list(group_summary[0]),
        [r for r in group_summary if r["functional_member_count"] and r["operational_member_count"]])
    procedure_status_by_id={x["candidate_id"]:x["procedure_status"] for x in procedure_summary}
    for row in classifications:
        ids=sorted(candidate_groups[row["candidate_id"]])
        row["comparison_group_ids"]=";".join(ids)
        row["comparison_group_labels"]=";".join(group_meta[x]["label"] for x in ids)
        row["procedure_status"]=procedure_status_by_id[row["candidate_id"]]
        row["procedure_clause_count"]=len(set(direct_proc[row["candidate_id"]])|set(parent_proc[row["candidate_id"]]))
    write_csv(args.out/"candidate_classifications.csv",list(classifications[0]),classifications)
    for cat,filename in (("Functional","functional_candidates.csv"),("Operational","operational_candidates.csv")):
        write_csv(args.out/filename,list(classifications[0]),[r for r in classifications if r["primary_category"]==cat])

    # Sparse co-use graph: collect fields appearing in the same bounded clause
    # window and record conditional/modal language between their mentions.
    pair_data=defaultdict(lambda:{"contexts":[],"clauses":set(),"influence":Counter(),"branches":set()})
    for num, clause in clauses.items():
        if not str(num).startswith(("5.","11.")):
            continue
        text=clause["text"]
        # Keep a single mention record per alias occurrence. Expand to candidate
        # IDs only after a local pair is found; repeated aliases otherwise
        # multiply the same pair thousands of times in large parent clauses.
        mentions=[]
        for term, occs in clause_hits[num].items():
            if "field" not in term_roles[term]: continue
            if skip_co_use_alias(term): continue
            cids=term_to_candidates[term]
            if len(cids)>25: continue
            for a,b in occs:
                mentions.append((a,b,term,tuple(sorted(cids))))
        mentions.sort(key=lambda x:(x[0],x[1],x[2]))
        # Local windows prevent giant parent clauses from generating every
        # conceivable pair. A pair is a potential co-use, not proven concurrency.
        seen_windows=set()
        for i, left in enumerate(mentions):
            for right in mentions[i+1:]:
                if right[0]-left[1] > 1200: break
                if left[2]==right[2]: continue
                bucket=(min(left[0],right[0])//800,left[2],right[2])
                if bucket in seen_windows: continue
                seen_windows.add(bucket)
                indexed_steps=procedure_steps.get(num)
                if indexed_steps:
                    contexts=[]
                    for mention in (left,right):
                        excerpt=quote_window(text,mention[0],mention[1],
                                             steps=indexed_steps[0],children=indexed_steps[1])
                        if excerpt not in contexts: contexts.append(excerpt)
                    ctx="\n---\n".join(contexts)
                else:
                    lo=max(0,left[0]-280); hi=min(len(text),right[1]+280)
                    ctx=text[lo:hi].strip()
                between=text[left[1]:right[0]] if left[1] <= right[0] else text[right[1]:left[0]]
                influence_terms=[m.group(0).lower() for m in INFLUENCE.finditer(between)]
                for left_id in left[3]:
                    for right_id in right[3]:
                        if left_id==right_id: continue
                        a_id,b_id=sorted((left_id,right_id)); key=(a_id,b_id)
                        d=pair_data[key]
                        first_context=key not in pair_data or not d["clauses"]
                        d["clauses"].add(num)
                        d["influence"].update(influence_terms)
                        if len(d["contexts"])<3 and ctx not in d["contexts"]: d["contexts"].append(ctx)
                        if first_context:
                            d["branches"].update(shared_branch_paths(cpaths[a_id],cpaths[b_id]))
    interactions_all=[]
    for (a_id,b_id),d in pair_data.items():
        if not d["clauses"]: continue
        ca,cb=candidate_by_id[a_id],candidate_by_id[b_id]
        interactions_all.append({"candidate_a":a_id,"field_a":ca.get("field"),"structure_a":ca.get("structure"),
            "candidate_b":b_id,"field_b":cb.get("field"),"structure_b":cb.get("structure"),
            "procedural_co_use_clause_count":len(d["clauses"]),"clauses":";".join(sorted(d["clauses"])[:15]),
            "shared_containment_branches":";".join(sorted(d["branches"])[:5]),
            "intervening_influence_cues":";".join(f"{k}:{v}" for k,v in d["influence"].most_common(8)),
            "contexts":"\n---\n".join(x[:850] for x in d["contexts"][:2]),
            "interpretation":"Potential textual co-use only; verify applicability and branch compatibility."})
    interactions_all.sort(key=lambda r:(-r["procedural_co_use_clause_count"],r["candidate_a"],r["candidate_b"]))
    strong_cues=("if:","when:","unless:","then:","otherwise:","ignore:","trigger:")
    interactions=[r for r in interactions_all if r["shared_containment_branches"] or
                  (r["procedural_co_use_clause_count"]>=2 and any(x in r["intervening_influence_cues"] for x in strong_cues))]
    write_csv(args.out / "parameter_interactions.csv",list(interactions[0]) if interactions else ["candidate_a"],interactions)

    # Sparse TF-IDF similarities are calculated only in the same declared
    # structure, then gated by shared usage/containment evidence.
    docs={}; df=Counter(); by_structure=defaultdict(list)
    for c in candidates:
        cid=c["candidate_id"]; desc,basis=descs[cid]
        text=" ".join([c.get("field",""),c.get("datatype",""),desc])
        toks=clean_tokens(text); vec=Counter(toks); docs[cid]=vec; df.update(vec.keys()); by_structure[c.get("structure","")].append(cid)
    n_docs=max(1,len(candidates)); weights={t:math.log((1+n_docs)/(1+n))+1 for t,n in df.items()}
    norms={cid:math.sqrt(sum((v*weights[t])**2 for t,v in vec.items())) or 1 for cid,vec in docs.items()}
    use_sets={cid:set(clause_names_by_candidate[cid]) for cid in docs}
    redundant=[]
    for struct,ids in by_structure.items():
        if len(ids)<2: continue
        for i,a_id in enumerate(ids):
            va=docs[a_id]
            for b_id in ids[i+1:]:
                vb=docs[b_id]
                common=set(va)&set(vb)
                if not common: continue
                dot=sum(va[t]*vb[t]*weights[t]**2 for t in common)
                sim=dot/(norms[a_id]*norms[b_id])
                if sim<0.52: continue
                shared=use_sets[a_id]&use_sets[b_id]
                if not shared and sim<0.72: continue
                ca,cb=candidate_by_id[a_id],candidate_by_id[b_id]
                redundant.append({"finding_type":"potential_redundancy_or_overlap","candidate_a":a_id,"field_a":ca.get("field"),
                    "candidate_b":b_id,"field_b":cb.get("field"),"container":struct,"tfidf_cosine":round(sim,3),
                    "similarity_metric":"sparse TF-IDF cosine",
                    "shared_usage_clauses":";".join(sorted(shared)[:20]),"status":"Screening candidate; not confirmed",
                    "reason":"Lexically similar field names/descriptions under the same ASN.1 container; independent effect must be checked."})
    redundant.sort(key=lambda r:(-r["tfidf_cosine"],r["candidate_a"],r["candidate_b"]))

    # Same normalized field label in distinct containers is only an ambiguity
    # lead when its available descriptions also diverge. Reused labels alone
    # are common in ASN.1 and are not declared a defect.
    by_alias=defaultdict(list)
    for c in candidates: by_alias[VERSION.sub("",c.get("field","")).lower()].append(c)
    ambiguities=[]
    for alias,group in by_alias.items():
        if len({c.get("structure") for c in group})<2 or len(group)>40: continue
        for i,a in enumerate(group):
            da=set(clean_tokens(descs[a["candidate_id"]][0]))
            if len(da)<4: continue
            for b in group[i+1:]:
                if a.get("structure")==b.get("structure"): continue
                db=set(clean_tokens(descs[b["candidate_id"]][0]))
                if len(db)<4: continue
                jac=len(da&db)/max(1,len(da|db))
                shared=use_sets[a["candidate_id"]]&use_sets[b["candidate_id"]]
                if jac<0.18 and (shared or a.get("datatype")!=b.get("datatype")):
                    ambiguities.append({"finding_type":"possible_ambiguity_from_reused_name",
                        "candidate_a":a["candidate_id"],"field_a":a.get("field"),
                        "candidate_b":b["candidate_id"],"field_b":b.get("field"),
                        "container":f"{a.get('structure')} / {b.get('structure')}","tfidf_cosine":round(jac,3),"similarity_metric":"description Jaccard",
                        "shared_usage_clauses":";".join(sorted(shared)[:12]),
                        "status":"Name-scope review candidate; not confirmed ambiguity",
                        "reason":"The same normalized field name has different available descriptions in distinct structures; check whether these are separate scoped meanings or a genuinely ambiguous term."})
                    if len(ambiguities)>=300: break
            if len(ambiguities)>=300: break
        if len(ambiguities)>=300: break

    domain_mismatches=[]
    for alias,group in by_alias.items():
        if len(group)>40: continue
        for i,a in enumerate(group):
            for b in group[i+1:]:
                a_id,b_id=a["candidate_id"],b["candidate_id"]
                if a.get("structure")==b.get("structure"): continue
                da,db=domains[a_id],domains[b_id]
                ta,tb=(a.get("datatype") or ""),(b.get("datatype") or "")
                if (da and db and da!=db) or (ta and tb and ta!=tb):
                    domain_mismatches.append({"finding_type":"possible_functional_domain_mismatch","track":"Functional",
                        "candidate_a":a_id,"field_a":a.get("field"),"datatype_a":ta,"domain_a":da,
                        "candidate_b":b_id,"field_b":b.get("field"),"datatype_b":tb,"domain_b":db,
                        "container":f"{a.get('structure')} / {b.get('structure')}",
                        "status":"Value-domain comparison candidate; not confirmed incompatibility",
                        "reason":"The same normalized field name has different ASN.1 datatypes or extracted value domains in different containers/releases; verify scope, version, and intended local semantics."})

    # Apply the deck's three analysis tracks to related pairs. These rows are
    # comparative evidence packs, not automatic defect declarations.
    functional_pairs=[];operational_pairs=[];cross_track_pairs=[]
    weak_operational=[];weak_cross_track=[]
    by_id_fields={c["candidate_id"]:c for c in candidates}
    for rel in interactions:
        a_id,b_id=rel["candidate_a"],rel["candidate_b"]
        ca,cb=by_id_fields[a_id],by_id_fields[b_id]
        cat_a=classification_by_id[a_id]["primary_category"];cat_b=classification_by_id[b_id]["primary_category"]
        shared_ids=sorted(candidate_groups[a_id]&candidate_groups[b_id])
        common_groups=";".join(group_meta[x]["label"] for x in shared_ids[:10])
        base={"candidate_a":a_id,"field_a":ca.get("field"),"structure_a":ca.get("structure"),"category_a":cat_a,
            "value_domain_a":domains[a_id],"candidate_b":b_id,"field_b":cb.get("field"),"structure_b":cb.get("structure"),
            "category_b":cat_b,"value_domain_b":domains[b_id],"shared_comparison_groups":common_groups,
            "shared_procedure_clauses":rel["clauses"],"intervening_influence_cues":rel["intervening_influence_cues"],
            "context_evidence":rel["contexts"]}
        if cat_a==cat_b=="Functional":
            row={**base,"comparison_question":"Compare the objects/capabilities and value domains. Do these fields duplicate information or impose inconsistent functional constraints?",
                 "screen_result":"Related functional fields; independent effects and constraints require comparison."}
            functional_pairs.append(row)
        elif cat_a==cat_b=="Operational":
            cues=rel["intervening_influence_cues"].lower()
            focus="ordering/state handling" if any(x in cues for x in ("before:","after:","until:","then:")) else "conditions/exceptions" if any(x in cues for x in ("if:","when:","unless:","otherwise:","ignore:")) else "procedure/action relationship"
            row={**base,"comparison_focus":focus,
                 "comparison_question":"Compare the actions, conditions, execution order, and resulting state. Can the rules both apply, and do their effects agree?",
                 "screen_result":"Related operational rules co-occur in retrieved procedure text; this does not establish a conflict."}
            operational_pairs.append(row)
            if any(x in cues for x in ("otherwise:","unless:","before:","after:","until:","ignore:")):
                weak_operational.append({"finding_type":"operational_rule_order_or_exception_candidate","track":"Operational",
                    **base,"status":"Contextual comparison candidate; not a confirmed weakness",
                    "reason":"The pair co-occurs in procedure text containing explicit order, exception, or ignore language. Compare the complete rule branches and resulting state."})
        else:
            func=(a_id if cat_a=="Functional" else b_id);oper=(b_id if func==a_id else a_id)
            row={**base,"functional_candidate_id":func,"operational_candidate_id":oper,
                 "condition_or_requirement_cues":bool(re.search(r"\b(if|when|unless|only|must|shall|require|minimum|maximum|at least|no more than|ignore|otherwise)\b",rel["contexts"],re.I)),
                 "action_or_state_cues":";".join(sorted(set(m.group(0).lower() for m in re.finditer(r"\b(ignore|apply|set|release|activate|deactivate|reset|suspend|resume|start|stop|trigger|report|transmit|consider|select)\w*\b",rel["contexts"],re.I)))),
                 "comparison_question":"Check whether the operational action and its conditions preserve the functional parameter's required meaning, domain, or capability.",
                 "screen_result":"Cross-track relationship found in shared procedure evidence; semantic compatibility is not decided."}
            cross_track_pairs.append(row)
            if row["condition_or_requirement_cues"]:
                weak_cross_track.append({"finding_type":"functional_requirement_operational_rule_candidate","track":"Cross-track",
                    **base,"status":"Contextual comparison candidate; not a confirmed weakness",
                    "reason":"A functional and operational parameter co-occur in text with condition, requirement, action, or exception cues. Check whether the operation satisfies the functional meaning under each applicable branch."})

    pair_seen={(r["candidate_a"],r["candidate_b"]) for r in functional_pairs}
    for r in redundant:
        a_id,b_id=r["candidate_a"],r["candidate_b"]
        if classification_by_id[a_id]["primary_category"]==classification_by_id[b_id]["primary_category"]=="Functional" and (a_id,b_id) not in pair_seen:
            functional_pairs.append({"candidate_a":a_id,"field_a":r["field_a"],"structure_a":by_id_fields[a_id].get("structure"),
                "category_a":"Functional","value_domain_a":domains[a_id],"candidate_b":b_id,"field_b":r["field_b"],
                "structure_b":by_id_fields[b_id].get("structure"),"category_b":"Functional","value_domain_b":domains[b_id],
                "shared_comparison_groups":r["container"],"shared_procedure_clauses":r["shared_usage_clauses"],
                "intervening_influence_cues":"","context_evidence":"",
                "comparison_question":"Compare definitions, constraints, applicability, and independent effect for possible duplication or incompatibility.",
                "screen_result":r["reason"]})
            pair_seen.add((a_id,b_id))
    for r in ambiguities:
        a_id,b_id=r["candidate_a"],r["candidate_b"]
        if classification_by_id[a_id]["primary_category"]==classification_by_id[b_id]["primary_category"]=="Functional" and (a_id,b_id) not in pair_seen:
            functional_pairs.append({"candidate_a":a_id,"field_a":r["field_a"],"structure_a":by_id_fields[a_id].get("structure"),
                "category_a":classification_by_id[a_id]["primary_category"],"value_domain_a":domains[a_id],
                "candidate_b":b_id,"field_b":r["field_b"],"structure_b":by_id_fields[b_id].get("structure"),
                "category_b":classification_by_id[b_id]["primary_category"],"value_domain_b":domains[b_id],
                "shared_comparison_groups":r["container"],"shared_procedure_clauses":r["shared_usage_clauses"],
                "intervening_influence_cues":"","context_evidence":"",
                "comparison_question":"Determine whether the reused name has distinct local meaning or leaves multiple interpretations in the relevant scope.",
                "screen_result":r["reason"]})
            pair_seen.add((a_id,b_id))
    for r in domain_mismatches:
        a_id,b_id=r["candidate_a"],r["candidate_b"]
        if classification_by_id[a_id]["primary_category"]==classification_by_id[b_id]["primary_category"]=="Functional" and (a_id,b_id) not in pair_seen:
            functional_pairs.append({"candidate_a":a_id,"field_a":r["field_a"],"structure_a":by_id_fields[a_id].get("structure"),
                "category_a":"Functional","value_domain_a":r["domain_a"],"candidate_b":b_id,"field_b":r["field_b"],
                "structure_b":by_id_fields[b_id].get("structure"),"category_b":"Functional","value_domain_b":r["domain_b"],
                "shared_comparison_groups":r["container"],"shared_procedure_clauses":"","intervening_influence_cues":"",
                "context_evidence":"","comparison_question":"Are the different value domains incompatible for the same functional concept, or explained by version/container scope?",
                "screen_result":r["reason"]})
            pair_seen.add((a_id,b_id))
    write_csv(args.out/"functional_track_comparisons.csv",
        list(functional_pairs[0]) if functional_pairs else ["candidate_a","candidate_b"],functional_pairs)
    write_csv(args.out/"operational_track_comparisons.csv",
        list(operational_pairs[0]) if operational_pairs else ["candidate_a","candidate_b"],operational_pairs)
    write_csv(args.out/"cross_track_checks.csv",
        list(cross_track_pairs[0]) if cross_track_pairs else ["candidate_a","candidate_b"],cross_track_pairs)

    # Keep all co-use context in parameter_interactions.csv. Do not promote
    # proximity plus generic normative words into conflict findings; only the
    # explicitly documented project example is sufficiently grounded here.
    conflicts=[]

    # Preserve the project's documented eRedCap barring conflict as a seed
    # finding, so we can check that the new retrieval path can recover it.
    id_by_field=defaultdict(list)
    for c in candidates: id_by_field[c.get("field","")].append(c["candidate_id"])
    red1=[c for c in candidates if VERSION.sub("",c.get("field",""))=="cellBarred-eRedCap1Rx"]
    red2=[c for c in candidates if VERSION.sub("",c.get("field",""))=="cellBarred-eRedCap2Rx"]
    if red1 and red2:
        for a in red1:
            for b in red2:
                evidence_parts=[]
                for clnum,candidate in (("6.2.2",a),("6.2.2",b),("5.2.2.4.2",a),("5.2.2.4.2",b)):
                    cltext=clauses.get(clnum,{}).get("text","")
                    term=VERSION.sub("",candidate.get("field",""))
                    positions=[m.start() for m in re.finditer(re.escape(term),cltext)]
                    pos=next((p for p in positions if re.search(r"(value barred|ignored|set to barred|shall ignore)",cltext[p:p+260],re.I)),positions[0] if positions else -1)
                    if pos>=0:
                        evidence_parts.append(f"[{clnum}] …{cltext[max(0,pos-180):min(len(cltext),pos+420)].strip()}…")
                conflicts.append({"finding_type":"known_example_conflict_retrieved","candidate_a":a["candidate_id"],"field_a":a["field"],
                    "candidate_b":b["candidate_id"],"field_b":b["field"],"clauses":"6.2.2;5.2.2.4.2",
                    "status":"Documented project example; reproduce and verify against full clauses",
                    "reason":"The field descriptions impose cross-ignore behavior, while the cell-selection procedure evaluates each RX-mode barring value independently; this can leave a barred result when the other supported mode is not barred.",
                    "evidence":"\n---\n".join(evidence_parts)+"\nProject example: deliverables/projectj.pptx slide 3."})
    weakness=conflicts[:]+ambiguities[:]+redundant[:200]+domain_mismatches+weak_operational+weak_cross_track
    weakness_columns=list(dict.fromkeys(k for row in weakness for k in row))
    write_csv(args.out / "weakness_candidates.csv",weakness_columns or ["finding_type"],weakness)

    # Separate branch-level groupings for direct top-down queries.
    branch_rows=[]
    for prefix,ids in path_members.items():
        if len(ids)<2: continue
        for cid in sorted(ids):
            branch_rows.append({"branch_path":prefix,"candidate_id":cid,"field":candidate_by_id[cid].get("field"),
                                "structure":candidate_by_id[cid].get("structure"),"member_count":len(ids)})
    write_csv(args.out / "branch_membership.csv",["branch_path","candidate_id","field","structure","member_count"],branch_rows)

    report={"candidate_count":len(candidates),"indexed_candidate_count":indexed_candidate_count,
      "extra_inventory_candidate_count":full_candidate_count-indexed_candidate_count,
      "included_extra_candidate_count":sum(not c.get("indexed_candidate") for c in candidates),
      "excluded_extra_candidate_count":full_candidate_count-len(candidates),
      "extras_included":not args.indexed_only,
      "scope_definition":"All records in the combined 6,968-row inventory by default; pass --indexed-only to restrict to the original 899 indexed records",
      "classification_definition":{"Functional":"Identifies, describes, selects, or carries a capability, resource, measurement, or configuration value.",
        "Operational":"Governs execution, timing, conditions, procedures, states, or control behavior.",
        "tie_break":"Functional when evidence is sparse or tied; operational requires positive behavior/procedure cues."},
      "clause_count":len(clauses),"top_k":args.top_k,
      "classification_counts":dict(Counter(r["primary_category"] for r in classifications)),
      "classification_evidence_counts":dict(Counter(r["description_basis"] for r in classifications)),
      "candidate_scope_counts":dict(Counter(r["scope_status"] for r in classifications)),
      "path_records":len(path_rows),"parent_child_edges":len(parent_edges),"branch_membership_rows":len(branch_rows),
      "parameters_with_retrieved_context":sum(bool(topk_map[c["candidate_id"]]) for c in candidates),
      "procedure_descriptions":len(procedure_rows),
      "procedure_status_counts":dict(Counter(r["procedure_status"] for r in procedure_rows)),
      "comparison_groups":len(group_summary),"comparison_group_memberships":len(group_membership),
      "functional_track_comparisons":len(functional_pairs),"operational_track_comparisons":len(operational_pairs),
      "cross_track_checks":len(cross_track_pairs),
      "interaction_pairs":len(interactions),"all_textual_co_use_pairs_before_screen":len(interactions_all),"weakness_candidates":len(weakness),
      "potential_redundancy_pairs":len(redundant),"possible_name_ambiguity_pairs":len(ambiguities),"automated_conflict_candidates":0,
      "documented_seed_conflicts":len([x for x in conflicts if x["finding_type"]=="known_example_conflict_retrieved"]),
      "outputs":{"classifications":"candidate_classifications.csv","functional":"functional_candidates.csv",
        "operational":"operational_candidates.csv",
        "contexts":"evidence_packs.jsonl","paths":"containment_paths.jsonl","branches":"branch_membership.csv",
        "interactions":"parameter_interactions.csv","findings":"weakness_candidates.csv",
        "procedures":"procedure_descriptions.csv","compressed_procedures":"procedure_descriptions.csv.gz",
        "comparison_groups":"comparison_group_summary.csv",
        "functional_comparisons":"functional_track_comparisons.csv",
        "operational_comparisons":"operational_track_comparisons.csv","cross_track":"cross_track_checks.csv"},
      "method_limits":["Classifications are deterministic automated assignments under the documented two-way definition, not expert-validated ground truth.",
        "A shared containment path means co-contained, not necessarily simultaneously present; CHOICE and conditional presence must be checked.",
        "Co-use is detected from local textual co-occurrence and does not prove simultaneous applicability.",
        "Bare generic field aliases such as one, start, and time are excluded from procedure/co-use links to reduce accidental word matches; their exact versioned names remain searchable.",
        "TF-IDF is lexical sparse similarity, not semantic equivalence; redundancy rows are candidates only.",
        "Numbered procedure excerpts include the complete enclosing condition block and directly chained else/else-if alternatives with their actions; non-numbered contexts use a bounded text excerpt.",
        "Procedure descriptions retain all direct 5.x/11.x excerpts and the best available inherited parent/container excerpt per clause; if no procedure context exists, that absence is stated and a definition fallback is given where available.",
        "The deck's known eRedCap conflict is emitted only when its candidate records are in scope; full-inventory mode includes the example when present."]}
    (args.out/"build_report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({k:report[k] for k in ("candidate_count","excluded_extra_candidate_count","classification_counts","candidate_scope_counts","path_records","parent_child_edges","parameters_with_retrieved_context","interaction_pairs","weakness_candidates","potential_redundancy_pairs","possible_name_ambiguity_pairs","automated_conflict_candidates","documented_seed_conflicts")},indent=2))

if __name__=="__main__": main()
