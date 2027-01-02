"""Checkpoint: a page of its own for the three subjects in the top menu, in the list of the course only at Stage 6 and Stage 9, the old exam room gone; its papers use the exam room of
Progress Check, choices included, and stay out of the lists of Progress Check. The papers are fixtures (tests/fixtures/cp*.paper.txt): no real paper is needed. Server on :8765."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from _nostory import nostory
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
def go(pg, h, sel): pg.evaluate(f"location.hash='x';location.hash='{h}'"); pg.wait_for_selector(sel, timeout=15000)
def paper(pid): return json.loads(subprocess.run(['node', '-e', "process.stdout.write(JSON.stringify(require('./shared/paper-core.js').parse(require('fs').readFileSync('tests/fixtures/" + pid + ".paper.txt', 'utf8'))))"], cwd=ROOT, check=True, capture_output=True, text=True).stdout)
SCI, ENG = paper('cp6-sci-z-p1'), paper('cp9-esl-z-p1'); SCI['items'][1]['solsvg'] = '<svg xmlns="http://www.w3.org/2000/svg" width="40" height="30" viewBox="0 0 40 30"><rect width="40" height="30" fill="#cde"/></svg>'
CARD = lambda P, **k: {**{x: P[x] for x in ('id', 'subject', 'level', 'number', 'title', 'minutes', 'max')}, 'set_code': P['set'], 'stage': P['stage'] + 10, **k}
PC = {'id': 'sci6-a-p1', 'subject': 'Science', 'level': 'normal', 'number': 1, 'title': 'Science · Stage 6 · Set A · Paper 1', 'minutes': 35, 'max': 40, 'set_code': 'A', 'stage': 6}
LIST = [CARD(SCI), CARD(SCI, id='cp6-sci-z-p2', set_code='C'), CARD(ENG), CARD(ENG, id='cp9-esl-z-p2', number=2), PC]
def papers(pg):
    pg.route('**/content/demo/papers/index.json', lambda r: r.fulfill(json=LIST))
    pg.route('**/content/demo/papers/cp*-p1.json', lambda r: r.fulfill(json=SCI if 'sci' in r.request.url else ENG))
    pg.route('**/media/papers/cp*/*', lambda r: r.fulfill(content_type='image/svg+xml', body='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 200"><rect x="90" y="30" width="120" height="150" fill="#8CC5A0"/></svg>'))
SIGNUP = """(async()=>{ await Backend.signUp({email:'cp%d@example.com',password:'password123',name:'Cp Kid',birthYear:2015,grade:'Year 6',stage:%d,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); })()"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for size, stage in [((1280, 900), 6), ((390, 844), 6), ((1024, 768), 5)]:
        pg = b.new_page(viewport={'width': size[0], 'height': size[1]}); errs = []; tag = f'{size[0]} px, Stage {stage}'
        pg.on('pageerror', lambda e: errs.append(str(e))); papers(pg); pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core'); nostory(pg)
        pg.evaluate(SIGNUP % (size[0], stage)); pg.wait_for_timeout(1800); pg.evaluate(f"Core.enrol({stage}, '0')"); pg.wait_for_timeout(1000)
        pg.evaluate("location.hash='home'"); pg.wait_for_selector('.mainnav', state='attached'); ok(pg.locator('.mainnav a[href="#checkpoint"]').count() == 1, f'[{tag}] C1 Checkpoint stands in the top menu')
        pg.evaluate("location.hash='u-1'"); pg.wait_for_timeout(1500); ok(pg.evaluate("document.querySelectorAll('.toc .tocfoot a[href^=\"#checkpoint\"]').length") == (1 if stage == 6 else 0), f'[{tag}] C2 The list of the course names it only at Stage 6 and Stage 9')
        go(pg, 'tests', '#testsSummary'); pg.wait_for_timeout(700); ok(pg.locator('#cpCard').count() == (1 if stage == 6 else 0), f'[{tag}] C3 So does Tests & exams')
        go(pg, 'checkpoint', '#pcList'); t = pg.inner_text('.pcfilter'); ok(all(x in t for x in ('Stage 6', 'Stage 9', 'Science', 'Mathematics', 'English')) and 'Checkpoint Science Stage 6' in pg.inner_text('h1').replace('\n', ' '), f'[{tag}] C4 One page: two Stages, three subjects, open at the learner\'s own ({t!r})')
        ok(pg.locator('#pcList .pcc').count() == 2 and pg.locator('#pcList .pcc').nth(0).locator('.pccgo').get_attribute('href') == '#pcx-cp6-sci-z-p1' and pg.locator('#pcList .pcctag.hard, .pctabs[aria-label="Paper level"]').count() == 0, f'[{tag}] C5 Its own papers, without the words Normal and Hard')
        if stage == 5: ok(pg.locator('#pcList .pcc').nth(1).locator('.pccgo').get_attribute('href') == '#checkout-6', f'[{tag}] C6 Set C belongs to the course of Stage 6')
        ok(pg.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), f'[{tag}] C7 No sideways scrolling')
        for old in ('cpx-A1', 'cpr-A1'): pg.evaluate(f"location.hash='{old}'"); pg.wait_for_timeout(900); ok(pg.evaluate("location.hash") == '#checkpoint', f'[{tag}] C8 The old link #{old} leads to the new page')
        if stage == 6:
            pg.click('#pcList .pcc .pccgo[href="#pcx-cp6-sci-z-p1"]'); pg.wait_for_selector('#startTest'); pg.click('#startTest'); pg.wait_for_selector('#pcSheet'); ok('CHECKPOINT' in pg.inner_text('.pccover') and 'PROGRESS' not in pg.inner_text('.pccover'), f'[{tag}] C9 The sheet names itself Checkpoint')
            if size[0] == 390: w = pg.evaluate("(i => i && i.clientWidth - 2 * parseFloat(getComputedStyle(i).paddingLeft))(document.querySelector('.pcqbody>.pcfig img'))"); ok(w and w >= 320, f'[{tag}] C9b On a phone a picture has the whole width of the sheet, so its words stay readable: {w} px (PHONE-PICTURE-01)')
            pg.fill('#pcp-cp6-sci-z-p1-q1a input', '0'); pg.click('#submitTest'); pg.click('.modal .btn.primary'); pg.wait_for_selector('#pcScore'); pg.wait_for_timeout(500)
            ok(pg.inner_text('#pcScore').startswith('1/4') and pg.locator('.pcsol img').count() == 1 and pg.evaluate("document.querySelector('.pcsol img').naturalWidth") == 40, f'[{tag}] C10 Marked at once; the answer as a drawing stands in the mark scheme')
            ok('Checkpoint' in pg.inner_text('.crumb2') and pg.locator('.crumb2 a[href="#checkpoint-6"]').count() == 1, f'[{tag}] C11 The way back leads to Checkpoint')
            go(pg, 'pc', '#pcList'); ok('Set A · Paper 1' in pg.inner_text('#pcList') and pg.locator('#pcList .pcc').count() == 1 and pg.locator('#pcHistory').count() == 0, f'[{tag}] C12 Progress Check shows neither the papers nor the sittings of Checkpoint')
            go(pg, 'pcd-cp6-sci-z-p1', '.pcprint'); f = pg.inner_text('.pcfront'); ok('CHECKPOINT' in f and 'PROGRESS' not in f, f'[{tag}] C13 The printed paper is headed Checkpoint')
            go(pg, 'checkpoint-29', '#pcList'); c = pg.locator('#pcList .pcc'); ok('Reading and Usage' in c.nth(0).inner_text() and 'Listening' in c.nth(1).inner_text() and c.nth(1).locator('.pccdl.pdf').count() == 0, f'[{tag}] C14 English: the papers carry their names, Listening has no PDF')
            pg.click('#pcList .pcc .pccgo[href="#pcx-cp9-esl-z-p1"]'); pg.wait_for_selector('#startTest'); pg.click('#startTest'); pg.wait_for_selector('#pcSheet .opt'); pg.click('#pcp-cp9-esl-z-p1-q1a .opt:nth-child(2)'); pg.fill('#pcp-cp9-esl-z-p1-q2a input >> nth=0', 'on')
            pg.click('#submitTest'); pg.click('.modal .btn.primary'); pg.wait_for_selector('#pcScore'); ok(pg.inner_text('#pcScore').startswith('2/3') and 'belonged' in pg.inner_text('#pcp-cp9-esl-z-p1-q1a .pcms'), f'[{tag}] C15 A choice of A, B, C is marked ({pg.inner_text("#pcScore")})')
            go(pg, 'pcd-cp9-esl-z-p1', '.pcprint'); ok(pg.locator('.pcprint .pcopts li').count() == 3, f'[{tag}] C16 The choices are printed')
        ok(not errs, f'[{tag}] C99 No page errors {errs[:3]}'); pg.close()
    b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(len(LOG) - len(bad), 'of', len(LOG)); sys.exit(1 if bad else 0)
