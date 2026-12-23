#!/usr/bin/env python3
"""Primary Maths questions that could not be answered from their own picture (23 Dec 2026).
The four swimming questions had lost the timetable they ask about; on four grids the answer lay outside the numbers shown.
python3 tools/maths_fig_repairs.py [--check]"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABLE = {'from': 'm3u13s2r01', 'to': ['m3u13s2r03', 'm3u13s2m02', 'm3u13s2m03', 'm3u13s2m04']}
GRID = {'m5u18s2p08': {'y': [0, 8]}, 'm6u17s1r05': {'x': [-7, 7]}, 'm6u17s3r06': {'x': [-6, 6], 'y': [-6, 6]}, 'm6u17s3m05': {'x': [-5, 5], 'y': [-5, 5]}}
bad = 0
for f in ['stage13-unit13', 'stage15-unit18', 'stage16-unit17']:
    p = os.path.join(ROOT, 'web/content', f + '.json'); raw = open(p, encoding='utf8').read(); d = json.loads(raw)
    qs = {q['id']: q for s in d['sections'] for k in ('req', 'prac', 'adv', 'more') for q in s.get(k) or []}
    for i in TABLE['to']:
        if i in qs: qs[i]['fig'] = json.loads(json.dumps(qs[TABLE['from']]['fig']))
    for i, g in GRID.items():
        if i in qs: qs[i]['fig'].update(g)
    sep = next(x for x in [(',', ':'), (', ', ': ')] if raw.rstrip('\n') == json.dumps(json.loads(raw), ensure_ascii=False, separators=x))
    new = json.dumps(d, ensure_ascii=False, separators=sep) + ('\n' if raw.endswith('\n') else '')
    if new != raw:
        bad += 1
        if '--check' not in sys.argv: open(p, 'w', encoding='utf8').write(new)
print(bad, 'files', 'to change' if '--check' in sys.argv else 'changed'); sys.exit(bool(bad) and '--check' in sys.argv)
