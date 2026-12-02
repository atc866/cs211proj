import sys,types,json,collections
from pathlib import Path
sys.modules['yaml']=types.ModuleType('yaml')
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'spec_helpers'))
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from s02_parse_snapshots import parse_docx,parse_heading_text,heading_level,iter_block_items,table_text
from speclib import normalize_text
root=Path(__file__).parent
cfg={'parsing':{'void_title_pattern':r'(?i)^\s*\(?void\)?\s*$','heading_style_prefix':'Heading','max_heading_level':9,'skip_before_first_match':True}}
for path in sorted(root.glob('*.docx')):
 print('\n'+path.name,flush=True)
 clauses=parse_docx(path,cfg)
 (root/(path.stem+'.jsonl')).write_text(''.join(json.dumps(c,ensure_ascii=False)+'\n' for c in clauses),encoding='utf-8')
 doc=Document(path); current=None; examples=[]
 for block in iter_block_items(doc):
  if isinstance(block,Paragraph):
   if heading_level(block,'Heading',9):
    p=parse_heading_text(block.text); current=p if p else None
   elif current and len(examples)<2 and 'if ' in block.text.lower() and len(block.text)>80:
    matches=[c for c in clauses if c['clause_num']==current[0] and c['clause_title']==current[1]]
    if len(matches)==1 and normalize_text(block.text) in matches[0]['text']:
     examples.append(('condition',current[0],block.text[:130]))
  elif isinstance(block,Table) and current:
   if sum(x[0]=='table' for x in examples)<2:
    matches=[c for c in clauses if c['clause_num']==current[0] and c['clause_title']==current[1]]
    text=normalize_text(table_text(block))
    if len(matches)==1 and len(text)>40 and text in matches[0]['text']:
     examples.append(('table',current[0],text[:130]))
  if sum(x[0]=='condition' for x in examples)>=2 and sum(x[0]=='table' for x in examples)>=2: break
 for kind,num,sample in examples: print(kind,num,repr(sample),flush=True)
 print('clauses',len(clauses),'duplicates',[(c['clause_num'],c['clause_title'],c['number_occurrence'],c['body_chars']) for c in clauses if c['duplicate_number']],flush=True)
 if '24501' in path.name:
  dup=[c for c in clauses if c['clause_num']=='8.2.6.35']; assert len(dup)==2 and all(c['body_chars'] for c in dup) and all(c['duplicate_number'] for c in dup)
 assert sum(x[0]=='condition' for x in examples)>=2 and sum(x[0]=='table' for x in examples)>=2
