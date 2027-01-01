"""An iPad that stays on iOS 12 or 13 (OLD-IPAD-02): Chrome without what its Safari lacks. Run with the dev server on :8765.
It cannot show how such an iPad lays a page out, only that nothing stops: tests/old-ipad.test.mjs looks for words it cannot read."""
import os
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
OLD = """for (const C of [Element, Document, DocumentFragment]) delete C.prototype.replaceChildren; for (const k of ['replaceAll', 'matchAll', 'at']) delete String.prototype[k]; for (const k of ['at', 'findLast', 'findLastIndex']) delete Array.prototype[k];
delete window.ResizeObserver; delete window.structuredClone; delete Object.hasOwn; delete Crypto.prototype.randomUUID; delete Promise.any; if (window.Intl) delete Intl.Segmenter;"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); ctx = b.new_context(viewport={'width': 768, 'height': 1024}, reduced_motion='reduce'); ctx.add_init_script(OLD); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); go = lambda h, s: (pg.goto('about:blank'), pg.goto(BASE + h), pg.wait_for_selector(s, timeout=20000))
    go('?reset=1#home', '#main'); pg.wait_for_timeout(1500); ok(pg.evaluate("!Object.getOwnPropertyDescriptor(Element.prototype, 'replaceChildren').toString().includes('native') && typeof AtomicApp === 'object'") and len(pg.inner_text('body')) > 800, 'O1 the home page opens')
    go('#signin', '.gate, body.gate'); pg.wait_for_timeout(600); ok(pg.locator('input[type=password]').count() > 0, 'O2 the sign-in page has its boxes')
    pg.evaluate("""(async () => { await Backend.signUp({ email: 'old@example.com', password: 'password123', name: 'Old Ipad', birthYear: 2013, grade: 'Year 7', country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); })()"""); pg.wait_for_timeout(2500)
    shown = []
    for h, s in (('#home', '#main'), ('#v-1-1', '#main video, #main .player, #main .vwrap'), ('#ex-1-1', '.qbody'), ('#test', '#startTest'), ('#result', '#main')): go(h, s); pg.wait_for_timeout(900); shown.append(len(pg.inner_text('#main')))
    ok(all(n > 60 for n in shown), f'O3 dashboard, lesson, practice, Unit Test and results open {shown}')
    n = pg.evaluate("""() => { const Q = ['A', 'B'].flatMap(F => Core.C.tests[F]), bad = []; Q.forEach(q => { const h = document.createElement('div'); document.body.append(h); try { QE.renderBody(q, h, { seed: 'old' }); if (!h.childElementCount) bad.push(q.id); } catch (e) { bad.push(q.id + ' ' + e.message); } h.remove(); }); return [Q.length, bad]; }""")
    ok(n[0] > 40 and not n[1], f'O4 {n[0]} questions of a Unit Test are drawn {n[1][:3]}')
    go('#test', '#startTest'); pg.click('#startTest'); pg.wait_for_selector('body.exam-mode', timeout=15000); pg.wait_for_timeout(800); ok(pg.locator('.qbody, .pcq').count() > 0, 'O5 the exam room opens')
    ok(not errs, f'O6 no page errors {errs[:3]}'); b.close()
fails = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); raise SystemExit(1 if fails else 0)
