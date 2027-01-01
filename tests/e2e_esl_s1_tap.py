"""ESL Stage 1 (course 21): Practice is one listen-and-tap room (book audio, read, say) and the Unit Test is tap-only."""
import os
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--autoplay-policy=no-user-gesture-required'])
    pg = b.new_page(viewport={'width': 1024, 'height': 720}); errs = []
    # a stand-in speech recogniser: it "hears" whatever the test puts in window.__heard
    pg.add_init_script("""window.__heard = ''; window.SpeechRecognition = class { start() { setTimeout(() => { if (window.__heard) this.onresult && this.onresult({ results: [[{ transcript: window.__heard }]] }); this.onend && this.onend(); }, 250); } stop() {} };""")
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'s1@example.com',password:'password123',name:'Kit Kid',birthYear:2020,grade:'Year 1',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.switchStage(21); })()""")
    pg.wait_for_timeout(3000)
    pg.evaluate("location.hash='profile'"); pg.wait_for_timeout(1200); pg.click('#simAll'); pg.wait_for_timeout(800)
    pg.evaluate("location.hash='v-1-1'"); pg.wait_for_timeout(1500)
    pg.evaluate("location.hash='home'"); pg.wait_for_timeout(1500)
    home_ws = pg.query_selector_all('a[href^="#ws-"]')
    pg.evaluate("location.hash='v-1-1'"); pg.wait_for_timeout(1500)
    ok(not home_ws and not pg.query_selector_all('a[href^="#ws-"]'), 'S0b No Worksheet links in Stage 1 (dashboard, lesson page)')
    ok(pg.query_selector('#wordPractice') is None, 'S0 The Watch page has no write-the-word practice (Stage 1 practices by tapping)')
    pg.evaluate("(async()=>{ if (Core.STAGE !== 21) await Core.switchStage(21); Core.sec('1.0').req.forEach(q => delete Core.cur().items[q.id]); Core.cur().drill = { ['bank:' + Core.sec('1.0').req[0].id]: { tries: 1, done: true, ok: true, score: 1 } }; location.hash='ex-1-0'; })()")   # its first question was right in the Question Bank before; pg.wait_for_timeout(2500)
    ok(pg.query_selector('.tp-room .tp-play') is not None and pg.query_selector('.froom') is None, 'S1 Practice opens the listen-and-tap room')
    req = pg.evaluate("Core.sec('1.0').req.map(q => ({part: q.tap.part, ok: (q.options||[]).findIndex(o => o.ok), audio: q.audio || '', show: q.tap.show || ''}))")
    ok({r['part'] for r in req} == {'listen', 'read', 'gram', 'speak'} and all(r['audio'].startswith('cup:ge1/') for r in req if r['part'] == 'listen'), f'S2 The round has listen (book audio), read, grammar and say items ({len(req)})')
    ok(pg.query_selector('.tp-tools .tp-x') is not None and pg.query_selector('.tp-tools .tp-music') is not None and pg.is_hidden('.tp-hint'), 'S8a The room has X and music buttons; no hint before the start')
    pg.click('.tp-music'); pg.wait_for_timeout(300)
    ok(pg.get_attribute('.tp-music', 'aria-pressed') == 'true' and pg.evaluate('Islands.music.on'), 'S8b The music button turns the music on')
    pg.click('.tp-music'); pg.wait_for_timeout(200)
    pg.evaluate("(() => { const p = HTMLMediaElement.prototype.play; window.__players = new Set(); HTMLMediaElement.prototype.play = function () { __players.add(this); return p.apply(this, arguments); }; })()")
    pg.click('.tp-play'); pg.wait_for_timeout(500)
    k0 = next(i for i, r in enumerate(req) if r['part'] != 'speak')
    if k0 == 0:
        pg.click('.tp-hint'); pg.wait_for_timeout(400)
        ok(pg.query_selector(f'.opt[data-i="{req[0]["ok"]}"].hint') is not None and pg.query_selector('.tp-hand') is not None, 'S8c The hint button shows the right picture')
    said_wrong = False
    for i, r in enumerate(req):
        if r['part'] == 'speak':
            if not said_wrong:
                said_wrong = True; pg.evaluate("window.__heard = 'banana'"); pg.click('.tp-mic'); pg.wait_for_selector('.tp-words span.miss', timeout=9000)
                ok(pg.is_hidden('.tp-star') and pg.query_selector('.tp-words span.ok') is None, 'S10 Reading aloud: a wrong reading turns the words red and does not move on')
                pg.wait_for_timeout(4000)
            pg.evaluate(f"window.__heard = {r['show']!r}"); pg.click('.tp-mic')
        else:
            pg.click(f'.opt[data-i="{r["ok"]}"]')
        pg.wait_for_function(f"document.querySelectorAll('.tp-room .qn.done').length > {i} || !!document.querySelector('.tp-end')", timeout=20000)
        pg.wait_for_timeout(300)
    left = pg.evaluate("Core.reqLeft(Core.cur(), Core.sec('1.0')).length")
    ok(left == 0 and pg.query_selector('.tp-end') is not None, f'S3 Every answer is saved and the round ends with stars ({left} left)')
    ok(pg.evaluate('__players.size') == 1, f"S3b The guide and every recording use one player: an iPhone lets it go on by itself after the first tap (IOS-VOICE-01) ({pg.evaluate('__players.size')})")
    if k0 == 0:
        r0 = pg.evaluate("(r => [r.score, TestRules.xpOfState({ items: { q: r } })])(Core.cur().items[Core.sec('1.0').req[0].id])")
        ok(r0 == [0.5, 12], f'S8d A hinted answer earns a pale star (score 0.5), and keeps the 12 points it had from the Question Bank (POINTS-FALL-01) {r0}')
    pg.click('.tp-home'); pg.wait_for_timeout(1200)
    ok(pg.query_selector('.tp-room') is None and pg.evaluate('location.hash') == '#u-1', 'S4 The home button leaves the room')
    pg.evaluate("location.hash='ex-1-1'"); pg.wait_for_timeout(2000); pg.click('.tp-x'); pg.wait_for_timeout(1200)
    ok(pg.query_selector('.tp-room') is None and pg.evaluate('location.hash') == '#u-1', 'S8e The X button leaves the lesson')
    # the journey moment: a lesson with its video and practice done opens the map by itself; Puddle hops there and pins the stars
    pg.evaluate("location.hash='home'"); pg.wait_for_timeout(1200)
    pg.evaluate("""(()=>{ const st=Core.cur(); localStorage.setItem('camday.isleStory.21.'+st.id,'1'); const hk='camday.isleHop.21.'+st.id, H=JSON.parse(localStorage.getItem(hk)); H.l['1.2']=0; localStorage.setItem(hk, JSON.stringify(H)); const s=Core.sec('1.2'); Core.vstate(st,'1.2').completed=true; s.stops=[]; s.req.forEach(q=>{ st.items[q.id]={done:true,ok:true,tries:1,score:1}; }); Core.persist(); location.hash='u-1'; })()""")
    pg.wait_for_timeout(1500); h = pg.evaluate('location.hash'); pg.wait_for_timeout(3500)
    ok(h == '#stage-21' and pg.query_selector('.hopper') is not None and pg.query_selector('#isle-1-2 .starpop') is not None, f'S9 A finished lesson opens the map by itself: the guide hops to it and pins its stars ({h})')
    pg.evaluate("location.hash='u-1'"); pg.wait_for_timeout(1500)
    ok(pg.evaluate('location.hash') == '#u-1', 'S9b It shows once: the unit page opens normally afterwards')
    t = pg.evaluate("""(async()=>{ const c = await fetch('content/stage21-unit01.json').then(r => r.json()); return [c.sections.length, JSON.stringify(c.tests || {}).includes('"ok":true')]; })()""")
    ok(t[0] == 7 and not t[1], f'S5 Unit 1 follows the book (Starter + 1.1–1.6) and the Unit Test answers stay off the page')
    # Unit Test: the Stage 1 question card (pictures, the guide's voice, one tap, next question by itself)
    pg.evaluate("location.hash='test'"); pg.wait_for_timeout(1500)
    for sel in ['#startTest']:
        b0 = pg.query_selector(sel)
        if b0: b0.click(); break
    pg.wait_for_timeout(2000)
    n = pg.evaluate("Core.C.tests.A.length"); pics = words = 0
    for k in range(n):
        pg.wait_for_selector('.tp-test .opt', timeout=8000)
        if k in (0, 6, 12, 14): pg.screenshot(path=f'/tmp/pp/kt{k}.png', full_page=False)
        pics += len(pg.query_selector_all('.tp-test .opt svg')) > 0; words += len(pg.query_selector_all('.tp-test .opt.word')) > 0
        pg.query_selector_all('.tp-test .opt')[0].click(); pg.wait_for_timeout(1300)
    ok(pics >= 8 and words >= 2, f'S7 Unit Test: picture cards on {pics} questions, word buttons on {words}, every question tap-only')
    ok(not errs, 'S6 No page errors' + (': ' + errs[0] if errs else ''))
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed')
raise SystemExit(any(l.startswith('FAIL') for l in LOG))
