"""VietQR checkout (preview build; the test gives the page a config with a bank account). Server on :8765."""
import os, sys
from playwright.sync_api import sync_playwright
from _nostory import config
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = config(b.new_page(viewport={'width': 1360, 'height': 1000}, reduced_motion='reduce'), VIETQR_BANK='VCB', VIETQR_ACCOUNT='0011223344', VIETQR_NAME='CAMDAY TEST'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('https://img.vietqr.io/**', lambda r: r.fulfill(status=200, content_type='image/png', body=b''))
    pg.goto(BASE + '?reset=1'); pg.wait_for_timeout(700)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'vn@example.com',password:'password123',name:'Minh Anh',birthYear:2014,grade:'Year 7',country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); location.hash='home'; })()""")
    pg.wait_for_timeout(1500)
    # the plans page in steps: plan → subjects → payment method → bank transfer
    pg.evaluate("location.hash='plans'"); pg.wait_for_selector('#planSteps li.on')
    ok(pg.inner_text('#planSteps li.on').strip().startswith('1') and pg.query_selector('#wizBack') is None, 'V21 Plans start at step 1 (plan), no Back button')
    pg.click('.termcard[data-term="12m"]'); pg.wait_for_selector('.termcard.on[data-term="12m"]'); pg.click('#wizNext'); pg.wait_for_selector('.wizsub[data-pick="7"]')
    ok(pg.is_disabled('#wizNext') and '1.750.000đ' in pg.inner_text('.wizsub[data-pick="7"]'), 'V22 Step 2: subjects priced for 1 year; Next waits for a choice')
    pg.click('.wizsub[data-pick="7"]'); pg.wait_for_selector('.wizsub.on[data-pick="7"]'); pg.click('#wizNext'); pg.wait_for_selector('.wizpay[data-pay="vn"]')
    ok(pg.query_selector('.wizpay[data-pay="vn"].off') is None and pg.query_selector('.wizpay[data-pay="intl"]') is not None, 'V23 Step 3 offers the two ways to pay')
    pg.click('.wizpay[data-pay="vn"]'); pg.wait_for_selector('.wizpay.on[data-pay="vn"]'); pg.click('#wizNext'); pg.wait_for_selector('#vietqr')
    ok(pg.inner_text('#vqrTotal') == '1.925.000đ' and pg.evaluate("location.hash") == '#plans-4', 'V24 Step 4: the bank transfer card for the chosen plan and subject (1.925.000đ)')
    pg.click('#wizBack'); pg.wait_for_selector('.wizpay.on[data-pay="vn"]')
    ok(pg.evaluate("location.hash") == '#plans-3', 'V25 Back goes to step 3 and keeps the choice')
    pg.evaluate("location.hash='plans-1'"); pg.wait_for_selector('.termcard[data-term="6m"]'); pg.click('.termcard[data-term="6m"]'); pg.wait_for_selector('.termcard.on[data-term="6m"]')   # back to 6 months for the checks below
    pg.evaluate("location.hash='checkout-17'"); pg.wait_for_timeout(1500)
    src = pg.get_attribute('#vietqr img', 'src') or ''; note = pg.inner_text('#vqrNote') if pg.query_selector('#vqrNote') else ''
    ok('img.vietqr.io/image/VCB-0011223344-compact2.png?amount=1375000' in src and note.startswith('CAMDAY ') and note.endswith(' 17'), 'V1 One course: QR for 1.375.000đ (1.250.000đ + 10% VAT) with note "CAMDAY <id> 17"')
    t = pg.inner_text('#vietqr')
    ok(pg.inner_text('#vqrBase') == '1.250.000đ' and pg.inner_text('#vqrTax') == '125.000đ' and pg.inner_text('#vqrTotal') == '1.375.000đ', f'V2 The page shows fee, 10% VAT and total')
    pg.click('#vqrPaid'); pg.wait_for_timeout(600)
    rep = pg.evaluate("Backend.reports().then(r => r[0])")
    ok(rep and rep['kind'] == 'billing' and note in rep['message'], 'V3 "I have paid" files a billing report with the transfer note')
    ok(not pg.evaluate("Core.enrolled(17)"), 'V4 The course stays closed until an admin opens it')
    pg.evaluate("location.hash='home'"); pg.wait_for_timeout(1500)
    ok(pg.query_selector('#payWait') is not None, 'V9 The dashboard says the transfer is being checked')
    pg.evaluate("location.hash='checkout-17'"); pg.wait_for_timeout(1500)
    ok(pg.is_disabled('#vqrPaid') and 'You told us about the transfer' in pg.inner_text('#vietqr'), 'V6 Coming back: the page says the transfer was reported and waits for Camday')
    # the admin sees the money in the bank and opens the course in one step
    pg.evaluate("Backend.demo.setRole('admin'); Core.S.me.profile.role = 'admin'; location.hash='admin'"); pg.wait_for_timeout(1200)
    ok('1 bank transfer waiting' in (pg.inner_text('#adPayWait') if pg.query_selector('#adPayWait') else ''), 'V10 Admin overview shows the transfers waiting')
    pg.click('#adPayWait button'); pg.wait_for_timeout(1000); pg.click('[data-pay]'); pg.wait_for_timeout(300)
    ok('1.375.000đ' in pg.inner_text('.modal'), 'V7 The admin is asked to check the amount before opening')
    pg.click('.modal .btn.primary'); pg.wait_for_timeout(1200)
    en = pg.evaluate("Backend.enrolments(Core.cur().id).then(l => l.map(e => e.stage + ':' + e.method))")
    ok(en == ['17:bank'] and pg.query_selector('[data-pay]') is None, f'V8 "Money received – open the course" opens the course (paid by bank) and closes the report ({en})')
    pg.evaluate("Backend.demo.setRole('student'); Core.S.me.profile.role = 'student'; location.hash='home'"); pg.wait_for_timeout(1500)
    ok(pg.query_selector('#payWait') is None and pg.evaluate("Core.enrolled(17)"), 'V11 After the admin confirms: no waiting note, the course is open')
    # the 1-year plan: two half-years less 30%, " 12M" in the transfer note, and the admin opens it as a 1-year plan with the Tutor
    pg.evaluate("location.hash='checkout-7'"); pg.wait_for_selector('#checkout #termPick'); pg.click('#checkout .termcard[data-term="12m"]'); pg.wait_for_selector('#checkout .termcard.on[data-term="12m"]'); pg.wait_for_timeout(600)
    ok(pg.inner_text('#vqrBase') == '1.750.000đ' and pg.inner_text('#vqrTotal') == '1.925.000đ' and pg.inner_text('#vqrNote').endswith(' 7 12M') and 'amount=1925000' in (pg.get_attribute('#vietqr img', 'src') or ''),
       'V12 One subject for 1 year: 1.750.000đ + 10% VAT = 1.925.000đ, note ends " 7 12M"')
    ok(len(pg.query_selector_all('#vietqr #planSum li.yr')) == 2 and '1 year' in pg.inner_text('#sumTerm'), 'V13 The transfer card lists the plan, end date and everything included')
    pg.click('#vqrPaid'); pg.wait_for_timeout(600)
    pg.evaluate("Backend.demo.setRole('admin'); Core.S.me.profile.role = 'admin'; location.hash='admin'"); pg.wait_for_timeout(1200)
    if pg.query_selector('#adPayWait button'): pg.click('#adPayWait button'); pg.wait_for_timeout(1000)
    pg.click('[data-pay]'); pg.wait_for_timeout(300)
    ok('1 year, with Tutor' in pg.inner_text('.modal') and '1.925.000đ' in pg.inner_text('.modal'), 'V14 The admin sees it is a 1-year plan')
    pg.click('.modal .btn.primary'); pg.wait_for_timeout(1200)
    en = pg.evaluate("Backend.enrolments(Core.cur().id).then(l => l.map(e => e.stage + ':' + e.term))")
    ok(sorted(en) == ['17:6m', '7:12m'], f'V15 Confirming opens Science for 1 year; the earlier 6-month course keeps its plan ({en})')
    # SePay confirms on the server: the open payment card notices the course is open, celebrates and leads into it
    pg.evaluate("Backend.demo.setRole('student'); Core.S.me.profile.role = 'student'; location.hash='checkout-27'"); pg.wait_for_selector('#vietqr'); pg.wait_for_timeout(1500)
    pg.evaluate("window.__payMissMs = 2500"); pg.click('#vqrPaid'); pg.wait_for_timeout(500)
    ok(pg.query_selector('#payWaiting') is not None, 'V18 After "I have paid": a waiting panel')
    pg.wait_for_selector('#payMissing', timeout=6000); pg.screenshot(path='/tmp/pay_missing.png')
    ok('has not received your payment' in pg.inner_text('#payMissing') and 'CAMDAY ' in pg.inner_text('#payMissing'), 'V19 No money after a while: "Camday has not received your payment yet" with what to check')
    pg.evaluate("Backend.enrol(Core.cur().id, 27, 1250000, '6m')")
    pg.wait_for_selector('#paidWelcome', timeout=15000); pg.wait_for_timeout(400); pg.screenshot(path='/tmp/pay_welcome.png')
    ok('English (ESL) · Stage 7' in pg.inner_text('#paidWelcome') and 'Congratulations' in pg.inner_text('.modal'), 'V16 Money arrives while the card is open: a greeting names the course')
    pg.click('.modal .btn.primary'); pg.wait_for_timeout(1200)
    ok(pg.evaluate("location.hash") == '#stage-27' and pg.evaluate("Core.enrolled(27)"), 'V17 "Go to the course" opens the new course')
    # a report filed for a course that is already open (SePay was faster than the button): the dashboard does not say "being checked"
    pg.evaluate("Backend.report({ learnerId: Core.cur().id, kind: 'billing', message: 'VietQR: CAMDAY ABCDEF12 27 · 1.375.000đ' }).then(() => { location.hash = 'home'; })"); pg.wait_for_timeout(2000)
    ok(pg.query_selector('#payWait') is None, 'V20 An open report for a course already open shows no "being checked" banner')
    ok(not errs, 'V5 No page errors ' + ' | '.join(errs[:3]))
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); sys.exit(1 if fails else 0)
