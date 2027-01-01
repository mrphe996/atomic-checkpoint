"""A phone or a tablet is turned while a page is open (TURN-01; the owner, 2 Jan 2027: try the new look on iPhone and iPad, "nhất là lúc xoay máy").
Every screen is opened upright, turned on its side and back, without loading it again. On its side: no page wider than the window, nothing on top of a control, the film and its buttons fit the window together, the bars that stay on the screen leave more than half of it. Upright again: the page is as it was before.
And on a phone: no field with letters under 16 px. An iPhone makes the page bigger when such a field is touched and leaves it big (FIELD-16-01).
In Chrome: python3 tests/e2e_turn.py [size …]. In the engine of Safari: docs/camday-knowledge/standards/safari.md"""
import ast, os, sys
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo, testkeys
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; HERE = os.path.dirname(os.path.abspath(__file__))
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
def const(file, name): return next(ast.literal_eval(x.value) for x in ast.parse(open(os.path.join(HERE, file), encoding='utf-8').read()).body if isinstance(x, ast.Assign) and getattr(x.targets[0], 'id', '') == name)   # a string of another test, without running that test
LOOK = const('e2e_look.py', 'LOOK')
SIZES = {'iPhone': ((390, 664), (844, 340)), 'small iPhone': ((375, 553), (667, 331)), 'iPad': ((820, 1106), (1180, 746))}   # what Safari leaves of the screen beside its own bars
SHAPE = "() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight, ...[...document.querySelectorAll('#main > *, .froom > *, #wrap > *')].filter(e => e.checkVisibility()).map(e => { const r = e.getBoundingClientRect(); return Math.round(r.width) * 10000 + Math.round(r.height); })]"
BARS = """() => { const vh = innerHeight, bad = [], h = []; for (const e of document.querySelectorAll('body *')) { const s = getComputedStyle(e); if (s.position !== 'fixed' || !e.checkVisibility() || e.closest('.toast,.confetti,.sr-only')) continue; const r = e.getBoundingClientRect(); if (r.width < innerWidth * .6 || r.height < 20 || r.height > vh * .9) continue; h.push([Math.max(0, r.top), Math.min(vh, r.bottom)]); }
  const t = document.querySelector('.top'), q = t && getComputedStyle(t).position === 'sticky' && t.checkVisibility() && t.getBoundingClientRect(); if (q) h.push([0, q.height]); let used = 0, end = 0; h.sort((a, b) => a[0] - b[0]).forEach(([a, b]) => { used += Math.max(0, b - Math.max(a, end)); end = Math.max(end, b); });
  if (used > vh / 2) bad.push(`the bars take ${Math.round(used)} of ${vh} px`); for (const f of document.querySelectorAll('.pwrap,.xp-video')) if (f.checkVisibility() && f.getBoundingClientRect().height > vh - 8) bad.push(`the film with its buttons is ${Math.round(f.getBoundingClientRect().height)} px high in a window of ${vh}`); return bad; }"""
FIELDS = "() => [...document.querySelectorAll('input:not([type=checkbox],[type=radio],[type=range],[type=hidden],[type=file]),select,textarea')].filter(e => e.checkVisibility() && parseFloat(getComputedStyle(e).fontSize) < 16).map(e => (e.id ? '#' + e.id : e.className || e.name || e.tagName) + ' ' + getComputedStyle(e).fontSize)"
SIGNUP = "async () => { await Backend.signUp({ email: 'turn@example.com', password: 'password123', name: 'Tess', birthYear: new Date().getFullYear() - 12, grade: 'Year 7', stage: 7, country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); }"
ROOMS = [(7, 1, ['home', 'stage-7', 'u-1', 'v-1-1', 'ex-1-1', 'ws-1-1', 'xp', 'map', 'bank', 'tests', 'test', 'profile', 'words', 'plans', 'settings', 'pc-7', 'checkpoint']), (17, 1, ['home', 'ex-1-1']), (27, 1, ['v-1-1', 'ex-1-1', 'sp-1-1']), (4, 1, ['home', 'stage-4', 'u-1', 'v-1-1', 'ex-1-1']), (22, 1, ['stage-22', 'ex-1-1', 'gm-1-1'])]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    for size in sys.argv[1:] or SIZES:
        (w, h), side = SIZES[size]; phone = w < 700; ctx = b.new_context(viewport={'width': w, 'height': h}, is_mobile=phone, has_touch=True, reduced_motion='reduce'); pg = fakevideo(nostory(testkeys(ctx.new_page(), 'stage7-unit01'))); pg.on('pageerror', lambda e: errs.append(str(e)[:160])); small = []
        def turn(to): pg.set_viewport_size({'width': to[0], 'height': to[1]}); pg.wait_for_timeout(500)
        def try_(who, r):
            pg.evaluate("r => { location.hash = 'x'; location.hash = r; }", r); pg.wait_for_timeout(800)
            if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway'); pg.wait_for_timeout(300); pg.evaluate("r => { location.hash = r; }", r); pg.wait_for_timeout(800)
            pg.evaluate("() => { scrollTo(0, 0); document.querySelectorAll('.toast,.xptoast,.lvtoast').forEach(e => e.remove()); }"); was = pg.evaluate(SHAPE); small.extend(x for x in pg.evaluate(FIELDS) if phone and x not in small)
            turn(side); bad = pg.evaluate(LOOK, [False, False, '']) + pg.evaluate(BARS); small.extend(x for x in pg.evaluate(FIELDS) if phone and x not in small); turn((w, h)); pg.evaluate('scrollTo(0, 0)'); now = pg.evaluate(SHAPE)
            if len(was) != len(now) or any(abs(x - y) > 4 and abs(x // 10000 - y // 10000) + abs(x % 10000 - y % 10000) > 8 for x, y in zip(was, now)): bad.append(f'upright again it is not as before: {[(x, y) for x, y in zip(was, now) if x != y][:3] or (len(was), len(now))}')
            ok(not bad, f'T1 {size}: {who} #{r}' + (': ' + '; '.join(bad[:5]) if bad else ''))
        pg.goto(BASE + '?reset=1'); pg.wait_for_selector('.h2-page2')
        for r in ('welcome', 'signin', 'signup', 'pricing', 'stage-7', 'v-3-1'): try_('visitor', r)
        pg.evaluate(SIGNUP); pg.wait_for_timeout(1500)
        for stage, unit, routes in ROOMS:
            pg.evaluate("async ([g, n]) => { await Core.switchStage(g); await Core.switchUnit(n); const st = Core.cur(); Core.C.sections.forEach(s => { const v = Core.vstate(st, s.id); v.completed = true; s.stops.forEach(x => { v.stops[x.id] = { done: true, ok: true, tries: 1 }; }); }); Core.persist(); }", [stage, unit]); pg.wait_for_timeout(700)
            for r in routes: try_(f'course {stage}', r)
        if phone: ok(not small, f'T2 {size}: every field has letters of 16 px or more {small[:12]}')
        ctx.close()
    ok(not errs, f'T9 No page error {errs[:3]}'); b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(f'{len(LOG) - len(bad)} passed, {len(bad)} failed'); sys.exit(bool(bad))
