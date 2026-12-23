import json,unittest
from pathlib import Path

class Evidence(unittest.TestCase):
    def test_edition(self):
        path=Path('web/data')
        self.assertEqual(json.loads(Path('config/edition.json').read_text())['reviewed'],'2026-12-22')
        d=json.loads((path/'games.json').read_text())
        self.assertEqual(len(d),28)
        self.assertEqual(len({r['id'] for r in d}),len(d))
        for r in d:
            self.assertTrue(r['kept'] and r['lost'] and r['url'].startswith('https://'))
            self.assertRegex(r['date'],r'^20\d\d-\d\d(-\d\d)?$')
        self.assertEqual(len({r['publisher'] for r in d}),7)
