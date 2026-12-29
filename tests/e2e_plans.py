"""Plans from 1 Jan 2027 (preview build): 6 months (Basic) or 1 year (30% off two half-years, with Tutor Camday and speaking).
Pricing page, landing sections, the sign-up plan step, the order summary, and the Tutor gate."""
import os, sys
from playwright.sync_api import sync_playwright
from family_help import account, permissions
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def signup(pg, email, term):
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel'); pg.evaluate("location.hash='signup'"); pg.wait_for_selector('#whoParent')
    account(pg, 'Minh Tran', email); pg.wait_for_selector('#suYear')
    pg.select_option('#suYear', index=6); pg.select_option('#suGrade', index=6); pg.fill('#suSchool', 'Test School'); pg.click('#suNext2'); pg.wait_for_selector('.su-stage')
    pg.click('.su-stage[data-stage="7"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); pg.click('#plSkip'); permissions(pg); pg.wait_for_selector('#termPick')
    pg.click(f'.termcard[data-term="{term}"]'); pg.wait_for_selector(f'.termcard.on[data-term="{term}"]')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(reduced_motion='reduce', viewport={'width': 1280, 'height': 900}, locale='vi-VN'); errs = []   # a Vietnamese browser still starts in English
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
    pg.wait_for_selector('#homeTabs button'); has = lambda k: (pg.click(f'#lpSel [data-sub="{k}"]'), pg.wait_for_timeout(300), 'Experiment' in pg.inner_text('#homeTabs') or 'xperiment' in pg.inner_text('#inside'))[2]; xp = [has(k) for k in (10, 20, 0)]
    ok(pg.get_attribute('html', 'lang').startswith('en'), 'L0 English is the default language')
    ok(xp == [False, False, True], f'L1 The home page shows experiments for Science only: Mathematics, English, Science {xp}')
    ok(pg.query_selector('#lpPlans') is None and pg.get_attribute('#lpPrices', 'href') == '#pricing', 'L2 Home page has no plans section, only a quiet link to the prices')
    pg.select_option('#langPick', 'zh'); pg.wait_for_selector('#homeTabs button'); pg.wait_for_timeout(900)
    ok(pg.get_attribute('html', 'lang') == 'zh' and '实验' in pg.inner_text('#homeTabs') and '登录' in pg.inner_text('#signInLink'), 'L4 Choosing Chinese translates the home page and it stays chosen after the reload')
    pg.select_option('#langPick', 'ar'); pg.wait_for_selector('#homeTabs button'); pg.wait_for_timeout(600); pg.evaluate("location.hash='pricing'"); pg.wait_for_selector('#plan12'); pg.wait_for_timeout(400)
    ok('Tutor Camday' in pg.inner_text('#plan12') and 'اسأل' in pg.inner_text('#plan12') and pg.query_selector('#plan12 li span[dir=auto] b') is not None, 'L5 Arabic: the plan lists are translated with their bold words')
    pg.select_option('#langPick', 'vi'); pg.wait_for_selector('#plan12'); pg.wait_for_timeout(600)
    ok('Chọn 1 năm' in pg.inner_text('#plan12') and pg.get_attribute('html', 'lang') == 'vi', 'L7 Vietnamese: the prices page is in Vietnamese')
    pg.evaluate("location.hash='games'"); pg.wait_for_timeout(1200)
    ok('Đua xe từ vựng' in pg.inner_text('#main'), 'L8 Vietnamese reaches the other pages too (word games)')
    pg.evaluate("location.hash='pricing'"); pg.wait_for_selector('#plan12')
    pg.select_option('#langPick', 'en'); pg.wait_for_selector('#plan12'); pg.evaluate("location.hash='welcome'"); pg.wait_for_selector('#homeTabs [data-tab="lab"]')
    ok('Experiment' in pg.inner_text('#homeTabs') and pg.get_attribute('html', 'lang').startswith('en'), 'L6 Back to English')
    pg.click('#homeTabs [data-tab="lab"]'); pg.wait_for_selector('#homePanel video', state='attached'); pg.wait_for_timeout(300)
    ok(len(pg.query_selector_all('#homePanel video')) == 1 and '-guide.mp4' in (pg.get_attribute('#homePanel video', 'src') or ''), 'L3 Science shows one unit experiment with its guide film')
    pg.evaluate("location.hash='pricing'"); pg.wait_for_selector('#plan12'); t6, t12 = pg.inner_text('#plan6'), pg.inner_text('#plan12')
    ok('US$49' in t6 and 'US$119' in t6 and 'Unit experiments' in t6, 'P1 Pricing: the 6-month plan keeps the old prices and lists the course contents')
    ok('US$69' in t12 and 'US$167' in t12 and 'Tutor Camday' in t12 and 'Speaking' in t12 and '30%' in t12, 'P2 Pricing: 1 year = two half-years less 30% (US$69 / US$167), with Tutor chat and speaking')
    ok('no automatic renewal' in pg.inner_text('#oneTimeNote'), 'P3 Pricing says one payment, no automatic renewal')
    # sign-up, 1 year
    signup(pg, 'year@example.com', '12m'); pg.click('.su-plan[data-plan="7"]')
    ok(pg.inner_text('#suTotal').strip() == 'US$69' and '1 year' in pg.inner_text('#suTotalNote'), 'S1 Sign-up: one subject for 1 year costs US$69')
    ok('no automatic renewal' in pg.inner_text('#suUntil') and str(__import__('datetime').date.today().year + 1) in pg.inner_text('#suUntil'), 'S1b The end date stands beside the total'); pg.click('.gmore summary'); s = pg.inner_text('#planSum')
    ok('Science Stage 7' in s and len(pg.query_selector_all('#planSum li.yr')) == 2 and 'Tutor Camday' in s and 'Unit experiments' in s and pg.inner_text('#sumEnd') != '', 'S2 The order summary lists the plan, courses, end date and everything included')
    pg.click('.su-plan[data-plan="17"]'); ok(pg.inner_text('#suTotal').strip() == 'US$133', 'S3 Two subjects for 1 year: US$133')
    pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(800)
    e = pg.evaluate("Core.S.enrolments.map(x => [x.stage, x.term, !!x.expires_at])")
    ok(sorted(e) == [[7, '12m', True], [17, '12m', True]] and pg.evaluate("Core.hasTutor()"), 'S4 The 1-year enrolment has its term and end date, and opens the Tutor')
    # sign-up, 6 months
    signup(pg, 'half@example.com', '6m'); pg.click('.su-plan[data-plan="7"]')
    pg.click('.gmore summary'); ok(pg.inner_text('#suTotal').strip() == 'US$49' and len(pg.query_selector_all('#planSum li.no')) == 2 and 'not in this plan' in pg.inner_text('#planSum'), 'S5 Six months: US$49, and the summary says the Tutor is not included')
    pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(800)
    ok(pg.evaluate("Core.S.enrolments[0].term") == '6m' and not pg.evaluate("Core.hasTutor()") and pg.query_selector('#tutorDock') is None, 'S6 The 6-month plan has no Tutor')
    pg.evaluate("Core.S.enrolments[0].expires_at = new Date(Date.now() + 5 * 864e5).toISOString(); location.hash='plans'"); pg.wait_for_timeout(300); pg.evaluate("location.hash='home'"); pg.wait_for_selector('#planEnd', timeout=10000)
    ok('Gói học kết thúc ngày' in pg.inner_text('#planEnd') and pg.query_selector('#planEnd a[href="#plans"]') is not None, 'H1 Home page says when a plan is about to end, with a link to the plans')
    pg.evaluate("location.hash='checkout-17'"); pg.wait_for_selector('#checkout #termPick'); pg.click('#checkout .termcard[data-term="12m"]'); pg.wait_for_selector('#checkout .termcard.on[data-term="12m"]')
    ok(pg.inner_text('#coPrice') == 'US$69' and 'Pay US$69' in pg.inner_text('#payBtn'), 'C1 Adding a subject: the checkout offers both plans and prices the chosen one')
    ok(not errs, 'E1 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
