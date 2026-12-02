import copy
import json
import unittest
from collections import defaultdict
from types import SimpleNamespace
from pathlib import Path
import week4 as w
import json_enrichment as j


def candidate():
    return {'candidate_id':'TEST-1','structure':'Parent','field':'setting','field_path':'setting',
            'datatype':'SettingType','specification':'TS 38.331 V19.3.0','source_entry':'Parent',
            'inventory_group':'Test','evidence':[], 'suggested_groups':[]}


def ie(ident='IE-1', spec='TS 38.331', version='V19.3.0'):
    return {'id':ident,'name':'setting','datatype':'SettingType','roles':['field'],
        'source':{'spec':spec,'version':version,'definition_method':'field_description_table'},
        'ancestor_paths':[['Parent','setting']], 'parents':[], 'children':[],
        'definition':'This field identifies the selected object for the operation.'}


def refs(items):
    return SimpleNamespace(ie={x['id']:x for x in items}, ie_positions={x['id']:i for i,x in enumerate(items)},
        lookup=lambda name:([x['id'] for x in items if x['name']==name],False),
        path=lambda name:'C:/example/'+name)


class MatchingTests(unittest.TestCase):
    def test_same_name_wrong_spec_rejected(self):
        row=candidate()
        result=j.find_field(row, refs([ie(spec='TS 36.331')]))
        self.assertEqual(result['status'],'needs context check')
        self.assertEqual(result['description'],'')
        self.assertFalse(row['evidence'])

    def test_wrong_version_rejected(self):
        result=j.find_field(candidate(), refs([ie(version='V18.0.0')]))
        self.assertEqual(result['status'],'needs context check')

    def test_parent_required(self):
        record=ie();record['ancestor_paths']=[['OtherParent','setting']]
        result=j.find_field(candidate(), refs([record]))
        self.assertEqual(result['status'],'needs context check')

    def test_named_datatype_required(self):
        record=ie();record['datatype']='UnrelatedType'
        result=j.find_field(candidate(), refs([record]))
        self.assertEqual(result['status'],'needs context check')

    def test_sequence_of_member_must_agree(self):
        record=ie();record['datatype']='SEQUENCE OF ChildType'
        row=candidate();row['datatype']='SEQUENCE'
        row['evidence']=[{'kind':'declaration','text':'setting SEQUENCE (SIZE (1..4)) OF ChildType OPTIONAL'}]
        self.assertTrue(j.datatype_compatible(row,record))
        record['datatype']='SEQUENCE OF UnrelatedType'
        self.assertFalse(j.datatype_compatible(row,record))

    def test_two_contextual_matches_are_ambiguous(self):
        row=candidate();result=j.find_field(row,refs([ie(),ie(ident='IE-2')]))
        self.assertEqual(result['status'],'ambiguous')
        self.assertFalse(row['evidence'])

    def test_unscoped_description_not_promoted(self):
        record=ie();record['source']['definition_method']='field_description_table_unscoped'
        row=candidate();result=j.find_field(row,refs([record]))
        self.assertIn('scope check',result['description_status'])
        self.assertIn('possible_description',result)
        self.assertFalse(row['evidence'])

    def test_merged_description_not_promoted(self):
        record=ie();record['occurrence_count']=12
        row=candidate();result=j.find_field(row,refs([record]))
        self.assertIn('scope check',result['description_status'])
        self.assertEqual(result['relationships']['scope'],'aggregated across occurrences')

    def test_unknown_version_record_is_flagged(self):
        row=candidate();result=j.find_field(row,refs([ie(version='')]))
        self.assertEqual(result['status'],'matched')
        self.assertIn('version check',result['description_status'])
        self.assertFalse(row['evidence'])

    def test_scoped_definition_has_exact_json_pointer_and_quote(self):
        row=candidate();result=j.find_field(row,refs([ie()]))
        self.assertEqual(result['description_status'],'source-scoped description')
        self.assertEqual(row['evidence'][0]['json_pointer'],'/entries/0/definition')
        task=w.task_row(dict(row,json_enrichment=dict(result,glossary=[] ,glossary_omitted=0)))
        ans={'candidate_id':row['candidate_id'],'purpose':'Identify an object','procedure':'unknown',
            'primary_category':'functional','secondary_role':'','rationale':'The source describes identification.',
            'comparison_group':'test','missing_evidence':'','citations':[{'evidence_id':row['evidence'][0]['evidence_id'],
            'quote':ie()['definition']}]}
        self.assertEqual(w.validate([ans],[task]),[ans])

    def test_group_membership_does_not_classify(self):
        row=candidate();other=copy.deepcopy(row);other['candidate_id']='TEST-2';other['field']='other'
        groups=j.suggest_groups([row,other])
        self.assertEqual(len(groups),3)
        self.assertTrue(all(g['member_count']==2 for g in groups))
        self.assertNotIn('primary_category',row)


class ActualJsonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.refs=j.ReferenceFiles(w.DEFAULT_SOURCE.parent)
        cls.data=w.extract(w.DEFAULT_SOURCE)

    def test_actual_index_lookup_and_lte_t304_rejection(self):
        ids,fallback=self.refs.lookup('t304')
        self.assertFalse(fallback)
        self.assertGreaterEqual(len(ids),2)
        row=copy.deepcopy(next(r for r in self.data['candidates'] if r['structure']=='ReconfigurationWithSync' and r['field']=='t304'))
        result=j.find_field(row,self.refs)
        self.assertEqual([r['id'] for r in result['matched_records']],['IE-002624'])
        self.assertEqual(result['description'],'')
        self.assertTrue(any(r['spec']=='TS 36.331' for r in result['rejected_records']))

    def test_real_ciphering_glossary_and_source_pointer(self):
        row=copy.deepcopy(next(r for r in self.data['candidates'] if r['structure']=='SecurityAlgorithmConfig' and r['field']=='cipheringAlgorithm'))
        row['json_enrichment']=j.find_field(row,self.refs)
        j.glossary_for(row,self.refs)
        self.assertIn('ciphering algorithm',row['json_enrichment']['description'])
        self.assertTrue(row['json_enrichment']['glossary'])
        for ev in row['evidence']:
            if ev['kind']=='json_definition':
                pos=int(ev['json_pointer'].split('/')[2])
                # The pointer identifies the original list row, not an invented locator.
                ident=next(i for i,p in self.refs.ie_positions.items() if p==pos)
                self.assertEqual(self.refs.ie[ident]['definition'],ev['text'])

    def test_enrich_twice_is_idempotent_and_keeps_candidates(self):
        data=dict(self.data,candidates=copy.deepcopy(self.data['candidates'][:4]))
        before=[r['candidate_id'] for r in data['candidates']]
        j.enrich(data,w.DEFAULT_SOURCE.parent)
        first=json.dumps(data,sort_keys=True)
        j.enrich(data,w.DEFAULT_SOURCE.parent)
        self.assertEqual(first,json.dumps(data,sort_keys=True))
        self.assertEqual(before,[r['candidate_id'] for r in data['candidates']])


if __name__=='__main__':
    unittest.main()
