"""Home page for visitors: choose any subject and stage, preview one real lesson (watch + practice), library counts,
the chosen course's units; opening the course previews one topic and locks the rest; course pages open without an account."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('#lpSel')
    ok(pg.query_selector('#lpSel [data-sub="0"].on') and pg.query_selector('#lpSel [data-n="7"].on'), 'L1 Default: Science Stage 7 with its real first lesson')
    pg.click('#lpSel [data-sub="10"]'); pg.wait_for_timeout(300); pg.click('#lpSel [data-n="5"]'); pg.wait_for_selector('#courseDemo .lp-body', timeout=15000)
    ok('Mathematics Stage 5' in pg.inner_text('#courseDemo .lp-bar'), 'L2 Choosing Mathematics + Stage 5 shows a real Stage 5 Maths lesson')
    pg.click('#courseDemo [data-step="practice"]'); pg.wait_for_selector('#courseDemo .lp-qopen')
    ok(len(pg.query_selector_all('#courseDemo .lp-qopen')) >= 1, 'L3 Practice: real questions with a Check button')
    pg.click('#courseDemo [data-step="test"]'); ok(pg.query_selector('#courseDemo .lp-locked') is not None, 'L4 Test and Progress are locked for visitors')
    pg.wait_for_selector('#lpStats .lp-stat'); ok(len(pg.query_selector_all('#lpStats .lp-stat')) == 5, 'L5 Library counts: lessons, questions, Unit Tests, Primary and Lower Secondary papers')
    pg.wait_for_selector('#lpUnits .lp-unit'); ok(pg.inner_text('#lpUnits h2') == 'Everything in Cambridge Mathematics Stage 5', 'L6 The units are those of the chosen course')
    pg.wait_for_selector('#lpWorld .lpw-map svg', state='attached', timeout=15000)
    ok('Maths Explorers' in pg.inner_text('#lpWorld h2') and len(pg.query_selector_all('#lpWorld .lpw-prize')) == 5 and pg.query_selector('#lpWorld .lpw-pic svg') is not None, 'L12 The journey: world name, story, rewards and the map of the chosen course')
    ok(all(pg.query_selector(f'#lpUnits .lp-unit:nth-child({i}) .tic') for i in (1, 9)), 'L13 Every unit card has its picture')
    pg.click('#lpOpenCourse'); pg.wait_for_function("/^#v-\\d+-1$/.test(location.hash)", timeout=20000); pg.wait_for_timeout(800)
    ok(pg.query_selector('#guestWall') is None and pg.query_selector('.lockcard') is None, 'L7 Open the course: its first topic opens as a preview, no account')
    pg.evaluate("location.hash='v-2-1'"); pg.wait_for_selector('.lockcard'); ok('choose a plan' in pg.inner_text('.lockcard'), 'L8 Every other topic shows locked: account and plan needed')
    pg.evaluate("location.hash='rd-1-1'"); pg.wait_for_selector('#guestWall'); ok(True, 'L9 Reading, worksheets and other rooms need an account')
    pg.evaluate("location.hash='u-1'"); pg.wait_for_selector('#readFirst')
    ok(pg.query_selector('#readLocked') is not None and pg.query_selector('#readPdf') is None and pg.query_selector('#readSite') is None
       and 'Create a free account' in pg.inner_text('#readFirst'), 'L14 Unit page: a visitor gets no "Read on screen" or "Download PDF", only the sign-up card')
    pg.evaluate("location.hash='v-1-1'"); pg.wait_for_timeout(800)
    rn = pg.query_selector('#readNotes')
    if rn: rn.click(); pg.wait_for_selector('.modal'); ok('Create an account to read' in pg.inner_text('.modal') and pg.query_selector('#reader') is None, 'L15 "Read the notes" in the preview topic asks for an account instead of opening every topic\'s notes'); pg.keyboard.press('Escape')
    else: ok(True, 'L15 (no "Read the notes" button in this preview topic)')
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('#lpSel'); pg.evaluate("location.hash='stage-9'"); pg.wait_for_timeout(3500)
    ok('#stage-9' in pg.url and pg.query_selector('#guestWall') is None and 'Unit 1' in pg.inner_text('#main'), 'L10 A visitor opens a course page from the Stages menu without an account')
    # the invitation to try stands only where a visitor may watch; every other unit shows its lessons and what opens them (PREVIEW-RIGHT-01, Codex 25 Dec 2026)
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('#lpSel'); seen = {'units': 0, 'try': 0}; bad = []
    for sub in (0, 10, 20):
        for n in range(1, 10):
            pg.evaluate("([a, b]) => { document.querySelector(`#lpSel [data-sub='${a}']`).click(); }", [sub, n]); pg.wait_for_timeout(60); pg.evaluate("n => document.querySelector(`#lpSel [data-n='${n}']`).click()", n)
            want = pg.evaluate("async g => (await (await fetch(`content/stage${g}.json`)).json()).units.filter(u => u.ready).map(u => [u.n, (u.sections || []).length])", sub + n)
            pg.wait_for_function("([h, k]) => document.querySelector('#lpUnits h2').textContent.endsWith(h) && document.querySelectorAll('#lpUnits .lp-unit').length === k", arg=[f"{ {0: 'Science', 10: 'Mathematics', 20: 'English'}[sub]} Stage {n}", len(want)], timeout=15000)
            r = pg.evaluate("[...document.querySelectorAll('#lpUnits .lp-unit')].map(e => ({ n: +e.querySelector(\".lp-ut small\").textContent.slice(5), go: e.tagName === 'BUTTON' && /Preview/.test(e.textContent), list: e.tagName === 'DETAILS' && !/Preview/.test(e.textContent) && /open with an account and a plan/.test(e.textContent) && !!e.querySelector('a[href=\"#signup\"]') ? e.querySelectorAll('li').length : 0 }))")
            seen['units'] += len(r); seen['try'] += sum(x['go'] for x in r)
            for x, (u, k) in zip(r, want):
                if x['n'] != u or x['go'] != (u in (1, 3)) or (u not in (1, 3) and (x['list'] != k or not k)): bad.append((sub + n, x, k))
    ok(seen == {'units': 307, 'try': 54} and not bad, f'L16 307 units: a preview at the 54 a visitor may watch, the lessons and the way in at the other 253 {seen} {bad[:3]}')
    pg.click('#lpUnits .lp-more summary'); ok(pg.locator('#lpUnits .lp-more[open] li').first.is_visible(), 'L17 The list of lessons opens in the card')
    pg.locator('#lpUnits .lp-unit', has_text='UNIT 3').first.click(); pg.wait_for_function("location.hash === '#v-3-1'", timeout=20000); pg.wait_for_selector('.player'); ok(pg.query_selector('.lockcard') is None, 'L18 Preview 3.1 opens lesson 3.1')
    # the card of ESL 2 shows lesson 1.0, because the film of 1.1 names another lesson: its button opens 1.0, too (Codex, 27 Dec 2026: it opened 1.1)
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('#lpSel'); pg.click('#lpSel [data-sub="20"]'); pg.wait_for_timeout(300); pg.click('#lpSel [data-n="2"]'); pg.wait_for_selector('#courseDemo .lp-bar >> text=1.0 Welcome!', timeout=15000)
    pg.click('#cdOpen'); pg.wait_for_selector('.player', timeout=20000); ok(pg.evaluate("location.hash") == '#v-1-0' and 'Welcome!' in pg.inner_text('#main') and pg.query_selector('.lockcard') is None, 'L19 "Open this lesson" opens the lesson that the card names, without an account')
    ok(not errs, 'L11 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
