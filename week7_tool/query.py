#!/usr/bin/env python3
"""Fetch top-k context for a candidate, category, or parent/branch."""
import argparse
import csv
import json
from pathlib import Path

OUT=Path(__file__).resolve().parent/"output"

def csv_rows(path):
    with path.open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--candidate",help="candidate ID")
    ap.add_argument("--category",choices=("Functional","Operational","Unresolved"))
    ap.add_argument("--parent",help="exact structure/path label (falls back to substring only when there is no exact match)")
    ap.add_argument("--limit",type=int,default=20)
    ap.add_argument("--top-k",type=int,default=8)
    args=ap.parse_args()
    classes=csv_rows(OUT/"candidate_classifications.csv")
    by_id={r["candidate_id"]:r for r in classes}
    selected=set()
    match_mode=None
    if args.candidate:selected.add(args.candidate)
    elif args.category:selected.update(r["candidate_id"] for r in classes if r["primary_category_draft"]==args.category)
    elif args.parent:
        branch_rows=csv_rows(OUT/"branch_membership.csv")
        needle=args.parent.strip().lower()
        exact=[r for r in branch_rows if needle in [x.strip().lower() for x in r["branch_path"].replace("/", " / ").split("/")]]
        # Also accept a full branch path as an exact label.
        if not exact:
            exact=[r for r in branch_rows if r["branch_path"].strip().lower()==needle]
        if exact:
            match_mode="exact segment or path"
            for r in exact: selected.add(r["candidate_id"])
        else:
            match_mode="substring fallback"
            for r in branch_rows:
                if needle in r["branch_path"].lower(): selected.add(r["candidate_id"])
    else: ap.error("provide --candidate, --category, or --parent")
    packs={}
    with (OUT/"evidence_packs.jsonl").open(encoding="utf-8") as f:
        for line in f:
            x=json.loads(line)
            if x["candidate_id"] in selected:packs[x["candidate_id"]]=x
    out=[]
    for cid in sorted(selected)[:args.limit]:
        r=by_id.get(cid)
        if not r:continue
        p=packs.get(cid,{})
        out.append({"candidate_id":cid,"field":r["field"],"structure":r["structure"],
            "category_draft":r["primary_category_draft"],"confidence":r["confidence"],
            "scope_status":r["scope_status"],"containment_paths":p.get("containment_paths",[]),
            "top_k":p.get("top_k",[])[:args.top_k]})
    result={"selected_count":len(selected),"returned":len(out),"items":out}
    if match_mode: result["parent_match_mode"]=match_mode
    print(json.dumps(result,indent=2,ensure_ascii=False))

if __name__=="__main__":main()
