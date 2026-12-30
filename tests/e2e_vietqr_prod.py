"""Production checkout without Paddle (bank transfer only); the test gives the page this config itself. Server on :8765."""
import os, sys
from playwright.sync_api import sync_playwright
from _nostory import config
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = config(b.new_page(viewport={'width': 1360, 'height': 1000}, reduced_motion='reduce'), ATOMIC_ENV='production', VIETQR_BANK='VCB', VIETQR_ACCOUNT='0011223344', VIETQR_NAME='CAMDAY TEST'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('https://img.vietqr.io/**', lambda r: r.fulfill(status=200, content_type='image/png', body=b''))
    pg.goto(BASE + '?reset=1'); pg.wait_for_timeout(700)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'p@example.com',password:'password123',name:'Minh Anh',birthYear:2014,grade:'Year 7',country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); location.hash='checkout-17'; })()""")
    pg.wait_for_timeout(1500)
    ok(pg.query_selector('#payBtn') is None and pg.query_selector('#noPay') is not None and pg.query_selector('#vietqr') is not None, 'P1 Production without Paddle: no test Pay button, the bank transfer instead')
    def bank_for(pick):
        pg.evaluate("location.hash='plans-1'"); pg.wait_for_selector('#wizNext'); pg.click('.termcard[data-term="6m"]'); pg.wait_for_selector('.termcard.on[data-term="6m"]'); pg.click('#wizNext')
        pg.wait_for_selector(f'.wizsub[data-pick="{pick}"]'); pg.click(f'.wizsub[data-pick="{pick}"]'); pg.wait_for_selector(f'.wizsub.on[data-pick="{pick}"]'); pg.click('#wizNext'); pg.wait_for_selector('.wizpay[data-pay="vn"]')
    bank_for('17')
    ok(pg.query_selector('.wizpay.off[data-pay="intl"]') is not None and 'Coming soon' in pg.inner_text('.wizpay[data-pay="intl"]'), 'P6 Production without Paddle: the international card shows "Coming soon" and cannot be chosen')
    pg.click('.wizpay[data-pay="vn"]'); pg.wait_for_selector('.wizpay.on[data-pay="vn"]'); pg.click('#wizNext'); pg.wait_for_selector('#vietqr')
    ok(pg.inner_text('#vqrNote').endswith(' 17') and '1.375.000đ' in pg.inner_text('#vqrTotal'), 'P2 Plans: choosing one subject puts it in the transfer')
    bank_for('7 17 27'); pg.click('.wizpay[data-pay="vn"]'); pg.wait_for_selector('.wizpay.on[data-pay="vn"]'); pg.click('#wizNext'); pg.wait_for_selector('#vietqr')
    ok(pg.inner_text('#vqrNote').endswith('7 17 27') and '3.289.000đ' in pg.inner_text('#vqrTotal'), 'P3 The whole stage: one transfer of 2.990.000đ + 10% VAT = 3.289.000đ for the three subjects')
    # two subjects: tap one, then another
    pg.evaluate("location.hash='plans-1'"); pg.wait_for_selector('#wizNext'); pg.click('#wizNext'); pg.wait_for_selector('.wizsub[data-pick="7"]')
    if pg.query_selector('.wizsub.on'):
        pg.click('.wizsub[data-pick="7 17 27"]') if pg.query_selector('.wizsub.on[data-pick="7 17 27"]') else None
        for k in ('7', '17', '27'):
            if pg.query_selector(f'.wizsub.on[data-pick="{k}"]'): pg.click(f'.wizsub[data-pick="{k}"]'); pg.wait_for_timeout(200)
    pg.click('.wizsub[data-pick="7"]'); pg.wait_for_selector('.wizsub.on[data-pick="7"]'); pg.click('.wizsub[data-pick="17"]'); pg.wait_for_selector('.wizsub.on[data-pick="17"]')
    ok(pg.query_selector('.wizsub.on[data-pick="7"]') is not None and '2.500.000đ' in pg.inner_text('#wizTotal') and pg.query_selector('.wizsub.on[data-pick="7 17 27"]') is None, 'P7 Two subjects can be chosen together: Science + Mathematics, 2.500.000đ + VAT')
    pg.click('#wizNext'); pg.wait_for_selector('.wizpay[data-pay="vn"]'); pg.click('.wizpay[data-pay="vn"]'); pg.wait_for_selector('.wizpay.on[data-pay="vn"]'); pg.click('#wizNext'); pg.wait_for_selector('#vietqr')
    ok(pg.inner_text('#vqrNote').endswith(' 7 17') and '2.750.000đ' in pg.inner_text('#vqrTotal'), 'P8 The transfer is for the two subjects: 2.750.000đ with "7 17" in the note')
    # a transfer reported long ago with no money: the dashboard no longer says "1–2 minutes"
    pg.evaluate("Backend.report({ learnerId: Core.cur().id, kind: 'billing', message: 'VietQR: CAMDAY ABCDEF12 7 17 · 2.750.000đ' })"); pg.wait_for_timeout(300)
    pg.evaluate("location.hash='home'"); pg.wait_for_selector('#payWait')
    ok('1–2 minutes' in pg.inner_text('#payWait'), 'P9 Just reported: "being checked (1–2 minutes)"')
    pg.add_init_script("""(() => { for (const k of Object.keys(localStorage)) { const v = localStorage.getItem(k); if (v && v.includes('ABCDEF12')) { const d = JSON.parse(v); for (const a of Object.values(d.accounts || {})) for (const r of (a.reports || [])) if (String(r.message).includes('ABCDEF12')) r.created_at = new Date(Date.now() - 2 * 3600e3).toISOString(); localStorage.setItem(k, JSON.stringify(d)); } } })()""")   # before the page loads: the open page would save its own copy on leaving
    pg.goto(BASE + '?again=1#home'); pg.wait_for_selector('#payWait', timeout=10000)   # not reload: the first address carries ?reset=1
    t = pg.inner_text('#payWait')
    ok('has not received your payment' in t and '1–2 minutes' not in t and pg.query_selector('#payWait a[href="#plans"]') is not None, 'P10 Two hours later with no money: "Camday has not received your payment", with "Pay again"')
    ok(not pg.evaluate("Core.enrolled(17)"), 'P4 Nothing opens before the money is confirmed')
    ok(not errs, 'P5 No page errors ' + ' | '.join(errs[:3]))
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); sys.exit(1 if fails else 0)
