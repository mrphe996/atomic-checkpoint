#!/usr/bin/env python3
"""Balance of Unit Test A and B in 21 units: questions worth the same marks change places between the two papers (no new question, no answer changes).
python3 tools/ab_swap.py          swap in web/content        python3 tools/ab_swap.py --check   say what would change
python3 tools/ab_swap.py --keys   print the same swaps for the server (ids only, no answers)
The server marks each paper with the sealed pack, so tools/keys-merge/swap.ts has to run on the same day, on the owner's machine."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, 'content/authoring/ab_swaps.json'), encoding='utf8'))
if '--keys' in sys.argv: print(json.dumps(S, separators=(',', ':'))); sys.exit()
js = lambda t: re.sub(r'(?<=\de-)0(?=\d[,}\]])', '', t)   # node writes 2.5e-7, Python 2.5e-07: the same number
def gap(t, objs): return {o: [sum(q['pts'] for q in t[f] if q['obj'] == o) for f in 'AB'] for o in objs}
n = 0
for unit, swaps in S.items():
    p = os.path.join(ROOT, 'web/content', unit + '.json'); raw = open(p, encoding='utf8').read(); d = json.loads(raw); t = d['tests']
    ids = {f: [q['id'] for q in t[f]] for f in 'AB'}; before = gap(t, d['objectives']); size = {f: (len(t[f]), sum(q['pts'] for q in t[f])) for f in 'AB'}
    for a, b in swaps:
        if all(i in ids['B'] for i in a) and all(i in ids['A'] for i in b): continue   # done before
        assert all(i in ids['A'] for i in a) and all(i in ids['B'] for i in b), (unit, a, b)
        get = {q['id']: q for f in 'AB' for q in t[f]}
        assert sum(get[i]['pts'] for i in a) == sum(get[i]['pts'] for i in b), (unit, a, b)
        for f, out, into in (('A', a, b), ('B', b, a)):   # the block goes in where the other block was
            k = min(ids[f].index(i) for i in out); keep = [q for q in t[f] if q['id'] not in out]; k -= sum(1 for i in ids[f][:k] if i in out)
            t[f] = keep[:k] + [get[i] for i in into] + keep[k:]
        ids = {f: [q['id'] for q in t[f]] for f in 'AB'}
    after = gap(t, d['objectives']); assert sum(x for f in 'AB' for x in size[f][1:]) == 60 and all(sum(q['pts'] for q in t[f]) == 30 for f in 'AB'), unit
    sep = next(x for x in [(',', ':'), (', ', ': ')] if js(raw.rstrip('\n')) == js(json.dumps(json.loads(raw), ensure_ascii=False, separators=x)))
    new = js(json.dumps(d, ensure_ascii=False, separators=sep)) + ('\n' if raw.endswith('\n') else '')
    if new != raw:
        n += 1; print(unit, 'before', before, 'after', after, 'questions', [len(t[f]) for f in 'AB'])
        if '--check' not in sys.argv: open(p, 'w', encoding='utf8').write(new)
print(n, 'units', 'to change' if '--check' in sys.argv else 'changed')
