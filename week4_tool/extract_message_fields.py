import csv, hashlib, html, json, re
from pathlib import Path
from collections import Counter
from week4 import parse_fields, section_spans, blocks
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT.parent/'guidance'/'reference'/'TS38331_Security_Handover_IE_Inventory.md'
OUT=ROOT/'output_all'
lines=SOURCE.read_text(encoding='utf-8-sig').splitlines()
spans=section_spans(lines)
data=json.loads((OUT/'inventory.json').read_text(encoding='utf-8'))
records={}
for r in data['candidates']:
    key=(r['structure'],r['field_path'])
    refs=[]
    for eid in r['evidence']:
        ev=data['evidence_pool'][eid]
        if ev['kind'] not in ('field_index','declaration'): continue
        sec=next((s for s,(start,end) in spans.items() if start <= ev.get('line_start',0)-1 < end),None)
        if sec in (5,6,7): refs.append({'section':sec,'line':ev['line_start'],'end_line':ev['line_end'],'entry':r['source_entry'],'declaration':ev['text']})
    records[key]={'candidate_id':r['candidate_id'],'structure':r['structure'],'field':r['field'],'field_path':r['field_path'],'datatype':r['datatype'],'source_entry':r['source_entry'],'clause':r['clause'],'indexed_899':r['indexed_candidate'],'occurrences':refs,'matching_notes':[]}
assign_re=re.compile(r'^\s*([A-Z][A-Za-z0-9-]*)\s*::=')
stats=Counter(); missing_end=[]
for sec in (9,10):
    start,end=spans[sec]
    for a,b in blocks(lines,start,end):
        entry=lines[a][4:].strip(); i=a+1
        while i<b:
            if not re.match(r'^\s*--\s*ASN1START\b',lines[i]): i+=1; continue
            begin=i+1; j=begin
            while j<b and not re.match(r'^\s*--\s*ASN1STOP\b',lines[j]): j+=1
            if j==b: missing_end.append({'section':sec,'entry':entry,'line':i+1})
            assignments=[(k,m.group(1)) for k in range(begin,j) if (m:=assign_re.match(lines[k]))]
            stats[f'section_{sec}_asn1_blocks']+=1
            stats[f'section_{sec}_assignments']+=len(assignments)
            for index,(pos,name) in enumerate(assignments):
                stop=assignments[index+1][0] if index+1<len(assignments) else j
                text='\n'.join(lines[pos:stop]); fields=parse_fields(text,pos+1)
                for f in fields:
                    stats[f'section_{sec}_field_occurrences']+=1
                    key=(name,f['field_path']); existing=records.get(key)
                    if existing is None:
                        ident='W4-'+hashlib.sha256(json.dumps(name+'.'+f['field_path'],sort_keys=True).encode()).hexdigest()[:16]
                        existing={'candidate_id':ident,'structure':name,'field':f['field'],'field_path':f['field_path'],'datatype':f['datatype'],'source_entry':entry,'clause':'7.4' if sec==10 else ('11.2.2' if entry in {'CG-CandidateList','HandoverCommand','HandoverPreparationInformation','CG-Config','CG-ConfigInfo','MeasurementTimingConfiguration'} else '6.2.2'),'indexed_899':False,'occurrences':[],'matching_notes':[]}
                        records[key]=existing; stats[f'section_{sec}_new_records']+=1
                    elif existing['datatype']!=f['datatype']:
                        existing['matching_notes'].append(f"Section {sec} line {f['line']} has datatype {f['datatype']}, versus {existing['datatype']} in an existing record; inspect before treating as identical.")
                    existing['occurrences'].append({'section':sec,'line':f['line'],'end_line':f['end_line'],'entry':entry,'declaration':f['declaration']})
            i=j+1
result=sorted(records.values(),key=lambda r:(r['structure'].lower(),r['field_path'].lower()))
for r in result:
    r['markdown_sections']=sorted({o['section'] for o in r['occurrences']})
    r['matching_notes']=list(dict.fromkeys(r['matching_notes']))
OUT.mkdir(exist_ok=True)
(OUT/'fields_with_sections.json').write_text(json.dumps({'source':str(SOURCE),'section_scope':'Structured declarations and field-index rows in Markdown sections 5, 6, 7, 9, and 10; not every prose mention.','records':result},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (OUT/'fields_with_sections.csv').open('w',encoding='utf-8-sig',newline='') as f:
    cols=['candidate_id','structure','field','field_path','datatype','source_entry','clause','indexed_899','markdown_sections','source_locations','matching_notes']
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader()
    for r in result:
        row={k:r[k] for k in cols if k in r}; row['markdown_sections']=', '.join(map(str,r['markdown_sections'])); row['source_locations']='; '.join(f"section {x['section']} line {x['line']} ({x['entry']})" for x in r['occurrences']); row['matching_notes']='; '.join(r['matching_notes']); w.writerow(row)
summary={'original_records':len(data['candidates']),'total_records':len(result),'new_records':len(result)-len(data['candidates']),'section_records':{str(s):sum(s in r['markdown_sections'] for r in result) for s in (5,6,7,9,10)},'extraction_stats':dict(stats),'type_mismatch_records':sum(bool(r['matching_notes']) for r in result),'unterminated_blocks':missing_end,'limitations':['Section lists reflect declarations or indexed rows in sections 5, 6, 7, 9 and 10, not incidental prose mentions or descriptions in other sections.','Fields are matched by named structure and nested field path; same-named types in different entries are not proven identical merely by matching those names. All occurrences and datatype differences are retained.','ASN.1 parser is tailored to this document, not a formal ASN.1 compiler.','Sections 9 and 10 contain supporting context and potentially unrelated fields; inclusion does not establish classification scope.']}
(OUT/'sections_9_10_report.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2))
