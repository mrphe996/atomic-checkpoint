"""Progress Check: a paper written in the Atomic Paper Format is listed in Tests & exams, sat on one page laid out like the
Cambridge test (question numbers, parts, [marks]), handed in, marked, and shown back with the mark scheme. Server on :8765."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from _nostory import nostory
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
def go(pg, h, sel): pg.evaluate(f"location.hash='x';location.hash='{h}'"); pg.wait_for_selector(sel, timeout=15000)
SIGNUP = """(async()=>{ await Backend.signUp({email:'pc1@example.com',password:'password123',name:'Pc Kid',birthYear:2013,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); })()"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for size in [(1280, 900), (390, 844)]:
        pg = b.new_page(viewport={'width': size[0], 'height': size[1]}); errs = []; tag = 'desktop' if size[0] > 500 else 'phone'
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core'); nostory(pg)
        pg.evaluate(SIGNUP); pg.wait_for_timeout(2000); pg.evaluate("Core.enrol(7, '0')"); pg.wait_for_timeout(1200)
        go(pg, 'tests', '#pcCard'); ok(True, f'[{tag}] P1 Tests & exams shows the Progress Check card')
        go(pg, 'pc', '#pcList'); ok('Science · Stage 7 · Set A · Paper 1' in pg.inner_text('#pcList') and 'Science · Set A' in pg.inner_text('#pcList .pcset h2'), f'[{tag}] P2 The paper is listed under its set (Set A) with its marks')
        pg.click('[data-pc="sci7-p1"]'); pg.wait_for_selector('#startTest'); pg.click('#startTest'); pg.wait_for_selector('#pcSheet', timeout=15000); pg.wait_for_timeout(500)
        ok(pg.locator('.pcq').count() == 10 and pg.locator('.pcpart').count() == 32, f'[{tag}] P3 One sheet: 10 questions, 32 parts')
        ok(pg.inner_text('#pcp-sci7-p1-q1a .pcmk') == '[3]' and pg.inner_text('#pcq1 .pcqn') == '1' and '(a)' in pg.inner_text('#pcp-sci7-p1-q1a'), f'[{tag}] P4 Question number, part letter and [marks] as on the printed paper')
        ok(pg.locator('#pcq6 table.pctable tr').count() == 5 and pg.locator('#pcq1 .pcfig img').count() == 1, f'[{tag}] P5 Tables and diagrams in the lead-in')
        ok(pg.locator('#pcSheet select, #pcSheet .opt, #pcSheet button.chip').count() == 0, f'[{tag}] P5b Every answer is written: no drop-downs, no A/B/C/D choices')
        ok(pg.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), f'[{tag}] P6 No sideways scrolling')
        # answer: 1b right (cell membrane, first option), 2a spider, 3b friction, 9c a slip in "gravity", 6d a short two-point answer
        pg.fill('#pcp-sci7-p1-q1b input', 'cell membrane')
        pg.fill('#pcp-sci7-p1-q2a input', 'spider'); pg.fill('#pcp-sci7-p1-q3b input', 'friction'); pg.fill('#pcp-sci7-p1-q9c input', 'gravty')
        pg.fill('#pcp-sci7-p1-q6d textarea', 'neutralisation, the acid is cancelled'); pg.wait_for_timeout(400)
        ok('5 of 32' in pg.inner_text('.exprog'), f'[{tag}] P7 Progress counts answered parts')
        # exam tools: Periodic Table, words to learn, questions saved for later
        pg.click('#pcTools'); pg.click('#pcPeriodic'); pg.wait_for_selector('#pcDrawer .ptgrid'); ok(pg.locator('#pcDrawer .ptgrid .ptel').count() == 54 and 'Sodium' in pg.inner_text('#pcDrawer'), f'[{tag}] T1 The Periodic Table opens beside the paper (54 elements)')
        pg.click('#pcDrawer .pcdhead button'); pg.click('#pcTools'); pg.click('#pcWords'); pg.fill('#pcWordIn', 'dissolves'); pg.press('#pcWordIn', 'Enter'); pg.wait_for_timeout(200)
        pg.evaluate("""(()=>{ const p=document.querySelector('#pcq7 .pclead p'); const t=p.firstChild; const i=t.textContent.indexOf('mixture'); const r=document.createRange(); r.setStart(t,i); r.setEnd(t,i+7); const s=getSelection(); s.removeAllRanges(); s.addRange(r); p.dispatchEvent(new MouseEvent('mouseup',{bubbles:true})); })()""")
        pg.wait_for_selector('#pcPick:not([hidden])'); pg.click('#pcPick'); pg.wait_for_timeout(200)
        ok(pg.text_content('#pcWords em') == '2', f'[{tag}] T2 Words are saved by typing and by selecting them in the paper')
        pg.click('[data-save="sci7-p1-q1c"]'); pg.wait_for_timeout(200)
        ok(pg.text_content('#pcSavedN') == '1' and 'Saved for later' in pg.inner_text('[data-save="sci7-p1-q1c"]'), f'[{tag}] T3 A question can be saved for later')
        pg.click('#pcDrawer .pcdhead button')
        # the dock stays on screen wherever the learner is in the paper
        pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pg.wait_for_timeout(300)
        box = pg.locator('#pcDock').bounding_box(); ok(box and box['y'] >= 0 and box['y'] + box['height'] <= size[1] + 1, f'[{tag}] D1 The tools dock is on screen at the end of the paper')
        pg.click('#pcTools'); pg.click('#pcNav'); pg.wait_for_selector('#pcDrawer .pcnav'); ok(pg.locator('#pcDrawer .pcnav button.ans').count() == 5 and pg.locator('#pcDrawer .pcnav button.saved').count() == 1, f'[{tag}] D2 Questions panel: answered and saved parts are marked')
        pg.locator('#pcDrawer .pcnavq').nth(1).locator('button').first.click(); pg.wait_for_timeout(1500)
        ok(pg.evaluate("(()=>{const r=document.getElementById('pcp-sci7-p1-q2a').getBoundingClientRect();return r.top>=0&&r.top<innerHeight})()"), f'[{tag}] D3 A question button jumps to that part')
        if not pg.is_hidden('#pcDrawer'): pg.click('#pcDrawer .pcdhead button')
        pg.click('#pcTools'); pg.click('#pcNotes'); pg.fill('#pcNotesPad', '3 x 10 = 30'); pg.click('#pcDrawer .pcdhead button'); pg.click('#pcTools'); pg.click('#pcNotes'); ok(pg.input_value('#pcNotesPad') == '3 x 10 = 30', f'[{tag}] D4 Rough notes are kept during the paper'); pg.click('#pcDrawer .pcdhead button')
        pg.click('#pcTools'); pg.click('#pcBig'); ok(pg.evaluate("document.getElementById('pcSheet').classList.contains('pcbig')"), f'[{tag}] D5 Bigger text'); pg.click('#pcTools'); pg.click('#pcBig')
        pg.click('#submitTest'); pg.click('.modal .btn.primary'); pg.wait_for_selector('#pcScore', timeout=15000)
        ok('Question 1(c)' in pg.inner_text('#pcNotes') and 'dissolves' in pg.inner_text('#pcNotes') and 'mixture' in pg.inner_text('#pcNotes'), f'[{tag}] T4 After the paper: saved questions and words are listed')
        ok(pg.inner_text('#pcScore').startswith('6/50'), f'[{tag}] P8 Marked on hand-in: 6/50 ({pg.inner_text("#pcScore")})')
        ok('cell membrane' in pg.inner_text('#pcp-sci7-p1-q1b') and '1/1' in pg.inner_text('#pcp-sci7-p1-q1b .pcgot'), f'[{tag}] P9 Each part shows the answer, the marks and the mark scheme')
        ok('neutralisation' in pg.inner_text('#pcp-sci7-p1-q6d .pcms').lower(), f'[{tag}] P10 The mark scheme shows the marking points')
        ok('null' not in pg.inner_text('#pcSheet') + pg.inner_text('#pcResult'), f'[{tag}] P11 No stray "null" text')
        go(pg, 'pc', '#pcList'); ok('6/50' in pg.inner_text('#pcList'), f'[{tag}] P12 The list shows the score')
        ok(pg.locator('#pcHistory .pchrow:not(.h)').count() == 1, f'[{tag}] H1 History lists the paper handed in')
        # leave the paper: the next sitting starts from the beginning
        pg.click('[data-pc="sci7-p1"]'); pg.wait_for_selector('#startTest'); pg.click('#startTest'); pg.wait_for_selector('#pcSheet', timeout=15000)
        pg.fill('#pcp-sci7-p1-q2a input', 'spider'); pg.wait_for_timeout(300); pg.click('#pcQuit'); pg.click('.modal .btn.danger'); pg.wait_for_selector('#pcList', timeout=15000)
        ok(pg.evaluate('location.hash') == '#pc-7', f'[{tag}] Q4 Leaving goes back to the paper\'s own stage list ({pg.evaluate("location.hash")})')
        ok(not pg.evaluate("document.body.classList.contains('exam-mode')") and 'Sit again' in pg.inner_text('#pcList'), f'[{tag}] Q1 Leave the paper goes back to the list and the site opens again')
        pg.click('[data-pc="sci7-p1"]'); pg.wait_for_selector('#startTest'); ok(pg.query_selector('#draftNote') is None, f'[{tag}] Q2 After leaving, the paper starts again (not "already running")')
        pg.click('#startTest'); pg.wait_for_selector('#pcSheet', timeout=15000); ok(pg.input_value('#pcp-sci7-p1-q2a input') == '' and '45:' in pg.inner_text('#examClock'), f'[{tag}] Q3 Answers are cleared and the full time is back')
        pg.fill('#pcp-sci7-p1-q3b input', 'friction'); pg.click('#submitTest'); pg.click('.modal .btn.primary'); pg.wait_for_selector('#pcScore', timeout=15000)
        ok(pg.locator('#pcHistory .pchrow:not(.h)').count() == 2 and 'attempt 2' in pg.inner_text('#pcHistory'), f'[{tag}] H2 Results show every attempt at the paper')
        pg.wait_for_selector('#pcBoard .pcbrow.me'); bt = pg.inner_text('#pcBoard')
        ok(pg.locator('#pcBoard .pcbstat').count() == 4 and '/50' in pg.inner_text('#pcBoard .pcbstat.you') and 'average of 1 learner' in bt and '#1' in bt, f'[{tag}] B1 How you compare: your best, the average and the rank ({bt[:120]!r})')
        ok(pg.locator('#pcBoard .pcbrow:not(.h)').count() == 1 and 'You' in pg.inner_text('#pcBoard .pcbrow.me'), f'[{tag}] B2 The leaderboard counts each learner once (best attempt) and marks your row')
        pg.click('#pcHistory a[href="#pcr-sci7-p1~1"]'); pg.wait_for_function("document.querySelector('#pcScore') && document.querySelector('#pcScore').textContent.startsWith('6/50')", timeout=15000); ok(True, f'[{tag}] H3 An older attempt opens with its own marks')
        ok(not errs, f'[{tag}] P13 No page errors {errs[:2]}')
        if tag == 'desktop': pg.goto(BASE + '#pcr-sci7-p1'); pg.wait_for_selector('#pcSheet', timeout=15000); pg.screenshot(path='/tmp/pc-result.png', full_page=False)
        pg.close()
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); sys.exit(1 if fails else 0)
