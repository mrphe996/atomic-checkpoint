"""End of Unit Test in the Check Progress exam room (paperRoom, content/private/align/eut-design.md; rollback switch EUT_PAPER_ROOM in web/app.js).
Science 8 Unit 1: start, answer 2, save 1 for later, reload (same answers and deadline), hand in, result with the attempt and the mark-scheme rows.
Maths 7 Unit 2: the calculator is not allowed (unit tests have no calc flag). Run: cd web && python3 -m http.server 8765, then python3 tests/e2e_eut.py"""
import os, re, sys, json
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
DRAFT = "(d => d ? { n: Object.keys(d.answers || {}).length, deadline: d.deadline } : null)(AtomicApp.st.test.drafts.A)"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1280, 'height': 900}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('dialog', lambda d: d.accept())   # the exam room asks before a reload
    # the keyed unit-test file comes from content/src (not in every checkout): stand in with the public paper, every mcq's first option right
    U = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'web/content/stage8-unit01.json')))['tests']
    for f in ('A', 'B'):
        for q in U[f]:
            if q['type'] == 'mcq': q['options'] = [dict(o, ok=(k == 0)) for k, o in enumerate(q['options'])]
    pg.route('**/content/demo/stage8-unit01.tests.json', lambda r: r.fulfill(status=200, content_type='application/json', body=json.dumps({'unit': 'stage8-unit01', 'pass': U.get('pass', 0.7), 'papers': {'A': U['A'], 'B': U['B']}})))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'eut@example.com',password:'password123',name:'Eve Unit',birthYear:2013,grade:'Year 8',stage:8,country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.enrol(8, '0'); await Core.switchStage(8); await Core.switchUnit(1); location.hash='test'; })()""")
    pg.wait_for_selector('#startTest', timeout=15000); pg.click('#startTest'); pg.wait_for_selector('#pcSheet', timeout=15000); pg.wait_for_timeout(600)
    os.makedirs('/tmp/align-shots', exist_ok=True); pg.screenshot(path='/tmp/align-shots/eut-room.png'); n = pg.evaluate("Core.C.tests.A.length")
    g = pg.evaluate("[...document.querySelectorAll('#pcSheet .pcq')].map(x => x.querySelectorAll('.pcpart').length)"); nq = len({q.get('ctx') or q['id'] for q in U['A']})
    ok(sum(g) == n and len(g) == nq and max(g) > 1 and pg.inner_text('#sub .exam-badge') == 'UNIT TEST' and 'UNIT TEST' in pg.inner_text('.pccover'), f'E1 the Unit Test opens in the Check Progress room, UNIT TEST badge: {n} questions of the bank stand as {len(g)} questions, those about one text as its parts {g}')
    ok(pg.evaluate("[...document.querySelectorAll('#pcSheet .pcq')].filter(x => x.querySelectorAll('.pcpart').length > 1).every(x => x.querySelectorAll('.qctx').length === 1)"), 'E1b the shared text stands once above its parts')
    ok(pg.locator('#pcSheet .pcmk').count() == n and pg.locator('#examClock').count() == 1, 'E2 marks [n] on every question and the clock')
    pg.click('#pcTools'); pg.wait_for_timeout(200)
    ok(pg.locator('#pcPeriodic').count() == 1 and pg.locator('#pcCalcBtn').count() == 0 and pg.locator('#pcQuitTop').count() == 0, 'E3 Science: Periodic Table, no calculator, no "leave and delete"')
    pg.keyboard.press('Escape')
    for q in (1, 2): pg.locator(f'#pcq{q} button.opt').first.click(); pg.wait_for_timeout(150)
    pg.locator('#pcq3 .pcsave').click(); pg.wait_for_timeout(200)
    d1 = pg.evaluate(DRAFT)
    ok(d1 and d1['n'] == 2 and pg.locator('#pcq3 .pcsave.on').count() == 1, f'E4 two answers autosaved in the unit-test draft, question 3 saved for later ({d1})')
    pg.goto(BASE + '#home'); pg.wait_for_timeout(2500)   # a reload (without the ?reset=1 of the first visit); sign in again if the preview asks
    pg.evaluate("(async()=>{ if (!AtomicApp.st) { await Backend.signIn({email:'eut@example.com',password:'password123'}); } await Core.boot(Core.C); await Core.switchStage(8); await Core.switchUnit(1); location.hash='x'; location.hash='test'; })()"); pg.wait_for_selector('#startTest', timeout=15000)
    ok(pg.locator('#draftNote').count() == 1, 'E5 after a reload the paper is still running')
    pg.wait_for_timeout(9000)   # the start call calls a sitting 'fresh' (new) for its first 10 s (backend.js startTest), which clears a draft: a real return comes later
    pg.click('#startTest'); pg.wait_for_selector('#pcSheet', timeout=15000); pg.wait_for_timeout(600)
    d2 = pg.evaluate(DRAFT)
    ok(d2['n'] == d1['n'] and abs(d2['deadline'] - d1['deadline']) < 1000 and pg.locator('#pcSheet button.opt.on, #pcSheet button.opt.sel, #pcSheet button.opt[aria-pressed=true]').count() >= 2 and pg.locator('#pcq3 .pcsave.on').count() == 1, f'E6 same answers, deadline and saved question after the reload ({d2})')
    pg.evaluate("""(async()=>{ const st = AtomicApp.st; Core.C.sections.forEach(s => { const v = Core.vstate(st, s.id); s.stops.forEach(x => v.stops[x.id] = { done: true, ok: true, tries: 1 }); v.completed = true;
      s.req.forEach(q => st.items[q.id] = { done: true, ok: true, tries: 1, score: 1 }); }); Core.persist(); await Core.flush(); })()""")   # the preview server checks the unit is finished before it marks
    if pg.locator('#backToExam').count(): pg.click('#backToExam'); pg.wait_for_timeout(200)   # reopening the paper counts as leaving once (warning 1 of 2)
    pg.click('#submitTest'); pg.wait_for_timeout(300); pg.locator('.modal .btn.primary').last.click(); pg.wait_for_timeout(3500)
    ok(pg.evaluate('location.hash') == '#result' and pg.locator('#history tr').count() >= 2 and pg.evaluate(DRAFT) is None, 'E7 hand-in: Core.submitTest → attempts, the result page lists the attempt, the draft is gone')
    if not pg.evaluate("document.querySelector('details.card').open"): pg.locator('details.card summary').first.click()   # opened by itself when something was wrong
    pg.wait_for_timeout(400)
    sol = pg.inner_text('details.card')
    ok('Your answer:' in sol and re.search(r'\d/\d mark', sol), 'E8 solutions show the mark, the answer and the learner\'s own answer')
    heads = pg.locator('details.card .chrevh b').all_inner_texts(); ok(any('(a)' in h for h in heads) and any('(b)' in h for h in heads), f'E8b the solutions use the numbers of the paper {heads[:3]}')
    # Maths: calculator follows the unit's calc flag (default off)
    pg.evaluate("(async()=>{ await Core.switchStage(17); await Core.switchUnit(2); location.hash='x'; location.hash='test'; })()"); pg.wait_for_selector('#startTest', timeout=15000); pg.click('#startTest'); pg.wait_for_selector('#pcSheet', timeout=15000); pg.wait_for_timeout(500)
    pg.click('#pcTools'); pg.wait_for_timeout(200)
    ok(pg.locator('#pcCalcBtn[disabled]').count() == 1 and pg.locator('#pcPeriodic').count() == 0 and pg.get_attribute('#pcSheet', 'data-maths') == '1', 'E9 Maths Unit Test: calculator not allowed, no Periodic Table, maths typeset')
    ok(not errs, 'E10 no page errors ' + '; '.join(errs[:2]))
    b.close()
print(f"\n{sum(1 for l in LOG if l.startswith('PASS'))}/{len(LOG)} passed"); sys.exit(0 if all(l.startswith('PASS') for l in LOG) else 1)
