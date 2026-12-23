"""ESL Stages 1–2 grammar: the Grammar link opens the kids' grammar room (the grammar video, then the grammar game: a sentence
train and word balloons); Practice offers the grammar game beside Play. Phone and tablet. Needs npm run dev."""
import os
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for dev, vp in (('phone', {'width': 390, 'height': 844}), ('tablet', {'width': 1024, 'height': 768})):
        errs = []
        for stg, unit in ((21, 1), (21, 3), (22, 2)):
            pg = b.new_context(viewport=vp, has_touch=True).new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
            pg.evaluate(f"(async()=>{{ await Backend.signUp({{email:'grk{dev}{stg}{unit}@example.com',password:'password123',name:'Gia Test',birthYear:2019,grade:'Year 1',country:'VN',schoolOther:'Camday',tester:true}}); await Core.boot(Core.C); }})()")
            pg.wait_for_timeout(1500)
            pg.evaluate(f"(async()=>{{ await Core.switchStage({stg}); await Core.switchUnit({unit}); }})()"); pg.wait_for_timeout(1500)
            pg.evaluate("Core.C.sections.forEach(s => { const vs = Core.vstate(Core.cur(), s.id); vs.completed = true; s.stops.forEach(x => vs.stops[x.id] = { done: true, ok: true, tries: 1 }); }); Core.persist()")
            n, g = pg.evaluate("[Core.C.sections.length, Core.C.sections.filter(s => (s.grq || []).length >= 4).length]")
            ok(n == g, f'{dev} stage {stg - 20} unit {unit}: every lesson has a grammar round ({g}/{n})')
            sid = pg.evaluate("Core.C.sections[1].id"); r = sid.replace('.', '-')
            pg.evaluate(f"location.hash = 'u-{unit}'"); pg.wait_for_timeout(1000)
            ok(pg.evaluate(f"!!document.querySelector('.secnav a[href=\"#gr-{r}\"]')"), f'{dev} stage {stg - 20}: the left sidebar lists Grammar for {sid}')
            pg.evaluate(f"location.hash = 'gr-{r}'"); pg.wait_for_timeout(1500)
            room = pg.evaluate("!!document.querySelector('.tp-room .gstart .tp-rule')")
            v = pg.evaluate("(v => v ? (v.getAttribute('src') || '') : '')(document.querySelector('.tp-room .gstart video'))")
            ok(room, f'{dev} stage {stg - 20}: the grammar room shows the rule' + (f' and the grammar video ({v.split("/")[-1][:40]})' if v else ' (no video here yet)'))
            pg.click('.tp-play'); pg.wait_for_timeout(1800)
            kinds = pg.evaluate("Core.C.sections[1].grq.map(q => q.tap.part)"); gi = kinds.index('gram')   # since 23 Dec a round starts with new cards: a picture with sentences, a sentence to say
            ok(kinds[0] in ('look', 'speak') and pg.evaluate("(q => { const r = q.getBoundingClientRect(), n = document.querySelector('.tp-nav').getBoundingClientRect().top, last = [...q.querySelectorAll('.opt,.tp-mic')].filter(x => x.offsetParent).pop().getBoundingClientRect(); return last.bottom <= n + 1; })(document.querySelector('.tp-q'))"), f'{dev} stage {stg - 20} unit {unit}: the round starts with a new card ({kinds}) and all of it is on the screen')
            pg.locator('.tp-nav .qn').nth(gi).click(); pg.wait_for_timeout(700)
            ok(pg.evaluate("document.querySelectorAll('.gplay .opt.balloon').length >= 2 && !!document.querySelector('.gtrain .gapcar')"), f'{dev} stage {stg - 20}: the grammar game shows the sentence train and word balloons')
            k = pg.evaluate(f"Core.C.sections[1].grq[{gi}].options.findIndex(o => o.ok)")
            pg.evaluate(f"document.querySelector('.gplay .opt[data-i=\"{k}\"]').click()"); pg.wait_for_timeout(500)
            gs = pg.evaluate("!!document.querySelector('.gtrain .tp-gap.on') || !!document.querySelector('.tp-nav .qn.done')"); ok(gs, f'{dev} stage {stg - 20} unit {unit}: the right balloon fills the empty wagon and the game goes on')
            w = pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"); ok(w, f'{dev} stage {stg - 20}: no sideways scrolling in the game')
            pg.evaluate(f"location.hash = 'u-{unit}'"); pg.wait_for_timeout(800); pg.evaluate(f"location.hash = 'ex-{r}'"); pg.wait_for_timeout(1200)
            ok(pg.evaluate("!!document.querySelector('.tp-gbtn')"), f'{dev} stage {stg - 20}: Practice offers the grammar game beside Play')
            pg.click('.tp-gbtn'); pg.wait_for_timeout(1200)
            ok(pg.evaluate("!!document.querySelector('.tp-room .gstart') && document.querySelectorAll('.tp-room').length === 1"), f'{dev} stage {stg - 20}: the grammar button opens the grammar room')
            pg.context.close()
        ok(not errs, f'{dev}: no page errors {errs[:1]}')
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); raise SystemExit(1 if fails else 0)
