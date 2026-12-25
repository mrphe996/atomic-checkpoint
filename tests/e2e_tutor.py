"""Tutor Camday dock (preview build, the server is stubbed). Run with the range server on :8765."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
STUB = """window.__asks = []; Backend.tutor = async b => { __asks.push(b); return b.question === 'limit' ? { via: 'none', reason: 'limit' } : { via: 'ai', reply: 'What do you\\nknow already?' }; };"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1360, 'height': 1000}, reduced_motion='reduce'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_timeout(700)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'tu@example.com',password:'password123',name:'Minh Anh',birthYear:2014,grade:'Year 7',country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); location.hash='home'; })()""")
    pg.wait_for_timeout(1500)
    ok(pg.query_selector('#tutorFab') is None, 'T1 No tutor without the server function (preview) or a course')
    pg.evaluate(STUB + "(async()=>{ await Backend.enrol(Core.cur().id, 17, null, '12m'); await Core.refreshEnrolments(); location.hash='stage-17'; })()"); pg.wait_for_timeout(1800)
    pg.evaluate("location.hash='u-1'"); pg.wait_for_timeout(1500)
    ok(pg.query_selector('#tutorFab') is not None and pg.is_hidden('#tutorPanel'), 'T2 An enrolled learner sees "Ask Tutor" on the course; the panel starts closed')
    pg.click('#tutorFab'); pg.fill('#tdInput', 'How do I add 1/2 + 1/3?'); pg.click('#tdSend'); pg.wait_for_timeout(500)
    chat = pg.inner_text('#tdChat'); a = pg.evaluate('__asks[0]')
    ok('What do you' in chat and a['stage'] == 17 and a['learnerId'] and a['history'] == [], 'T3 Asking sends the course, the learner and the question; the reply shows')
    pg.fill('#tdInput', 'I tried 2/5'); pg.press('#tdInput', 'Enter'); pg.wait_for_timeout(500)
    ok(len(pg.evaluate('__asks[1].history')) == 2, 'T4 Enter sends; the next question carries the conversation so far')
    pg.fill('#tdInput', 'limit'); pg.click('#tdSend'); pg.wait_for_timeout(400)
    ok('today’s questions' in pg.inner_text('#tdChat'), 'T5 Over the daily limit: a clear message, no reply from the model')
    pg.evaluate("location.hash='test'"); pg.wait_for_timeout(1500)
    ok(pg.query_selector('#tutorFab') is None, 'T6 The tutor disappears on the Unit Test page')
    pg.evaluate("location.hash='u-1'"); pg.wait_for_timeout(1500)
    ok(pg.query_selector('#tutorFab') is not None, 'T7 It comes back after the test page')
    # wrong twice on a practice question: the tutor offers a hint
    pg.evaluate("(async()=>{ Backend.devTester(Core.cur().id); await Core.boot(Core.C); location.hash='ex-1-1'; })()")   # a tester opens the practice without watching the video first
    pg.wait_for_selector('.qcard input', timeout=15000); pg.wait_for_timeout(600)
    if pg.is_visible('#tutorPanel'): pg.click('#tutorFab')   # the offer stays away while the tutor is already open
    card = [c for c in pg.query_selector_all('.qcard') if c.query_selector('input')][0]
    def wrong(v): card.query_selector('input').fill(v); [x for x in card.query_selector_all('button') if x.inner_text().strip().startswith('Check')][0].click(); pg.wait_for_timeout(500)
    wrong('987654'); wrong('987654')
    ok(pg.query_selector('.tdnudge') is None and 'Change your answer first' in card.inner_text(), 'T10a The same wrong answer checked again is no second try: no offer yet')
    wrong('987655')
    ok(pg.query_selector('.tdnudge') is not None, 'T10 Wrong twice on a practice question: Tutor offers a hint')
    if pg.query_selector('#nudgeAsk'):
        pg.click('#nudgeAsk'); pg.wait_for_timeout(300)
        ok(pg.is_visible('#tutorPanel') and "I'm stuck on this question" in pg.input_value('#tdInput'), 'T11 "Ask for a hint" opens the tutor with the question filled in')
    # a photo of the working: shrunk, sent, and the teacher's note shows under the question
    import base64, tempfile
    png = tempfile.NamedTemporaryFile(suffix='.png', delete=False); png.write(base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==')); png.close()
    pg.evaluate("window.__photos = []; QE.working = { can: () => true, send: async (q, img) => { __photos.push(img.slice(0, 23)); return { via: 'ai', feedback: 'Good start. Look at line 2.' }; } }; location.hash = 'x'; location.hash = 'ex-1-1'")
    pg.wait_for_selector('.wkbtn', timeout=15000)
    pg.set_input_files('.qcard input[type=file]', png.name); pg.wait_for_selector('.wkbox.ok', timeout=8000)
    ok('line 2' in pg.inner_text('.wkbox.ok') and pg.evaluate('__photos[0]') == 'data:image/jpeg;base64,', 'T12 A photo of the working is sent as a JPEG and the note shows under the question')
    pg.set_viewport_size({'width': 390, 'height': 800}); pg.wait_for_timeout(300)
    if pg.is_hidden('#tutorPanel'): pg.click('#tutorFab')
    bx = pg.eval_on_selector('#tutorPanel', 'e => e.getBoundingClientRect().toJSON()')
    ok(bx['x'] >= 0 and bx['x'] + bx['width'] <= 390, f'T8 On a phone the panel fits the screen ({round(bx["width"])}px)')
    ok(not errs, 'T9 No page errors ' + ' | '.join(errs[:3]))
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); sys.exit(1 if fails else 0)
