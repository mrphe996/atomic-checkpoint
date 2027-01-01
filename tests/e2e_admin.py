"""Admin console + Maths course checks (preview build). Run after `node tools/write-config.mjs` with the range server on :8765."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1360, 'height': 1000}, reduced_motion='reduce'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_timeout(700)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'adm@example.com',password:'password123',name:'Ada Admin',birthYear:2011,grade:'Year 9',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); location.hash='checkout-19'; })()""")
    pg.wait_for_timeout(1500); pg.click('#payBtn'); pg.wait_for_timeout(1500)
    ok(pg.evaluate("Core.STAGE") == 19 and pg.evaluate("Core.unitCount()") == 15, 'A1 Enrolled in Mathematics Stage 9 (15 units)')
    # a learner is refused, an admin gets the console
    pg.evaluate("location.hash='admin'"); pg.wait_for_timeout(900)
    ok(pg.query_selector('#adTab-overview') is None and pg.query_selector('#becomeAdmin') is not None, 'A2 A learner cannot open the admin console')
    pg.click('#becomeAdmin'); pg.wait_for_timeout(1200)
    tabs = ['overview', 'learners', 'users', 'content', 'exams', 'reports', 'news', 'settings', 'errors', 'audit']
    good = True
    for t in tabs:
        pg.click(f'#adTab-{t}'); pg.wait_for_timeout(900)
        if 'went wrong' in pg.inner_text('#adBody') or pg.query_selector('#adBody .banner.adv'): good = False
    ok(good, 'A3 Every admin tab opens without an error')
    # learner tracking: practice done shows as % per course in Learners and in the account's detail
    pg.evaluate("(async()=>{ const id = Core.S.learners[0].id; await Backend.saveProgress(id, 'stage19-unit01', { items: { a: { done: true }, b: { done: true } }, video: { s1: { completed: true } } }); await Backend.saveProgress(id, 'placement', { quiz_stage: 9, chose_stage: 9, at: new Date().toISOString(), results: { 19: { pct: 60, units: [] } } }); })()"); pg.wait_for_timeout(400)
    pg.click('#adTab-learners'); pg.wait_for_timeout(1500)
    row = pg.inner_text('#adBody')
    ok('M9' in row and 'tests 0/15' in row and pg.query_selector('#adBody .adpct') is not None, 'A3b Learners tab shows each learner\'s practice and Unit Tests per course')
    pg.click('#adBody tr:nth-child(2) button'); pg.wait_for_timeout(1800)
    det = pg.inner_text('#adUserDetail')
    ok('Learning by course' in det and 'Mathematics Stage 9' in det and '2/' in det and 'Placement quiz' in det and 'Maths 60%' in det, 'A3c The account shows lessons, practice, Unit Tests, next-stage readiness and the placement result')
    # edit a lesson check question → the learner sees the change
    pg.evaluate("""(async()=>{ await Backend.admin.saveQuestion('m9u01s1k01','stage19-unit01',false,false,{prompt:'EDITED CHECK'},{prompt:'EDITED CHECK'}); await Core.dropCache(); })()"""); pg.wait_for_timeout(600)
    pg.evaluate("location.hash='v-1-1'"); pg.wait_for_timeout(1500)
    # a pause question shows only when the video reaches it, and lesson videos are not in the repository: check the lesson the learner loaded
    seen = pg.evaluate("(Core.sec('1.1').stops || []).map(x => (x.q || x).prompt || '').join(' | ')")
    ok('EDITED CHECK' in seen or 'EDITED CHECK' in pg.inner_text('#main'), 'A4 An edited question reaches the learner')
    # a question of a Unit Test: its words go to the learner's page and to the server's copy, and the question whether to mark again stays on the screen
    pg.evaluate("location.hash='admin'"); pg.wait_for_selector('#adTab-content', timeout=15000); pg.click('#adTab-content'); pg.wait_for_selector('#adBody tr:nth-child(2) button', timeout=15000); pg.click('#adBody tr:nth-child(2) button')
    pg.wait_for_selector('#adPool', timeout=15000); pg.select_option('#adPool', 'Unit Test A'); pg.wait_for_timeout(300); pg.locator('#adBody button', has_text='Edit').first.click(); pg.fill('.modal [data-k=prompt]', 'NEW WORDS'); pg.wait_for_timeout(500)
    pg.locator('.modal .btnrow.end button', has_text='Save').click(); pg.wait_for_timeout(1500)
    row = pg.evaluate("Backend.admin.overrides('stage19-unit01').then(r => r.find(x => x.is_test))"); ask = pg.locator('.modal h3').all_inner_texts()
    ok([row['public_patch']['prompt'], row['key_patch']['prompt']] == ['NEW WORDS', 'NEW WORDS'] and ask == ['Re-mark finished attempts?'], f'A4b New words of a test question reach page and server; the page asks whether to mark again {ask}')
    pg.locator('.modal button', has_text='Re-mark all').click(); pg.wait_for_timeout(900); ok('attempt(s) checked' in pg.inner_text('body'), 'A4c and does so')
    pg.evaluate("id => Backend.admin.resetQuestion(id, 'stage19-unit01').then(() => Core.dropCache())", row['question_id']); pg.wait_for_timeout(400)
    # hide a unit, publish an announcement
    pg.evaluate("""(async()=>{ await Backend.admin.setUnit('stage19-unit15', true); await Backend.admin.announce('Maintenance tonight', 'Slow from 21:00.', '19', 'warn'); })()"""); pg.wait_for_timeout(400)
    pg.goto(BASE + '#home'); pg.wait_for_timeout(2500)
    ok(pg.query_selector('.announce') is not None, 'A5 Announcement shown on the dashboard')
    ok(pg.evaluate("Core.unitReady(15)") is False and pg.evaluate("Core.unitReady(14)") is True, 'A6 A hidden unit is closed to learners')
    ok(len(pg.evaluate("Backend.admin.audit()")) >= 3, 'A7 Admin actions are in the audit log')
    # maths display: stacked fractions, worked solutions, question bank search
    pg.evaluate("location.hash='profile'"); pg.wait_for_timeout(800); pg.click('#simAll'); pg.wait_for_timeout(600)
    pg.evaluate("location.hash='v-1-1'"); pg.wait_for_timeout(1200)
    pg.evaluate("location.hash='u-8'"); pg.wait_for_timeout(1200); pg.evaluate("location.hash='v-8-1'"); pg.wait_for_timeout(1500)
    ok(pg.query_selector('.mt .katex .mfrac') is not None, 'A8 Fractions are typeset (KaTeX) in maths lessons')
    pg.evaluate("location.hash='bank'"); pg.wait_for_timeout(1200)
    n0 = int(pg.inner_text('#bankCount').split()[0]); pg.fill('#bankSearch', 'recurring'); pg.press('#bankSearch', 'Enter'); pg.wait_for_timeout(900)
    n1 = int(pg.inner_text('#bankCount').split()[0])
    ok(0 < n1 < n0, f'A9 Question Bank search narrows the list ({n0} → {n1})')
    pg.evaluate("location.hash='board'"); pg.wait_for_timeout(900)
    ok(pg.evaluate("location.hash") == '#home', 'A10 The leaderboard is switched off (#board goes to the dashboard)')
    pg.evaluate("location.hash='cert'"); pg.wait_for_timeout(1500)
    ok('Mathematics' in pg.inner_text('#main') or 'MATHEMATICS' in pg.inner_text('#main').upper(), 'A11 Certificate page is for Mathematics')
    pg.evaluate("""(()=>{ const m = AtomicMath.field({ value: '', vars: 'x', onInput: v => { window.__mq = v; } }); m.el.id = 'mqT'; document.body.prepend(m.el); })()""")
    pg.click('#mqT .mqf'); pg.keyboard.type('3x^2+x/2'); pg.keyboard.press('ArrowRight'); pg.keyboard.type('-1')
    v = pg.evaluate('window.__mq')
    ok(v == '3x^2+x/2-1' and pg.query_selector('#mqT .mqf .katex .mfrac') is not None and pg.query_selector('#mqT .mqf .katex .msupsub') is not None, f'A13 Maths field builds powers and fractions as you type ({v})')
    got = []
    for keys in ('124/2=62', 'x^2=9', '√16=4', '4 17/24+1/2=5', '3/4+1/2-1.5/3', '450/9×4', '1/2x+3', '5/(x+2)+1', 'x^2+1'):
        pg.evaluate("(() => { const m = AtomicMath.field({ value: '', vars: 'x', onInput: v => { window.__mq = v; } }); document.getElementById('mqT').replaceWith(m.el); m.el.id = 'mqT'; })()"); pg.click('#mqT .mqf'); pg.keyboard.type(keys); got.append(pg.evaluate('window.__mq'))
    ok(got == ['124/2=62', 'x^2=9', '√16=4', '4 17/24+1/2=5', '3/4+1/2-1.5/3', '450/9×4', '1/(2x+3)', '5/(x+2)+1', 'x^2+1'], f'A13b What is typed after a fraction, a power or a root of numbers stands behind it (EQUALS-OUT-01) {got}')
    pg.click('#mqT .mkey[aria-label=clear]'); pg.click('#mqT .mkey[aria-label="square root"]'); pg.keyboard.type('50')
    ok(pg.evaluate('window.__mq') == '√50', 'A14 Keypad root key builds √50')
    pg.evaluate("Backend.logError({ msg: 'E2E test error', src: '/app.js', line: 1, route: '#home' })"); pg.evaluate("location.hash='admin'"); pg.wait_for_timeout(900); pg.click('#adTab-errors'); pg.wait_for_timeout(900)
    ok('E2E test error' in pg.inner_text('#adBody'), 'A15 Page errors are logged and listed for admins')
    # News & roadmap: an admin adds a roadmap item, the public News page shows it; an admin can open any course
    pg.evaluate("location.hash='admin'"); pg.wait_for_timeout(900); pg.click('#adTab-news'); pg.wait_for_timeout(900)
    ok(pg.query_selector('#adRoadmap') is not None, 'A16 Admin has a roadmap editor')
    pg.evaluate("Backend.admin.saveRoadmap({ title: 'E2E roadmap item', body: 'Checking the page.', status: 'building', target: 'January 2027', tag: 'Test', sort: 1, published: true })"); pg.wait_for_timeout(300)
    pg.evaluate("location.hash='news'"); pg.wait_for_timeout(1200)
    txt = pg.inner_text('#main')
    ok(pg.query_selector('#roadmap') is not None and 'E2E roadmap item' in txt and 'January 2027' in txt and 'Being built' in txt, 'A17 News page shows the roadmap with the new item')
    ok('Maintenance tonight' in txt, 'A18 News page lists the announcements')
    ok(pg.evaluate("[11,25,9].every(g => Core.enrolled(g))"), 'A19 An admin can open every course')
    ok(not errs, 'A12 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
