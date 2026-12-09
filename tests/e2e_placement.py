"""Sign-up placement quiz: after choosing Stage 2–9 the learner may take a short quiz on the previous stage, see a chart per unit,
go back a stage (after confirming) or carry on; the first home page congratulates them on reaching the stage's islands."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def to_stage(pg, email, stage, w=1200):
    pg.set_viewport_size({'width': w, 'height': 900})
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#heroStart'); pg.evaluate("location.hash='signup'"); pg.wait_for_selector('#suName')
    pg.fill('#suName', 'Linh Pham'); pg.fill('#suEmail', email); pg.fill('#suPw', 'password123'); pg.click('#suNext1'); pg.wait_for_selector('#suYear')
    pg.select_option('#suYear', index=3); pg.select_option('#suGrade', index=3); pg.fill('#suSchool', 'Test School'); pg.click('#suNext2'); pg.wait_for_selector('.su-stage')
    pg.click(f'.su-stage[data-stage="{stage}"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip,.su-plan')
def run_quiz(pg, k):
    pg.click(f'[data-pl="{k}"]'); pg.wait_for_selector('#plNext', timeout=20000)
    n = int(pg.inner_text('h1').split(' of ')[1])
    for _ in range(n): pg.click('#plNext')
    pg.wait_for_selector('#plScore'); return n
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(reduced_motion='reduce'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    to_stage(pg, 'pl1@example.com', 5)
    ok(pg.query_selector('#plSkip') is not None and len(pg.query_selector_all('[data-pl]')) == 3, 'P1 Stage 5: quiz offered in Science, Maths and ESL, with Skip')
    units = len([u for u in pg.evaluate("fetch('content/stage14.json').then(r=>r.json())")['units'] if u.get('ready')])
    n = run_quiz(pg, 14)
    ok(n == units * 2, f'P2 Maths quiz: 2 questions from each of the {units} Stage 4 units ({n})')
    rows = pg.query_selector_all('.pl-row'); low = pg.query_selector_all('.pl-row.low')
    ok(len(rows) == units and len(low) == units and '0%' in pg.inner_text('#plScore'), 'P3 No answers: 0%, a bar per unit, every unit marked not secure')
    ok('Stage 4 again' in pg.inner_text('#plAdvice') and 'primary' in pg.get_attribute('#plRedo', 'class'), 'P4 Below 50%: suggests studying Stage 4 again')
    pg.click('#plMore'); pg.wait_for_selector('#plSkip')
    ok(pg.query_selector('[data-pl="14"].on') is not None and 'Done' in pg.inner_text('[data-pl="14"]') and 'Continue to Stage 5' in pg.inner_text('#plSkip'), 'P4a Back on the list: Maths shows its result, Skip becomes Continue')
    run_quiz(pg, 4); ok(pg.inner_text('#plScore').startswith('Science'), 'P4b A second subject (Science) shows its own result straight away')
    pg.click('#plMore'); pg.wait_for_selector('#plSkip'); ok(len(pg.query_selector_all('[data-pl].on')) == 2, 'P4c Two quizzes done, both kept')
    pg.click('[data-pl="14"]'); pg.wait_for_selector('#plScore'); ok(pg.inner_text('#plScore').startswith('Mathematics'), 'P4d Tapping a done quiz shows its result again')
    pg.click('#plRedo'); pg.wait_for_selector('#plYes'); ok('Are you sure' in pg.inner_text('.signup'), 'P5 Going back asks to confirm')
    pg.click('#plYes'); pg.wait_for_selector('.su-plan')
    ok(pg.query_selector('.su-plan[data-plan="4"]') is not None and pg.query_selector('.su-plan[data-plan="5"]') is None, 'P6 Yes: the plan step is now Stage 4')
    pg.click('.su-plan[data-plan="14"]'); pg.check('#suTerms'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_selector('#arrivedBanner')
    ok('Stage 4 islands' in pg.inner_text('#arrivedBanner'), 'P7 First home page: congratulations on reaching the Stage 4 islands')
    pg.evaluate("location.hash='map'"); pg.wait_for_timeout(300); pg.evaluate("location.hash='home'"); pg.wait_for_timeout(500)
    ok(pg.query_selector('#arrivedBanner') is None, 'P8 The congratulations line shows once')
    to_stage(pg, 'pl2@example.com', 3, 360)
    run_quiz(pg, 22); pg.screenshot(path='/tmp/pl_mobile.png', full_page=True)
    over = pg.evaluate("document.documentElement.scrollWidth > innerWidth + 1")
    ok(not over, 'P9 Phone (360 px): ESL Stage 2 result chart fits the screen')
    pg.click('#plRedo'); pg.click('#plNo'); pg.wait_for_selector('.su-plan')
    ok(pg.query_selector('.su-plan[data-plan="23"]') is not None, 'P10 No: keeps Stage 3')
    to_stage(pg, 'pl3@example.com', 1)
    ok(pg.query_selector('#plSkip') is None and pg.query_selector('.su-plan') is not None, 'P11 Stage 1: no quiz, straight to the plan')
    to_stage(pg, 'pl4@example.com', 6); pg.click('#plSkip'); pg.wait_for_selector('.su-plan')
    ok(pg.query_selector('.su-plan[data-plan="6"]') is not None, 'P12 Skip keeps the chosen stage')
    ok(not errs, 'P13 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
