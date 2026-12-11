"""Production checkout without Paddle (bank transfer only). Run after
`ATOMIC_ENV=production VIETQR_BANK=VCB VIETQR_ACCOUNT=0011223344 VIETQR_NAME="CAMDAY TEST" node tools/write-config.mjs` with the server on :8765."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1360, 'height': 1000}, reduced_motion='reduce'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('https://img.vietqr.io/**', lambda r: r.fulfill(status=200, content_type='image/png', body=b''))
    pg.goto(BASE + '?reset=1'); pg.wait_for_timeout(700)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'p@example.com',password:'password123',name:'Minh Anh',birthYear:2014,grade:'Year 7',country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); location.hash='checkout-17'; })()""")
    pg.wait_for_timeout(1500)
    ok(pg.query_selector('#payBtn') is None and pg.query_selector('#noPay') is not None and pg.query_selector('#vietqr') is not None, 'P1 Production without Paddle: no test Pay button, the bank transfer instead')
    pg.evaluate("location.hash='plans'"); pg.wait_for_timeout(1500)
    pg.click('#plans [data-pick="17"]'); pg.wait_for_timeout(600)
    ok(pg.inner_text('#vqrNote').endswith(' 17') and '1.375.000đ' in pg.inner_text('#vqrTotal'), 'P2 Plans: choosing one subject puts it in the transfer')
    if pg.query_selector('#buyBundle'):
        pg.click('#buyBundle'); pg.wait_for_timeout(600)
        ok(pg.inner_text('#vqrNote').endswith('7 17 27') and '3.289.000đ' in pg.inner_text('#vqrTotal'), 'P3 The whole stage: one transfer of 2.990.000đ + 10% VAT = 3.289.000đ for the three subjects')
    ok(not pg.evaluate("Core.enrolled(17)"), 'P4 Nothing opens before the money is confirmed')
    ok(not errs, 'P5 No page errors ' + ' | '.join(errs[:3]))
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); sys.exit(1 if fails else 0)
