import json, hashlib
from pathlib import Path
from week4 import section_spans,blocks,make_evidence,export
ROOT=Path(__file__).resolve().parent; src=ROOT.parents[2]/'data'/'source'/'parameter_inventory.md'; prev=ROOT/'output_all'; out=ROOT/'output_complete'; out.mkdir(exist_ok=True)
data=json.loads((prev/'inventory.json').read_text(encoding='utf8')); sections=json.loads((prev/'fields_with_sections.json').read_text(encoding='utf8')); lines=src.read_text(encoding='utf8').splitlines(); spans=section_spans(lines)
by_id={r['candidate_id']:r for r in data['candidates']}; pool=data['evidence_pool']; added=0
context={}
for sec in (9,10):
 for a,b in blocks(lines,*spans[sec]):
  entry=lines[a][4:].strip(); segments=[]; start=None; in_asn=False
  for i in range(a+1,b+1):
   line=lines[i] if i<b else '-- ASN1START'
   if line.strip().startswith('-- ASN1START'):
    if start is not None and start<i: segments.append((start,i))
    start=None; in_asn=True
   elif line.strip().startswith('-- ASN1STOP'):
    in_asn=False; start=i+1
   elif not in_asn and start is None: start=i
  context[(sec,entry)]=segments
for item in sections['records']:
 r=by_id.get(item['candidate_id'])
 if r is None:
  added+=1; r={'candidate_id':item['candidate_id'],'structure':item['structure'],'field':item['field'],'field_path':item['field_path'],'datatype':item['datatype'],'source_entry':item['source_entry'],'clause':item['clause'],'printed_parent_start_page':'','inventory_group':'Message or UE variable context; relevance not established','specification':'TS 38.331 V19.3.0','scope_origins':[],'evidence':[],'indexed_candidate':False,'scope_note':'Field extracted from a message or UE variable; project relevance not established.'}; data['candidates'].append(r); by_id[r['candidate_id']]=r
 r['markdown_sections']=item['markdown_sections']
 for occ in item['occurrences']:
  if occ['section'] not in (9,10): continue
  origin='message_section_9' if occ['section']==9 else 'ue_variable_section_10'
  if origin not in r['scope_origins']: r['scope_origins'].append(origin)
  ev=make_evidence(src,occ['line'],occ['end_line'],occ['declaration'],'declaration'); pool[ev['evidence_id']]=ev
  if ev['evidence_id'] not in r['evidence']: r['evidence'].append(ev['evidence_id'])
  for a,b in context.get((occ['section'],occ['entry']),[]):
   ev=make_evidence(src,a+1,b,'\n'.join(lines[a:b]),'entry_context'); pool[ev['evidence_id']]=ev
   if ev['evidence_id'] not in r['evidence']: r['evidence'].append(ev['evidence_id'])
 r['section_match_notes']=item['matching_notes']
data['candidate_count']=len(data['candidates']); data['scope']='combined'; data['scope_description']='Fields from sections 5, 6, 7, 9, and 10; broader than confirmed classification scope.'; data['review_source_hash']=hashlib.sha256((data['review_source_hash']+'|sections9and10-v1').encode()).hexdigest()
data['candidates'].sort(key=lambda r:(r['structure'].lower(),r['field_path'].lower()))
(out/'inventory.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(ROOT.parents[2]/'data'/'inventory'/'parameters.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
expanded=dict(data); expanded.pop('evidence_pool')
expanded['candidates']=[dict(r,evidence=[pool[e] for e in r['evidence']]) for r in data['candidates']]
export(expanded,out)
print('records',len(data['candidates']),'added',added,'section location labels',sum(bool(r.get('markdown_sections')) for r in data['candidates']))
