#!/usr/bin/env python3
"""Rebuild the TS 38.331 clause JSONL from the supplied DOCX.

The previous snapshot missed Heading 6+ clause headings whose number and title
were concatenated in separate Word runs. This XML-based extractor preserves
all numbered heading levels and is dependency-free.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_DOCX = ROOT / "data" / "source" / "ts_138331v190300p.docx"
DEFAULT_OUT = ROOT / "pipeline" / "prepare" / "parsing" / "38331-j30.jsonl"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
INEQUALITY = re.compile(r"^Inequality ([A-Z][A-Z0-9]*-\d+)\b")
DESCRIPTION_TABLE = re.compile(r"^([\w-]+(?:\s*,\s*[\w-]+)*) field descriptions?\s*$", re.I)
BODY_HEADINGS = re.compile(r"^(5\.8\.9\.1(?:a\.[12]\.[12]|b\.[12]\.2))\s+(Sidelink .+)$")
VERIFIED_EQUATIONS = Path(__file__).with_name("38331_verified_equations.json")
NUMBERED_HEADING = re.compile(r"^(\d+[a-z]?(?:\.\d+[a-z]?)*)\s*(.*)$", re.I)
ANNEX_HEADING = re.compile(r"^Annex\s+([A-Z])\s*(?:\((?:informative|normative)\)\s*)?:?\s*(.*)$", re.I)

def sort_key(num):
    out=[]
    for part in num.split("."):
        m=re.match(r"^(\d+)([a-z]?)$",part,re.I)
        out.append((0,int(m.group(1)),m.group(2).lower()) if m else (1,0,part))
    return out

def node_text(node):
    if node.tag in {W+"t", M+"t"}:
        return node.text or ""
    if node.tag == W+"tab":
        return "\t"
    if node.tag in {W+"br", W+"cr"}:
        return "\n"
    if node.tag in {M+"sSub", M+"sSup", M+"sSubSup"}:
        base = node.find(M+"e")
        sub = node.find(M+"sub")
        sup = node.find(M+"sup")
        return (node_text(base) if base is not None else "") + (
            "_{" + node_text(sub) + "}" if sub is not None else "") + (
            "^{" + node_text(sup) + "}" if sup is not None else "")
    if node.tag == M+"f":
        numerator, denominator = node.find(M+"num"), node.find(M+"den")
        if numerator is not None and denominator is not None:
            return "(" + node_text(numerator) + ")/(" + node_text(denominator) + ")"
    return "".join(node_text(child) for child in node)


def paragraph_text(node):
    return node_text(node).strip()


def append_table(node, lines, blocks):
    owner = None
    heading_line = None
    for row in node.findall("./"+W+"tr"):
        cells = [[text for p in cell.findall(".//"+W+"p") if (text := paragraph_text(p))]
                 for cell in row.findall("./"+W+"tc")]
        paragraphs = [text for cell in cells for text in cell]
        if not paragraphs:
            continue
        heading = DESCRIPTION_TABLE.fullmatch(paragraphs[0])
        if heading:
            owner = heading[1]
            heading_line = len(lines) + 1
        start = len(lines) + 1
        append_lines(lines, "\n".join(paragraphs) if owner else
                     " | ".join(" ".join(cell) for cell in cells))
        blocks.append({"kind": "table_row", "start_line": start, "end_line": len(lines),
                       "owner": owner, "heading_line": heading_line,
                       "label": paragraphs[0] if owner and not heading and len(paragraphs) > 1 else None})


def append_lines(lines, text):
    lines.extend(re.sub(r"[ \t]+", " ", line).strip()
                 for line in text.splitlines() if line.strip())

def heading_info(text, style):
    if not re.fullmatch(r"(?:Heading\s*|H)\d+",style or "",re.I):
        body_heading = BODY_HEADINGS.fullmatch(text.strip())
        return body_heading.groups() if body_heading else None
    m=NUMBERED_HEADING.match(text.strip())
    if m: return m.group(1),m.group(2).strip()
    m=ANNEX_HEADING.match(text.strip())
    if m: return m.group(1).upper(),(m.group(2).strip() or f"Annex {m.group(1)}")
    return None

def parse_docx(path):
    with ZipFile(path) as z: root=ET.fromstring(z.read("word/document.xml"))
    body=root.find(".//"+W+"body")
    verified = json.loads(VERIFIED_EQUATIONS.read_text(encoding="utf-8-sig"))
    overrides = verified["equations"] if hashlib.sha256(path.read_bytes()).hexdigest() == verified["docx_sha256"] else {}
    records = []
    current = None
    lines = []
    blocks = []
    pending = None

    def finish_inequality():
        nonlocal pending
        if not pending:
            return
        label, heading_line = pending
        equation = overrides.get(current["clause_num"], {}).get(label)
        if equation:
            append_lines(lines, equation["expression"])
            blocks.append({"kind": "equation", "label": label, "start_line": len(lines),
                           "end_line": len(lines), "pdf_page": equation["pdf_page"]})
        else:
            blocks.append({"kind": "unrecovered_equation", "label": label,
                           "start_line": heading_line, "end_line": heading_line})
        pending = None

    def flush():
        nonlocal current, lines, blocks
        if current is not None:
            finish_inequality()
            text = "\n".join(lines)
            current.update(text=text, body_chars=len(text),
                           content_hash=hashlib.sha256(text.encode()).hexdigest()[:16],
                           source_blocks=blocks)
            records.append(current)
        current = None
        lines = []
        blocks = []
    for node in list(body):
        if node.tag==W+"p":
            text=paragraph_text(node)
            if not text: continue
            style=node.find("./"+W+"pPr/"+W+"pStyle")
            style_name=style.get(W+"val","") if style is not None else ""
            parsed=heading_info(text,style_name)
            if parsed:
                flush()
                number,title=parsed
                level_match = re.search(r"\d+", style_name)
                level = int(level_match.group()) if level_match else number.count(".") + 1
                current={"clause_num":number,"clause_title":title,"level":level,
                         "status":"void" if re.match(r"(?i)^\s*\(?void\)?\s*$",title) else "active"}
                continue
            if current is not None:
                if pending and re.search(r"[<>=≤≥]", text) and not INEQUALITY.match(text):
                    label, _ = pending
                    append_lines(lines, text)
                    blocks.append({"kind": "equation", "label": label,
                                   "start_line": len(lines), "end_line": len(lines)})
                    pending = None
                    continue
                finish_inequality()
                append_lines(lines, text)
                heading = INEQUALITY.match(text)
                if heading:
                    pending = (heading[1], len(lines))
        elif node.tag==W+"tbl" and current is not None:
            finish_inequality()
            append_table(node, lines, blocks)
    flush()
    counts=Counter(r["clause_num"] for r in records);occ=Counter();numbers=set(counts);children=defaultdict(set)
    for r in records:
        n=r["clause_num"];occ[n]+=1;r["number_occurrence"]=occ[n];r["duplicate_number"]=counts[n]>1
        parent=n.rsplit(".",1)[0] if "." in n else None
        r["parent"]=parent if parent in numbers else None
        r["is_leaf"]=True
        if r["parent"]:children[r["parent"]].add(n)
    for r in records:
        r["is_leaf"]=r["clause_num"] not in children
    return sorted(records,key=lambda r:sort_key(r["clause_num"]))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--docx",type=Path,default=DEFAULT_DOCX)
    ap.add_argument("--out",type=Path,default=DEFAULT_OUT)
    args=ap.parse_args()
    records=parse_docx(args.docx)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with args.out.open("w",encoding="utf-8") as f:
        for r in records:f.write(json.dumps(r,ensure_ascii=False)+"\n")
    ids={r["clause_num"] for r in records}
    wanted=["5.8.9.1a.1.1","5.8.9.1a.2.1","5.8.9.1a.3.1","5.3.5.16.1.3"]
    print(json.dumps({"source":str(args.docx),"output":str(args.out),"clauses":len(records),
        "unique_clause_numbers":len(ids),"duplicate_numbers":sum(1 for r in records if r["duplicate_number"]),
        "deep_clause_targets":{n:n in ids for n in wanted}},indent=2))

if __name__=="__main__":main()
