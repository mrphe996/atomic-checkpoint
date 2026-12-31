"""A plan that ends in the middle of a Unit Test: after a reload the learner is back in front of the paper that runs, hands it in, and no other paper starts (PLAN-END-02; Codex, 31 Dec 2026).
The server's side of the same rule: tests/unit-gate.test.mjs. Start the preview first, then: python3 tests/e2e_plan_end.py"""
import json, os, re, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
U = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'web/content/stage7-unit02.json')))['tests']
for f in ('A', 'B'):   # a stand-in for the keys, which are not in every checkout: the first option is right
    for q in U[f]:
        if q['type'] == 'mcq': q['options'] = [dict(o, ok=(k == 0)) for k, o in enumerate(q['options'])]
DRAFT = "(() => { const d = (AtomicApp.st.test.drafts || {}).A; return d ? { n: Object.keys(d.answers).length, deadline: d.deadline } : null; })()"
def sit(b, plans, clock=False):   # a learner of Stage 7 with these courses, five minutes into Unit Test 2 of Science 7 with two answers
    pg = b.new_page(viewport={'width': 1180, 'height': 820}); pg.errs = []; clock and pg.clock.install(); pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    pg.route('**/content/demo/stage7-unit02.tests.json', lambda r: r.fulfill(status=200, content_type='application/json', body=json.dumps({'unit': 'stage7-unit02', 'pass': U.get('pass', 0.7), 'papers': {'A': U['A'], 'B': U['B']}})))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_function('window.Backend && window.Core && Core.C')
    pg.evaluate("""async plans => { await Backend.signUp({ email: 'end@example.com', password: 'password123', name: 'Nam End', birthYear: 2008, grade: 'Year 7', stage: 7, country: 'VN', schoolOther: 'Camday' }); await Core.boot(Core.C); for (const g of plans) await Core.enrol(g, '0');
      await Core.switchStage(7); await Core.switchUnit(2); const st = Core.cur(), done = { done: true, ok: true, tries: 1 }; Core.C.sections.forEach(s => { const v = Core.vstate(st, s.id); s.stops.forEach(x => { v.stops[x.id] = done; }); v.completed = true; s.req.forEach(q => { st.items[q.id] = { ...done, score: 1 }; }); }); st.exp = { done: true };
      Core.persist(); await Core.flush(); location.hash = '#x'; location.hash = '#test'; }""", plans)
    pg.wait_for_selector('#startTest', timeout=15000); pg.click('#startTest'); pg.wait_for_selector('#pcSheet', timeout=15000); pg.wait_for_timeout(500)
    for i in range(2): pg.locator('#pcSheet .pcq').nth(i).locator('button.opt').first.click(); pg.wait_for_timeout(150)
    pg.wait_for_timeout(2500); return pg
def later(pg, plan_end, start, stage=None, moved=False):   # what the server knows: the plan of course 7 ended plan_end minutes ago, the paper was opened start minutes ago; moved: the learner has gone on to Stage 8. Then nothing more is written by the old page
    if stage: pg.evaluate("s => localStorage.setItem('atomic.stage', s)", str(stage)); pg.evaluate("sessionStorage.clear()")
    pg.evaluate("""([end, start, moved]) => { const D = JSON.parse(localStorage.getItem('atomic.v2')), at = m => new Date(Date.now() - m * 60000).toISOString(); for (const l of Object.values(D.enrol)) l.forEach(e => { if (e.stage === 7) e.expires_at = at(end); }); if (moved) for (const a of Object.values(D.accounts)) a.learners.forEach(l => { l.stage = 8; D.enrol[l.id].push({ stage: 8, status: 'active', expires_at: at(-9e4) }); });
      for (const k in D.starts) D.starts[k] = at(start); for (const u of Object.values(D.progress)) for (const s of Object.values(u)) for (const d of Object.values((s.test || {}).drafts || {})) if (d.deadline) { d.deadline = Date.now() + (45 - start) * 60000; d.at = Date.now() - start * 60000; } localStorage.setItem('atomic.v2', JSON.stringify(D)); Storage.prototype.setItem = () => { }; }""", [plan_end, start, moved])
load = lambda pg, at='#test': pg.goto(BASE + at)   # the page is loaded again, without the ?reset=1 of the first visit
def hand(pg):   # back into the room of the paper that runs, and hand it in
    pg.wait_for_selector('#startTest', timeout=20000); pg.click('#startTest'); pg.wait_for_timeout(1200)
    if pg.locator('#backToExam').count(): pg.click('#backToExam'); pg.wait_for_timeout(200)
    pg.click('#submitTest'); pg.wait_for_timeout(500); pg.locator('.modal .btn.primary').last.click(); pg.wait_for_timeout(3000)
marks = lambda pg: pg.evaluate('[Core.STAGE, Core.UNO, location.hash].join()') == '7,2,#result' and 'Not passed yet' in pg.inner_text('#main')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg = sit(b, [7]); d1 = pg.evaluate(DRAFT); later(pg, 1, 6); load(pg); pg.wait_for_selector('#startTest,.lockcard', timeout=20000); pg.wait_for_timeout(600); t = pg.inner_text('#main')
    ok(d1['n'] == 2 and 'Unit Test 2' in t and pg.query_selector('#draftNote') is not None, f'E1 The plan ended a minute ago, 39 minutes are left: after a reload the paper that runs is there to go on with ({" ".join(t.split())[:70]})')
    if pg.query_selector('#startTest'): pg.click('#startTest')
    pg.wait_for_timeout(1500); d2 = pg.evaluate(DRAFT) or {}; clock = pg.inner_text('#examClock') if pg.query_selector('#examClock') else ''
    ok(d2.get('n') == 2 and bool(re.search(r'3[89]:\d\d', clock)), f'E2 The same answers and the same clock ({d2.get("n")} answers, {clock})')
    if pg.locator('#backToExam').count(): pg.click('#backToExam'); pg.wait_for_timeout(200)
    if pg.query_selector('#submitTest'): pg.click('#submitTest'); pg.wait_for_timeout(300); pg.locator('.modal .btn.primary').last.click(); pg.wait_for_timeout(3000)
    ok(pg.evaluate('location.hash') == '#result' and pg.evaluate('Core.attempts(Core.cur()).length') == 1 and 'No tests taken yet' not in pg.inner_text('#main'), 'E3 It is handed in, marked, and the result can be read')
    pg.evaluate("location.hash = '#test'"); pg.wait_for_timeout(900); t = pg.inner_text('#main'); again = pg.evaluate("Core.startClock('stage7-unit02', 'B').then(() => 'opened', e => e.code || String(e))")
    ok('needs the Cambridge' in t and pg.query_selector('#startTest') is None and again == 'not_enrolled', f'E4 After it no other paper of this unit starts ({" ".join(t.split())[:60]}; {again})')
    pg.evaluate("location.hash = '#home'"); pg.wait_for_timeout(1500); ok(pg.evaluate('Core.freeUnit(Core.UNO)'), 'E5 With nothing running the home page stands at a free unit, as before'); ok(not pg.errs, 'E5b No page errors ' + '; '.join(pg.errs[:2])); pg.close()

    # from the home page, from the list of tests, and in a new tab (which does not know the unit)
    pg = sit(b, [7]); later(pg, 1, 6); load(pg, '#home'); pg.wait_for_selector('#resumeBtn', timeout=20000); pg.wait_for_timeout(500); t = pg.inner_text('.dcont'); pg.click('#resumeBtn'); pg.wait_for_timeout(900)
    ok('Go back to Unit Test 2' in t and 'plan' not in t and pg.evaluate('location.hash') == '#test' and pg.query_selector('#draftNote') is not None, f'E6 The home page names the paper that runs, and its button leads there ({" ".join(t.split())[:80]})')
    pg.evaluate("location.hash = '#tests'"); pg.wait_for_selector('#testsTable'); row = pg.locator('#testsTable .trow').nth(1).inner_text(); other = pg.locator('#testsTable .trow').nth(3).inner_text()
    ok(('Ready' in row or 'running' in row) and 'With a plan' in other, f'E7 In the list of tests the running one can be opened, the others need a plan ({" ".join(row.split())[:60]} | {" ".join(other.split())[:60]})')
    pg.evaluate("sessionStorage.clear()"); pg.goto('about:blank'); pg.goto(BASE + '#test'); pg.wait_for_selector('#startTest,.lockcard', timeout=20000); pg.wait_for_timeout(500)
    ok(pg.query_selector('#draftNote') is not None and 'Unit Test 2' in pg.inner_text('#main'), 'E8 A new tab finds the paper that runs'); pg.close()

    # another subject still runs: the page does not move to it while the paper is open
    pg = sit(b, [7, 17]); later(pg, 1, 6); load(pg); pg.wait_for_selector('#startTest,.lockcard,#main h1', timeout=20000); pg.wait_for_timeout(900)
    ok(pg.query_selector('#draftNote') is not None and pg.evaluate('[Core.STAGE, Core.UNO]') == [7, 2], f"E9 Mathematics is still bought, Science ended: the Science paper stays open {pg.evaluate('[Core.STAGE, Core.UNO]')}"); pg.close()
    # the time of the paper is over as well: nothing goes on
    pg = sit(b, [7]); later(pg, 30, 50); load(pg); pg.wait_for_timeout(3000); t = pg.inner_text('#main')
    ok(pg.query_selector('#draftNote') is None and pg.evaluate('Core.freeUnit(Core.UNO)'), 'E10 Plan and paper are both over: the page stands at a free unit, and the old paper does not open'); pg.close()
    # the plan runs: everything as before
    pg = sit(b, [7]); load(pg); pg.wait_for_selector('#startTest,.lockcard', timeout=20000); ok(pg.query_selector('#draftNote') is not None and pg.evaluate('Core.UNO') == 2, 'E11 With a plan the running paper is there after a reload, as before'); pg.close()

    # what the second tester found on 31 Dec 2026
    row2 = lambda: ' '.join(pg.locator('#testsTable .trow').nth(1).inner_text().split())
    pg = sit(b, [7], clock=True); later(pg, -5, 0); load(pg); pg.wait_for_selector('#startTest', timeout=20000); pg.click('#startTest'); pg.wait_for_timeout(1200); pg.clock.fast_forward(49 * 60000); pg.wait_for_timeout(5000)
    ok(pg.evaluate("Core.attempts(Core.cur()).length") == 1 and pg.evaluate('location.hash') == '#result' and not pg.evaluate("document.body.classList.contains('exam-mode')"), f"E12 The plan ends and the computer sleeps past the end of the paper: it is handed in when it wakes ({pg.evaluate('location.hash')}, {pg.evaluate('Core.attempts(Core.cur()).length')} paper)"); pg.close()
    pg = sit(b, [7]); later(pg, 1, 6); load(pg); pg.wait_for_selector('#startTest', timeout=20000); pg.evaluate("location.hash = '#eou'"); pg.wait_for_timeout(1500)
    ok(pg.query_selector('.lockcard') is not None and 'needs the Cambridge' in pg.inner_text('#main'), 'E13 A paper that runs opens no End of Unit Test and no answer key'); pg.evaluate("location.hash = '#test'"); hand(pg); passed = pg.evaluate('Core.lastAttempt(Core.cur()).passed'); pg.reload(); pg.wait_for_timeout(2500); t = pg.inner_text('#main')
    ok(not passed and 'No tests taken yet' not in t and 'Not passed yet' in t and pg.query_selector('#goRemedial') is None, f'E14 Plan over, paper handed in: the result is there after a reload, without a way to review questions that a plan opens ({" ".join(t.split())[:80]})')
    load(pg, '#home'); pg.wait_for_timeout(1500); pg.evaluate("location.hash = '#tests'"); pg.wait_for_selector('#testsTable'); pg.wait_for_timeout(500); r = row2(); pg.locator('#testsTable .trow').nth(1).locator('button').click(); pg.wait_for_timeout(1500); t = pg.inner_text('#main')
    ok('Not passed' in r and 'Results' in r and 'Not passed yet' in t, f'E15 ... and it can be opened from the list of tests ({r[:70]})')
    pg.evaluate("location.hash = '#remedial'"); pg.wait_for_timeout(1200); ok(pg.query_selector('.lockcard') is not None and pg.evaluate("Object.values(Core.cur().rem || {}).filter(x => x.gone).length") == 0, 'E16 The review questions wait for the plan: none is written down as done'); pg.close()
    pg = sit(b, [7]); later(pg, 1, 6, stage=17); load(pg, '#home'); pg.wait_for_selector('#resumeBtn', timeout=20000); pg.wait_for_timeout(1200)
    ok(pg.evaluate('[Core.STAGE, Core.UNO]') == [7, 2] and 'Go back to Unit Test 2' in pg.inner_text('.dcont'), f"E17 Another course was open last on this device: the page still finds the paper that runs {pg.evaluate('[Core.STAGE, Core.UNO]')}"); pg.close()
    pg = sit(b, [7]); load(pg); pg.wait_for_selector('#startTest', timeout=20000); n = (pg.evaluate(DRAFT) or {}).get('n'); pg.click('#startTest'); pg.wait_for_timeout(1200); m = (pg.evaluate(DRAFT) or {}).get('n'); ok(n == 2 and m == 2, f'E18 Loaded again a few seconds after the start: the answers are kept ({n}, then {m})'); pg.close()
    # the paper was opened anew on another device, or a day has gone by: the server takes no answers of the old sitting, and the learner is not shut in its room (SIT-BIND-01)
    pg = sit(b, [7]); pg.evaluate("() => { Backend.submitTest = async () => { throw Object.assign(new Error('old'), { code: 'old_sitting' }); }; }"); pg.click('#submitTest'); pg.wait_for_timeout(300); pg.locator('.modal .btn.primary').last.click(); pg.wait_for_timeout(1500)
    t = pg.locator('.modal').last.inner_text() if pg.locator('.modal').count() else ''; room = pg.evaluate("document.body.classList.contains('exam-mode')"); pg.locator('.modal .btn.primary').last.click(); pg.wait_for_timeout(400)
    ok('This sitting is over' in t and 'open the paper again' in t and not room and pg.query_selector('#startTest') is not None, f'E21 A sitting that is over: the room closes, the page says why, and the paper can be opened again ({" ".join(t.split())[:90]})')
    pg.click('#startTest'); pg.wait_for_timeout(1200); ok(pg.query_selector('#pcSheet') is not None and not pg.errs, 'E22 ... and it opens ' + '; '.join(pg.errs[:2])); pg.close()
    # another course runs, or the learner has moved on: the page goes there from everywhere but from the marks (PLAN-MARKS-02)
    for name, plans, moved, own in (('E19 Science ended, Mathematics runs', [7, 17], False, 7), ('E20 Science 7 ended, the learner has moved on to Stage 8', [7], True, 8)):
        pg = sit(b, plans); later(pg, 1, 6, moved=moved); load(pg); hand(pg); m1 = marks(pg); pg.reload(); pg.wait_for_timeout(2500); m2 = marks(pg); pg.evaluate("location.hash = '#home'"); pg.wait_for_timeout(1500); s = pg.evaluate('Core.STAGE')
        ok(m1 and m2 and s == own, f'{name}: the marks of the paper are there after the hand-in ({m1}) and after a reload ({m2}); the home page is that of course {s}'); pg.close()
    b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
