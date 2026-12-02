import unittest,tempfile,json,sys,types,sqlite3
from contextlib import closing
from pathlib import Path
from docx import Document
import lookup
sys.modules.setdefault('yaml',types.ModuleType('yaml'))
sys.path.insert(0,str(lookup.PROJECT/'pipeline/prepare/spec_helpers'))
from s02_parse_snapshots import parse_docx
class LookupTests(unittest.TestCase):
 def test_unnumbered_heading_and_table_retained(self):
  with tempfile.TemporaryDirectory(dir=lookup.ROOT) as tmp:
   p=Path(tmp)/'test.docx'; d=Document(); d.add_heading('6.3.2 Information elements',1); d.add_heading('ExampleConfig',2); d.add_paragraph('If enabled, use the following configuration.'); t=d.add_table(rows=1,cols=1); t.cell(0,0).text='ExampleConfig ::= SEQUENCE { timer INTEGER }'; d.add_heading('6.4 Next clause',1); d.add_paragraph('Other text'); d.save(p)
   cs=parse_docx(p,{'parsing':{'void_title_pattern':'^Void$','heading_style_prefix':'Heading','max_heading_level':9,'skip_before_first_match':True}})
   self.assertEqual(len(cs),2); self.assertIn('ExampleConfig',cs[0]['text']); self.assertIn('If enabled',cs[0]['text']); self.assertIn('timer INTEGER',cs[0]['text']); self.assertNotIn('Other text',cs[0]['text'])
 def test_matching_and_text_fidelity(self):
  with tempfile.TemporaryDirectory(dir=lookup.ROOT) as tmp:
   p=Path(tmp); original='If enabled:\nExampleConfig ::= SEQUENCE { timer INTEGER }\nOtherwise stop.'
   (p/'clauses.jsonl').write_text(json.dumps({'clause_num':'6.3','clause_title':'Config','parent':None,'text':original})+'\n',encoding='utf8')
   rows=[{'candidate_id':str(i),'structure':s,'field':f,'field_path':f,'datatype':'INTEGER','source_entry':s} for i,(s,f) in enumerate([('ExampleConfig','timer'),('OtherConfig','timer'),('ExampleConfig','time')])]
   (p/'inventory.json').write_text(json.dumps({'candidates':rows}),encoding='utf8'); lookup.build(p/'inventory.json',p/'clauses.jsonl',p/'out')
   db=sqlite3.connect(p/'out/lookup.sqlite'); result=[json.loads(x[0]) for x in db.execute('select record_json from candidates order by candidate_id')]
   self.assertEqual([r['status'] for r in result],['structural definition match found','name matches only','no exact name match']); self.assertEqual(db.execute('select text from clauses').fetchone()[0],original); db.close()
 def test_short_path_requires_unique_structure_and_datatype(self):
  with tempfile.TemporaryDirectory(dir=lookup.ROOT) as tmp:
   p=Path(tmp)
   text="\n".join([
    "ExampleConfig ::= SEQUENCE {",
    "branch SEQUENCE { timer INTEGER },",
    "left SEQUENCE { repeated INTEGER },",
    "right SEQUENCE { repeated INTEGER }",
    "}",
   ])
   source={'clause_num':'6.3','clause_title':'Config','text':text}
   (p/'clauses.jsonl').write_text(json.dumps(source)+'\n',encoding='utf8')
   values=[('timer','INTEGER'),('timer','BOOLEAN'),('repeated','INTEGER')]
   rows=[{'candidate_id':str(i),'structure':'ExampleConfig','field':name,
          'field_path':name,'datatype':dtype,'source_entry':'ExampleConfig'}
         for i,(name,dtype) in enumerate(values)]
   (p/'inventory.json').write_text(json.dumps({'candidates':rows}),encoding='utf8')
   lookup.build(p/'inventory.json',p/'clauses.jsonl',p/'out')
   with closing(sqlite3.connect(p/'out/lookup.sqlite')) as db:
    found=[json.loads(r[0]) for r in db.execute('select record_json from candidates order by candidate_id')]
   self.assertEqual([r['resolved_field_path'] for r in found],['branch.timer',None,None])
   self.assertEqual(found[0]['inventory_field_path'],'timer')
   self.assertEqual(found[0]['candidate_id'],'0')
if __name__=='__main__': unittest.main()
