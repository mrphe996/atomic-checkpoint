"""Picture coverage of Practice and Unit Test questions (Stage 3–9 by default).
Usage: python3 tools/fig_coverage.py [stage ...]  →  per course and unit: questions, with a picture, with show-your-working.
A question counts as having a picture when it has a figure (fig, graph, label, sim), picture answers or a Visual Library scene. A table of numbers is no picture (PIC-TABLE-01); the share with tables stands behind it."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = lambda p: os.path.join(ROOT, 'web/content', p)
lib = set(re.findall(r'"q":"([^"]+)"', open(os.path.join(ROOT, 'web/library/usage.js')).read()))
def pic(q):
    return bool(q.get('fig') or q['id'] in lib or q['type'] in ('graph', 'label', 'sim')
                or any(isinstance(o, dict) and (o.get('e') or o.get('fig')) for o in q.get('options') or []))
def unit(f):
    d = json.load(open(C(f)))
    pr = [q for s in d['sections'] for k in ('req', 'prac', 'adv', 'more', 'ext') for q in s.get(k, []) if isinstance(q, dict)]
    te = [q for v in d.get('tests', {}).values() if isinstance(v, list) for q in v]
    return [(len(x), sum(map(pic, x)), sum(q['type'] == 'steps' for q in x), sum(bool(pic(q) or q.get('data') or q['type'] == 'table') for q in x)) for x in (pr, te)]
stages = [int(a) for a in sys.argv[1:]] or list(range(3, 10))
pct = lambda a, b: f"{100 * a / b:4.0f}%" if b else '   –'
for name, base in (('Science', 0), ('Maths', 10), ('ESL', 20)):
    for st in stages:
        ix = C(f'stage{base + st}.json')
        if not os.path.exists(ix): continue
        tot = [[0] * 4, [0] * 4]; rows = []
        for u in [u for u in json.load(open(ix))['units'] if u.get('ready')]:
            r = unit(u['id'] + '.json'); rows.append((u['n'], r))
            for i in (0, 1): tot[i] = [a + b for a, b in zip(tot[i], r[i])]
        print(f"{name} Stage {st}: Practice {tot[0][1]}/{tot[0][0]} {pct(tot[0][1], tot[0][0])} (with tables {pct(tot[0][3], tot[0][0])}) · Unit Test {tot[1][1]}/{tot[1][0]} {pct(tot[1][1], tot[1][0])} ({pct(tot[1][3], tot[1][0])}) · working {tot[0][2]}+{tot[1][2]}")
        if len(stages) == 1:
            for n, r in rows: print(f"   unit {n:2}: Practice {r[0][1]:4}/{r[0][0]:<4} {pct(r[0][1], r[0][0])} · Unit Test {r[1][1]:3}/{r[1][0]:<3} {pct(r[1][1], r[1][0])} · working {r[0][2]}+{r[1][2]}")
