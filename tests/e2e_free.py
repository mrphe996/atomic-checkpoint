"""An account that has not paid keeps what the terms promise: at the last step of the sign-up the family chooses its subjects and says "I have not paid yet and want to try more".
The course of the first subject opens at once: Units 1 and 3 with everything in them, the Unit Test too, in all three subjects of the stage; every other unit asks for a plan (FREE-PROMISE-01, owner 29 Dec 2026).
A family with one subject can try the others the same way. Every step of the sign-up starts at its top with the focus on its heading, and the last one says there that trying is free (STEP-TOP-01).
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
    signup(pg, 'free@example.com', 4); ok(pg.locator('#suFree').is_visible() and 'free first' in pg.inner_text('#suLead'), 'F1 The last step of the sign-up lets a family try before it pays')
    pg.click('#suFree'); ok('at least one subject' in pg.inner_text('.signup .err') and pg.evaluate("!Core.S.me"), 'F1b It asks for a subject first'); pg.click('.su-plan[data-plan="4"]'); ok(not pg.inner_text('.signup .err'), 'F1c The message goes once a subject is chosen')
    pg.click('#suFree'); pg.wait_for_function("Core.S.me && location.hash === '#stage-4'", timeout=20000); child_yes(pg); pg.wait_for_selector('#tryNow')
    ok(pg.evaluate("Core.myCourses().length === 0 && Core.freeMode() && Core.STAGE === 4 && Core.UNO === 1 && location.hash === '#stage-4'"), 'F2 It ends on the page of the chosen course, with nothing bought and no payment page')
    ok(pg.query_selector('#tryNow a[href="#u-1"]') is not None and pg.query_selector('#tryNow a[href="#u-3"]') is not None and pg.query_selector('#tryNow a[href="#plans"]') is not None, 'F2b There are the ways to Unit 1, to Unit 3 and to paying')
    ok(not closed(pg, 'v-3-1') and pg.query_selector('.player') is not None, 'F3 Science 4: lesson 3.1 opens')
    shut = [closed(pg, r) for r in ('ex-3-2', 'v-3-2', 'ex-3-1')]; ok(shut == [True, True, False] and pg.query_selector('.qcard') is not None, 'F18 Signing up closes nothing: the practice of 3.1, open to a visitor, stays open before its film; 3.2 waits for 3.1')
    pg.goto(B + '#home'); pg.reload(); pg.wait_for_selector('#freeBanner'); go(pg, 'tests'); pg.wait_for_selector('#testsTable .trow [data-unit]'); T = [t for t in pg.eval_on_selector_all('#testsTable .trow', "l => l.filter(r => r.querySelector('[data-unit]')).map(r => [+r.querySelector('[data-unit]').dataset.unit, r.textContent.includes('With a plan')])")]
    ok(len(T) > 3 and all(plan == (u not in (1, 3)) for u, plan in T) and 'Those of Units 1 and 3 are open' in pg.inner_text('body'), f'F19 The list of Unit Tests says which ones a plan opens: all but those of Units 1 and 3 {T}')
    # everything in a free unit: the four levels of practice, the notes, and the Unit Test from its first question to its result
    ok(pg.evaluate("(async () => { const o = []; for (const n of [1, 3]) { await Core.switchUnit(n); o.push(!Core.C.freeTaster && Core.C.sections.every(s => s.prac.length > 0)); } await Core.switchUnit(2); o.push(Core.C.freeTaster && Core.C.sections.every(s => !s.prac.length && Core.secLock(Core.cur(), s).paywall)); await Core.switchUnit(1); return o.join(); })()") == 'true,true,true', 'F24 Units 1 and 3 have all their practice; Unit 2 is closed')
    go(pg, 'test'); ok('is locked' in pg.inner_text('.lockcard') and 'The Unit Test opens when' in pg.inner_text('.lockcard'), 'F25 The Unit Test of Unit 1 asks for the lessons, not for a plan')
    pg.evaluate("(() => { const st = Core.cur(); Core.C.sections.forEach(s => { const v = Core.vstate(st, s.id); v.completed = true; s.stops.forEach(x => { v.stops[x.id] = { done: true, ok: true, tries: 1 }; }); s.req.forEach(q => { st.items[q.id] = { done: true, ok: true, tries: 1, score: 1 }; }); }); st.exp = { done: true }; Core.persist(); Core.flush(); })()"); go(pg, 'home'); go(pg, 'test')
    ok(pg.query_selector('.lockcard') is None and pg.evaluate("Core.testState(Core.cur()).state") == 'ready', 'F26 With the lessons done the Unit Test is open')
    r = pg.evaluate("(async () => { const k = await fetch(`content/demo/${Core.UNIT}.tests.json`); await Core.startClock(Core.UNIT, 'A'); return k.ok ? (await Core.submitTest(Core.cur(), 'A', {}, 'try1')).attempt.status : 'started'; })().catch(e => e.code || String(e))"); ok(r in ('final', 'pending', 'started'), f'F27 It can be started and handed in ({r}; "started": this copy has no key file for the unit)')
    go(pg, 'eou'); ok(pg.query_selector('.lockcard') is None and pg.query_selector('#guestWall') is None, 'F28 The End of Unit Test of Unit 1 opens too')
    x = []
    for u in (1, 2): go(pg, f'u-{u}'); go(pg, 'xp'); pg.wait_for_selector('.xp-room, #guestWall'); x.append(pg.query_selector('.xp-room') is not None)
    ok(x == [True, False] and pg.query_selector('#guestWall a[href="#plans"]') is not None, f'F34 The experiment belongs to its unit: that of Unit 1 opens, that of Unit 2 asks for a plan, as its film does at the gate (TRY-RIGHT-01) {x}')
    ok(closed(pg, 'u-2') is False and pg.query_selector('#tryNow a[href="#plans"]') is not None and pg.locator('.u4topic .btn', has_text='See plans').count() > 0, 'F29 Unit 2 shows its lessons and the way to pay')
    pg.click('#tryNow a[href="#plans"]'); pg.wait_for_selector('#wizNext'); pg.click('#wizNext'); pg.wait_for_selector('.wizsub.on[data-pick="4"]'); ok(pg.query_selector('#wizTry button') is not None, 'F30 Paying starts with this subject already chosen, and trying first is offered there too')
    for k, name in ((14, 'Mathematics'), (24, 'English')):
        go(pg, 'home'); pg.click(f'#stageSwitch .sw[data-stage="{k}"]'); pg.wait_for_function(f"Core.STAGE === {k} && location.hash === '#stage-{k}'", timeout=20000); pg.wait_for_timeout(600)
        ok(not closed(pg, 'v-3-1') and pg.query_selector('.player') is not None and pg.evaluate("Core.freeMode() && Core.UNO === 3 && Core.C.sections.every(s => s.prac.length > 0)"), f'F4 {name} 4: Unit 3 opens without a plan, with all its practice')
        wait = closed(pg, 'v-1-2') and 'Finish section 1.1 first' in pg.inner_text('.lockcard'); shut = [closed(pg, r) for r in ('v-2-1', 'v-1-1', 'ex-1-1')]
        ok(wait and shut == [True, False, False] and pg.evaluate(f"Core.STAGE === {k}"), f'F5 {name} 4: Unit 1 is open in the order of its lessons, 1.1 with its practice at once; Unit 2 needs a plan {wait} {shut}')
        pg.goto('about:blank'); pg.goto(B + '#stage-%d' % k); pg.wait_for_function(f"window.Core && Core.S.me && Core.STAGE === {k}", timeout=20000); pg.wait_for_selector('.isle-chips [data-group]'); shut = pg.eval_on_selector_all('.isle-chips [data-group]', "l => l.filter(c => c.querySelector('.cu-l')).map(c => +c.dataset.group)"); n = pg.evaluate('Core.INDEX.units.length')
        ok(shut == [u for u in range(1, n + 1) if u not in (1, 3)], f'F23 {name} 4: a lock stands on every unit above the map but Units 1 and 3 {shut}'); pg.goto('about:blank'); pg.goto(B + '#home'); pg.wait_for_selector('#freeBanner')
    go(pg, 'u-3'); pg.wait_for_timeout(900); go(pg, 'sp-3-1'); pg.wait_for_function("document.querySelectorAll('#spChat .spb.a:not(.wait)').length === 1"); say = lambda t: (pg.fill('#spInput', t), pg.click('#spSend'), pg.wait_for_timeout(700)); say('xx yy zz kk qq'); w = pg.inner_text('.spwords .spw'); say(f'I can see {w} here'); C = pg.eval_on_selector_all('#spChat .spb.a:not(.wait)', 'l => l.map(b => b.textContent)')
    ok(len(C) == 3 and 'Tutor' not in ''.join(C) and all('Practice partner' in x for x in C) and not re.search('Nice|Great|Well done|Good', C[1]) and f'You used the word “{w}”' in C[2], f'F20 The scripted partner is not called Tutor and praises only what it can check {C[1:]}')
    go(pg, 'stage-15'); ok(pg.query_selector('#tryFree') is None, 'F6 Another stage has no free button: one learner studies one stage')
    pg.goto(B + '#home'); pg.wait_for_function("window.Core && Core.S.me", timeout=20000); pg.wait_for_timeout(1500); ok(pg.evaluate("Core.STAGE % 10 === 4 && Core.freeMode()"), 'F7 After a reload the free account is still in its stage')
    # a family with one subject
    ctx = b.new_context(viewport={'width': 1180, 'height': 900}, reduced_motion='reduce'); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
    signup(pg, 'one@example.com', 7); pg.click('.su-plan[data-plan="7"]'); pg.click('#suBtn'); pg.wait_for_function("Core.S.me && location.hash === '#home'", timeout=20000); child_yes(pg); pg.wait_for_timeout(900)
    ok(pg.evaluate("Core.myCourses().join() === '7' && !Core.freeMode()"), 'F8 A family buys Science 7'); go(pg, 'stage-17'); pg.wait_for_selector('#addCourse')
    ok(pg.query_selector('#addCourse a[href="#checkout-17"]') is not None and pg.query_selector('#tryFree') is not None, 'F9 Mathematics 7 can be added, or tried: "Open Units 1 and 3 free"')
    pg.click('#tryFree'); pg.wait_for_function("Core.STAGE === 17 && location.hash === '#stage-17'", timeout=20000); ok(not closed(pg, 'v-3-2') or 'Finish section 3.1 first' in pg.inner_text('.lockcard'), 'F10 Unit 3 of Mathematics 7 is open to try, in the order of the lessons'); ok(closed(pg, 'v-2-1'), 'F11 Unit 2 of Mathematics 7 stays closed')
    go(pg, 'stage-7'); pg.wait_for_timeout(1200); ok(pg.evaluate("Core.STAGE === 7 && !Core.freeMode()") and not closed(pg, 'v-2-1'), 'F12 Back in Science 7 every unit is open')
    # with buying on (as on the live site) the server wants an open course for Challenge practice: the page says so before the first question
    ctx = b.new_context(viewport={'width': 1180, 'height': 900}, reduced_motion='reduce'); ctx.route('**/config.js*', lambda r: r.fulfill(content_type='text/javascript', body=r.fetch().text().replace('"billing": "off"', '"billing": "on"'))); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
    signup(pg, 'free2@example.com', 7); pg.click('.su-plan[data-plan="7"]'); pg.click('#suFree'); pg.wait_for_function("Core.S.me && location.hash === '#stage-7'", timeout=20000); child_yes(pg); pg.wait_for_selector('#tryNow'); go(pg, 'chp-junior-02'); pg.wait_for_selector('#guestWall')
    ok(pg.evaluate("!Core.BILLING_OFF") and 'opens with a plan' in pg.inner_text('#guestWall') and pg.query_selector('#guestWall a[href="#plans"]') is not None and pg.query_selector('#chPracGo') is None, 'F12b Challenge practice says that it needs a plan, and shows the plans')
    go(pg, 'chx-junior-02'); pg.wait_for_timeout(800); ok(pg.query_selector('#guestWall') is None, 'F12c The timed Challenge papers stay open to a free account')
    # each step on a phone, forward and back: the page at its top, the focus on the heading, the words about trying in view, no tick before a choice
    AT = "() => { const h = document.querySelector('.signup h1'), r = h.getBoundingClientRect(); return scrollY === 0 && document.activeElement === h && r.top >= 0 && r.bottom <= innerHeight; }"
    BOX = "() => { const box = s => [...document.querySelectorAll(s)].map(e => e.getBoundingClientRect()), bar = box('.gatebar')[0]; return box('#suLead,.su-plan,.termcard').every(r => r.top >= 0 && r.bottom <= bar.top + 1) && box('#suTotal,#suBtn,#suFree').every(r => r.top >= bar.top && r.bottom <= innerHeight); }"
    TICKS = "() => [...document.querySelectorAll('.su-plan .su-tick')].filter(t => [t, ...t.querySelectorAll('*')].some(e => !e.children.length && getComputedStyle(e).visibility !== 'hidden' && (e !== t || t.textContent.trim()))).length"
    for w, h in ((390, 664), (1280, 800)):
        ctx = b.new_context(viewport={'width': w, 'height': h}, reduced_motion='reduce'); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); low = []
        def step(sel, name): pg.wait_for_selector(sel); pg.wait_for_timeout(250); low.append(name) if not pg.evaluate(AT) else None
        pg.goto(B + '?reset=1#signup'); account(pg, 'Trần Thị Mai', f'top{w}@example.com', 'parent'); step('#suYear', 'the child'); pg.fill('#suChild', 'An'); pg.select_option('#suYear', str(Y - 9)); pg.select_option('#suGrade', index=4); pg.click('#suNext2')
        step('.su-stage', 'the stage'); pg.click('.su-stage[data-stage="4"]'); pg.click('#suNext3'); step('#plSkip', 'the quiz'); pg.click('#plSkip'); step('#suTerms', 'the permissions'); permissions(pg); step('#suFree', 'the plan')
        ok(pg.evaluate(BOX), f'F14 {w} px: the last step fits the screen: the words about trying, the subjects, the two plans, the total and the two ways'); ok(pg.evaluate(TICKS) == 0, f'F15 {w} px: no tick on a subject before it is chosen'); pg.click('.su-plan[data-plan="4"]'); ok(pg.evaluate(TICKS) == 1, f'F15 {w} px: one tick after one choice')
        pg.click('.gback'); step('#suNext5', 'back to the choices'); pg.click('.gback'); step('#suTerms', 'back to what is needed'); pg.click('.gback'); step('.su-stage', 'back to the stage'); pg.click('.gback'); step('#suYear', 'back to the child')
        ok(not low, f'F16 {w} px: every step starts at its top with the focus on its heading, forward and back {low}'); ctx.close()
    # one step is one screen (owner, 29 Dec 2026 22:41): nobody scrolls between the question and its button, on a phone and on a laptop (ONE-SCREEN-01)
    for w, h in ((390, 690), (1280, 752)):   # 26 and 32 px of it are the bar of the preview
        ctx = b.new_context(viewport={'width': w, 'height': h}, reduced_motion='reduce'); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); tall = []
        def fits(sel, name): pg.wait_for_selector(sel); pg.wait_for_timeout(200); over = pg.evaluate("document.documentElement.scrollHeight - innerHeight"); tall.append((name, over)) if over > 0 or pg.evaluate("document.documentElement.scrollWidth > innerWidth + 1") else None
        pg.goto(B + '?reset=1#signin'); pg.evaluate("localStorage.setItem('camday.lang', 'vi')"); pg.reload(); fits('#siEmail', 'log in'); pg.goto(B + '#forgot'); fits('#fpEmail', 'forgotten password'); pg.goto(B + '#signup'); fits('#whoParent', 'who'); pg.click('#whoParent'); fits('#suName', 'account')
        pg.fill('#suName', 'Trần Thị Mai'); pg.fill('#suEmail', f'one{w}@example.com'); pg.fill('#suPw', 'password123'); pg.click('#suNext1'); fits('#suCode', 'code'); pg.fill('#suCode', '123456'); pg.click('#suCodeOk'); fits('#suYear', 'child')
        pg.fill('#suChild', 'An'); pg.select_option('#suYear', str(Y - 9)); pg.select_option('#suGrade', index=4); pg.click('#suNext2'); fits('.su-stage', 'stage'); pg.click('#suNext3'); fits('#plSkip', 'quiz'); pg.click('#plSkip'); fits('#suTerms', 'needed')
        for i in ('#suGuardian', '#suTerms', '#suData'): pg.check(i)
        pg.click('#suNext4'); fits('#suNext5', 'choices'); pg.click('#suNext5'); pg.wait_for_selector('.su-plan'); pg.click('.su-plan[data-plan="4"]'); ok(pg.evaluate(BOX), f'F32 {w} px: the subjects, the plans, the total and both buttons are on the screen together')
        pg.click('#suFree'); fits('#childYes', 'the child says yes'); ok(not tall, f'F33 {w} px, Vietnamese: every step from the login to the child’s own yes fits one screen {tall}'); ctx.close()
    # the same way in Vietnamese: a sentence of the sign-up or of the first page that has no row in tools/i18n stays English (LANG-LEFT-01). What a lesson teaches stays English on purpose
    ENG = r"""() => { const out = [], w = document.createTreeWalker(document.querySelector('#main'), NodeFilter.SHOW_TEXT); while (w.nextNode()) { const n = w.currentNode, p = n.parentElement; if (!p.getClientRects().length || p.closest('[data-notr],option,#gapCard,.dcont-txt p,.isle-map')) continue; if (/(?<!\p{L})(you|your|the|please|choose|with|every|for|are|is|to)(?!\p{L})/iu.test(n.nodeValue)) out.push(n.nodeValue.trim().slice(0, 60)); } return out; }"""
    ctx = b.new_context(viewport={'width': 1180, 'height': 900}, reduced_motion='reduce'); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); left = []
    def eng(): pg.wait_for_timeout(400); left.extend(x for x in pg.evaluate(ENG) if x not in left)
    pg.goto(B + '?reset=1#signup'); pg.evaluate("localStorage.setItem('camday.lang', 'vi')"); pg.reload(); pg.wait_for_selector('#whoParent'); eng(); account(pg, 'Trần Thị Mai', 'vi@example.com', 'parent'); pg.click('#suNext2'); eng()
    pg.fill('#suChild', 'An'); pg.select_option('#suYear', str(Y - 9)); pg.select_option('#suGrade', index=4); pg.click('#suNext2'); pg.wait_for_selector('.su-stage'); eng(); pg.click('.su-stage[data-stage="4"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); eng(); pg.click('#plSkip'); permissions(pg); eng(); pg.click('.su-plan[data-plan="4"]'); eng()
    pg.click('#suFree'); pg.wait_for_function("Core.S.me && location.hash === '#stage-4'", timeout=20000); child_yes(pg); go(pg, 'home'); pg.wait_for_selector('#freeBanner'); eng(); ok(not left, f'F17 In Vietnamese no English sentence is left from the sign-up to the first page {left[:6]}'); days = pg.eval_on_selector_all('#weekStrip small', 'l => l.map(x => x.textContent)'); ok(days == ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'], f'F17b The days of the week are Vietnamese {days}')
    pg.set_viewport_size({'width': 390, 'height': 664}); pg.click('.menu-btn'); ok(pg.locator('.mainnav .navlang select').is_visible(), 'F17c The phone menu of an account has the languages'); pg.set_viewport_size({'width': 1180, 'height': 900}); pg.evaluate("document.body.classList.remove('menu-open')")
    left = []; go(pg, 'home'); pg.click('#stageSwitch .sw[data-stage="24"]'); pg.wait_for_function("Core.STAGE === 24 && location.hash === '#stage-24'", timeout=20000)
    go(pg, 'u-2'); ok('Gói học mở mọi unit.' in pg.inner_text('#tryNow') and 'Thanh toán ngay' in pg.inner_text('#tryNow') and 'Mở khi có gói học.' in pg.inner_text('#main') and 'Opens with a plan' not in pg.inner_text('body'), 'F31 A closed unit says in Vietnamese what opens it')
    pg.evaluate("localStorage.setItem(`camday.isleStory.24.${AtomicApp.st.id}`, '1')")   # the story of the world would stand over the map
    for r in ('test', 'plans', 'tests', 'eou', 'cert', None, 'sp-3-1', 'ex-3-2', 'stage-24'): go(pg, r or 'u-3'); pg.wait_for_timeout(700); eng() if r else None   # the speaking room belongs to the unit on the screen
    names = pg.evaluate("[Islands.world(24).title, Islands.placeName(Islands.world(24)), ...Core.INDEX.units.flatMap(u => [u.t, ...u.sections.map(x => x.t)])]"); left = [x for x in left if not any(n in x or n[:20] in x for n in names)]   # names of units, lessons and worlds stay English
    ok(not left, f'F21 Nor on the Unit Tests, the End of Unit Test, the certificate, the speaking room, a lock and the map {left[:6]}')
    pg.wait_for_selector('#isleMap svg'); say = pg.inner_text('.ih-say'); pg.click('.isle-chips [data-group="3"]'); pg.wait_for_timeout(600); M = pg.inner_text('#isleMap'); ok('Chạm vào' in say and 'Unit 3 · Bài kiểm tra Unit' in M and 'expedition' not in M, 'F22 The words of the map are Vietnamese; the names of units and lessons stay English')
    ok(not errs, 'F13 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
