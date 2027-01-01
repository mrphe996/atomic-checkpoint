"""Unit Test print view (owner 21 Dec: learners may print the Unit Test and do it on paper, like a worksheet).
Maths 9 Unit 10: no download before the learner has sat the paper (owner 21 Dec); after an attempt the intro card links to #utprint; the print view shows every question of the paper, the UNIT TEST front page,
no answer keys, and the print stylesheet hides the site. Run: cd web && python3 -m http.server 8765, then python3 tests/e2e_ut_print.py"""
import os
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1280, 'height': 900}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'utp@example.com',password:'password123',name:'Una Print',birthYear:2012,grade:'Year 9',stage:19,country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.enrol(19, '0'); await Core.switchStage(19); await Core.switchUnit(10); location.hash='test'; })()""")
    pg.wait_for_selector('#startTest', timeout=15000)
    ok(pg.locator('#utPrint').count() == 0, 'P0 no download before the paper has been sat')
    pg.evaluate("location.hash='utprint'"); pg.wait_for_selector('#startTest', timeout=15000)
    ok(pg.locator('#pcPrintGo').count() == 0, 'P0b #utprint before an attempt goes back to the test intro')
    # the demo backend keeps its own lesson locks, so stand in for a marked sitting of Paper A (the gate under test is the app's)
    pg.evaluate("(() => { const fake = [{ id: 'utp1', n: 1, form: 'A', status: 'final', score: 10, max: 30, pct: 33, passed: false, per: {}, byObj: {}, weak: [], remed: [] }]; AtomicApp.st.test.attempts = fake.slice(); Backend.attempts = async () => fake.slice(); location.hash='home'; setTimeout(() => location.hash='test', 200); })()")
    pg.wait_for_timeout(1500); pg.wait_for_selector('#utPrint', timeout=15000)
    ok('Paper A' in pg.inner_text('#utPrint'), 'P1 after sitting Paper A the intro links to "Download Paper A (PDF)"')
    pg.evaluate("location.hash='result'"); pg.wait_for_timeout(800)
    ok(pg.locator('#utPrint').count() == 1, 'P1b the results page links to the paper just sat')
    pg.evaluate("location.hash='test'"); pg.wait_for_selector('#utPrint', timeout=15000)
    pg.click('#utPrint'); pg.wait_for_selector('#pcPrintGo', timeout=15000); pg.wait_for_timeout(800)
    n = pg.evaluate("Core.C.tests.A.length")
    ok(pg.locator('.pcprint .pcq').count() == n, f'P2 every question of Paper A is on the printed paper ({pg.locator(".pcprint .pcq").count()}/{n})')
    front = pg.inner_text('.pcprint')
    ok('UNIT TEST' in front and 'Unit 10' in front and 'Progress Check' not in front, 'P3 front page says UNIT TEST and the unit, not Progress Check')
    ok('distance–time graph' in front, 'P4 the new M9 U10 Aq20 wording is on the paper')
    want = pg.evaluate("Core.C.tests.A.filter(q => q.type === 'mcq').length"); got = pg.locator('.pcprint .pcq[data-type=mcq] .cd-opts').count()
    ok(want > 0 and got == want, f'P4b every multiple-choice question prints its options ({got}/{want})')
    ok(pg.evaluate("""(() => { const Q = Core.C.tests.A.filter(q => q.type === 'mcq'), plain = Q.filter(q => q.options.every(o => /^[A-Za-z ,.]+$/.test(o.t))), file = q => q.options.map(o => o.t).join('|'), want = q => GradeCore.optOrder(q, 'p' + q.id).map(i => q.options[i].t).join('|');
      const paper = q => [...document.querySelectorAll(`.pcprint .pcq[data-qid="${q.id}"] .cd-opts li`)].map(li => li.textContent.slice(1)).join('|'); return plain.length > 1 && plain.every(q => paper(q) === want(q)) && Q.some(q => want(q) !== file(q)); })()"""), 'P4e the options are mixed on paper as on the screen (OPT-ORDER-01)')
    figs = pg.evaluate("Core.C.tests.A.filter(q => q.fig).length"); drawn = pg.locator('.pcprint .cd-fig svg').count()
    ok(drawn >= figs, f'P4c every figure is drawn ({drawn}/{figs})')
    ok(pg.locator('.pcprint .pcq[data-type=grid] table').count() == pg.evaluate("Core.C.tests.A.filter(q => q.type === 'grid').length"), 'P4d grid questions print as a table to tick')
    leak = pg.evaluate("""JSON.stringify(Core.C.tests.A).match(/"(ok|answer|model|rubric|ans)":/)""")
    ok(not leak, 'P5 the public paper has no answer keys')
    pg.emulate_media(media='print'); pg.evaluate("document.body.classList.add('pc-print')"); pg.wait_for_timeout(300)
    ok(pg.locator('.pcprintbar').is_hidden() and pg.locator('.top').first.is_hidden(), 'P6 printing hides the site bar and the print buttons')
    os.makedirs('/tmp/align-shots', exist_ok=True); pg.pdf(path='/tmp/align-shots/ut-print.pdf', format='A4', print_background=True)
    pg.evaluate("document.body.classList.remove('pc-print')"); pg.emulate_media(media='screen')
    pg.goto(BASE + '#test'); pg.wait_for_selector('#startTest', timeout=15000)
    # the server marks other questions than the page shows (they changed while it was open, or since the sitting began): the page takes those first, then the clock starts or goes on with the answers that are there (AB-LIVE-SITTING-02)
    F = pg.evaluate("TestRules.nextForm(AtomicApp.st.test.attempts.length)"); P = pg.evaluate("F => Core.C.tests[F]", F); P[0]['prompt'] = new = f'This question of Paper {F} is new today.'; t0 = pg.evaluate('Date.now()')
    SERVER = """([P, t0]) => { window.REVS = []; Backend.startTest = async b => { REVS.push(b.rev); if (b.rev !== TestRules.paperRev(P)) throw Object.assign(new Error('paper_changed'), { code: 'paper_changed', paper: P });
      return { startedAt: new Date(t0).toISOString(), minutes: 45, deadline: new Date(t0 + 27e5).toISOString(), now: new Date().toISOString(), fresh: Date.now() - t0 < 10000 }; }; }"""
    for loaded in (False, True):
        if loaded: pg.goto('about:blank'); pg.goto(BASE + '#test'); pg.wait_for_selector('#startTest', timeout=15000)
        pg.evaluate(SERVER, [P, t0]); pg.click('#startTest'); pg.wait_for_selector('body.exam-mode', timeout=15000); pg.wait_for_timeout(500); revs = pg.evaluate('REVS'); draft = pg.evaluate('F => AtomicApp.st.test.drafts[F]', F)
        ok(new in pg.inner_text('body') and len(revs) == 2 and bool(revs[0]) and revs[0] != revs[1] and abs(draft['at'] - t0) < 1000 and (draft['answers'] == {P[1]['id']: 'mine'} if loaded else not draft['answers']), f'P8 the questions of the server {"come back when the page is loaded again in the middle of the sitting, with the same clock and the answers" if loaded else "are taken before the clock starts"}')
        pg.evaluate("([F, id]) => { AtomicApp.st.test.drafts[F].answers = { [id]: 'mine' }; Core.persist(); return Core.flush(); }", [F, P[1]['id']])
    pg.evaluate("F => { delete AtomicApp.st.test.drafts[F]; Core.persist(); return Core.flush(); }", F)
    # a server that only says no: nothing starts with questions that are not the ones marked
    pg.goto('about:blank'); pg.goto(BASE + '#test'); pg.wait_for_selector('#startTest', timeout=15000)
    pg.evaluate("() => { window.REVS = []; Backend.startTest = async b => { REVS.push(b.rev); throw Object.assign(new Error('paper_changed'), { code: 'paper_changed' }); }; }"); pg.click('#startTest'); pg.wait_for_timeout(1500)
    ok(pg.evaluate('REVS.length') == 1 and not pg.evaluate("document.body.classList.contains('exam-mode')") and 'Please reload the page' in pg.inner_text('body'), 'P9 without the questions of the server the paper stays shut, and the page says what to do')
    # a question was replaced after the paper had been marked: the results do not show today's words with the answer of that day (AB-HISTORY-REV-01)
    pg.goto('about:blank'); pg.goto(BASE + '#home'); pg.wait_for_function('window.AtomicApp && AtomicApp.st && Core.C && Core.C.tests', timeout=15000)
    pg.evaluate("""() => { const Q = Core.C.tests.A, per = Object.fromEntries(Q.map((q, i) => [q.id, { pts: i < 9 ? 0 : q.pts, max: q.pts, v: i ? TestRules.oneRev(q) : 'old' }]));
      per.x1u01q99 = { pts: 1, max: 2, v: 'gone', obj: 'O1' };   // a question that stands in no paper any more
      const fake = [{ id: 'utp1', n: 1, ts: Date.now(), form: 'A', status: 'final', score: 15, max: 30, pct: 50, passed: false, per, answers: Object.fromEntries(Q.map(q => [q.id, q.type === 'mcq' ? 0 : ''])), byObj: {}, weak: [], remed: [] }]; AtomicApp.st.test.attempts = fake; Backend.attempts = async () => fake.slice(); location.hash = 'result'; }""")
    pg.wait_for_selector('.sol.chrev', state='attached', timeout=15000); T = pg.evaluate("[...document.querySelectorAll('.sol.chrev')].map(c => [c.dataset.id, c.textContent])"); A = pg.evaluate('Core.C.tests.A.map(q => [q.id, q.prompt])')
    ok(len(T) == len(A) + 1 and all('has been changed since' in t and 'Your answer' not in t for t in (T[0][1], T[-1][1])) and '0/' in T[0][1] and '1/2' in T[-1][1] and not any('has been changed since' in t for _, t in T[1:-1]) and all('Your answer' in t for _, t in T[1:-1]), f'P10 the results say which question was replaced since or is gone, with its mark; the {len(T) - 2} others show the words and the answer')
    ok(not errs, f'P7 no page errors {errs[:3]}')
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); raise SystemExit(1 if fails else 0)
