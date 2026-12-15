"""ESL Grammar: a Grammar link next to Practice in the left sidebar and a Grammar tile on the unit page; the Grammar page plays
the grammar part of the lesson video on the page (no new video for Stages 2, 4–9) with the rule, and its practice opens the
practice room on the Grammar level, with the same video above the questions. Phone and tablet. Needs npm run dev."""
import os
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for dev, vp in (('phone', {'width': 390, 'height': 844}), ('tablet', {'width': 820, 'height': 1180})):
        errs = []
        for stg in (23, 24, 25, 26, 27, 28, 29):   # Stages 1-2 use the kids grammar game (e2e_esl_grammar_kids.py); a fresh learner per stage: the practice room keeps a learner inside until Core is done
            pg = fakevideo(nostory(b.new_context(viewport=vp, has_touch=True).new_page())); pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
            pg.evaluate(f"(async()=>{{ await Backend.signUp({{email:'gr{dev}{stg}@example.com',password:'password123',name:'Gia Test',birthYear:2014,grade:'Year 6',country:'VN',schoolOther:'Camday',tester:true}}); await Core.boot(Core.C); }})()")
            pg.wait_for_timeout(1500)
            pg.evaluate(f"(async()=>{{ await Core.switchStage({stg}); await Core.switchUnit(1); }})()"); pg.wait_for_timeout(1500)
            pg.evaluate("Core.C.sections.forEach(s => { const vs = Core.vstate(Core.cur(), s.id); vs.completed = true; s.stops.forEach(x => vs.stops[x.id] = { done: true, ok: true, tries: 1 }); }); Core.persist()")
            pg.evaluate("location.hash = 'home'"); pg.wait_for_timeout(600); pg.evaluate("location.hash = 'u-1'"); pg.wait_for_timeout(1500)
            tiles = pg.evaluate("[...document.querySelectorAll('a.u4tile[href^=\"#gr-\"]')].filter(a => /Grammar/.test(a.innerText)).length"); n = pg.evaluate("Core.C.sections.length")   # the tile starts with its 'abc' icon
            ok(tiles == n, f'{dev} stage {stg - 20}: Grammar tile on {tiles}/{n} lessons')
            sid = pg.evaluate("Core.C.sections[0].id"); r = sid.replace('.', '-')
            pg.evaluate(f"location.hash = 'gr-{r}'"); pg.wait_for_timeout(1200)
            side = pg.evaluate(f"!!document.querySelector('.secnav a[href=\"#gr-{r}\"]')")
            ok(side, f'{dev} stage {stg - 20}: the left sidebar lists Grammar for {sid}')
            vid = pg.query_selector('#grammarCard video')
            ok(pg.query_selector('#grammarCard') is not None and (vid is not None or stg in (23, 24, 25)), f'{dev} stage {stg - 20}: Grammar page shows the rule' + (' and the grammar video on the page' if vid else ' (no video yet)'))
            if vid:
                info = pg.evaluate("(v => ({ src: v.getAttribute('src') || v.src, ready: v.readyState, t: v.currentTime }))(document.querySelector('#grammarCard video'))")
                ok('#t=' in info['src'], f'{dev} stage {stg - 20}: the video plays only its grammar part ({info["src"].split("#")[-1]}, loaded here: {info["ready"] > 0})')
            pg.click('#practiceGrammar'); pg.wait_for_timeout(1500)
            on = pg.evaluate("(document.querySelector('.flv.on b') || {}).textContent || ''")
            pv = pg.query_selector('#grPanel video')
            ok(('Grammar' in on and (pv is not None or stg in (23, 24, 25))), f'{dev} stage {stg - 20}: practice opens on the Grammar level with the video above the questions ({on[:12]!r}, video: {pv is not None})')
            pg.context.close()
        ok(not errs, f'{dev}: no page errors {errs[:1]}')
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); raise SystemExit(1 if fails else 0)
