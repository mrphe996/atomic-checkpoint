"""The introduction page for visitors (#welcome, web/home.js): one choice of stage and subject, one yellow button that opens the free lesson of exactly that course, and a true preview of it in the first screen; what stays closed for a visitor; the way back.
Usage: python3 tests/e2e_landing.py [buttons|look|rooms]"""
import ast, json, os, re, sys
from playwright.sync_api import sync_playwright
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
from _nostory import nostory
BASE = os.environ.get('BASE', 'http://localhost:8765/'); PART = sys.argv[1:] or ['buttons', 'look', 'rooms']; LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
load = lambda f: json.load(open(os.path.join(ROOT, 'web', 'content', f), encoding='utf-8')); S, TRY = load('stats.json')['courses'], load('home-try.json'); ALL = [k + n for k in (0, 10, 20) for n in range(1, 10)]
NAME = lambda g: f"{('Science', 'Mathematics', 'English')[g // 10]} Stage {g % 10}"
def const(file, name):   # a string of another test, without running that test
    return next(ast.literal_eval(x.value) for x in ast.parse(open(os.path.join(ROOT, 'tests', file), encoding='utf-8').read()).body if isinstance(x, ast.Assign) and getattr(x.targets[0], 'id', '') == name)
def const_re(file, name): return re.compile(next(ast.literal_eval(x.value.args[0]) for x in ast.parse(open(os.path.join(ROOT, 'tests', file), encoding='utf-8').read()).body if isinstance(x, ast.Assign) and getattr(x.targets[0], 'id', '') == name))
NOW = "(() => +document.querySelector('.h2-tab.on').dataset.sub + +document.querySelector('.h2-tile.on').dataset.n)()"
def choose(pg, g):
    if pg.evaluate(NOW) // 10 * 10 != g // 10 * 10: pg.click(f'.h2-tab[data-sub="{g // 10 * 10}"]')
    if pg.evaluate(NOW) != g: pg.click(f'.h2-tile[data-n="{g % 10}"]')
    pg.wait_for_function(f"document.querySelector('.h2-page1 h2') && document.querySelector('.h2-page1 h2').textContent === '{NAME(g)}'", timeout=9000)
def start(pg, hash='#welcome'): pg.goto(BASE + '?reset=1' + hash); pg.wait_for_selector('.h2-page2', timeout=20000)
def back(pg, g, what):
    pg.go_back(); pg.wait_for_selector('.h2-page2', timeout=15000); return pg.evaluate(NOW) == g or print('   back from', what, 'shows', pg.evaluate(NOW), 'not', g)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    def page(w, h, **k): c = b.new_context(viewport={'width': w, 'height': h}, reduced_motion='reduce', **k); pg = nostory(c.new_page()); pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and m.text.startswith('home ') else None); return pg
    if 'buttons' in PART:
        pg = page(1280, 900); start(pg); ok(pg.evaluate(NOW) == 1, 'H1 The page opens with Stage 1 Science')
        bad = []; wrong = []
        for g in ALL:   # the picture, the words and the numbers of the course that was chosen, its parts and no others; the button opens its lesson, Back shows the same choice
            choose(pg, g); c = S[str(g)]; f = c['u3']['f']; sec = round(f['cover']['to'] if f.get('cover') else f['dur'])
            r = pg.evaluate("({ t: document.querySelector('#h2Name').textContent, go: document.querySelector('#h2Label').textContent, img: document.querySelector('.h2-film img').getAttribute('src'), time: document.querySelector('.h2-part > span').textContent, on: [...document.querySelectorAll('.h2-top [aria-pressed=\"true\"]')].length, unit: [...document.querySelectorAll('#h2Unit li')].map(x => [x.querySelector('b').textContent, x.querySelector('small').textContent.replace(/\\s+/g, ' ').trim(), !!x.querySelector('.h2-shot>svg')]), facts: document.querySelector('.h2-facts').textContent.replace(/\\D+/g, ' ').trim(), units: document.querySelectorAll('.h2-units li').length, has: document.querySelector('.h2-page2').innerText, q: !!document.querySelector(" + ("'.tp-inline .opt'" if g % 10 < 3 else "'.h2-try .qcard .qp'") + "), pics: [...document.querySelectorAll('.h2-pic > svg')].length, yellow: [...document.querySelectorAll('button,a')].filter(e => /255, 229, 85/.test(getComputedStyle(e).backgroundColor)).length })")
            want = {'t': ' '.join(c['u3']['l'][0][:2]), 'go': 'Open lesson 3.1 free', 'img': f['poster'], 'time': f'Watch {sec // 60}:{sec % 60:02d}', 'on': 2, 'facts': ' '.join(re.sub(r'\D+', ' ', f'{c[k]:,}') for k in ('units', 'lessons', 'questions')), 'units': c['units'], 'unit': [[f'{i} {t}', f'{s // 60}:{s % 60:02d} {n} questions', True] for i, t, s, n, _ in c['u3']['l']] + ([['Unit experiment', c['u3']['x'], True]] if g < 10 else []), 'q': True, 'pics': 9, 'yellow': 0}
            if any(r[k] != want[k] for k in want) or ('experiment' in r['has']) != (g < 10) or ('Speaking' in r['has']) != (g > 20) or ('Checkpoint' in r['has']) != (g % 10 in (6, 9)) or f"{c['pc']} end-of-year papers" not in r['has']: bad.append((g, {k: (r[k], want[k]) for k in want if r[k] != want[k]}))
            pg.click('#h2Open')
            try: pg.wait_for_function(f"Core.STAGE === {g} && location.hash === '#v-3-1' && document.querySelector('#main').children.length", timeout=20000); pg.wait_for_timeout(150)
            except Exception: wrong.append((g, 'opens', pg.evaluate('[Core.STAGE, location.hash]')))
            if pg.query_selector('#guestWall, .lockcard'): wrong.append((g, 'locked'))
            if not back(pg, g, 'the lesson'): wrong.append((g, 'back'))
        ok(not bad, f'H2 27 courses: film still, title, length, every lesson of Unit 3, numbers, units and parts are those of the chosen course {bad[:2]}'); ok(not wrong, f'H3 27 courses: the yellow button opens lesson 3.1 of the chosen course, Back keeps the choice {wrong[:3]}')
        bad = []
        for g, k in ((7, -1), (16, 0), (22, -1), (29, 4), (1, 'x'), (8, 'x')):   # a lesson of Unit 3, or its experiment, opens from its line: without an account (GUEST-UNIT-01)
            choose(pg, g); L = S[str(g)]['u3']['l']; i, to = (len(L), '#xp') if k == 'x' else (range(len(L))[k], '#v-' + L[k][0].replace('.', '-')); pg.locator('#h2Unit li button').nth(i).click()
            try: pg.wait_for_function(f"Core.STAGE === {g} && Core.UNO === 3 && location.hash === '{to}' && document.querySelector('{'.xp-room' if k == 'x' else '.player'}')", timeout=20000)
            except Exception: bad.append((g, to, pg.evaluate('[Core.STAGE, Core.UNO, location.hash]')))
            if pg.query_selector('#guestWall, .lockcard') or not back(pg, g, to): bad.append((g, to, 'locked, or Back loses the choice'))
        ok(not bad, f'H3 Every line of Unit 3 opens its lesson, and in Science the experiment {bad[:3]}'); bad = []
        for g, sel, to in ((17, '#h2Course', '#stage-17'), (4, '#h2Course', '#stage-4'), (29, '.h2-page2 a[href="#pc-29"]', '#pc-29'), (6, '.h2-page2 a[href="#checkpoint-6"]', '#checkpoint-6'), (13, '.h2-ways a[href="#signup"]', '#signup'), (13, '.h2-ways a[href="#pricing"]', '#pricing'), (22, '.h2-ways a[href="#schools"]', '#schools')):
            choose(pg, g); pg.click(sel); pg.wait_for_timeout(900); at = pg.evaluate('location.hash')
            if at != to: bad.append((g, sel, at))
            if not back(pg, g, to): bad.append((g, sel, 'back'))
            pg.wait_for_timeout(250)
            if pg.evaluate('scrollY') < 200: bad.append((g, sel, 'the place on the page is lost', pg.evaluate('scrollY')))
        ok(not bad, f'H4 The course or its map, the papers, account, prices and schools open from their buttons; Back returns to the same course and the same place {bad}')
        # a question of the lesson, answered here
        g = 8; choose(pg, g); qs = TRY[str(g)]['q']; words = lambda o: re.sub(r'<[^>]+>|\*\*', '', o['t']).lower()
        for i, q in enumerate(qs):
            opts = pg.eval_on_selector_all('.h2-try .opt', 'l => l.map(x => x.textContent.toLowerCase())'); good = next(k for k, t in enumerate(opts) if any(words(o) in t and o['ok'] for o in q['options'])); pg.locator('.h2-try .opt').nth(good).click(); pg.click('.h2-try .qacts .btn.primary'); pg.wait_for_selector('.h2-next .btn')
            if i < 2: pg.click('.h2-next .btn'); pg.wait_for_function(f"/Question {i + 2}/.test(document.querySelector('.h2-try .qcard').innerText)")
        ok('3 of 3 right at the first try.' in pg.inner_text('.h2-next'), 'H5 Three questions of the lesson, one after the other, then the result'); pg.click('.h2-next .btn'); pg.wait_for_function("Core.STAGE === 8 && location.hash === '#ex-3-1'", timeout=20000); ok(back(pg, 8, 'the practice') is True, 'H5 "More free questions" opens the practice of the same lesson, Back keeps the choice')
        choose(pg, 1)
        for i, q in enumerate(TRY['1']['tap']):
            pg.click(f".tp-inline .opt >> nth={next(k for k, o in enumerate(q['options']) if o.get('ok'))}")
            if i < 5: pg.wait_for_function(f"document.querySelector('.tp-inline .qn.on') && document.querySelector('.tp-inline .qn.on').textContent === '{i + 2}'", timeout=9000)
        pg.wait_for_selector('.h2-try .hm-done', timeout=15000); ok('6 of 6 right at the first try.' in pg.inner_text('.h2-try .hm-done'), 'H6 Stage 1: the picture game runs to its end'); pg.click('.h2-try .hm-done .btn'); ok(pg.query_selector('.tp-inline .opt') is not None, 'H6 "Play again" starts a new round')
        # the keyboard alone: stage, subject, lesson
        start(pg); pg.focus('.h2-tile[data-n="7"]'); pg.keyboard.press('Enter'); a = pg.evaluate("[document.activeElement.dataset.n, " + NOW + "]"); [pg.keyboard.press('Tab') for _ in range(4)]; pg.keyboard.press('Space'); c = pg.evaluate("[document.activeElement.dataset.sub, " + NOW + "]"); [pg.keyboard.press('Tab') for _ in range(2)]; d = pg.evaluate("[document.activeElement.id, getComputedStyle(document.activeElement).boxShadow !== 'none']"); pg.keyboard.press('Enter'); pg.wait_for_function("location.hash === '#v-3-1' && Core.STAGE === 17", timeout=20000); ok(a == ['7', 7] and c == ['10', 17] and d == ['h2Open', True], f'H7 The keyboard chooses stage and subject, keeps its place and opens the lesson of Mathematics Stage 7 {a} {c} {d}'); ok(back(pg, 17, 'the keyboard') is True, 'H7 Back keeps the choice')
        # Vietnamese through the button on the phone: no sentence of the page is left in English
        pg = page(390, 844, is_mobile=True, has_touch=True); start(pg); pg.select_option('.h2-head .langpill select', 'vi'); pg.wait_for_function("document.documentElement.lang === 'vi' && document.querySelector('.h2-page2')", timeout=20000); LEFT, SAME = const('e2e_lang.py', 'LEFT'), const_re('e2e_lang.py', 'SAME'); left = []
        for g in (7, 16, 29, 2, 21):
            choose2 = lambda q: pg.evaluate(f"document.querySelector('{q}').click()"); choose2(f'.h2-tab[data-sub="{g // 10 * 10}"]'); choose2(f'.h2-tile[data-n="{g % 10}"]'); pg.wait_for_timeout(900); pg.evaluate("document.querySelectorAll('.tp-room').forEach(e => e.classList.add('notes'))"); left += [x for x in pg.evaluate(LEFT, 'vi') if not SAME.match(x)]
        t = pg.inner_text('.h2-top'); ok(all(x in t for x in ('Chọn Stage', 'Cambridge Tiểu học', 'Khoa học', 'Tiếng Anh', 'Mở bài 3.1 miễn phí')) and not left, f'H9 The language button stands in the first line of a phone; in Vietnamese no sentence of the page is left in English {sorted(set(left))[:8]}')
        ok(pg.evaluate("location.hash") == '#welcome', 'H9 The page stays open when the language changes')
    if 'look' in PART:
        LOOK = const('e2e_look.py', 'LOOK')   # the small numbers under the picture game are those of the game room (web/tap.js); the arrows beside them do the same and have 44 px
        for size, w, h, dark in (('phone', 390, 844, 0), ('phone dark', 390, 844, 1), ('small phone', 360, 640, 0), ('iPad', 820, 1180, 0), ('iPad on its side', 1180, 820, 1), ('laptop', 1440, 900, 0)):
            pg = page(w, h, is_mobile=w < 700, has_touch=w < 1400); start(pg); pg.evaluate(f"AtomicTheme.setMode('{'dark' if dark else 'light'}')"); pg.evaluate("document.querySelectorAll('.demobar').forEach(e => e.remove())"); bad = []; low = 0
            for g in ((7, 2, 5, 13, 26, 29) if size in ('phone', 'laptop') else (7, 14)):
                choose(pg, g); pg.wait_for_timeout(300); pg.evaluate('scrollTo(0, 0)'); low = max(low, pg.evaluate("Math.round(document.querySelector('.h2-go').getBoundingClientRect().bottom)")); bad += [(g, x) for x in pg.evaluate(LOOK, [w < 1400, True, '']) if 'button.qn' not in x]
            ok(not bad, f'H10 {size}: nothing covered, cut, too small for a finger, hard to read or wider than the screen {bad[:5]}')
            if h > 700: ok(low <= h, f'H11 {size}: choice, preview and button stand in the first screen (the button ends at {low} of {h} px)')
        pg = page(820, 1180, has_touch=True); start(pg); choose(pg, 25); pg.set_viewport_size({'width': 1180, 'height': 820}); pg.wait_for_timeout(300); ok(pg.evaluate(NOW) == 25, 'H12 A turned iPad keeps the choice')
    if 'rooms' in PART:
        # what stays closed for a visitor, and the ways to this page and back to it
        pg = page(1280, 900); start(pg); choose(pg, 15); pg.click('#h2Open'); pg.wait_for_function("location.hash === '#v-3-1' && Core.STAGE === 15", timeout=20000)
        pg.evaluate("location.hash='v-2-1'"); pg.wait_for_selector('.lockcard'); ok('Sign up' in pg.inner_text('.lockcard'), 'H14 Every other topic shows locked, with the way in')
        pg.evaluate("location.hash='ws-3-1'"); pg.wait_for_selector('#guestWall'); ok(True, 'H15 A worksheet to print needs an account: it carries the name of the learner')
        pg.evaluate("location.hash='u-1'"); pg.wait_for_selector('#readFirst')
        ok(pg.query_selector('#readLocked') is not None and pg.query_selector('#readPdf') is None and pg.query_selector('#readSite') is None and 'Create a free account' in pg.inner_text('#readFirst') and pg.query_selector('#readLocked a[href="#signup"]') is not None, 'H16 Unit page: a visitor gets no "Read on screen" or "Download PDF", but the way to an account')
        for h in ('home', 'welcome', ''):   # three addresses, one page: the menu, the logo, the bare address
            pg = page(1280, 900); pg.goto(BASE + '?reset=1#pricing'); pg.wait_for_selector('#main h1'); pg.evaluate(f"location.hash='{h}'"); pg.wait_for_selector('.h2-page2', timeout=15000)
        ok(pg.get_attribute('.mainnav a[href="#home"], .mainnav a[href="#welcome"]', 'aria-current') == 'page', 'H17 "Home" in the menu, the logo and the bare address show the same page, and the menu marks it')
        pg = b.new_page(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce'); start(pg); choose(pg, 4); pg.click('#h2Course'); pg.wait_for_selector('.storyov', timeout=15000); pg.go_back(); pg.wait_for_selector('.h2-page2', timeout=15000); pg.wait_for_timeout(600); ok(pg.query_selector('.storyov') is None, 'H18 Back from a course page: the story window of its world does not stay on top of this page')
        choose(pg, 16); pg.evaluate("document.querySelector('.h2-ways').scrollIntoView({ block: 'center' })"); pg.wait_for_timeout(300); y0 = pg.evaluate('scrollY'); pg.click('.h2-ways a[href="#pricing"]'); pg.wait_for_selector('#plan12'); at = lambda: [pg.evaluate(NOW), abs(pg.evaluate('scrollY') - y0) < 60]; back(pg, 16, 'the prices'); pg.wait_for_timeout(900); one = at(); pg.reload(); pg.wait_for_selector('.h2-page2', timeout=20000); pg.wait_for_timeout(1200)
        ok(y0 > 800 and one == [16, True] and at() == [16, True], f'H19 Back and a page loaded again return to the same place and the same course {y0} {one} {at()}')
    ok(not errs, f'H0 No page error {errs[:3]}'); b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(f'{len(LOG) - len(bad)} passed, {len(bad)} failed'); sys.exit(bool(bad))
