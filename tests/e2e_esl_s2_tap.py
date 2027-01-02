"""ESL Stage 2 (course 22, Global English 2): the same tap room as Stage 1, plus spelling by tapping letters."""
import os
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    pg = b.new_page(viewport={'width': 1024, 'height': 720}); errs = []
    pg.add_init_script("""window.__heard = ''; window.SpeechRecognition = class { start() { setTimeout(() => { if (window.__heard) this.onresult && this.onresult({ results: [[{ transcript: window.__heard }]] }); this.onend && this.onend(); }, 250); } stop() {} };""")
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'s2@example.com',password:'password123',name:'Kit Kid',birthYear:2019,grade:'Year 2',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.switchStage(22); })()""")
    pg.wait_for_timeout(3000)
    ok(pg.evaluate('Core.TAP && Core.STAGE === 22'), 'T0 Stage 2 uses the tap room')
    titles = pg.evaluate("Core.C.course.units.map(u => u.t)")
    ok(titles == ['A day at school', 'Good neighbours', 'Ready, steady, go!', 'The big sky', "Let's measure", 'All about bugs', 'The world around us', 'Home, sweet home', "Let's explore the city!"], f'T1 Units follow Global English 2 ({titles})')
    pg.evaluate("(async()=>{ await Core.loadUnit && Core.loadUnit(3); location.hash='ex-3-5'; })()"); pg.wait_for_timeout(3000)
    req = pg.evaluate("Core.sec('3.5').req.map(q => ({part: q.tap.part, ok: (q.options||[]).findIndex(o => o.ok), audio: q.audio || '', show: q.tap.show || ''}))")
    ok({'listen', 'read', 'spell', 'speak'} <= {r['part'] for r in req} and all(r['audio'].startswith('cup:ge2/') for r in req if r['part'] == 'listen'), f'T2 Lesson 3.5 has listen (ge2 audio), read, spell and say ({len(req)})')
    pg.click('.tp-play'); pg.wait_for_timeout(500)
    for i, r in enumerate(req):
        if r['part'] == 'speak':
            pg.evaluate(f"window.__heard = {r['show']!r}"); pg.click('.tp-mic')
        elif r['part'] == 'spell':
            for c in r['show'].lower().replace(' ', ''):
                pg.click(f'.tile[data-c="{c}"]:not(.used)'); pg.wait_for_timeout(120)
        else:
            pg.click(f'.opt[data-i="{r["ok"]}"]')
        pg.wait_for_function(f"document.querySelectorAll('.tp-room .qn.done').length > {i} || !!document.querySelector('.tp-end')", timeout=20000)
    ok(pg.wait_for_selector('.tp-end', timeout=20000) is not None, 'T3 The whole round (with spelling) can be finished')
    has = pg.evaluate("(async()=>{ const ids=[]; for (const n of [1,3,6,9]) { const d = await (await fetch('content/stage22-unit0'+n+'.json')).json(); ids.push(...d.sections.map(s => s.id)); } return ids; })()")
    ok(all(x in has for x in ('1.0', '3.7', '6.7', '9.7')), 'T5 Starter (1.0) and Check your progress 1-3 (3.7, 6.7, 9.7) are lessons')
    ok(pg.evaluate("Core.sec('3.5').req.concat(Core.sec('3.5').prac).some(q => q.tap && q.tap.scene && q.tap.scene.length)"), 'T6 Listening items carry a scene from the drawing library')
    # left while the end of a round is still sounding: nobody praises on the next page, and the room calls no other page (END-LEFT-01)
    pg.evaluate("(() => { window.__late = []; const P = HTMLMediaElement.prototype, p = P.play; P.play = function () { if (location.hash !== '#ex-3-5') __late.push(this.src.split('/').pop()); return p.apply(this, arguments); }; })()")
    # the journey moment, as in Stage 1: a lesson with its video and practice done opens the map by itself; Wally hops there and pins the stars
    pg.evaluate("(async()=>{ await Core.switchUnit(1); location.hash='v-1-1'; })()"); pg.wait_for_timeout(2500); pg.evaluate("location.hash='home'"); pg.wait_for_timeout(1200)
    pg.evaluate("""(()=>{ const st=Core.cur(); localStorage.setItem('camday.isleStory.22.'+st.id,'1'); const hk='camday.isleHop.22.'+st.id, H=JSON.parse(localStorage.getItem(hk)); H.l['1.2']=0; localStorage.setItem(hk, JSON.stringify(H)); const s=Core.sec('1.2'); Core.vstate(st,'1.2').completed=true; s.stops=[]; s.req.forEach(q=>{ st.items[q.id]={done:true,ok:true,tries:1,score:1}; }); Core.persist(); location.hash='u-1'; })()""")
    pg.wait_for_timeout(1500); h = pg.evaluate('location.hash'); pg.wait_for_timeout(3500)
    ok(h == '#stage-22' and pg.query_selector('.hopper') is not None and pg.query_selector('#isle-1-2 .starpop') is not None, f'T7 A finished lesson opens the map by itself: Wally hops to it and pins its stars ({h})')
    late = pg.evaluate("__late.filter(x => /super|well-done/.test(x))"); ok(not late, f'T7d A round that was left at its end says nothing on the next page {late}')
    ok(pg.evaluate("document.querySelectorAll('.isle-map text').length > 100 && !document.querySelector('.isle-map text > :not(tspan)')"), 'T7b the signs beside the islands are drawn: nothing but words stands in a text of the map (ISLE-SIGN-01)')
    ok(pg.evaluate("[...document.querySelectorAll('.isle-peek .isle-name')].every(t => { const b = t.getBBox(); return b.x > -94 && b.x + b.width < 69; })"), 'T7c the name of every island stays clear of its (i) button (ISLE-NAME-01)')
    # the same for a list of sentences that is read aloud, and for "Try again." after a wrong letter
    pg.evaluate("location.hash='gr-1-1'"); pg.wait_for_selector('.excard .stopbar .btn'); pg.evaluate("__late.length = 0"); pg.click('.excard .stopbar .btn'); pg.wait_for_function('__late.length === 1'); pg.wait_for_timeout(300); pg.evaluate("location.hash='home'"); pg.wait_for_timeout(3500)
    late = pg.evaluate('__late.splice(0)'); ok(len(late) == 1, f'T8 "Listen" says no further sentence on the next page {late}')
    pg.evaluate("location.hash='gr-1-1'"); pg.wait_for_selector('.excard .stopbar .btn'); pg.evaluate("__late.length = 0"); pg.click('.excard .stopbar .btn'); pg.wait_for_timeout(250); pg.click('.excard .stopbar .btn'); pg.wait_for_timeout(900)
    late = pg.evaluate('__late.splice(0)'); ok(late[:2] == [late[0]] * 2 and len(late) < 4, f'T8b Pressed twice it begins once more, and only one voice goes on {late}')
    pg.evaluate("location.hash='home'"); pg.wait_for_timeout(600); pg.evaluate("""(async () => { const d = await (await fetch('content/stage22-unit03.json')).json(), q = d.sections.flatMap(s => [...s.req, ...s.prac]).find(q => q.tap && q.tap.part === 'spell'), h = document.createElement('div'); h.className = 'tp-room'; document.body.append(h); window.T8 = CamTap.run(h, [q], { rec: () => (window.R8 = window.R8 || { tries: 0 }), seen: () => ({}), save() { }, back() { } }); h.querySelector('.tp-play').click(); window.Q8 = q.tap.show.toLowerCase(); })()""")
    pg.wait_for_selector('.tile:not([disabled])'); pg.wait_for_timeout(300); pg.evaluate("__late.length = 0; [...document.querySelectorAll('.tile:not([disabled])')].find(b => b.dataset.c !== Q8[0]).click(); setTimeout(() => T8.stop(), 60)"); pg.wait_for_timeout(2500)
    late = pg.evaluate("__late.filter(x => /try-again/.test(x))"); ok(not late, f'T8c Left just after a wrong letter: no "Try again." on the next page {late}')
    ok(not errs, f'T4 No page errors {errs[:2]}')
    b.close()
print(f"{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed")
raise SystemExit(any(l.startswith('FAIL') for l in LOG))
