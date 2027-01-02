"""Progress Check: a paper written in the Atomic Paper Format is listed in Tests & exams, sat on one page laid out like the
Cambridge test (question numbers, parts, [marks]), handed in, marked, and shown back with the mark scheme. Server on :8765.
The paper is tests/fixtures/sci7-zz-p1.paper.txt, given to the page by the test: no real paper and no private file is needed."""
import json, os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from _nostory import nostory, at
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
def go(pg, h, sel): pg.evaluate(f"location.hash='x';location.hash='{h}'"); pg.wait_for_selector(sel, timeout=15000)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PID = 'sci7-zz-p1'; DOWN = []   # DOWN: the pictures of the paper do not come
PAPER = json.loads(subprocess.run(['node', '-e', "process.stdout.write(JSON.stringify(require('./shared/paper-core.js').parse(require('fs').readFileSync('tests/fixtures/" + PID + ".paper.txt', 'utf8'))))"], cwd=ROOT, check=True, capture_output=True, text=True).stdout)
CARD = {k: PAPER[k] for k in ('id', 'subject', 'level', 'stage', 'number', 'title', 'minutes', 'max')} | {'set_code': PAPER['set']}
def papers(pg):
    pg.route('**/content/demo/papers/index.json', lambda r: r.fulfill(json=[CARD, CARD | {'id': 'sci7-zz-p9', 'set_code': 'F', 'level': 'hard'}]))   # a second, hard paper for the filter: it needs the course
    pg.route(f'**/content/demo/papers/{PID}.json', lambda r: r.fulfill(json=PAPER))
    pg.route(f'**/media/papers/{PID}/*', lambda r: r.abort() if DOWN else r.fulfill(content_type='image/svg+xml', body='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 200"><rect x="90" y="30" width="120" height="150" fill="#8CC5A0"/></svg>'))
# what lies on the paper: the round button in any scroll position, an open tool that is not whole on the screen, a mark or an answer box that cannot be moved out from under it (TURN-COVER-01)
COVER = """() => { const q = s => document.querySelector(s), R = e => e.getBoundingClientRect(), D = document.documentElement, W = D.clientWidth, H = innerHeight, max = Math.max(0, D.scrollHeight - H), bad = [], beside = (a, b) => Math.min(a.right, b.right) - Math.max(a.left, b.left) < 1;
  const bar = R(q('#sub')).height + parseFloat(getComputedStyle(q('#sub')).top), parts = [...document.querySelectorAll('#pcSheet :is(.pcmk,input,textarea)')].filter(x => x.checkVisibility()).map(R), T = ['#pcCalc', '#pcDrawer'].map(q).find(x => x && x.checkVisibility()), some = (lo, hi) => Math.max(0, lo) <= Math.min(max, hi) + 1;
  if (!parts.length) bad.push('no question'); if (D.scrollWidth > W + 1) bad.push('the page is wider than the screen'); if (bar > 80) bad.push(`the bar is ${bar} px high`);
  if (getComputedStyle(q('#pcDock')).position === 'fixed' && !parts.every(r => beside(r, R(q('#pcTools'))))) bad.push('the round button passes over marks and boxes');
  if (T) { const t = R(T); if (t.left < 0 || t.top < 0 || t.right > W || t.bottom > H) bad.push(`${T.id} is not whole on the screen: ${[t.left, t.top, t.right, t.bottom].map(Math.round)}`); if (H < 500 && !beside(R(q('#pcSheet')), t)) bad.push(T.id + ' lies on the question');
    if (W < 700) { const n = parts.filter(r => { const a = r.top + scrollY, b = r.bottom + scrollY; return !beside(r, t) && !some(b - t.top, a - bar) && !some(b - H, a - t.bottom); }).length; if (n) bad.push(`${n} marks or boxes stay under ${T.id}`); } }
  return bad; }"""
OUT = "() => [...document.querySelectorAll('.pcmenu .pcdbtn')].filter(x => { const r = x.getBoundingClientRect(), e = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return !e || !x.contains(e); }).map(x => x.id + ' cannot be reached')"
def turn(pg, w, h): pg.set_viewport_size({'width': w, 'height': h}); pg.wait_for_timeout(300)
def tool(pg, t): pg.evaluate("t => { document.querySelector('#pcTools').click(); document.querySelector('#' + t).click(); }", t); pg.wait_for_timeout(150)
def shut(pg): pg.evaluate("() => { const c = document.querySelector('#calcClose'), d = document.querySelector('#pcDrawer'); if (c) c.click(); d.hidden = true; }")
def covered(pg, w, h, tools):
    bad = pg.evaluate(COVER); pg.evaluate("document.querySelector('#pcTools').click()"); pg.wait_for_timeout(300); bad += pg.evaluate(OUT); pg.evaluate("document.querySelector('#pcTools').click()")
    for t in tools: tool(pg, t); bad += pg.evaluate(COVER); shut(pg)
    return [f'{w}x{h}: {x}' for x in bad]
SIGNUP = """(async()=>{ await Backend.signUp({email:'pc1@example.com',password:'password123',name:'Pc Kid',birthYear:2013,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); })()"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for size in [(1280, 900), (390, 844)]:
        pg = b.new_context(viewport={'width': size[0], 'height': size[1]}).new_page(); errs = []; tag = 'desktop' if size[0] > 500 else 'phone'
        pg.on('pageerror', lambda e: errs.append(str(e)))
        papers(pg); pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core'); nostory(pg)
        pg.evaluate("() => { const f = Backend.paper; Backend.paper = async (a, o) => { const x = await f.call(Backend, a, o); if (a === 'get') x.paper.calculator = true; return x; }; }")   # so that one paper has every tool
        pg.evaluate(SIGNUP); pg.wait_for_timeout(2000); pg.evaluate("Core.enrol(7, '0')"); pg.wait_for_timeout(1200)
        go(pg, 'tests', '#pcCard'); ok(True, f'[{tag}] P1 Tests & exams shows the Progress Check card')
        go(pg, 'pc', '#pcList'); card = pg.locator('#pcList .pcc').first; txt = card.inner_text()
        head = pg.inner_text('#pcHead'); txt += ' | ' + pg.inner_text('.pcset >> nth=0') + ' | ' + pg.inner_text('.pctoolbar'); ok(all(x in txt for x in ('Paper 1', 'Start test', 'Set A', 'Normal')) and all(x in head for x in ('Science', 'Stage 7', '45 minutes', '20 marks')) and pg.inner_text('#main').count('45 minutes') == 1, f'[{tag}] P2 The paper is listed in its set with its level; time and marks, the same for all, stand once, in the head of the page ({txt[:150]!r})')
        pg.click('.pctabs[aria-label="Paper level"] button:has-text("Hard")'); ok(not card.is_visible() and pg.locator('#pcList .pcc:visible').count() == 1, f'[{tag}] P2b The filter Hard leaves only the hard papers'); pg.click('.pctabs[aria-label="Paper level"] button:has-text("All papers")')
        ok('Mark scheme' not in card.inner_text() and card.locator(f'[href="#pcms-{PID}"]').count() == 0 and card.locator(f'[href="#pcd-{PID}"]').count() == 1, f'[{tag}] DL1 Each paper has its PDF; the mark scheme is not offered before the first hand-in')
        go(pg, f'pcms-{PID}', '#pcPrintNo'); ok('not open yet' in pg.inner_text('#pcPrintNo'), f'[{tag}] DL2 The mark scheme (with the keys) is not served before the paper has been sat')
        DOWN.append(1); go(pg, f'pcd-{PID}', '.pcprint'); pic = "document.querySelector('.pcprint .pcfig img')"; pg.evaluate(pic + ".scrollIntoView()"); pg.wait_for_function(f"{pic}.complete && !{pic}.naturalWidth"); DOWN.clear()
        try: pg.wait_for_function(f"{pic}.naturalWidth > 0", timeout=9000); back = True
        except Exception: back = False
        ok(back, f'[{tag}] DL2b A picture of a paper that did not come on a weak connection comes by itself when the connection is back (FIG-RETRY-03)')
        ok(pg.locator('.pcprint .pcfront .pcfname').count() == 1 and pg.locator('.pcprint .pctotal').count() == 6 and pg.locator('.pcprint .pcmk').count() == 12 and pg.locator('.pcprint input, .pcprint textarea').count() == 0 and '[Total: ' in pg.inner_text('.pcprint'), f'[{tag}] DL3 The paper downloads as an exam paper: front page, answer lines, marks and [Total] per question')
        go(pg, 'pc', '#pcList')
        pg.click(f'[data-pc="{PID}"]'); pg.wait_for_selector('#startTest'); pg.click('#startTest'); pg.wait_for_selector('#pcSheet', timeout=15000); pg.wait_for_timeout(500)
        ok(pg.locator('.pcq').count() == 6 and pg.locator('.pcpart').count() == 12, f'[{tag}] P3 One sheet: 6 questions, 12 parts')
        ok(pg.inner_text(f'#pcp-{PID}-q1a .pcmk') == '[3]' and pg.inner_text('#pcq1 .pcqn') == '1' and '(a)' in pg.inner_text(f'#pcp-{PID}-q1a'), f'[{tag}] P4 Question number, part letter and [marks] as on the printed paper')
        ok(pg.locator('#pcq4 table.pctable tr').count() == 5 and pg.locator('#pcq1 .pcfig img').count() == 1, f'[{tag}] P5 Tables and diagrams in the lead-in')
        ok((pg.locator('nav.fqs .fq').count(), pg.locator('.pcq:visible').count()) == ((6, 1) if tag == 'phone' else (0, 6)), f'[{tag}] P5a A laptop shows the whole paper, a phone one question at a time under its numbers')
        ok(pg.locator('#pcSheet select, #pcSheet .opt, #pcSheet button.chip').count() == 0, f'[{tag}] P5b Every answer is written: no drop-downs, no A/B/C/D choices')
        ok(pg.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), f'[{tag}] P6 No sideways scrolling')
        # answer: 1b right (the first word of the key), 2a, 3a, 3b with a slip in "gravity", 6b a short answer with two of its four points
        at(pg, f'#pcp-{PID}-q1b input').fill('flower')
        at(pg, f'#pcp-{PID}-q2a input').fill('spider'); at(pg, f'#pcp-{PID}-q3a input').fill('friction'); at(pg, f'#pcp-{PID}-q3b input').fill('gravty')
        at(pg, f'#pcp-{PID}-q6b textarea').fill('neutralisation, the acid is cancelled'); pg.wait_for_timeout(400)
        ok('5 of 12' in pg.inner_text('.exprog'), f'[{tag}] P7 Progress counts answered parts')
        # exam tools: Periodic Table, words to learn, questions saved for later
        pg.click('#pcTools'); pg.click('#pcPeriodic'); pg.wait_for_selector('#pcDrawer .ptgrid'); pg.click('#pcDrawer .ptel[data-z="11"]'); ok(pg.locator('#pcDrawer .ptgrid .ptel[data-z]').count() == 118 and all(x in pg.inner_text('#pcDrawer .ptinfo') for x in ('Sodium', 'atomic number 11', 'Group 1')), f'[{tag}] T1 The Periodic Table opens beside the paper (118 elements); a tap shows the details of one')
        pg.click('#pcDrawer .pcdhead button'); pg.click('#pcTools'); pg.click('#pcWords'); pg.fill('#pcWordIn', 'dissolves'); pg.press('#pcWordIn', 'Enter'); pg.wait_for_timeout(200)
        at(pg, '#pcq5'); pg.evaluate("""(()=>{ const p=document.querySelector('#pcq5 .pclead p'); const t=p.firstChild; const i=t.textContent.indexOf('mixture'); const r=document.createRange(); r.setStart(t,i); r.setEnd(t,i+7); const s=getSelection(); s.removeAllRanges(); s.addRange(r); p.dispatchEvent(new MouseEvent('mouseup',{bubbles:true})); })()""")
        pg.wait_for_selector('#pcPick:not([hidden])')
        if tag == 'phone':
            gaps = []
            for w, h in ((844, 390), (390, 844)): turn(pg, w, h); gaps.append(pg.evaluate("() => { const a = document.querySelector('#pcPick').getBoundingClientRect(), s = getSelection().getRangeAt(0).getBoundingClientRect(); return [Math.round(a.top - s.bottom), document.documentElement.scrollWidth <= innerWidth + 1]; }"))
            ok(gaps == [[6, True], [6, True]], f'[{tag}] D6a The phone is turned with a word selected: "Save word" stays under it {gaps}')
        pg.click('#pcPick'); pg.wait_for_timeout(200)
        ok(pg.text_content('#pcWords em') == '2', f'[{tag}] T2 Words are saved by typing and by selecting them in the paper')
        at(pg, '[data-save="sci7-zz-p1-q2b"]').click(); pg.wait_for_timeout(200)
        ok(pg.text_content('#pcSavedN') == '1' and 'Saved for later' in pg.inner_text('[data-save="sci7-zz-p1-q2b"]'), f'[{tag}] T3 A question can be saved for later')
        pg.click('#pcDrawer .pcdhead button')
        # the dock stays on screen wherever the learner is in the paper
        pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pg.wait_for_timeout(300)
        box = pg.locator('#pcDock').bounding_box(); ok(box and box['y'] >= 0 and box['y'] + box['height'] <= size[1] + 1 and (tag != 'phone' or pg.locator('#sub #pcDock').count() == 1), f'[{tag}] D1 The tools dock is on screen at the end of the paper; on a phone it stands in the bar of the clock, not on a question')
        c = pg.locator('#examClock').bounding_box(); ok(c and c['y'] >= 0 and c['y'] + c['height'] <= 130, f'[{tag}] D1b The clock is on screen at the end of the paper (EXAM-CLOCK-01)')
        pg.click('#pcTools'); pg.click('#pcPeriodic'); pg.wait_for_selector('#pcDrawer .ptgrid'); pg.locator('#pcDrawer .ptel[data-z="92"]').click(); pg.wait_for_timeout(200); i, d = (pg.locator(x).bounding_box() for x in ('#pcDrawer .ptinfo', '#pcDrawer'))
        ok('Uranium' in pg.inner_text('#pcDrawer .ptinfo') and i['y'] >= d['y'], f'[{tag}] D1c The words about an element of the last row are in sight'); pg.click('#pcDrawer .pcdhead button')
        pg.click('#pcTools'); pg.click('#pcNav'); pg.wait_for_selector('#pcDrawer .pcnav'); ok(pg.locator('#pcDrawer .pcnav button.ans').count() == 5 and pg.locator('#pcDrawer .pcnav button.saved').count() == 1, f'[{tag}] D2 Questions panel: answered and saved parts are marked')
        pg.locator('#pcDrawer .pcnavq').nth(1).locator('button').first.click(); pg.wait_for_timeout(1500)
        ok(pg.evaluate("(()=>{const r=document.getElementById('pcp-sci7-zz-p1-q2a').getBoundingClientRect();return r.top>=0&&r.top<innerHeight})()"), f'[{tag}] D3 A question button jumps to that part')
        if not pg.is_hidden('#pcDrawer'): pg.click('#pcDrawer .pcdhead button')
        pg.click('#pcTools'); pg.click('#pcNotes'); pg.fill('#pcNotesPad', '3 x 10 = 30'); pg.click('#pcDrawer .pcdhead button'); pg.click('#pcTools'); pg.click('#pcNotes'); ok(pg.input_value('#pcNotesPad') == '3 x 10 = 30', f'[{tag}] D4 Rough notes are kept during the paper'); pg.click('#pcDrawer .pcdhead button')
        pg.click('#pcTools'); pg.click('#pcBig'); ok(pg.evaluate("document.getElementById('pcSheet').classList.contains('pcbig')"), f'[{tag}] D5 Bigger text'); pg.click('#pcTools'); pg.click('#pcBig')
        # the screen is turned while the paper is being done, with every tool open and shut (TURN-COVER-01)
        at(pg, f'#pcp-{PID}-q3b input').click(); vals = "[...document.querySelectorAll('#pcSheet :is(input,textarea)')].map(x => x.value).join('|')"; left = lambda: (lambda m: int(m[1]) * 60 + int(m[2]))(re.search(r'(\d+):(\d\d)', pg.inner_text('#examClock'))); v0, c0, t0, bad = pg.evaluate(vals), left(), time.time(), []
        for w, h in ((844, 390), (390, 844)) if tag == 'phone' else ((820, 1180), (1280, 900)): turn(pg, w, h); ok(pg.evaluate(f"document.activeElement === document.querySelector('#pcp-{PID}-q3b input')"), f'[{tag}] D6b Turned to {w}x{h}: the caret is still in its box')
        for w, h in ((844, 390), (667, 331), (390, 844)) if tag == 'phone' else ((820, 1180), (1024, 768), (1280, 900)): turn(pg, w, h); bad += covered(pg, w, h, ('pcCalcBtn', 'pcPeriodic', 'pcNotes', 'pcNav') if tag == 'phone' else ('pcCalcBtn',))
        ok(not bad, f'[{tag}] D6 However the screen is turned, the tools, the bar and an open tool cover no mark and no answer box {bad[:4]}')
        tool(pg, 'pcCalcBtn'); pg.click('#pcCalc .ck[data-k="7"]'); r = pg.locator('#pcCalc .calchead').bounding_box(); pg.mouse.move(r['x'] + 40, r['y'] + 12); pg.mouse.down(); pg.mouse.move(r['x'] + 20, pg.viewport_size['height'] - 60, steps=4); pg.mouse.up()
        turn(pg, *((844, 390) if tag == 'phone' else (1180, 700))); r = pg.locator('#pcCalc .calchead').bounding_box(); z = pg.viewport_size; ok(r['x'] >= 0 and r['y'] >= 0 and r['x'] + r['width'] <= z['width'] and r['y'] + r['height'] <= z['height'] and pg.inner_text('#pcCalc .calcexpr') == '7', f'[{tag}] D6c A calculator that was dragged to the lower edge is still in reach after a turn, with its working {r}'); shut(pg); pg.evaluate('AtomicApp.UI.calc = null'); turn(pg, *size)
        ok(pg.evaluate(vals) == v0 and abs((c0 - left()) - (time.time() - t0)) < 2 and pg.locator('.leavewarn').count() == 0, f'[{tag}] D6d After all these turns the answers are the same, the clock went on without a jump ({c0 - left()} s in {time.time() - t0:.0f} s) and nobody "left the exam room"')
        pg.click('#submitTest'); pg.click('.modal .btn.primary'); pg.wait_for_selector('#pcScore', timeout=15000)
        ok('Question 2(b)' in pg.inner_text('#pcNotes') and 'dissolves' in pg.inner_text('#pcNotes') and 'mixture' in pg.inner_text('#pcNotes'), f'[{tag}] T4 After the paper: saved questions and words are listed')
        ok(pg.inner_text('#pcScore').startswith('6/20'), f'[{tag}] P8 Marked on hand-in: 6/20 ({pg.inner_text("#pcScore")})')
        ok('flower' in pg.inner_text(f'#pcp-{PID}-q1b') and '1/1' in pg.inner_text(f'#pcp-{PID}-q1b .pcgot'), f'[{tag}] P9 Each part shows the answer, the marks and the mark scheme')
        ok('neutralisation' in pg.inner_text(f'#pcp-{PID}-q6b .pcms').lower(), f'[{tag}] P10 The mark scheme shows the marking points')
        ok(pg.locator('nav.fqs .fq').count() == 6 and pg.locator('.pcq:visible').count() == 1 and pg.locator('#pcq1').is_visible(), f'[{tag}] P10b The marked paper shows one question at a time and opens at the first one that lost marks')
        ok('null' not in pg.inner_text('#pcSheet') + pg.inner_text('#pcResult'), f'[{tag}] P11 No stray "null" text')
        go(pg, 'pc', '#pcList'); ok('6/20' in pg.inner_text('#pcList'), f'[{tag}] P12 The list shows the score')
        ok(pg.locator('#pcHistory .pchrow:not(.h)').count() == 1, f'[{tag}] H1 History lists the paper handed in')
        # leave the paper: the next sitting starts from the beginning
        at(pg, f'#pcList [data-pc="{PID}"]').click(); pg.wait_for_selector('#startTest'); pg.click('#startTest'); pg.wait_for_selector('#pcSheet', timeout=15000)
        at(pg, f'#pcp-{PID}-q2a input').fill('spider'); pg.wait_for_timeout(300); pg.click('#pcQuit'); pg.click('.modal .btn.danger'); pg.wait_for_selector('#pcList', timeout=15000)
        ok(pg.evaluate('location.hash') == '#pc-7', f'[{tag}] Q4 Leaving goes back to the paper\'s own stage list ({pg.evaluate("location.hash")})')
        ok(not pg.evaluate("document.body.classList.contains('exam-mode')") and 'Sit again' in pg.inner_text('#pcList'), f'[{tag}] Q1 Leave the paper goes back to the list and the site opens again')
        pg.click(f'[data-pc="{PID}"]'); pg.wait_for_selector('#startTest'); ok(pg.query_selector('#draftNote') is None, f'[{tag}] Q2 After leaving, the paper starts again (not "already running")')
        if tag == 'phone': pg.set_viewport_size({'width': 844, 'height': 390})   # opened with the phone on its side
        pg.click('#startTest'); pg.wait_for_selector('#pcSheet', timeout=15000); ok(pg.input_value(f'#pcp-{PID}-q2a input') == '' and '45:' in pg.inner_text('#examClock'), f'[{tag}] Q3 Answers are cleared and the full time is back')
        if tag == 'phone':
            one = [pg.locator('.pcq:visible').count()]; bad = covered(pg, 844, 390, ('pcCalcBtn', 'pcPeriodic')); turn(pg, *size); one.append(pg.locator('.pcq:visible').count()); bad += covered(pg, *size, ('pcCalcBtn', 'pcPeriodic'))
            ok(one == [1, 1] and not bad, f'[{tag}] D7 A paper opened with the phone on its side: one question at a time, and nothing covers it, also when the phone is held upright then {one} {bad[:4]}')
        at(pg, f'#pcp-{PID}-q3a input').fill('friction'); pg.click('#submitTest'); pg.click('.modal .btn.primary'); pg.wait_for_selector('#pcScore', timeout=15000)
        pg.wait_for_selector('details.fold #pcBoard', state='attached'); OPEN = "document.querySelectorAll('details.fold').forEach(d => { d.open = true; })"; pg.evaluate(OPEN)   # on a phone they wait closed
        ok(pg.locator('#pcHistory .pchrow:not(.h)').count() == 2 and 'attempt 2' in pg.inner_text('#pcHistory'), f'[{tag}] H2 Results show every attempt at the paper')
        pg.wait_for_function("/five learners/.test((document.querySelector('#pcBoard') || {}).innerText || '')", timeout=15000); ok(not pg.locator('#pcBoard .pcbrow, #pcBoard .pcbstat').count(), f'[{tag}] B0 One learner is not compared with nobody: the table opens with the fifth')
        pg.evaluate("() => { const f = Backend.paper; Backend.paper = async (a, o) => { const x = await f.call(Backend, a, o); if (a === 'board') { x.board.n = 5; for (let r = 2; r < 6; r++) x.board.top.push({ rank: r, score: 1, duration: 900 }); } return x; }; }")   # four more, all below
        pg.evaluate(f"location.hash='x';location.hash='pcr-{PID}'"); pg.wait_for_selector('#pcBoard .pcbrow.me', state='attached', timeout=15000); pg.evaluate(OPEN); bt = pg.inner_text('#pcBoard')
        ok(pg.locator('#pcBoard .pcbstat').count() == 4 and '/20' in pg.inner_text('#pcBoard .pcbstat.you') and 'average of 5 learners' in bt and '#1' in bt, f'[{tag}] B1 How you compare: your best, the average and the rank ({bt[:120]!r})')
        ok(pg.locator('#pcBoard .pcbrow:not(.h)').count() == 5 and pg.locator('#pcBoard .pcbrow.me').count() == 1 and 'You' in pg.inner_text('#pcBoard .pcbrow.me'), f'[{tag}] B2 The leaderboard counts each learner once (best attempt) and marks your row')
        pg.click(f'#pcHistory a[href="#pcr-{PID}~1"]'); pg.wait_for_function("document.querySelector('#pcScore') && document.querySelector('#pcScore').textContent.startsWith('6/20')", timeout=15000); ok(True, f'[{tag}] H3 An older attempt opens with its own marks')
        go(pg, f'pcms-{PID}', '.pcmstab'); ok(pg.locator('.pcmstab tbody tr').count() == 12 and 'flower' in pg.inner_text('.pcmstab'), f'[{tag}] DL4 After hand-in the mark scheme downloads as a separate document with every part')
        ok(not errs, f'[{tag}] P13 No page errors {errs[:2]}')
        if tag == 'desktop': pg.goto(BASE + f'#pcr-{PID}'); pg.wait_for_selector('#pcSheet', timeout=15000); pg.screenshot(path='/tmp/pc-result.png', full_page=False)
        if tag == 'desktop':   # two tabs in front of one paper: the answers that the other tab has written go on, not the older copy (TAB-OLD-02)
            go(pg, f'pcx-{PID}', '#startTest'); t2 = pg.context.new_page(); papers(t2); t2.add_init_script("sessionStorage.setItem('camday.device', '%s')" % pg.evaluate("sessionStorage.getItem('camday.device')")); t2.goto(BASE + f'#pcx-{PID}'); t2.wait_for_selector('#startTest', timeout=20000); t2.click('#startTest'); t2.wait_for_selector('#pcSheet', timeout=15000)
            t2.fill(f'#pcp-{PID}-q2a input', '7'); t2.wait_for_timeout(900); t2.close(); pg.bring_to_front(); pg.click('#startTest'); pg.wait_for_selector('#pcSheet', timeout=15000); got = pg.input_value(f'#pcp-{PID}-q2a input'); ok(got == '7', f'[{tag}] TT1 A paper answered in another tab goes on with those answers ({got!r})')
        pg.close()
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); sys.exit(1 if fails else 0)
