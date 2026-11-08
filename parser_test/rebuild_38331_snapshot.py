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

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DOCX = ROOT / "ts_138331v190300p.docx"
DEFAULT_OUT = ROOT / "parser_test" / "38331-j30.jsonl"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
NUMBERED_HEADING = re.compile(r"^(\d+[a-z]?(?:\.\d+[a-z]?)*)\s*(.*)$", re.I)
ANNEX_HEADING = re.compile(r"^Annex\s+([A-Z])\s*(?:\((?:informative|normative)\)\s*)?:?\s*(.*)$", re.I)

def sort_key(num):
    out=[]
    for part in num.split("."):
        m=re.match(r"^(\d+)([a-z]?)$",part,re.I)
        out.append((0,int(m.group(1)),m.group(2).lower()) if m else (1,0,part))
    return out

def paragraph_text(node):
    pieces=[]
    for child in node.iter():
        if child.tag == W+"t": pieces.append(child.text or "")
        elif child.tag == W+"tab": pieces.append("\t")
        elif child.tag in {W+"br",W+"cr"}: pieces.append("\n")
    return "".join(pieces).strip()

def table_text(node):
    rows=[]
    for row in node.findall("./"+W+"tr"):
        cells=[]
        for cell in row.findall("./"+W+"tc"):
            paras=[paragraph_text(p) for p in cell.findall(".//"+W+"p")]
            cells.append(" ".join(x for x in paras if x))
        rows.append(" | ".join(cells))
    return "\n".join(x for x in rows if x)

def heading_info(text, style):
    if not re.fullmatch(r"(?:Heading\s*|H)\d+",style or "",re.I): return None
    m=NUMBERED_HEADING.match(text.strip())
    if m: return m.group(1),m.group(2).strip()
    m=ANNEX_HEADING.match(text.strip())
    if m: return m.group(1).upper(),(m.group(2).strip() or f"Annex {m.group(1)}")
    return None

def parse_docx(path):
    with ZipFile(path) as z: root=ET.fromstring(z.read("word/document.xml"))
    body=root.find(".//"+W+"body")
    records=[]; current=None; body_buf=[]; seen=False
    def flush():
        nonlocal current,body_buf
        if current is not None:
            text="\n".join(re.sub(r"[ \t]+"," ",x).strip() for x in body_buf if x.strip())
            current["text"]=text
            current["body_chars"]=len(text)
            current["content_hash"]=hashlib.sha256(text.encode()).hexdigest()[:16]
            records.append(current)
        current=None;body_buf=[]
    for node in list(body):
        if node.tag==W+"p":
            text=paragraph_text(node)
            if not text: continue
            style=node.find("./"+W+"pPr/"+W+"pStyle")
            style_name=style.get(W+"val","") if style is not None else ""
            parsed=heading_info(text,style_name)
            if parsed:
                flush();seen=True
                number,title=parsed
                level=int(re.search(r"\d+",style_name).group())
                current={"clause_num":number,"clause_title":title,"level":level,
                         "status":"void" if re.match(r"(?i)^\s*\(?void\)?\s*$",title) else "active"}
                continue
            if current is not None and (seen or text): body_buf.append(text)
        elif node.tag==W+"tbl" and current is not None:
            body_buf.append(table_text(node))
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
