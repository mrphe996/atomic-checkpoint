"""Every graph a learner plots can be plotted with a finger on a phone (GRAPH-FINE-01): a tap puts a point on the nearest crossing, and where a value lies between the lines
the point is moved there with two buttons. All graph questions of the courses, 390 px wide, by touch alone; the plotted points are marked right."""
import glob, json, os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); Q = {}
def walk(o):
    if isinstance(o, list): [walk(x) for x in o]
    elif isinstance(o, dict): o.get('type') == 'graph' and isinstance(o.get('plot') or o.get('pts'), list) and Q.setdefault(o['id'], o); [walk(x) for x in o.values()]
for f in glob.glob(os.path.join(ROOT, 'web/content/stage*-unit*.json')): walk(json.load(open(f, encoding='utf8')))
bad, small, moved = [], [], 0
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); ctx = b.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True, reduced_motion='reduce'); pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE); pg.wait_for_function('window.QE && window.GradeCore'); pg.evaluate("document.body.innerHTML = '<main id=\"main\" style=\"padding:16px\"><section class=\"card qcard\" id=\"host\"></section></main>'")
    for i, q in sorted(Q.items()):
        pg.evaluate("q => { const h = document.getElementById('host'); h.innerHTML = ''; window.__r = null; QE.renderBody(q, h, { seed: 'g', onChange: r => { __r = r; } }); scrollTo(0, 0); }", q)
        pg.wait_for_function("!document.querySelector('#host .vfig[data-f]')"); pg.wait_for_timeout(60)   # its picture stands above the graph and moves it
        n = 0
        for x, y in q.get('plot') or q['pts']:
            at = pg.evaluate("""([x, y]) => { let best = null; for (const c of document.querySelectorAll('#host .hitc')) { const [a, b] = c.dataset.p.split(',').map(Number), d = Math.abs(a - x) * 1e6 + Math.abs(b - y); if (!best || d < best.d) best = { d, c, a, b }; }
              best.c.scrollIntoView({ block: 'center' }); const r = best.c.getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2, a: best.a, b: best.b }; }""", [x, y])
            pg.touchscreen.tap(at['x'], at['y']); got = pg.evaluate("__r && __r.pts[__r.pts.length - 1]") or [at['a'], at['b']]
            for axis, want, have in (('x', x, got[0]), ('y', y, got[1])):
                for _ in range(60):
                    if abs(want - have) < 1e-6: break
                    m = pg.query_selector(f'#host [data-move="{axis}{"+" if want > have else "-"}"]')
                    if not m: break
                    box = m.bounding_box(); min(box['width'], box['height']) < 43.9 and small.append((i, box['width'], box['height'])); m.tap(); n += 1; have = round(have + (1 if want > have else -1) * float(m.get_attribute('data-step')), 6)
        moved += n > 0; f = q.get('follow')
        ok = pg.evaluate("([q, f]) => { const r = Object.assign({}, __r, { f }); return GradeCore.grade(q, r).ok; }", [q, next((k for k, o in enumerate(f['options']) if o.get('ok')), None) if f else None])
        ok or bad.append((i, pg.evaluate('JSON.stringify(__r)')))
        if i == 'u1s2r6': pg.evaluate("document.querySelector('#host .graph').scrollIntoView()"); pg.screenshot(path='/tmp/graph_touch.png')
    b.close()
res = [(len(Q) > 40 and not bad, f'G1 {len(Q)} graphs plotted by touch at 390 px, all points right {bad[:6]}'), (moved > 12 and not small, f'G2 {moved} of them with values between the lines, moved there with buttons of 44 px {small[:4]}'), (not errs, f'G3 No page errors {errs[:3]}')]
for c, m in res: print(('PASS  ' if c else 'FAIL  ') + m)
print(f'{sum(c for c, _ in res)}/{len(res)} passed'); sys.exit(0 if all(c for c, _ in res) else 1)
