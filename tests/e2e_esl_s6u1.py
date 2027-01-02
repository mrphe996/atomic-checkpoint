"""Stage 6 Unit 1 pilot through the student UI: strict typed grammar marking with targeted feedback, listen-and-repeat with no microphone,
writing drafts that survive a reload, practice by skill with "Practice again", and the four-section Unit Test (29 items, 40 marks)."""
import os
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); HAVE = os.path.isdir(os.path.join(ROOT, 'web/media/esl/cup'))
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])

def open_q(pg, sid, tab, pred):
    """open the practice room of lesson sid at the first question of level tab matching the JS predicate"""
    i = pg.evaluate(f"Core.sec('{sid}').{tab}.findIndex({pred})")
    reload(pg); pg.evaluate(f"location.hash = 'ex-{sid.replace('.', '-')}'"); pg.wait_for_timeout(1500)
    pg.click(f'#lv-{tab}'); pg.wait_for_timeout(300)
    pg.locator('.fqs .fq').nth(i).click(); pg.wait_for_timeout(500); return i

def reload(pg):
    reload.n = getattr(reload, 'n', 0) + 1; pg.goto(BASE + f'?r={reload.n}#u-1'); pg.wait_for_timeout(2500)

def check(pg, text):
    inp = pg.query_selector('.qcard .shortin'); inp.fill(text); pg.click('.qcard >> text=/^Check/'); pg.wait_for_timeout(300)
    return pg.inner_text('.qcard .fb')

with sync_playwright() as p:
    for name, vp in (('desktop', {'width': 1280, 'height': 900}), ('phone', {'width': 390, 'height': 800})):
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); ctx = b.new_context(viewport=vp, reduced_motion='reduce'); pg = fakevideo(nostory(ctx.new_page())); errs = []
        if not HAVE: pg.route('**/media/esl/cup/**', lambda r: r.fulfill(path=os.path.join(ROOT, 'web/media/practice/s23/listen-u03-a.mp3')))   # no book recordings on this machine: another recording plays in their place
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
        pg.evaluate("""(async()=>{ await Backend.signUp({email:'s6u1@example.com',password:'password123',name:'Pia Pilot',birthYear:2014,grade:'Year 6',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.buy([26], 0).catch(() => {}); await Core.switchStage(26); await Core.switchUnit(1); location.hash='profile'; })()""")
        pg.wait_for_timeout(2500); pg.click('#simAll'); pg.wait_for_timeout(800)
        pg.evaluate("(() => { const st = Core.cur(); for (const k in st.items) if (st.items[k].sim) delete st.items[k]; Core.persist(); })()")   # lessons read, questions not done
        au = pg.evaluate("""(async () => { const qs = Core.C.sections.flatMap(s => ['req','prac','adv','more'].flatMap(k => s[k] || [])).concat(Core.C.tests.A, Core.C.tests.B);
          const srcs = [...new Set(qs.flatMap(q => [q.listen && q.listen.audio].concat((q.segs || []).map(g => g.audio))).filter(Boolean))];
          const ok = await Promise.all(srcs.map(async s => (await fetch(s.startsWith('cup:') ? await Backend.audioUrl(s.slice(4)) : s)).status)); return [srcs.length, srcs.every(s => /^(cup:|media\\/practice\\/s26\\/)/.test(s)), srcs.filter((s, i) => ok[i] !== 200)]; })()""")
        ok(au[0] >= 8 and au[1] and not au[2], f'A1 {name}: every recording (the book tracks{"" if HAVE else ", here with another file in their place,"} and our own) plays {au}')
        # --- strict grammar marking + targeted feedback (lesson 1.1, "Leo ___ (just / write) the code")
        open_q(pg, '1.1', 'prac', "q => (q.accept||[]).includes('has just written')")
        fb = check(pg, 'has just write')
        ok('past participle' in fb and 'Not quite' in fb, f'G1 {name}: "has just write" is wrong and the feedback points at the verb after has')
        fb = check(pg, 'has just written')
        ok('Correct' in fb or 'Spot on' in fb, f'G2 {name}: "has just written" is right on the second try')
        open_q(pg, '1.1', 'prac', "q => (q.accept||[]).includes(\"Leo's visited the Sky Tower\")")
        fb = check(pg, "  leo’s  visited the SKY Tower ")
        ok('Spot on' in fb, f'G3 {name}: curly apostrophe, capitals and extra spaces are accepted; Leo\'s = Leo has ({fb[:40]!r})')
        open_q(pg, '1.1', 'req', "q => (q.accept||[]).includes('Raj has broken his red pencil')")
        pg.click('.qcard >> text=/^Check/'); pg.wait_for_timeout(200)
        ok(any(w in pg.inner_text('.qcard .fb') for w in ('Type your answer', "haven't answered")), f'G4 {name}: a blank answer is not marked, it asks for an answer')
        fb = check(pg, 'Raj has break his red pencil')
        ok('third form' in fb, f'G5 {name}: "has break" gets the break–broke–broken feedback')
        # --- listen and repeat with no microphone
        open_q(pg, '1.1', 'req', "q => q.type === 'repeat'")
        ok(pg.query_selector('.lrseg .sy-text').is_hidden(), f'L1 {name}: the words stay hidden until the first listen')
        for k, ans in enumerate(['a storm', 'nervous', 'a moment ago', "I've drawn a boat"]):
            seg = pg.query_selector_all('.lrseg')[k]
            seg.query_selector('.listen').click(); pg.wait_for_timeout(150)
            if k == 0: ok(seg.query_selector('.sy-text').is_visible() and seg.query_selector('input[aria-label]').is_hidden(), f'L2 {name}: after one listen the words appear, the question waits until they are right')
            seg.query_selector('.sy-mic').click(); pg.wait_for_function("k => document.querySelectorAll('.lrseg')[k].querySelector('.ra-keys')", arg=k, timeout=25000)   # the browser of this test has no speech service
            if k == 1: ok('Type the sentence here instead' in seg.inner_text(), f'L3 {name}: with no microphone the learner is told why and types the sentence')
            seg.query_selector('.ra-keys input').fill(seg.query_selector('.sy-text').inner_text()); seg.query_selector('.ra-keys button').click(); pg.wait_for_timeout(200)
            if k == 2: seg.query_selector('input[aria-label]').fill('tomorrow'); seg.query_selector('.btnrow button:text("Check")').click(); pg.wait_for_timeout(200)   # this part is right only at the second try
            seg.query_selector('input[aria-label]').fill(ans); seg.query_selector('.btnrow button:text("Check")').click(); pg.wait_for_timeout(200)
            if k == 1:  # reload mid-task: progress is kept
                reload(pg); open_q(pg, '1.1', 'req', "q => q.type === 'repeat'")
                ok(len(pg.query_selector_all('.lrseg')) == 2, f'L4 {name}: after a reload the learner resumes at part 2')
                seg = pg.query_selector_all('.lrseg')[1]
            seg.query_selector('button.btn.primary').click(); pg.wait_for_timeout(250)
        txt = pg.inner_text('.qcard')
        ok('understood 4 of 4' in txt and 'You said 0 of 4 sentences aloud' in txt, f'L5 {name}: understanding and speaking are counted separately (4/4, 0/4: typed)')
        log = pg.evaluate("(q => JSON.parse(localStorage.getItem('atomic.v2')).events.filter(e => e.name === 'answer' && e.props.q === q).map(e => [e.props.ok, e.props.try]))(Core.sec('1.1').req.find(q => q.type === 'repeat').id)")
        rec = pg.evaluate("(r => [r.ok, r.tries, r.score])(Core.cur().items[Core.sec('1.1').req.find(q => q.type === 'repeat').id])")
        ok(log == [[True, 2]] and rec == [True, 1, 1], f'L6 {name}: it is written down once as answered, right after a second try where one part needed it: the letter of the day reads that ({log}); points and score as before ({rec})')   # REPEAT-LOG-01, REPEAT-TRY-01
        pg.wait_for_timeout(700); box = pg.evaluate("(() => { const b = [...document.querySelectorAll('.qcard .fb')].find(x => x.textContent.includes('Finished')).getBoundingClientRect(); return [Math.round(b.top), Math.round(b.bottom), innerHeight]; })()")
        ok(0 <= box[0] and box[1] <= box[2], f'L7 {name}: the words at the end are in sight, the page does not go back to the first part (from {box[0]} to {box[1]} of {box[2]} px)')   # REPEAT-END-01
        # --- a recording stops when the learner moves to another question or leaves the page
        open_q(pg, '1.1', 'req', "q => q.listen")
        pg.click('.qcard .audiobar .listen'); pg.wait_for_timeout(800)
        ok(len(pg.query_selector_all('.qcard .lpics .lpic')) == 4, f'I1 {name}: the Track 01 question shows the four photos it talks about')
        on = pg.evaluate("Primary.current()")
        pg.locator('.fqs .fq').nth(pg.evaluate("Core.sec('1.1').req.findIndex(q => q.type === 'short' && !q.listen)")).click(); pg.wait_for_timeout(300)
        ok(on == 'cup:ge6/track01' and pg.evaluate("Primary.current()") is None, f'P1 {name}: Track 01 plays, and stops when another question opens ({on})')
        pg.click('#lv-req'); pg.wait_for_timeout(200); pg.locator('.fqs .fq').nth(pg.evaluate("Core.sec('1.1').req.findIndex(q => q.listen)")).click(); pg.wait_for_timeout(300)
        pg.click('.qcard .audiobar .listen'); pg.wait_for_timeout(800); pg.evaluate("location.hash='u-1'"); pg.wait_for_timeout(500)
        ok(pg.evaluate("Primary.current()") is None, f'P2 {name}: leaving the page stops the recording')
        reload(pg)
        # --- writing draft survives a reload
        open_q(pg, '1.1', 'prac', "q => q.type === 'para'")
        pg.fill('.qcard textarea.para', 'Leo and Noor both get angry about pollution'); pg.wait_for_timeout(300)
        reload(pg); open_q(pg, '1.1', 'prac', "q => q.type === 'para'")
        ok('both get angry' in pg.input_value('.qcard textarea.para'), f'W1 {name}: a writing draft is still there after a reload')
        # --- reflection brings back the learner's own wrong answer
        open_q(pg, '1.6', 'more', "q => q.reflect")
        ok('Earlier you wrote' in pg.inner_text('.qcard'), f'F1 {name}: the reflection task shows a sentence the learner got wrong earlier')
        # --- practice by skill + Practice again
        reload(pg); pg.evaluate("location.hash='result'"); pg.wait_for_timeout(1500)
        sk = pg.inner_text('#skills') if pg.query_selector('#skills') else ''
        ok('Present perfect' in sk and 'After help' in sk and 'Needs practice' in sk, f'S1 {name}: results show practice by skill (on my own / after help / needs practice)')
        pg.click('#skills button[data-skill="Present perfect"]'); pg.wait_for_timeout(1500)
        ok(pg.evaluate("location.hash") == '#ex-1-1' and 'has' in pg.inner_text('.qcard'), f'S2 {name}: Practice again opens lesson 1.1 at a present perfect question')
        # --- the worksheet can be done on paper: no recording needed, and enough to do (the Practice list of 1.2 is mostly listening)
        reload(pg); pg.evaluate("location.hash='ws-1-2'"); pg.wait_for_timeout(1800)
        ws = pg.evaluate("[...document.querySelectorAll('.pq')].map(x => x.dataset.id)"); aud = pg.evaluate("ids => ids.filter(i => Core.sec('1.2').req.concat(Core.sec('1.2').prac).find(q => q.id === i).listen)", ws)
        ok(len(set(ws)) >= 8 and not aud, f'WS1 {name}: the worksheet of 1.2 has {len(set(ws))} questions, none needs a recording {aud}')
        # --- the four-section Unit Test
        reload(pg); pg.evaluate("location.hash='profile'"); pg.wait_for_timeout(1500); pg.click('#simAll'); pg.wait_for_timeout(800)
        pg.evaluate("location.hash='test'"); pg.wait_for_timeout(1500)
        intro = pg.inner_text('#main')
        ok('16 questions' in ' '.join(intro.split()) and '40' in intro and '45' in intro, f'T1 {name}: the test intro says 16 questions, 40 marks, 45 minutes')
        pg.click('button:has-text("Start – the clock begins")'); pg.wait_for_timeout(1500)
        t = pg.inner_text('#main')
        ok('listening' in t.lower() and pg.query_selector('.audiobar .listen') is not None and 'Plays left: 2 of 2' in t, f'T2 {name}: Section A shows the recording with two plays')
        ok(len(pg.query_selector_all('#pcq1 .lpics .lpic')) == 4, f'I3 {name}: the exam listening question shows the four photos')
        if name == 'desktop': pg.screenshot(path='/tmp/exam_pics.png')
        for _ in range(3): pg.click('.audiobar .listen'); pg.wait_for_timeout(400)   # the button plays and pauses: play, pause, second play
        ok('heard the recording twice' in pg.inner_text('.audiobar') and pg.evaluate("Primary.current()") == 'cup:ge6/track01', f'T3 {name}: after two plays the recording is locked (it can still finish)')
        parts = pg.evaluate("[...document.querySelectorAll('#pcSheet .pcq')].map(x => [...x.querySelectorAll('.pcpl')].map(y => y.textContent).join(''))")
        ok(parts[:4] == ['(a)(b)(c)(d)', '(a)(b)(c)(d)', '(a)(b)(c)(d)(e)(f)(g)(h)', ''], f'T3b {name}: the questions of one recording or one text are the parts of one question {parts[:4]}')
        ok(pg.locator('#pcSheet .lstn').count() == 2 and pg.locator('#pcSheet .qctx').count() == 1, f'T3c {name}: each recording and the text stand once above their parts')
        ok(pg.eval_on_selector_all('.pcsecname', 'x => new Set(x.map(e => e.textContent)).size') == 4, f'T4 {name}: the four sections have their headings')
        pg.on('dialog', lambda d: d.accept())
        pg.evaluate("""(() => { const st = Core.cur(), d = st.test.drafts.A; Core.C.tests.A.forEach(q => { d.answers[q.id] = q.type === 'mcq' ? 0 : q.type === 'cloze' ? ['nervous', 'x'] : q.type === 'para' ? 'My First Swim. I have never been so scared. Last year I swam in the sea and I felt proud.' : 'nervous'; }); Core.persist(); })()""")
        pg.click('#submitTest'); pg.wait_for_timeout(400); pg.click('.modal-bg button:text-is("Hand in")'); pg.wait_for_timeout(3000)
        if pg.evaluate("location.hash").startswith('#stage-'): pg.evaluate("location.hash='result'"); pg.wait_for_timeout(1500)   # a finished Unit Test: the journey map shows it first
        res = pg.inner_text('#main')
        ok('Awaiting marking' in res and 'Listening:' in res and 'writing being marked' in res and 'went wrong' not in res, f'T5 {name}: after submitting, the writing waits for a marker and the other sections already show their marks ({res[:400]!r})')
        ok(not errs, f'E1 {name}: no page errors {errs[:1]}')
        ok(pg.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 2"), f'E2 {name}: no sideways scrolling')
        b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed')
raise SystemExit(any(l.startswith('FAIL') for l in LOG))
