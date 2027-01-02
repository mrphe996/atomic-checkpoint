"""The home page of a learner (HOME-WAY-01): the way through the unit has one stop for each lesson and one for the Unit Test, nothing overlaps or leaves the screen, a stop opens its lesson, and each day keeps its minutes and XP.
python3 tests/e2e_dashboard.py  (needs `node tools/dev-server.mjs`)"""
import os, sys
from playwright.sync_api import sync_playwright
B = os.environ.get('BASE', 'http://localhost:8765/'); n = 0; bad = []
def ok(c, t):
    global n; n += 1; print(('ok   ' if c else 'FAIL ') + t, flush=True); c or bad.append(t)
LOOK = """() => { const T = document.querySelector('.trail'), R = T.getBoundingClientRect(), S = [...T.querySelectorAll('.tr-stop')], box = S.map(s => s.querySelector('.tr-box').getBoundingClientRect());
  const hit = (a, b) => a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 1 && b.top < a.bottom - 1;
  return { stops: S.length, lessons: Core.C.sections.length, rows: document.querySelectorAll('.drow').length, stamps: document.querySelectorAll('.stamps li').length, units: Core.INDEX.units.filter(u => u.ready).length,
    wide: document.documentElement.scrollWidth - innerWidth, out: box.filter(b => b.left < R.left - 1 || b.right > R.right + 1 || b.bottom > R.bottom + 1).length, hits: box.filter((a, i) => box.some((b, j) => j > i && hit(a, b))).length,
    here: T.querySelectorAll('.tr-stop.here').length, pics: S.filter(s => s.querySelector('.tr-pic').childElementCount).length, small: Math.min(...S.map(s => { const r = s.getBoundingClientRect(); return +Math.min(r.width, r.height).toFixed(2); })) }; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    for stage, unit in ((4, 3), (5, 1), (16, 3), (22, 2), (8, 3), (19, 2), (28, 2)):
        pg = b.new_context(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce').new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.goto(B + '?reset=1'); pg.wait_for_function('window.Backend && window.Core')
        pg.evaluate("s => Backend.signUp({ name: 'An', email: 'an@example.com', password: 'password123', birthYear: new Date().getFullYear() - 6 - s % 10, stage: s % 10, tester: true })", stage); pg.goto(B + '#home'); pg.reload(); pg.wait_for_selector('.trail', timeout=15000)
        pg.evaluate("async ([s, u]) => { if (Core.STAGE !== s) await Core.switchStage(s); await Core.switchUnit(u); location.hash = '#x'; location.hash = '#home'; }", [stage, unit]); pg.wait_for_function('u => Core.UNO === u && document.querySelector(".trail")', arg=unit); pg.wait_for_timeout(700)
        for w in (1280, 820, 390):
            pg.set_viewport_size({'width': w, 'height': 900}); pg.wait_for_timeout(350); r = pg.evaluate(LOOK)
            ok(r['stops'] == r['lessons'] + 1 == r['rows'] + 1 and r['stamps'] == r['units'] and r['here'] == 1 and r['pics'] == r['stops'] and not (r['wide'] > 0 or r['out'] or r['hits']) and r['small'] >= 40, f'Stage {stage} Unit {unit} at {w}: one stop for each lesson and the test, one stamp for each unit, nothing cut or overlapping {r}')
        if stage == 4:
            pg.set_viewport_size({'width': 1280, 'height': 900})
            pg.evaluate("""() => { const st = Core.cur(), old = {}; for (let i = 1; i < 40; i++) { const d = new Date(Date.now() - i * 864e5); old[d.toISOString().slice(0, 10)] = [5, 600]; } st.log = old; Core.persist(); const q = Core.C.sections[0].req[0]; st.items[q.id] = { done: true, ok: true, tries: 1, score: 1 }; Core.persist(); }""")
            L = pg.evaluate('Core.cur().log'); T = pg.evaluate('Core.today()'); ok(L.get(T, [0])[0] == 12 and len(L) <= 21, f'A right answer puts its 12 XP on today, and only three weeks are kept {L.get(T)} {len(L)}')
            pg.evaluate("location.hash = '#x'; location.hash = '#home'"); pg.wait_for_timeout(700); k = pg.evaluate("[...document.querySelectorAll('#weekStrip .wk-m')].map(x => x.innerText.trim())"); ok(len(k) == 7 and all(x in ('', '10') for x in k), f'This week shows the minutes of each day {k}')
            pg.click('.trail .tr-stop:nth-of-type(1)'); pg.wait_for_function("location.hash === '#v-3-1'", timeout=5000); ok(True, 'A stop opens its lesson')
        pg.context.close()
    ok(not errs, f'No page errors {errs[:2]}'); b.close()
print(f'{n - len(bad)} of {n} passed'); sys.exit(1 if bad else 0)
