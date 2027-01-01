"""Games, simulations and the library under a finger (1 Jan 2027). Games in play with the longest words of the courses at level 14: no word leaves its tile, tiles stand 8 px apart, 44 px for every button, a phone on its side shows
the question and the whole game, the ways back work, nothing is lost while nobody looks. The tap room of Stages 1-2 on a phone on its side: answers beside the question. Simulations: the title has its own row, sliders, buttons and the small handles for a finger, words of a drawing can be read, nothing is cut.
Library: a late answer never writes into the newer tab, a list keeps its filter and its place, the tools of the makers are for staff. Usage: BASE=http://localhost:8765/ python3 tests/e2e_ux_play.py"""
import json, os, re, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tests')]
from playwright.sync_api import sync_playwright
from _nostory import nostory
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
LONG = ['personification', 'multiplication table', 'characteristic', 'non-flowering plant', 'photosynthesis', 'electromagnetic', 'xylophone', 'perpendicular', 'quadrilateral', 'unbalanced forces', 'natural resources', 'carbohydrates']
SIZES = {'small phone': (320, 640), 'phone': (390, 844), 'phone on its side': (844, 390), 'iPad': (820, 1180)}
HIT = "const hit = (e, x, y) => { const t = document.elementFromPoint(x, y); return !!t && (e === t || e.contains(t)); }, small = L => L.filter(e => { const r = e.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2; return r.width && !(r.height >= 43.5 || hit(e, x, y - 21) && hit(e, x, y + 21)) || !(r.width >= 43.5 || hit(e, x - 21, y) && hit(e, x + 21, y)); }).map(e => (e.id || e.className) + ' ' + Math.round(e.getBoundingClientRect().width) + ' x ' + Math.round(e.getBoundingClientRect().height));"
GAME = "() => { " + HIT + r"""
  const W = document.querySelector('#gameWrap'), bad = [], A = W.querySelector('#gArena').getBoundingClientRect(), rg = document.createRange();
  W.querySelectorAll('.gbal span, .gmc .fb b, .gmc .fb small, .gtile, .gmole b, .gslot').forEach(e => { if (!e.textContent.trim()) return; rg.selectNodeContents(e); const t = rg.getBoundingClientRect(), b = (e.closest('.fb') || e).getBoundingClientRect(); if (t.width > b.width + 1 || t.height > b.height + 2) bad.push('word out of its tile: ' + e.textContent); });
  const R = [...W.querySelectorAll('.gbal span, .gmc, .gtile, .ghole, .gctrl button')].map(e => [e, e.getBoundingClientRect()]).filter(([, r]) => r.width > 2);
  R.forEach(([e, r], i) => { if (!e.closest('.gctrl') && (r.left < A.left - 1 || r.right > A.right + 1)) bad.push('over the edge: ' + e.textContent.trim()); R.slice(0, i).forEach(([f, s]) => { const dx = Math.max(r.left, s.left) - Math.min(r.right, s.right), dy = Math.max(r.top, s.top) - Math.min(r.bottom, s.bottom); if (Math.max(dx, dy) < 7.5) bad.push(`${Math.round(Math.max(dx, dy))} px between ${f.textContent.trim()} and ${e.textContent.trim()}`); }); });
  small([...W.querySelectorAll('.gtop .gbtn, .hear, .gctrl button, .gtile')].filter(e => e.offsetParent && !e.disabled && e.getBoundingClientRect().bottom < innerHeight - 6)).forEach(x => bad.push('small: ' + x));
  if (document.documentElement.scrollWidth > innerWidth + 1) bad.push('page wider than the screen');
  return [...new Set(bad)]; }"""
SIM = "() => { " + HIT + r"""
  const bad = [], vw = document.documentElement.clientWidth, h = document.querySelector('.simhead h1'); if (document.documentElement.scrollWidth > vw + 1) bad.push(`page ${document.documentElement.scrollWidth} px wide`); if (h && h.getBoundingClientRect().width < vw * .8) bad.push(`title ${Math.round(h.getBoundingClientRect().width)} px wide`);
  document.querySelectorAll('button, .tabs a, .back, input[type=range]').forEach(e => { if (!e.offsetParent) return; const r = e.getBoundingClientRect(); if (r.height < 43.5 || r.width < 43.5) bad.push(`small: ${e.textContent || e.type} ${Math.round(r.width)} x ${Math.round(r.height)}`); });
  document.querySelectorAll('.stage svg.board').forEach(s => { const b = s.getBoundingClientRect(); s.querySelectorAll('text').forEach(t => { if (!t.textContent.trim() || t.closest('.art')) return; const r = t.getBoundingClientRect(), m = t.getScreenCTM(), fs = parseFloat(getComputedStyle(t).fontSize) * Math.hypot(m.a, m.b); if (!r.width) return; if (r.left < b.left - 2 || r.right > b.right + 2 || r.top < b.top - 2 || r.bottom > b.bottom + 2) bad.push('word cut: ' + t.textContent); if (fs < 8.2 && !/=/.test(t.textContent)) bad.push(`word of ${fs.toFixed(1)} px: ${t.textContent}`); }); });
  return [...new Set(bad)]; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    def page(w, h, **k):
        c = b.new_context(viewport={'width': w, 'height': h}, is_mobile=min(w, h) < 700, has_touch=True, reduced_motion='reduce', **k); pg = nostory(c.new_page()); pg.on('pageerror', lambda e: errs.append(str(e)[:160])); return pg
    # ---- the word games
    for size, (w, h) in SIZES.items():
        pg = page(w, h); pg.add_init_script("window.__signs = []; const F = CanvasRenderingContext2D.prototype.fillText; CanvasRenderingContext2D.prototype.fillText = function (t, x, y, m) { if (m) __signs.push([t, Math.min(m, this.measureText(t).width), parseFloat(this.font.split(' ')[1]) * this.canvas.getBoundingClientRect().width / 360]); return F.apply(this, arguments); };")
        pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
        pg.evaluate("(async () => { await Backend.signUp({ email: 'play@example.com', password: 'password123', name: 'Sam', birthYear: new Date().getFullYear() - 10, grade: 'Year 5', country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); await Core.switchStage(5); await Core.switchUnit(1); const st = Core.cur(), s = Core.C.sections[0], v = Core.vstate(st, s.id); v.completed = true; s.stops.forEach(x => { v.stops[x.id] = { done: true, ok: true, tries: 1 }; }); Core.persist(); })()"); pg.wait_for_timeout(1800)
        pg.evaluate("L => { Core.S.states.games = { xp: 3600, stage: 5, subj: 'all', best: {}, words: {}, played: 0 }; Core.C.sections[0].vocab = L.map((w, i) => ({ w, def: 'a feeling that something exciting or dangerous is about to happen', emoji: '🌱🎻📐🌞🧲🍞🐟🎈🚗🏠🍎⚡'.match(/./gu)[i] })); document.querySelectorAll('.demobar').forEach(e => e.remove()); }", LONG)
        bad = []
        def start(g): pg.evaluate("location.hash = 'u-1'"); pg.wait_for_selector('#unitTestCard'); pg.evaluate("location.hash = 'gm-1-1'"); pg.wait_for_selector(f'#gPick-{g}'); pg.evaluate("document.querySelectorAll('.toast,.xptoast,.lvtoast').forEach(e => e.remove())"); pg.evaluate(f"document.querySelector('#gPick-{g}').click()"); pg.wait_for_selector('#gPrompt > *'); pg.wait_for_timeout(350)
        for g in ('balloon', 'racer', 'memory', 'spell', 'whack'):
            start(g)
            for _ in range({'balloon': 7, 'whack': 3}.get(g, 1)): bad += [f'{g}: {x}' for x in pg.evaluate(GAME)]; pg.wait_for_timeout(420 if g in ('balloon', 'whack') else 0)
            if g == 'racer':
                pg.wait_for_timeout(500); signs = pg.evaluate('__signs'); wide = [s for s in signs if s[1] > 96]; low = [s for s in signs if s[2] < 8.5]
                bad += [f'racer: {n} {s}' for n, L in (('a word leaves its sign', wide), ('words too small', low), ('no signs', [] if signs else [0])) for s in L[:1]]
            if size == 'phone on its side': bad += pg.evaluate("g => { const r = s => document.querySelector(s).getBoundingClientRect(); return (g === 'memory' ? ['#gPrompt'] : g === 'spell' ? ['#gPrompt', '#gSlots'] : g === 'racer' ? ['#gPrompt', '#gArena', '#gLeft', '#gRight'] : ['#gPrompt', '#gArena']).filter(s => r(s).bottom > innerHeight + 1 || r(s).top < document.querySelector('header.top').getBoundingClientRect().bottom - 1).map(s => `${g}: ${s} is not on the screen (${Math.round(r(s).bottom)})`); }", g)
        ok(not bad, f'U1 {size}: five games with the longest words, level 14: words in their tiles, 8 px apart, a finger hits every button {list(dict.fromkeys(bad))[:5]}')
        if size == 'phone':
            start('memory'); t = lambda: pg.inner_text('#gPrompt'); pg.evaluate("Object.defineProperty(document, 'hidden', { configurable: true, get: () => true })"); pg.wait_for_timeout(300); a = t(); pg.wait_for_timeout(2300); held = a == t(); pg.evaluate("delete document.hidden"); pg.wait_for_timeout(1400)
            ok(held and a != t(), f'U2 Memory Match: the clock stands still while nobody sees the page, and goes on after that')
            start('balloon'); pg.evaluate("document.querySelector('.gbal').focus()"); pg.keyboard.press('Enter'); pg.wait_for_timeout(200); ok(pg.query_selector('.gbal.popped') is not None, 'U3 Balloon Pop: a balloon can be popped with the keyboard')
            pg.wait_for_timeout(900); pg.evaluate("document.querySelector('#gStop') && document.querySelector('#gStop').click()"); pg.wait_for_selector('#gResult'); gone = not pg.is_visible('#gStop'); pg.click('#gBack'); pg.wait_for_timeout(500)
            ok(gone and pg.query_selector('#gamesPick') is not None and pg.evaluate('location.hash') == '#gm-1-1', 'U4 The end of a game in a lesson: "Choose another game" opens the five games again, Stop is gone')
        pg.context.close()
    # ---- the tap room of Stages 1-2 on a phone on its side: the question beside its answers, all of it on the screen (the measure of e2e_tap_fit.py; a picture beside the answers is no fault)
    fit = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tests', 'e2e_tap_fit.py'), encoding='utf-8').read(); old = "if (r.bottom > q.querySelector('.opts').getBoundingClientRect().top + 2)"; assert old in fit
    JS = re.search(r'JS = """(.*?)"""', fit, re.S).group(1).replace(old, "if (r.bottom > q.querySelector('.opts').getBoundingClientRect().top + 2 && r.right > q.querySelector('.opts').getBoundingClientRect().left + 2)")
    pg = page(844, 390); pg.goto(BASE + '?reset=1#home'); pg.wait_for_function('window.CamTap && window.QE'); pg.add_style_tag(content='*{animation:none!important;transition:none!important}'); bad, n = [], 0
    for c, unit in ((1, 1), (2, 4), (11, 8), (12, 7), (21, 1), (21, 6), (22, 1), (22, 9)):
        u = json.loads(pg.evaluate(f"fetch('content/stage{c}-unit{unit:02d}.json').then(r => r.text())")); S = u['sections']
        for qs in [[q for s in S for k in ('req', 'prac', 'adv') for q in s[k]]] + ([[q for s in S for q in s['grq']]] if c > 20 else []): n += len(qs); bad += [(c, unit, *x) for x in pg.evaluate(JS, [qs, u['unit'].get('subject'), [], c])]
    ok(n > 300 and len(bad) <= n // 100, f'U15 Tap room on a phone on its side: {n - len(bad)} of {n} questions stand on the screen with all their answers {bad[:4]}'); pg.context.close()
    # ---- the simulations
    for w, h in ((320, 640), (390, 844)):
        pg = page(w, h); pg.goto(BASE + 'sim/'); pg.wait_for_selector('.card'); S = pg.evaluate("Object.values(CamSim.REG).flatMap(s => s.screens.map(x => s.id + '/' + x.id))"); bad = []
        for s in S: pg.evaluate(f"location.hash = '#/{s}'"); pg.wait_for_timeout(60); bad += [f'{s}: {x}' for x in pg.evaluate(SIM)]
        ok(len(S) > 60 and not bad, f'U5 {len(S)} screens of the simulations at {w} px: title in its own row, 44 px, words readable and not cut, no page too wide {bad[:5]}'); pg.click('header .brand >> nth=0'); pg.wait_for_url(lambda u: '/sim' not in u); ok(pg.evaluate("location.pathname") == '/', f'U6 {w} px: the name Camday leads from the simulations to the site')
        pg.context.close()
    pg = page(390, 844); pg.goto(BASE + 'sim/#/number-line/explore'); pg.wait_for_selector('.drag'); pg.evaluate("document.querySelector('.board').scrollIntoView({ block: 'center' })")
    x, y = pg.evaluate("(() => { const r = document.querySelector('[aria-label=\"Điểm A\"]').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; })()"); v = lambda: pg.inner_text('.read b >> nth=0'); a = v(); pg.mouse.move(x + 17, y - 12); pg.mouse.down(); pg.mouse.move(x + 60, y, steps=4); pg.mouse.up(); ok(v() != a, f'U7 A handle of 11 px is taken by a finger that comes down 17 px beside it ({a} -> {v()})')
    pg.click('.tch'); ok('✓' in pg.evaluate("getComputedStyle(document.querySelector('.tch'), '::before').content") and pg.get_attribute('.tch', 'aria-pressed') == 'true' and pg.is_visible('.tonly'), 'U8 Teacher mode says with a tick that it is on, and shows its values'); pg.context.close()
    # ---- the library
    pg = page(390, 844); pg.add_init_script("(() => { const F = window.fetch; let n = 0; window.fetch = (u, o) => { const d = n++ % 3 ? 40 : 500; return F(u, o).then(r => new Promise(k => setTimeout(() => k(r), d))); }; })()"); pg.goto(BASE + 'library/'); pg.wait_for_selector('#grid .card')
    for t in ('kho', 'hinh', 'terms', 'assets', 'coverage', 'compare', 'hinh/7', '', 'kho', 'style'): pg.evaluate(f"location.hash = '#/{t}'"); pg.wait_for_timeout(60)
    pg.wait_for_timeout(2500); H1 = "[...document.querySelectorAll('#main h1')].map(h => h.textContent)"; ok(pg.evaluate(H1) == ['Quy chuẩn hình ảnh CamDay'], f'U9 Ten tabs in a row with slow answers: the page shows the last one alone {pg.evaluate(H1)}')
    pg.evaluate("location.hash = '#/kho'"); pg.wait_for_selector('.kcard'); top = pg.evaluate("document.querySelector('.top').getBoundingClientRect().height"); squeezed = pg.evaluate("[...document.querySelectorAll('.top nav a')].filter(a => a.offsetParent && a.scrollWidth > a.clientWidth + 1).map(a => a.textContent)"); pg.select_option('#kf label:nth-of-type(1) select', 'Science'); pg.wait_for_timeout(1500); pg.evaluate('scrollTo(0, 1500)'); pg.wait_for_timeout(200); pg.evaluate("document.querySelectorAll('.kcard')[6].click()"); pg.wait_for_selector('.kbig'); pg.go_back(); pg.wait_for_selector('.kcard'); pg.wait_for_timeout(900)
    ok(pg.evaluate("document.querySelector('#kf label select').value") == 'Science' and abs(pg.evaluate('scrollY') - 1500) < 3, f"U10 Back from a picture: the list keeps its filter and its place ({pg.evaluate('scrollY')})"); ok(top < 130 and not squeezed, f'U11 The tabs of the library take one line of a phone ({top:.0f} px), no name runs into the next {squeezed}')
    pg.evaluate("location.hash = '#/terms'"); pg.wait_for_selector('.tcard'); pg.fill('#tf input', 'school'); pg.evaluate("location.hash = '#/style'"); pg.wait_for_timeout(200); pg.evaluate("location.hash = '#/terms'"); pg.wait_for_selector('.tcard'); ok(pg.input_value('#tf input') == 'school', 'U12 A search that still filters the list is seen in its field'); pg.context.close()
    for who, sees in (('visitor', 0), ('student', 0), ('admin', 1)):
        pg = page(390, 844); pg.route('**/config.js', lambda r: r.fulfill(content_type='text/javascript', body="window.ATOMIC_CONFIG = { supabaseUrl: 'https://db.example', supabaseAnonKey: 'k' };")); pg.route('https://db.example/**', lambda r: r.fulfill(json=[{'role': who}] if 'profiles' in r.request.url else []))
        if who != 'visitor': pg.add_init_script("localStorage.setItem('atomic.session', JSON.stringify({ access_token: 't', expires_at: Date.now() + 3e6, user: { id: 'u1', email: 'a@example.com' } }))")
        pg.goto(BASE + 'library/#/scene/maths-fraction-shape@1'); pg.wait_for_selector('.stagebox svg'); pg.wait_for_timeout(500); n = pg.evaluate("[...document.querySelectorAll('.compose, .top nav a[href=\"#/guide\"]')].filter(e => e.offsetParent).length"); ok(n == 2 * sees, f'U13 Library on the live site, {who}: {"the" if sees else "no"} tools of the makers ({n})'); pg.context.close()
    ok(not errs, f'U14 No page error {errs[:3]}'); b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(f'{len(LOG) - len(bad)} passed, {len(bad)} failed'); sys.exit(bool(bad))
