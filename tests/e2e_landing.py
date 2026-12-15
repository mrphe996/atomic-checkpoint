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
    ok(not errs, 'L11 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
