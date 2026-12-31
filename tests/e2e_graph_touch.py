"""Every graph a learner plots can be plotted with a finger on a phone (GRAPH-FINE-01): a tap puts a point on the nearest crossing, and where a value lies between the lines
the point is moved there with two buttons. All graph questions of the courses, 390 px wide, by touch alone; the plotted points are marked right."""
import glob, json, math, os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); Q = {}
def walk(o):
    if isinstance(o, list): [walk(x) for x in o]
    elif isinstance(o, dict): o.get('type') == 'graph' and isinstance(o.get('plot') or o.get('pts'), list) and Q.setdefault(o['id'], o); [walk(x) for x in o.values()]
for f in glob.glob(os.path.join(ROOT, 'web/content/stage*-unit*.json')): walk(json.load(open(f, encoding='utf8')))
# the Unit Tests carry no answers on the page: there the points are the numbers of the table in the question (GRAPH-PAPER-MOVE-01)
def table(q):
    num, rows = float, q['data']['rows']
    if len(rows) == 1: return [[num(x), num(y)] for x, y in zip(q['data']['head'][1:], rows[0][1:])]
    return [[(num(r[0].split(' ')[0]) + num(r[0].split(' ')[-1])) / 2, num(r[1])] for r in rows]
PAPER = {}
for f in glob.glob(os.path.join(ROOT, 'web/content/stage*-unit*.json')):
    for l in (json.load(open(f, encoding='utf8')).get('tests') or {}).values():
        if isinstance(l, list): PAPER.update({q['id']: q for q in l if q.get('type') == 'graph' and q.get('data')})
bad, small, moved, wrong, ties, stays = [], [], 0, [], 0, []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); ctx = b.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True, reduced_motion='reduce'); pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE); pg.wait_for_function('window.QE && window.GradeCore'); pg.evaluate("document.body.innerHTML = '<main id=\"main\" style=\"padding:16px\"><section class=\"card qcard\" id=\"host\"></section></main>'")
    def plot(i, q, pts):
        pg.evaluate("q => { const h = document.getElementById('host'); h.innerHTML = ''; window.__r = null; QE.renderBody(q, h, { seed: 'g', onChange: r => { __r = r; } }); scrollTo(0, 0); }", q)
        pg.wait_for_function("!document.querySelector('#host .vfig[data-f]')"); pg.wait_for_timeout(60)   # its picture stands above the graph and moves it
        n = 0
        for x, y in pts:
            at = pg.evaluate("""([x, y]) => { let best = null; for (const c of document.querySelectorAll('#host .hitc')) { const [a, b] = c.dataset.p.split(',').map(Number), d = Math.abs(a - x) * 1e6 + Math.abs(b - y); if (!best || d < best.d) best = { d, c, a, b }; }
              best.c.scrollIntoView({ block: 'center' }); const r = best.c.getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2, a: best.a, b: best.b }; }""", [x, y])
            pg.touchscreen.tap(at['x'], at['y']); got = pg.evaluate("__r && __r.pts[__r.pts.length - 1]") or [at['a'], at['b']]
            for axis, want, have in (('x', x, got[0]), ('y', y, got[1])):
                for _ in range(60):
                    if abs(want - have) < 1e-6: break
                    m = pg.query_selector(f'#host [data-move="{axis}{"+" if want > have else "-"}"]')
                    if not m: break
                    box = m.bounding_box(); min(box['width'], box['height']) < 43.9 and small.append((i, box['width'], box['height'])); m.tap(); n += 1; have = round(have + (1 if want > have else -1) * float(m.get_attribute('data-step')), 6)
        return n
    for i, q in sorted(Q.items()):
        n = plot(i, q, q.get('plot') or q['pts'])
        moved += n > 0; f = q.get('follow')
        ok = pg.evaluate("([q, f]) => { const r = Object.assign({}, __r, { f }); return GradeCore.grade(q, r).ok; }", [q, next((k for k, o in enumerate(f['options']) if o.get('ok')), None) if f else None])
        ok or bad.append((i, pg.evaluate('JSON.stringify(__r)')))
        if i == 'u1s2r6': pg.evaluate("document.querySelector('#host .graph').scrollIntoView()"); pg.screenshot(path='/tmp/graph_touch.png')
    for w in (390, 320):
        pg.set_viewport_size({'width': w, 'height': 844})
        for i, q in sorted(PAPER.items()):
            want = table(q); plot(i, q, want); got = pg.evaluate('__r && __r.pts') or []
            if sorted(got) != sorted(want): wrong.append((i, w, got, want))
    # a point halfway between two crossings goes away from either of them (GRAPH-REMOVE-TIE-01)
    halves = lambda v, a: [a['min'] + k * a['step'] for k in {f((v - a['min']) / a['step']) for f in (lambda t: math.floor(t + 1e-6), lambda t: math.ceil(t - 1e-6))}] if abs((v - a['min']) / a['step'] % 1 - 0.5) < 1e-6 else [a['min'] + round((v - a['min']) / a['step']) * a['step']]
    for i, q in sorted({**Q, **PAPER}.items()):
        for x, y in (table(q) if i in PAPER else q.get('plot') or q['pts']):
            C = [[cx, cy] for cx in halves(x, q['x']) for cy in halves(y, q['y'])]
            if len(C) > 1: ties += 1
            for c in C if len(C) > 1 else []:
                plot(i, q, [[x, y]]); pg.evaluate("([a, b]) => { const c = [...document.querySelectorAll('#host .hitc')].find(c => { const [x, y] = c.dataset.p.split(',').map(Number); return Math.abs(x - a) < 1e-6 && Math.abs(y - b) < 1e-6; }); c.dispatchEvent(new MouseEvent('click', { bubbles: true })); }", c)
                left = pg.evaluate('__r.pts'); left and stays.append((i, [x, y], c, left))
    b.close()
res = [(len(Q) > 40 and not bad, f'G1 {len(Q)} graphs plotted by touch at 390 px, all points right {bad[:6]}'), (moved > 12 and not small, f'G2 {moved} of them with values between the lines, moved there with buttons of 44 px {small[:4]}'), (len(PAPER) > 3 and not wrong, f'G3 {len(PAPER)} graph tasks of the Unit Tests: every number of the table can be plotted by touch, 390 and 320 px wide {wrong[:3]}'), (ties > 3 and not stays, f'G4 {ties} points halfway between two crossings go away from either of them {stays[:3]}'), (not errs, f'G5 No page errors {errs[:3]}')]
for c, m in res: print(('PASS  ' if c else 'FAIL  ') + m)
print(f'{sum(c for c, _ in res)}/{len(res)} passed'); sys.exit(0 if all(c for c, _ in res) else 1)
