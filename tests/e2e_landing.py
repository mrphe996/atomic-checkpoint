"""The introduction page for visitors (web/home.js): the stage first, then that stage only: its subjects, its true numbers, Unit 3 to try in one window, its units.
A game that plays at once at Stages 1-2; only the parts a course has (experiments are Science, speaking is English); the first screen of a phone, and the way back to the same place."""
import json, os, re, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; ROOT = os.path.join(os.path.dirname(__file__), '..', 'web', 'content')
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
load = lambda f: json.load(open(os.path.join(ROOT, f), encoding='utf-8')); S, TRY = load('stats.json'), load('home-try.json'); ALL = [k + n for k in (0, 10, 20) for n in range(1, 10)]
num = lambda n: f'{n:,}'
NAME = lambda g: f"{('Science', 'Mathematics', 'English')[g // 10]} Stage {g % 10}" + '*' * (g % 10 in (6, 9))
def steps(g):   # what stands in the window: the parts of this course and no others
    n = g % 10; return ['play'] * (n < 3) + ['watch'] + ['do'] * (n > 2) + ['say'] * (g > 20) + ['play'] * (2 < n < 6) + ['lab'] * (g < 10) + ['read'] * (n > 2) + ['test', 'exam']
def course(pg, g, tab=None):
    if pg.evaluate(f"document.querySelector('#lpSel [data-sub=\"{g - g % 10}\"]').getAttribute('aria-pressed')") != 'true': pg.click(f'#lpSel [data-sub="{g - g % 10}"]')
    if pg.evaluate(f"document.querySelector('#lpSel [data-n=\"{g % 10}\"]').getAttribute('aria-pressed')") != 'true': pg.click(f'#lpSel [data-n="{g % 10}"]')
    if tab: pg.click(f'#homeTabs [data-tab="{tab}"]')
    pg.wait_for_function("document.querySelector('#homePanel .lp-watch') && !document.querySelector('#homePanel [role=status]:only-child')", timeout=15000)
now = "(() => { const v = q => +document.querySelector(q + ' .on').dataset[q === '#lpSel .lp-seg' ? 'sub' : 'n']; return v('#lpSel .lp-seg') + v('#lpSel .lp-stg'); })()"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and m.text.startswith('home ') else None)
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('.tp-inline .opt')
    # 1. the first question is the stage: nine buttons on the first screen; Stage 1 is open with a game that answers the first tap
    big = pg.eval_on_selector_all('#bigPick [data-stage]', "l => l.map(b => [b.querySelector('b').textContent, b.querySelector('small').textContent, b.getBoundingClientRect().bottom < innerHeight])")
    ok(big == [[f'Stage {n}' + '*' * (n in (6, 9)), f'age {n + 4} to {n + 5}', True] for n in range(1, 10)], 'L1 Nine stages with their ages on the first screen, Stage 6* and Stage 9* with the star')
    right = pg.evaluate("TRY => document.querySelectorAll('.tp-inline .opt').length && TRY.findIndex(o => o.ok)", TRY['1']['tap'][0]['options']); pg.click(f'.tp-inline .opt >> nth={right}'); pg.wait_for_function("document.querySelector('.tp-inline .qn.on').textContent === '2'", timeout=9000); ok(pg.evaluate(now) == 1, 'L2 Science Stage 1 stands open with a game, no start button: the first tap counts, then question 2')
    nav = pg.eval_on_selector_all('.mainnav > a', "as => as.map(a => a.getAttribute('href'))"); ok(all(x in nav for x in ['#home', '#checkpoint', '#pricing', '#schools', '#help']), f'L4 The menu leads to Checkpoint, prices and schools {nav}')
    # 2. the whole tap round to its end
    for i in range(1, 6):
        r = next(k for k, o in enumerate(TRY['1']['tap'][i]['options']) if o.get('ok')); pg.click(f'.tp-inline .opt >> nth={r}')
        if i < 5: pg.wait_for_function(f"document.querySelector('.tp-inline .qn.on') && document.querySelector('.tp-inline .qn.on').textContent === '{i + 2}'", timeout=9000)
    pg.wait_for_selector('.hm-done', timeout=15000); ok('6 of 6 right at the first try' in pg.inner_text('.hm-done'), 'L5 The round ends with the result and the way on'); pg.click('.hm-done .btn.primary'); ok(pg.query_selector('.tp-inline .opt') is not None, 'L6 "Play again" starts a new round')
    course(pg, 22, 'play'); pg.click('.tp-inline .qn >> nth=3'); pg.wait_for_selector('.tp-inline .tp-tiles .tile'); h = pg.eval_on_selector_all('.tp-inline .tp-tiles .tile', 'l => l.map(x => x.offsetHeight)'); ok(h and max(h) <= 60, f'L5b The letter tiles of a spelling question keep their size {h[:3]}')
    # 3. a click on a stage shows that stage: name, age, three subjects with their Unit 3, true numbers, and only the parts that the course has
    bad, seen, wide = [], 0, 0; num2 = lambda c: [[num(c[k]), t] for k, t in (('units', 'units'), ('lessons', 'lessons'), ('questions', 'practice questions'), ('tests', 'Unit Tests'), ('pc', 'Progress Check papers'), ('cp', 'Checkpoint papers*')) if c[k]]
    for g in ALL:
        n = g % 10; pg.evaluate('scrollTo(0, 0)'); pg.click(f'#bigPick [data-stage="{n}"]'); y = pg.evaluate("document.querySelector('#try').getBoundingClientRect().top"); course(pg, g); C = [S['courses'][str(n + o)] for o in (0, 10, 20)]
        r = pg.evaluate("({ h: document.querySelector('#try h2').textContent, p: document.querySelector('#try .lp-head p').textContent, u3: [...document.querySelectorAll('#lpSel [data-sub] small')].map(x => x.textContent), f: [...document.querySelectorAll('#lpNow > div')].map(d => [d.querySelector('b').textContent, d.querySelector('span').textContent]), t: [...document.querySelectorAll('#homeTabs [data-tab]')].map(b => b.dataset.tab), bar: document.querySelector('.lp-bar').textContent, inside: document.querySelector('#inside').innerText })")
        if not (0 <= y < 120) or r['h'] != f'Stage {n}' + '*' * (n in (6, 9)) or f'about age {n + 4} to {n + 5}.' not in r['p'] or r['u3'] != [c['u3']['t'] for c in C] or r['f'] != num2(S['courses'][str(g)]) or r['t'] != steps(g) or NAME(g) not in r['bar']: bad.append((g, y, r))
        if g > 10 and re.search('experiment', r['inside'] + pg.inner_text('#try'), re.I) or (g < 20 and 'Speak' in r['inside'] + pg.inner_text('#homeTabs')): bad.append((g, 'a part of another subject'))
        for t in steps(g):
            course(pg, g, t); r = pg.evaluate("(() => { const p = document.querySelector('#homePanel'); return { on: document.querySelector('#homeTabs .cur').dataset.tab, g: " + now + ", t: p.innerText, over: p.scrollWidth - p.clientWidth }; })()"); seen += 1; wide = max(wide, r['over'])
            if r['on'] != t or r['g'] != g or 'did not load' in r['t'] or len(r['t']) < 30 or 'undefined' in r['t'] or 'NaN' in r['t']: bad.append((g, t, r['on'], r['g'], r['t'][:80]))
        if t and pg.query_selector('#lpWorld .isle-peek'): bad += [(g, x) for x in pg.eval_on_selector_all('#lpWorld .isle-peek .isle-name', 'l => l.filter(t => { const b = t.getBBox(); return b.x < -92 || b.x + b.width > 69; }).map(t => t.textContent)')]
        if bool(pg.query_selector('#lpWorld .isle-map')) != (n < 7): bad.append((g, 'journey'))
        if pg.query_selector('#lpWorld .isle-map'): bad += [(g, x) for x in pg.evaluate("""() => { const m = document.querySelector('#lpWorld .isle-map'), R = e => e.getBoundingClientRect(), out = [], path = m.querySelector(':scope > path[stroke-dasharray="2 14"]'); m.querySelectorAll('.clu').forEach(c => { const b = R(c.querySelector('rect')); if (!(path.compareDocumentPosition(c) & 4)) out.push('the path runs over ' + c.id); m.querySelectorAll('.isle').forEach(i => { const r = R(i); if (Math.min(r.bottom, b.bottom) - Math.max(r.top, b.top) > 2 && Math.min(r.right, b.right) - Math.max(r.left, b.left) > 2) out.push(i.id + ' stands on ' + c.id); }); }); return out; }""")]
    ok(seen == 156 and not bad and wide <= 0, f'L7 27 courses: a click on the stage shows its name, age, Unit 3 of three subjects, true numbers and only its own parts; {seen} parts load, nothing wider than the window {bad[:2]}')
    # 5. the five word games
    bad = []
    for g in (1, 3, 5, 11, 14, 21, 25):
        course(pg, g, 'play'); ids = ['racer', 'balloon', 'memory', 'spell', 'whack']
        for k, i in enumerate(ids):
            if g % 10 < 3: pg.click(f'.hm-games [data-game="{i}"]')
            else: course(pg, g, 'watch'); course(pg, g, 'play'); pg.click(f'.hm-g >> nth={k}')
            try: pg.wait_for_selector('#gameWrap #gPrompt :nth-child(1)', timeout=8000); pg.wait_for_selector('#gArena > *', timeout=4000)
            except Exception as e: bad.append((g, i, str(e)[:60]))
        if len([x for x in ids if x != 'tap']) != 5: bad.append((g, ids))
    ok(not bad, f'L9 All five word games start in seven courses {bad[:3]}')
    course(pg, 21, 'play'); pg.click('.hm-games [data-game="spell"]'); pg.click('#gStop'); pg.wait_for_selector('#gCont'); pg.click('#gCont'); ok(len(pg.query_selector_all('.hm-g')) == 5, 'L10 After a game: choose another one'); pg.click('.hm-games [data-game="racer"]'); pg.wait_for_selector('#gameWrap'); pg.click('#homeTabs [data-tab="watch"]'); pg.wait_for_timeout(200); ok(pg.query_selector('#gameWrap') is None, 'L11 Another function closes the game')
    # 6. practice with the real question card
    course(pg, 9, 'do'); pg.click('#homePanel .opt >> nth=0'); pg.click('#homePanel .qacts .btn.primary'); pg.wait_for_timeout(300); ok(pg.inner_text('#homePanel .fb').strip() != '' and len(pg.query_selector_all('.hm-dots button')) == 3, 'L12 Practice: three real questions with feedback at once'); pg.click('.hm-dots button >> nth=2'); ok('Question 3' in pg.inner_text('#homePanel .qcard'), 'L13 The numbers lead to the other questions')
    g = next(g for g in ALL if g % 10 > 2 and all(q['type'] == 'mcq' for q in TRY[str(g)]['q'])); course(pg, g, 'do'); two = None
    for i, q in enumerate(TRY[str(g)]['q']):   # the first question right, the second right, the third wrong twice
        opts = pg.eval_on_selector_all('#homePanel .opt', 'l => l.map(x => x.textContent.toLowerCase())'); words = lambda o: re.sub(r'<[^>]+>', '', o['t']).lower()
        good = [k for k, t in enumerate(opts) if any(words(o) in t and o['ok'] for o in q['options'])]; wrong = [k for k in range(len(opts)) if k not in good]
        for k in ([good[0]] if i < 2 else wrong[:2]): pg.locator('#homePanel .opt').nth(k).click(); pg.click('#homePanel .qacts .btn.primary'); pg.wait_for_timeout(200)
        if i == 2: pg.click('#homePanel >> text=I understand – continue')
        if i == 0: two = pg.inner_text('#homeNext')
        if i < 2: pg.click('#homeNext .btn')
    ok(two == 'Next question' and '2 of 3 right at the first try.' in pg.inner_text('#homeNext'), f'L13b After an answer the next question is one tap away, after the last one the result stands there (course {g})')
    pg.click('#homeNext .btn'); pg.wait_for_function(f"Core.STAGE === {g} && /^#(ex|v|l)-3-1/.test(location.hash)", timeout=20000); ok(pg.query_selector('.lockcard') is None and pg.query_selector('#guestWall') is None, f'L13c "More free questions" opens the practice of lesson 3.1 {pg.evaluate("location.hash")}'); pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('#lpUnits .lp-unit')
    # 7. the whole library in five true numbers; eight boxes for the chosen course
    T = S['total']; ok(pg.eval_on_selector_all('#lpStats .lp-stat b', 'l => l.map(x => x.textContent)') == [num(T[k]) for k in ('lessons', 'questions', 'tests', 'pc', 'cp')] and len(pg.query_selector_all('#inside .lp-in')) == 8, 'L15 The library shows the numbers of the 27 courses, and eight boxes say what the course has')
    # 8. exam papers: Checkpoint first at Stage 6* and Stage 9*, not named at the others; what is free is said
    course(pg, 6, 'exam'); a = pg.inner_text('#homePanel'); l6 = pg.query_selector('#homePanel a[href="#checkpoint-6"]'); course(pg, 5, 'exam'); c5 = pg.inner_text('#homePanel'); course(pg, 22, 'exam'); e2 = pg.inner_text('#homePanel')
    ok('10 papers in the format of the test' in a and a.index('10 papers in the format') < a.index('20 end-of-year papers') and l6 is not None and 'Checkpoint' not in c5 and 'Sets A and B are free with an account.' in c5 and 'Papers 1 and 2 are free with an account.' in e2 and pg.query_selector('#homePanel a[href="#pc-22"]') is not None, 'L18 Exam papers: Checkpoint first at Stage 6*, not at the others, the free papers named, the lists one tap away')
    # 9. families and schools
    ok(pg.eval_on_selector_all('#roles .lp-in b', 'l => l.map(x => x.textContent)') == ['Learner', 'Parent', 'Teacher', 'School'], 'L20 Learner, parent, teacher and school: one box each'); pg.evaluate("document.querySelector('#roles a[href=\"#schools\"]').click()"); pg.wait_for_selector('#orgReqForm'); ok(True, 'L21 "Camday for schools" opens the page with the form')
    # 10. the units: the invitation to try stands only where a visitor may watch; every other unit shows its lessons and what opens them (PREVIEW-RIGHT-01, Codex 25 Dec 2026)
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('#lpUnits .lp-unit'); seen = {'units': 0, 'try': 0}; bad = []
    for g in ALL:
        want = [(u['n'], len(u.get('sections') or [])) for u in load(f'stage{g}.json')['units'] if u.get('ready')]; course(pg, g)
        pg.wait_for_function("([h, k]) => document.querySelector('#lpUnits h2 span') && document.querySelector('#lpUnits h2 span').textContent.replace('*', '') === h && document.querySelectorAll('#lpUnits .lp-unit').length === k", arg=[f"{ {0: 'Science', 1: 'Mathematics', 2: 'English'}[g // 10]} Stage {g % 10}", len(want)], timeout=15000)
        r = pg.evaluate("[...document.querySelectorAll('#lpUnits .lp-unit')].map(e => ({ n: +e.querySelector('.lp-ut small').textContent.slice(5), go: e.tagName === 'BUTTON' && /Try \\d\\.1 free/.test(e.textContent), list: e.tagName === 'DETAILS' && !/free/.test(e.textContent) && /open with an account and a plan/.test(e.textContent) && !!e.querySelector('a[href=\"#signup\"]') ? e.querySelectorAll('li').length : 0, pic: !!e.querySelector('.tic') }))")
        seen['units'] += len(r); seen['try'] += sum(x['go'] for x in r)
        for x, (u, k) in zip(r, want):
            if x['n'] != u or not x['pic'] or x['go'] != (u in (1, 3)) or (u not in (1, 3) and (x['list'] != k or not k)): bad.append((g, x, k))
    ok(seen == {'units': 307, 'try': 54} and not bad, f'L22 307 units with their pictures: free to try at the 54 a visitor may watch, the lessons and the way in at the other 253 {seen} {bad[:3]}')
    # 11. from the page into the lesson, and what stays closed for a visitor
    course(pg, 29, 'watch'); pg.click('#cdOpen'); pg.wait_for_function("location.hash === '#v-3-1' && Core.STAGE === 29", timeout=20000); pg.wait_for_selector('.player'); ok(pg.query_selector('.lockcard') is None and pg.query_selector('#guestWall') is None, 'L23 "Open lesson 3.1 free" at English 9 opens it without an account')
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('#homeTabs [data-tab]'); course(pg, 15); pg.click('#heroGuest'); pg.wait_for_function("location.hash === '#v-3-1' && Core.STAGE === 15", timeout=20000)
    pg.evaluate("location.hash='v-2-1'"); pg.wait_for_selector('.lockcard'); ok('Sign up' in pg.inner_text('.lockcard'), 'L24 Every other topic shows locked, with the way in')
    pg.evaluate("location.hash='rd-1-1'"); pg.wait_for_selector('#guestWall'); ok(True, 'L25 Reading, worksheets and other rooms need an account')
    pg.evaluate("location.hash='u-1'"); pg.wait_for_selector('#readFirst')
    ok(pg.query_selector('#readLocked') is not None and pg.query_selector('#readPdf') is None and pg.query_selector('#readSite') is None and 'Create a free account' in pg.inner_text('#readFirst') and pg.query_selector('#readLocked a[href="#signup"]') is not None, 'L26 Unit page: a visitor gets no "Read on screen" or "Download PDF", only what opens them (at Unit 1 a free account) and the way to sign up')
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('#lpSel'); pg.evaluate("location.hash='stage-9'"); pg.wait_for_timeout(3500)
    ok('#stage-9' in pg.url and pg.query_selector('#guestWall') is None and 'Unit 1' in pg.inner_text('#main'), 'L27 A visitor opens a course page from the Stages menu without an account')
    for h in ('home', 'welcome', ''):   # three addresses, one page: the menu, the logo, the bare address
        q = b.new_page(); q.goto(BASE + '?reset=1#pricing'); q.wait_for_selector('#main h1'); q.evaluate(f"location.hash='{h}'"); q.wait_for_selector('.tp-inline .opt', timeout=15000); q.close()
    ok(True, 'L27b "Home" in the menu, the logo and the bare address show the same page')
    q = b.new_page(); q.goto(BASE + '?reset=1#welcome'); q.wait_for_selector('#lpOpenCourse'); q.click('#lpOpenCourse'); q.wait_for_selector('.storyov', timeout=15000); q.go_back(); q.wait_for_selector('#homePanel .opt', timeout=15000); q.wait_for_timeout(600)
    ok(q.query_selector('.storyov') is None, 'L27c Back from a course page: the story window of its world does not stay on top of the home page'); q.close()
    # 11b. every text of the page itself has a translation: what stands in the source of home.js or say.js and on the screen, without a row, would stay English for the other four languages
    q = b.new_page(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce'); q.goto(BASE + '?reset=1#welcome'); q.wait_for_selector('#lpUnits .lp-unit'); js = lambda f: open(os.path.join(ROOT, '..', f), encoding='utf-8').read(); lit = {x.replace("\\'", "'").strip() for x in re.findall(r"'((?:[^'\\\n]|\\.)*)'", js('home.js') + js('say.js'))}; D = json.loads(js('i18n/vi.json'))
    rows = [re.compile('^' + ''.join({'{}': r'\d[\d.,–-]*', '{t}': '.+?'}.get(x, re.escape(x)) for x in re.split(r'(\{t?\})', k)) + '$') for k, _ in D['p']]; seen = set()
    for g in (1, 21, 4, 6, 26, 19):
        for t in steps(g):
            course(q, g, None); q.evaluate(f"document.querySelector('#homeTabs [data-tab=\"{t}\"]').click()"); q.wait_for_function("!document.querySelector('#homePanel [role=status]:only-child')", timeout=15000)
            seen |= set(q.evaluate("""() => { const out = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); while (w.nextNode()) { const n = w.currentNode, p = n.parentElement; if (p && !p.closest('.qp, .opt, [data-notr], script, style, svg')) out.push(n.nodeValue.trim().replace(/\\s+/g, ' ')); }
              document.querySelectorAll('[aria-label]').forEach(e => out.push(e.getAttribute('aria-label'))); return out; }"""))
    miss = sorted(t for t in seen if t in lit and (' ' in t or t[:1].isupper()) and t not in D['t'] and not any(r.match(t) for r in rows) and t not in ('Camday', 'Checkpoint', 'Checkpoint*', 'Progress Check', 'Tutor Camday'))
    ok(len(seen) > 300 and not miss, f'L31 Every text of the page has a row in the translation tables {miss[:6]}'); q.close()
    # 12. every screen width, the keyboard
    bad = []
    for w in (320, 390, 768, 1024, 1440):
        c = b.new_context(viewport={'width': w, 'height': 844}, reduced_motion='reduce', is_mobile=w < 700, has_touch=w < 1000); q = c.new_page(); q.on('pageerror', lambda e: errs.append(str(e))); q.goto(BASE + '?reset=1#welcome'); q.wait_for_selector('#lpUnits .lp-unit'); q.wait_for_timeout(300)
        r = q.evaluate("({ over: document.documentElement.scrollWidth - innerWidth, small: [...document.querySelectorAll('.lp-hero button, #lpSel button, #homeTabs button, .hm-games button, #homePanel .btn')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height < 43.5; }).map(e => e.textContent.slice(0, 20)), h1: document.querySelectorAll('h1').length })")
        if r['over'] > 0 or r['small'] or r['h1'] != 1: bad.append((w, r))
        c.close()
    ok(not bad, f'L28 No sideways scrolling from 320 to 1440 px, buttons at least 44 px high, one heading 1 {bad[:2]}')
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('#homeTabs button'); pg.focus('#homeTabs [data-tab="watch"]'); pg.keyboard.press('Enter'); pg.wait_for_selector('#homePanel video', state='attached'); ok(pg.evaluate("document.activeElement.dataset.tab") == 'watch', 'L29 The steps work with the keyboard and keep the focus')
    # 13. a phone as families hold it, with the movements on: the nine stages on the first screen; a tap shows that stage under the bar, at Stages 1-2 with its game; the window moves under the bar after a tap on a step
    for l in ('en', 'vi'):
        c = b.new_context(viewport={'width': 390, 'height': 664}, is_mobile=True, has_touch=True); q = c.new_page(); q.on('pageerror', lambda e: errs.append(str(e))); q.add_init_script(f"localStorage.setItem('camday.lang', '{l}')"); q.goto(BASE + '?reset=1#welcome'); q.add_style_tag(content='.demobar{display:none!important}'); q.wait_for_selector('.tp-inline .opt'); q.wait_for_timeout(700)
        top = lambda x: q.evaluate('x => Math.round(document.querySelector(x).getBoundingClientRect().top)', x); nine = q.evaluate("Math.round(document.querySelector('#bigPick [data-stage=\"9\"]').getBoundingClientRect().bottom)"); q.tap('#bigPick [data-stage="2"]'); q.wait_for_timeout(1800); two = [top('#try h2'), top('.tp-inline .tp-words')]
        q.evaluate('scrollTo(0, 0)'); q.wait_for_timeout(900); q.tap('#bigPick [data-stage="6"]'); q.wait_for_timeout(1800); six = [top('#try h2'), top('#lpNow'), top('#homeTabs')]; q.tap('#homeTabs [data-tab="exam"]'); q.wait_for_timeout(1800); win = top('#courseDemo') - q.evaluate("Math.round(document.querySelector('header').getBoundingClientRect().bottom)")
        ok(nine <= 664 and 60 <= two[0] < 130 and two[1] < 560 and 60 <= six[0] < 130 and six[1] < 400 and six[2] < 620 and 0 <= win <= 24, f'L32 Phone, {l}: nine stages on the first screen; a tap brings the stage, Stage 2 with the question of its game; a step brings the window under the bar {nine} {two} {six} {win}'); c.close()
    # 14. Back from a lesson, and the page loaded again: the same course, the same step, the same place
    q = b.new_page(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce'); q.goto(BASE + '?reset=1#welcome'); q.wait_for_selector('#lpUnits .lp-unit'); course(q, 16, 'test'); q.wait_for_function("document.querySelector('#lpUnits h2 span').textContent === 'Mathematics Stage 6*'"); q.evaluate("document.querySelector('#lpUnits button.lp-unit').scrollIntoView({ block: 'center' })"); q.wait_for_timeout(200); y0 = q.evaluate('scrollY')
    q.click('#lpUnits button.lp-unit'); q.wait_for_selector('.player', timeout=20000); q.go_back(); q.wait_for_selector('#lpUnits .lp-unit', timeout=15000); q.wait_for_timeout(1500); at = lambda: (q.evaluate(now), q.evaluate("document.querySelector('#homeTabs .cur').dataset.tab"), abs(q.evaluate('scrollY') - y0) < 60)
    back = at(); q.reload(); q.wait_for_selector('#lpUnits .lp-unit', timeout=15000); q.wait_for_timeout(1500); ok(y0 > 1500 and back == (16, 'test', True) and at() == (16, 'test', True), f'L33 Back and a page loaded again return to the same place and the same course {y0} {back} {at()} {q.evaluate("scrollY")}'); q.close()
    ok(not errs, 'L30 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
