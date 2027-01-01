"""The tests of Stages 7–9 in the approved look (UX-TESTS79-01, 1 Jan 2027): lists, start page, exam room, results, review questions, Maths Challenge, class test. One browser.
Y one yellow button at most on a screen, and it is the right one; N nothing is lost: every link and id of before; M a paper that is done shows its mark, what is the same for all papers stands once;
S the start page names what the room has and Start is on the first screen; L the looks of tests/e2e_look.py (44 px, contrast, width, names cut); O Stages 1–6 keep their look.
Keys are made up (tests/_standin_keys.mjs), the paper is the fixture of the tests. Usage: BASE=http://localhost:8765/ python3 tests/e2e_tests79.py"""
import json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, 'tests'))
from playwright.sync_api import sync_playwright
from _nostory import nostory, at, testkeys
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
LOOK = re.search(r'LOOK = r"""(.*?)"""', open(os.path.join(ROOT, 'tests/e2e_look.py'), encoding='utf-8').read(), re.S)[1]
P = json.loads(subprocess.run(['node', '-e', "process.stdout.write(JSON.stringify(require('./shared/paper-core.js').parse(require('fs').readFileSync('tests/fixtures/sci7-zz-p1.paper.txt', 'utf8'))))"], cwd=ROOT, check=True, capture_output=True, text=True).stdout)
IDS = [(f'sci7-{s.lower()}-p{n}', s, n) for s in 'ABF' for n in (1, 2)]; CARDS = [{'id': i, 'subject': 'Science', 'level': 'hard' if s == 'F' else 'normal', 'stage': 7, 'number': n, 'title': f'Science · Stage 7 · Set {s} · Paper {n}', 'minutes': 45, 'max': 20, 'set_code': s} for i, s, n in IDS]
SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 200"><rect width="300" height="200" fill="#8CC5A0"/></svg>'
SIGNUP = "async t => { await Backend.signUp({ email: 't79@example.com', password: 'password123', name: 'Tess', birthYear: 2013, grade: 'Year 7', stage: 7, country: 'VN', schoolOther: 'Camday', tester: t }); await Core.boot(Core.C); if (!t) { Backend.devMultiStage(Core.cur().id); await Core.enrol(7, '0'); await Core.switchStage(7); } }"
# Units 1–3 are finished, the test of Unit 1 is passed, the one of Unit 2 is not
WORK = """async () => { const right = { done: true, ok: true, tries: 1, score: 1 }, lid = Core.cur().id;
  for (const n of [1, 2, 3]) { const u = Core.unitId(n), C = await (await fetch(`content/${u}.json`)).json(), s = { video: {}, items: {}, exp: { done: true } }; C.sections.forEach(x => { s.video[x.id] = { completed: true, stops: Object.fromEntries(x.stops.map(k => [k.id, right])) }; x.req.forEach(q => { s.items[q.id] = right; }); }); await Backend.saveProgress(lid, u, s); }
  await Core.selectLearner(lid); await Core.switchStage(7);
  for (const [n, good] of [[1, 1], [2, 0]]) { await Core.switchUnit(n); const K = (await (await fetch(`content/demo/${Core.UNIT}.tests.json`)).json()).papers.A, A = {}; K.forEach(q => { if (q.type === 'mcq') A[q.id] = q.options.findIndex(o => !!o.ok === !!good); else if (good) A[q.id] = q.type === 'num' ? { v: String(q.answer), u: q.unit } : q.type === 'explain' ? q.model : null; });
    const c = await Core.startClock(Core.UNIT, 'A'); await Core.submitTest(Core.cur(), 'A', A, 'k' + n, { at: c.at }); await Core.flush(); } }"""
PAPER = "async id => { const l = Core.cur().id, c = await Backend.paper('start', { id, learnerId: l }); await Backend.paper('submit', { id, learnerId: l, answers: {}, clientKey: id, meta: { at: Date.parse(c.startedAt) } }); }"
YELLOW = """() => { const y = e => { const m = getComputedStyle(e).backgroundColor.match(/[\\d.]+/g).map(Number); return (m[3] === undefined || m[3] > .5) && m[0] > 225 && m[1] > 190 && m[2] < 150; }, w = document.querySelector('.modal-bg') || document;
  return [...w.querySelectorAll('#sub :is(a,button), #main :is(a,button), .modal :is(a,button)')].filter(e => e.checkVisibility() && !e.closest('#stageSwitch,.pcsheet') && y(e)).map(e => e.id || e.innerText.replace(/\\s+/g, ' ').trim()); }"""
HREFS = "() => [...document.querySelectorAll('#main a[href]')].map(a => a.getAttribute('href'))"
CTEST = "() => { Backend.myHomework = async () => { const C = await (await fetch('content/stage7-unit01.json')).json(); return [{ id: 't1', course: 7, unit: 1, title: 'Words quiz', due: '2099-01-09', qids: C.sections.flatMap(s => s.req).filter(q => q.type === 'mcq').slice(0, 3).map(q => q.id) }]; }; }"
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); state = ses = None
    for w, h in ((390, 844), (1440, 900)):
        phone = w < 700; ctx = b.new_context(viewport={'width': w, 'height': h}, is_mobile=phone, has_touch=phone, reduced_motion='reduce', storage_state=state); pg = nostory(ctx.new_page()); pg.on('pageerror', lambda e: errs.append(str(e)[:160])); tag = f'{w} px'
        for u in (1, 2, 3): testkeys(pg, f'stage7-unit0{u}')
        pg.route('**/content/demo/papers/index.json', lambda r: r.fulfill(json=CARDS)); pg.route('**/content/demo/papers/sci7-*.json', lambda r: r.fulfill(json=P | {'id': r.request.url.split('/')[-1][:-5]})); pg.route('**/media/papers/sci7-*/*', lambda r: r.fulfill(content_type='image/svg+xml', body=SVG))
        if ses: pg.add_init_script("(s => { try { for (const k in s) if (!sessionStorage.getItem(k)) sessionStorage.setItem(k, s[k]); } catch (e) { } })(%s)" % ses)
        pg.goto(BASE + ('' if state else '?reset=1')); pg.wait_for_function('window.Core && Core.C && window.AtomicApp'); pg.wait_for_timeout(700)
        if not state: pg.evaluate(SIGNUP, False); pg.wait_for_timeout(900); pg.evaluate(WORK); pg.evaluate(PAPER, 'sci7-a-p1'); state = ctx.storage_state(); ses = pg.evaluate('JSON.stringify({ ...sessionStorage })')
        pg.evaluate(CTEST); look = []
        def go(r, sel, unit=0):
            if unit: pg.evaluate(f'Core.switchUnit({unit})'); pg.wait_for_timeout(250)
            pg.evaluate("r => { location.hash = 'x'; location.hash = r; }", r); pg.wait_for_selector(sel, timeout=15000); pg.wait_for_timeout(450); pg.evaluate("document.querySelectorAll('.toast,.xptoast,.lvtoast,.confetti').forEach(e => e.remove())")
        def yellow(what, want, more=()): look.extend(f'{what}: {x}' for x in pg.evaluate(LOOK, [phone, True, ''])); y, hr = pg.evaluate(YELLOW), pg.evaluate(HREFS); lost = [x for x in more if x not in hr and not pg.query_selector(x if x[0] == '.' else '#' + x.lstrip('#'))]; ok(y == want and not lost, f'[{tag}] Y {what}: one yellow button {y}' + (f', lost: {lost}' if lost else ''))
        # the lists
        go('tests', '#testsTable .trow'); rows = pg.eval_on_selector_all('#testsTable .trow', "l => l.map(r => r.innerText.replace(/\\s+/g, ' ').trim())"); yellow('#tests', ['Review'], ['testsSummary', 'openPc'])
        ok(len(rows) == 14 and pg.locator('#testsTable [data-unit]').count() == 14 and re.search(r'^1 .*Passed · \d+\.\d% Results$', rows[0]) and rows[2].endswith('Start') and all(r.endswith('How to open it') for r in rows[3:]), f'[{tag}] M1 14 units in a list, the passed one with its mark ({rows[0]} | {rows[1]} | {rows[2]} | {rows[3]})')
        pg.click('#testsTable .cur button'); pg.wait_for_selector('#remCount'); ok(pg.evaluate('location.hash') == '#remedial', f'[{tag}] Y The yellow button leads to the review questions of Unit 2'); yellow('#remedial', ['Check answer'], ['remHead', 'nextPart', 'prevPart'])
        pg.evaluate("() => { const o = document.querySelector('.qcard:not([hidden])'); [0, 1].forEach(() => { const x = o.querySelector('.opt:not(:disabled):not(.sel)'), c = [...o.querySelectorAll('.qacts .primary')][0]; if (x) x.click(); if (c) c.click(); }); }"); pg.wait_for_timeout(600)
        if pg.locator('nav.fqs .cur').get_attribute('class') != 'fq cur': ok(pg.evaluate(YELLOW) == ['nextPart'], f'[{tag}] Y The question is done: now the next one is yellow {pg.evaluate(YELLOW)}')
        every = [f'#pcx-{i}' for i, _, _ in IDS] + [f'#pcd-{i}' for i, _, _ in IDS] + ['#pcms-sci7-a-p1', '#pcr-sci7-a-p1']
        go('pc-7', '#pcList .pcc'); yellow('#pc-7', ['Paper 2 Start test'], every + ['pcHistory']); t = pg.inner_text('#pcList'); done = pg.inner_text('#pcList .pcc.sat .pccgo')
        ok(re.sub(r'\s+', ' ', done) == 'Paper 1 0/20' and t.count('Start test') == 5 and 'min' not in t and pg.inner_text('.pctoolbar').count('45 minutes each · 20 marks each') == 1, f'[{tag}] M2 The paper that is done shows its mark ({done!r}), time and marks stand once above the sets')
        pg.click('.pctabs button:has-text("Hard")'); ok(pg.locator('.pcset:visible').count() == 1 and pg.evaluate(YELLOW) == ['Paper 1 Start test'], f'[{tag}] Y The filter Hard leaves Set F, its first paper is yellow')
        # the way into a paper
        for r, unit, more in (('test', 3, ['examSecs']), ('pcx-sci7-a-p2', 0, [])):
            go(r, '#startTest', unit); yellow('#' + r, ['startTest'], more); t = pg.inner_text('.exintro'); y = pg.evaluate("document.querySelector('#startTest').getBoundingClientRect().bottom"); ok(y <= h and all(x in t for x in ('questions', 'marks', '45 min time allowed', 'to pass', 'Save for later', 'Exam conditions', 'Marking')) and 'Flag' not in t, f'[{tag}] S {r}: the facts, the four rules, Start on the first screen ({y:.0f} of {h} px)')
        pg.click('#startTest'); pg.wait_for_selector('#pcSheet'); pg.wait_for_timeout(400); n = pg.locator('nav.fqs .fq').count(); first = pg.evaluate(YELLOW)
        if phone: pg.locator('nav.fqs .fq').nth(n - 1).click()
        ok((first, pg.evaluate(YELLOW)) == ((['nextPart'] if phone else ['submitTest']), ['submitTest']) and pg.locator('.exam-badge').is_hidden() and pg.locator('.pcsave').count() == 12, f'[{tag}] Y The exam room: {first}, at the last question the hand-in')
        pg.evaluate("AtomicTheme.setMode('dark')"); pg.wait_for_timeout(200); g = pg.evaluate("() => { const s = getComputedStyle(document.querySelector('#pcTools')), L = c => c.match(/[\\d.]+/g).slice(0, 3).reduce((t, v) => t + +v, 0) / 3; return Math.round(Math.abs(L(s.color) - L(s.backgroundColor))); }"); pg.evaluate("AtomicTheme.setMode('light')"); ok(g > 120, f'[{tag}] L In the dark the drawing on the button Tools can be seen ({g} of 255 apart)')
        pg.click('#submitTest'); pg.wait_for_selector('.modal .btn.primary'); ok(pg.evaluate(YELLOW) == ['Hand in'] and 'Go back' in pg.inner_text('.modal'), f'[{tag}] Y The window before the hand-in: Hand in is yellow, Go back is there'); pg.wait_for_timeout(450); pg.click('.modal .btn.primary'); pg.wait_for_selector('#pcScore'); pg.wait_for_timeout(500)
        yellow('the page after a paper', ['Sit this paper again'], ['#tests', '#pc-7', '#pcd-sci7-a-p2', '#pcms-sci7-a-p2', '#pcx-sci7-a-p2', 'pcSheet', 'nextPart']); ok(pg.locator('h1').count() == 1 and pg.inner_text('h1').startswith('0/20'), f'[{tag}] M3 The mark is the heading of the page ({pg.inner_text("h1")!r})')
        # the page after a Unit Test
        go('result', '#afterTest', 2); yellow('#result, not passed', ['goRemedial'], ['reviewWrong', 'utPrint', 'history', 'weakAll']); ok(re.match(r'\d+/30', pg.inner_text('h1')) and 'you need above 70%' in pg.inner_text('.rescard') and pg.locator('.wk:visible button').count() == 4 and pg.locator('.chrev:visible .opt.wrong').count() == 1, f'[{tag}] M4 The mark, one sentence, where the marks were lost, the first mistake ({pg.inner_text("h1")!r})')
        go('result', '#afterTest', 1); yellow('#result, passed', pg.evaluate("document.querySelector('#reviewWrong') ? ['reviewWrong'] : []"), ['#cert', 'utPrint', 'history'])
        if not phone: ok(not look, f'[{tag}] L An eye over these screens: {len(look)} faults {look[:6]}'); ctx.close(); continue
        # Maths Challenge, a class test
        go('challenge', '.chfolder'); yellow('#challenge', [], [f'#chl-{x}' for x in ('primary', 'junior', 'inter', 'kangaroo', 'olympiad')]); go('chl-junior', '.chpaper'); yellow('#chl-junior', ['chSit-junior-01'], [f'#ch{k}-junior-0{n}' for k in 'xp' for n in range(1, 7)]); go('chx-junior-02', '#startTest'); t = pg.inner_text('.exintro'); ok('30% for an award' in t and 'Flag and come back' in t and t.count('Marking') == 1, f'[{tag}] S A competition has no pass mark: 30% for an award'); yellow('#chx-junior-02', ['startTest'])
        go('ctest-t1', '.qcard'); yellow('a class test', pg.evaluate("document.querySelector('#ctestResult') ? ['Back to the dashboard'] : ['Check answer']"), ['ctestHead'])
        pg.evaluate("async () => { const l = await Backend.myHomework(); l.forEach(x => { x.qids = x.qids.slice(0, 1); }); Backend.myHomework = async () => l; }"); go('ctest-t1', '.qcard')
        ok(pg.locator('.qcard').count() == 1 and pg.locator('.qset .qcard.qsides > .qask').count() == 1, f'[{tag}] L A set with one question only has the same card: the question on one side, the answers on the other')
        ok(not look, f'[{tag}] L A finger and an eye over these screens: {len(look)} faults {look[:6]}'); ctx.close()
    # Stages 1–6 keep their look
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, reduced_motion='reduce'); pg = nostory(ctx.new_page()); pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Core && Core.C'); pg.evaluate(SIGNUP, True); pg.evaluate("(async () => { await Core.switchStage(4); await Core.switchUnit(1); })()"); pg.wait_for_timeout(900); old = []
    for r, sel in (('tests', '.trow .pbar.mini, .trow .status'), ('test', '.exintro > .exstats .exi'), ('pc-4', '.pcgrid .pcchead'), ('challenge', '.chfolder')): pg.evaluate("r => { location.hash = 'x'; location.hash = r; }", r); pg.wait_for_selector(sel, state='attached', timeout=15000); old.append(pg.locator('.s79, .qset, .pcset, .trow.cur').count())
    ok(old == [0, 0, 0, 0], f'O Stage 4: the lists, the start page and Maths Challenge as before {old}'); ok(not errs, f'E No page error {errs[:3]}'); b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(f'{len(LOG) - len(bad)}/{len(LOG)} passed'); sys.exit(bool(bad))
