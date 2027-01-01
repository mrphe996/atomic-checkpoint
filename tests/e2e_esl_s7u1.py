"""Stage 7 Unit 1 pilot as a student, desktop and phone: a plain Secondary course (no XP, levels, islands or forced order),
strict typed grammar with targeted feedback, the Read lesson with evidence paragraphs and a resume message, original GE7 audio,
a writing draft that survives leaving the page, and the four-section Unit Test open without finishing every lesson first."""
import os, re
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])

def reload(pg):
    reload.n = getattr(reload, 'n', 0) + 1; pg.goto(BASE + f'?r={reload.n}#u-1'); pg.wait_for_timeout(2500)

def open_q(pg, sid, tab, pred):
    i = pg.evaluate(f"Core.sec('{sid}').{tab}.findIndex({pred})")
    reload(pg); pg.evaluate(f"location.hash = 'ex-{sid.replace('.', '-')}'"); pg.wait_for_timeout(1500)
    pg.click(f'#lv-{tab}'); pg.wait_for_timeout(300); pg.locator('.fqs .fq').nth(i).click(); pg.wait_for_timeout(500)

def check(pg, text, scope='.qcard'):
    pg.fill(f'{scope} .shortin', text); pg.click(f'{scope} >> text=/^Check/'); pg.wait_for_timeout(300)
    return pg.inner_text(f'{scope} .fb')

def pick(pg, card, oi):
    """choose option oi (index in q.options) of the multiple-choice question in card, then Check"""
    card.query_selector(f'.opt[data-oi="{oi}"]').click(); card.query_selector('text=/^Check/').click(); pg.wait_for_timeout(300)

with sync_playwright() as p:
    for name, vp in (('desktop', {'width': 1280, 'height': 900}), ('phone', {'width': 390, 'height': 800})):
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); ctx = b.new_context(viewport=vp, reduced_motion='reduce'); pg = fakevideo(nostory(ctx.new_page())); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('dialog', lambda d: d.accept())
        pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
        pg.evaluate("""(async()=>{ await Backend.signUp({email:'s7u1-%s@example.com',password:'password123',name:'Sam Seven',birthYear:2013,grade:'Year 7',country:'VN',schoolOther:'Camday'});
          await Core.boot(Core.C); await Core.buy([27], 0).catch(() => {}); await Core.switchStage(27); })()""" % name)
        pg.wait_for_timeout(2500); reload(pg)
        # --- a plain course: no XP / level, no island map, no forced order
        ok(not pg.is_visible('#levelPill') and pg.evaluate("document.body.classList.contains('plain')"), f'N1 {name}: no XP or level pill on Stage 7 English')
        ok(pg.query_selector('.isle, .islands, #islands') is None and pg.evaluate("!(window.Islands && Islands.world(Core.STAGE))"), f'N2 {name}: the unit page is the Secondary course, not an island map')
        ok(pg.evaluate("Core.unitOpen(Core.UNIT) && Core.C.sections.every(s => !Core.secLock(Core.cur(), s)) && !Core.missingForTest(Core.cur()).length"), f'N3 {name}: every lesson and the Unit Test are open (no unlock steps)')
        cov = pg.evaluate("Core.C.sections.map(s => [s.id, !!s.lv, !!s.rd, s.stops.length, s.lv ? Object.keys(s.lv.times).length : 0])")
        ok(all(c[1] and c[2] and c[3] >= 7 and c[4] == c[3] for c in cov), f'C1 {name}: every lesson has a video (Watch), a reading text and at least 7 pause questions in the video {cov}')
        nav = pg.evaluate("[...document.querySelectorAll('.secnav')].map(x => x.textContent).join(' ')")
        ok(nav.count('Watch') >= 8 and 'Read the text' not in nav, f'C2 {name}: the course menu shows Watch for every lesson and no separate Read section')
        # --- Alice grammar video: plays with English captions; the mid-video question stops it
        reload(pg); pg.evaluate("location.hash='v-1-2'"); pg.wait_for_timeout(2000)
        vi = pg.evaluate("(() => { const v = document.querySelector('video'); const s = Core.sec('1.2'); return [v && v.currentSrc || v && v.src || '', (s.lv.captions || []).length, Math.round(s.lv.dur), s.stops.map(x => s.lv.times[x.id])]; })()")
        ok(re.search(r'e7/1-2(-\d)?\.mp4', vi[0]) and vi[1] > 50 and vi[2] >= 360 and all(vi[3]), f'V1 {name}: lesson 1.2 plays the Alice grammar video ({vi[2]} s, {vi[1]} English captions, pause questions at {vi[3]})')
        pg.evaluate("(async () => { const v = document.querySelector('video'); v.muted = true; v.currentTime = Core.sec('1.2').lv.times['1.2-k1'] - 1.5; try { await v.play(); } catch (e) {} })()"); pg.wait_for_timeout(4000)
        ok(pg.query_selector('.card.stop') is not None and pg.evaluate("document.querySelector('video').paused"), f'V2 {name}: the video stops at the mid-video question')
        # --- strict typed grammar, practice open without watching a video first
        # any typed question of the lesson that has its own message for a wrong answer
        tab, qid, wrong, msg, right = pg.evaluate("(() => { for (const t of ['req', 'prac', 'adv']) for (const q of Core.sec('1.2')[t]) { const m = q.type === 'short' && q.strict && !q.listen && (q.mis || []).find(m => m[0][0][0] !== '/'); if (m) return [t, q.id, m[0][0], m[1], q.accept.find(a => a[0] !== '/')]; } })()")
        open_q(pg, '1.2', tab, f"q => q.id === '{qid}'")
        ok(pg.query_selector('.qcard .shortin') is not None, f'G0 {name}: practice opens straight away, no video lock')
        fb = check(pg, wrong)
        ok(msg[:40] in fb and right not in fb.split('\n')[0] and 'XP' not in fb, f'G1 {name}: a typical wrong answer gets its own message ({wrong!r} -> {fb[:80]!r})')
        fb = check(pg, right)
        ok(('Correct' in fb or 'hint' in fb) and 'XP' not in fb, f'G2 {name}: the right answer is right after the hint, with no XP talk ({fb[:50]!r})')
        # --- Reading is a round inside Practice: the text above each question, evidence lit up, resume message
        reload(pg); pg.evaluate("location.hash='ex-1-2'"); pg.wait_for_timeout(1500); pg.click('#lv-rdq'); pg.wait_for_timeout(500)
        t = pg.inner_text('#rdText')
        ok('Gifts that made history' in t and 'As you read' in t and len(pg.query_selector_all('#rdText .rdtext li')) == 5, f'R1 {name}: Practice has a Reading round with the words, guiding question and 5 numbered paragraphs')
        ok('Done 0/' in pg.inner_text('.rdstat'), f'R2 {name}: the reading progress starts at 0 ({pg.inner_text(".rdstat")!r})')
        pick(pg, pg.query_selector('.fcard'), pg.evaluate("Core.sec('1.2').rd.first.options.findIndex(o => o.ok)")); pg.click('#nextQ'); pg.wait_for_timeout(400)
        q1 = pg.evaluate("(() => { const q = Core.sec('1.2').rd.close[0]; return [q.type, q.type === 'mcq' ? q.options.findIndex(o => o.ok) : q.accept.find(a => a[0] !== '/'), q.ev, Core.sec('1.2').rd.close[1].ev]; })()")
        if q1[0] == 'mcq': pick(pg, pg.query_selector('.fcard'), q1[1])
        else: check(pg, q1[1], '.fcard')
        pg.wait_for_timeout(300)
        ok(pg.query_selector(f'.rdtext li.ev[data-n="{q1[2]}"]') is not None, f'R3 {name}: after answering, the evidence paragraph ({q1[2]}) is highlighted')
        pg.click('#nextQ'); pg.wait_for_timeout(400)
        ok(f'continue from paragraph {q1[3]}' in pg.inner_text('.rdstat'), f'R4 {name}: progress says "continue from paragraph {q1[3]}" ({pg.inner_text(".rdstat")!r})')
        reload(pg); pg.evaluate("location.hash='rd-1-2'"); pg.wait_for_timeout(1800)
        ok(pg.query_selector('#rdText') is not None and 'Done 2/' in pg.inner_text('.rdstat'), f'R5 {name}: an old Read link opens the Reading round of Practice, 2 tasks kept')
        ok(pg.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 2"), f'R6 {name}: the Reading round has no sideways scrolling')
        # --- Revision Note (PDF) under the video
        reload(pg); pg.evaluate("location.hash='v-1-2'"); pg.wait_for_timeout(2500)
        dp = pg.evaluate("(() => { const d = document.getElementById('docPanel'); const i = document.getElementById('docImg'); return d ? [d.textContent.includes('REVISION NOTE'), !!(i && i.naturalWidth > 0), (document.getElementById('docPdf') || {}).href || ''] : null; })()")
        ok(dp and dp[0] and dp[1] and 'e7u01.pdf' in dp[2], f'V3 {name}: the Watch page has the Revision Note (page images + PDF download) {dp}')
        if name == 'phone': pg.screenshot(path='/tmp/s7_read_phone.png', full_page=False)
        else: pg.screenshot(path='/tmp/s7_read_desktop.png')
        # --- recordings: the tracks of the course (licensed, not on every machine) and our own
        au = pg.evaluate("""(async () => { const C = Core.C, qs = C.sections.flatMap(s => ['req','prac','adv','more'].flatMap(k => s[k] || [])).concat(C.tests.A, C.tests.B);
          const srcs = [...new Set(qs.flatMap(q => [q.listen && q.listen.audio].concat((q.segs || []).map(g => g.audio))).filter(Boolean))];
          const own = srcs.filter(s => s.startsWith('media/practice/s27/')), st = await Promise.all(own.map(async s => (await fetch(s)).status));
          return [srcs.length, srcs.every(s => s.startsWith('cup:ge7/') || s.startsWith('media/practice/s27/')), own.length > 8 && st.every(x => x === 200), qs.filter(q => q.listen && !q.listen.audio).length]; })()""")
        ok(au[0] >= 15 and au[1] and au[2] and au[3] == 0, f'A1 {name}: every listening item has a track of the course or a recording of our own that is there ({au})')
        # --- writing draft survives leaving the page
        ptab = pg.evaluate("['adv', 'prac', 'req'].find(t => Core.sec('1.2')[t].some(q => q.type === 'para'))")
        open_q(pg, '1.2', ptab, "q => q.type === 'para'")
        pg.fill('.qcard textarea.para', 'Last year my grandfather gave me a chess set'); pg.wait_for_timeout(300)
        pg.evaluate("location.hash='home'"); pg.wait_for_timeout(800); open_q(pg, '1.2', ptab, "q => q.type === 'para'")
        ok('grandfather gave me' in pg.input_value('.qcard textarea.para'), f'W1 {name}: the writing draft is still there after leaving and coming back')
        # --- Unit Test: open now, four sections, writing waits for a marker
        reload(pg); pg.evaluate("location.hash='test'"); pg.wait_for_timeout(1500)
        intro = pg.inner_text('#main')
        ok('16 questions' in ' '.join(intro.split()) and '40' in intro and 'XP' not in intro and pg.query_selector('button:has-text("Start – the clock begins")') is not None, f'T1 {name}: the Unit Test opens without finishing the lessons; 16 questions, 40 marks, no XP')
        pg.click('button:has-text("Start – the clock begins")'); pg.wait_for_timeout(1500)
        ok(pg.eval_on_selector_all('.pcsecname', 'x => new Set(x.map(e => e.textContent)).size') == 4 and pg.query_selector('.audiobar .listen') is not None, f'T2 {name}: four sections, Section A plays the recording')
        pg.evaluate("""(() => { const st = Core.cur(), d = st.test.drafts.A; Core.C.tests.A.forEach(q => { d.answers[q.id] = q.type === 'mcq' ? 0 : q.type === 'cloze' ? ['x', 'x'] : q.type === 'para' ? 'My first term has gone well. At first I was nervous. I have joined the football team.' : 'x'; }); Core.persist(); })()""")
        pg.click('#submitTest'); pg.wait_for_timeout(400); pg.click('.modal-bg button:text-is("Hand in")'); pg.wait_for_timeout(3000)
        res = pg.inner_text('#main')
        ok('Listening:' in res and 'Reading:' in res and 'writing being marked' in res and 'went wrong' not in res, f'T3 {name}: results show marks per skill and the writing as pending')
        gr = pg.query_selector('#grammarResult')
        ok(gr is not None and pg.query_selector('#grammarResult a[href^="#gr-"][title^="Practise this grammar"]') is not None, f'GR1 {name}: results show the grammar questions by lesson, with Practise this grammar')
        # --- Help on a grammar question opens the grammar part of the lesson video
        pred = "q => QE.grammarHelp(q) && !(Core.cur().items[q.id] || {}).done"
        if pg.evaluate(f"Core.sec('1.2').req.some({pred})"):
            open_q(pg, '1.2', 'req', pred)
            pg.click('.qcard .hintbtn'); pg.wait_for_timeout(300); pg.click('.qcard .grhelp'); pg.wait_for_timeout(800)
            ok(pg.query_selector('.modal .grvid video') is not None and 'Grammar ·' in pg.inner_text('.modal'), f'GR2 {name}: Help on a grammar question plays the grammar part of the lesson video')
            pg.click('.modal-bg button:has-text("Back to the question")'); pg.wait_for_timeout(300)
            ok(pg.query_selector('.qcard') is not None and pg.query_selector('.modal') is None, f'GR3 {name}: closing it goes back to the same question')
        else: ok(False, f'GR2 {name}: lesson 1.2 has a grammar question')
        ok(not errs, f'E1 {name}: no page errors {errs[:1]}')
        b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed')
raise SystemExit(any(l.startswith('FAIL') for l in LOG))
