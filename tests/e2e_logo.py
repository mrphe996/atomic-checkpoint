"""The logo turns round with the page (LOGO-DARK-01, the owner, 2 Jan 2027): in the light a black tile with a white C, in the dark a white tile with a black C and white letters beside it, with no box behind it.
The bar at the top (long logo, square one on a phone), the foot of the page, the start screen and the screen between two courses. python3 tests/e2e_logo.py  (needs `node tools/dev-server.mjs`)"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from playwright.sync_api import sync_playwright
from _nostory import nostory
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
def look(e):   # the colours of the tile, of the C and of the letters: white, black or the colour itself
    i = Image.open(io.BytesIO(e.screenshot(animations='disabled'))).convert('RGB'); long = i.width > 2 * i.height; k = lambda c: 'white' if min(c) > 215 else 'black' if max(c) < 60 else '#%02x%02x%02x' % c
    return [k(i.getpixel((int(x / (409 if long else 96) * i.width), i.height // 2))) for x in ((8, 20.75, 295) if long else (8, 20.75))]   # places in the drawing (409 by 96, the square one 96 by 96): inside the tile, on the stroke of the C, on the stem of the d
WANT = {'light': ['black', 'white', 'black'], 'dark': ['white', 'black', 'white']}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    for w, h in ((1280, 900), (390, 844)):
        ctx = b.new_context(viewport={'width': w, 'height': h}, is_mobile=w < 700, has_touch=w < 700, device_scale_factor=3, reduced_motion='reduce'); pg = nostory(ctx.new_page()); pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
        pg.goto(BASE); pg.wait_for_function('window.Core && Core.C && window.AtomicTheme'); pg.wait_for_timeout(700); got = {}
        for mode in ('light', 'dark', 'light again'):
            if mode != 'light': pg.evaluate("document.querySelector('#modeBtn').click()"); pg.wait_for_timeout(500)   # the button itself: the logo changes at once, without loading the page again
            pg.evaluate("scrollTo(0, 0)"); got[mode] = [look(pg.query_selector('.brand img')), *([look(pg.query_selector('.fbrand > img'))] if w > 700 else [])]   # on a phone the foot of the page has no logo
            pg.evaluate("() => { Loading.overlay('', new Promise(r => { window.endLo = r; })); }"); pg.wait_for_timeout(600); got[mode].append(look(pg.query_selector('.loadover svg, .loadover img'))); pg.evaluate("endLo()"); pg.wait_for_timeout(400)
        want = lambda m: [WANT[m]] * 3 if w > 700 else [WANT[m][:2], WANT[m]]
        ok(got['light'] == want('light') == got['light again'] and got['dark'] == want('dark'), f'{w} px: the logo of the top, the foot and the screen between two courses turns round and back {got}')
        for mode in ('light', 'dark'):   # the start screen stands before any file of the page is there
            pg.evaluate(f"AtomicTheme.setMode('{mode}')"); q = nostory(ctx.new_page()); q.route('**/core.js', lambda r: None); q.goto(BASE, wait_until='commit'); q.wait_for_selector('#splash .sp-logo'); q.wait_for_timeout(500); x = look(q.query_selector('#splash .sp-logo')); ok(x == WANT[mode], f'{w} px, {mode}: the start screen {x}'); q.unroute_all(behavior='ignoreErrors'); q.close()
        ctx.close()
    ok(not errs, f'no page errors {errs[:2]}'); b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(f'{len(LOG) - len(bad)}/{len(LOG)} passed'); sys.exit(bool(bad))
