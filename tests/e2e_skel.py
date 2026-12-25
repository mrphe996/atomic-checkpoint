"""Loading placeholders: every page (route) gets the skeleton in its own shape, each shape draws its own parts,
and a slow first load shows the shape of the page being opened. Run with the site served at BASE."""
import os, re, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])

# route -> shape, one or more routes for every page the app has (see render() in web/app.js)
ROUTES = {
    'exam': ['pcx-mat9-g-p1', 'cpx-S1', 'chx-maths-01', 'chp-maths-01', 'fx-7', 'ctest-abc', 'ex-3-2', 'test', 'drill', 'review'],
    'result': ['pcr-mat9-g-p1', 'pcr-sci7-p1~2', 'cpr-S1', 'chr-maths-01', 'fres-7', 'ppm-123e4567-e89b-12d3-a456-426614174000', 'result', 'remedial'],
    'print': ['pcd-mat9-g-p1', 'pcms-sci7-p1', 'pp-123e4567-e89b-12d3-a456-426614174000'],
    'video': ['v-3-1', 'vw-3-1', 'xp'],
    'reading': ['rd-3-1', 'gr-3-1', 'ws-3-1', 'sp-3-1', 'lab-3-1', 'gm-3-1'],
    'profile': ['profile', 'cert'],
    'form': ['signin', 'signup', 'forgot', 'verify', 'contact', 'settings', 'checkout-7', 'unsub-123e4567-e89b-12d3-a456-426614174000'],
    'console': ['admin', 'staff', 'teacher', 'school'],
    'landing': ['welcome', 'schools'],
    'plans': ['pricing', 'plans'],
    'unit': ['unit', 'u-3'],
    'map': ['map'],
    'article': ['terms', 'privacy', 'privacy-kids', 'cookies', 'refund', 'help', 'news'],
    'rows': ['stage-7', 'pc', 'pc-19', 'chl-maths', 'gaps-7-3', 'bank', 'board', 'tests', 'checkpoint', 'final', 'topic', 'words', 'strengths', 'target'],
    'cards': ['home', 'courses', 'courses-science', 'course-maths-9', 'level', 'games', 'game-quiz', 'challenge'],
}
# the part that only that shape draws
MARK = {'exam': '.skhead', 'result': '.skring', 'print': '.skpaper', 'video': '.skvideo', 'reading': '.skq', 'profile': '.skavatar',
        'form': '.skform', 'console': '.sktr', 'landing': '.skhero .skbtn', 'plans': '.skgrid .skbtn', 'unit': '.skhero', 'map': '.skmap',
        'article': '.skcard', 'rows': '.skrow', 'cards': '.skgrid .sq'}

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 390, 'height': 844}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE); pg.wait_for_function("window.Loading && !document.getElementById('splash')", timeout=60000)

    wrong = [(r, k, got) for k, rs in ROUTES.items() for r in rs for got in [pg.evaluate('r => Loading.kindFor(r)', r)] if got != k]
    ok(not wrong, 'S1 Every route gets the skeleton in its own shape ' + '; '.join(f'{r}: {g} not {k}' for r, k, g in wrong[:5]))

    bad = []
    for k, sel in MARK.items():
        has = pg.evaluate("([k, sel]) => { const s = Loading.skeleton(k); document.body.append(s); const r = !!s.querySelector(sel) && s.getAttribute('aria-busy') === 'true'; s.remove(); return r; }", [k, sel])
        if not has: bad.append(k)
    ok(not bad, 'S2 Each shape draws its own parts and is marked busy ' + ', '.join(bad))
    sigs = {k: pg.evaluate("k => [...Loading.skeleton(k).querySelectorAll('*')].map(e => e.className).join(' ')", k) for k in MARK}
    ok(len(set(sigs.values())) == len(sigs), 'S3 No two shapes are the same')
    ok(pg.evaluate("Loading.kindFor('something-new') === 'cards'"), 'S4 A page not in the list falls back to cards')

    # a slow first load: the splash, then the shape of the page being opened, then the page
    for route, sel in [('', '.skgrid'), ('#board', '.skrow'), ('#pcx-mat9-g-p1', '.skhead'), ('#signin', '.skform'), ('#terms', '.skcard')]:
        q = b.new_page(viewport={'width': 390, 'height': 844}); q.route('**/content/**', lambda rt: None)   # the lessons do not come at all: the page must stand there without them
        q.goto(BASE + route, wait_until='commit'); q.wait_for_selector('#splash', state='attached', timeout=20000)
        try: q.wait_for_function("sel => !!document.querySelector('#app .bootbar') && !!document.querySelector('#app ' + sel) && !document.getElementById('splash')", arg=sel, timeout=20000); shown = True
        except Exception: shown = False
        ok(shown, f'S5 Slow first load of {route or "#home"} shows the splash, then its own skeleton')
        q.unroute_all(behavior='ignoreErrors'); q.close()

    dark = b.new_page(viewport={'width': 390, 'height': 844}); dark.add_init_script("localStorage.setItem('atomic.mode','dark')")
    dark.goto(BASE); dark.wait_for_function("window.Loading && !document.getElementById('splash')", timeout=60000)
    bg = dark.evaluate("() => { const s = Loading.skeleton('landing'); document.body.append(s); const c = getComputedStyle(s.querySelector('.skhero')).backgroundColor; s.remove(); return c; }")
    lum = (lambda r, g, bl: 0.2126 * r + 0.7152 * g + 0.0722 * bl)(*[int(x) for x in re.findall(r'\d+', bg)[:3]])
    ok(lum < 90, f'S6 In dark mode the welcome-page skeleton panel is dark ({bg})')
    dark.close()
    ok(not errs, 'S7 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
