"""Check Progress papers to print (Stages 1-2, owner 22 Dec): a short script makes the paper, its separate answer key and the pictures.

    from pc_print import *
    P = Paper('mat2-p1')
    P.q('Look at the blocks.', part(1, 'How many blocks are there?', '47'), pic=rods(4, 7), alt='Four rods of ten and seven single blocks.')
    P.save()

part(marks, prompt, answer, note='', ...) and how the child answers (one of):
  a='Answer:' (default) a short line, unit='cm' printed after it; lines=2 write-on lines; none=True nothing (the child colours, rings or draws on the picture, or writes in a box: every ☐ in
  a prompt is printed as a big box for a number, every ▭ as a long box for a word); ring=[...] things in a row to put a ring round; tick=[...] a box in front of each thing; order=[...] the same boxes for 1, 2, 3 ('' = box alone);
  match=(left, right) draw lines; table=(head, rows) a table with '' for the cells to fill in. In ring, tick, order, match and in the first column of a table '@camel' is a CamDay drawing.
End of Unit Test (Maths 1-2, Science 1-6): E = UnitTest('stage1-unit01'); E.section('Animals and plants alive!'); E.q(...); E.q(..., hard=True) ends every section; E.save().
Pictures: the functions under "pictures" below, camday_draw's functions inside draw(w, h, ...), art('camel', x, y, size) for any CamDay drawing, or fig(kind, ...) of the app."""
import json, math, os, re, subprocess, sys, tempfile
from pc_fast import *
import camday_draw
WEB = os.path.join(ROOT, 'web'); OUT = os.path.join(WEB, 'content/pcp'); MARKS, MIN = 20, 30
YEL, ORA, GRE, LBL, RED2, PUR = '#FFE08A', '#F6A96B', '#BFE3C6', '#9DC3F2', '#F19A9A', '#C9B6EC'; COL = {'red': RED2, 'blue': LBL, 'green': GRE, 'yellow': YEL, 'orange': ORA, 'purple': PUR, 'white': '#fff'}
_art, _crop = {}, {'tree': '-6 -14 132 134', 'ball': '29 53 62 62'}; CARD = r'<rect (?=[^>]*width="2\d\d")(?=[^>]*height="200")(?=[^>]*255,253,246)[^>]*/>\s*(?:<path [^>]*d="M\d+ 1\d\dH2\d\d"[^>]*/>)?'   # a cream card and its ground line


SCALE = {1: (0.25, 90, 10), 2: (0.22, 85, 8.5), 3: (0.2, 80, 8.5), 4: (0.2, 80, 8.5), 5: (0.19, 80, 8.5), 6: (0.19, 80, 8.5)}   # stage: mm on paper for one unit of a drawing, most mm high, smallest text in pt
WORDS = {1: 8, 2: 10, 3: 14, 4: 16, 5: 18, 6: 20}   # most words in a sentence
UNIT = {1: ((8, 13), (14, 26), 30), 2: ((8, 14), (16, 28), 30), 3: ((10, 14), (20, 30), 30), 4: ((10, 15), (20, 32), 30), 5: ((12, 16), (26, 38), 40), 6: ((12, 16), (26, 38), 40)}   # End of Unit Test, by stage: questions, marks, minutes


# ---------- pictures ----------
def draw(w, h, *body): return ('svg', w, h, [x for x in flat(body) if x])   # '' = nothing


def ruler(*a, **k): return [re.sub(r'font-size="(\d+)"', lambda m: f'font-size="{max(16, int(m[1]))}"', x) if isinstance(x, str) else x for x in flat(camday_draw.ruler(*a, **k))]   # numbers a child can read


def _still(v):   # no animation, and each attribute once (a page forgives a double one, an .svg file does not)
    return re.sub(r'<[a-zA-Z][^>]*>', lambda m: (lambda seen: re.sub(r'\s([\w:-]+)="[^"]*"', lambda a: '' if a[1] in seen else seen.add(a[1]) or a[0], m[0]))(set()), re.sub(r'<animate\w*[^>]*/>|<animate\w*[^>]*>.*?</animate\w*>', '', v))


def art(name, x, y, s=80):
    """a CamDay drawing with its middle at (x, y), s units wide"""
    if not _art:
        f = os.path.join(tempfile.mkdtemp(), 'a.json'); subprocess.run(['node', 'tools/pc_figs.mjs', '--art', f], check=True, cwd=ROOT); _art.update({k: _still(v) for k, v in json.load(open(f)).items()})
    if name not in _art: raise SystemExit(f'no CamDay drawing called "{name}" (names: content/private/pc2/print/art.txt)')
    v = _art[name]; box = re.search(r'viewBox="([^"]+)"', v)[1]
    if name not in _crop and re.search(CARD, v):   # a small thing on a wide cream card with a ground line: take the thing alone
        import cairosvg, io; from PIL import Image, ImageChops
        v = _art[name] = re.sub(CARD, '', v, count=1)
        i = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=re.sub('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', v, count=1).encode(), output_width=360, output_height=360, background_color='#fff'))).convert('RGB')
        b = ImageChops.difference(i, Image.new('RGB', i.size, '#fff')).getbbox() or (0, 0, 360, 360); d = max(b[2] - b[0], b[3] - b[1]) / 3 + 4; _crop[name] = f'{(b[0] + b[2]) / 6 - d / 2:g} {(b[1] + b[3]) / 6 - d / 2:g} {d:g} {d:g}'
    return re.sub(r'<svg [^>]*>', f'<svg x="{x - s / 2:g}" y="{y - s / 2:g}" width="{s:g}" height="{s:g}" viewBox="{_crop.get(name, box)}">', v, count=1)


def cards(*items, cols=4, box=True):
    """drawings in cards; an item is 'camel' or ('camel', 'P') = the word or letter under it ('' = none)"""
    it = [x if isinstance(x, tuple) else (x, x) for x in items]; cols = min(cols, len(it)); n = -(-len(it) // cols); out = []
    for i, (a, t) in enumerate(it):
        x, y = 10 + i % cols * 125, 8 + i // cols * 130; out += [R(x, y, 115, 122, '#F7FAFE' if box else '#fff', '#B9C7DA' if box else '#fff', sw=1.5, rx=10), art(a, x + 57, y + (50 if t else 61), 82), T(x + 57, y + 113, t, size=17, w=600) if t else '']
    return draw(cols * 125 + 10, n * 130 + 10, out)


def many(*groups, per=5, size=52):
    """things to count: many(('apple', 7), ('pear', 4)); each group starts a new row"""
    out, y = [], 6
    for a, n in groups:
        out += [art(a, 10 + size / 2 + i % per * (size + 12), y + size / 2 + i // per * (size + 8), size) for i in range(n)]; y += -(-n // per) * (size + 8) + 14
    return draw(per * (size + 12) + 20, y, out)


def rods(tens, ones):
    """tens rods and single blocks"""
    rod = [[R(30 + i * 42, 12 + k * 16, 16, 16, LBL, sw=1.3) for k in range(10)] for i in range(tens)]
    return draw(max(300, 60 + tens * 42 + 190), 184, rod, [R(60 + tens * 42 + i % 5 * 34, 60 + i // 5 * 36, 16, 16, YEL, sw=1.3) for i in range(ones)])


def cubes(*rows, colour='blue'):
    """rows of joined cubes, one under the other: cubes(7, 4) or cubes((7, 'red'), (4, 'blue'))"""
    rows = [r if isinstance(r, tuple) else (r, colour) for r in rows]; return draw(max(r[0] for r in rows) * 30 + 40, len(rows) * 46 + 12, [[R(20 + i * 30, 10 + k * 46, 30, 30, COL[c], sw=1.6) for i in range(n)] for k, (n, c) in enumerate(rows)])


def clock_face(cx, cy, r, h=None, m=0):
    p = lambda a, d: (cx + d * math.sin(math.radians(a)), cy - d * math.cos(math.radians(a)))
    out = [C(cx, cy, r, '#fff', sw=3)] + [T(p(i * 30, r - 20)[0], p(i * 30, r - 20)[1] + 6, str(i or 12), size=17, w=600) for i in range(12)] + [L(*p(i * 6, r - (9 if i % 5 == 0 else 5)), *p(i * 6, r), sw=2 if i % 5 == 0 else 1) for i in range(60)]
    return out + [L(cx, cy, *p(a, d), sw=w) for a, d, w in ([((h % 12 + m / 60) * 30, r * .45, 7), (m * 6, r * .68, 4)] if h is not None else [])] + [C(cx, cy, 5, INK)]


def clocks(*times, letters='KLMN'):
    """clocks((7, 25), None): clock K shows 7:25, clock L has no hands; one clock has no letter"""
    return draw(len(times) * 230 + 10, 235 if len(times) > 1 else 205, [[clock_face(120 + i * 230, 102, 95, *(t or (None,))), T(120 + i * 230, 226, letters[i], size=20, w=700) if len(times) > 1 else ''] for i, t in enumerate(times)])


def _solid(k, x, y):   # middle (x, y), about 90 wide
    B, F, D = '#D6E6FA', '#fff', LBL
    box = lambda w, h, d: [R(x - w / 2 - d / 2, y - h / 2 + d / 2, w, h, B, sw=2.5), poly([(x - w / 2 - d / 2, y - h / 2 + d / 2), (x - w / 2 + d / 2, y - h / 2 - d / 2), (x + w / 2 + d / 2, y - h / 2 - d / 2), (x + w / 2 - d / 2, y - h / 2 + d / 2)], F, sw=2.5),
                           poly([(x + w / 2 - d / 2, y - h / 2 + d / 2), (x + w / 2 + d / 2, y - h / 2 - d / 2), (x + w / 2 + d / 2, y + h / 2 - d / 2), (x + w / 2 - d / 2, y + h / 2 + d / 2)], D, sw=2.5)]
    return {'sphere': lambda: [C(x, y, 44, B, sw=2.5), E(x, y, 44, 13, sw=1.2)], 'cube': lambda: box(64, 64, 22), 'cuboid': lambda: box(86, 44, 22),
            'cylinder': lambda: [path(f'M{x - 38} {y - 32} L{x - 38} {y + 32} A38 12 0 0 0 {x + 38} {y + 32} L{x + 38} {y - 32}', B, sw=2.5), E(x, y - 32, 38, 12, F, sw=2.5)],
            'cone': lambda: [path(f'M{x - 40} {y + 34} L{x} {y - 48} L{x + 40} {y + 34} A40 12 0 0 1 {x - 40} {y + 34}', B, sw=2.5)],
            'pyramid': lambda: [poly([(x - 44, y + 34), (x + 4, y - 46), (x + 18, y + 42)], B, sw=2.5), poly([(x + 18, y + 42), (x + 4, y - 46), (x + 46, y + 16)], D, sw=2.5)]}[k]()


def _flat(k, x, y, fill='#FFF6DC'):
    reg = lambda n, r, a0=-90: poly([(x + r * math.cos(math.radians(a0 + i * 360 / n)), y + r * math.sin(math.radians(a0 + i * 360 / n))) for i in range(n)], fill, sw=2.5)
    return {'circle': lambda: C(x, y, 42, fill, sw=2.5), 'square': lambda: R(x - 38, y - 38, 76, 76, fill, sw=2.5), 'rectangle': lambda: R(x - 48, y - 28, 96, 56, fill, sw=2.5), 'triangle': lambda: poly([(x - 46, y + 36), (x, y - 42), (x + 46, y + 36)], fill, sw=2.5),
            'right triangle': lambda: poly([(x - 40, y + 36), (x - 40, y - 40), (x + 44, y + 36)], fill, sw=2.5), 'pentagon': lambda: reg(5, 46), 'hexagon': lambda: reg(6, 46, 0), 'octagon': lambda: reg(8, 45, 22.5)}[k]()


def shapes(*names, letters='PQRSTUVW', fill='#FFF6DC'):
    """solids (sphere cube cuboid cylinder cone pyramid) and flat shapes (circle square rectangle triangle 'right triangle' pentagon hexagon octagon) in a row with letters (letters='' for none)"""
    return draw(len(names) * 128 + 10, 150 if letters else 118, [[_solid(n, 70 + i * 128, 60) if n in ('sphere', 'cube', 'cuboid', 'cylinder', 'cone', 'pyramid') else _flat(n, 70 + i * 128, 60, fill), T(70 + i * 128, 140, letters[i], size=20, w=700) if letters else ''] for i, n in enumerate(names)])


def pattern(*items, gaps=0):
    """a row of small shapes: 'circle red', 'square blue' ... or CamDay drawings '@star'; then gaps empty boxes with dotted sides"""
    out = []
    for i, t in enumerate(items):
        x = 36 + i * 62
        if t[0] == '@': out.append(art(t[1:], x, 36, 52)); continue
        k, _, c = t.partition(' '); f = COL.get(c or 'white'); out.append({'circle': lambda: C(x, 36, 23, f, sw=2.5), 'square': lambda: R(x - 22, 14, 44, 44, f, sw=2.5), 'triangle': lambda: poly([(x - 25, 58), (x, 12), (x + 25, 58)], f, sw=2.5), 'rectangle': lambda: R(x - 26, 21, 52, 30, f, sw=2.5)}[k]())
    return draw((len(items) + gaps) * 62 + 16, 72, out, [R(36 + (len(items) + i) * 62 - 24, 12, 48, 48, 'none', '#777', sw=1.8, dash='5 5') for i in range(gaps)])


def track(lo, hi, hide=(), step=1):
    """number track of boxes; hide = numbers to leave empty"""
    n = [lo + i * step for i in range(int((hi - lo) / step) + 1)]; per = 10; return draw(min(len(n), per) * 52 + 12, -(-len(n) // per) * 60 + 6, [[R(6 + i % per * 52, 6 + i // per * 60, 52, 46, '#fff' if v in hide else '#EEF4FC', sw=2), '' if v in hide else T(32 + i % per * 52, 36 + i // per * 60, str(v), size=21, w=600)] for i, v in enumerate(n)])


def numline(lo, hi, step=1, hide=(), jumps=(), mark=None):
    """number line; hide = labels left out, jumps = [(from, to, '+3')], mark = {number: 'K'} arrows from above"""
    n = [lo + i * step for i in range(int((hi - lo) / step) + 1)]; g = 520 / (len(n) - 1); X = lambda v: 30 + (v - lo) / step * g; y = 95 if jumps else 62 if mark else 22
    out = [L(18, y, 562, y, sw=2.5)] + [[L(X(v), y - 9, X(v), y + 9, sw=2), '' if v in hide else T(X(v), y + 32, str(v), size=18)] for v in n]
    for a, b, t in jumps: out += [path(f'M{X(a)} {y - 10} Q{(X(a) + X(b)) / 2} {y - 10 - min(130, 40 + abs(X(b) - X(a)))} {X(b)} {y - 10}', 'none', '#1F5FBF', sw=2.5), T((X(a) + X(b)) / 2, y - 18 - min(130, 40 + abs(X(b) - X(a))) / 2, t, size=17, w=700)]
    for v, t in (mark or {}).items(): out += [arrow(X(v), y - 34, X(v), y - 11, sw=2.5), T(X(v), y - 40, t, size=19, w=700)]
    return draw(580, y + 42, out)


def coins(*c, unit='c'):
    """coins and notes: coins(10, 10, 5) in cents; coins('$1', '$5') : $ values are drawn as notes from $5"""
    out, x = [], 10
    for v in c:
        if isinstance(v, str) and int(v[1:]) >= 5: out += [R(x, 24, 118, 60, GRE, sw=2.5, rx=4), T(x + 59, 63, v, size=24, w=700)]; x += 132
        else: r = 36 if isinstance(v, str) or v >= 10 else 29; out += [C(x + r, 54, r, '#FFE9B0' if isinstance(v, str) or v >= 10 else '#F3D3B8', sw=3), T(x + r, 61, v if isinstance(v, str) else f'{v}{unit}', size=20, w=700)]; x += 2 * r + 16
    return draw(x, 108, out)


def blockgraph(d, ylabel='', step=1):
    """blockgraph({'apple': 4, 'banana': 7}): one block for each child or thing"""
    top = max(d.values()); H = 40 + (top + 1) * 26; c = (RED2, YEL, ORA, GRE, LBL, PUR); w = len(d) * 100 + 90
    return draw(w, H + 40, [[R(80 + i * 100, H - (j + 1) * 26, 68, 26, c[i % 6], sw=1.5) for j in range(n)] + [T(114 + i * 100, H + 24, t, size=17)] for i, (t, n) in enumerate(d.items())], L(62, H, w - 10, H, sw=2.5), L(62, 24, 62, H, sw=2.5), [T(50, H + 6 - j * 26, str(j), 'end', 15) for j in range(0, top + 2, step)], T(20, H / 2 + 10, ylabel, size=15, rot=-90) if ylabel else '')


def pictogram(d):
    """pictogram({'Monday': ('apple', 3), 'Tuesday': ('apple', 5)}): 1 picture = 1"""
    m = max(n for _, n in d.values()); w = 130 + m * 50
    return draw(w, len(d) * 56 + 8, [[R(6, 4 + i * 56, w - 12, 56, '#fff', sw=1.5), L(120, 4 + i * 56, 120, 60 + i * 56, sw=1.5), T(62, 38 + i * 56, t, size=17, w=600), [art(a, 148 + k * 50, 32 + i * 56, 42) for k in range(n)]] for i, (t, (a, n)) in enumerate(d.items())])


def measure(*bars, cm=10):
    """coloured strips above a ruler in cm: measure(('red', 0, 9), ('blue', 0, 6)); start and end in cm"""
    g = 480 / cm; y = 12 + len(bars) * 36
    return draw(580, y + 72, [[R(40 + a * g, 10 + i * 36, (b - a) * g, 24, COL[c], sw=2), T(40 + (a + b) / 2 * g, 28 + i * 36, c, size=15)] for i, (c, a, b) in enumerate(bars)], ruler(40, y, cm=cm, px_cm=g, mm=False))


def balance_scale(left, right, tilt=0):
    """a pan balance: left and right = drawings or lists of them; tilt = 1 left side is down, -1 right side is down, 0 level"""
    a = 16 * tilt; q = lambda x: [x] if isinstance(x, str) else list(x); side = lambda cx, y, xs: [L(cx, y - 52, cx - 60, y, sw=1.5), L(cx, y - 52, cx + 60, y, sw=1.5), path(f'M{cx - 68} {y} Q{cx} {y + 26} {cx + 68} {y} Z', '#DCE6F2', sw=2.5), [art(n, cx + (i - (len(xs) - 1) / 2) * 44, y - 20, 48 if len(xs) > 1 else 66) for i, n in enumerate(xs)]]
    return draw(480, 230, L(110, 60 + a, 370, 60 - a, sw=6), L(240, 60, 240, 205, sw=6), poly([(190, 215), (290, 215), (240, 195)], '#9AA6B5', sw=2.5), C(240, 60, 7, INK), side(110, 112 + a, q(left)), side(370, 112 - a, q(right)))


def venn(a, b, A=(), AB=(), B=(), outside=()):
    """two rings; the things are words or '@' drawings"""
    thing = lambda t, x, y: art(t[1:], x, y - 6, 44) if t[0] == '@' else T(x, y, t, size=17); put = lambda xs, x: [thing(t, x, 95 + i * 42 - (len(xs) - 1) * 21 + 6) for i, t in enumerate(xs)]
    return draw(560, 230, R(6, 6, 548, 218, '#fff', '#777', sw=1.5), C(215, 122, 92, 'none', '#1F5FBF', sw=3), C(330, 122, 92, 'none', '#C0392B', sw=3), T(150, 26, a, size=17, w=700), T(400, 26, b, size=17, w=700), put(A, 172), put(AB, 272), put(B, 374), [thing(t, 60 if i % 2 else 500, 200 - i // 2 * 40) for i, t in enumerate(outside)])


def grid_shape(cells, cols, rows, mirror=None, size=34, dots=False):
    """squares on a grid: cells = [(col, row)] coloured, from the top left; mirror = the column line of a mirror"""
    return draw(cols * size + 20, rows * size + 20, [R(10 + c * size, 10 + r * size, size, size, LBL if (c, r) in cells else '#fff', '#999', sw=1.3) for r in range(rows) for c in range(cols)], L(10 + mirror * size, 4, 10 + mirror * size, rows * size + 16, '#C0392B', sw=3.5, dash='8 5') if mirror is not None else '')


def parts(*spec, letters='PQRST'):
    """shapes cut into parts: ('circle', 4, 1) = circle in 4 equal parts, 1 coloured; ('rectangle', 2, 0, [0.3, 0.7]) = unequal cuts; circle, square or rectangle"""
    out = []
    for i, (k, n, c, *cut) in enumerate(spec):
        x = 90 + i * 170; cut = cut[0] if cut else [1 / n] * n
        if k == 'circle': out += [C(x, 80, 66, '#fff', sw=2.5)] + [path(f'M{x} 80 L{x + 66 * math.sin(2 * math.pi * j / n):.1f} {80 - 66 * math.cos(2 * math.pi * j / n):.1f} A66 66 0 0 1 {x + 66 * math.sin(2 * math.pi * (j + 1) / n):.1f} {80 - 66 * math.cos(2 * math.pi * (j + 1) / n):.1f} Z', YEL if j < c else '#fff', sw=2.5) for j in range(n)]
        else:
            w, h = (132, 132) if k == 'square' else (150, 100); a = x - w / 2
            for j, f in enumerate(cut): out.append(R(a, 80 - h / 2, w * f, h, YEL if j < c else '#fff', sw=2.5)); a += w * f
        if len(spec) > 1: out.append(T(x, 176, letters[i], size=20, w=700))
    return draw(len(spec) * 170 + 10, 186 if len(spec) > 1 else 160, out)


# ---------- the paper ----------
def part(m, prompt, key, note='', a='Answer:', unit='', lines=0, ring=None, tick=None, match=None, order=None, table=None, none=False):
    p = {'m': m, 'q': prompt}
    if ring: p['ring'] = ring; p['own'] = True   # the prompt itself says "Put a ring round ..."
    elif match: p['match'] = {'l': match[0], 'r': match[1]}
    elif order or tick: p['order'] = order or tick
    elif table: p['table'] = {'head': table[0], 'rows': table[1]}
    elif lines: p['lines'] = lines
    elif not none: p['a'] = a; p.update({'unit': unit} if unit else {})
    return p, {'a': str(key), 'note': note}


class Paper:
    def __init__(s, pid, minutes=MIN):
        m = re.fullmatch(r'(mat|sci)([12])-p(\d+)', pid); s.id = pid; s.stage = int(m[2]) + (10 if m[1] == 'mat' else 0); s.num = int(m[3]); s.minutes = minutes; s.qs, s.key, s.jobs, s.errs = [], {}, [], []
        s.med = os.path.join(WEB, 'media/papers', pid); os.makedirs(s.med, exist_ok=True); os.makedirs(OUT, exist_ok=True)

    def pic(s, name, d):
        if isinstance(d, dict): s.jobs.append({'file': os.path.join(s.med, f'v2-{name}.svg'), 'fig': d})
        else: camday_draw.svg(name, d[1], d[2], d[3], s.med)
        return f'v2-{name}.svg'   # the prefix camday_draw.svg writes

    def thing(s, x):   # '@camel' = its own small picture file
        if not str(x).startswith('@'): return x
        s.pic(x[1:], draw(100, 100, art(x[1:], 50, 50, 96))); return {'img': f'v2-{x[1:]}.svg'}

    def q(s, lead, *parts, pic=None, alt='', table=None, hard=False):
        n = len(s.qs) + 1; q = {'n': n, **({'y': 1} if s.stage % 10 <= 2 else {}), 'q': lead, 'parts': []}; s.key[n] = {}
        if pic:
            if not lead: s.errs.append(f'Q{n}: a picture needs a first line above it, or it is not printed')
            q['img'] = s.pic(f'q{n}', pic); q['alt'] = alt or s.errs.append(f'Q{n}: alt missing') or ''; k, top, pt = SCALE[s.stage % 10]
            if not isinstance(pic, dict):
                w, h = pic[1:3]; q['w'] = round(min(155, w * k, top * w / h)); sizes = [float(x) for x in re.findall(r'font-size="([\d.]+)', re.sub(r'<svg .*?</svg>', '', ''.join(pic[3]), flags=re.S))]
                if sizes and min(sizes) * q['w'] / w / .3528 < pt - .3: s.errs.append(f'Q{n}: the smallest text of the picture prints at {min(sizes) * q["w"] / w / .3528:.1f} pt, less than {pt}: larger text, or a canvas less wide ({w}) or less high ({h})')
        if table: q['table'] = {'head': table[0], 'rows': table[1]}
        if hard: q['hard'] = True
        for i, (p, k) in enumerate(parts):
            l = 'abcdef'[i] if len(parts) > 1 else ''; p = ({'l': l} if l else {}) | p
            for box, k2 in [(p, 'ring'), (p, 'order'), (p.get('match', {}), 'l'), (p.get('match', {}), 'r')]:
                if box.get(k2): box[k2] = [s.thing(x) for x in box[k2]]
            for r in p.get('table', {}).get('rows', []): r[0] = s.thing(r[0])
            q['parts'].append(p); s.key[n][l] = k
            if not k['a']: s.errs.append(f'Q{n}{l}: no answer')
        most = WORDS[s.stage % 10]
        for t in [lead] + [p['q'] for p in q['parts']]:
            for x in re.split(r'(?<=[.!?])\s+|\n', t):
                if len([w for w in x.split() if re.search('[A-Za-z]', w)]) > most: s.errs.append(f'Q{n}: more than {most} words: "{x}"')
        s.qs.append(q)

    def write(s, out, f, x): t = os.path.join(out, f'.{s.id}.{f}'); open(t, 'w', encoding='utf-8').write(json.dumps(x, ensure_ascii=False) + '\n'); os.replace(t, os.path.join(out, f))   # in one step: other authors read the folder

    def pictures(s, d):
        used = set(re.findall(r'v2-[\w-]+\.svg', json.dumps(d))); [os.remove(os.path.join(s.med, f)) for f in os.listdir(s.med) if f not in used]   # pictures of an earlier draft
        if s.jobs:
            j = os.path.join(tempfile.mkdtemp(), 'j.json'); json.dump(s.jobs, open(j, 'w')); r = subprocess.run(['node', 'tools/pc_figs.mjs', j], capture_output=True, text=True, cwd=ROOT); s.errs += r.stdout.split('\n')[:-1] + ([r.stderr[:300]] if r.stderr else [])

    def save(s):
        tot = sum(p['m'] for q in s.qs for p in q['parts'])
        if tot != MARKS: s.errs.append(f'{tot} marks, not {MARKS}')
        d = {'id': s.id, 'course': s.stage, 'subject': 'Mathematics' if s.stage > 10 else 'Science', 'number': s.num, 'level': 'normal' if s.num <= 5 else 'hard', 'minutes': s.minutes, 'max': tot, 'sections': [{'k': '', 'title': '', 'qs': s.qs}]}
        s.write(OUT, s.id + '.json', d); s.write(OUT, s.id + '.key.json', {'id': s.id, 'answers': s.key}); s.pictures(d)
        if len(s.qs) != 10 or not s.qs[-1].get('hard'): s.errs.append('10 questions, the last one hard=True')
        ids = sorted((f[:-5] for f in os.listdir(OUT) if re.fullmatch(r'\w+-p\d+\.json', f)), key=lambda x: (x[:4], int(x.split('-p')[1])))
        s.write(OUT, 'index.json', [{k: v for k, v in json.load(open(os.path.join(OUT, i + '.json'))).items() if k != 'sections'} for i in ids])
        print(f'{s.id}: {len(s.qs)} questions, {tot} marks, pictures in {sum("img" in q for q in s.qs)}'); [print('ERROR', e) for e in s.errs]; sys.exit(1 if s.errs else 0)


class UnitTest(Paper):
    """End of Unit Test of one unit: a section for each lesson, numbered questions, the last one of a section is the thinking question (hard=True)"""
    def __init__(s, unit):
        m = re.fullmatch(r'stage(1?[1-6])-unit(\d\d)', unit); s.id = unit; s.stage = int(m[1]); s.num = int(m[2]); s.qs, s.key, s.jobs, s.errs, s.sec = [], {}, [], [], []
        s.U = json.load(open(os.path.join(WEB, f'content/{unit}.json'))); s.med = os.path.join(WEB, 'media/papers', unit); os.makedirs(s.med, exist_ok=True)

    def section(s, title, code=''): s.sec.append({'k': 'ABCDEFGH'[len(s.sec)], 'title': title, **({'code': code} if code else {}), 'from': len(s.qs)})

    def save(s):
        lv = s.stage % 10; (q0, q1), (m0, m1), minutes = UNIT[lv]; tot = sum(p['m'] for q in s.qs for p in q['parts']); out = os.path.join(WEB, 'content/eou')
        for a, b in zip(s.sec, [x['from'] for x in s.sec[1:]] + [len(s.qs)]):
            a['qs'] = s.qs[a.pop('from'):b]; h = [bool(q.get('hard')) for q in a['qs']]
            if len(h) < 2 or h != [False] * (len(h) - 1) + [True]: s.errs.append(f"section {a['k']}: 2 or more questions, the last one (and only that) hard=True")
        if not s.sec or s.sec[0]['qs'][:1] != s.qs[:1]: s.errs.append('section(...) comes before the first question')
        if not q0 <= len(s.qs) <= q1 or not m0 <= tot <= m1: s.errs.append(f'{len(s.qs)} questions and {tot} marks (Stage {lv}: {q0} to {q1} questions, {m0} to {m1} marks)')
        d = {'unit': s.id, 'minutes': minutes, 'calculator': False, **({'young': True} if lv <= 2 else {}), 'sections': s.sec}
        s.write(out, s.id + '.json', d); s.write(out, s.id + '.key.json', {'unit': s.id, 'answers': s.key}); s.pictures(d)
        print(f'{s.id}: {len(s.qs)} questions, {tot} marks, {len(s.sec)} sections, pictures in {sum("img" in q for q in s.qs)}'); [print('ERROR', e) for e in s.errs]; sys.exit(1 if s.errs else 0)
