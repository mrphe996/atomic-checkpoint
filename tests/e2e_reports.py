"""Parent reports in the app (preview mode): placement result e-mail, Fix-the-gaps card and practice, exam estimate card, weekly-report switch, unsubscribe page."""
import os, sys, json
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(reduced_motion='reduce', viewport={'width': 1280, 'height': 900}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#heroStart'); pg.evaluate("location.hash='signup'"); pg.wait_for_selector('#suName')
    pg.fill('#suName', 'Minh Tran'); pg.fill('#suEmail', 'rep1@example.com'); pg.fill('#suPw', 'password123'); pg.click('#suNext1'); pg.wait_for_selector('#suYear')
    pg.select_option('#suYear', index=3); pg.select_option('#suGrade', index=3); pg.fill('#suSchool', 'Test School'); pg.click('#suNext2'); pg.wait_for_selector('.su-stage')
    pg.click('.su-stage[data-stage="5"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip')
    pg.click('[data-pl="4"]'); pg.wait_for_selector('#plNext', timeout=20000)
    n = int(pg.inner_text('.plbox h1').split(' of ')[1])
    for _ in range(n): pg.click('#plNext')   # no answers: every unit below 60%
    pg.wait_for_selector('#plScore'); pg.click('#plGo'); pg.wait_for_selector('.su-plan')
    pg.click('.su-plan[data-plan="5"]'); pg.check('#suTerms'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(1200)
    out = pg.evaluate("JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k=>/^atomic\\.v2$/.test(k)))||'{}').outbox||[]")
    pl = [x for x in out if x.get('kind') == 'placement_result']
    ok(len(pl) == 1 and pl[0]['to_email'] == 'rep1@example.com' and pl[0]['data']['quiz_stage'] == 4, 'R1 The placement result is queued as an e-mail once the account exists')
    mail = pg.evaluate("(d => ReportCore.placementEmail(d))(%s)" % json.dumps(pl[0]['data'] if pl else {}))
    ok('Science Stage 4' in mail['text'] and 'Unit 1' in mail['text'], 'R2 The e-mail lists the Stage 4 units that are not secure yet')
    pg.evaluate("location.hash='home'"); pg.wait_for_selector('#examCard #examScale', timeout=15000)
    ok(pg.inner_text('#examScale') == '2.1' and 'from 0 of' in pg.inner_text('#examCard'), 'R3 Exam estimate card: no Unit Test yet → 2.1 / 6.0, from 0 Unit Tests')
    ok(len(pg.query_selector_all('#examPlan li')) >= 1 and 'Unit 1' in pg.inner_text('#examPlan'), 'R4 The card shows a week-by-week revision plan')
    opts = pg.eval_on_selector_all('#examSession option', 'o => o.map(x => x.value)')
    pg.select_option('#examSession', opts[1]); pg.wait_for_timeout(400)
    ok(pg.evaluate("(Core.S.states.plan||{}).exam") == opts[1] and 'weeks to go' in pg.inner_text('#examPlan'), 'R5 Choosing another sitting is saved and changes the plan')
    rows = pg.query_selector_all('#gapCard .wrev')
    ok(len(rows) >= 1 and pg.query_selector('#gapCard a[href^="#gaps-4-"]') is not None, 'R6 Fix-the-gaps card lists the weak Stage 4 units with a Practise button')
    pg.click('#gapCard a[href^="#gaps-4-"] >> nth=0'); pg.wait_for_selector('.qcard', timeout=15000); pg.wait_for_timeout(500)
    ok(len(pg.query_selector_all('.qcard')) == 8 and 'Science Stage 4' in pg.inner_text('h2'), 'R7 The gap practice opens 8 questions from that Stage 4 unit')
    pg.evaluate("location.hash='settings'"); pg.wait_for_selector('#setWeekly')
    ok(pg.is_checked('#setWeekly'), 'R8 Settings: weekly report is on by default')
    pg.uncheck('#setWeekly'); pg.fill('#setParent', 'mum@example.com'); pg.click('#setSave'); pg.wait_for_timeout(600)
    ok(pg.evaluate("Core.S.learners[0].report_weekly") is False and pg.evaluate("Core.S.learners[0].parent_email") == 'mum@example.com', 'R9 Switching it off is saved')
    pg.evaluate("location.hash='unsub-11111111-2222-3333-4444-555555555555'"); pg.wait_for_selector('#unsubBtn'); pg.click('#unsubBtn'); pg.wait_for_timeout(300)
    ok('no more weekly reports' in pg.inner_text('body'), 'R10 The unsubscribe link needs one click and confirms it')
    p2 = b.new_page(); p2.on('pageerror', lambda e: errs.append(str(e))); p2.goto(BASE + '?reset=1'); p2.wait_for_function('window.Backend && window.Core')
    p2.evaluate("(async()=>{ await Backend.signUp({email:'xp7@example.com',password:'password123',name:'Lan Test',birthYear:2013,grade:'Year 7',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.switchStage(7); await Core.switchUnit(5); location.hash='xp'; })()")
    p2.wait_for_selector('#xpSheet', timeout=20000); href = p2.get_attribute('#xpSheet', 'href')
    ok(href.startswith('media/books/s7u05.pdf') and '#page=' in href, 'R12 The experiment room links to its printable worksheet in the lesson PDF ' + href)
    ok(not errs, 'R11 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
