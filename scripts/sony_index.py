"""Regenerate or check the undated Sony index from a local copy of the public notice."""
import argparse
import html
import json
from pathlib import Path
import re
import unicodedata

SOURCE = 'https://www.playstation.com/en-us/legal/gameservers/'
FILE = Path(__file__).resolve().parents[1] / 'web/data/games.json'
GROUPS = {
    'PlayStation 4': 'PS4', 'PlayStation 4/PlayStation VR': 'PS VR',
    'PlayStation Vita': 'PS Vita', 'PlayStation 3': 'PS3', 'PlayStation 2': 'PS2',
    'PSP': 'PSP'
}
EXCEPTIONS = {'EyeToy Chat', 'Twisted Metal: Black Online', 'Syphon Filter: Combat Ops',
              'MAG', 'SOCOM: Confrontation'}


def slug(name):
    return re.sub('[^a-z0-9]+', '-', unicodedata.normalize('NFKD', name).lower()).strip('-')


def parse(page):
    if page.count('Previously decommissioned titles') != 1:
        raise ValueError('Review archive heading')
    block, end, notes = page.split('Previously decommissioned titles')[1].partition('<strong>Websites')
    if not end or not all(name in notes for name in EXCEPTIONS) or 'do not have offline modes' not in notes:
        raise ValueError('Recheck offline exceptions')
    rows, seen = [], set()
    group = None
    for raw in re.findall(r'<p\b[^>]*>(.*?)</p>', block, re.S):
        name = ' '.join(html.unescape(re.sub('<[^>]+>', '', raw)).split())
        if '<strong>' in raw:
            if name not in GROUPS or name in seen:
                raise ValueError('Review section ' + name)
            seen.add(name)
            group = name
            continue
        if not name or group is None:
            raise ValueError('Unnamed title or unknown section')
        if group == 'PlayStation 4' and name == 'LittleBigPlanet 3':
            continue  # Already covered by the more detailed PS4 statement in this edition.
        offline = name in EXCEPTIONS
        rows.append(dict(
            id='sony-' + slug(GROUPS[group]) + '-' + slug(name),
            name=name, platform=GROUPS[group] + ' list', date=None,
            status='No offline mode' if offline else 'Server retired',
            kept=('Sony specifically names this title among the five without an offline mode.'
                  if offline else 'Sony lists this title among its retired services. Check the exact release for local modes.'),
            lost='The online service listed by PlayStation has closed. Sony gives no shutdown date in this index.',
            limit=('Listed under “' + group + '” in Sony’s archive. These headings can mix platforms. '
                   'Confirm your edition before relying on a match. No live server or installation check.'),
            publisher='Sony', url=SOURCE, section=group))
    if seen != set(GROUPS) or {r['name'] for r in rows if r['status']=='No offline mode'} != EXCEPTIONS:
        raise ValueError('Incomplete list or changed exception set')
    if len({r['id'] for r in rows}) != len(rows):
        raise ValueError('Ambiguous title within a section')
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('html', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    old = json.loads(FILE.read_text())
    dated = [r for r in old if 'section' not in r]
    if not any(r['id']=='littlebigplanet-3-ps4' and r['date'] for r in dated):
        raise ValueError('Review LittleBigPlanet 3 overlap')
    fresh = parse(args.html.read_text())
    if len(fresh) < 140:
        raise ValueError('Check for truncation')
    result = sorted(dated+fresh, key=lambda r: (r['name'].casefold(), r['platform']))
    print(len(dated), 'dated records and', len(fresh), 'undated entries')
    if args.write:
        FILE.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    elif result != old:
        raise SystemExit('Archive differs. Inspect the source and compare editions before publishing.')
