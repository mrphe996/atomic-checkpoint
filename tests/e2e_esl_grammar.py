"""ESL Grammar card: every lesson with a grammar target shows a Grammar tile next to Practice; the Grammar page gives the rule,
plays the explanation that is already inside the lesson video (a segment, no new video) and opens the lesson's grammar questions
as their own level in the practice room. Phone and tablet. Usage: python3 tests/e2e_esl_grammar.py (needs npm run dev)."""
import os
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for dev, vp in (('phone', {'width': 390, 'height': 844}), ('tablet', {'width': 820, 'height': 1180})):
        errs = []
        for stg in (22, 23, 24, 25, 26, 27, 28, 29):   # a fresh learner per stage: the practice room keeps a learner inside until Core is done
            pg = b.new_context(viewport=vp, has_touch=True).new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
            pg.evaluate(f"(async()=>{{ await Backend.signUp({{email:'gr{dev}{stg}@example.com',password:'password123',name:'Gia Test',birthYear:2014,grade:'Year 6',country:'VN',schoolOther:'Camday',tester:true}}); await Core.boot(Core.C); }})()")
            pg.wait_for_timeout(1500)
            pg.evaluate(f"(async()=>{{ await Core.switchStage({stg}); await Core.switchUnit(1); }})()"); pg.wait_for_timeout(1500)
            pg.evaluate("location.hash = 'home'"); pg.wait_for_timeout(600); pg.evaluate("location.hash = 'u-1'"); pg.wait_for_timeout(1500)
            tiles = pg.evaluate("[...document.querySelectorAll('a.u4tile')].filter(a => /^Grammar/.test(a.innerText.trim())).length"); n = pg.evaluate("Core.C.sections.length")
            ok(tiles == n, f'{dev} stage {stg - 20}: Grammar tile on {tiles}/{n} lessons')
            if not tiles: continue
            sid = pg.evaluate("Core.C.sections[0].id")
            pg.evaluate("Core.C.sections.forEach(s => { const vs = Core.vstate(Core.cur(), s.id); vs.completed = true; s.stops.forEach(x => vs.stops[x.id] = { done: true, ok: true, tries: 1 }); }); Core.persist()")
            pg.evaluate(f"location.hash = 'gr-{sid.replace('.', '-')}'"); pg.wait_for_timeout(1000)
            card = pg.query_selector('#grammarCard'); ok(card is not None and len(card.inner_text()) > 20, f'{dev} stage {stg - 20}: Grammar page for {sid} shows the rule')
            if pg.query_selector('#watchGrammar'):
                pg.click('#watchGrammar'); pg.wait_for_timeout(2500)
                r = pg.evaluate("({ h: location.hash, b: (document.querySelector('#segBanner') || {}).textContent || '', loaded: (document.querySelector('video') || {}).readyState > 0, t: (document.querySelector('video') || {}).currentTime || 0 })")
                ok(r['h'].startswith('#v-') and 'Grammar' in r['b'] and (not r['loaded'] or r['t'] > 5), f'{dev} stage {stg - 20}: the lesson video opens on its grammar part ({r["b"][:60]!r}, video loaded here: {r["loaded"]})')
                pg.click('#practiseGrammar')
            else:
                ok(stg == 23, f'{dev} stage {stg - 20}: no video segment (only Stage 3 has no lesson videos)'); pg.click('#practiseGrammar')
            pg.wait_for_timeout(1500)
            on = pg.evaluate("(document.querySelector('.flv.on b') || document.querySelector('.tp-room, .taproom') || {}).textContent || ''")
            ok('Grammar' in on or stg == 22, f'{dev} stage {stg - 20}: practice opens on the Grammar level ({on[:20]!r})')
            pg.context.close()
        ok(not errs, f'{dev}: no page errors {errs[:1]}')
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); raise SystemExit(1 if fails else 0)
