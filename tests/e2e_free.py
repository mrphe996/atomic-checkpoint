"""The free account keeps what the terms promise ("A free account opens Unit 3 of each course"): the sign-up ends without a plan and without a payment page,
Unit 3 opens in all three subjects of the stage, every other unit stays closed, and a family with one subject can try Unit 3 of the others (FREE-PROMISE-01, 28 Dec 2026).
Every step of the sign-up starts at its top with the focus on its heading, and the free account is the first thing on the last one (STEP-TOP-01).
python3 tests/e2e_free.py  (needs `node tools/dev-server.mjs`)"""
import sys, os, re, datetime
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from family_help import account, permissions, child_yes
B = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; Y = datetime.date.today().year
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def go(pg, r): pg.evaluate(f"location.hash = '{r}'"); pg.wait_for_timeout(700)
def signup(pg, email, stage):
    pg.goto(B + '?reset=1#signup'); account(pg, 'Trần Thị Mai', email, 'parent'); pg.fill('#suChild', 'An'); pg.select_option('#suYear', str(Y - 9)); pg.select_option('#suGrade', index=4); pg.click('#suNext2')
    pg.click(f'.su-stage[data-stage="{stage}"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip,#suTerms')
    if pg.query_selector('#plSkip'): pg.click('#plSkip')
    permissions(pg)
def closed(pg, r): go(pg, r); return pg.query_selector('.lockcard') is not None
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1180, 'height': 900}, reduced_motion='reduce'); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    signup(pg, 'free@example.com', 4); ok(pg.locator('#suFree').is_visible() and 'No payment' in pg.inner_text('#suFreeBox'), 'F1 The last step of the sign-up offers a free account')
    pg.click('#suFree'); pg.wait_for_function("Core.S.me && location.hash === '#home'", timeout=20000); child_yes(pg); pg.wait_for_selector('#freeBanner')
    ok(pg.evaluate("Core.myCourses().length === 0 && Core.freeMode() && Core.STAGE === 4 && Core.UNO === 3"), 'F2 It ends on the dashboard of the chosen stage at Unit 3, with nothing bought and no payment page')
    ok(not closed(pg, 'v-3-1') and pg.query_selector('.player') is not None, 'F3 Science 4: lesson 3.1 opens')
    shut = [closed(pg, r) for r in ('ex-3-2', 'v-3-2', 'ex-3-1')]; ok(shut == [True, True, False] and pg.query_selector('.qcard') is not None, 'F18 Signing up closes nothing: the practice of 3.1, open to a visitor, stays open before its film; 3.2 waits for 3.1')
    pg.goto(B + '#home'); pg.reload(); pg.wait_for_selector('#freeBanner'); go(pg, 'tests'); pg.wait_for_selector('#testsTable .trow [data-unit]'); T = pg.inner_text('#testsTable'); n = pg.locator('#testsTable .trow [data-unit]').count()
    ok(n > 3 and T.count('With a plan') == n and 'Preview' not in T and 'open with a plan' in pg.inner_text('body'), f'F19 The list of Unit Tests says at every test that a plan opens it, and offers no preview ({n})')
    for k, name in ((14, 'Mathematics'), (24, 'English')):
        go(pg, 'home'); pg.click(f'#freeBanner [data-try="{k}"]'); pg.wait_for_function(f"Core.STAGE === {k} && location.hash === '#u-3'", timeout=20000); pg.wait_for_timeout(600)
        ok(not closed(pg, 'v-3-1') and pg.query_selector('.player') is not None and pg.evaluate("Core.freeMode() && Core.C.sections.every(s => !s.prac.length) && Core.C.sections[0].req.length > 0"), f'F4 {name} 4: Unit 3 opens on the free plan, with the core questions')
        shut = [closed(pg, r) for r in ('v-1-2', 'ex-1-2', 'v-1-1')] + [pg.query_selector('.player') is None, closed(pg, 'ex-1-1'), pg.query_selector('.qcard') is None]
        ok(shut == [True, True, False, False, False, False] and pg.evaluate(f"Core.STAGE === {k}"), f'F5 {name} 4: lesson 1.1, open to a visitor, stays open with its practice; the rest of Unit 1 needs a plan {shut}')
        pg.goto('about:blank'); pg.goto(B + '#stage-%d' % k); pg.wait_for_function(f"window.Core && Core.S.me && Core.STAGE === {k}", timeout=20000); pg.wait_for_selector('.isle-tag', state='attached'); tags = pg.eval_on_selector_all('.isle-tag', 'l => l.map(t => t.textContent)'); free3 = pg.evaluate("Core.INDEX.units.find(u => u.n === 3).sections.length")
        ok(tags.count('Free') == free3 + 1, f'F23 {name} 4: on the map the label Free stands at lesson 1.1 and at the {free3} lessons of Unit 3 {tags[:8]}'); pg.goto('about:blank'); pg.goto(B + '#home'); pg.wait_for_selector('#freeBanner')
    go(pg, 'u-3'); pg.wait_for_timeout(900); go(pg, 'sp-3-1'); pg.wait_for_function("document.querySelectorAll('#spChat .spb.a:not(.wait)').length === 1"); say = lambda t: (pg.fill('#spInput', t), pg.click('#spSend'), pg.wait_for_timeout(700)); say('xx yy zz kk qq'); w = pg.inner_text('.spwords .spw'); say(f'I can see {w} here'); C = pg.eval_on_selector_all('#spChat .spb.a:not(.wait)', 'l => l.map(b => b.textContent)')
    ok(len(C) == 3 and 'Tutor' not in ''.join(C) and all('Practice partner' in x for x in C) and not re.search('Nice|Great|Well done|Good', C[1]) and f'You used the word “{w}”' in C[2], f'F20 The scripted partner is not called Tutor and praises only what it can check {C[1:]}')
    go(pg, 'stage-15'); ok(pg.query_selector('#tryUnit3') is None, 'F6 Another stage has no free button: one learner studies one stage')
    pg.goto(B + '#home'); pg.wait_for_function("window.Core && Core.S.me", timeout=20000); pg.wait_for_timeout(1500); ok(pg.evaluate("Core.STAGE % 10 === 4 && Core.freeMode()"), 'F7 After a reload the free account is still in its stage')
    # a family with one subject
    ctx = b.new_context(viewport={'width': 1180, 'height': 900}, reduced_motion='reduce'); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
    signup(pg, 'one@example.com', 7); pg.click('.su-plan[data-plan="7"]'); pg.click('#suBtn'); pg.wait_for_function("Core.S.me && location.hash === '#home'", timeout=20000); child_yes(pg); pg.wait_for_timeout(900)
    ok(pg.evaluate("Core.myCourses().join() === '7' && !Core.freeMode()"), 'F8 A family buys Science 7'); go(pg, 'stage-17'); pg.wait_for_selector('#addCourse')
    ok(pg.query_selector('#addCourse a[href="#checkout-17"]') is not None and pg.query_selector('#tryUnit3') is not None, 'F9 Mathematics 7 can be added, or tried: "Open Unit 3 free"')
    pg.click('#tryUnit3'); pg.wait_for_function("Core.STAGE === 17 && location.hash === '#u-3'", timeout=20000); ok(not closed(pg, 'v-3-2') or 'Finish section 3.1 first' in pg.inner_text('.lockcard'), 'F10 Unit 3 of Mathematics 7 is open to try, in the order of the lessons'); ok(closed(pg, 'v-2-1'), 'F11 Unit 2 of Mathematics 7 stays closed')
    go(pg, 'stage-7'); pg.wait_for_timeout(1200); ok(pg.evaluate("Core.STAGE === 7 && !Core.freeMode()") and not closed(pg, 'v-2-1'), 'F12 Back in Science 7 every unit is open')
    # with buying on (as on the live site) the server wants an open course for Challenge practice: the page says so before the first question
    ctx = b.new_context(viewport={'width': 1180, 'height': 900}, reduced_motion='reduce'); ctx.route('**/config.js*', lambda r: r.fulfill(content_type='text/javascript', body=r.fetch().text().replace('"billing": "off"', '"billing": "on"'))); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
    signup(pg, 'free2@example.com', 7); pg.click('#suFree'); pg.wait_for_function("Core.S.me && location.hash === '#home'", timeout=20000); child_yes(pg); pg.wait_for_selector('#freeBanner'); go(pg, 'chp-junior-02'); pg.wait_for_selector('#guestWall')
    ok(pg.evaluate("!Core.BILLING_OFF") and 'opens with a plan' in pg.inner_text('#guestWall') and pg.query_selector('#guestWall a[href="#plans"]') is not None and pg.query_selector('#chPracGo') is None, 'F12b Challenge practice says that it needs a plan, and shows the plans')
    go(pg, 'chx-junior-02'); pg.wait_for_timeout(800); ok(pg.query_selector('#guestWall') is None, 'F12c The timed Challenge papers stay open to a free account')
    # each step on a phone, forward and back: the page at its top, the focus on the heading, the free box in view, no tick before a choice
    AT = "() => { const h = document.querySelector('.signup h1'), r = h.getBoundingClientRect(); return scrollY === 0 && document.activeElement === h && r.top >= 0 && r.bottom <= innerHeight; }"
    BOX = "() => { const r = document.querySelector('#suFreeBox').getBoundingClientRect(), p = document.querySelector('.su-plans').getBoundingClientRect(); return r.top >= 0 && r.bottom <= innerHeight && r.bottom <= p.top; }"
    TICKS = "() => [...document.querySelectorAll('.su-plan .su-tick')].filter(t => [t, ...t.querySelectorAll('*')].some(e => !e.children.length && getComputedStyle(e).visibility !== 'hidden' && (e !== t || t.textContent.trim()))).length"
    for w, h in ((390, 664), (1280, 800)):
        ctx = b.new_context(viewport={'width': w, 'height': h}, reduced_motion='reduce'); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); low = []
        def step(sel, name): pg.wait_for_selector(sel); pg.wait_for_timeout(250); low.append(name) if not pg.evaluate(AT) else None
        pg.goto(B + '?reset=1#signup'); account(pg, 'Trần Thị Mai', f'top{w}@example.com', 'parent'); step('#suYear', 'the child'); pg.fill('#suChild', 'An'); pg.select_option('#suYear', str(Y - 9)); pg.select_option('#suGrade', index=4); pg.click('#suNext2')
        step('.su-stage', 'the stage'); pg.click('.su-stage[data-stage="4"]'); pg.click('#suNext3'); step('#plSkip', 'the quiz'); pg.click('#plSkip'); step('#suTerms', 'the permissions'); permissions(pg); step('#suFreeBox', 'the plan')
        ok(pg.evaluate(BOX), f'F14 {w} px: the free account is the first thing on the last step'); ok(pg.evaluate(TICKS) == 0, f'F15 {w} px: no tick on a subject before it is chosen'); pg.click('.su-plan[data-plan="4"]'); ok(pg.evaluate(TICKS) == 1, f'F15 {w} px: one tick after one choice')
        pg.click('.form .btnrow .ghost'); step('#suTerms', 'back to the permissions'); pg.click('.btnrow .ghost'); step('.su-stage', 'back to the stage'); pg.click('.btnrow .ghost'); step('#suYear', 'back to the child')
        ok(not low, f'F16 {w} px: every step starts at its top with the focus on its heading, forward and back {low}'); ctx.close()
    # the same way in Vietnamese: a sentence of the sign-up or of the first page that has no row in tools/i18n stays English (LANG-LEFT-01). What a lesson teaches stays English on purpose
    ENG = r"""() => { const out = [], w = document.createTreeWalker(document.querySelector('#main'), NodeFilter.SHOW_TEXT); while (w.nextNode()) { const n = w.currentNode, p = n.parentElement; if (!p.getClientRects().length || p.closest('[data-notr],option,.dknow,#gapCard,.dcont-txt p,.isle-map')) continue; if (/(?<!\p{L})(you|your|the|please|choose|with|every|for|are|is|to)(?!\p{L})/iu.test(n.nodeValue)) out.push(n.nodeValue.trim().slice(0, 60)); } return out; }"""
    ctx = b.new_context(viewport={'width': 1180, 'height': 900}, reduced_motion='reduce'); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); left = []
    def eng(): pg.wait_for_timeout(400); left.extend(x for x in pg.evaluate(ENG) if x not in left)
    pg.goto(B + '?reset=1#signup'); pg.evaluate("localStorage.setItem('camday.lang', 'vi')"); pg.reload(); pg.wait_for_selector('#whoParent'); eng(); account(pg, 'Trần Thị Mai', 'vi@example.com', 'parent'); pg.click('#suNext2'); eng()
    pg.fill('#suChild', 'An'); pg.select_option('#suYear', str(Y - 9)); pg.select_option('#suGrade', index=4); pg.click('#suNext2'); pg.wait_for_selector('.su-stage'); eng(); pg.click('.su-stage[data-stage="4"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); eng(); pg.click('#plSkip'); permissions(pg); eng(); pg.click('.su-plan[data-plan="4"]'); eng()
    pg.click('#suFree'); pg.wait_for_function("Core.S.me && location.hash === '#home'", timeout=20000); child_yes(pg); pg.wait_for_selector('#freeBanner'); eng(); ok(not left, f'F17 In Vietnamese no English sentence is left from the sign-up to the first page {left[:6]}'); days = pg.eval_on_selector_all('#weekStrip small', 'l => l.map(x => x.textContent)'); ok(days == ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'], f'F17b The days of the week are Vietnamese {days}')
    pg.set_viewport_size({'width': 390, 'height': 664}); pg.click('.menu-btn'); ok(pg.locator('.mainnav .navlang select').is_visible(), 'F17c The phone menu of an account has the languages'); pg.set_viewport_size({'width': 1180, 'height': 900}); pg.evaluate("document.body.classList.remove('menu-open')")
    left = []; go(pg, 'home'); pg.click('#freeBanner [data-try="24"]'); pg.wait_for_function("Core.STAGE === 24 && location.hash === '#u-3'", timeout=20000)
    for r in ('tests', 'test', 'eou', 'cert', 'sp-3-1', 'ex-3-2', 'stage-24'): go(pg, r); pg.wait_for_timeout(700); eng()
    names = pg.evaluate("[Islands.world(24).title, ...Core.INDEX.units.flatMap(u => [u.t, ...u.sections.map(x => x.t)])]"); left = [x for x in left if not any(n in x or n[:20] in x for n in names)]   # names of units, lessons and worlds stay English
    ok(not left, f'F21 Nor on the Unit Tests, the End of Unit Test, the certificate, the speaking room, a lock and the map {left[:6]}')
    pg.wait_for_selector('#isleMap svg'); M = pg.inner_text('#isleMap'); ok('Chạm để nghe' in M and 'Unit 3 · Bài kiểm tra Unit' in M and 'Tap to listen' not in M and 'expedition' not in M.replace('“', ''), 'F22 The words of the map are Vietnamese; the names of units and lessons stay English')
    ok(not errs, 'F13 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
