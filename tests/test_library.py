import copy
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from frontend_harness.catalog import catalog
from frontend_harness.cli import main, skill_root
from frontend_harness.library import learn, library_path
from frontend_harness.preview import preview


class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.library = self.root / 'library'
        self.input = self.root / 'proposal.json'
        self.bundled = json.loads((skill_root() / 'data/design-directions.json').read_text(encoding='utf-8'))
        direction = copy.deepcopy(self.bundled['directions'][0])
        direction['id'] = 'original-test-example'
        self.proposal = {'directions': [direction], 'fonts': {
            name: self.bundled['fonts'][name] for name in direction['typography'].values()},
            'status': 'candidate', 'provenance': {'original': True, 'sanitized': True, 'summary': 'Reusable original layout hypothesis'},
            'evidence': [{'kind': 'visual', 'status': 'source-only', 'note': 'Initial specimen authored; rendering pending'}]}

    def save(self):
        self.input.write_text(json.dumps(self.proposal), encoding='utf-8')

    def test_roundtrip_and_candidate_filter(self):
        self.save()
        self.assertEqual(learn(self.input, self.library, self.bundled)['entries'][0]['result'], 'created')
        before = (self.library / 'original-test-example.json').read_bytes()
        self.assertEqual(learn(self.input, self.library, self.bundled)['entries'][0]['result'], 'unchanged')
        self.assertEqual(before, (self.library / 'original-test-example.json').read_bytes())
        self.assertNotIn('original-test-example', [d['id'] for d in catalog(skill_root(), library=self.library)['examples']])
        result = catalog(skill_root(), self.proposal['directions'][0]['surface'], self.library, True)
        entry = next(d for d in result['examples'] if d['id'] == 'original-test-example')
        self.assertEqual(entry['evidence_source'], 'reported')
        self.assertEqual(preview(result).count('<article '), len(result['examples']))
        self.assertFalse(any(self.library.glob('*.tmp')))

    def test_verified_and_environment(self):
        self.proposal['status'] = 'verified'
        self.proposal['evidence'] = [{'kind': kind, 'status': 'passed', 'note': 'Reported desktop and mobile inspection'} for kind in ['visual', 'typography', 'responsive', 'accessibility']]
        self.save()
        with patch.dict(os.environ, {'FRONTEND_HARNESS_LIBRARY': str(self.library)}):
            self.assertEqual(library_path(), self.library.resolve())
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(['learn', str(self.input)]), 0)
            self.assertIn('original-test-example', [d['id'] for d in catalog(skill_root())['examples']])

    def test_query_can_find_learned_context_and_handle_no_match(self):
        self.proposal['directions'][0]['context'] = 'Kiểm kê vật tư ngoại lệ'
        self.save()
        learn(self.input, self.library, self.bundled)
        result = catalog(skill_root(), library=self.library, include_candidates=True, query='kiem ke vat tu')
        self.assertEqual([item['id'] for item in result['examples']], ['original-test-example'])
        self.assertEqual(catalog(skill_root(), query='zzzzzzzzz')['examples'], [])

    def test_css_font_syntax_is_rejected(self):
        malicious = 'Font"; background: url(https://example.com/track); --x:"'
        self.proposal['fonts'] = {malicious: 'https://example.com/font'}
        self.proposal['directions'][0]['typography'] = {'heading': malicious, 'body': malicious}
        self.save()
        with self.assertRaises(ValueError):
            learn(self.input, self.library, self.bundled)
        self.assertFalse(self.library.exists())

    def test_invalid_inputs_do_not_create_library(self):
        variants = []
        for key, value in [('directions', []), ('fonts', {}), ('evidence', []), ('status', []), ('provenance', {})]:
            item = copy.deepcopy(self.proposal); item[key] = value; variants.append(item)
        for field, value in [('surface', 'unknown'), ('context', ''), ('id', '../escape'), ('id', self.bundled['directions'][0]['id'])]:
            item = copy.deepcopy(self.proposal); item['directions'][0][field] = value; variants.append(item)
        item = copy.deepcopy(self.proposal); item['directions'] *= 2; variants.append(item)
        item = copy.deepcopy(self.proposal); item['directions'][0]['palette']['text'] = '#ffffff'; variants.append(item)
        item = copy.deepcopy(self.proposal); item['status'] = 'verified'; variants.append(item)
        item = copy.deepcopy(self.proposal); item['provenance']['summary'] = 'api_key=secret123'; variants.append(item)
        item = copy.deepcopy(self.proposal); item['fonts'][next(iter(item['fonts']))] = 'https://user:pass@example.com/font'; variants.append(item)
        item = copy.deepcopy(self.proposal); item['fonts'][next(iter(item['fonts']))] = 'https://example.com/changed'; variants.append(item)
        for proposal in variants:
            with self.subTest(proposal=proposal):
                self.input.write_text(json.dumps(proposal), encoding='utf-8')
                with self.assertRaises(ValueError):
                    learn(self.input, self.library, self.bundled)
                self.assertFalse(self.library.exists())

    def test_collision_preserves_bytes(self):
        self.save(); learn(self.input, self.library, self.bundled)
        target = self.library / 'original-test-example.json'
        before = target.read_bytes()
        self.proposal['directions'][0]['layout'] = 'Changed proposal'
        self.save()
        with self.assertRaises(ValueError):
            learn(self.input, self.library, self.bundled)
        self.assertEqual(before, target.read_bytes())

    def test_cli_errors_and_corruption(self):
        self.input.write_text('{broken', encoding='utf-8')
        with redirect_stderr(io.StringIO()) as err:
            self.assertEqual(main(['learn', str(self.input), '--library', str(self.library)]), 2)
        self.assertIn('invalid library JSON', err.getvalue())
        with self.assertRaises(ValueError):
            learn(self.input, None, self.bundled)
        self.save(); learn(self.input, self.library, self.bundled)
        (self.library / 'bad.json').write_text('{}', encoding='utf-8')
        with redirect_stderr(io.StringIO()):
            self.assertEqual(main(['catalog', '--library', str(self.library)]), 2)

    def test_failed_publish_leaves_no_partial_entry(self):
        self.save()
        operation = 'os.rename' if os.name == 'nt' else 'os.link'
        with patch('frontend_harness.library.' + operation, side_effect=OSError('simulated filesystem failure')):
            with self.assertRaises(OSError):
                learn(self.input, self.library, self.bundled)
        self.assertEqual(list(self.library.iterdir()), [])

    def test_collision_during_publish_does_not_replace_winner(self):
        self.save()
        winner = b'{"another":"writer"}'
        def concurrent_write(source, target):
            target.write_bytes(winner)
            raise FileExistsError(str(target))
        operation = 'os.rename' if os.name == 'nt' else 'os.link'
        with patch('frontend_harness.library.' + operation, side_effect=concurrent_write):
            with self.assertRaises(ValueError):
                learn(self.input, self.library, self.bundled)
        self.assertEqual((self.library / 'original-test-example.json').read_bytes(), winner)
        self.assertEqual(len(list(self.library.iterdir())), 1)


if __name__ == '__main__':
    unittest.main()
