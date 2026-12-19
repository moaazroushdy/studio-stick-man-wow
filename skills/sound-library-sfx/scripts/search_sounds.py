#!/usr/bin/env python3
"""Search the core library in Arabic or English.
Usage: search_sounds.py خطوات | "clock tick" [--json]"""
import json, os, sys
ROOT = os.path.join(os.path.dirname(__file__), '..')
def main():
    args = [a for a in sys.argv[1:] if a != '--json']
    q = ' '.join(args).lower().strip()
    cat = json.load(open(os.path.join(ROOT, 'catalog.json'), encoding='utf-8'))
    hits = []
    for s in cat['sounds']:
        hay = f"{s['id']} {s['keywords_en']} {s['keywords_ar']}".lower()
        score = sum(1 for w in q.split() if w in hay)
        if score: hits.append((score, s))
    hits.sort(key=lambda x: -x[0])
    if '--json' in sys.argv:
        print(json.dumps([s for _, s in hits], ensure_ascii=False, indent=1)); return
    if not hits:
        print(f'no core match for "{q}" -> synthesise it or fetch: scripts/fetch_sound.py "{q}"'); return
    for _, s in hits:
        print(f"{s['id']:38s} {s['duration_s']:6.2f}s peak@{s['peak_at_s']:.3f}s {s['file']}")
if __name__ == '__main__': main()
