"""Question Bank: a visitor must log in; a learner without the course must buy it; another stage stays locked until 70 % of the practice and Unit Tests are done."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#stage-5'); pg.wait_for_timeout(2500); pg.evaluate("location.hash='bank'"); pg.wait_for_timeout(800)
    ok(pg.query_selector('#guestWall') is not None and pg.query_selector('.qbacts') is None and 'Log in' in pg.inner_text('#guestWall'), 'B1 A visitor sees no questions and is asked to log in')
    pg.evaluate("location.hash='topic'"); pg.wait_for_timeout(500); ok(pg.query_selector('#guestWall') is not None, 'B2 Revise by topic asks a visitor to log in too')
    pg = b.new_context(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce').new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#signup'); pg.wait_for_selector('#suName')
    pg.fill('#suName', 'Bea Bank'); pg.fill('#suEmail', 'bea@example.com'); pg.fill('#suPw', 'password123'); pg.click('#suNext1'); pg.wait_for_selector('#suYear')
    pg.select_option('#suYear', index=3); pg.select_option('#suGrade', 'Year 7 / Grade 6'); pg.fill('#suSchool', 'Test School'); pg.click('#suNext2'); pg.wait_for_selector('.su-stage')
    pg.click('.su-stage[data-stage="7"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip,.su-plan'); pg.click('#plSkip') if pg.query_selector('#plSkip') else None
    pg.wait_for_selector('.su-plan'); pg.click('.su-plan[data-plan="7"]'); pg.check('#suTerms'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(1200)
    pg.evaluate("location.hash='bank'"); pg.wait_for_selector('.qbacts', timeout=15000); ok(pg.query_selector('#guestWall,#stageLocked,#addCourse') is None, 'B3 A learner with the course sees the Question Bank')
    pg.evaluate("Core.enrolled = () => false"); pg.evaluate("location.hash='x';location.hash='bank'"); pg.wait_for_selector('#addCourse', timeout=15000)   # e.g. a course that has ended
    ok(pg.query_selector('.qbacts') is None, 'B4 Without the course: no questions, a button to buy it')
    pg.evaluate("Core.learnerStage = () => 9"); pg.evaluate("location.hash='x';location.hash='bank'"); pg.wait_for_selector('#stageLocked', timeout=15000)
    t = pg.inner_text('#stageLocked'); ok('You must finish 70% of the practice and 70% of the Unit Tests' in t and pg.query_selector('.qbacts') is None, 'B5 A learner of another stage: locked with the 70 % practice and Unit Test rule')
    ok(not errs, 'B6 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
