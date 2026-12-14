"""Log in / sign up with Google or Microsoft (preview: Backend.oauthStart stands in for the provider). Server on :8765."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def finish(pg, stage='7'):   # the sign-up steps after the first log-in with a provider
    pg.click('#suNext1'); pg.wait_for_selector('#suYear'); pg.select_option('#suYear', index=6); pg.select_option('#suGrade', index=6); pg.fill('#suSchool', 'Test School'); pg.click('#suNext2')
    pg.wait_for_selector('.su-stage'); pg.click(f'.su-stage[data-stage="{stage}"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); pg.click('#plSkip'); pg.wait_for_selector('#termPick')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(reduced_motion='reduce', viewport={'width': 1280, 'height': 900}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#heroStart'); pg.evaluate("location.hash='signin'"); pg.wait_for_selector('#oauthGoogle')
    ok(pg.query_selector('#oauthMicrosoft') is not None and 'or use your e-mail' in pg.inner_text('.oauthrow'), 'O1 Log-in page: Google and Microsoft buttons above the e-mail form')
    pg.evaluate("location.hash='signup'"); pg.wait_for_selector('#suName'); ok(pg.query_selector('#oauthGoogle') is not None, 'O2 Sign-up page has the buttons too')
    # first time with Google: finish the account (name from Google, no password), then the plan step
    pg.click('#oauthGoogle'); pg.wait_for_selector('#suOauthEmail', timeout=15000)
    ok(pg.input_value('#suName') == 'Lan Pham' and pg.query_selector('#suPw') is None and pg.query_selector('#suEmail') is None and 'demo.google@example.com' in pg.inner_text('#suOauthEmail'),
       'O3 First Google log-in: "Finish your account" with the name filled in, no e-mail or password fields')
    pg.evaluate("location.hash='home'"); pg.wait_for_timeout(800)
    ok(pg.evaluate("location.hash") == '#signup', 'O4 Without a learner the account cannot skip to the dashboard')
    finish(pg); pg.click('.su-plan[data-plan="7"]'); pg.check('#suTerms'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'", timeout=20000); pg.wait_for_timeout(800)
    me = pg.evaluate("[Core.S.me.user.email, Core.cur().learner && Core.cur().learner.certificate_name, Core.myCourses()]")
    ok(me[0] == 'demo.google@example.com' and me[1] == 'Lan Pham' and me[2] == [7], f'O5 Finishing creates the learner and enrols the plan ({me})')
    # second time: straight in
    pg.click('#whoBtn'); pg.click('#userMenu #signOut'); pg.wait_for_timeout(800); pg.evaluate("location.hash='signin'"); pg.wait_for_selector('#oauthGoogle'); pg.click('#oauthGoogle'); pg.wait_for_timeout(2500)
    ok(pg.evaluate("location.hash") in ('', '#home', '#stage-7') and pg.query_selector('#suOauthEmail') is None and pg.evaluate("Core.cur() && Core.cur().learner.certificate_name") == 'Lan Pham', 'O6 Google again: straight to the learner, no finish step')
    ok(pg.evaluate("Backend.completeSignup({ name: 'Lan Pham', birthYear: 2014, stage: 7 })")['exists'] is True and pg.evaluate("Core.S.learners.length") == 1, 'O7 Finishing again adds no second learner')
    # Microsoft, first time, with a bad parent e-mail then a good one
    pg.click('#whoBtn'); pg.click('#userMenu #signOut'); pg.wait_for_timeout(800); pg.evaluate("location.hash='signup'"); pg.wait_for_selector('#oauthMicrosoft'); pg.click('#oauthMicrosoft'); pg.wait_for_selector('#suOauthEmail', timeout=15000)
    ok(pg.input_value('#suName') == 'Minh Le' and 'demo.microsoft@example.com' in pg.inner_text('#suOauthEmail'), 'O8 First Microsoft log-in: finish step with the Microsoft name')
    pg.fill('#suName', 'Minh Le Van'); finish(pg, '5'); pg.click('.su-plan[data-plan="5"]'); pg.check('#suTerms'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'", timeout=20000); pg.wait_for_timeout(800)
    ok(pg.evaluate("[Core.cur().learner.certificate_name, Core.cur().learner.stage]") == ['Minh Le Van', 5], 'O9 Microsoft account: learner with the edited name, Stage 5')
    pg.click('#whoBtn'); pg.click('#userMenu #signOut'); pg.wait_for_timeout(600)
    # provider switched off: message, the page stays
    pg.evaluate("Backend.oauthProviders = async () => ({ google: false, azure: false }); location.hash='signin'"); pg.wait_for_selector('#oauthGoogle'); pg.click('#oauthGoogle'); pg.wait_for_timeout(600)
    ok('not open yet' in pg.inner_text('.authcard') and pg.evaluate("location.hash") == '#signin' and not pg.evaluate("!!Core.S.me"), 'O10 Provider switched off: "not open yet", nobody is signed in')
    # an error back from the provider
    pg.goto(BASE + '?back=1#error=access_denied&error_description=The+user+cancelled'); pg.wait_for_selector('#siEmail'); pg.wait_for_timeout(500)
    ok('did not finish' in pg.inner_text('.authcard') and 'cancelled' in pg.inner_text('.authcard') and pg.evaluate("location.hash") == '#signin', 'O11 Cancelled at Google: the log-in page says so')
    ok(not errs, 'O12 No page errors ' + ' | '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
