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
ROWS = "[...document.querySelectorAll('#testsTable .trow:not(.h)')].map(r => [r.querySelector('.status, .tready').innerText.replace(/\\s+/g, ' ').trim(), r.querySelector('button').innerText.trim().split(' ')[0]])"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 390, 'height': 844} if os.environ.get('PHONE') else {'width': 1280, 'height': 900}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    def go(h, w=700): pg.evaluate(f"location.hash='x'; location.hash='{h}'"); pg.wait_for_timeout(w)
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'hub@example.com',password:'password123',name:'Hana Hub',birthYear:2013,grade:'Year 8',stage:8,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); Backend.devMultiStage(Core.cur().id); await Core.enrol(8,'0'); await Core.enrol(26,'0'); await Core.switchStage(8); })()"""); pg.wait_for_timeout(2500)
    for a in ([8, 1, 1, 0, 0], [8, 2, 1, 1, 0], [8, 3, 1, 1, 1], [26, 1, 1, 1, 0]): pg.evaluate(SAVE, a)
    lid = pg.evaluate('Core.cur().id')
    def hub(stage): pg.evaluate(f"(async()=>{{ await Core.selectLearner('{lid}'); await Core.switchStage({stage}); }})()"); pg.wait_for_timeout(1500); go('tests', 1500); return pg.evaluate(ROWS)
    rows = hub(8); print('   ', rows[:4])
    ok(rows[0][1] == 'Preview' and 'Ready' not in rows[0][0] and re.search(r'lesson', rows[0][0]), f'H1 only the Core questions are done: not ready, the lessons are named ({rows[0][0]})')
    ok(rows[1][1] == 'Preview' and 'Ready' not in rows[1][0] and 'experiment' in rows[1][0], f'H2 all but the unit experiment: not ready, the experiment is named ({rows[1][0]})')
    ok(rows[2] == ['Ready to take', 'Start'], f'H3 lessons, Core questions and experiment done: ready ({rows[2]})')
    ok(rows[3][1] == 'Preview' and rows[3][0].startswith('0/'), f'H4 nothing done: the bar of the Core questions ({rows[3][0]})')
    states = []
    for n in range(1, 5): pg.evaluate(f'(async()=>{{ await Core.switchUnit({n}); }})()'); pg.wait_for_timeout(500); states.append(pg.evaluate('Core.testState(Core.cur()).state'))
    ok([s == 'ready' for s in states] == [r[1] == 'Start' for r in rows[:4]], f'H5 the list says the same as the Unit Test page of each unit ({states})')
    ok(hub(26)[0] == ['Ready to take', 'Start'], 'H6 ESL has no unit experiment: ready without one')
    # points: what the badge promises is what the learner gets
    src = open(os.path.join(os.path.dirname(__file__), '..', 'web/app.js'), encoding='utf-8').read(); calls = re.findall(r'QE\.practice\(.*', src)
    lost = [c[:70] for c in calls if (re.search(r'save: \(\) => \{ \}', c) or "'r' + a.n" in c) and 'free: true' not in c]
    ok(len(calls) >= 12 and not lost, f'H7 a question whose answer earns nothing (gap check, target practice, flashcards, watch again, review after a test) shows no XP: {len(calls)} places {lost}')
    gives = [pg.evaluate(f"TestRules.xpOfState({{ video: {{ a: {{ stops: {{ k: {{ done: true, ok: true, tries: {t} }} }} }} }} }})") for t in (1, 2)]; stops = [c for c in calls if 'rec.extra' in c]
    chip = pg.evaluate("(xp => { const h = document.createElement('div'); document.body.append(h); QE.practice(Core.C.sections[0].stops[0].q, h, { rec: {}, xp, seed: 's', save() {}, onDone() {} }); const t = h.querySelector('.qxp').textContent; h.remove(); return t; })", gives)
    ok(len(stops) == 2 and all(f'xp: {gives}' in c for c in stops) and chip == f'+{gives[0]} XP', f'H8 a pause question, in the film and in a reading lesson, promises what it gives: {gives}, shown as {chip}')
    ok(not errs, 'H9 no page errors ' + '; '.join(errs[:2])); b.close()
print(f"\n{sum(1 for l in LOG if l.startswith('PASS'))}/{len(LOG)} passed"); sys.exit(0 if all(l.startswith('PASS') for l in LOG) else 1)
