"""Past papers (preview build): staff upload a PDF, the questions are read from it, a paper is written on, handed in and marked.
Uses a small generated PDF, so no real exam paper is needed. Run with the range server on :8765."""
import os, tempfile
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])

def pdf(pages):   # a minimal PDF: one line of Helvetica text per entry, one page per list
    objs = ['<< /Type /Catalog /Pages 2 0 R >>', None, '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>']; kids = []
    for lines in pages:
        body = 'BT /F1 14 Tf ' + ' '.join(f'72 {760 - 24 * i} Td ({t}) Tj 0 0 Td' if i == 0 else f'0 -24 Td ({t}) Tj' for i, t in enumerate(lines)) + ' ET'
        objs.append(f'<< /Length {len(body)} >>\nstream\n{body}\nendstream'); c = len(objs)
        objs.append(f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 3 0 R >> >> /Contents {c} 0 R >>'); kids.append(len(objs))
    objs[1] = f'<< /Type /Pages /Kids [{" ".join(f"{k} 0 R" for k in kids)}] /Count {len(kids)} >>'
    out = b'%PDF-1.4\n'; offs = []
    for i, o in enumerate(objs, 1): offs.append(len(out)); out += f'{i} 0 obj\n{o}\nendobj\n'.encode()
    x = len(out); out += f'xref\n0 {len(objs) + 1}\n0000000000 65535 f \n'.encode() + b''.join(f'{o:010d} 00000 n \n'.encode() for o in offs)
    return out + f'trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{x}\n%%EOF'.encode()

d = tempfile.mkdtemp(); qp, ms = os.path.join(d, 'qp.pdf'), os.path.join(d, 'ms.pdf')
open(qp, 'wb').write(pdf([['Test paper'], ['1 Work out 2 + 3', '(Total for Question 1 is 2 marks)'], ['2 Solve x + 1 = 4', '(Total for Question 2 is 3 marks)']]))
open(ms, 'wb').write(pdf([['General marking guidance'], ['1 answer 5 B2', 'Total 2 marks'], ['2 answer 3 M1 A2', 'Total 3 marks']]))

import re, sys
if "PAPERS_ON = false" in open(os.path.join(os.path.dirname(__file__), "../web/app.js")).read(): print("skipped: past papers are paused (PAPERS_ON = false in web/app.js)"); sys.exit(0)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1360, 'height': 1000}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_timeout(700)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'t@example.com',password:'password123',name:'Tess Teacher',birthYear:2011,grade:'Year 9',country:'VN',schoolOther:'Camday'}); Backend.demo.setRole('admin'); await Core.boot(Core.C); location.hash='staff'; })()""")
    pg.wait_for_timeout(2000); pg.click('button:has-text("Past papers")'); pg.wait_for_timeout(800)
    pg.set_input_files('#ppFile', qp); pg.wait_for_function("document.querySelector('#ppFound').textContent.startsWith('Found')", timeout=20000)
    ok('Found 2 questions, 5 marks' in pg.inner_text('#ppFound'), 'P1 The questions and marks are read from the PDF')
    pg.fill('#ppTitle', 'Test paper one'); pg.set_input_files('#ppMs', ms); pg.click('#ppSave'); pg.wait_for_selector('.ppcard', timeout=20000)
    sch = pg.evaluate("Backend.papers.list().then(l => l[0].ms_pages)")
    ok(sch == {'1': [2, 2], '2': [3, 3]}, f'P2 The mark scheme pages are matched to the questions {sch}')
    pg.click('.ppcard a:has-text("Open paper")'); pg.wait_for_selector('#pp-p2 .pp-ink', timeout=20000); pg.wait_for_timeout(800)
    ok(pg.query_selector_all('.pp-qs .ppq').__len__() == 2 and pg.inner_text('#ppClock').startswith('1:59'), 'P3 The paper opens with question buttons and a 2-hour clock')
    pg.click('.pp-qs .ppq >> nth=1'); pg.wait_for_timeout(800)
    bx = pg.query_selector('#pp-p3 .pp-ink').bounding_box(); x, y = bx['x'] + 200, bx['y'] + 200
    pg.mouse.move(x, y); pg.mouse.down(); [pg.mouse.move(x + i * 5, y + i) for i in range(15)]; pg.mouse.up(); pg.wait_for_timeout(300)
    n = pg.evaluate("Backend.papers.list().then(l => Backend.papers.mine(l[0].id)).then(a => a.id)")
    pg.click('#ppHand'); pg.click('.modal .btn.primary'); pg.wait_for_selector('#ppWaiting', timeout=10000)
    a = pg.evaluate(f"Backend.papers.attempt('{n}')")
    ok(a['status'] == 'submitted' and len(a['strokes'].get('3', [])) == 1, 'P4 Writing on the page is kept and handed in')
    ok(pg.query_selector('.pp-tools') is None, 'P5 A handed-in paper cannot be written on')
    pg.evaluate("location.hash='staff'"); pg.wait_for_selector('a[href^="#ppm-"]', timeout=10000); pg.click('a[href^="#ppm-"]')
    pg.wait_for_selector('#ppQ1', timeout=20000); pg.click('.pp-mrow .ppq >> nth=1'); pg.wait_for_selector('#ppMs .pp-msp', timeout=10000)
    ok('Question 2' in pg.inner_text('#ppMs'), 'P6 The marker sees the mark scheme of the chosen question')
    pg.fill('#ppQ1', '5'); pg.click('#ppMarkSave'); pg.wait_for_timeout(500)
    ok(pg.evaluate(f"Backend.papers.attempt('{n}').then(a => a.status)") == 'submitted', 'P7 A mark above the maximum is refused')
    pg.fill('#ppQ1', '2'); pg.fill('#ppQ2', '1'); pg.fill('#ppFeedback', 'Show the steps in Q2.'); pg.click('#ppMarkSave'); pg.wait_for_timeout(1500)
    a = pg.evaluate(f"Backend.papers.attempt('{n}')")
    ok(a['status'] == 'marked' and a['score'] == 3, 'P8 Marks are saved and added up')
    pg.evaluate("Backend.papers.list().then(l => { location.hash = 'pp-' + l[0].id; })"); pg.wait_for_selector('#ppResult', timeout=20000)
    ok('3 / 5' in pg.inner_text('#ppResult') and 'Show the steps' in pg.inner_text('#ppResult'), 'P9 The learner sees the mark per question and the feedback')
    ok(not errs, 'P10 No page errors ' + ' | '.join(errs[:3]))
    b.close()
print(f"{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed")
raise SystemExit(any(l.startswith('FAIL') for l in LOG))
