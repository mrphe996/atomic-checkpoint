"""Self-test for content/private/pc2/figs/camday_draw.py: renders a gallery of every component with a few parameter
sets into /tmp/camday_draw_gallery, checks each SVG parses, that no two labels overlap and that every label stays
inside the viewBox (text boxes from the module's Lexend width estimate), then writes PNGs and gallery.png to look at.
Also checks every function named in docs/camday-knowledge/components/visual-index.json exists.
Usage: python3 tests/camday_draw_test.py"""
import json, math, os, shutil, subprocess, sys
import xml.etree.ElementTree as ET

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'content/private/pc2/figs'))
from camday_draw import *  # noqa: E402,F403
import camday_draw  # noqa: E402

OUT = '/tmp/camday_draw_gallery'
G = []   # (name, w, h, body)


def add(name, w, h, body):
    G.append((name, w, h, body))


# gallery ---------------------------------------------------------------------------------------------
add('thermometer', 520, 380, thermometer(60, 40, 300, 23, -10, 50, 1, 10)
    + thermometer(230, 40, 300, 37.5, 30, 45, 0.5, 1) + thermometer(400, 40, 300, -4, -20, 110, 2, 5))   # last one: label step raised
add('measuring-cylinder', 560, 400, measuring_cylinder(60, 50, 320, 52, 40, 70, 1, 10)
    + measuring_cylinder(240, 50, 320, 7.4, 0, 10, 0.2, 1) + measuring_cylinder(420, 50, 320, 63, 0, 100, 1, 5))
add('forcemeter', 520, 460, forcemeter(130, 60, 6.5, 10, 2, 0.5) + forcemeter(380, 60, 34, 50, 10, 2, load=False))
add('dial-meter', 700, 300, dial_meter(30, 30, 'A', 1.0, 0.35, 'ammeter') + dial_meter(370, 30, 'V', 10, 7.0, 'voltmeter'))
add('balance', 420, 150, balance(20, 130, '42.5 g') + balance(230, 130, '0.00 g'))
add('ruler', 720, 200, ruler(30, 20, 15, 36, mm=True) + ruler(30, 120, 30, 20, mm=False))
add('beaker', 520, 300, beaker(100, 270, fill=0.6) + beaker(280, 270, 120, 180, 0.3, '#F7D3D9', RED) + beaker(430, 270, 100, 140, 0))
add('test-tube', 300, 260, test_tube(60, 30, 230) + test_tube(150, 30, 230, fill=0.4) + test_tube(240, 60, 230, 28, 0.7, '#FDE3D2', ORG))
add('bunsen', 560, 320, bunsen(100, 300, 'blue') + bunsen(280, 300, 'yellow') + bunsen(460, 300, None, gas=False))
add('circuit-symbols', 720, 150, sum(([*SYMBOLS[n][0](60 + i * 85, 70), T(60 + i * 85, 125, n.replace('_', ' '), size=12)]
                                      for i, n in enumerate(SYMBOLS)), []))
add('series-circuit', 680, 280, series_circuit(40, 60, 640, 200, [('battery', 'cells'), ('switch', 'switch')],
                                                [('ammeter', 'A1'), ('lamp', 'lamp 1'), ('ammeter', 'A2'), ('lamp', 'lamp 2')]))
add('series-circuit-2', 520, 270, series_circuit(40, 60, 480, 170, [('cell', 'cell'), ('switch_closed', 'closed switch')], ['resistor', 'lamp'])
    + voltmeter_across(146, 226, 170, 55) + [T(186, 152, 'resistor', size=14), T(333, 152, 'lamp', size=14)])   # resistor at x 186.7
add('number-line', 680, 260, number_line(50, 70, -8, 4, 46, points=[(-3, 'closed', BLU, 'P')], ray=(-4, 'right', 'open', RED))
    + number_line(50, 200, 0, 1, 560, 0.1, fmt=lambda v: num(round(v, 1)), ray=(0.3, 'left', 'closed', GRN)))
add('number-line-dense', 680, 120, number_line(40, 60, -100, 100, 3, 5))     # 40 steps of 15 px: auto label spacing
B1, P1 = coordinate_grid(60, 420, 36, -5, 5, -5, 5)
B2, P2 = coordinate_grid(470, 420, 18, -10, 10, -10, 10)                        # small cells: labels every 2
add('coordinate-grid', 900, 470, B1 + [C(*P1(4, -3), 6, RED, RED)] + B2 + [poly([P2(1, 2), P2(6, 2), P2(6, 8)], FILL_GRN, GRN, 2)])
B3, _ = coordinate_grid(60, 360, 30, 0, 12, 0, 10)
add('coordinate-grid-q1', 480, 400, B3)
gb, ga = line_graph(100, 320, 520, 260, (0, 24), (0, 35), 2, 5, 'time of day in hours', 'air temperature in °C',
                    [([(0, 14), (4, 11), (8, 14), (12, 27), (16, 29), (20, 19), (24, 14)], BLU, 'Kano')], minor=(1, 1))
add('line-graph', 700, 400, gb)
gb2, _ = line_graph(100, 320, 300, 260, (1950, 2020), (0, 400), 5, 25, 'year', 'mass in g',
                    [([(1950, 20), (1980, 180), (2020, 390)], RED), ([(1950, 300), (2020, 60)], GRN)], marker='cross')
add('line-graph-dense', 460, 400, gb2)   # 14 year labels in 300 px: every 2nd or more
add('bar-chart', 640, 420, bar_chart(110, 320, 480, 270, [('hummingbird\nflight muscle', 2400), ('chicken\nbreast muscle', 600),
                                                          ('human\nskin', 150), ('human\nfat', 50)], 2500, 500,
                                     'type of cell', 'mean number of mitochondria', minor=100))
add('bar-chart-2', 520, 360, bar_chart(90, 280, 380, 220, [(m, v) for m, v in zip('JFMAMJ', [3, 0, 12, 40, 75, 110])], 120, 10,
                                       'month', 'rainfall in mm'))
add('particle-box', 760, 230, particle_box(20, 20, 170, 170, 'solid', 40) + particle_box(210, 20, 170, 170, 'liquid', 30)
    + particle_box(400, 20, 170, 170, 'gas', 9) + particle_box(590, 20, 150, 170, 'gas', 12, 7, [BLU, ORG], seed=3)
    + [T(105, 220, 'solid', size=15, w=600), T(295, 220, 'liquid', size=15, w=600), T(485, 220, 'gas', size=15, w=600),
       T(665, 220, 'mixture', size=15, w=600)])
add('particle-box-points', 220, 220, particle_box(20, 20, 180, 180, points=[(0.2, 0.2), (0.5, 0.5), (0.8, 0.8)], r=10, colour=GRN))
fa = [R(300, 150, 120, 70, '#E9D8C0', INK, 2, 6)]
fa += force_arrow(360, 220, 'down', 80, 'weight 20 N') + force_arrow(360, 150, 'up', 80, 'support force 20 N', BLU)
fa += force_arrow(420, 185, 'right', 90, 'push 8 N', GRN) + force_arrow(300, 185, 'left', 90, 'friction 5 N', ORG)
fa += force_arrow(120, 300, 45, 80, 'pull', RED)
add('force-arrows', 720, 380, fa)
add('food-chain', 860, 120, food_chain(20, 60, ['grass', 'grasshopper', 'lizard', 'hawk'], gap=60))
add('food-web', 700, 380, food_web({'grass': (120, 320), 'acacia': (400, 320), 'zebra': (120, 180), 'giraffe': (400, 180),
                                    'lion': (260, 50), 'termite': (600, 250)},
                                   [('grass', 'zebra'), ('acacia', 'giraffe'), ('zebra', 'lion'), ('giraffe', 'lion'), ('acacia', 'termite')],
                                   producers=('grass', 'acacia')))
add('labels', 520, 160, [R(40, 40, 200, 80, PALE, GREY, 1.5, 8), L(20, 80, 500, 80, BLU, 3), T(400, 85, 'halo label', size=15, halo=True)]
    + leader(300, 40, 200, 60, 'leader label') + [arrow(300, 140, 460, 140, INK, 2, 9), T(380, 132, 'arrow', size=13)])


# checks ----------------------------------------------------------------------------------------------
def boxes(root):
    out = []
    for t in root.iter('{http://www.w3.org/2000/svg}text'):
        s = ''.join(t.itertext())
        x, y, size = float(t.get('x')), float(t.get('y')), float(t.get('font-size', 15))
        w = text_w(s, size, int(t.get('font-weight', 400)))
        a = t.get('text-anchor', 'start')
        x0 = x - (w / 2 if a == 'middle' else w if a == 'end' else 0)
        corners = [(x0, y - 0.78 * size), (x0 + w, y - 0.78 * size), (x0, y + 0.22 * size), (x0 + w, y + 0.22 * size)]
        rot = t.get('transform')
        if rot:
            ang, cx, cy = map(float, rot[rot.index('(') + 1:-1].split())
            c, s_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            corners = [(cx + (px - cx) * c - (py - cy) * s_, cy + (px - cx) * s_ + (py - cy) * c) for px, py in corners]
        xs, ys = [p[0] for p in corners], [p[1] for p in corners]
        out.append((s, min(xs), min(ys), max(xs), max(ys)))
    return out


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    bad = []
    if '&amp;' not in T(0, 0, 'A & B') or '&amp;amp;' in T(0, 0, 'A &amp; B'):   # VISUAL-009
        bad.append('T(): a bare & is not escaped (or an entity is escaped twice)')
    for name, w, h, body in G:
        path = svg(name, w, h, body, OUT)
        try:
            root = ET.parse(path).getroot()
        except ET.ParseError as e:
            bad.append(f'{name}: does not parse ({e})'); continue
        bx = boxes(root)
        for s, x0, y0, x1, y1 in bx:
            if x0 < 0 or y0 < 0 or x1 > w or y1 > h:
                bad.append(f'{name}: "{s}" outside the viewBox ({x0:.0f},{y0:.0f},{x1:.0f},{y1:.0f} in {w}x{h})')
        for i in range(len(bx)):
            for j in range(i + 1, len(bx)):
                a, c = bx[i], bx[j]
                if min(a[3], c[3]) - max(a[1], c[1]) > 0.5 and min(a[4], c[4]) - max(a[2], c[2]) > 0.5:
                    bad.append(f'{name}: "{a[0]}" overlaps "{c[0]}"')
    # logic checks
    assert every(18, ['−10'], 12, gap=6) == 2 and every(40, ['−10'], 12) == 1
    assert camday_draw._fit_step(5, 2, 3.5, 13) == 10   # 2.5 labels too tight: 5 -> 10 (17.5 px apart)
    a = Axes([], 0, 100, 100, 100, (0, 10), (0, 50), 1, 5, '', '')
    assert (a.X(5), a.Y(25)) == (50, 50)
    # registry: every function named there exists
    idx = json.load(open(os.path.join(ROOT, 'docs/camday-knowledge/components/visual-index.json'), encoding='utf-8'))
    for c in idx['components']:
        if not hasattr(camday_draw, c['function']):
            bad.append(f"visual-index: {c['assetId']} names missing function {c['function']}")
    ids = [c['assetId'] for c in idx['components']]
    if len(ids) != len(set(ids)):
        bad.append('visual-index: duplicate assetId')
    # PNGs for looking at
    if shutil.which('rsvg-convert'):
        pngs = []
        for name, *_ in G:
            p = os.path.join(OUT, f'v2-{name}.png')
            subprocess.run(['rsvg-convert', '-o', p, os.path.join(OUT, f'v2-{name}.svg')], check=True)
            pngs.append(p)
        try:
            from PIL import Image
            ims = [Image.open(p) for p in pngs]
            W = 1800
            rows, row, rw = [], [], 0
            for im in ims:
                if rw + im.width > W and row:
                    rows.append(row); row, rw = [], 0
                row.append(im); rw += im.width + 10
            rows.append(row)
            sheet = Image.new('RGB', (W, sum(max(i.height for i in r) + 10 for r in rows)), '#BBBBBB')
            y = 0
            for r in rows:
                x = 0
                for im in r:
                    sheet.paste(im, (x, y)); x += im.width + 10
                y += max(i.height for i in r) + 10
            sheet.save(os.path.join(OUT, 'gallery.png'))
        except ImportError:
            pass
    try:   # VISUAL-011: a string component added with += must be refused, not written as an unreadable SVG
        svg('selftest-bad', 10, 10, ['<line/>'] + list(arrow(0, 0, 5, 5)), '/tmp/camday_draw_selftest')
        bad.append('svg() accepted single characters in the body (VISUAL-011)')
    except ValueError:
        pass
    for m in bad:
        print('FAIL', m)
    print(f'{len(G)} gallery pictures, {len(idx["components"])} registered components, {len(bad)} problems -> {OUT}')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
