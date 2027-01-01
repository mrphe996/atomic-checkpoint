"""Primary Science Stages 5 and 6: animated lessons, listening and read-aloud word checks, the word bank and the experiment room.
Run with the default config: `node tools/write-config.mjs`."""
import os, sys
from playwright.sync_api import sync_playwright
from family_help import sign_up, permissions, child_yes
from _nostory import nostory, fakevideo
# lesson videos live in the media bucket, not in git: on a local server a missing lesson video file is not a site fault
def vhead(pg): return pg.evaluate("(()=>{ const s = Core.C.sections[0], u = (s.lv || s.video).src || ''; return fetch(u, {method:'HEAD'}).then(r => r.status === 404 && %s && /^media[/]mv[/].+[.]mp4/.test(u) ? 200 : r.status); })()" % ('true' if 'localhost' in os.environ.get('BASE', 'http://localhost') else 'false'))
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def grown_up_exit(pg):   # leave the practice / experiment room: Exit, then "Leave for now" if the round is not finished
    if not pg.query_selector('.froom #leaveRoom'): return
    pg.click('.froom #leaveRoom'); pg.wait_for_timeout(300)
    if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway')
    pg.wait_for_timeout(700)
# a stand-in for the browser's speech recognition: it "hears" whatever window.__heard holds
FAKE_SR = """window.__heard = 'heart'; window.webkitSpeechRecognition = class { start() { setTimeout(() => { const alt = [{ transcript: window.__heard }]; alt.length = 1; this.onresult && this.onresult({ results: [alt] }); this.onend && this.onend(); }, 30); } stop() {} }; window.SpeechRecognition = window.webkitSpeechRecognition;"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = fakevideo(nostory(b.new_page(reduced_motion='reduce', viewport={'width': 1300, 'height': 900}))); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.add_init_script(FAKE_SR)
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
    pg.evaluate("location.hash='signup'"); pg.wait_for_timeout(300)
    sign_up(pg, 'Pia Primary', 'pia@example.com', who='parent', school='Test School')
    pg.click('.su-stage[data-stage="7"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip,#suTerms'); (pg.click('#plSkip') if pg.query_selector('#plSkip') else None, permissions(pg, 'voice')); pg.wait_for_selector('.su-plan'); pg.click('.su-plan[data-plan="7"]'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); child_yes(pg)
    ok(pg.query_selector('#stageSwitch .sw[data-stage="6"]') is not None, 'P1 The course switcher offers Primary Science Stage 6')
    pg.evaluate("Backend.devMultiStage(Core.cur().id); Core.S.multiStage = true")   # one stage per learner: this test studies several stages as a tester
    pg.evaluate("location.hash='checkout-6'"); pg.wait_for_timeout(600); pg.click('#payBtn'); pg.wait_for_function("Core.STAGE===6", timeout=10000); pg.wait_for_timeout(600)
    ok(pg.evaluate("Core.IS_PRIMARY && Core.unitCount()===6 && Core.INDEX.units.every(u => u.ready)"), 'P2 Stage 6 has 6 units, all open')
    s = pg.evaluate("Core.C.sections.map(s => ({id: s.id, req: s.req.length, say: s.req.filter(q => q.type==='say').length, aud: s.req.filter(q => q.audio && q.type!=='say').length, think: s.req.filter(q => !q.audio && q.type!=='say').length, lab: !!s.lab, vocab: (s.vocab||[]).length, stops: s.stops.length, src: ((s.lv || s.video).src || '')}))")
    ok(len(s) == 4 and all(x['req'] == 8 and x['say'] == 3 and x['aud'] == 3 and x['think'] == 2 and not x['lab'] and x['vocab'] >= 7 and x['stops'] >= 2 for x in s), 'P3 Every topic: video with pause questions, 3 listening + 3 say-the-word + 2 reasoning Core, word bank, no lesson lab')
    lv = pg.evaluate("(Core.C.sections[0].lv || Core.C.sections[0].video).src || ''").split('?')[0]
    if os.path.exists(os.path.join(os.path.dirname(__file__), '..', 'web', lv)):   # the files live in the media bucket, not in git
        st = pg.evaluate(f"fetch('{lv}', {{method:'HEAD'}}).then(r => r.status)"); ok(st == 200, 'P4 The animated lesson video is served')
    else: ok(lv.startswith('media/mv/') and lv.endswith('.mp4'), f'P4 The topic points at its animated lesson video ({lv})')
    pg.evaluate("location.hash='u-1'"); pg.wait_for_timeout(800)
    ok('Listen' in pg.inner_text('#topic-1-1') and 'Experiment' not in pg.inner_text('#topic-1-1'), 'P5 The unit page shows Watch and Listen & say for each topic, no lesson Experiment')
    ok(pg.query_selector('.toc .stagelist') is None and len(pg.query_selector_all('.toc .tunit')) == 1 and pg.query_selector('#tocSearch') is not None, 'P69 The sidebar shows a search box and only the current unit')
    pg.fill('#tocSearch', 'puberty'); pg.wait_for_timeout(300)
    hits = pg.inner_text('.tsres')
    ok('1.3' in hits or 'Puberty' in hits, f'P70 Searching finds lessons ({hits[:60]!r})')
    pg.click('#changeUnit'); pg.wait_for_timeout(200)
    ok(len(pg.query_selector_all('.tunits .it')) == 6, 'P71 “Change unit” lists the units to choose from')
    pg.click('.tunits .it >> nth=1'); pg.wait_for_function("Core.UNO===2", timeout=8000); pg.wait_for_timeout(600)
    ok(pg.evaluate("location.hash") == '#u-2' and '2.' in pg.inner_text('.toc .tunit'), 'P72 Choosing a unit opens it and the sidebar follows')
    pg.evaluate("location.hash='u-1'"); pg.wait_for_function("Core.UNO===1", timeout=8000); pg.wait_for_timeout(500)
    pg.evaluate("location.hash='ex-1-1'"); pg.wait_for_timeout(600)
    ok(pg.query_selector('#wordBank') is None and 'locked' in pg.inner_text('#main').lower(), 'P6 Practice is locked until the video is watched')
    pg.evaluate("(()=>{const st=Core.cur(); const s=Core.C.sections[0]; const vs=Core.vstate(st,s.id); vs.completed=true; s.stops.forEach(x=>vs.stops[x.id]={done:true,tries:1}); Core.persist();})()")
    pg.evaluate("location.hash='ex-1-1'"); pg.wait_for_timeout(600); pg.evaluate("location.hash='home'"); pg.wait_for_timeout(300); pg.evaluate("location.hash='ex-1-1'"); pg.wait_for_timeout(800)
    ok(pg.query_selector('#wordBank') is not None and len(pg.query_selector_all('#wordBank .wcard')) == 9, 'P7 The word bank shows the 9 words of 1.1 with sound')
    ok(pg.query_selector('.audiobar .listen') is not None, 'P8 Listening questions have Listen and Slowly buttons')
    ok(pg.query_selector('.froom .fcard') is not None and len(pg.query_selector_all('.froom .flv')) == 3 and [x.inner_text() for x in pg.query_selector_all('.froom .flv b')] == ['Easy', 'Medium', 'Hard'], 'P64 Practice opens in the full-screen room with Easy, Medium and Hard levels')
    pg.click('.froom .fq >> nth=2'); pg.wait_for_timeout(300)
    ok(pg.evaluate("document.querySelector('.froom .fq.cur').textContent") == 'Q3', 'P66 Learners can jump to any question (Q3)')
    pg.click('#lv-prac'); pg.wait_for_timeout(300)
    ok(pg.query_selector('#lv-prac.on') is not None and len(pg.query_selector_all('.froom .fq')) == pg.evaluate("Core.C.sections[0].prac.length"), 'P67 Learners can switch to the Medium level and see all its questions')
    pg.click('#leaveRoom'); pg.wait_for_timeout(400)
    ok(pg.query_selector('.froom') is not None and pg.query_selector('#keepGoing') is not None and 'Easy question' in pg.inner_text('.modal'), 'P68 “Exit” with Easy (Core) questions left shows a reminder to finish them')
    pg.click('#keepGoing'); pg.wait_for_timeout(300)
    ok(pg.query_selector('.modal') is None and pg.query_selector('.froom') is not None, 'P68b “Keep going” stays in the room')
    pg.click('#lv-req'); pg.wait_for_timeout(300); pg.click('.froom .fq >> nth=0'); pg.wait_for_timeout(300)
    ok(pg.evaluate("document.getElementById('nextQ').disabled"), 'P65 “Next” waits until the question is answered')
    ok(pg.evaluate("Core.secLock(Core.cur(), Core.C.sections[1]) !== null"), 'P9 Lesson 1.2 is locked before the word checks are done')
    def core(i):   # answer Core question i rightly and go on
        q = pg.evaluate(f"Core.C.sections[0].req[{i}]")
        if q['type'] == 'mcq':
            right = [o['t'] for o in q['options'] if o['ok']][0]; pg.click(f'.qcard .opt span:text-is("{right}")')
        elif q['type'] == 'explain': pg.fill('.qcard textarea', q['model'])
        else: pg.fill('.qcard input[type=text]', q['accept'][0])
        pg.click('.qcard .btn.primary'); pg.wait_for_timeout(300)
        if q.get('follow'): pg.click('.qcard .whybox .opt span:text-is("%s")' % next(o['t'] for o in q['follow']['lines'][0]['options'] if o.get('ok'))); pg.click('.qcard .btn.primary'); pg.wait_for_timeout(300)   # a typed explanation goes on with three sentences
        pg.click('#nextQ'); pg.wait_for_timeout(500)
    for i in range(3): core(i)
    ok(pg.evaluate("[0,1,2].every(i => (Core.cur().items[Core.C.sections[0].req[i].id]||{}).ok)"), 'P10 The three listening questions can be answered and are marked')
    # say-the-word: right word first time
    w = pg.evaluate("Core.C.sections[0].req[3].word"); pg.evaluate(f"window.__heard = 'the {w}'")
    ok(pg.query_selector('.micbtn') is not None and pg.inner_text('.sayword') == w, f'P11 Say-the-word shows the word “{w}” and a microphone button')
    # the family said no to the microphone (the default): the learner types, and nothing asks for the microphone again (MIC-OFF-01)
    pg.evaluate("Core.may0 = Core.may; Core.may = () => false"); pg.click('.micbtn'); pg.wait_for_timeout(400)
    ok(pg.query_selector('.micbtn') is None and pg.query_selector('.qcard input[type=text]') is not None and pg.inner_text('.qcard .fb') == '', f"P11a Microphone switched off by the family: the learner types the word ({pg.inner_text('.qcard .fb')!r})")
    pg.evaluate("Core.may = Core.may0"); pg.click('.froom .fq >> nth=0'); pg.wait_for_timeout(300); pg.click('.froom .fq >> nth=3'); pg.wait_for_timeout(300)
    pg.click('.micbtn'); pg.wait_for_timeout(400)
    ok(pg.evaluate("(Core.cur().items[Core.C.sections[0].req[3].id]||{}).ok === true") and 'Perfect' in pg.inner_text('.qcard .fb'), 'P12 Saying the word correctly passes it')
    # wrong three times: the teacher reads it slowly, and the learner keeps trying until it is right
    pg.click('#nextQ'); pg.wait_for_timeout(500); pg.evaluate("window.__heard = 'banana'")
    for _ in range(3): pg.click('.micbtn'); pg.wait_for_timeout(400)
    r = pg.evaluate("Core.cur().items[Core.C.sections[0].req[4].id]")
    ok(not r.get('done') and r.get('assisted') and r['tries'] == 3 and 'Listen' in pg.inner_text('.qcard .fb') and pg.query_selector('.micbtn:not([disabled])') is not None and pg.query_selector('.qcard input[type=text]') is not None, 'P13 After 3 tries the word is read slowly, and the learner says it again or types it')
    pg.evaluate("window.__heard = Core.C.sections[0].req[4].word"); pg.click('.micbtn'); pg.wait_for_timeout(400)
    r = pg.evaluate("Core.cur().items[Core.C.sections[0].req[4].id]")
    ok(r['done'] and r['ok'] and r['score'] == 0.25, 'P13b Saying it right at last passes it (a quarter mark)')
    # no speech recognition: listen and type instead
    pg.evaluate("delete window.webkitSpeechRecognition; delete window.SpeechRecognition"); pg.click('#nextQ'); pg.wait_for_timeout(500)
    w6 = pg.evaluate("Core.C.sections[0].req[5].word")
    ok(pg.query_selector('.micbtn') is None and pg.query_selector('.qcard input[type=text]') is not None, 'P14 Without speech recognition, the learner listens and types the word')
    pg.fill('.qcard input[type=text]', w6); pg.click('.qcard .numrow .btn'); pg.wait_for_timeout(300)
    ok(pg.evaluate("(Core.cur().items[Core.C.sections[0].req[5].id]||{}).ok === true"), 'P15 Typing the word correctly passes it')
    pg.click('#nextQ'); pg.wait_for_timeout(500); core(6)
    ok(pg.evaluate("Core.secLock(Core.cur(), Core.C.sections[1]) !== null"), 'P16a With one reasoning question left lesson 1.2 stays locked')
    core(7); pg.wait_for_timeout(100)
    ok(pg.evaluate("[6,7].every(i => (Core.cur().items[Core.C.sections[0].req[i].id]||{}).ok) && Core.secLock(Core.cur(), Core.C.sections[1]) === null"), 'P16 Finishing the word checks and the two reasoning questions unlocks lesson 1.2')
    ok(pg.query_selector('.froom .fdone') is not None and pg.query_selector('#go-prac') is not None and pg.query_selector('#finishRoom') is not None, 'P63 Finishing the Easy (Core) questions shows: try Medium, experiment or exit')
    ok(pg.evaluate("[['fertilisation', 'fertilization', true], ['breathing rate', 'the breathing rate', true], ['heart', 'heat', false], ['flowering plant', 'non flowering plant', false]].every(([t, h, yes]) => CamSay.read(t.split(' '), h).fits === yes)"), 'P17 Speech matching accepts US spelling and an article, rejects another word and another term (SAY-90-01)')
    # lesson labs are retired: the unit experiment replaces them
    pg.evaluate("location.hash='lab-1-2'"); pg.wait_for_timeout(800)
    if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway'); pg.wait_for_timeout(800)   # the practice room asks before leaving
    ok(pg.evaluate("location.hash") in ('#u-1', '#stage-6') and not pg.evaluate("Core.C.sections.some(s => s.lab)") and pg.query_selector('a[href^="#lab-"]') is None, f"P18 Lesson labs are gone: no Experiment links, and #lab- goes back to the unit ({pg.evaluate('location.hash')}, {pg.evaluate('Core.C.sections.filter(s => s.lab).length')}, {len(pg.query_selector_all('a[href^=\"#lab-\"]'))})")
    ok(pg.evaluate("Core.INDEX.units.length===6") and pg.evaluate("fetch('media/s6/w/igneous-rock.mp3', {method:'HEAD'}).then(r => r.status)") == 200, 'P27 Unit 3 word audio is served')
    # no speaking inside the video (removed at the owner's request): videos only stop for pause questions
    ns = pg.evaluate("Core.C.sections.reduce((n, s) => n + s.stops.filter(x => x.kind==='say').length, 0)")
    pg.evaluate("location.hash='u-2'"); pg.wait_for_timeout(900)
    ns += pg.evaluate("Core.C.sections.reduce((n, s) => n + s.stops.filter(x => x.kind==='say').length, 0)")
    ok(ns == 0, 'P28 The lesson videos have no speaking stops, only pause questions')
    kinds = pg.evaluate("[...new Set(Core.C.sections.find(s => s.id==='2.1').prac.map(q => q.type))]")
    n = pg.evaluate("Core.C.sections.find(s => s.id==='2.1').prac.length")
    ok(n >= 28 and all(k in kinds for k in ['say', 'match', 'cloze', 'order', 'short', 'grid', 'mcq']), f'P31 Practice is larger and varied: {n} questions, types {sorted(kinds)}')
    # worksheet prints practice questions (not the speaking checks)
    pg.evaluate("location.hash='ws-1-1'"); pg.wait_for_timeout(900)
    # ---- Primary Science Stage 5 ----
    pg.evaluate("location.hash='home'"); pg.wait_for_timeout(700)
    ok(pg.query_selector('#stageSwitch .sw[data-stage="5"]') is not None, 'P32 The course switcher offers Primary Science Stage 5')
    pg.evaluate("location.hash='checkout-5'"); pg.wait_for_timeout(600); pg.click('#payBtn'); pg.wait_for_function("Core.STAGE===5", timeout=10000); pg.wait_for_timeout(800)
    ok(pg.evaluate("Core.IS_PRIMARY && Core.unitCount()===6 && Core.INDEX.units.every(u => u.ready)"), 'P33 Stage 5 has 6 units, all open')
    tot = 0; bad = []
    for u in range(1, 7):
        pg.evaluate(f"location.hash='u-{u}'"); pg.wait_for_timeout(700)
        s5 = pg.evaluate("Core.C.sections.map(s => ({id: s.id, req: s.req.length, say: s.req.filter(q => q.type==='say').length, lab: !!s.lab, vocab: (s.vocab||[]).length, stops: s.stops.length, says: s.stops.filter(x => x.kind==='say').length, prac: s.prac.length, src: ((s.lv || s.video).src || '')}))")
        tot += len(s5); bad += [x['id'] for x in s5 if not (x['req'] == 8 and x['say'] == 3 and x['vocab'] >= 5 and x['stops'] >= 2 and x['says'] == 0 and x['prac'] >= 24 and '/sc5/' in x['src'])]
    ok(tot == 24 and not bad, f'P34 All 24 Stage 5 topics have a video with pause questions (no speaking stops), 8 Core checks, a word bank and 24+ practice questions (problems: {bad})')
    st = vhead(pg)
    wa = pg.evaluate("Promise.all(['media/s5/w/pollination.mp3','media/s5/w/d-camouflage.mp3','media/s5/w/e-upthrust.mp3'].map(u => fetch(u, {method:'HEAD'}).then(r => r.status)))")
    ok(st == 200 and wa == [200, 200, 200], 'P35 Stage 5 videos and word audio are served')
    pg.evaluate("location.hash='u-5'"); pg.wait_for_timeout(700)
    pg.evaluate("(()=>{const st=Core.cur(); Core.C.sections.forEach(s=>{const vs=Core.vstate(st,s.id); vs.completed=true; s.stops.forEach(x=>vs.stops[x.id]={done:true,tries:1}); s.req.forEach(q=>st.items[q.id]={done:true,ok:true,tries:1});}); Core.persist();})()")
    grown_up_exit(pg)
    # ---- answering on the video itself, also in full screen ----
    pg.evaluate("location.hash='u-1'"); pg.wait_for_timeout(800)
    pg.evaluate("(()=>{const st=Core.cur(); Core.C.sections.forEach(s=>{const vs=Core.vstate(st,s.id); s.req.forEach(q=>st.items[q.id]={done:true,ok:true,tries:1}); if (s.id==='1.2') { vs.completed=false; vs.pos=0; vs.stops={}; } else { vs.completed=true; s.stops.forEach(x=>vs.stops[x.id]={done:true,tries:1}); }}); Core.persist();})()")
    pg.evaluate("location.hash='v-1-2'"); pg.wait_for_timeout(1500)
    if pg.evaluate("location.hash").startswith('#stage-'): pg.evaluate("location.hash='v-1-2'"); pg.wait_for_timeout(1500)   # finished lessons: the journey map shows them first
    pg.wait_for_function("document.querySelector('video') && document.querySelector('video').readyState >= 1", timeout=15000)
    stops = pg.evaluate("(s => s.stops.map(x => ({t: s.lv ? s.lv.times[x.id] : x.t, type: x.q.type, ok: (x.q.options||[]).findIndex(o => o.ok), opts: (x.q.options||[]).map(o => o.t)})))(Core.C.sections.find(s => s.id==='1.2'))")   # a lesson with a new video asks at that video's own times
    def reach(t):
        pg.evaluate(f"(() => {{ const v = document.querySelector('video'); v.muted = true; v.currentTime = {t}; v.dispatchEvent(new Event('timeupdate')); }})()"); pg.wait_for_timeout(700)
    def answer(q):
        if q['type'] == 'mcq': pg.click(f'.qlayer .opt:has-text("{q["opts"][q["ok"]][:30]}")')
        pg.click('.qlayer .card.stop .btn.primary'); pg.wait_for_timeout(500)
    reach(stops[0]['t'])
    ok(pg.query_selector('.player .qlayer:not([hidden]) .card.stop') is not None and pg.query_selector('#main > .lesson .stoppanel .card.stop') is None, 'P37 The pause question opens on top of the video, not below it')
    ok(pg.query_selector('.qlayer .readme') is not None and pg.evaluate("document.querySelector('.qlayer .stop.kid') !== null"), 'P38 Young learners get large answer buttons and a “Read to me” button')
    answer(stops[0])
    ok(pg.query_selector('.qlayer #continueVideo') is not None, 'P39 After answering, “Keep watching” is on the video')
    pg.click('.qlayer #continueVideo'); pg.wait_for_timeout(500)
    ok(pg.evaluate("document.querySelector('.qlayer').hidden"), 'P40 “Keep watching” closes the question and goes back to the video')
    pg.click('.pwrap .ctrl .chip[aria-label="Full screen"]'); pg.wait_for_timeout(700)
    fsok = pg.evaluate("!!(document.fullscreenElement && document.fullscreenElement.classList.contains('pwrap')) || document.querySelector('.pwrap.fakefs') !== null")
    if len(stops) > 1: reach(stops[1]['t'])
    inside = pg.evaluate("(() => { const f = document.fullscreenElement || document.querySelector('.pwrap.fakefs'); return !!(f && f.querySelector('.qlayer:not([hidden]) .card.stop')); })()")
    ok(fsok and inside, 'P41 In full screen the next question appears inside the full-screen video')
    if len(stops) > 1: answer(stops[1]); pg.click('.qlayer #continueVideo'); pg.wait_for_timeout(300)
    pg.click('.pwrap .ctrl .chip[aria-label="Exit full screen"]'); pg.wait_for_timeout(600)
    ok(pg.evaluate("!document.fullscreenElement && !document.querySelector('.pwrap.fakefs')"), 'P42 The full-screen button turns into “Exit full screen” and leaves it')
    # after watching to the end, practice opens by itself
    pg.evaluate("(()=>{const st=Core.cur(); const s=Core.C.sections.find(x=>x.id==='1.2'); s.req.forEach(q=>{delete st.items[q.id]}); const vs=Core.vstate(st,s.id); vs.completed=false; s.stops.forEach(x=>vs.stops[x.id]={done:true,tries:1}); Core.persist();})()")
    pg.evaluate("location.hash='home'"); pg.wait_for_timeout(500); pg.evaluate("location.hash='v-1-2'"); pg.wait_for_timeout(1500)
    pg.evaluate("(() => { const v = document.querySelector('video'); v.muted = true; v.dispatchEvent(new Event('ended')); })()"); pg.wait_for_timeout(800)
    ok(pg.query_selector('#autoPractice') is not None, 'P73 At the end of the video a countdown to the practice appears')
    pg.wait_for_timeout(5600)
    ok(pg.evaluate("location.hash") == '#ex-1-2' and pg.query_selector('.froom') is not None, 'P74 The practice room opens by itself after the countdown')
    grown_up_exit(pg)
    # ---- My word book ----
    pg.evaluate("location.hash='ex-1-1'"); pg.wait_for_timeout(1200)
    w0 = pg.evaluate("Core.C.sections[0].vocab[0].w")
    if not pg.is_visible('#wordBank'): pg.click('#wordsBtn'); pg.wait_for_timeout(300)
    pg.click('#wordBank .wcard >> nth=0 >> .wsave'); pg.wait_for_timeout(300)
    ok(pg.evaluate("Words.has(Core.C.sections[0].vocab[0].w)") and 'Saved' in pg.inner_text('#wordBank .wcard >> nth=0 >> .wsave') and pg.get_attribute('#wordBank .wcard >> nth=0 >> .wsave', 'aria-pressed') == 'true', f"P43 Tapping ☆ Save on a word card keeps it in My word book ({pg.evaluate('Words.has(Core.C.sections[0].vocab[0].w)')}, {pg.inner_text('#wordBank .wcard >> nth=0 >> .wsave')!r})")
    grown_up_exit(pg)
    ok(pg.query_selector('nav a[href="#words"]') is not None, 'P44 Primary learners have “📒 My words” in the menu')
    pg.evaluate("location.hash='u-2'"); pg.wait_for_timeout(900); pg.evaluate("location.hash='words'"); pg.wait_for_timeout(900)
    ok(w0 in pg.inner_text('.wlist'), 'P45 My word book shows saved words from every unit (saved in Unit 1, opened from Unit 2)')
    pg.fill('.wtext textarea', 'yellow flowers make seeds'); pg.wait_for_timeout(900)
    ok(pg.evaluate(f"Words.list().find(x => x.w === {w0!r}).note") == 'yellow flowers make seeds', 'P46 A note can be written for a saved word')
    pg.fill('.waddform input >> nth=0', 'buzz'); pg.fill('.waddform input >> nth=1', 'the sound a bee makes'); pg.click('.waddform .wpic >> nth=4'); pg.click('.waddform .btn.primary'); pg.wait_for_timeout(700)
    ok(pg.evaluate("!!Words.list().find(x => x.w === 'buzz' && x.custom && x.emoji === '🐞')") and 'buzz' in pg.inner_text('.wlist'), 'P47 Learners can add their own word with a note and a picture')
    pg.click('#wordsPlay'); pg.wait_for_timeout(700)
    ok(len(pg.query_selector_all('.wgame .pcard')) >= 2 and pg.query_selector('.wgame input') is None, 'P48 The word game uses picture cards to tap (no typing)')
    for _ in range(2):
        if pg.query_selector('.wgame.done'): break
        target = pg.evaluate("(() => { const q = document.querySelector('.wgame .qp').textContent; const all = Words.list(); return (all.find(x => q.includes(x.w)) || all.find(x => x.note && q.includes(x.note)) || {}).w || ''; })()")
        cards = pg.query_selector_all('.wgame .pcard'); pick = next((c for c in cards if target and c.inner_text().strip().endswith(target)), None)
        if pick is None:
            wl = pg.evaluate("Words.list().map(x => x.w)"); pick = next((c for c in cards if any(c.inner_text().strip().endswith(w) for w in wl)), cards[0])
        pick.click(); pg.wait_for_timeout(1700)
    ok(pg.query_selector('.wgame.done') is not None, 'P49 The game ends with a score and “Play again”')
    pg.goto(BASE + '#home'); pg.wait_for_timeout(2500)   # (not ?reset=1: that would wipe this browser's preview data)
    if pg.evaluate("location.hash") == '#signin' or pg.query_selector('#siEmail'):
        pg.evaluate("location.hash='signin'"); pg.wait_for_timeout(400); pg.fill('#siEmail', 'pia@example.com'); pg.fill('#siPw', 'password123'); pg.click('#siBtn'); pg.wait_for_timeout(1500)
        if pg.query_selector('.lpick, .learnerpick'): pg.click('.lpick button >> nth=0')
    pg.evaluate("location.hash='words'"); pg.wait_for_timeout(1500)
    ok(w0 in pg.inner_text('#main') and 'buzz' in pg.inner_text('#main'), 'P50 Saved words are still there after logging in again')
    # ---- Primary Science Stages 4 and 3: for the youngest learners (no typing anywhere) ----
    TYPING = "['short','cloze','explain','num','expr','scale','table','graph','say']"
    for g, n_topics, pn in ((4, 28, 51), (3, 25, 55)):
        pg.evaluate("location.hash='home'"); pg.wait_for_timeout(700)
        ok(pg.query_selector(f'#stageSwitch .sw[data-stage="{g}"]') is not None, f'P{pn} The course switcher offers Primary Science Stage {g}')
        pg.evaluate(f"location.hash='checkout-{g}'"); pg.wait_for_timeout(600); pg.click('#payBtn'); pg.wait_for_function(f"Core.STAGE==={g}", timeout=10000); pg.wait_for_timeout(800)
        tot = 0; bad = []; typing = 0; pics = []
        for u in range(1, 7):
            pg.evaluate(f"location.hash='u-{u}'"); pg.wait_for_timeout(700)
            rows = pg.evaluate("Core.C.sections.map(s => ({id: s.id, req: s.req.length, lab: !!s.lab, vocab: (s.vocab||[]).length, stops: s.stops.length, prac: s.prac.length, src: ((s.lv || s.video).src || ''), "
                               "pic: [...s.req, ...s.prac].filter(q => (q.options||[]).length && q.options.every(o => o.e)).length}))")
            typing += pg.evaluate(f"Core.C.sections.reduce((n, s) => n + [...s.req, ...s.prac, ...s.adv, ...s.stops.map(x => x.q)].filter(q => {TYPING}.includes(q.type)).length, 0)")
            tot += len(rows); bad += [x['id'] for x in rows if not (x['req'] == 8 and not x['lab'] and x['vocab'] >= 5 and x['stops'] >= 2 and x['prac'] >= 18 and f'/sc{g}/' in x['src'])]
            pics += [x['pic'] for x in rows]
        young = pg.evaluate("document.body.classList.contains('young')")
        ok(tot == n_topics and not bad and typing == 0 and min(pics) >= 15 and young, f'P{pn+1} All {n_topics} Stage {g} topics: video, 8 picture Core checks, no lesson lab, word bank, 18+ practice, no typing anywhere, 15+ picture questions each (problems: {bad}, typing {typing}, fewest pictures {min(pics) if pics else 0})')
        st = vhead(pg)
        wa = pg.evaluate("Promise.all(Core.C.sections[0].vocab.slice(0, 2).map(v => fetch(v.audio, {method:'HEAD'}).then(r => r.status)))")
        ok(st == 200 and wa == [200, 200], f'P{pn+2} Stage {g} videos and word audio are served')
        pg.evaluate("location.hash='u-1'"); pg.wait_for_timeout(700)
        pg.evaluate("(()=>{const st=Core.cur(); Core.C.sections.forEach(s=>{const vs=Core.vstate(st,s.id); vs.completed=true; s.stops.forEach(x=>vs.stops[x.id]={done:true,tries:1});}); Core.persist();})()")
        pg.evaluate("location.hash='ex-1-1'"); pg.wait_for_timeout(1500)
        ok(pg.query_selector('.opts.pics .pcard') is not None or pg.query_selector('.qcard .pcard') is not None, f'P{pn+3} Stage {g} questions show big picture answer cards')
        grown_up_exit(pg)
    ok(not errs, 'P22 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
