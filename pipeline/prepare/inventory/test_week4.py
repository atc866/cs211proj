"""Offline regression checks. Run: python -m unittest -v"""
import copy
import csv
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import week4 as w


class ParserTests(unittest.TestCase):
    def test_nested_choices_multiline_and_enum(self):
        code = '''Example ::= SEQUENCE {
 count INTEGER (0..12),
 mode ENUMERATED {enabled, disabled},
 route CHOICE {
   uplink Target,
   nested SEQUENCE {
     timer ENUMERATED {ms50, ms100}
   }
 } OPTIONAL, -- Cond Route
 ...,
 [[ extension SEQUENCE (SIZE (1..2)) OF Other OPTIONAL ]]
}'''
        rows = w.parse_fields(code, 100)
        self.assertEqual([r['field_path'] for r in rows],
                         ['count', 'mode', 'route', 'route.uplink', 'route.nested',
                          'route.nested.timer', 'extension'])
        self.assertIn('-- Cond Route', rows[2]['declaration'])
        self.assertEqual(rows[0]['line'], 101)

    def test_scalar_and_list_alias_are_not_fields(self):
        self.assertEqual(w.parse_fields('Timer ::= ENUMERATED {ms1, ms2}', 1), [])
        self.assertEqual(w.parse_fields('List ::= SEQUENCE (SIZE (1..4)) OF Thing', 1), [])

    def test_multiline_field_type(self):
        rows = w.parse_fields('X ::= SEQUENCE {\n field\n   INTEGER (0..9)\n}', 1)
        self.assertEqual(rows[0]['field_path'], 'field')


class InventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = w.extract(w.DEFAULT_SOURCE)

    def test_scope_and_actual_known_fields(self):
        self.assertEqual(len(self.data['types']), 1244)
        self.assertEqual(len(self.data['candidates']), self.data['indexed_count'])
        self.assertGreater(self.data['all_extracted_fields'], self.data['indexed_count'])
        keys = {(r['structure'], r['field_path']) for r in self.data['candidates']}
        self.assertIn(('ReconfigurationWithSync', 't304'), keys)
        self.assertIn(('ReconfigurationWithSync', 'newUE-Identity'), keys)
        self.assertIn(('SecurityAlgorithmConfig', 'cipheringAlgorithm'), keys)
        self.assertEqual(len(keys), len(self.data['candidates']))

    def test_declarations_trace_to_actual_lines(self):
        lines = w.DEFAULT_SOURCE.read_text(encoding='utf-8').splitlines()
        for row in self.data['candidates']:
            for ev in row['evidence']:
                original = '\n'.join(lines[ev['line_start']-1:ev['line_end']])
                self.assertIn(ev['text'], original)

    def test_different_parents_keep_same_field_separate(self):
        rows = [r for r in self.data['candidates'] if r['field'] == 'criticalExtensions']
        self.assertGreater(len(rows), 1)
        self.assertEqual(len({r['candidate_id'] for r in rows}), len(rows))

    def test_prompt_has_ciphering_description_and_locations(self):
        row = next(r for r in self.data['candidates'] if r['structure']=='SecurityAlgorithmConfig' and r['field']=='cipheringAlgorithm')
        evs = w.prompt_evidence(row)
        self.assertTrue(any(e['kind']=='description_window' and 'cipheringAlgorithm' in e['text'] for e in evs))
        self.assertTrue(all(e['file'] and e['line_start']>0 for e in evs))

    def test_missing_description_is_not_invented(self):
        row = next(r for r in self.data['candidates'] if r['structure']=='ReconfigurationWithSync' and r['field']=='t304')
        self.assertFalse(any(e['kind']=='description_window' for e in w.prompt_evidence(row)))

    def answer(self, row):
        return {'candidate_id': row['candidate_id'], 'purpose': '', 'procedure': 'unknown',
                'primary_category': 'unresolved', 'secondary_role': '', 'rationale': '',
                'comparison_group': 'test', 'missing_evidence': 'Need procedure context', 'citations': []}

    def test_reject_fabricated_quote_and_unknown_id(self):
        row = w.task_row(self.data['candidates'][0])
        answer = self.answer(row)
        answer['citations'] = [{'evidence_id': row['evidence'][0]['evidence_id'], 'quote':'THIS IS A FABRICATED SOURCE QUOTE'}]
        with self.assertRaises(ValueError):
            w.validate([answer], [row])
        answer = self.answer(row)
        answer['candidate_id'] = 'unknown'
        with self.assertRaises(ValueError):
            w.validate([answer], [row])

    def test_resolved_answer_requires_semantic_evidence(self):
        row = w.task_row(self.data['candidates'][0])
        ans = self.answer(row)
        ans.update(primary_category='functional', purpose='Something', rationale='A reason')
        with self.assertRaises(ValueError):
            w.validate([ans], [row])

    def test_partial_batch_rejected(self):
        rows = [w.task_row(r) for r in self.data['candidates'][:2]]
        with self.assertRaises(ValueError):
            w.validate([self.answer(rows[0])], rows)

    def test_resume_stale_and_manual_review_preservation(self):
        raw = self.data['candidates'][0]
        row = w.task_row(raw)
        task = {'candidates':[row]}
        with tempfile.TemporaryDirectory(dir=w.ROOT) as name:
            out = Path(name)
            self.assertTrue(out.resolve().is_relative_to(w.ROOT.resolve()))
            w.store_answers(out, task, [self.answer(row)], 'offline-test')
            drafts = w.load_drafts(out)
            self.assertTrue(w.current_draft(raw, drafts))
            changed = copy.deepcopy(raw)
            changed['datatype'] = 'Changed'
            self.assertFalse(w.current_draft(changed, drafts))
            data = dict(self.data, candidates=[raw])
            w.export(data, out)
            review = out / 'my_review.csv'
            with review.open(encoding='utf-8-sig', newline='') as fh:
                notes = list(csv.DictReader(fh))
            notes[0]['my_notes'] = 'Keep my decision'
            notes[0]['review_status'] = 'Reviewed'
            w.write_csv(review, notes)
            w.export(data, out)
            with review.open(encoding='utf-8-sig', newline='') as fh:
                kept = next(csv.DictReader(fh))
            self.assertEqual(kept['my_notes'], 'Keep my decision')
            self.assertEqual(kept['review_status'], 'Reviewed')

    def test_response_output_can_follow_reasoning_item(self):
        response = {'status':'completed','output':[{'type':'reasoning'},
            {'type':'message','content':[{'type':'output_text','text':'{"results": []}'}]}]}
        class MockResponse:
            def __enter__(self): return self
            def __exit__(self, *args): pass
            def read(self): return json.dumps(response).encode()
        with patch('week4.request.urlopen', return_value=MockResponse()) as call:
            self.assertEqual(w.call_model({'candidates':[]}, 'test-model', 'not-a-real-key'), [])
            body = json.loads(call.call_args.args[0].data)
            self.assertFalse(body['store'])


if __name__ == '__main__':
    unittest.main()
