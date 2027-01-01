"""The learner's screens after something happened, and the page in Arabic (UX-STATES-01, 1 Jan 2027). e2e_look.py goes over the screens as they open; here a question of a film is open, answered wrong and right, a window lies over
the page, the device is turned, the text is twice as large. One browser, about two minutes. python3 tests/e2e_ux_states.py  (needs `node tools/dev-server.mjs`)"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'tests'))
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
LOOK = re.search(r'LOOK = r"""(.*?)"""', open(os.path.join(HERE, '..', 'tests', 'e2e_look.py'), encoding='utf-8').read(), re.S).group(1)
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
BOXES = "() => { const r = q => { const e = document.querySelector(q), b = e && e.getBoundingClientRect(); return b && [Math.round(b.top), Math.round(b.bottom)]; }; return { head: r('.top')[1], film: r('.player'), ctrl: r('.ctrl'), vh: innerHeight }; }"
# contrast of two colours of the page
RATIO = """([a, b]) => { const rgb = c => c.match(/[\\d.]+/g).map(Number), lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); }, v = q => lum(rgb(getComputedStyle(document.querySelector(q)).backgroundColor)), x = v(a), y = v(b); return Math.round(100 * (Math.max(x, y) + .05) / (Math.min(x, y) + .05)) / 100; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    def page(w, h, theme='light', lang=None):
        ctx = b.new_context(viewport={'width': w, 'height': h}, is_mobile=w < 700, has_touch=w < 1400, reduced_motion='reduce'); pg = fakevideo(nostory(ctx.new_page())); pg.on('pageerror', lambda e: errs.append(str(e)))
        if lang: pg.add_init_script(f"try {{ localStorage.setItem('camday.lang', '{lang}') }} catch (e) {{ }}")
        pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel'); pg.evaluate(f"AtomicTheme.setMode('{theme}')"); return pg
    def sign(pg, theme='light'):
        pg.evaluate("(async () => { await Backend.signUp({ email: 'states@example.com', password: 'password123', name: 'Sam State', birthYear: new Date().getFullYear() - 12, grade: 'Year 7', country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); })()"); pg.wait_for_timeout(1300); pg.evaluate(f"AtomicTheme.setMode('{theme}')")
    def go(pg, r, wait=700):
        pg.evaluate(f"location.hash='{r}'"); pg.wait_for_timeout(wait)
        if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway'); pg.wait_for_timeout(300); pg.evaluate(f"location.hash='{r}'"); pg.wait_for_timeout(wait)
    def course(pg, stage, unit, done=False):
        go(pg, 'home', 300); pg.evaluate("async ([g, u, d]) => { await Core.switchStage(g); await Core.switchUnit(u); if (d) { const st = Core.cur(); Core.C.sections.forEach(s => { const v = Core.vstate(st, s.id); v.completed = true; s.stops.forEach(x => { v.stops[x.id] = { done: true, ok: true, tries: 1 }; }); }); Core.persist(); } }", [stage, unit, done]); pg.wait_for_timeout(1000)
    def look(pg, root='', full=False): return [x for x in pg.evaluate(LOOK, [pg.viewport_size['width'] < 1400, full, root])]
    # the first question of the film of lesson 3.1 of Science 4, and its answers
    def question(pg):
        course(pg, 4, 3); go(pg, 'v-3-1', 900); pg.wait_for_function("(() => { const v = document.querySelector('.player video'); return v.readyState > 1 && !document.querySelector('.track').classList.contains('off'); })()", timeout=20000)
        pg.evaluate("() => { const v = document.querySelector('.player video'), s = Core.sec('3.1'); v.muted = true; v.currentTime = s.lv.times[s.stops[0].id] - .5; v.play(); }"); pg.wait_for_selector('.qlayer .stop', timeout=12000); pg.wait_for_timeout(900)
    def answer(pg, right): pg.evaluate("r => { const q = Core.sec('3.1').stops[0].q, k = q.options.findIndex(o => !!o.ok === r); document.querySelector(`.qlayer .opt[data-i=\"${k}\"],.qlayer .opt[data-oi=\"${k}\"]`).click(); document.querySelector('.qlayer .qacts .btn.primary').click(); }", right); pg.wait_for_timeout(900)

    # ---- the film ----
    for theme in ('light', 'dark'):
        pg = page(390, 844, theme); sign(pg, theme); question(pg); r = pg.evaluate(BOXES)
        ok(r['head'] - 1 <= r['film'][0] <= r['head'] + 24, f'S1 phone {theme}: a question longer than the screen begins right under the header (FILM-SIGHT-01) {r}')
        answer(pg, False); bad = look(pg, '', True); ok(not bad, f'S2 phone {theme}: after a wrong answer every word can be read and every button pressed {bad[:4]}'); answer(pg, True); bad = look(pg, '', True); ok(not bad, f'S3 phone {theme}: after the right answer, too, with "Why it works" {bad[:4]}')
        pg.click('#continueVideo'); pg.wait_for_timeout(400); r = pg.evaluate(BOXES); ok(r['film'][0] >= r['head'] - 1 and r['ctrl'][1] <= r['vh'], f'S4 phone {theme}: "Keep watching" brings the film back into sight {r}'); pg.evaluate("() => document.querySelector('.player video').pause()")
        k = pg.evaluate(RATIO, ['.track .fill', '.track']); ok(k >= 3, f'S5 phone {theme}: the played part of the line can be seen: {k}:1')
        pg.locator('.side .tabs button').nth(1).click(); pg.wait_for_timeout(300); low = pg.eval_on_selector_all('.trans p', 'l => l.map(x => x.getBoundingClientRect().height).filter(h => h < 43.5)'); ok(not low, f'S6 phone {theme}: every line of the transcript is high enough for a finger {low[:3]}')
        pg.locator('.ctrl .chip').last.click(); pg.wait_for_timeout(500); k = pg.evaluate(RATIO, ['.track .fill', '.track']); ok(k >= 3 and pg.evaluate("document.querySelector('.pwrap').classList.contains('infs')"), f'S7 phone {theme}: in full screen as well: {k}:1'); pg.locator('.ctrl .chip').last.click(); pg.wait_for_timeout(300)
        if theme == 'light':   # the text of the phone set to 200 %
            pg.add_style_tag(content='*{-webkit-text-size-adjust:200%!important;text-size-adjust:200%!important}'); pg.wait_for_timeout(300)
            t = pg.eval_on_selector_all('.side .tabs button', "l => { const b = l.map(x => { const r = document.createRange(); r.selectNodeContents(x); return r.getBoundingClientRect(); }); return [document.documentElement.scrollWidth - innerWidth, b.some((x, i) => b.some((y, j) => j > i && Math.min(x.right, y.right) - Math.max(x.left, y.left) > 1 && Math.min(x.bottom, y.bottom) - Math.max(x.top, y.top) > 1))]; }")
            ok(t[0] <= 0 and not t[1], f'S8 phone, text at 200 %: the names over the side panel do not run into each other or out of the screen {t}')
        pg.context.close()
    pg = page(820, 1180); sign(pg); question(pg); pg.click('.qlayer .opt >> nth=1'); pg.click('.qlayer .hintbtn'); state = "() => [!!document.querySelector('.qlayer:not([hidden]) .stop'), document.querySelectorAll('.qlayer .opt')[1].classList.contains('sel'), !!document.querySelector('.qlayer .hintbox')]"
    a = pg.evaluate(state); h = pg.evaluate(BOXES)['ctrl']; pg.set_viewport_size({'width': 1180, 'height': 820}); pg.wait_for_timeout(600); c = pg.evaluate(state); r = pg.evaluate(BOXES); ok(a == c == [True, True, True] and r['film'][0] >= r['head'] - 1, f'S9 iPad: a question with a chosen answer and its hint outlives turning the device {a} {c} {r}')
    ok(h[1] - h[0] < 100, f'S10 iPad: the controls of the film stand in one row ({h[1] - h[0]} px high)')

    # ---- windows: the keyboard goes in, stays in and comes back; the page behind stays; a finger finds the X ----
    def window(pg, name, opener, sel, close, wait=800):
        o = pg.locator(opener).first; o.scroll_into_view_if_needed(); pg.evaluate("document.querySelectorAll('.toast,.xptoast,.lvtoast').forEach(e => e.remove())"); o.focus(); o.click(); pg.wait_for_timeout(wait); y = pg.evaluate('scrollY'); inside = "s => document.querySelector(s).contains(document.activeElement)"
        got = [pg.evaluate(inside, sel)]; stay = True
        for _ in range(12): pg.keyboard.press('Tab'); stay = stay and pg.evaluate(inside, sel)
        pg.mouse.move(5, 5); pg.mouse.wheel(0, 400); pg.wait_for_timeout(200); still = abs(pg.evaluate('scrollY') - y) < 3
        x = pg.evaluate("c => { const e = document.querySelector(c), r = e.getBoundingClientRect(), hit = (x, y) => { const t = document.elementFromPoint(x, y); return e === t || e.contains(t); }, X = r.left + r.width / 2, Y = r.top + r.height / 2; return [[0, -21], [0, 21], [-21, 0], [21, 0]].every(d => hit(X + d[0], Y + d[1])); }", close)
        pg.evaluate("s => { const w = [...document.querySelector(s).querySelectorAll('p,h1,h2,h3,b')].find(e => e.getClientRects().length && !e.closest('button,a,label')); if (w) w.scrollIntoView({ block: 'nearest' }); window.__at = w && [w.getBoundingClientRect().left + 3, w.getBoundingClientRect().top + 3]; }", sel); at = pg.evaluate('window.__at')
        if at and at[1] > 0: pg.mouse.click(*at)
        pg.keyboard.press('Escape'); pg.wait_for_timeout(300); gone = not pg.evaluate("s => { const o = document.querySelector(s); return !!o && !!o.getClientRects().length; }", sel); back = pg.evaluate("s => document.activeElement === document.querySelector(s)", opener)
        got += [stay, still, x, gone, back]; ok(all(got), f"W {name}: focus goes in, Tab stays in, the page behind stays, 44 px for the X, Escape after a tap on its words, focus back {got}")
    pg.set_viewport_size({'width': 390, 'height': 844}); course(pg, 7, 1, True); window(pg, 'how levels work', '#levelPill', '.modal-bg', '.mclose'); go(pg, 'profile'); window(pg, 'the pictures of the profile', '.profav', '.modal-bg', '.mclose')
    course(pg, 24, 1, True); go(pg, 'v-1-1', 1200); window(pg, 'the notes of a unit', '#readNotes', '#reader', '#readerClose', 1100); course(pg, 4, 1, True); go(pg, 'stage-4', 1300); window(pg, 'the guide of the map', '.gsay', '.storyov', '.mclose'); window(pg, 'the story', '#isleStory', '.storyov', '.mclose')
    pg.click('#isleBadges'); pg.wait_for_timeout(600); w = pg.evaluate("[...document.querySelectorAll('.modal, .modal *')].filter(e => e.scrollWidth > e.clientWidth + 1 && /auto|scroll|hidden/.test(getComputedStyle(e).overflowX)).map(e => e.className)"); ok(not w, f'W the three badges of a stage fit a phone {w}'); pg.keyboard.press('Escape')
    course(pg, 7, 1, True); go(pg, 'map', 900); pg.locator('.cmn').nth(1).focus(); pg.keyboard.press('Enter'); pg.wait_for_timeout(500); i = pg.evaluate("document.querySelector('.cmdrawer').contains(document.activeElement)"); pg.keyboard.press('Escape'); pg.wait_for_timeout(200); ok([i, pg.is_visible('.cmdrawer'), pg.evaluate("document.activeElement.classList.contains('cmn')")] == [True, False, True], 'W the drawer of the concept map: the focus goes in, Escape closes it and goes back to the box')
    pg.set_viewport_size({'width': 1300, 'height': 900}); pg.wait_for_timeout(400)
    for btn, menu in (('#whoBtn', '#userMenu'), ('#stagesBtn', '#stagesMenu')): pg.click(btn); o = [pg.is_visible(menu), pg.get_attribute(btn, 'aria-expanded')]; pg.keyboard.press('Escape'); ok(o + [pg.is_visible(menu), pg.get_attribute(btn, 'aria-expanded'), pg.evaluate('document.activeElement.id')] == [True, 'true', False, 'false', btn[1:]], f'W {menu}: Escape closes the menu, its button says so and has the focus')
    pg.context.close()

    # ---- Arabic ----
    pg = page(390, 844, lang='ar'); go(pg, 'signin'); o = pg.evaluate("(() => { const a = document.querySelector('.gforgot>a').getBoundingClientRect(), s = [...document.querySelectorAll('.gforgot label *')].find(e => e.firstChild && e.firstChild.nodeType === 3 && e.textContent.trim()), r = document.createRange(); r.selectNodeContents(s); const t = r.getBoundingClientRect(); return [t.width > 0, a.width > 0, Math.min(a.right, t.right) - Math.max(a.left, t.left)]; })()"); ok(o[0] and o[1] and o[2] <= 0, f'A1 "Password" and "Forgotten your password?" do not lie on each other {o}')
    sign(pg); course(pg, 7, 1, True); go(pg, 'u-1'); turned = "q => { const e = document.querySelector(q), s = e.querySelector('svg'), n = e.getBoundingClientRect(), r = s.getBoundingClientRect(); return [new DOMMatrix(getComputedStyle(s).transform).a, r.left + r.width / 2 < n.left + n.width / 2]; }"
    ok(pg.evaluate(turned, '#nextUnit') == [-1, True], 'A2 "Next unit": the arrow stands on the left of the words and points to the left'); go(pg, 'bank'); t = pg.inner_text('#bankSummary .bd-txt small'); ok('الوحدة 1' in t and 'Introducing Science' in t, f'A3 The unit over the title is translated, its name is not: {t}')
    ph = pg.evaluate("getComputedStyle(document.querySelector('.qbsearch input')).direction"); pg.is_visible('.qbsearch input') or pg.click('.qbfold'); pg.fill('.qbsearch input', 'cell'); ok([ph, pg.evaluate("getComputedStyle(document.querySelector('.qbsearch input')).direction")] == ['rtl', 'ltr'], 'A4 The words in an empty field begin on the right (they were cut at their beginning); what is typed is not turned')
    go(pg, 'v-1-1', 900); q = pg.evaluate("""(() => { const e = document.querySelector('.subbar .ttl'), w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) { const i = n.nodeValue.indexOf('What is science?'); if (i < 0) continue; const at = k => { const r = document.createRange(); r.setStart(n, k); r.setEnd(n, k + 1); return r.getBoundingClientRect(); }, a = at(i + 14), b = at(i + 15); return [a.top === b.top, b.left >= a.left]; } return 'no name'; })()"""); ok(q == [True, True], f'A5 An English name inside an Arabic line keeps its question mark at its end (RTL-NAME-01) {q}')
    row = pg.evaluate("(() => { const a = document.querySelector('#prevPart').getBoundingClientRect(), b = document.querySelector('#nextPart').getBoundingClientRect(); return a.left > b.left; })()"); ok(row and pg.evaluate(turned, '#nextPart')[0] == -1, 'A6 "Back" stands on the right and "Next" on the left, each arrow points outwards')
    pg.context.close()
    # a menu whose words are longer: never over the logo (MENU-LOGO-01); the plate of the Unit Test holds its name
    pg = page(1180, 820, lang='vi'); gap = "(() => { const a = document.querySelector('.mainnav').firstElementChild.getBoundingClientRect(); return a.width ? Math.round(a.left - document.querySelector('.brand img').getBoundingClientRect().right) : 'behind the button'; })()"; g = []
    for who in ('visitor', 'learner'):
        for w in (1024, 1180, 1280): pg.set_viewport_size({'width': w, 'height': 820}); pg.wait_for_timeout(400); g.append((who, w, pg.evaluate(gap)))
        if who == 'visitor': sign(pg); course(pg, 7, 1, True)
    ok(all(x[2] == 'behind the button' or x[2] >= 0 for x in g), f'V1 Vietnamese: the menu does not lie over the logo {g}')
    pg.set_viewport_size({'width': 1180, 'height': 820}); go(pg, 'home', 900); t = pg.evaluate("[...document.querySelectorAll('.trail .tr-stop')].flatMap(a => { const b = a.querySelector('.tr-box').getBoundingClientRect(); return [...a.querySelectorAll('text.tr-t')].filter(t => t.getBoundingClientRect().right > b.right).map(t => t.textContent); })"); ok(pg.locator('.trail .tr-stop').count() > 3 and not t, f'V2 Vietnamese: no name runs out of its plate on the home page {t}')
    ok(not errs, f'No page errors {errs[:3]}'); b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(f'{len(LOG) - len(bad)} passed, {len(bad)} failed'); sys.exit(bool(bad))
