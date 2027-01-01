"""Unit Test print view (owner 21 Dec: learners may print the Unit Test and do it on paper, like a worksheet).
Maths 9 Unit 10: no download before the learner has sat the paper (owner 21 Dec); after an attempt the intro card links to #utprint; the print view shows every question of the paper, the UNIT TEST front page,
no answer keys, and the print stylesheet hides the site. Run: cd web && python3 -m http.server 8765, then python3 tests/e2e_ut_print.py"""
import os, json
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
    # a page that was open while the questions changed: the server does not know its version, so it takes the new questions before the clock starts; an admin's own wording may differ for good and keeps nobody out (AB-LIVE-SITTING-01)
    for known, calls in [(True, 2), (False, 3)]:
        if not known: pg.goto('about:blank'); pg.goto(BASE + '#test'); pg.wait_for_selector('#startTest', timeout=15000)
        F = pg.evaluate("TestRules.nextForm(AtomicApp.st.test.attempts.length)"); new = json.load(open(os.path.join(os.path.dirname(__file__), '../web/content/stage19-unit10.json'), encoding='utf8')); new['tests'][F][0]['prompt'] = f'This question of Paper {F} is new today.'
        pg.route('**/content/stage19-unit10.json*', lambda r, _, new=new: r.fulfill(json=new))
        pg.evaluate("""([P, known]) => { const mine = TestRules.paperRev(P); window.REVS = []; Backend.startTest = async b => { REVS.push(b.rev); if (b.rev && !(known && b.rev === mine)) throw Object.assign(new Error('paper_changed'), { code: 'paper_changed' });
          const t = Date.now(); return { startedAt: new Date(t).toISOString(), minutes: 45, deadline: new Date(t + 27e5).toISOString(), now: new Date(t).toISOString(), fresh: true }; }; }""", [new['tests'][F], known])
        pg.click('#startTest'); pg.wait_for_selector('body.exam-mode', timeout=15000); pg.wait_for_timeout(500); revs = pg.evaluate('REVS')
        ok(f'This question of Paper {F} is new today.' in pg.inner_text('body') and len(revs) == calls and bool(revs[0]), f'P8 questions that changed while the page was open are taken before the clock starts ({"then page and server agree" if known else "page and server never agree"}; {len(revs)} calls)')
        pg.evaluate("F => { delete AtomicApp.st.test.drafts[F]; Core.persist(); return Core.flush(); }", F); pg.unroute('**/content/stage19-unit10.json*')
    # the new questions do not come (no network): nothing starts with the old ones
    pg.goto('about:blank'); pg.goto(BASE + '#test'); pg.wait_for_selector('#startTest', timeout=15000); pg.route('**/content/stage19-unit10.json*', lambda r: r.abort())
    pg.evaluate("() => { window.REVS = []; Backend.startTest = async b => { REVS.push(b.rev); throw Object.assign(new Error('paper_changed'), { code: 'paper_changed' }); }; }"); pg.click('#startTest'); pg.wait_for_timeout(1500)
    ok(pg.evaluate('REVS.length') == 1 and not pg.evaluate("document.body.classList.contains('exam-mode')") and 'Please reload the page' in pg.inner_text('body'), 'P9 without the new questions the paper stays shut, and the page says what to do')
    ok(not errs, f'P7 no page errors {errs[:3]}')
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); raise SystemExit(1 if fails else 0)
