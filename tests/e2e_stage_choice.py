"""Which stage a family signs up for, and whose quiz result goes with it (PLACE-STAGE-01): the suggested stage follows the school year until the family chooses
one itself; a result belongs to the stage that was asked; an unfinished second try says which result counts; results that disagree are shown side by side first."""
import json, os, sys
from playwright.sync_api import sync_playwright
from family_help import account, permissions, child_yes, start_quiz, run_quiz, percent
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def about(pg, email, who):   # as far as the page about the learner
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel'); pg.evaluate("location.hash='signup'"); account(pg, 'Linh Pham', email, who)
    if who == 'parent': pg.fill('#suChild', 'An')
    pg.select_option('#suYear', index=5)
def year(pg, name, back=0):   # the school year, and on to the stages
    for _ in range(back): pg.click('.gback')
    pg.wait_for_selector('#suGrade'); pg.select_option('#suGrade', name); pg.click('#suNext2'); pg.wait_for_selector('.su-stage')
chosen = lambda pg: [x.get_attribute('data-stage') for x in pg.query_selector_all('.su-stage.on')]
usual = lambda pg: [x.get_attribute('data-stage') for x in pg.query_selector_all('.su-stage:has(.su-tag)')]
def stage(pg, n): pg.click(f'.su-stage[data-stage="{n}"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip')
def home(pg, plan):   # the account is made with one subject; the first page
    pg.click(f'.su-plan[data-plan="{plan}"]'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(900)
    return pg.evaluate("JSON.parse(JSON.stringify((Core.S.states || {}).placement || null))"), pg.evaluate("JSON.parse(localStorage.getItem('camday.placement') || 'null')")
Y9, Y5, Y6 = 'Year 9 / Grade 8', 'Year 5 / Grade 4', 'Year 6 / Grade 5'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(reduced_motion='reduce', viewport={'width': 390, 'height': 844}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    for who in ('parent', 'self'):
        about(pg, f'st-{who}@example.com', who); year(pg, Y9); a = chosen(pg), usual(pg)
        year(pg, Y5, 1); c = chosen(pg), usual(pg); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); keys = [x.get_attribute('data-pl') for x in pg.query_selector_all('[data-pl]')]
        ok(a == (['9'], ['9']) and c == (['5'], ['5']) and keys == ['4', '14', '24'], f'T1 {who}: the year is corrected from Year 9 to Year 5, so the stage is 5 and the quiz asks Stage 4 {a} {c} {keys}')
        year(pg, 'Other', 2); d = chosen(pg), usual(pg); pg.click('#suNext3'); pg.wait_for_timeout(200)
        ok(d == ([], []) and 'choose your stage' in pg.inner_text('.signup .err').lower(), f'T2 {who}: "Other" suggests nothing, and nothing is chosen {d}')
        pg.click('.su-stage[data-stage="7"]'); year(pg, Y6, 1); t = pg.inner_text('.signup')
        ok(chosen(pg) == ['7'] and usual(pg) == ['6'] and 'You chose Stage 7' in t and 'Stage 6' in t.split('You chose Stage 7')[1][:90], f'T3 {who}: a stage the family tapped stays, and the page says that another one is usual {chosen(pg)} {usual(pg)}')
        pg.click('.su-stage[data-stage="6"]'); ok('You chose' not in pg.inner_text('.signup'), f'T4 {who}: the usual stage chosen, the note goes')

    # a result belongs to the stage that was asked
    for who in ('self', 'parent'):
        about(pg, f'st2-{who}@example.com', who); year(pg, Y9); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); run_quiz(pg, 28); pg.click('#plGo'); pg.wait_for_selector('#suTerms')
        pg.click('.gback'); stage(pg, 4); pct = '%' in pg.inner_text('.pl-subj'); pg.click('#plSkip'); permissions(pg); got, wait = home(pg, 24)
        ok(not pct and got is None and wait is None and pg.query_selector('#gapCard') is None, f'T5 {who}: a Stage 8 quiz, then Stage 4 without a quiz: no result of Stage 8 goes with the account ({got and got["quiz_stage"]}, {wait and wait["pl"]["quiz_stage"]})')
    about(pg, 'st3@example.com', 'self'); year(pg, Y9); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); run_quiz(pg, 28); pg.click('#plGo'); pg.wait_for_selector('#suTerms')
    pg.click('.gback'); stage(pg, 4); pg.click('.gback'); stage(pg, 9); t = pg.inner_text('[data-pl="28"]'); pg.click('#plSkip'); permissions(pg); got, _ = home(pg, 29)
    ok('0%' in t and got and got['quiz_stage'] == 8 and got['chose_stage'] == 9 and list(got['results']) == ['28'], f'T6 Back at Stage 9 the result is there again and goes with the account ({t.split()})')
    about(pg, 'st6@example.com', 'parent'); year(pg, Y9); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); run_quiz(pg, 28); pg.click('#plGo'); permissions(pg); got, wait = home(pg, 29); child_yes(pg); pg.wait_for_timeout(600); then = pg.evaluate("Core.S.states.placement")
    ok(got is None and wait['pl']['quiz_stage'] == 8 and then and then['chose_stage'] == 9 and list(then['results']) == ['28'], 'T6 parent: the result waits on the device until the child agrees, then it is kept')
    about(pg, 'st4@example.com', 'self'); year(pg, Y9); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); run_quiz(pg, 28); pg.click('#plRedo'); pg.click('#plYes'); permissions(pg); got, _ = home(pg, 28)
    ok(got and got['quiz_stage'] == 8 and got['chose_stage'] == 8 and pg.query_selector('#gapCard') is not None, 'T7 "Study Stage 8 again" keeps the result of Stage 8')
    pg.evaluate("Object.assign(Core.S.states.placement, { chose_stage: 4 }); location.hash='map'"); pg.wait_for_timeout(400); pg.evaluate("location.hash='home'"); pg.wait_for_timeout(900)
    ok(pg.query_selector('#gapCard') is None, 'T8 An account that got the result of another stage before the repair does not see its units')

    # three quizzes in one sign-up: of the two results that fit the stage, the later one goes with the account, whatever was asked after it (PLACE-STAGE-02; Codex, 31 Dec 2026)
    for first, second, final, want in ((8, 9, 8, 8), (9, 8, 8, 7), (7, 8, 7, 7)):   # stages chosen, each with the quiz of the stage before; then the quiz of a stage that does not fit, and back to the last stage
        about(pg, f'st7{first}{second}@example.com', 'self'); year(pg, Y9); odd = 4
        for n in (first, second, odd): stage(pg, n); run_quiz(pg, 20 + n - 1); pg.click('#plGo'); pg.wait_for_selector('#suTerms'); pg.click('.gback'); pg.wait_for_selector('.su-stage')
        stage(pg, final); pg.click('#plSkip'); permissions(pg); got, _ = home(pg, 20 + final)
        ok(got and got['quiz_stage'] == want and got['chose_stage'] == final, f'T8b Quizzes of Stage {first - 1}, {second - 1} and {odd - 1}, then Stage {final}: the result of Stage {want} counts ({got and got["quiz_stage"]})')

    # a second try left open, and results that disagree
    about(pg, 'st5@example.com', 'self'); year(pg, Y9); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); run_quiz(pg, 28, lambda i: True); was = percent(pg)
    pg.click('#plAgain'); pg.wait_for_selector('#plNext', timeout=30000); [pg.click('#plNext') for _ in range(int(pg.inner_text('.plbox h1').split(' of ')[1]))]; pg.wait_for_selector('#plFew'); t = pg.inner_text('.plbox-body')
    ok(was == 100 and 'earlier result' in t and '100%' in t, 'T9 A second try left open says that the earlier result counts'); pg.click('#plClose'); pg.wait_for_selector('#plSkip')
    ok('100%' in pg.inner_text('[data-pl="28"]'), 'T10 The list shows the same result')
    run_quiz(pg, 18); one = pg.inner_text('#plGo'); pg.click('#plGo'); pg.wait_for_timeout(300); s = pg.inner_text('.signup')
    ok('Stage 9 plan' not in one and pg.query_selector('#plSkip') is not None and pg.query_selector('.plbox') is None, f'T11 Mathematics weak, English strong: the way on leads to both results first ("{one.strip()}")')
    ok(all(x in s for x in ('Mathematics', 'English', 'Stage 8 again first', 'You can start Stage 9')) or 'ready for Stage 9' in s, 'T12 Each subject has its own advice there')
    ok('one stage' in s and 'Study Stage 8 again' in s and 'Continue to Stage 9' in s and pg.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'), 'T13 It says why the two stages differ, both ways are open, and it fits a phone')
    pg.screenshot(path='/tmp/pl_two.png', full_page=True); pg.click('#plSkip'); permissions(pg); ok(pg.query_selector('.su-plan[data-plan="29"]') is not None, 'T14 The family decides: Stage 9')
    ok(not errs, 'T15 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
