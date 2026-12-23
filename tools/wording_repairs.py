#!/usr/bin/env python3
"""Small wording repairs from the outside review of 23 Dec 2026 (the answers do not change).
python3 tools/wording_repairs.py [--check]"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = [
 ('stage13-unit17', 'm3u17s1m03', [('Lines in the letter O (round)?', 'Lines in the letter O (oval)?')]),   # a round O has endless lines of symmetry, not 2
 ('stage2-unit06', 'y2u06s3r05', [('A circuit needs a cell, wires and a lamp.', 'This lamp circuit needs a cell, wires and a lamp.')]),   # other circuits have no lamp
 ('stage9-unit09', 's9u09s3n07', [('Which floats higher in the water, and why?', 'Which boat has the smaller part of its hull under water, and why?'),
   ('Boat B: smaller objects always float higher.', 'Boat B: a smaller object always has a smaller part of it under water.'),
   ('Both float at the same height, because they have the same mass.', 'It is the same part for both, because they have the same mass.'),
   ('the lower the average density compared with water, the higher an object floats.', 'the lower the average density compared with water, the smaller the part of the hull that is under water.')]),   # "higher" did not say what is compared
 ('stage9-unit09', 's9u09s3n12', [('pours sand into it through a small hole.', 'pours sand into it through a small hole and then seals the hole.')]),   # an open hole lets water in
]
FILL = {'m3u17s1m03': {'hint': 'An oval is longer one way. Fold it up and down, then side to side.', 'reason': 'One line along it and one line across it: 2 lines.',
  'errs': [{'v': 1, 'fb': 'Try the other way too.'}, {'v': 4, 'fb': 'The slanted folds do not match, because an oval is longer one way.'}]}}
todo = 0
for f, i, pairs in W:
    p = os.path.join(ROOT, 'web/content', f + '.json'); raw = open(p, encoding='utf8').read(); d = json.loads(raw)
    for s in d['sections']:
        for k in ('req', 'prac', 'adv', 'more'):
            for n, q in enumerate(s.get(k) or []):
                if q['id'] != i: continue
                t = json.dumps(q, ensure_ascii=False)
                for a, b in pairs:
                    assert a in t or b in t, (i, a); t = t.replace(a, b)
                s[k][n] = {**json.loads(t), **FILL.get(i, {})}
    sep = next(x for x in [(',', ':'), (', ', ': ')] if raw.rstrip('\n') == json.dumps(json.loads(raw), ensure_ascii=False, separators=x))
    new = json.dumps(d, ensure_ascii=False, separators=sep) + ('\n' if raw.endswith('\n') else '')
    if new != raw:
        todo += 1
        if '--check' not in sys.argv: open(p, 'w', encoding='utf8').write(new)
print(todo, 'to change' if '--check' in sys.argv else 'changed'); sys.exit(bool(todo) and '--check' in sys.argv)
