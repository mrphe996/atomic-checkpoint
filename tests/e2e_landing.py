"""The introduction page for visitors (web/home.js): one window with every function of a course, opened at Unit 3. A game that plays at once at Stages 1-2,
speaking, film, practice, notes, experiments, tests and papers in every one of the 27 courses; the true numbers; Unit 3 of all courses; what is free; who may do what;
the first screen of a phone, and the way back to the same place."""
import json, os, re, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; ROOT = os.path.join(os.path.dirname(__file__), '..', 'web', 'content')
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
load = lambda f: json.load(open(os.path.join(ROOT, f), encoding='utf-8')); S, TRY = load('stats.json'), load('home-try.json'); ALL = [k + n for k in (0, 10, 20) for n in range(1, 10)]
num = lambda n: f'{n:,}'
def course(pg, g, tab=None):
    if pg.evaluate(f"document.querySelector('#lpSel [data-sub=\"{g - g % 10}\"]').getAttribute('aria-pressed')") != 'true': pg.click(f'#lpSel [data-sub="{g - g % 10}"]')
    if pg.evaluate(f"document.querySelector('#lpSel [data-n=\"{g % 10}\"]').getAttribute('aria-pressed')") != 'true': pg.click(f'#lpSel [data-n="{g % 10}"]')
    if tab: pg.click(f'#homeTabs [data-tab="{tab}"]')
    pg.wait_for_function("document.querySelector('#homePanel .hm-in') && !document.querySelector('#homePanel [role=status]:only-child')", timeout=15000)
now = "(() => { const v = q => +document.querySelector(q + ' .on').dataset[q === '#lpSel .hm-subj' ? 'sub' : 'n']; return v('#lpSel .hm-subj') + v('#lpSel .hm-stg'); })()"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and m.text.startswith('home ') else None)
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('.tp-inline .opt')
    # 1. the first screen: a game that answers the first tap, every function in sight, what is free
    box = pg.locator('.tp-inline .tp-words').bounding_box(); ok(pg.evaluate(now) == 1 and box['y'] + box['height'] < 900, 'L1 Science Stage 1 opens with a picture question on the first screen, with no start button')
    right = pg.evaluate("TRY => document.querySelectorAll('.tp-inline .opt').length && TRY.findIndex(o => o.ok)", TRY['1']['tap'][0]['options']); pg.click(f'.tp-inline .opt >> nth={right}'); pg.wait_for_function("document.querySelector('.tp-inline .qn.on').textContent === '2'", timeout=9000); ok(True, 'L2 The first tap counts: the right picture, then question 2')
    tabs = pg.eval_on_selector_all('#homeTabs button:not([hidden])', "bs => bs.map(b => b.querySelector('b').textContent + ': ' + b.querySelector('.hm-tag').textContent)")
    ok(tabs == ['Games: Free now', 'Speak: Free now', 'Watch: Free now', 'Read: Free now', 'Experiment: Free account', 'Unit Tests: With a plan', 'Exams: Free account', 'Rewards: Free account'], f'L3 Every function stands in the list with who may open it {tabs}')
    nav = pg.eval_on_selector_all('.mainnav > a', "as => as.map(a => a.getAttribute('href'))"); ok(all(x in nav for x in ['#home', '#checkpoint', '#pricing', '#schools', '#help']), f'L4 The menu leads to Checkpoint, prices and schools {nav}')
    # 2. the whole tap round to its end
    for i in range(1, 6):
        r = next(k for k, o in enumerate(TRY['1']['tap'][i]['options']) if o.get('ok')); pg.click(f'.tp-inline .opt >> nth={r}')
        if i < 5: pg.wait_for_function(f"document.querySelector('.tp-inline .qn.on') && document.querySelector('.tp-inline .qn.on').textContent === '{i + 2}'", timeout=9000)
    pg.wait_for_selector('.hm-done', timeout=15000); ok('6 of 6 right at the first try' in pg.inner_text('.hm-done'), 'L5 The round ends with the result and the way on'); pg.click('.hm-done .btn.primary'); ok(pg.query_selector('.tp-inline .opt') is not None, 'L6 "Play again" starts a new round')
    course(pg, 22, 'play'); pg.click('.tp-inline .qn >> nth=3'); pg.wait_for_selector('.tp-inline .tp-tiles .tile'); h = pg.eval_on_selector_all('.tp-inline .tp-tiles .tile', 'l => l.map(x => x.offsetHeight)'); ok(h and max(h) <= 60, f'L5b The letter tiles of a spelling question keep their size {h[:3]}')
    # 3. every function of every course: the choice above stays, and what a course does not have comes from the nearest course that has it, by name
    bad, seen, wide, under = [], 0, 0, []; NAME = lambda g: f"{('Science', 'Mathematics', 'English')[g // 10]} Stage {g % 10}" + '*' * (g % 10 in (6, 9))
    for g in ALL:
        n = g % 10; course(pg, g)
        for t in ['play', 'say', 'watch'] + ['do'] * (n > 2) + ['read', 'lab', 'test', 'exam', 'map']:
            src = {'play': g - n + min(5, n), 'say': 20 + n, 'map': g - n + min(6, n)}.get(t, g)
            course(pg, g, t); r = pg.evaluate("(() => { const p = document.querySelector('#homePanel'), i = p.querySelector('.hm-in'); return { on: document.querySelector('#homeTabs .on').dataset.tab, g: " + now + ", t: i.innerText, from: (i.querySelector('.hm-from') || {}).textContent || '', over: p.scrollWidth - p.clientWidth }; })()"); seen += 1; wide = max(wide, r['over'])
            if t == 'map': under += pg.eval_on_selector_all('#homePanel .isle-peek .isle-name', 'l => l.filter(t => { const b = t.getBBox(); return b.x < -92 || b.x + b.width > 69; }).map(t => t.textContent)')
            if r['on'] != t or r['g'] != g or r['from'] != ('' if src == g else f'This part is from {NAME(src)}.') or 'did not load' in r['t'] or len(r['t']) < 40 or 'undefined' in r['t'] or 'NaN' in r['t']: bad.append((g, t, r['on'], r['g'], r['from'], r['t'][:80]))
    ok(seen == 237 and not bad and wide <= 0, f'L7 {seen} panels in 27 courses load, nothing wider than the window {bad[:3]}')
    ok(not under, f'L7b Every lesson name on the maps stands clear of its i button {under[:3]}')
    # 4. Mathematics and English: a model to move stands in the page itself, free
    course(pg, 14, 'lab'); chips = pg.locator('.hm-games [data-sim]'); chips.nth(1).click(); f = pg.frame_locator('.hm-sim'); f.locator('main, #app, svg, canvas').first.wait_for(state='visible', timeout=15000)
    ok(chips.count() > 5 and chips.nth(1).get_attribute('aria-pressed') == 'true' and pg.locator('#homeTabs [data-tab="lab"] .hm-tag').inner_text() == 'Free now', 'L8 The models of Mathematics open in the page, and the list says "Free now"')
    # 5. the five word games
    bad = []
    for g in (1, 3, 5, 11, 14, 21, 25):
        course(pg, g, 'play'); ids = pg.eval_on_selector_all('.hm-games button', 'bs => bs.map(b => b.dataset.game)')
        for i in [x for x in ids if x != 'tap']:
            pg.click(f'.hm-games [data-game="{i}"]')
            try: pg.wait_for_selector('#gameWrap #gPrompt :nth-child(1)', timeout=8000); pg.wait_for_selector('#gArena > *', timeout=4000)
            except Exception as e: bad.append((g, i, str(e)[:60]))
        if len([x for x in ids if x != 'tap']) != 5: bad.append((g, ids))
    ok(not bad, f'L9 All five word games start in seven courses {bad[:3]}')
    pg.click('.hm-games [data-game="spell"]'); pg.click('#gStop'); pg.wait_for_selector('#gCont'); pg.click('#gCont'); ok(len(pg.query_selector_all('.hm-g')) == 5, 'L10 After a game: choose another one'); pg.click('.hm-games [data-game="racer"]'); pg.wait_for_selector('#gameWrap'); pg.click('#homeTabs [data-tab="watch"]'); pg.wait_for_timeout(200); ok(pg.query_selector('#gameWrap') is None, 'L11 Another function closes the game')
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
    pg.click('#homeNext .btn'); pg.wait_for_function(f"Core.STAGE === {g} && /^#(ex|v|l)-3-1/.test(location.hash)", timeout=20000); ok(pg.query_selector('.lockcard') is None and pg.query_selector('#guestWall') is None, f'L13c "More free questions" opens the practice of lesson 3.1 {pg.evaluate("location.hash")}'); pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('.hm-stage')
    # 7. the numbers: the chosen course, the nine stages, all 27 courses
    bad = []
    for g in ALL:
        course(pg, g); d = dict(pg.eval_on_selector_all('#lpStats dl > div', "xs => xs.map(x => [x.querySelector('dt').textContent, x.querySelector('dd').textContent])")); c = S['courses'][str(g)]
        w = {'units': c['units'], 'lessons': c['lessons'], 'lesson films': c['films'], 'practice questions': c['questions'], 'Unit Tests': c['tests'], 'Progress Check papers': c['pc'], **({'End of Unit papers': c['eou']} if c['eou'] else {}), **({'unit experiments': c['xp']} if c['xp'] else {}), **({'lesson books': c['books']} if c['books'] else {}), **({'Checkpoint papers*': c['cp']} if c['cp'] else {})}
        if d != {k: num(v) for k, v in w.items()}: bad.append((g, d, w))
    ok(not bad, f'L14 The numbers under the window are those of the chosen course, for all 27 {bad[:1]}')
    rows = pg.evaluate("[...document.querySelectorAll('#homeTable tbody tr, #homeTable tfoot tr')].map(r => [r.dataset.g || 'all', ...[...r.querySelectorAll('td')].map(c => c.textContent)])"); K = ['units', 'lessons', 'films', 'questions', 'tests', 'eou', 'xp', 'books', 'pc', 'cp']
    ok(len(rows) == 28 and all(r[1:] == [num(c[k]) if c[k] else '–' for k in K] for r in rows for c in [S['total'] if r[0] == 'all' else S['courses'][r[0]]]), 'L15 The table shows every number of 27 courses and the total')
    cards = pg.evaluate("[...document.querySelectorAll('.hm-stage')].map(c => ({ n: +c.dataset.stage, h: c.querySelector('h3').textContent, star: c.classList.contains('star'), d: Object.fromEntries([...c.querySelectorAll('dl > div')].map(x => [x.querySelector('dt').textContent, x.querySelector('dd').textContent])), u: [...c.querySelectorAll('.hm-u3 > li')].map(l => [+l.querySelector('[data-u3]').dataset.u3, l.querySelector('summary').textContent, l.querySelectorAll('li').length]) }))")
    tot = lambda n, k: sum(S['courses'][str(n + o)][k] for o in (0, 10, 20))
    ok([c['n'] for c in cards] == list(range(1, 10)) and all(c['star'] == (c['n'] in (6, 9)) and c['h'] == f"Stage {c['n']}" + ('*' if c['star'] else '') and c['d']['practice questions'] == num(tot(c['n'], 'questions')) and c['d']['Unit Tests'] == num(tot(c['n'], 'tests')) and c['d']['Progress Check papers'] == num(tot(c['n'], 'pc')) and c['d'].get('Checkpoint papers*') == (num(tot(c['n'], 'cp')) if c['star'] else None) for c in cards), 'L16 Nine stages with their true numbers; Stage 6* and Stage 9* carry the star and their Checkpoint papers')
    ok(sorted(x[0] for c in cards for x in c['u']) == ALL and all(x[1] == S['courses'][str(x[0])]['u3']['t'] and x[2] == len(S['courses'][str(x[0])]['u3']['l']) for c in cards for x in c['u']), 'L17 Unit 3 of all 27 courses with its name and its lessons')
    # 8. Exams: the free papers, Checkpoint only at Stage 6 and Stage 9
    course(pg, 6, 'exam'); a = pg.inner_text('#homePanel'); course(pg, 5, 'exam'); c5 = pg.inner_text('#homePanel'); course(pg, 22, 'exam'); e2 = pg.eval_on_selector_all('#homePanel .hm-ex:not(.star) li.free', 'l => l.map(x => x.textContent)')
    ok('10 papers in the format of the test' in a and a.index('10 papers in the format') < a.index('20 end-of-year papers') and 'for Stage 6* and Stage 9* only' in c5 and e2 == ['Paper 1Free', 'Paper 2Free'], 'L18 Exams: Checkpoint first at Stage 6*, a note at the others, the free papers marked')
    ok(all(pg.query_selector(f'#homePanel a[href="{h}"]') for h in ('#pc-22', '#checkpoint-26')), 'L19 The lists of papers are one tap away')
    # 9. who may do what, and the way for schools
    ok(len(pg.query_selector_all('#homeRoles tbody tr')) == 8 and pg.query_selector('#roles a[href="#schools"]') is not None and len(pg.query_selector_all('#free .hm-col')) == 3, 'L20 What is free in three lists, and the table of who may do what, with the way for schools')
    pg.evaluate("document.querySelector('#roles a[href=\"#schools\"]').click()"); pg.wait_for_selector('#orgReqForm'); ok(True, 'L21 "Camday for schools" opens the page with the form')
    # 10. the units: the invitation to try stands only where a visitor may watch; every other unit shows its lessons and what opens them (PREVIEW-RIGHT-01, Codex 25 Dec 2026)
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('#lpUnits .lp-unit'); seen = {'units': 0, 'try': 0}; bad = []
    for g in ALL:
        want = [(u['n'], len(u.get('sections') or [])) for u in load(f'stage{g}.json')['units'] if u.get('ready')]; course(pg, g)
        pg.wait_for_function("([h, k]) => document.querySelector('#lpUnits h2 span').textContent.replace('*', '') === h && document.querySelectorAll('#lpUnits .lp-unit').length === k", arg=[f"{ {0: 'Science', 1: 'Mathematics', 2: 'English'}[g // 10]} Stage {g % 10}", len(want)], timeout=15000)
        r = pg.evaluate("[...document.querySelectorAll('#lpUnits .lp-unit')].map(e => ({ n: +e.querySelector('.lp-ut small').textContent.slice(5), go: e.tagName === 'BUTTON' && /Try \\d\\.1 free/.test(e.textContent), list: e.tagName === 'DETAILS' && !/free/.test(e.textContent) && /open with an account and a plan/.test(e.textContent) && !!e.querySelector('a[href=\"#signup\"]') ? e.querySelectorAll('li').length : 0, pic: !!e.querySelector('.tic') }))")
        seen['units'] += len(r); seen['try'] += sum(x['go'] for x in r)
        for x, (u, k) in zip(r, want):
            if x['n'] != u or not x['pic'] or x['go'] != (u in (1, 3)) or (u not in (1, 3) and (x['list'] != k or not k)): bad.append((g, x, k))
    ok(seen == {'units': 307, 'try': 54} and not bad, f'L22 307 units with their pictures: free to try at the 54 a visitor may watch, the lessons and the way in at the other 253 {seen} {bad[:3]}')
    # 11. from the page into the lesson, and what stays closed for a visitor
    pg.click('[data-u3="29"]'); pg.wait_for_function("location.hash === '#v-3-1' && Core.STAGE === 29", timeout=20000); pg.wait_for_selector('.player'); ok(pg.query_selector('.lockcard') is None and pg.query_selector('#guestWall') is None, 'L23 "Free" at English 9 opens lesson 3.1 without an account')
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('[data-u3="15"]'); pg.click('[data-u3="15"]'); pg.wait_for_function("location.hash === '#v-3-1' && Core.STAGE === 15", timeout=20000)
    pg.evaluate("location.hash='v-2-1'"); pg.wait_for_selector('.lockcard'); ok('Sign up' in pg.inner_text('.lockcard'), 'L24 Every other topic shows locked, with the way in')
    pg.evaluate("location.hash='rd-1-1'"); pg.wait_for_selector('#guestWall'); ok(True, 'L25 Reading, worksheets and other rooms need an account')
    pg.evaluate("location.hash='u-1'"); pg.wait_for_selector('#readFirst')
    ok(pg.query_selector('#readLocked') is not None and pg.query_selector('#readPdf') is None and pg.query_selector('#readSite') is None and 'open with a plan' in pg.inner_text('#readFirst') and pg.query_selector('#readLocked a[href="#signup"]') is not None, 'L26 Unit page: a visitor gets no "Read on screen" or "Download PDF", only what opens them and the way to sign up')
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('#lpSel'); pg.evaluate("location.hash='stage-9'"); pg.wait_for_timeout(3500)
    ok('#stage-9' in pg.url and pg.query_selector('#guestWall') is None and 'Unit 1' in pg.inner_text('#main'), 'L27 A visitor opens a course page from the Stages menu without an account')
    for h in ('home', 'welcome', ''):   # three addresses, one page: the menu, the logo, the bare address
        q = b.new_page(); q.goto(BASE + '?reset=1#pricing'); q.wait_for_selector('#main h1'); q.evaluate(f"location.hash='{h}'"); q.wait_for_selector('.tp-inline .opt', timeout=15000); q.close()
    ok(True, 'L27b "Home" in the menu, the logo and the bare address show the same page')
    q = b.new_page(); q.goto(BASE + '?reset=1#welcome'); q.wait_for_selector('#lpOpenCourse'); q.click('#lpOpenCourse'); q.wait_for_selector('.storyov', timeout=15000); q.go_back(); q.wait_for_selector('#homePanel .opt', timeout=15000); q.wait_for_timeout(600)
    ok(q.query_selector('.storyov') is None, 'L27c Back from a course page: the story window of its world does not stay on top of the home page'); q.close()
    # 11b. every text of the page itself has a translation: what stands in the source of home.js or say.js and on the screen, without a row, would stay English for the other four languages
    q = b.new_page(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce'); q.goto(BASE + '?reset=1#welcome'); q.wait_for_selector('.hm-stage'); js = lambda f: open(os.path.join(ROOT, '..', f), encoding='utf-8').read(); lit = {x.replace("\\'", "'").strip() for x in re.findall(r"'((?:[^'\\\n]|\\.)*)'", js('home.js') + js('say.js'))}; D = json.loads(js('i18n/vi.json'))
    rows = [re.compile('^' + ''.join({'{}': r'\d[\d.,–-]*', '{t}': '.+?'}.get(x, re.escape(x)) for x in re.split(r'(\{t?\})', k)) + '$') for k, _ in D['p']]; seen = set()
    for g in (1, 21, 4, 6, 26, 19):
        for t in ('play', 'say', 'watch', 'do', 'read', 'lab', 'test', 'exam', 'map'):
            course(q, g, None); q.evaluate(f"document.querySelector('#homeTabs [data-tab=\"{t}\"]').click()"); q.wait_for_function("!document.querySelector('#homePanel [role=status]:only-child')", timeout=15000)
            seen |= set(q.evaluate("""() => { const out = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); while (w.nextNode()) { const n = w.currentNode, p = n.parentElement; if (p && !p.closest('.qp, .opt, [data-notr], script, style, svg')) out.push(n.nodeValue.trim().replace(/\\s+/g, ' ')); }
              document.querySelectorAll('[aria-label]').forEach(e => out.push(e.getAttribute('aria-label'))); return out; }"""))
    miss = sorted(t for t in seen if t in lit and (' ' in t or t[:1].isupper()) and t not in D['t'] and not any(r.match(t) for r in rows) and t not in ('Camday', 'Checkpoint', 'Checkpoint*', 'Progress Check', 'Progress Check, Checkpoint*'))
    ok(len(seen) > 300 and not miss, f'L31 Every text of the page has a row in the translation tables {miss[:6]}'); q.close()
    # 12. every screen width, the keyboard
    bad = []
    for w in (320, 390, 768, 1024, 1440):
        c = b.new_context(viewport={'width': w, 'height': 844}, reduced_motion='reduce', is_mobile=w < 700, has_touch=w < 1000); q = c.new_page(); q.on('pageerror', lambda e: errs.append(str(e))); q.goto(BASE + '?reset=1#welcome'); q.wait_for_selector('.hm-stage'); q.wait_for_timeout(300)
        r = q.evaluate("({ over: document.documentElement.scrollWidth - innerWidth, small: [...document.querySelectorAll('.hm-hero button:not(.qn), .hm-hero a.btn, .hm-stage button')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height < 43.5; }).map(e => e.textContent.slice(0, 20)), h1: document.querySelectorAll('h1').length })")
        if r['over'] > 0 or r['small'] or r['h1'] != 1: bad.append((w, r))
        c.close()
    ok(not bad, f'L28 No sideways scrolling from 320 to 1440 px, buttons at least 44 px high, one heading 1 {bad[:2]}')
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('#homeTabs button'); pg.focus('#homeTabs [data-tab="watch"]'); pg.keyboard.press('Enter'); pg.wait_for_selector('#homePanel video', state='attached'); ok(pg.evaluate("document.activeElement.dataset.tab") == 'watch', 'L29 The list works with the keyboard and keeps the focus')
    # 13. a phone as families hold it, with the movements on: the question of the game on the first screen, the functions in one row, the window under the bar after a tap
    for l in ('en', 'vi'):
        c = b.new_context(viewport={'width': 390, 'height': 664}, is_mobile=True, has_touch=True); q = c.new_page(); q.on('pageerror', lambda e: errs.append(str(e))); q.add_init_script(f"localStorage.setItem('camday.lang', '{l}')"); q.goto(BASE + '?reset=1#welcome'); q.add_style_tag(content='.demobar{display:none!important}'); q.wait_for_selector('.tp-inline .opt'); q.wait_for_timeout(700)
        y = q.evaluate("['.tp-inline .tp-words', '.tp-inline .opt', '#homeTabs'].map(s => { const r = document.querySelector(s).getBoundingClientRect(); return [Math.round(r.top), Math.round(r.bottom)]; })"); first = y[0][1] <= 664 and y[1][0] < 640
        q.tap('#lpSel [data-n="6"]'); q.wait_for_timeout(300); q.evaluate("document.querySelector('#homeTabs').scrollLeft = 400"); q.wait_for_timeout(100); q.tap('#homeTabs [data-tab="exam"]'); q.wait_for_timeout(1800)
        t = q.evaluate("({ top: Math.round(document.querySelector('#homeTabs').getBoundingClientRect().top), bar: Math.round(document.querySelector('header').getBoundingClientRect().bottom), x: (r => r.left >= 0 && r.right <= innerWidth)(document.querySelector('#homeTabs .on').getBoundingClientRect()), panel: Math.round(document.querySelector('#homePanel h2').getBoundingClientRect().top) })")
        ok(first and 0 <= t['top'] - t['bar'] <= 24 and t['x'] and t['panel'] < 300, f'L32 Phone, {l}: the question and its pictures stand on the first screen; after a tap the row of functions and its window stand under the bar {y} {t}'); c.close()
    # 14. Back from a lesson, and the page loaded again: the same course, the same function, the same place
    q = b.new_page(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce'); q.goto(BASE + '?reset=1#welcome'); q.wait_for_selector('.hm-stage'); course(q, 18, 'test'); q.evaluate("document.querySelector('[data-u3=\"26\"]').scrollIntoView({ block: 'center' })"); q.wait_for_timeout(200); y0 = q.evaluate('scrollY')
    q.click('[data-u3="26"]'); q.wait_for_selector('.player', timeout=20000); q.go_back(); q.wait_for_selector('.hm-stage', timeout=15000); q.wait_for_timeout(1500); at = lambda: (q.evaluate(now), q.evaluate("document.querySelector('#homeTabs .on').dataset.tab"), abs(q.evaluate('scrollY') - y0) < 60)
    back = at(); q.reload(); q.wait_for_selector('.hm-stage', timeout=15000); q.wait_for_timeout(1500); ok(y0 > 1500 and back == (18, 'test', True) and at() == (18, 'test', True), f'L33 Back and a page loaded again return to the same place and the same course {y0} {back} {at()} {q.evaluate("scrollY")}')
    r = q.evaluate("(t => t.scrollWidth - t.clientWidth)(document.querySelector('#homeTable').closest('[role=region]'))"); ok(r <= 0, f'L34 The table with every number fits a laptop of 1280 px {r}'); q.close()
    ok(not errs, 'L30 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
