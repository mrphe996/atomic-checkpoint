"""Rebuilt ESL lessons (Stage 6 Unit 1): listening questions hide their words until the learner has tried; the writing task takes the learner's own text."""
import os
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    for name, vp in (('desktop', {'width': 1280, 'height': 900}), ('phone', {'width': 390, 'height': 800})):
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_context(viewport=vp, reduced_motion='reduce').new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
        pg.evaluate("""(async()=>{ await Backend.signUp({email:'esl6@example.com',password:'password123',name:'Eli English',birthYear:2014,grade:'Year 5',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.switchStage(26); await Core.switchUnit(1); location.hash='v-1-1'; })()""")
        pg.wait_for_timeout(3000)
        txt = pg.inner_text('#main')
        ok('New words' in txt and 'The Connections game' in txt and 'Listening' in txt, f'R0 {name}: with no video yet, the lesson opens as a reading lesson (words, grammar, text, listening note)')
        pg.evaluate("location.hash='profile'"); pg.wait_for_timeout(1500); pg.click('#simAll'); pg.wait_for_timeout(800)
        pg.evaluate("location.hash='ex-1-1'"); pg.wait_for_timeout(1800)
        pg.get_by_text('Easy', exact=True).first.click(); pg.wait_for_timeout(400)
        i = pg.evaluate("Core.sec('1.1').req.findIndex(q => q.listen)"); pg.get_by_text(f'Q{i + 1}', exact=True).first.click(); pg.wait_for_timeout(500)
        s = pg.evaluate("(() => { const s = Core.sec('1.1'); return [s.title, s.req.filter(q => q.listen).length, s.prac[0].type, Core.C.sections.length]; })()")
        ok(s[0] == 'What connects us?' and s[1] >= 3 and s[2] == 'para' and s[3] == 6, f'R1 {name}: lesson 1.1 has listening in Core and opens Practice with the writing task {s}')
        lis = pg.query_selector('.qcard .audiobar .listen'); words = pg.query_selector('.qcard .listenwords')
        ok(lis is not None and words is not None and not words.is_visible(), f'R2 {name}: a listening question shows Listen and keeps the words hidden')
        pg.click('.qcard .audiobar >> text=Show the words'); pg.wait_for_timeout(200)
        ok(pg.query_selector('.qcard .listenwords').is_visible(), f'R3 {name}: after the question is answered, the learner can read the words')
        pg.get_by_text('Medium', exact=True).first.click(); pg.wait_for_timeout(400)
        j = pg.evaluate("Core.sec('1.1').prac.findIndex(q => q.listen)"); pg.get_by_text(f'Q{j + 1}', exact=True).first.click(); pg.wait_for_timeout(500)
        pg.click('.qcard .audiobar >> text=Show the words'); pg.wait_for_timeout(200)
        ok(not pg.query_selector('.qcard .listenwords').is_visible() and 'Answer first' in pg.inner_text('.qcard .audiobar'), f'R3b {name}: before a first try the words stay hidden')
        pg.get_by_text('Q1', exact=True).first.click(); pg.wait_for_timeout(500)
        ok(pg.query_selector('.qcard textarea.para') is not None, f'R3c {name}: the first Practice task is the learner\'s own writing')
        ok(pg.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 2"), f'R4 {name}: no sideways scrolling')
        for u in range(2, 10):
            r = pg.evaluate(f"""(async()=>{{ await Core.switchUnit({u}); const S = Core.C.sections; return [S.length, S.filter(s => s.req.some(q => q.listen)).length, S.filter(s => s.prac.some(q => q.type === 'para')).length]; }})()""")
            ok(r[0] == 6 and r[1] >= 2 and r[2] >= 4, f'R6 {name}: Stage 6 Unit {u} has 6 lessons, listening and writing {r}')
        ok(not errs, f'R5 {name}: no page errors {errs[:1]}')
        b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed')
