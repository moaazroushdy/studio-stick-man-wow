#!/usr/bin/env python3
"""Fetch routes for sounds beyond the core library. Prints the exact,
licence-safe recipe per source; downloads only Kenney CC0 zips and
Openverse CC0/BY audio when asked with --download. Every fetched file
needs a ledger row before commercial use (see SKILL.md).

Usage:
  fetch_sound.py "footsteps gravel"            # recipes
  fetch_sound.py --kenney interface-sounds --download
  fetch_sound.py --openverse "clock tick" --download
"""
import argparse, json, os, re, sys, urllib.parse, urllib.request

KENNEY = ['interface-sounds','impact-sounds','ui-audio','rpg-audio','digital-audio','sci-fi-sounds','casino-audio']

def recipes(q):
    print(f'''Fetch recipes for: {q}
1) CORE first:      python3 scripts/search_sounds.py "{q}"
2) SYNTHESISE:      add a recipe to scripts/synth_library.py (CC0, instant)
3) KENNEY (CC0):    packs {', '.join(KENNEY)}
                    python3 scripts/fetch_sound.py --kenney impact-sounds --download
                    (re-resolves hashed zip URL from kenney.nl asset page;
                     verify License.txt inside zip says CC0 before use)
4) OPENVERSE:       python3 scripts/fetch_sound.py --openverse "{q}" --download
                    (keyless, filtered license=cc0,by; CC BY needs credit line)
5) FREESOUND:       freesound.org search, filter CC0/CC BY only (NC banned);
                    account for originals; ledger row with page URL + author
6) PIXABAY:         manual download from pixabay.com/sound-effects search "{q}";
                    Content License: use in video OK, no attribution,
                    NEVER redistribute raw file / commit to repo
7) SONNISS GDC:     sonniss.com/gameaudiogdc bundles; local use only,
                    no redistribution as sounds, no AI training
EXCLUDED: BBC Sound Effects (RemArc, non-commercial), CC BY-NC anything.''')

def kenney(pack, download):
    url = f'https://kenney.nl/assets/{pack}'
    print('asset page:', url)
    if not download: return
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    html = urllib.request.urlopen(req, timeout=30).read().decode('utf-8','ignore')
    m = re.search(r'href="([^"]*kenney_[^"]*\.zip)"', html)
    if not m:
        print('BLOCKED: no zip link resolved from page (bot wall?) — download manually from the asset page, verify License.txt=CC0, ledger it.'); return
    zip_url = urllib.parse.urljoin(url, m.group(1))
    out = f'kenney_{pack}.zip'
    urllib.request.urlretrieve(zip_url, out)
    print('downloaded', zip_url, '->', out, os.path.getsize(out), 'bytes. Verify License.txt inside = CC0 before use.')

def openverse(q, download):
    params = urllib.parse.urlencode({'q':q,'license':'cc0,by','page_size':10})
    url = f'https://api.openverse.org/v1/audio/?{params}'
    req = urllib.request.Request(url, headers={'User-Agent':'sound-library-sfx/1.0'})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    for r in data.get('results', []):
        print(f"- {r.get('title')} | {r.get('creator')} | {r.get('license')} {r.get('license_version','')} | {r.get('foreign_landing_url')}")
        print(f"  file: {r.get('url')}")
    if download and data.get('results'):
        r = data['results'][0]
        ext = os.path.splitext(urllib.parse.urlparse(r['url']).path)[1] or '.mp3'
        out = 'openverse_' + re.sub(r'[^A-Za-z0-9]+','-',r.get('title','sound'))[:40] + ext
        urllib.request.urlretrieve(r['url'], out)
        print('downloaded ->', out)
        print('LEDGER ROW REQUIRED:', json.dumps({'file':out,'source':r.get('foreign_landing_url'),
              'author':r.get('creator'),'license':r.get('license'),
              'attribution_required': r.get('license')!='cc0','commercial_ok':True}, ensure_ascii=False))

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('query', nargs='*')
    ap.add_argument('--kenney'); ap.add_argument('--openverse'); ap.add_argument('--download', action='store_true')
    a = ap.parse_args()
    if a.kenney: kenney(a.kenney, a.download)
    elif a.openverse: openverse(a.openverse, a.download)
    else: recipes(' '.join(a.query) or 'sound')
