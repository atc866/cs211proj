import json,re,csv,collections,hashlib
from pathlib import Path
root=Path(__file__).resolve().parent
source=root.parent/'guidance'/'reference'/'TS38331_Security_Handover_IE_Inventory.md'
out=root/'output_all'; d=json.loads((out/'inventory.json').read_text(encoding='utf-8')); lines=source.read_text(encoding='utf-8-sig').splitlines(); pool=d['evidence_pool']; candidates=d['candidates']
sections={int(m.group(1)):i for i,s in enumerate(lines) if (m:=re.match(r'^## (\d+)\.',s))}
def span(n): return range(sections[n]+1,sections.get(n+1,len(lines)))
index_rows=[(i+1,lines[i]) for n in (5,6) for i in span(n) if lines[i].startswith('| `')]
covered={pool[e]['line_start'] for c in candidates for e in c['evidence'] if pool[e]['kind']=='field_index'}
missing=[{'line':n,'text':v} for n,v in index_rows if n not in covered]
type_heads=[(i+1,re.match(r'^### `([^`]+)`',lines[i]).group(1)) for i in span(7) if re.match(r'^### `([^`]+)`',lines[i])]
by_line={x['line']:x for x in d['types']}; missing_types=[{'line':n,'name':v} for n,v in type_heads if n not in by_line]
items=[]
def add(kind,name,line,section,details='',source_entry='',clause='',page='',field_count=''):
 items.append({'kind':kind,'name':name,'markdown_section':section,'markdown_line':line,'source_entry':source_entry,'clause':clause,'printed_start_page':page,'field_count':field_count,'details':details})
for i in span(4):
 m=re.match(r'^\| \[([^\]]+)\]\([^)]*\) \|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)',lines[i])
 if m: add('core_ie_entry',m[1],i+1,4,m[5].strip(),m[1],m[2].strip(),m[3].strip())
for t in d['types']: add('named_type',t['structure'],t['line'],7,t['inventory_group'],t['source_entry'],t['clause'],t['printed_start_page'],t['field_count'])
for i in span(9):
 m=re.match(r'^\| \[([^\]]+)\]\([^)]*\) \|\s*([^|]+)\|\s*([^|]+)\|',lines[i])
 if m: add('carrier_message',m[1],i+1,9,'Message; full text retained in Markdown',m[1],m[2].strip(),m[3].strip())
for i in span(10):
 m=re.match(r'^### (.+)$',lines[i])
 if m: add('ue_variable',m[1],i+1,10,'Internal UE state; fields not extracted by existing helper',m[1],'7.4')
for i in span(11):
 m=re.match(r'^([a-zA-Z][\w-]*)\s+(INTEGER|[A-Za-z][\w-]*)\s*::=\s*(\S+)',lines[i])
 if m: add('constraint',m[1],i+1,11,lines[i].strip(),'', '6.4')
with (out/'other_inventory_items.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(items[0])); w.writeheader(); w.writerows(items)
indexed=sum(1 for x in candidates if x['indexed_candidate']); counts=collections.Counter(x['kind'] for x in items)
report={'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'field_count':len(candidates),'indexed_field_count':indexed,'section_5_6_rows':len(index_rows),'index_rows_with_evidence':len(index_rows)-len(missing),'uncovered_index_rows':missing,'section_7_type_headings':len(type_heads),'type_headings_missing':missing_types,'other_items':dict(counts),'named_types_without_extracted_fields':sum(t['field_count']==0 for t in d['types']),'extraction_warnings':d['extraction_warnings'],'limitations':['Coverage checks verify representation of index rows and type headings; they do not independently prove every ASN.1 field is correctly parsed.','Fields inside section 9 messages and section 10 variables are not recursively extracted by this helper.','Constraint entries and carrier messages may provide context rather than classification targets.','Printed page is the containing type start, not necessarily the field page.','JSON matching status does not determine relevance or classification.']}
(out/'coverage_report.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k not in ('uncovered_index_rows','type_headings_missing','extraction_warnings')},indent=2));print('uncovered',len(missing),'missing type',len(missing_types),'warnings',len(d['extraction_warnings']))
