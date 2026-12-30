"""What a visitor is invited to try really opens, in every course, and nothing else does: lessons 1.1 and 3.1, side by side, each with its practice (GUEST-TWO-01).
And what stands around these lessons: the visitor's menu, the language, the titles of the browser tab, the first Tab, the paid papers.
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
    # both open lessons, whichever was opened first, each with its practice at once; the next lesson of the unit asks for an account
    two = pg.evaluate("""async list => { const bad = []; for (const g of list) for (const first of [1, 3]) { await Core.switchStage(g); for (const n of [first, 4 - first]) { Core.setGuestSec(first + '.1'); await Core.switchUnit(n); Core.startGuest();
      const st = Core.cur(), a = Core.sec(n + '.1'), b = Core.sec(n + '.2'); if (Core.secLock(st, a) || !Core.practiceOpen(st, a)) bad.push(`course ${g}: ${n}.1 is closed after ${first}.1`); if (b && !(Core.secLock(st, b) || {}).paywall) bad.push(`course ${g}: ${n}.2 is open`); } } return bad; }""", STAGES)
    ok(not two, f'1.1 and 3.1 are open side by side with their practice in all {len(STAGES)} courses {two[:3]}')
    HREFS = "els => els.map(e => e.getAttribute('href'))"; menu = lambda: pg.eval_on_selector_all('header .mainnav a', HREFS); VISIT = {'#checkpoint', '#pricing', '#schools', '#help'}
    pg.set_viewport_size({'width': 1280, 'height': 800}); pg.goto(BASE + '?reset=1#stage-4'); pg.wait_for_selector('#freeNow')
    ok(pg.eval_on_selector_all('#freeNow a', HREFS) == ['#v-1-1', '#v-3-1'], 'the course page of a visitor names both lessons first')
    for r in ('ex-1-1', 'ex-3-1'): pg.evaluate('r => { location.hash = r; }', r); pg.wait_for_selector('.fcard .qp', timeout=15000); ok(pg.query_selector('.lockcard') is None, f'#{r}: the practice opens at once, without the film')
    pg.goto(BASE + '?reset=1#pricing'); pg.wait_for_selector('#plan12'); before = menu(); pg.evaluate("location.hash = 'v-3-1'"); pg.wait_for_selector('.player'); after = menu()
    ok(VISIT <= set(before) and VISIT | {'#welcome', '#home'} <= set(after) and not {'#tests', '#bank'} & set(after), f"the menu stays the visitor's after a free lesson and leads back to it {after}")
    ok(pg.get_attribute('footer a:has-text("Tutor Camday")', 'href') == '#pricing', 'the footer leads a visitor from Tutor Camday to the prices, not to the log-in')
    wrong = []
    for r, t in (('schools', 'Camday – For schools'), ('help', 'Camday – Help'), ('checkpoint-6', 'Checkpoint papers, Cambridge Science Stage 6 – Camday'), ('pricing', 'Camday – Prices'), ('stage-7', 'Camday – Cambridge Stage 7 Science')):   # #pricing shows the plans and their prices also in the test phase, when its link says "Free test"
        pg.evaluate('r => { location.hash = r; }', r); pg.wait_for_timeout(700)
        if pg.title() != t: wrong.append([r, pg.title()])
    ok(not wrong, f'the title of the browser tab names the page {wrong}')
    for r in ('checkpoint-9', 'pc-9', 'pc-2'):
        pg.evaluate('r => { location.hash = r; }', r); pg.wait_for_selector('#pcList .pcc'); said = pg.eval_on_selector_all('#pcList .pcc.locked', "els => els.filter(e => /account needed|Sign up/.test(e.textContent) || e.querySelector('a.pccgo').getAttribute('href') !== '#pricing').length")
        ok(said == 0 and pg.locator('#pcList .pcc.locked').count() > 0, f'#{r}: a paid paper says that it needs a plan and leads to the prices, never "Free account needed"')
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#homeTabs'); pg.wait_for_timeout(600); pg.keyboard.press('Tab')
    ok(pg.evaluate("!!document.activeElement.closest('header, .skip') && !!(document.activeElement.compareDocumentPosition(document.querySelector('header .mainnav')) & 4)"), 'on a fresh home page the first Tab starts at the top of the page (TAB-SKIP-01)')
    size = pg.evaluate("(() => { const r = document.querySelector('.topright .langpill select').getBoundingClientRect(); return [r.width, r.height]; })()"); ok(min(size) >= 44 and pg.locator('#langPick').count() == 1, f'the language stands in the header, {size}, and once more in the footer')
    pg.set_viewport_size({'width': 390, 'height': 800}); pg.click('.menu-btn'); ok(pg.locator('.navlang select').is_visible() and not pg.locator('.topright .langpill').is_visible(), 'on a phone the language stands in the menu')
    pg.select_option('.navlang select', 'ar'); pg.wait_for_function("document.documentElement.lang === 'ar'", timeout=15000); pg.evaluate("location.hash = 'help'"); pg.wait_for_selector('a[href^="tel:"]')
    ok(all(pg.eval_on_selector_all('a[href^="tel:"], a[href^="mailto:"]', "els => els.map(e => getComputedStyle(e).direction === 'ltr' && getComputedStyle(e).unicodeBidi === 'isolate')")), 'in Arabic phone numbers and addresses keep their order (TEL-ORDER-01)'); pg.evaluate("localStorage.removeItem('camday.lang')"); pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && Core.C')
    pg.evaluate("(async()=>{ await Backend.signUp({email:'order@example.com',password:'password123',name:'Ana',birthYear:2008,grade:'Year 2',stage:2,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); await Core.switchStage(22); await Core.switchUnit(1); })()"); pg.wait_for_timeout(1200)
    r = pg.evaluate("[Core.S.guest, ...['1.0', '1.1', '1.2'].map(i => !!(Core.secLock(Core.cur(), Core.sec(i)) || {}).paywall), Core.nextActivity(Core.cur()).route]")
    ok(r == [False, False, False, False, 'v-1-0'] and pg.evaluate("Core.secLock(Core.cur(), Core.sec('1.1'))") is None, f'a free account opens the whole of Unit 1 of English 2, and 1.1 also before 1.0 is done {r}')
    ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
