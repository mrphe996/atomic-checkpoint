"""The topic a guest is invited to try really opens, in every course, and nothing else does.
Codex, 24 Dec 2026: in ESL 2 the page offers lesson 1.1, which asked for lesson 1.0 first, and 1.0 is closed to guests (GUEST-FIRST-01).
A learner with an account still has to finish the lesson before it.   Start the preview first, then: python3 tests/e2e_guest_topic.py"""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
STAGES = [7, 8, 9] + list(range(1, 7)) + list(range(11, 20)) + list(range(21, 30))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore'); pg.wait_for_timeout(500); bad = []; shut = []
    pg.evaluate("Core.startGuest()")
    for g in STAGES:
        r = pg.evaluate("""async g => { await Core.switchStage(g); const n = (Core.INDEX.units.find(u => u.ready) || { n: 1 }).n; Core.setGuestSec(n + '.1'); await Core.switchUnit(n); Core.startGuest();
          const st = Core.cur(), l = Core.C.sections.map(s => [s.id, Core.secLock(st, s)]); return { sec: Core.guestSec(), own: l.find(x => x[0] === Core.guestSec()), other: l.filter(x => x[0] !== Core.guestSec() && !(x[1] || {}).paywall).map(x => x[0]) }; }""", g)
        if not r['own'] or r['own'][1]: bad.append(f"course {g} {r['sec']}: {(r['own'] or [0, 'no such lesson'])[1]}")
        if r['other']: shut.append(f"course {g}: {r['other']}")
    ok(not bad, f'the preview topic opens in all {len(STAGES)} courses {bad[:3]}'); ok(not shut, f'every other lesson asks for an account {shut[:3]}')
    pg.evaluate("async () => { await Core.switchStage(22); Core.setGuestSec('1.1'); await Core.switchUnit(1); Core.startGuest(); location.hash = '#x'; location.hash = '#v-1-1'; }"); pg.wait_for_timeout(1200)
    t = pg.inner_text('#main'); ok('is locked' not in t and 'Finish section' not in t, 'ESL 2 lesson 1.1 is on the screen for a guest: ' + ' '.join(t.split())[:90])
    # every way in leads to that topic: Start on the map, the button of the home page, Next, the unit page (Codex, 25 Dec 2026: Start on the map of ESL 2 opened the locked lesson 1.0)
    way = []
    for g in STAGES:
        r = pg.evaluate("""async g => { await Core.switchStage(g); const n = (Core.INDEX.units.find(u => u.ready) || { n: 1 }).n; Core.setGuestSec(n + '.1'); await Core.switchUnit(n); Core.startGuest(); const want = `v-${n}-1`, out = { g, want, next: Core.nextActivity(Core.cur()).route };
          const at = async (h, sel) => { location.hash = '#x'; location.hash = h; for (let i = 0; i < 40; i++) { await new Promise(f => setTimeout(f, 50)); const e = document.querySelector(sel); if (e) return e; } return null; };
          const go = async e => { if (!e) return 'no button'; e.click(); for (let i = 0; i < 40; i++) { await new Promise(f => setTimeout(f, 50)); if (/^#v-/.test(location.hash)) return location.hash.slice(1); } return location.hash; };
          out.home = await go(await at('#home', '#resumeBtn')); const m = await at('#stage-' + g, '#isleContinue, #stageUnits'); out.map = m && m.id === 'isleContinue' ? await go(m) : want; return out; }""", g)
        if len({r['want'], r['next'], r['home'], r['map']}) > 1: way.append(r)
    ok(not way, f'home, map and Next lead to the open topic in all {len(STAGES)} courses {way[:3]}')
    pg.evaluate("(async()=>{ await Backend.signUp({email:'order@example.com',password:'password123',name:'Ana',birthYear:2008,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); await Core.switchStage(22); await Core.switchUnit(1); })()"); pg.wait_for_timeout(1200)
    r = pg.evaluate("[Core.S.guest, ...['1.0', '1.1'].map(i => (Core.seqLock(Core.C, Core.cur(), Core.sec(i), Core.UNIT) || {}).reason || null), !!Core.secLock(Core.cur(), Core.sec('1.1'))]")
    ok(r == [False, None, 'Finish section 1.0 first.', True], f'with an account the order and the plan stay: 1.1 waits for 1.0 {r}')
    ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
