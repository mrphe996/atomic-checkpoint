"""Tests & exams (#tests): "Ready to take" stands only where the Unit Test itself opens (one rule for page, start and hand-in, Codex 25 Dec 2026, part 4),
and a question that gives no XP promises none; the badge on a pause question is what it gives (10, or 5 after a second try).
Science 8: Unit 1 Core questions only, Unit 2 without the unit experiment, Unit 3 all done, Unit 4 nothing; ESL 6 Unit 1 all done (no experiment there).
Run: node tools/dev-server.mjs, then python3 tests/e2e_tests_hub.py"""
import os, re, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
SAVE = """async ([stage, n, core, film, exp]) => { const u = `stage${stage}-unit0${n}`, C = await (await fetch(`content/${u}.json`)).json(), right = { done: true, ok: true, tries: 1, score: 1 };
  const s = { video: {}, items: {} }; for (const x of C.sections) { if (film) s.video[x.id] = { completed: true, stops: Object.fromEntries(x.stops.map(k => [k.id, right])) }; if (core) for (const q of x.req) s.items[q.id] = right; }
  if (exp) s.exp = { done: true }; await Backend.saveProgress(Core.cur().id, u, s); }"""
ROWS = "[...document.querySelectorAll('#testsTable .trow:not(.h)')].map(r => [r.querySelector('.status, .tready').innerText.replace(/\\s+/g, ' ').trim(), r.querySelector('button').innerText.trim().split(' ')[0]])"   # the first word of the button: Start, Results, Review or How ("How to open it")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 390, 'height': 844} if os.environ.get('PHONE') else {'width': 1280, 'height': 900}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    def go(h, w=700): pg.evaluate(f"location.hash='x'; location.hash='{h}'"); pg.wait_for_timeout(w)
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'hub@example.com',password:'password123',name:'Hana Hub',birthYear:2013,grade:'Year 8',stage:8,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); Backend.devMultiStage(Core.cur().id); await Core.enrol(8,'0'); await Core.enrol(26,'0'); await Core.switchStage(8); })()"""); pg.wait_for_timeout(2500)
    for a in ([8, 1, 1, 0, 0], [8, 2, 1, 1, 0], [8, 3, 1, 1, 1], [26, 1, 1, 1, 0]): pg.evaluate(SAVE, a)
    lid = pg.evaluate('Core.cur().id')
    def hub(stage): pg.evaluate(f"(async()=>{{ await Core.selectLearner('{lid}'); await Core.switchStage({stage}); }})()"); pg.wait_for_timeout(1500); go('tests', 1500); return pg.evaluate(ROWS)
    rows = hub(8); print('   ', rows[:4])
    ok(rows[0][1] == 'How' and 'Ready' not in rows[0][0] and re.search(r'lesson', rows[0][0]), f'H1 only the Core questions are done: not ready, the lessons are named ({rows[0][0]})')
    ok(rows[1][1] == 'How' and 'Ready' not in rows[1][0] and 'experiment' in rows[1][0], f'H2 all but the unit experiment: not ready, the experiment is named ({rows[1][0]})')
    ok(rows[2] == ['Ready to take', 'Start'], f'H3 lessons, Core questions and experiment done: ready ({rows[2]})')
    ok(rows[3][1] == 'How' and rows[3][0].startswith('0/'), f'H4 nothing done: the bar of the Core questions ({rows[3][0]})')
    states = []
    for n in range(1, 5): pg.evaluate(f'(async()=>{{ await Core.switchUnit({n}); }})()'); pg.wait_for_timeout(500); states.append(pg.evaluate('Core.testState(Core.cur()).state'))
    ok([s == 'ready' for s in states] == [r[1] == 'Start' for r in rows[:4]], f'H5 the list says the same as the Unit Test page of each unit ({states})')
    ok(hub(26)[0] == ['Ready to take', 'Start'], 'H6 ESL has no unit experiment: ready without one')
    # papers handed in before (independent check, 25 Dec 2026): Unit 5 waits for marking, 6 failed with its review to do, 7 failed and reviewed, 8 sat before the experiments came and never did one
    for n, exp in ((5, 1), (6, 1), (7, 1), (8, 0)): pg.evaluate(SAVE, [8, n, 1, 1, exp])
    pg.evaluate("""async ([lid, papers]) => { await Core.flush(); const D = JSON.parse(localStorage['atomic.v2']), A = (D.attempts = D.attempts || {})[lid] = (D.attempts || {})[lid] || {};
      for (const [n, status, remed, done] of papers) { const u = `stage8-unit0${n}`; A[u] = [{ id: 'a' + n, n: 1, form: 'A', ts: 1, created_at: '2026-12-01T00:00:00Z', per: {}, answers: {}, auto: 0, weak: [], remed, score: status === 'final' ? 9 : null, pct: 30, status, passed: status === 'final' ? false : null }];
        D.progress[lid][u].rem = Object.fromEntries(done.map(q => [`rem1:${q}`, { done: true }])); } localStorage['atomic.v2'] = JSON.stringify(D); }""", [lid, [[5, 'pending', [], []], [6, 'final', ['q1', 'q2'], ['q1']], [7, 'final', ['q1'], ['q1']], [8, 'final', ['q1'], ['q1']]]])
    pg.goto('about:blank'); pg.goto(BASE + '#home'); pg.wait_for_function('window.Core && Core.C && Core.cur()'); pg.wait_for_timeout(500); rows = hub(8); print('   ', rows[4:8])
    ok('marking' in rows[4][0] and rows[4][1] != 'Start', f'H6b a paper that waits for marking ({rows[4]})'); ok('eview' in rows[5][0] and '1' in rows[5][0] and rows[5][1] != 'Start', f'H6c a failed paper with one question still to review ({rows[5]})')
    ok(rows[6][1] == rows[7][1] == 'Start', f'H6d reviewed, and one who sat the paper before the experiments came: ready ({rows[6]}, {rows[7]})'); states = []
    for n in range(5, 9): pg.evaluate(f'(async()=>{{ await Core.switchUnit({n}); }})()'); pg.wait_for_timeout(400); states.append(pg.evaluate('Core.testState(Core.cur()).state'))
    ok(states == ['pending', 'remediate', 'ready', 'ready'], f'H6e the page of each unit says the same ({states})')
    # the papers cannot be loaded: nothing says Start for a paper that may be waiting for marking, and the page says why
    pg.evaluate("() => { window.AA = Backend.allAttempts; Backend.allAttempts = () => Promise.reject(new Error('network')); }"); rows = hub(8); t = pg.inner_text('#main'); pg.evaluate("() => { Backend.allAttempts = window.AA; }"); ok(all(r[1] != 'Start' and 'Ready' not in r[0] for r in rows[2:8]) and 'could not load your papers' in t and 'experiment' not in rows[7][0], f'H6g the list of papers does not come: no Start, and the page says so {rows[4]}'); rows = hub(8); ok(rows[6][1] == 'Start' and 'could not load' not in pg.inner_text('#main'), 'H6h … and everything is back when it comes')
    # only the experiment is missing: the next step is the experiment, not "See your results"
    pg.evaluate(SAVE, [8, 9, 1, 1, 0]); pg.goto('about:blank'); pg.goto(BASE + '#home'); pg.wait_for_function('window.Core && Core.C && Core.cur()'); pg.evaluate("(async () => { if (Core.STAGE !== 8) await Core.switchStage(8); await Core.switchUnit(9); })()"); pg.wait_for_timeout(600); nx = pg.evaluate("Core.nextActivity(Core.cur())"); ok(nx['route'] == 'xp' and 'experiment' in nx['label'], f'H6i only the experiment is left: the next step leads there {nx}')
    pg.evaluate("location.hash='#x'"); pg.wait_for_timeout(150); pg.evaluate("location.hash='#home'"); pg.wait_for_selector('.dcont'); t = pg.inner_text('.dcont'); ok('experiment' in pg.inner_text('.dcont h2') and 'pause questions' not in t, 'H6j … and the card on the home page names it: ' + t.replace(chr(10), ' ')[:110])
    # an account without a plan: its finished unit promises no start
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800); pg.evaluate("(async()=>{ await Backend.signUp({email:'hub2@example.com',password:'password123',name:'Nora Hub',birthYear:2013,grade:'Year 8',stage:8,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); await Core.switchStage(8); })()"); pg.wait_for_timeout(2000)
    pg.evaluate(SAVE, [8, 2, 1, 1, 1]); pg.evaluate(SAVE, [8, 3, 1, 1, 1]); lid = pg.evaluate('Core.cur().id'); rows = hub(8); ok(rows[1][1] != 'Start' and 'Ready' not in rows[1][0] and rows[2][1] == 'Start', f'H6f no plan: a finished unit does not say Start, Units 1 and 3 do ({rows[1]}, {rows[2]})')
    # points: what the badge promises is what the learner gets
    src = open(os.path.join(os.path.dirname(__file__), '..', 'web/app.js'), encoding='utf-8').read(); calls = re.findall(r'QE\.practice\(.*', src)
    lost = [c[:70] for c in calls if (re.search(r'save: \(\) => \{ \}', c) or "'r' + a.n" in c) and 'free: true' not in c]
    ok(len(calls) >= 12 and not lost, f'H7 a question whose answer earns nothing (gap check, target practice, flashcards, watch again, review after a test) shows no XP: {len(calls)} places {lost}')
    gives = [pg.evaluate(f"TestRules.xpOfState({{ video: {{ a: {{ stops: {{ k: {{ done: true, ok: true, tries: {t} }} }} }} }} }})") for t in (1, 2)]; stops = [c for c in calls if 'rec.extra' in c]
    chip = pg.evaluate("(xp => { const h = document.createElement('div'); document.body.append(h); QE.practice(Core.C.sections[0].stops[0].q, h, { rec: {}, xp, seed: 's', save() {}, onDone() {} }); const t = h.querySelector('.qxp').textContent; h.remove(); return t; })", gives)
    ok(len(stops) == 2 and all(f'xp: {gives}' in c for c in stops) and chip == f'+{gives[0]} XP', f'H8 a pause question, in the film and in a reading lesson, promises what it gives: {gives}, shown as {chip}')
    ok(not errs, 'H9 no page errors ' + '; '.join(errs[:2])); b.close()
print(f"\n{sum(1 for l in LOG if l.startswith('PASS'))}/{len(LOG)} passed"); sys.exit(0 if all(l.startswith('PASS') for l in LOG) else 1)
