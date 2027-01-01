"""What a visitor is invited to try really opens, in every course, and nothing else does: the whole of Unit 3 (GUEST-UNIT-01); lesson 1.1 stays open too, as the terms say, without an invitation.
And what stands around these lessons: the visitor's menu, the language, the titles of the browser tab, the first Tab, the paid papers.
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
    # the rule, lesson by lesson: the whole of Unit 3, and 1.1 as the terms say; a course starts at Unit 3
    bad = pg.evaluate("""async list => { const bad = []; for (const g of list) { await Core.switchStage(g); if (Core.UNO !== 3) bad.push(`course ${g} starts at Unit ${Core.UNO}`);
      for (const u of Core.INDEX.units.filter(u => u.ready)) { await Core.switchUnit(u.n); const st = Core.cur(); for (const s of Core.C.sections) { const want = u.n === 3 || s.id === '1.1'; if (!Core.secLock(st, s) !== want || want && !Core.practiceOpen(st, s)) bad.push(`course ${g} ${s.id}`); } } } return bad; }""", [g for g in STAGES if g != 7] + [7])
    ok(not bad, f'the whole of Unit 3 is open with its practice in all {len(STAGES)} courses, each course starts there, and no other unit is open {bad[:4]}')
    pg.evaluate("async () => { await Core.switchStage(22); location.hash = '#v-1-1'; }"); pg.wait_for_timeout(1200)
    t = pg.inner_text('#main'); ok('is locked' not in t and 'Finish section' not in t, 'ESL 2 lesson 1.1 is on the screen for a guest: ' + ' '.join(t.split())[:90])
    # every way in leads to lesson 3.1: Start on the map, the button of the home page, Next
    way = []
    for g in STAGES:
        r = pg.evaluate("""async g => { await Core.switchStage(g === 7 ? 8 : 7); await Core.switchStage(g); Core.setGuestSec('3.1'); const out = { g, next: Core.nextActivity(Core.cur()).route };
          const at = async (h, sel) => { location.hash = '#x'; location.hash = h; for (let i = 0; i < 40; i++) { await new Promise(f => setTimeout(f, 50)); const e = document.querySelector(sel); if (e) return e; } return null; };
          const go = async e => { if (!e) return 'no button'; e.click(); for (let i = 0; i < 40; i++) { await new Promise(f => setTimeout(f, 50)); if (/^#v-/.test(location.hash)) return location.hash.slice(1); } return location.hash; };
          out.home = await go(await at('#home', '#resumeBtn')); const m = await at('#stage-' + g, '#isleContinue, #stageNext'); out.map = await go(m); return out; }""", g)
        if {r['next'], r['home'], r['map']} != {'v-3-1'}: way.append(r)
    ok(not way, f'home, course page and Next lead to lesson 3.1 in all {len(STAGES)} courses {way[:3]}')
    # every room of Unit 3 opens: the film, the film alone, the notes, the practice, the grammar, the reading, the games, the experiment; what needs a learner says so
    rooms = pg.evaluate("""async list => { const bad = [], seen = {}, wait = ms => new Promise(f => setTimeout(f, ms));
      for (const g of list) { await Core.switchStage(g); await Core.switchUnit(3); const last = Core.C.sections.at(-1).id, all = [...new Set(['3.1', last])];
        const at = async (h, shut) => { location.hash = '#x'; location.hash = '#' + h; let e = null; for (let i = 0; i < 60 && !e; i++) { await wait(50); e = document.querySelector(shut ? '#main .lockcard' : '#main .player, #main .lvideo, #main .card, #main .fcard, .froom, .tp-room, .gm-room, #main section'); } await wait(120);
          const lock = !!document.querySelector('#main .lockcard'), err = /Something went wrong/.test(document.querySelector('#main').innerText); seen[h.split('-')[0]] = (seen[h.split('-')[0]] || 0) + 1; if (!e || lock !== !!shut || err || location.hash !== '#' + h) bad.push(`course ${g} #${h}: ${!e ? 'empty' : err ? 'error' : lock ? 'closed' : location.hash}`); };
        for (const id of all) { const s = Core.sec(id), r = id.replace('.', '-'), links = [...new Set(['v', 'ex', s.lv && 'vw'].filter(Boolean))]; for (const k of links) await at(`${k}-${r}`); }
        location.hash = '#x'; location.hash = '#u-3'; for (let i = 0; i < 60 && !document.querySelector('.secnav a[href]'); i++) await wait(50); const more = [...new Set([...document.querySelectorAll('.secnav a[href]')].map(a => a.getAttribute('href').slice(1)).filter(h => /^(gr|rd|gm)-|^xp$/.test(h)))];
        for (const h of more.filter((h, i) => h === 'xp' || more.findIndex(x => x.slice(0, 2) === h.slice(0, 2)) === i)) await at(h);
        if (g < 10 && !more.includes('xp')) bad.push(`course ${g}: no experiment`); if (Core.bookLock()) bad.push(`course ${g}: the book is closed`); if (g === 7) { await at('ws-3-1', true); await at('test', true); await at('sp-3-1', true); } }
      return [bad, seen]; }""", STAGES)
    ok(not rooms[0], f'every room of Unit 3 opens for a visitor in all {len(STAGES)} courses {rooms[1]} {rooms[0][:4]}')
    HREFS = "els => els.map(e => e.getAttribute('href'))"; menu = lambda: pg.eval_on_selector_all('header .mainnav a', HREFS); VISIT = {'#checkpoint', '#pricing', '#schools', '#help'}
    pg.set_viewport_size({'width': 1280, 'height': 800}); pg.goto(BASE + '?reset=1#stage-4'); pg.wait_for_selector('#freeNow')
    ok(pg.eval_on_selector_all('#freeNow a', HREFS) == ['#u-3'], 'the course page of a visitor names Unit 3 first')
    for r in ('ex-3-4', 'ex-3-1'): pg.evaluate('r => { location.hash = r; }', r); pg.wait_for_selector('.fcard .qp', timeout=15000); ok(pg.query_selector('.lockcard') is None, f'#{r}: the practice opens at once, without the film')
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
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('.h2-page2'); pg.wait_for_timeout(600); pg.keyboard.press('Tab')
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
