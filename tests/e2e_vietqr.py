"""VietQR checkout (preview build). Run after `VIETQR_BANK=VCB VIETQR_ACCOUNT=0011223344 VIETQR_NAME="CAMDAY TEST" node tools/write-config.mjs` with the range server on :8765."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1360, 'height': 1000}, reduced_motion='reduce'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('https://img.vietqr.io/**', lambda r: r.fulfill(status=200, content_type='image/png', body=b''))
    pg.goto(BASE + '?reset=1'); pg.wait_for_timeout(700)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'vn@example.com',password:'password123',name:'Minh Anh',birthYear:2014,grade:'Year 7',country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); location.hash='checkout-17'; })()""")
    pg.wait_for_timeout(1500)
    src = pg.get_attribute('#vietqr img', 'src') or ''; note = pg.inner_text('#vqrNote') if pg.query_selector('#vqrNote') else ''
    ok('img.vietqr.io/image/VCB-0011223344-compact2.png?amount=1250000' in src and note.startswith('CAMDAY ') and note.endswith(' 17'), 'V1 One course: QR for 1.250.000đ with note "CAMDAY <id> 17"')
    ok('1.250.000đ' in pg.inner_text('#vietqr'), 'V2 Amount shown in VND')
    pg.click('#vqrPaid'); pg.wait_for_timeout(600)
    rep = pg.evaluate("Backend.reports().then(r => r[0])")
    ok(rep and rep['kind'] == 'billing' and note in rep['message'], 'V3 "Tôi đã chuyển khoản" files a billing report with the transfer note')
    ok(not pg.evaluate("Core.enrolled(17)"), 'V4 The course stays closed until an admin opens it')
    ok(not errs, 'V5 No page errors ' + ' | '.join(errs[:3]))
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); sys.exit(1 if fails else 0)
