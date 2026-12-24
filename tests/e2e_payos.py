"""payOS checkout as production has it (no card payment; the old VietQR account is still in the settings). Run after
`ATOMIC_ENV=production PAYOS=on VIETQR_BANK=OLDBANK VIETQR_ACCOUNT=0099887766 VIETQR_NAME="OLD OWNER" node tools/write-config.mjs` with the server on :8765."""
import os, sys
from playwright.sync_api import sync_playwright
from family_help import account, permissions
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
SIGNUP = """(async()=>{ await Backend.signUp({email:'payos@example.com',password:'password123',name:'Minh Anh',birthYear:2014,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); location.hash='home'; })()"""
PENDING = "Backend.cardPending({ lid: Core.cur().id, stages: [%s], term: '6m', order: '%s', at: Date.now() })"   # preview: the order number is payOS's answer
OLD = ('OLDBANK', '0099887766', 'OLD OWNER', 'img.vietqr.io')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 390, 'height': 844}, reduced_motion='reduce'); errs = []; seen = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('request', lambda r: seen.append(r.url))
    clean = lambda: not any(x in pg.content() for x in OLD)
    pg.goto(BASE + '?reset=1'); pg.wait_for_timeout(700)
    cfg = pg.evaluate('JSON.stringify(ATOMIC_CONFIG)')
    ok(pg.evaluate('ATOMIC_CONFIG.payos') is True and not any(x in cfg for x in OLD), 'Y1 PAYOS=on: the old account is not published, even while its settings are still there')
    pg.evaluate(SIGNUP); pg.wait_for_timeout(1500)
    # plan → subjects → payment method → payOS
    pg.evaluate("location.hash='plans'"); pg.wait_for_selector('#termPick')
    pg.click('.termcard[data-term="12m"]'); pg.wait_for_selector('.termcard.on[data-term="12m"]'); pg.click('#wizNext'); pg.wait_for_selector('.wizsub[data-pick="7"]')
    ok('1.750.000đ' in pg.inner_text('.wizsub[data-pick="7"]'), 'Y2 Prices stay in đồng')
    pg.click('.wizsub[data-pick="7"]'); pg.wait_for_selector('.wizsub.on[data-pick="7"]'); pg.click('#wizNext'); pg.wait_for_selector('.wizpay[data-pay="vn"]')
    ok(pg.query_selector('.wizpay[data-pay="vn"].off') is None and '1.750.000đ' in pg.inner_text('.wizpay[data-pay="vn"]'), 'Y3 Step 3: the Vietnamese bank transfer is open')
    pg.click('.wizpay[data-pay="vn"]'); pg.wait_for_selector('.wizpay.on[data-pay="vn"]'); pg.click('#wizNext'); pg.wait_for_selector('#payosPay')
    t = pg.inner_text('#payos')
    ok(pg.inner_text('#vqrTotal') == '1.925.000đ' and pg.inner_text('#vqrTax') == '175.000đ' and '1.925.000đ' in pg.inner_text('#payosPay') and '1 năm' in pg.inner_text('#orderBox'), 'Y4 Step 4: plan, fee, VAT and total 1.925.000đ')
    ok('CÔNG TY TNHH' in t and 'ATOMIC' in t and pg.query_selector('#vqrPaid') is None and clean(), 'Y5 The company is named as the receiver; nothing of the old account is left')
    ok(pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'Y6 Fits a phone screen'); pg.screenshot(path='/tmp/payos_card.png', full_page=True)
    # the server says no: the message shows and the button works again
    pg.evaluate("window.__buy = Backend.buyCourses; Backend.buyCourses = async () => { throw Object.assign(new Error('x'), { code: 'payments_unavailable' }); }; 0")
    pg.check('#orderAgree'); pg.click('#payosPay'); pg.wait_for_function("document.querySelector('#payos').innerText.includes('could not load')")
    ok(not pg.is_disabled('#payosPay'), 'Y7 payOS cannot be reached: a message, and the button can be pressed again')
    # the browser's Back button from payOS's page brings the old page back with the button still waiting
    pg.evaluate("Backend.buyCourses = async (lid, stages, amount, term, via) => { window.__via = via; Backend.cardPending({ lid, stages, term, order: 'PENDING', at: Date.now() }); return new Promise(() => { }); }; 0")
    pg.check('#orderAgree'); pg.click('#payosPay'); pg.wait_for_function("window.__via === 'payos'"); stuck = pg.is_disabled('#payosPay')
    pg.evaluate("dispatchEvent(new PageTransitionEvent('pageshow', { persisted: true }))"); pg.wait_for_function("document.querySelector('#payosPay') && !document.querySelector('#payosPay').disabled", timeout=8000)
    ok(stuck and pg.query_selector('#paidWelcome') is None, 'Y8 Back from payOS without paying: the pay button is ready again')
    # pay
    pg.evaluate("Backend.buyCourses = window.__buy.bind(Backend); 0"); pg.check('#orderAgree'); pg.click('#payosPay'); pg.wait_for_selector('#paidWelcome', timeout=20000)
    rows = pg.evaluate("Backend.enrolments(Core.cur().id).then(r => r.filter(x => x.status === 'active').map(x => x.stage + ':' + x.term).sort())")
    ok(rows == ['7:12m'] and 'Science · Stage 7' in pg.inner_text('.modal'), f'Y9 Paid: the course opens for 1 year and the family is greeted ({rows})')
    ok(pg.evaluate('location.search') == '' and pg.evaluate('Backend.cardPending()') is None, 'Y10 The address is cleaned and the order is no longer waited for')
    # cancelled on payOS's page
    pg.evaluate(PENDING % ('27', 'CANCELLED')); pg.goto(BASE + '?card=back&code=00&cancel=true&status=CANCELLED&orderCode=1#home'); pg.wait_for_selector('.toast', timeout=10000)
    ok('not completed' in pg.inner_text('body') and pg.evaluate('Backend.cardPending()') is None and pg.query_selector('#paidWelcome') is None, 'Y11 Cancelled: "nothing was charged", no welcome')
    # an order nobody paid: a later visit says nothing and keeps it; one that was paid meanwhile is greeted
    pg.evaluate(PENDING % ('27', 'PENDING')); pg.goto(BASE + '?later=1#home'); pg.wait_for_selector('#wrap'); pg.wait_for_timeout(2500)
    ok(pg.evaluate('Backend.cardPending().order') == 'PENDING' and pg.query_selector('#paidWelcome') is None and pg.query_selector('.toast') is None, 'Y12 An unpaid order: quiet on the next visit')
    pg.evaluate("Backend.cardPending({ ...Backend.cardPending(), order: 'PAID', at: Date.now() - 20 * 36e5 }); Backend.enrol(Core.cur().id, 27, '1', '6m')"); pg.wait_for_timeout(300)
    pg.goto(BASE + '?later=2#home'); pg.wait_for_selector('#paidWelcome', timeout=15000)
    ok('English (ESL) · Stage 7' in pg.inner_text('.modal'), 'Y13 Paid while Camday was closed: the next day the course is open and greeted')
    # the order page of one course
    pg.evaluate("document.querySelectorAll('.modal .btn').forEach(x => x.textContent === 'Later' && x.click()); location.hash='checkout-17'"); pg.wait_for_selector('#payosPay')
    ok(pg.query_selector('#payBtn') is None and 'bank transfer' in pg.inner_text('#noPay') and pg.inner_text('#vqrTotal').endswith('đ') and clean(), 'Y14 One course (#checkout): the same payOS card')
    # a new family picks its courses at sign-up and lands on payOS, also where the international card is open (staging)
    for card in ('off', 'dodo'):
        cfg = open('web/config.js', encoding='utf8').read().replace('"cardPay": "off"', f'"cardPay": "{card}"')
        pg.route('**/config.js', lambda r: r.fulfill(content_type='application/javascript', body=cfg))
        pg.goto(BASE + f'?reset=1&card_is={card}#signup'); pg.wait_for_selector('#whoParent'); account(pg, 'Minh Tran', card + '@example.com')
        pg.wait_for_selector('#suYear'); pg.select_option('#suYear', index=6); pg.select_option('#suGrade', index=6); pg.fill('#suSchool', 'Test School'); pg.click('#suNext2')
        pg.wait_for_selector('.su-stage'); pg.click('.su-stage[data-stage="7"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); pg.click('#plSkip'); permissions(pg); pg.wait_for_selector('.su-plan[data-plan="17"]')
        pg.evaluate("document.querySelectorAll('.su-plan.on').forEach(x => x.click())"); pg.click('.su-plan[data-plan="17"]'); told = pg.query_selector('#suBank') is not None; pg.click('#suBtn')
        pg.wait_for_selector('#payosPay', timeout=15000)
        ok(pg.evaluate('ATOMIC_CONFIG.cardPay') == card and told and pg.evaluate("location.hash") == '#plans-4' and pg.inner_text('#vqrTotal') == '1.375.000đ' and not pg.evaluate('Core.enrolled(17)') and clean(), f'Y15 Sign-up with one subject (card {card}): the account, then the payOS step; nothing is open yet')
    ok(not any('vietqr.io' in u for u in seen), 'Y17 The old QR picture was never asked for')
    ok(not errs, 'Y16 No page errors ' + ' | '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
