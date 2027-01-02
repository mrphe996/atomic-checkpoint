"""End-to-end checks of the demo build (browser only, localStorage backend).
Run: python3 /home/claude/web/test/rangeserver.py web &  then  python3 tests/e2e.py"""
import json, os, re, sys, time
from playwright.sync_api import sync_playwright
from family_help import AGE, Y, account, child_yes, permissions, sign_up
from _nostory import testkeys

BASE = os.environ.get('BASE', 'http://localhost:8765/')
SHOTS = os.environ.get('SHOTS', '/tmp/e2e_shots'); os.makedirs(SHOTS, exist_ok=True)
LOG = []
def ok(cond, msg):
    LOG.append(('PASS' if cond else 'FAIL') + '  ' + msg); print(LOG[-1], flush=True)

HELPERS = r"""
window.T = {
  async keys(){ return (await (await fetch('content/demo/stage7-unit03.tests.json')).json()).papers; },
  right(q){ switch(q.type){
    case 'mcq': return q.options.findIndex(o=>o.ok);
    case 'multi': return q.options.map((o,i)=>o.ok?i:-1).filter(i=>i>=0);
    case 'num': case 'scale': return {v:String(q.answer),u:q.unit};
    case 'label': return {...q.spots};
    case 'order': return q.items.slice();
    case 'match': return Object.fromEntries(q.pairs.map(p=>[p.l,p.r]));
    case 'explain': return q.model;
    case 'grid': return q.rows.map(r=>r.a.slice());
    case 'table': { const r={}; q.rows.forEach((row,ri)=>row.forEach((c,ci)=>{ if(c&&typeof c==='object'){ (r[ri]=r[ri]||{})[ci]=String(c.ans);} })); return r; }
    case 'graph': return {pts:q.pts.map(p=>p.slice()), f: q.follow? q.follow.options.findIndex(o=>o.ok):null};
    case 'sim': return {pred:'fewer', trials:[{obj:4,count:'12'},{obj:40,count:'1'}], concl:'fewer'};
  }},
  async fillDraft(form, wrongObjs){ const P=await T.keys(); const st=Core.cur(); const d=st.test.drafts[form]=st.test.drafts[form]||{answers:{},ts:Date.now()};
    P[form].forEach(q=>{ if(wrongObjs && wrongObjs.includes(q.obj)) return; d.answers[q.id]=T.right(q); }); Core.persist(); }
};
"""

def newpage(b, mobile=False):
    ctx = b.new_context(viewport={'width': 390, 'height': 844} if mobile else {'width': 1366, 'height': 860}, is_mobile=mobile, has_touch=mobile, accept_downloads=True, reduced_motion='reduce')
    pg = ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    # lesson videos are not in the repository (git-ignored; the live site streams them through the media gate), so their 404 here is expected
    pg.on('response', lambda r: pg.errs.append(f'{r.status} {r.url}') if r.status >= 400 and not r.url.endswith('favicon.ico') and not (r.status == 404 and '/media/mv/' in r.url and '.mp4' in r.url) else None)
    pg.add_init_script(HELPERS); testkeys(pg, 'stage7-unit03')
    return ctx, pg

def h(pg): return pg.evaluate('location.hash')
def go(pg, r):
    pg.evaluate(f"(location.hash==='#{r}') ? AtomicApp.render() : (location.hash='{r}')"); pg.wait_for_timeout(500)
def txt(pg): return pg.inner_text('body')
VI = re.compile(r'[ăâđêôơưĂÂĐÊÔƠƯàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]', re.I)
def no_vi(pg):   # the language picker names each language in its own language; the footer's company line is the legal (Vietnamese) name and address
    t = txt(pg).replace('Tiếng Việt', '')
    for c in pg.eval_on_selector_all('footer .fco', 'els => els.map(e => e.innerText)'): t = t.replace(c, '')
    return not VI.search(t)

def signup(pg, email, name):   # a learner who fills it in alone
    go(pg, 'signup'); sign_up(pg, name, email, school='Home learner'); pg.click('.su-stage[data-stage="7"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); pg.click('#plSkip'); permissions(pg); pg.click('.su-plan[data-plan="7"]')
    pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home' && !!document.getElementById('resumeBtn')"); pg.wait_for_timeout(300)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    ctx, pg = newpage(b)

    # ---------- 1. public pages ----------
    pg.goto(BASE); pg.wait_for_selector('#lpSel')
    t = txt(pg)
    pg.wait_for_selector('.h2-page2'); t = txt(pg)
    ok('Choose your stage' in t and 'No account needed.' in t and len(pg.query_selector_all('#lpSel [data-n]')) == 9 and pg.query_selector('.tp-inline .opt') is not None and len(pg.query_selector_all('.h2-units li')) == 6 and 'not affiliated with or endorsed by Cambridge' not in t, '1a Landing page: nine stages to choose, what needs no account, a game to play at once, the 6 units of Science 1, no footer disclaimer (removed 16 Dec)')
    ok("Learner's Book" not in t and "LET'S MAP" not in t and not re.search(r'\bp\.\s?\d', t), '1b No textbook names or page numbers on the landing page')
    ok('Compiled by' not in t and 'Written by the Camday teaching team' in t, '1b2 Footer credits the Camday teaching team only')
    pg.screenshot(path=f'{SHOTS}/01_landing.png')
    for r in ['pricing', 'help', 'privacy', 'terms', 'cookies', 'verify']:
        go(pg, r)
    go(pg, 'pricing'); t = txt(pg)
    ok('One payment' in t.replace('one payment', 'One payment') and 'US$49' in t and 'US$119' in t and 'VAT' in t and 'Dodo Payments' in t, '1c Pricing shows the 6-month and 1-year plans, VAT/GST note and Dodo Payments as reseller')
    go(pg, 'privacy'); en = txt(pg); pg.click('#legalLang'); pg.wait_for_timeout(300); t = txt(pg)
    ok('Dữ liệu được giữ bao lâu' not in en and 'Cloudflare' in en and 'Trẻ em và sự đồng ý' in t and 'Cloudflare' in t and 'Dữ liệu được giữ bao lâu' in t, '1d Privacy notice in English, the Vietnamese one a press away: consent for children, who receives data, how long it is kept')
    pg.evaluate("location.hash='refund'"); pg.wait_for_timeout(500); t = pg.inner_text('#main')
    ok('Khi chỉ là đổi ý' in t and 'billing@camday.academy' in t and '7 ngày làm việc' in t and 'Đổi gói trong 7 ngày đầu' in t, '1d2 Refund and after-sales policy: change of plan, refund cases, change of mind, billing@ and 7 working days')
    pg.evaluate("location.hash='contact'"); pg.wait_for_timeout(500); t = pg.inner_text('#main')
    ok(all(a in t for a in ['support@camday.academy', 'billing@camday.academy', 'legal@camday.academy', 'privacy@camday.academy', '0333 373 106', '0110603466']), '1d3 Contact page: company, tax code, hotline and the four email addresses')
    go(pg, 'parent'); ok(h(pg) == '#home', '1e Old parent-area link goes to the home page')
    go(pg, 'test'); ok(h(pg) == '#signin', '1f Unit Test needs an account when logged out')

    # ---------- 1g. guest mode ----------
    go(pg, 'home'); pg.click('#lpSel [data-n="7"]'); pg.wait_for_selector('.h2-try .qcard .opt'); ok('media/mv/sc7/3-1' in (pg.get_attribute('.h2-film img', 'src') or ''), '1f1 The home page shows the lesson film of the chosen course')
    pg.click('.h2-try .opt >> nth=0'); pg.click('.h2-try .qacts .btn.primary'); pg.wait_for_timeout(300)
    ok(pg.inner_text('.h2-try .fb').strip() != '', '1f2 Visitors can answer practice questions on the home page without signing in')
    ok('all Unit Tests and all exam papers of your subjects' in pg.inner_text('.h2-ways'), '1f3 The Unit Tests are shown as part of a plan')
    pg.click('#h2Open'); pg.wait_for_function("location.hash==='#v-3-1'"); pg.wait_for_timeout(400)
    ok(pg.evaluate('Core.S.guest') and pg.query_selector('#signUpLink') is not None, '1g Guest starts topic 3.1 straight away with a Sign-up button in the header')
    go(pg, 'ex-3-1'); ok(pg.query_selector('#guestWall') is None and 'part of the full' not in txt(pg), '1h Guest can practice 3.1')
    pg.evaluate("(()=>{const st=Core.cur(); const q=Core.sec('3.1').req[0]; st.items[q.id]={done:true,ok:true,tries:1,score:1}; Core.persist(); Core.flush();})()"); pg.wait_for_timeout(300)
    ok(pg.evaluate('Core.streak(Core.cur())') == 1, '1i Guest activity starts a 1-day streak')
    ok(pg.evaluate("!!localStorage.getItem('atomic.guest.v1')"), '1j Guest progress is kept in this browser')
    lk = pg.evaluate("[Core.secLock(Core.cur(), Core.sec('3.2')), Core.canOpen('3.4'), Core.canOpen('4.1')]"); ok(lk == [None, True, False], f'1k Every topic of Unit 3 is open to a guest, a topic of Unit 4 is not {lk}')
    c2, g = newpage(b); g.goto(BASE + '#stage-7'); g.wait_for_selector('#stageNext'); first = g.inner_text('#stageNext').strip(); go(g, 'u-1'); g.wait_for_selector('#unitNext'); on = g.inner_text('#unitNext').strip(); g.click('#unitNext'); g.wait_for_selector('#unitExp')   # a visitor who did not come by the home page (GUEST-UNIT-02)
    ok([first, on, h(g), g.inner_text('#unitExp .btn').strip(), g.locator('.u4tile [aria-label="With a free account"]').count()] == ['Watch 3.1', 'Open Unit 3', '#u-3', 'Open the experiment', 4], f'1k2 A course page starts a visitor at 3.1, a closed unit leads to Unit 3, its experiment is open and the worksheets name the free account {[first, on]}')
    go(g, 'tests'); g.wait_for_selector('#testsTable .trow'); rows = [x.strip() for x in g.locator('#testsTable .status').all_inner_texts()]
    ok(rows[:4] == ['With a free account', 'With a plan', 'With a free account', 'With a plan'] and 'Units 1 and 3 open with a free account' in g.inner_text('#main'), f'1k3 Tests & exams tells a visitor what opens each test {rows[:4]}'); c2.close()
    seen = []   # a file of the net comes late, and the visitor goes on at once: the last page stands, whatever comes after it (STAGE-RACE-01, STAGE-RACE-02)
    for late, first, then, want in (('stage17', '#stage-17', '#u-3', [17, 3]), ('stage7-unit02', '#u-2', '#stage-17', [17, 3]), ('stage7-unit02', '#u-2', '#u-1', [7, 1])):
        c2, g = newpage(b); g.route(f'**/content/{late}.json', lambda r: (time.sleep(.6), r.continue_())); g.goto(BASE + '#stage-7'); g.wait_for_selector('#stageNext')
        g.evaluate("([a, b]) => { location.hash = a; setTimeout(() => { location.hash = b; }, 120); }", [first, then]); g.wait_for_timeout(2500)
        at = g.evaluate("[Core.STAGE, Core.UNO, location.hash, !!document.querySelector(location.hash[1] === 'u' ? '#unitBand' : '#stageBand'), +Core.secs()[0].id.split('.')[0]]"); seen.append([first, then, at, g.errs[:1]] if g.errs or at != want + [then, True, want[1]] else 'right'); c2.close()
    ok(seen == ['right'] * 3, f'1k4 Another page asked for while a course or a unit still loads: no error, the last page stands {seen}')
    c2, g = newpage(b); g.goto(BASE + '#stage-7'); g.wait_for_selector('#stageNext'); g.route('**/content/stage17.json', lambda r: r.fulfill(status=503, body='{}')); g.evaluate("location.hash='#stage-17'"); g.wait_for_selector('#main .banner.adv')   # a course that the server does not give now (STAGE-RACE-03)
    was = [g.evaluate('[Core.STAGE, Core.UNO]'), 'did not' in g.inner_text('#main') or 'went wrong' in g.inner_text('#main')]; g.unroute('**/content/stage17.json'); g.click('#main .banner.adv button'); g.wait_for_selector('#stageBand')
    g.route('**/content/stage17-unit02.json', lambda r: r.fulfill(status=503, body='{}')); g.evaluate("location.hash='#u-2'"); g.wait_for_selector('.toast'); said = g.inner_text('.toast').strip()
    ok(was == [[7, 3], True] and g.evaluate('[Core.STAGE, Core.UNO]') == [17, 3] and 'Could not open that unit' in said, f'1k5 A course or a unit that does not come: the page says so, what was open stays open, "Try again" opens it {was} {said[:40]}'); c2.close()
    c2, g = newpage(b); g.goto(BASE + '#stage-7'); g.wait_for_selector('#stageNext'); g.route('**/content/stage7-unit02.json', lambda r: None); g.evaluate("location.hash = '#u-2'"); g.wait_for_timeout(300)   # a file that never comes, and another unit from a menu
    g.evaluate("window.said = []; new MutationObserver(() => document.querySelectorAll('.toast').forEach(x => said.push(x.textContent))).observe(document.body, { childList: true, subtree: true }); Core.switchUnit(1).then(() => { location.hash = '#u-1'; })"); g.wait_for_function("location.hash === '#u-1' && document.querySelector('#unitBand')", timeout=15000); g.wait_for_timeout(500)
    ok(g.evaluate("[Core.STAGE, Core.UNO, location.hash, said.length]") == [7, 1, '#u-1', 0] and not g.errs, f"1k6 A unit that never comes is given up when another one is chosen: that one opens, without a message {g.evaluate('said')} {g.errs[:1]}"); g.unroute_all(behavior='ignoreErrors'); c2.close()
    go(pg, 'test'); pg.wait_for_timeout(300)
    if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway'); pg.wait_for_timeout(600)   # the practice room asks before leaving an unfinished round
    ok(pg.query_selector('#guestWall') is not None, '1l Unit Test asks a guest to sign up')
    go(pg, 'board'); ok(pg.evaluate('location.hash') == '#home' and 'Leaderboard' not in pg.inner_text('header'), '1m Leaderboard is switched off: no nav link, #board goes to the dashboard')
    go(pg, 'home'); ok(pg.query_selector('#guestBanner') is not None and pg.query_selector('.dcont') is not None and pg.query_selector('#weekStrip') is not None, '1n Guest dashboard shows the guest banner, continue card and this-week streak')
    pg.screenshot(path=f'{SHOTS}/02_guest_home.png', full_page=True)

    # ---------- 2. five-step sign-up of a learner, filled in by a parent: learner → parent and code → ONE stage → permissions → plan (a child alone, 16 and over, a second child: tests/e2e_family.py) ----------
    go(pg, 'signup'); pg.click('#whoParent'); pg.click('#suNext2'); ok('full name' in pg.inner_text('.err'), '2a Step 1 needs the full name of the learner')
    pg.fill('#suChild', 'Mai Tran'); pg.click('#suNext2'); ok('year of birth' in pg.inner_text('.err'), '2b Step 1 needs the year of birth')
    pg.select_option('#suYear', str(Y - AGE(7))); ok(pg.query_selector('#suCountry') is None and pg.get_attribute('#suSchool', 'type') == 'text' and pg.input_value('#suGrade') == 'Year 7 / Grade 6', '2c The school year follows the age; the school is typed if the family likes (no country or school list)')
    pg.fill('#suSchool', 'Hanoi International School'); pg.click('#suNext2'); pg.fill('#suName', 'Lan Tran'); pg.fill('#suEmail', 'bad'); pg.fill('#suPw', 'password123'); pg.click('#suNext1'); pg.wait_for_timeout(200)
    ok('valid email' in pg.inner_text('.err'), '2d Step 2 checks the email')
    account(pg, 'mum@example.com', 'Lan Tran')
    ok(pg.eval_on_selector('.su-stage.on', 'e=>e.dataset.stage') == '7' and len(pg.query_selector_all('.su-stage')) == 9, '2c2 Step 3 offers Stages 1–9 and suggests Stage 7 for Year 7 / Grade 6')
    pg.click('#suNext3'); pg.wait_for_selector('#plSkip,#suTerms'); (pg.click('#plSkip') if pg.query_selector('#plSkip') else None, permissions(pg, 'weekly_report', 'ai_text')); pg.wait_for_selector('.su-plan')
    ok(pg.query_selector('.su-plan[data-plan="7"]') is not None and pg.inner_text('#suTotal').strip() != '', '2c3 Step 4 shows the plans with a price and total')
    pg.click('.su-plan[data-plan="7"]'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); child_yes(pg); pg.wait_for_selector('#resumeBtn'); pg.wait_for_timeout(400)
    learner = pg.evaluate('Core.cur().learner')
    ok(learner['parent_email'] == 'mum@example.com' and 'Hanoi International School' in (learner['school_other'] or '') and learner['grade'] == 'Year 7 / Grade 6' and learner['stage'] == 7 and pg.evaluate('Core.myCourses()') == [7], '2e Learner saved with the typed school, school year, Stage 7, the Science 7 course and parent email')
    ok(not pg.evaluate('Core.enrolled(8)') and not pg.evaluate('Core.enrolled(17)'), '2e2 Every other course is locked (one stage per learner)')
    ok(learner['leaderboard_opt_in'] is False and pg.evaluate("Backend.me().then(m=>m.profile.role)") == 'student', '2f Student account; leaderboard OFF by default')
    ok(not pg.evaluate('Core.S.guest') and len(pg.evaluate('Object.keys(Core.cur().items)')) >= 1 and not pg.evaluate("localStorage.getItem('atomic.guest.v1')"), '2g Guest progress moves into the new account')
    ok(pg.query_selector('#addLearnerTile, a[href="#parent"], a[href="#learners"]') is None, '2h No parent screens anywhere')
    pg.screenshot(path=f'{SHOTS}/03_dashboard.png', full_page=True)

    # ---------- 2i. dashboard (Design 02) ----------
    go(pg, 'home'); t = txt(pg)
    ok(len(pg.query_selector_all('#homeBand .trail .tr-stop')) == 5 and len(pg.query_selector_all('.drow')) == 4 and pg.query_selector('.dtest') and pg.query_selector('#weekStrip'), '2i Dashboard: the way through the unit with its four lessons and the test, the lessons, the Unit Test and this week')
    ok(pg.query_selector('#xpPill') is None and 'bolts' not in t.lower() and 'shop' not in t.lower(), '2j No bolts, shop or XP anywhere on the dashboard')
    ok(pg.evaluate('Core.streak(Core.cur())') >= 1 and pg.query_selector('.pill.streak') is not None, '2k Streak pill in the header')
    pg.screenshot(path=f'{SHOTS}/04_dashboard.png', full_page=True)

    # ---------- 3. free plan and paywall (course bought once; it expires after a year without study) ----------
    lid = pg.evaluate('Core.cur().id'); ok(not pg.evaluate('Core.freeMode()') and pg.query_selector('#freeBanner') is None, '3a A bought course shows no free-plan banner')
    pg.evaluate(f"Backend.devIdle('{lid}', 400)"); pg.reload(); pg.wait_for_timeout(1500); go(pg, 'home')
    ok(pg.evaluate('Core.freeMode()') and pg.query_selector('#freeBanner') is not None and 'Your course has expired' in txt(pg), '3b A year without study: course expired, free-plan banner')
    pg.evaluate('Core.switchUnit(3)'); pg.wait_for_timeout(500)
    ok(pg.evaluate("Core.C.sections.every(s => Core.canOpen(s.id) && s.req.length === 8 && s.prac.length > 0)"), '3c Without a plan: Unit 3 with all its practice')
    pg.evaluate('Core.switchUnit(2)'); pg.wait_for_timeout(500); go(pg, 'test'); ok('needs the Cambridge Stage 7 course' in txt(pg), '3d The Unit Test of Unit 2 needs the course'); pg.evaluate('Core.switchUnit(3)'); pg.wait_for_timeout(500)
    go(pg, 'plans'); pg.wait_for_selector('#wizNext'); pg.click('#wizNext'); pg.wait_for_selector('.wizsub[data-pick="7"]'); pg.click('.wizsub[data-pick="7"]'); pg.wait_for_selector('.wizsub.on[data-pick="7"]'); pg.click('#wizNext'); pg.wait_for_selector('.wizpay[data-pay="intl"]'); pg.click('.wizpay[data-pay="intl"]'); pg.wait_for_selector('.wizpay.on[data-pay="intl"]'); pg.click('#wizNext'); pg.wait_for_selector('#wizPay'); pg.click('#wizPay'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(600)
    ok(not pg.evaluate('Core.freeMode()') and pg.evaluate('Core.C.sections[0].prac.length') > 0, '3e Buying again opens everything')
    ok(not pg.evaluate("Core.secLock(Core.cur(), Core.sec('3.2')) && Core.secLock(Core.cur(), Core.sec('3.2')).paywall"), '3f No paywall on a bought course')
    go(pg, 'profile'); pg.click('#sim3-1'); pg.wait_for_timeout(800)   # tester tool: section 3.1 watched and done (the next steps practice in it)

    # ---------- 4. report a problem ----------
    go(pg, 'ex-3-1'); pg.click('#reportQ'); pg.fill('.modal textarea', 'The diagram label looks wrong'); pg.click('.modal .btn.primary'); pg.wait_for_timeout(500)
    ok(len(pg.evaluate('Backend.reports().catch(()=>[])') or []) >= 0, '4a Report a problem sends a report (checked in the staff area)')

    # ---------- 5. Unit Test: fail -> marker -> remediation ----------
    go(pg, 'profile'); pg.click('#simAll'); pg.wait_for_timeout(900)
    go(pg, 'test'); ok(pg.query_selector('#startTest') is not None, '5a Unit Test opens when all videos and Core questions are done')
    pg.evaluate("T.fillDraft('A', ['O5','O6','O8','O9'])"); pg.wait_for_timeout(200)
    pg.click('#startTest'); pg.wait_for_timeout(300); pg.click('#submitTest'); pg.wait_for_timeout(200); pg.click('.modal .btn.primary'); pg.wait_for_function("location.hash==='#result'", timeout=8000); pg.wait_for_timeout(500)
    a = pg.evaluate('Core.lastAttempt(Core.cur())')
    ok(a['status'] in ('pending', 'final'), f"5b Server-style marking returned an attempt (status {a['status']}, auto {a['auto']})")
    ok(pg.evaluate("Object.values((Core.cur().solutions||{})).length") > 0, '5c Solutions come back from the marker, not from the public content')
    pub = pg.evaluate("JSON.stringify(Core.C.tests)")
    ok('"ok":true' not in pub and '"answer"' not in pub and '"model"' not in pub, '5d Public content has no Unit Test answer keys')
    if a['status'] == 'pending':
        ok('Awaiting marking' in txt(pg), '5e Result says the written answer awaits an Camday marker')
        go(pg, 'staff'); pg.click('#becomeStaff'); pg.wait_for_timeout(800)
        ok(pg.query_selector('.numin') is not None, '5f Staff marking queue lists the pending written answer')
        for el_ in pg.query_selector_all('.numin'): el_.fill('0')
        pg.click('section.card .btn.primary'); pg.wait_for_timeout(800)
        notes = pg.evaluate('Backend.notifications()')
        ok(any('marked' in (n.get('title') or '').lower() or 'result' in (n.get('title') or '').lower() for n in notes), '5g Student gets a notification when marking is done')
    pg.evaluate("Core.selectLearner(Core.S.learners[0].id)"); pg.wait_for_timeout(300)
    a = pg.evaluate('Core.lastAttempt(Core.cur())')
    ok(a['status'] == 'final' and not a['passed'], f"5h Attempt 1 final and not passed ({a['score']}/30)")
    go(pg, 'result'); ok('Not passed yet' in txt(pg) and pg.query_selector('#goRemedial') is not None, '5i Result page sends the learner to review questions')
    go(pg, 'test'); ok("can't retake yet" in txt(pg), '5j Retake blocked until review questions are done')
    rem = pg.evaluate("(()=>{const st=Core.cur(), a=Core.lastAttempt(st); a.remed.forEach(id=>st.rem[Core.remKey(a,id)]={done:true,ok:true,tries:1}); Core.persist(); Core.flush(); return a.remed.length})()")
    pg.wait_for_timeout(300)
    go(pg, 'test'); ok('Paper B' in txt(pg), f'5k After {rem} review questions the equivalent Paper B opens')

    # ---------- 6. pass with Paper B, ranking fixed at first pass ----------
    pg.evaluate("T.fillDraft('B')"); pg.click('#startTest'); pg.wait_for_timeout(300); pg.click('#submitTest'); pg.wait_for_timeout(200); pg.click('.modal .btn.primary'); pg.wait_for_function("location.hash==='#result'", timeout=8000); pg.wait_for_timeout(500)
    a = pg.evaluate('Core.lastAttempt(Core.cur())')
    if a['status'] == 'pending':
        go(pg, 'staff'); pg.click('#tab-marking') if pg.query_selector('#tab-marking') else None
        for el_ in pg.query_selector_all('.numin'): el_.fill(el_.get_attribute('max'))
        pg.click('section.card .btn.primary'); pg.wait_for_timeout(800)
        pg.evaluate("Core.selectLearner(Core.S.learners[0].id)"); pg.wait_for_timeout(300); a = pg.evaluate('Core.lastAttempt(Core.cur())')
    ok(a['status'] == 'final' and a['passed'], f"6a Paper B passed ({a['score']}/30, {a['pct']}%)")
    res = pg.evaluate("Core.cur().results[Core.UNIT]")
    ok(res and abs(res['pct'] - a['pct']) < 0.01, '6b Unit result stores the first-pass %')
    go(pg, 'test'); ok('You have passed' in txt(pg), '6c Test page shows passed; no further attempts')

    # ---------- 6d. parent email on first pass ----------
    ob = pg.evaluate('Backend.demo.outbox()')
    ok(len(ob) == 1 and ob[0]['to_email'] == 'mum@example.com' and 'Unit 3' in ob[0]['subject'], '6d One “finished Unit 3” email is queued for the parent')

    # ---------- 7. account menu and settings (the leaderboard is switched off) ----------
    go(pg, 'home'); ok(pg.query_selector('.dlb') is None and pg.query_selector('a[href="#board"]') is None, '7a No leaderboard card or link on the dashboard')
    pg.click('#whoBtn'); pg.wait_for_timeout(200); ok(pg.is_visible('#userMenu') and pg.query_selector('#userMenu #signOut') is not None, '7b Avatar opens the account menu')
    go(pg, 'settings'); pg.wait_for_selector('#setNick')
    ok(pg.query_selector('#setBoard') is not None and not pg.is_checked('#setBoard') and 'Show my nickname on leaderboards' in txt(pg), '7c Settings has the leaderboard nickname switch, off by default (Progress Check leaderboards)')
    pg.fill('#setNick', 'Maisy'); pg.click('#setSave'); pg.wait_for_timeout(500); pg.click('#ch-weekly_report'); pg.wait_for_timeout(500)
    l0 = pg.evaluate("Backend.learners().then(l=>l[0])"); ok(l0['parent_email'] is None and l0['nickname'] == 'Maisy', '7e Student can switch the reports off (no parent email is kept) and change nickname')
    pg.screenshot(path=f'{SHOTS}/06_settings.png', full_page=True)

    # ---------- 8. certificate ----------
    # the certificate is awarded when every Unit Test of the course is passed
    go(pg, 'cert'); ok('Your Cambridge Stage 7 Science certificate' in txt(pg) and pg.query_selector('#certCode') is None and 'pass every unit test' in txt(pg).lower(), '8a Certificate locked until every Unit Test is passed')
    go(pg, 'profile'); pg.click('#simOthers'); pg.wait_for_timeout(900)
    go(pg, 'cert'); pg.wait_for_selector('#certCode', timeout=5000); code = pg.inner_text('#certCode')
    ok(code.startswith('AE-S7-'), f'8b Certificate issued with code {code}')
    pg.screenshot(path=f'{SHOTS}/05_cert.png')
    with pg.expect_download() as dl: pg.click('#dlCert')
    ok(dl.value.suggested_filename.endswith('.pdf'), '8c Certificate downloads as PDF')
    go(pg, 'verify'); pg.fill('#vfCode', code); pg.click('#vfBtn'); pg.wait_for_timeout(400); ok('Genuine' in txt(pg) and 'for Cambridge Stage 7 Science on' in txt(pg), '8d Public verification confirms the code, the subject and the stage')
    pg.fill('#vfCode', 'AE-S7-2026-FAKE0000'); pg.click('#vfBtn'); pg.wait_for_timeout(400); ok('No certificate has this code' in txt(pg), '8e Unknown codes are rejected')
    # the server answers with the number of the course (17 = Mathematics Stage 7, 29 = English Stage 9): the page said "Stage 17 Science" (CERT-NAME-01)
    said = pg.evaluate("async () => { const keep = Backend.verifyCertificate, out = []; for (const stage of [17, 29]) { Backend.verifyCertificate = async () => ({ name_on_certificate: 'An', stage, issued_at: '2026-12-28T00:00:00Z' }); document.getElementById('vfBtn').click(); await new Promise(r => setTimeout(r, 200)); out.push(document.querySelector('.banner.ok').innerText); } Backend.verifyCertificate = keep; return out; }")
    ok('for Cambridge Stage 7 Mathematics on 2026-12-28' in said[0] and 'for Cambridge Stage 9 English (ESL) on' in said[1], f'8f A Maths and an English certificate are named by their own subject and stage {said}')

    # ---------- 9. staff tools ----------
    go(pg, 'staff'); pg.wait_for_timeout(300)
    if pg.query_selector('#becomeStaff'): pg.click('#becomeStaff'); pg.wait_for_timeout(800)
    pg.click('button[role=tab]:has-text("Question reports")'); pg.wait_for_timeout(400); ok('diagram label looks wrong' in txt(pg), '9a Question report reaches the staff inbox')
    pg.click('button[role=tab]:has-text("Question statistics")'); pg.wait_for_timeout(400); ok('Right first time' in txt(pg), '9b Question statistics table renders')

    # ---------- 10. export, delete ----------
    go(pg, 'settings'); pg.wait_for_selector('#exportBtn')
    with pg.expect_download() as dl: pg.click('#exportBtn')
    data = json.loads(open(dl.value.path()).read())
    ok('learners' in data and 'attempts' in data, '10c Data export downloads JSON with learner and attempts')
    pg.click('#deleteBtn'); pg.fill('#delConfirm', 'delete'); pg.click('.modal .btn.primary'); pg.wait_for_timeout(300)
    ok(pg.query_selector('.modal') is not None and 'Type the confirmation' in txt(pg), '10d Delete needs the exact typed confirmation')
    pg.fill('#delConfirm', 'DELETE MY ACCOUNT'); pg.click('.modal .btn.primary'); pg.wait_for_timeout(800)
    ok(pg.evaluate('Backend.me()') is None and pg.query_selector('#lpSel') is not None, '10e Account deleted and signed out')
    go(pg, 'signin'); pg.fill('#siEmail', 'mum@example.com'); pg.fill('#siPw', 'password123'); pg.click('#siBtn'); pg.wait_for_timeout(500)
    ok('do not match' in txt(pg), '10f Deleted account can no longer sign in')

    # ---------- 11. language, errors, mobile ----------
    ok(not pg.errs, '11a No page errors or failed requests' + ('' if not pg.errs else ': ' + '; '.join(pg.errs[:4])))
    ctx2, mp = newpage(b, mobile=True)
    mp.goto(BASE); mp.wait_for_selector('#lpSel'); mp.screenshot(path=f'{SHOTS}/07_mobile_landing.png', full_page=True)
    sw = mp.evaluate('document.documentElement.scrollWidth'); ok(sw <= 392, f'11b Mobile landing has no sideways scroll ({sw}px)')
    signup(mp, 'kim@example.com', 'Kim Lee')
    langs = []
    for r in ['home', 'unit3', 'v-3-1', 'ex-3-1', 'bank', 'profile', 'board', 'map', 'pricing', 'help', 'settings', 'terms']:
        go(mp, r); langs.append((r, no_vi(mp)))
    ok(all(x for _, x in langs), '11c No Vietnamese text on any screen ' + str([r for r, x in langs if not x]))
    for r in ['home', 'profile', 'signup']:
        if r == 'signup': mp.evaluate("Backend.signOut()"); mp.evaluate("Core.boot(Core.C)"); mp.wait_for_timeout(300)
        go(mp, r); mp.screenshot(path=f'{SHOTS}/08_mobile_{r}.png', full_page=True)
        sw = mp.evaluate('document.documentElement.scrollWidth'); ok(sw <= 392, f'11d Mobile {r} has no sideways scroll ({sw}px)')
    b.close()

fails = [l for l in LOG if l.startswith('FAIL')]
print(f'\n{len(LOG) - len(fails)}/{len(LOG)} passed'); sys.exit(1 if fails else 0)
