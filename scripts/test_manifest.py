import json
import pathlib
import sys
import unittest
import tempfile
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import manifest

ROOT = pathlib.Path(__file__).resolve().parent.parent


class ManifestTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = manifest.create_manifest(ROOT)

    def test_routes_all_records_and_scopes(self):
        routes = [(c['country_code'].lower() + '-', c['path']) for c in self.data['countries'] if c['path']]
        routes += [(p['id_prefix'], p['path']) for p in self.data['platforms']]
        for prefix, path in routes:
            payload = json.loads((ROOT / path).read_text())
            records = payload if isinstance(payload, list) else payload['programs']
            for record in records:
                matches = [p for pre, p in routes if record['id'].startswith(pre)]
                self.assertEqual(matches, [path], record['id'])
        for item in self.data['platforms']:
            if item['scope_path']:
                scopes = json.loads((ROOT / item['scope_path']).read_text())['scopes']
                records = json.loads((ROOT / item['path']).read_text())['programs']
                self.assertTrue(set(scopes).issubset({p['id'] for p in records}))

    def test_statistics_and_sidecar_presence(self):
        stats = self.data['stats']
        count = sum(x['count'] for x in self.data['countries']) + sum(x['count'] for x in self.data['platforms'])
        self.assertEqual(stats['total_programs'], count)
        for key in ('by_source_kind', 'by_country', 'by_category', 'by_program_type', 'by_reward', 'by_safe_harbor'):
            self.assertEqual(sum(stats[key].values()), count, key)
        self.assertEqual(stats['do_not_test_total'], len(json.loads((ROOT / 'data/do-not-test.json').read_text())))
        self.assertEqual(stats['by_platform'], {p['id']: p['count'] for p in self.data['platforms']})
        for p in self.data['platforms']:
            self.assertEqual(p['scope_path'] is not None, (ROOT / 'data/platforms/scopes' / (p['id'] + '.json')).is_file())

    def test_classification_naming(self):
        self.assertEqual(self.data['schema_version'], 2)
        self.assertEqual(set(self.data['stats']['by_source_kind']), {'independent', 'platform', 'external'})
        self.assertEqual(set(self.data['stats']['by_program_type']) - {'active', 'passive'}, {'platform', 'external'})
        hackerone = next(p for p in self.data['platforms'] if p['id'] == 'hackerone-platform')
        self.assertEqual(hackerone['source_kind'], 'platform')
        self.assertEqual(hackerone['id_prefix'], 'h1-platform-')
        self.assertEqual(hackerone['path'], 'data/platforms/hackerone-platform.json')
        self.assertEqual(hackerone['scope_path'], 'data/platforms/scopes/hackerone-platform.json')
        self.assertTrue(all(c['path'].startswith('data/independent/') for c in self.data['countries'] if c['path']))

    def test_unchanged_manifest_preserves_timestamp(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / 'data').mkdir()
            saved = root / 'data' / 'manifest.json'
            saved.write_text(json.dumps({'schema_version': 1, 'generated_at': '2020-01-01T00:00:00Z'}))
            with patch.object(manifest, 'create_manifest', return_value={'schema_version': 1}):
                manifest.write_manifest(root)
            self.assertEqual(json.loads(saved.read_text())['generated_at'], '2020-01-01T00:00:00Z')
            with patch.object(manifest, 'create_manifest', return_value={'schema_version': 2}):
                manifest.write_manifest(root)
            self.assertNotEqual(json.loads(saved.read_text())['generated_at'], '2020-01-01T00:00:00Z')

    def test_committed_manifest_current(self):
        saved = json.loads((ROOT / 'data/manifest.json').read_text())
        self.assertRegex(saved.pop('generated_at'), r'^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$')
        self.assertEqual(saved, self.data)


if __name__ == '__main__':
    unittest.main()
