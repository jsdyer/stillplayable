import json,unittest
from pathlib import Path

class Evidence(unittest.TestCase):
    def test_edition(self):
        path=Path('web/data')
        self.assertEqual(json.loads(Path('config/edition.json').read_text())['reviewed'],'2026-12-23')
        d=json.loads((path/'games.json').read_text())
        self.assertEqual(sum(bool(r['date']) for r in d),52)
        legacy=[r for r in d if 'section' in r]
        self.assertEqual(len(legacy),151)
        self.assertTrue(all(r['date'] is None and r['platform'].endswith(' list') for r in legacy))
        self.assertEqual({r['name'] for r in legacy if r['status']=='No offline mode'},
            {'EyeToy Chat','MAG','Twisted Metal: Black Online','Syphon Filter: Combat Ops','SOCOM: Confrontation'})
        self.assertEqual([r['platform'] for r in d if r['name']=='LittleBigPlanet 3'],['PS3 list','PS4'])
        self.assertEqual(len({r['id'] for r in d}),len(d))
        for r in d:
            self.assertTrue(r['kept'] and r['lost'] and r['url'].startswith('https://'))
            if 'section' not in r:self.assertRegex(r['date'],r'^20\d\d-\d\d(-\d\d)?$')
        self.assertEqual(len({r['publisher'] for r in d}),8)
