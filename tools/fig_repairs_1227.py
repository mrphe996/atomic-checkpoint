#!/usr/bin/env python3
"""Question pictures that said something else than the question (review of 27 Dec 2026).
Bars: "50 − ☐ = 21" was drawn as 50 and ☐ making "?"; a fraction to find (?/8) was drawn with every part shaded.
Shapes: the drawn angles did not fit the numbers printed in them; each shape is now built from its own angles.
Atoms: one element had two colours in the same picture; a reading box drew molecules as single atoms; a reaction had more atoms before than after; ozone, O₃, was drawn as single atoms.
python3 tools/fig_repairs_1227.py [--check]"""
import json, math, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'content/authoring'))
from science_figs.s7_u06 import OZONE, balance, colour

# question → the angles of its shape in degrees, in the order of its corners (the printed ones, and the ones that follow from them)
KITE = {'m6u05s1p07': [[0, 0], [1.732, -3], [3.464, 0], [1.732, 1]]}   # 90°, 60°, 90°, 120°, and the sides in two equal pairs
ANGLES = {'m6u13s2r01': (50, 60, 70), 'm6u13s2r02': (90, 45, 45), 'm6u13s2r03': (110, 35, 35), 'm6u13s2r08': (25, 25, 130),
          'm6u13v3Aq05': (45, 55, 80), 'm7u05v3Aq07': (35, 35, 110), 'm7u05v3Bq04': (71, 109, 71, 109), 'm7u05v3Bq11': (58, 58, 64), 'm7u08s3r04': (80, 85, 110, 85),
          'm7u08v3Bq09': (52, 66, 62), 'm8u02v3Aq20': (38, 76, 66), 'm8u05s1p07': (70, 55, 125, 110), 'm8u05v3Aq04': (67, 43, 70), 'm8u05v3Bq12': (63, 70, 47),
          'm9u04v3Aq14': (29, 51, 100), 'm9u05s2r05': (110, 130, 125, 120, 115, 120), 'm9u05s2p06': (130, 130, 130, 130, 100, 100), 'm9u05v3Aq03': (29, 58, 93), 'm9u05v3Aq06': (106, 119, 147, 107, 61)}
# the two reading boxes: reactants as they are (H₂ and O₂ molecules, carbon atoms), as many atoms before as after. spots: one string for each particle, a letter for each atom
BOXES = {'2H₂ + O₂': {'kind': 'list', 'spots': ['aa', 'aa', 'cc', 'aa', 'aa', 'cc']}, '2H₂O': {'n': 4}, 'carbon + oxygen': {'kind': 'list', 'spots': ['c', 'aa', 'c', 'aa', 'c', 'aa']}}


def drawn(pts):
    out = []
    for i, b in enumerate(pts): a, c = pts[i - 1], pts[(i + 1) % len(pts)]; u, v = math.atan2(a[1] - b[1], a[0] - b[0]), math.atan2(c[1] - b[1], c[0] - b[0]); x = abs(math.degrees(u - v)) % 360; out.append(min(x, 360 - x))
    return out


def polygon(angles, pts):
    """corners with these inside angles, sides as near as possible to those of the drawing before, first side in the same direction"""
    if max(abs(x - y) for x, y in zip(angles, drawn(pts))) < 0.5: return pts
    n = len(angles); assert abs(sum(angles) - (n - 2) * 180) < 1e-6, angles
    side = [(pts[(i + 1) % n][0] - pts[i][0], pts[(i + 1) % n][1] - pts[i][1]) for i in range(n)]
    turn = 1 if sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)) > 0 else -1
    a = math.atan2(side[0][1], side[0][0]); dirs = []
    for i in range(n): dirs.append((math.cos(a), math.sin(a))); a += turn * math.radians(180 - angles[(i + 1) % n])
    want = [math.hypot(*s) for s in side]
    if n == 3: s = [math.sin(math.radians(angles[(i + 2) % 3])) for i in range(3)]; k = want[0] / s[0]; ln = [k * x for x in s]
    else:   # least change of the lengths that closes the shape
        xx, xy, yy = (sum(d[i] * d[j] for d in dirs) for i, j in ((0, 0), (0, 1), (1, 1))); bx, by = (sum(w * d[i] for w, d in zip(want, dirs)) for i in (0, 1)); det = xx * yy - xy * xy
        u, v = (yy * bx - xy * by) / det, (xx * by - xy * bx) / det; ln = [w - u * d[0] - v * d[1] for w, d in zip(want, dirs)]
    assert min(ln) > 0, (angles, ln)
    p, out = list(pts[0]), []
    for l, d in zip(ln, dirs): out.append([round(p[0], 3), round(p[1], 3)]); p = [p[0] + l * d[0], p[1] + l * d[1]]
    return out


def repair(q):
    g = q.get('fig')
    if not isinstance(g, dict): return
    if g.get('kind') == 'bars':
        m = re.search(r'([☐▲□]) − (\d+) = (\d+)', q.get('prompt', '')); n = re.search(r'(\d+) − ([☐▲□]) = (\d+)', q.get('prompt', '')); part = lambda t: {'t': t, 'w': 3, **({'c': 1} if t.isdigit() else {})}
        if m: g['rows'] = [{'label': '', 'segs': [part(m[2]), part(m[3])], 'total': m[1]}]
        elif n: g['rows'] = [{'label': '', 'segs': [part(n[2]), part(n[3])], 'total': n[1]}]
        for r in g['rows']:
            if re.fullmatch(r'\?/\d+', str(r.get('label', ''))):
                for s in r['segs']: s['fill'] = '#fff'
    if q.get('id') in ('u6s3a1', 's7u06s3a1'): g['boxes'] = OZONE('ozone, O₃' if q['id'] == 'u6s3a1' else '?')['boxes']
    if q.get('id') in KITE: g['pts'] = KITE[q['id']]
    if q.get('id') in ANGLES:
        for s in g.get('items', [g]): s['pts'] = polygon(ANGLES[q['id']], s['pts'])


def walk(o):
    if isinstance(o, list): return [walk(x) for x in o]
    if isinstance(o, dict):
        if o.get('id') and 'fig' in o: repair(o)
        if o.get('kind') == 'sciMatter':
            for b in o.get('boxes', []): colour(b); b.update(BOXES.get(b.get('t'), {}))
            if o.get('boxes') and o['boxes'][0].get('t') == 'carbon + oxygen': o['boxes'][1]['n'] = 3
            balance(o)
            if o.get('boxes') and o['boxes'][-1].get('t') == 'iron sulfide FeS': o['boxes'][1]['b'] = o['boxes'][0]['c']
        for v in o.values(): walk(v)


def dump(d, sep): return re.sub(r'(\d)e-0(\d)(?=[,\]}])', r'\1e-\2', json.dumps(d, ensure_ascii=False, separators=sep))   # small numbers as JavaScript writes them: 1e-7


if __name__ == '__main__':
    bad = 0; D = os.path.join(ROOT, 'web/content')
    for f in sorted(os.listdir(D)):
        if not re.fullmatch(r'stage(1[3-9]|7|9)-unit\d+\.json', f): continue
        raw = open(os.path.join(D, f), encoding='utf8').read(); d = json.loads(raw)
        sep = next((x for x in [(',', ':'), (', ', ': ')] if raw.rstrip('\n') == dump(d, x)), None)
        walk(d)
        if d != json.loads(raw):
            assert sep, f; new = dump(d, sep) + ('\n' if raw.endswith('\n') else '')
            bad += 1; print(f)
            if '--check' not in sys.argv: open(os.path.join(D, f), 'w', encoding='utf8').write(new)
    print(bad, 'files', 'to change' if '--check' in sys.argv else 'changed'); sys.exit(bool(bad) and '--check' in sys.argv)
