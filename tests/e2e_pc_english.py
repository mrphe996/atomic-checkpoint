"""Progress Check, English papers (one paper with every skill): pictures with letters, a recording that plays twice at most, a framed text, gaps numbered from {1}, a piece of writing.
A learner sits tests/fixtures/esl6-zz-p1.paper.txt, hands in, sees each gap and each point ticked and the words of the recording; the paper and its mark
scheme are printed without the Listening section (owner 23 Dec 2026: listening is done on the platform only). The fixture goes into the git-ignored demo folder and out again. Server on :8765 (npm run dev)."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from _nostory import nostory
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; PID = 'esl6-zz-p1'
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
PUB = os.path.join(ROOT, 'web/content/pc-papers.json'); pub = open(PUB, 'rb').read()
subprocess.run(['node', 'tools/import-paper.mjs', f'tests/fixtures/{PID}.paper.txt'], cwd=ROOT, check=True, capture_output=True); open(PUB, 'wb').write(pub)
SIGNUP = """(async()=>{ await Backend.signUp({email:'pce@example.com',password:'password123',name:'Eng Paper',birthYear:2014,grade:'Year 6',stage:6,country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); })()"""
SHOTS = os.environ.get('SHOTS')
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        pg = b.new_page(viewport={'width': 1280, 'height': 900}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        shot = lambda n: SHOTS and pg.screenshot(path=f'{SHOTS}/{n}.png', full_page=True)
        pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core'); nostory(pg)
        pg.evaluate(SIGNUP); pg.wait_for_timeout(1800); pg.evaluate("Core.enrol(26, '0')"); pg.wait_for_timeout(1000)
        pg.evaluate("location.hash='x';location.hash='pc-26'"); pg.wait_for_selector('#pcList', timeout=15000); card = pg.locator('.pcc', has_text='Paper 26')
        ok('Paper 26' in card.inner_text(), 'N1 the card names the paper: ' + ' '.join(card.inner_text().split())[:60])
        pg.evaluate(f"location.hash='x';location.hash='pcx-{PID}'"); pg.wait_for_selector('#startTest', timeout=15000)
        ok('play each recording twice' in pg.inner_text('.exintro') and pg.locator('.exsec').count() == 3, 'N2 the start card says how recordings work and lists the sections'); pg.click('#startTest'); pg.wait_for_selector('#pcSheet', timeout=15000); pg.wait_for_timeout(700)
        S = '#pcSheet '
        ok(pg.locator(S + '.lpic').count() == 3 and pg.locator(S + '.lpic figcaption').all_inner_texts() == ['A', 'B', 'C'] and pg.locator(S + '.lpic svg').count() >= 3, 'N3 three drawings with the letters A, B, C')
        ok(pg.locator(S + '.pctext h4').inner_text() == 'A new flat' and pg.locator(S + '.pctext p').count() == 2, 'N4 the reading text stands in a frame with its heading and two paragraphs')
        ok(pg.locator('.pcsecname').all_inner_texts() == ['Section A · Listening', 'Section B · Reading', 'Section D · Writing'], 'N4b the sections have their headings'); ok('tent by the lake' not in pg.content(), 'N5 the words of the recording are not in the page')
        pb = pg.locator(S + '.lstn-play'); info = lambda: pg.locator(S + '.lstn-deck small').inner_text()
        for n in (1, 2):
            pb.click(); pg.wait_for_timeout(1500); pb.click(); pg.wait_for_timeout(300)
        ok('twice' in info(), f'N6 two plays: “{info()}”'); pb.click(force=True); pg.wait_for_timeout(500)
        plays = pg.evaluate("() => { const k = Object.keys(localStorage).find(k => k.includes('esl6-zz-p1')); return Object.values(JSON.parse(localStorage.getItem(k)).plays); }"); ok(plays == [2], f'N7 a third play does not start ({plays})')
        pg.locator('#pcq1 .lpic').nth(0).click(); pg.locator('#pcq1 input.shortin').nth(1).click(); pg.locator('#pcq1 .lpic').nth(2).click(); pg.locator('#pcq1 input.shortin').nth(1).fill('B')
        ok(pg.locator('#pcq1 input.shortin').nth(0).input_value() == 'A', 'N7b a tap on a picture writes its letter into the first empty box')
        ok(pg.locator('#pcq2 .pcsay').count() == 1 and pg.locator('.pcsay').count() == 1, 'N7c the instruction of question 2 can be heard')
        g = pg.locator('#pcq2 input.gap'); ok(g.count() == 3, f'N8 three gaps ({g.count()})')
        for i, v in enumerate(['lived', 'then', 'are']): g.nth(i).fill(v)
        ta = pg.locator('#pcq3 textarea.para'); ta.fill("Hi Lucas,\nLet's meet at the station. We can play football in the park near my house.\nTom"); ok('15' in pg.locator('#pcq3 .pcount').inner_text(), 'N9 the word counter: ' + pg.locator('#pcq3 .pcount').inner_text())
        shot('room'); pg.click('#submitTest'); pg.click('.modal .btn.primary'); pg.wait_for_selector('#pcScore', timeout=15000); pg.wait_for_timeout(800)
        ok(pg.inner_text('#pcScore').startswith('7/10'), 'N10 the marks: letter 1, gaps 2, writing 4: ' + pg.inner_text('#pcScore'))
        tick = lambda sel: pg.evaluate("s => [...document.querySelectorAll(s)].map(x => x.className + ' ' + x.textContent.replace(/[✓✗]/g, '').trim())", sel)
        gaps = tick('#pcq2 .pcgaps > span'); ok(gaps == ['ok 1. lived', 'no 2. then', 'ok 3. are'], f'N11 every gap has its tick {gaps}')
        pts = tick('#pcq3 .pcpoints > li'); ok([x[:2] for x in pts] == ['ok', 'ok', 'no', 'ok', 'ok'], f'N12 every point of the writing has its tick {pts}')
        pg.locator('#pcq1 .lstn-show').click(); ok('tent by the lake' in pg.locator('#pcq1 .lstn-words').inner_text(), 'N13 the words of the recording are shown after handing in'); shot('result')
        areas = pg.locator('#pcAreas .wk span').all_inner_texts(); ok(areas == ['Listening', 'Reading', 'Writing'], f'N14 marks by area {areas}')
        for page, want in (('pcd', ['The Listening section (2 marks) is not on this paper', 'sections on this paper is 8', 'Section B · Reading']), ('pcms', ['Maximum mark: 8', 'One mark for each point', 'Let\'s meet at the station at ten'])):
            pg.evaluate(f"location.hash='{page}-{PID}'"); pg.wait_for_selector('.pcprint', timeout=15000); pg.wait_for_timeout(900); body = pg.inner_text('.pcprint').replace('\u2019', "'")
            ok(all(w in body for w in want), f'N15 {page}: ' + ', '.join(w for w in want if w not in body) if not all(w in body for w in want) else f'N15 {page}: everything is on the printed page'); shot(page)
            ok('Two short talks' not in body and 'tent by the lake' not in body and pg.locator('.pcprint .lpic').count() == 0, f'N16 {page}: nothing of the Listening section on paper')
            if page == 'pcd': ok( pg.locator('.pcprint .pclines i').count() >= 6 and pg.locator('.pcprint .pcgap').count() == 3, 'N16b the printed paper: lines to write on and three gaps')
        ok(not pg.locator('.pcprint .pcsay').count() or pg.evaluate("() => { const s = [...document.styleSheets].flatMap(x => { try { return [...x.cssRules] } catch (e) { return [] } }); return s.some(r => r.media && /print/.test(r.media.mediaText) && /noprint/.test(r.cssText)); }"), 'N16c the button to listen is not printed')
        pg.evaluate("(async()=>{ await Core.switchStage(26); location.hash='cert'; })()"); pg.wait_for_selector('#certEoy', timeout=15000); line = pg.inner_text('#certEoy')
        ok('best paper is 70%' in line and 'set' not in line, 'N16d the certificate counts whole papers, not sets: ' + line)
        ok(not errs, f'N17 no page errors {errs[:2]}'); b.close()
finally:
    for f in [f'web/content/demo/papers/{PID}.json', f'content/private/papers/out/{PID}.sql']:
        try: os.remove(os.path.join(ROOT, f))
        except FileNotFoundError: pass
    ix = os.path.join(ROOT, 'web/content/demo/papers/index.json'); json.dump([x for x in json.load(open(ix)) if x['id'] != PID], open(ix, 'w'))
print(f"\n{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed"); sys.exit(0 if LOG and all(l.startswith('PASS') for l in LOG) else 1)
