"""ESL checks (course keys 22–29): course switcher, lesson videos with pause questions, practice, word games and Unit Tests."""
import os, glob
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
KEYS = sorted({int(os.path.basename(f)[5:7]) for f in glob.glob(os.path.join(os.path.dirname(__file__), '..', 'web', 'content', 'stage2[2-9]-unit01.json'))})
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); ctx = b.new_context(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce'); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'esl@example.com',password:'password123',name:'Eli English',birthYear:2016,grade:'Year 3',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.switchStage(22); await Core.switchUnit(1); location.hash='u-1'; })()""")
    pg.wait_for_timeout(3000)
    ok(all(k in pg.evaluate('Core.STAGES') for k in KEYS) and len(KEYS) >= 1, f'E1 ESL courses on the platform: keys {KEYS}')
    ok(pg.evaluate('Core.IS_ESL') and pg.evaluate('Core.stageLabel()') == 'Stage 2 English (ESL)', 'E2 Stage 2 ESL is open and named correctly')
    body = pg.evaluate('document.body.innerText')
    ok(pg.evaluate('Core.C.unit.title') in body and pg.query_selector('a[href="#gm-1-1"]') is not None, 'E3 The unit page shows the unit and its word games')
    pg.evaluate("location.hash='v-1-1'"); pg.wait_for_timeout(2000)
    src = pg.evaluate("Core.sec('1.1').lv.src").split('?')[0]   # the files live in the media bucket, not in git
    ok(pg.query_selector('.player video') is not None and src.startswith('media/mv/e2/') and src.endswith('.mp4'), f'E4 Lesson 1.1 has its own lesson video in the player ({src})')
    if os.path.exists(os.path.join(os.path.dirname(__file__), '..', 'web', src)):
        dur = pg.evaluate("new Promise(r => { const v = document.querySelector('video'); if (v.readyState >= 1) r(v.duration); else v.addEventListener('loadedmetadata', () => r(v.duration)); setTimeout(() => r(0), 4000); })")
        ok(dur > 60, f'E5 The video loads ({dur:.0f} s)')
    s = pg.evaluate("(()=>{ const s = Core.sec('1.1'); return { stops: s.stops.length, t: s.stops.map(x => x.t), dur: s.lv.dur, caps: (s.lv.captions || []).length, vocab: s.vocab.length } })()")
    ok(s['stops'] == 2 and all(0 < t < s['dur'] for t in s['t']) and s['caps'] > 10, f"E6 Two pause questions inside the video ({s['t']}) and {s['caps']} caption lines")
    pg.evaluate("location.hash='profile'"); pg.wait_for_timeout(1500); pg.click('#simAll'); pg.wait_for_timeout(800)
    pg.evaluate("location.hash='ex-1-1'"); pg.wait_for_timeout(1800)
    ok(pg.query_selector('.tp-room .tp-play') is not None and pg.query_selector('.tp-room input[type=text], .tp-room textarea') is None, 'E7 Stage 2 practice opens the tap room (no typing)')
    rd = pg.evaluate("fetch('content/stage23-unit01.json').then(r=>r.json()).then(u=>u.sections.flatMap(x=>x.req.concat(x.prac)).filter(q=>q.ctx).length)")   # Stages 1-2 listen; reading starts at Stage 3
    ok(rd >= 2, f'E8 Stage 3 reading questions show the lesson text ({rd})')
    keys = pg.evaluate("""(async()=>{ let bad = 0, n = 0; for (const k of %s) for (let i = 1; i <= 6; i++) { const u = await fetch(`content/stage${k}-unit${String(i).padStart(2,'0')}.json`).then(r=>r.ok?r.json():null); if (!u) continue; n++; if ((u.tests.A||[]).some(q => (q.options||[]).some(o => 'ok' in o) || q.accept)) bad++; } return [n, bad]; })()""" % KEYS)
    ok(keys[1] == 0 and keys[0] >= 6, f'E9 {keys[0]} ESL units load and their Unit Test answers stay on the server')
    pg.evaluate("location.hash='home'"); pg.wait_for_timeout(1500)
    ok(pg.query_selector('#stageSwitch [data-stage="22"]') is not None, 'E10 The course switcher lists ESL Stage 2')
    # Speaking room: a six-turn conversation with the tutor (scripted partner in the preview), lesson words ticked, summary saved
    pg.evaluate("(async()=>{ if (Core.STAGE !== 22) await Core.switchStage(22); location.hash='u-1'; })()"); pg.wait_for_timeout(1800)
    ok(pg.query_selector('a.u4tile[href="#sp-1-1"]') is not None, 'E12 ESL topics have a Speaking activity')
    pg.evaluate("location.hash='sp-1-1'"); pg.wait_for_selector('#spInput'); pg.wait_for_timeout(900)
    if pg.query_selector('.storyov .mclose'): pg.click('.storyov .mclose'); pg.wait_for_timeout(400)   # the island story opens on a first visit
    first = pg.inner_text('#spChat')
    for a in ['I have a book in my bag', 'The map is on the wall', 'The calendar shows the date', 'A big clock is in class', 'I read on a tablet and I see a train', 'I learned words around us']:
        pg.fill('#spInput', a); pg.click('#spSend'); pg.wait_for_timeout(600)
    pg.wait_for_selector('#spSummary')
    ok('PRACTICE PARTNER' in first.upper() and pg.eval_on_selector_all('.spw.on', 'e=>e.length') >= 5 and pg.evaluate("(Core.cur().speak['1.1']||{}).best") == 3, 'E13 The practice partner starts the talk, used words are ticked and the result is saved')
    ok(not errs, 'E11 No page errors' + (': ' + errs[0] if errs else ''))
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed')
raise SystemExit(any(l.startswith('FAIL') for l in LOG))
