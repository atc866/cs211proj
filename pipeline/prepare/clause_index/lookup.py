"""Build and query an offline Week 5 parameter-to-clause lookup. No model calls."""
import argparse, bisect, collections, csv, hashlib, json, re, sqlite3, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PROJECT=ROOT.parents[2]
sys.path.insert(0,str(PROJECT/'pipeline/prepare/inventory'))
from week4 import parse_fields
SPEC='TS 38.331'; VERSION='19.3.0'
TOKEN=re.compile(r'[A-Za-z][A-Za-z0-9-]*')
ASSIGN=re.compile(r'^([A-Z][A-Za-z0-9-]*)\s*::=',re.M)
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def build(inventory,source,out):
    out.mkdir(parents=True,exist_ok=True)
    data=json.loads(inventory.read_text(encoding='utf-8'))
    candidates=data['candidates']
    clauses=[json.loads(line) for line in source.read_text(encoding='utf-8').splitlines() if line.strip()]
    names={c['field'] for c in candidates}
    definitions=collections.defaultdict(list); mentions=collections.defaultdict(dict)
    by_leaf = collections.defaultdict(set)
    clause_data={}
    for i,c in enumerate(clauses):
        cid=f"{c['clause_num']}@{c.get('number_occurrence',1)}"
        c=dict(c,clause_id=cid,specification=SPEC,version=VERSION)
        clause_data[cid]=c
        text=c['text']; starts=[0]+[m.end() for m in re.finditer('\n',text)]
        for m in TOKEN.finditer(text):
            if m[0] in names:
                mentions[m[0]].setdefault(cid,[]).append(bisect.bisect_right(starts,m.start()))
        assigns=list(ASSIGN.finditer(text))
        for j,m in enumerate(assigns):
            end=assigns[j+1].start() if j+1<len(assigns) else len(text)
            segment=text[m.start():end]
            for f in parse_fields(segment,bisect.bisect_right(starts,m.start())):
                definitions[(m[1],f['field_path'])].append((cid,f['line'],f['datatype']))
                by_leaf[m[1], f['field_path'].rsplit('.', 1)[-1], f['datatype']].add(f['field_path'])
    output=[]; stats=collections.Counter()
    for row in candidates:
        inventory_path = row['field_path']
        resolved_path = inventory_path
        exact = definitions.get((row['structure'], inventory_path), [])
        match_kind = 'exact_path'
        reason = None
        if exact and not any(dtype == row['datatype'] for _, _, dtype in exact):
            reason = 'The exact declaration path has a different ASN.1 datatype.'
        if not exact:
            alternatives = by_leaf.get((row['structure'], row['field'], row['datatype']), set())
            reason = ('No same-structure declaration matches the field name and datatype.'
                      if not alternatives else 'Several declarations match the field name and datatype.')
            if len(alternatives) == 1:
                option = next(iter(alternatives))
                declarations = definitions[row['structure'], option]
                compatible = [hit for hit in declarations if hit[2] == row['datatype']]
                if option.endswith('.' + inventory_path) and len(compatible) == 1:
                    resolved_path = option
                    exact = compatible
                    match_kind = 'unique_same_structure_suffix_and_datatype'
                    reason = None
                else:
                    reason = ('The inventory path is not a suffix of the declaration path.'
                              if not option.endswith('.' + inventory_path)
                              else 'The candidate has multiple compatible declaration locations.')
        matched={cid:[] for cid,_,dtype in exact if dtype==row['datatype']}
        for cid,line,dtype in exact:
            if dtype==row['datatype']: matched[cid].append(line)
        hits=[]
        for cid,lines in mentions.get(row['field'],{}).items():
            c=clause_data[cid]
            direct=cid in matched
            basis = ('unique same-structure declaration with the inventory path as a suffix and exact datatype'
                     if direct and match_kind != 'exact_path' else
                     'structure, nested field path and datatype match in ASN.1 declaration'
                     if direct else 'exact field-name occurrence only; identity and relevance unresolved')
            hits.append({'clause_id':cid,'basis':basis,'structural_match':direct,'lines':sorted(set(lines)),'declaration_lines':matched.get(cid,[])})
        # A field declaration should also be an exact name occurrence.
        assert set(matched)<=set(mentions.get(row['field'],{}))
        hits.sort(key=lambda h:(not h['structural_match'],h['clause_id']))
        status='structural definition match found' if matched else 'name matches only' if hits else 'no exact name match'
        stats[status]+=1
        output.append({'candidate_id':row['candidate_id'],'structure':row['structure'],'field':row['field'],
                       'field_path':resolved_path,'inventory_field_path':inventory_path,
                       'resolved_field_path':resolved_path if matched else None,
                       'declaration_match':match_kind if matched else 'unresolved',
                       'unresolved_declaration_reason':reason,
                       'datatype':row['datatype'],'markdown_sections':row.get('markdown_sections',[]),
                       'markdown_clause':row.get('clause',''),'source_entry':row['source_entry'],'status':status,'hits':hits})
    manifest={'specification':SPEC,'version':VERSION,'inventory_file':str(inventory),'inventory_sha256':sha(inventory),'clause_file':str(source),'clause_sha256':sha(source),'candidate_count':len(output),'clause_count':len(clauses),'status_counts':dict(stats),'matching':'Case-sensitive complete ASN.1 name tokens. Structural matches additionally use containing named type, nested field path, and datatype. Matches do not establish behavior or project relevance.','text_preservation':'Complete parsed clause text is retained unchanged. Parser whitespace normalization and table serialization already occurred upstream. Preview windows are not complete evidence; open the full clause and parent context. External references are not resolved.'}
    manifest['remapped_candidate_ids'] = [r['candidate_id'] for r in output if r['field_path'] != r['inventory_field_path']]
    manifest['unresolved_candidate_ids'] = [r['candidate_id'] for r in output if r['resolved_field_path'] is None]
    manifest['unresolved_declaration_reasons'] = {
        r['candidate_id']: r['unresolved_declaration_reason']
        for r in output if r['resolved_field_path'] is None
    }
    db=sqlite3.connect(out/'lookup.sqlite'); db.executescript('DROP TABLE IF EXISTS candidates; DROP TABLE IF EXISTS clauses; DROP TABLE IF EXISTS hits; DROP TABLE IF EXISTS metadata; CREATE TABLE candidates(candidate_id TEXT PRIMARY KEY,structure TEXT,field TEXT,field_path TEXT,record_json TEXT); CREATE TABLE clauses(clause_id TEXT PRIMARY KEY,clause_num TEXT,text TEXT,record_json TEXT); CREATE TABLE hits(candidate_id TEXT,clause_id TEXT,structural_match INTEGER,record_json TEXT); CREATE INDEX hit_candidate ON hits(candidate_id); CREATE TABLE metadata(record_json TEXT);')
    db.execute('INSERT INTO metadata VALUES (?)',(json.dumps(manifest),))
    for c in clause_data.values(): db.execute('INSERT INTO clauses VALUES (?,?,?,?)',(c['clause_id'],c['clause_num'],c['text'],json.dumps(c,ensure_ascii=False)))
    for r in output:
        db.execute('INSERT INTO candidates VALUES (?,?,?,?,?)',(r['candidate_id'],r['structure'],r['field'],r['field_path'],json.dumps(r,ensure_ascii=False)))
        db.executemany('INSERT INTO hits VALUES (?,?,?,?)',[(r['candidate_id'],h['clause_id'],int(h['structural_match']),json.dumps(h)) for h in r['hits']])
    db.commit(); db.close()
    payload=json.dumps({'manifest':manifest,'candidates':output,'clauses':clause_data},ensure_ascii=False).replace('<','\\u003c')
    template=(ROOT/'lookup_template.html').read_text(encoding='utf-8')
    (out/'lookup.html').write_text(template.replace('__LOOKUP_DATA__',payload),encoding='utf-8')
    (out/'build_report.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    with (out/'match_summary.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['candidate_id','structure','field_path','status','structural_clause_ids','name_only_clause_ids','inventory_field_path','resolved_field_path','declaration_match'])
        for r in output:
            writer.writerow([r['candidate_id'],r['structure'],r['field_path'],r['status'],'; '.join(h['clause_id'] for h in r['hits'] if h['structural_match']),'; '.join(h['clause_id'] for h in r['hits'] if not h['structural_match']),r['inventory_field_path'],r['resolved_field_path'],r['declaration_match']])
    print(json.dumps(manifest,indent=2))
def query(out,args):
    db=sqlite3.connect(out/'lookup.sqlite')
    if args.clause:
        records=db.execute('SELECT record_json FROM clauses WHERE clause_num=? OR clause_id=?',(args.clause,args.clause)).fetchall()
    elif args.candidate:
        records=db.execute('SELECT record_json FROM candidates WHERE candidate_id=?',(args.candidate,)).fetchall()
    else:
        records=db.execute('SELECT record_json FROM candidates WHERE instr(lower(structure || " " || field_path),lower(?))>0 LIMIT ?', (args.search,args.limit)).fetchall()
    print(json.dumps([json.loads(r[0]) for r in records],indent=2,ensure_ascii=False)); db.close()
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('command',choices=['build','query']); p.add_argument('--inventory',type=Path,default=PROJECT/'data/inventory/parameters.json'); p.add_argument('--clauses',type=Path,default=PROJECT/'pipeline/prepare/parsing/38331-j30.jsonl'); p.add_argument('--out',type=Path,default=ROOT/'output'); p.add_argument('--search',default=''); p.add_argument('--candidate'); p.add_argument('--clause'); p.add_argument('--limit',type=int,default=10); args=p.parse_args()
    if args.command=='build': build(args.inventory,args.clauses,args.out)
    else: query(args.out,args)
if __name__=='__main__': main()
