"""International card through Dodo Payments (the test gives the page a config with CARD_PAY=dodo): the plans wizard sends the card choice to the
checkout, the trip back (?card=back) waits for the courses and greets; a cancelled payment says nothing was charged. Server on :8765."""
import os, sys
from playwright.sync_api import sync_playwright
from _nostory import config
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
SIGNUP = """(async()=>{ await Backend.signUp({email:'card@example.com',password:'password123',name:'Anna Lee',birthYear:2014,grade:'Year 7',stage:7,country:'GB',schoolOther:'Camday'}); await Core.boot(Core.C); location.hash='home'; })()"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = config(b.new_page(viewport={'width': 1200, 'height': 900}), CARD_PAY='dodo'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#heroStart')
    ok(pg.evaluate("ATOMIC_CONFIG.cardPay") == 'dodo', 'C0 Preview built with CARD_PAY=dodo')
    pg.evaluate(SIGNUP); pg.wait_for_timeout(1500)
    pg.evaluate("location.hash='plans'"); pg.wait_for_selector('#termPick')
    pg.click('.termcard[data-term="12m"]'); pg.wait_for_selector('.termcard.on[data-term="12m"]'); pg.click('#wizNext'); pg.wait_for_selector('.wizsub[data-pick]')
    pg.click('.wizsub[data-pick="7"]'); pg.click('.wizsub[data-pick="17"]'); pg.click('#wizNext'); pg.wait_for_selector('.wizpay[data-pay="intl"]')
    card = pg.inner_text('.wizpay[data-pay="intl"]')
    ok('International card' in card and 'US$133' in card and 'Coming soon' not in card and pg.get_attribute('.wizpay[data-pay="intl"]', 'disabled') is None,
       f'C1 Step 3: the card choice is open for the 1-year plan, two subjects, US$133 ({card.splitlines()[:3]})')
    pg.click('.wizpay[data-pay="intl"]'); pg.click('#wizNext'); pg.wait_for_selector('#wizPay')
    ok('Dodo Payments' in pg.inner_text('#cardNote') and 'US$133' in pg.inner_text('#wizPay') and '(test)' not in pg.inner_text('#wizPay'), 'C2 Step 4: says the payment happens on Dodo\'s secure page, Pay US$133')
    pg.click('#wizPay'); pg.wait_for_selector('#paidWelcome', timeout=20000)
    rows = pg.evaluate("Backend.enrolments(Core.cur().id).then(r => r.filter(x => x.status === 'active').map(x => x.stage + ':' + x.term).sort())")
    ok(rows == ['17:12m', '7:12m'], f'C3 Back from the checkout: both courses open for 1 year ({rows})')
    w = pg.inner_text('.modal')
    ok('Congratulations' in w and 'Science · Stage 7' in w and 'Mathematics · Stage 7' in w and 'Go to the course' in w and not any(x in w for x in ('Chúc mừng', 'Khoá học', 'Để sau')), 'C4 The welcome screen is in English, greets and names the two courses')
    ok('card=' not in pg.evaluate('location.search') and pg.evaluate("Backend.cardPending()") is None, 'C5 The address is cleaned and the pending payment is cleared')
    # a cancelled payment
    pg.evaluate("Backend.cardPending({ lid: Core.cur().id, stages: [27], term: '6m', at: Date.now() })")
    pg.goto(BASE + '?card=back&status=failed#home'); pg.wait_for_selector('.toast', timeout=10000)
    ok('not completed' in pg.inner_text('body') and pg.evaluate("Backend.cardPending()") is None and pg.query_selector('#paidWelcome') is None, 'C6 Cancelled at Dodo: "nothing was charged", no welcome, pending cleared')
    # a visitor who picked Vietnamese gets the same welcome in Vietnamese
    pg.evaluate("localStorage.setItem('camday.lang', 'vi'); Backend.cardPending({ lid: Core.cur().id, stages: [7, 17], term: '12m', at: Date.now() })")
    pg.goto(BASE + '?card=back#home'); pg.wait_for_selector('#paidWelcome', timeout=20000); pg.wait_for_timeout(800)
    w = pg.inner_text('.modal')
    ok('Chúc mừng' in w and 'Khoa học · Stage 7' in w and 'Vào khoá học' in w, f'C8 Vietnamese chosen: the welcome is in Vietnamese ({w!r})')
    pg.evaluate("localStorage.removeItem('camday.lang')")
    ok(not errs, 'C7 No page errors ' + ' | '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
