"""The tap rooms of English Stages 1-2: how a child's reading is heard and checked (MIC-TWO-01, HEAR-END-01, SELF-SAID-01), and the one rule for every microphone of the site: it is given back when the learner leaves (MIC-LEAVE-01).
A stand-in recogniser answers what the test puts in window.__turn: { alts, err, never, slow, ask: how long the browser's own question stands, partial: the words so far }. An iPhone gives the microphone to one listener at a time.
__live: recognisers that listen now, __open: microphones that are open now, __wait: how long the browser asks before it opens one, __sound: what was played, __ear.end('aborted'): a phone call."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
IPHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1'
FAKE = """window.__turn = {}; window.__gum = 0; window.__with = 0; window.__open = 0;
window.__starts = 0; window.__live = 0; window.__wait = 0; window.__sound = [];
window.SpeechRecognition = class { constructor() { if (window.__turn.broken) throw new Error('no service'); }
  start() { const t = window.__turn; this.t = t; window.__ear = this; window.__starts++; window.__live++; if (window.__open) window.__with++;
    const end = why => { if (this.over) return; this.over = 1; window.__live--; const err = why || t.err; if (err) this.onerror && this.onerror({ error: err }); else if (t.alts) this.onresult && this.onresult({ results: [t.alts.map(x => ({ transcript: x }))] }); this.onend && this.onend(); };
    this.end = end; setTimeout(() => { if (this.over) return; this.onstart && this.onstart(); if (t.partial) this.onresult({ results: [[{ transcript: t.partial }]] }); if (!t.never && !t.slow) setTimeout(end, 200); }, t.ask || 0); }
  stop() { if (!this.t.never) setTimeout(this.end, 50); } abort() { if (this.over) return; this.over = 1; window.__live--; setTimeout(() => { this.onerror && this.onerror({ error: 'aborted' }); this.onend && this.onend(); }, this.t.late || 0); } };
if (window.__deaf) { delete window.SpeechRecognition; delete window.webkitSpeechRecognition; }
{ const P = HTMLMediaElement.prototype, f = P.play; P.play = function () { window.__sound.push(this.src.split('/').pop()); return f.apply(this, arguments); }; }
if (navigator.mediaDevices) { const g = navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices); navigator.mediaDevices.getUserMedia = async c => { window.__gum++; if (window.__wait) await new Promise(r => setTimeout(r, window.__wait)); return g(c).then(s => { window.__open++; s.getTracks().forEach(t => { const f = t.stop.bind(t); t.stop = () => { window.__open -= t.readyState === 'live'; f(); }; }); return s; }); }; }"""
def new(b, ua=None, js='', **kw):
    pg = b.new_page(**{'viewport': {'width': 390, 'height': 780} if ua else {'width': 1024, 'height': 720}, **({'user_agent': ua} if ua else {}), **kw}); pg.errs = []; pg.add_init_script(js + FAKE); pg.on('pageerror', lambda e: pg.errs.append(str(e))); return pg
def room(b, ua=None, js='', **kw):
    pg = new(b, ua, js, **kw)
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("(async()=>{ await Backend.signUp({email:'v'+Date.now()+'@example.com',password:'password123',name:'Kit Kid',birthYear:2019,grade:'Year 2',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.switchStage(22); })()")
    pg.wait_for_timeout(2500); pg.evaluate("location.hash='profile'"); pg.wait_for_timeout(1000); pg.click('#simAll'); pg.wait_for_timeout(600)
    pg.evaluate("Core.sec('1.0').grq.forEach(q => delete Core.cur().items[q.id]); location.hash='gr-1-0'"); pg.wait_for_selector('.tp-play'); pg.click('.tp-play'); pg.wait_for_timeout(400)
    k = pg.evaluate("Core.sec('1.0').grq.findIndex(q => /third of June/.test(q.tap.show))"); pg.click(f'.tp-nav .qn[data-q="{k}"]'); pg.wait_for_selector('.tp-mic'); pg.k = k; return pg
def guest(b, ua=IPHONE, course=22, js='', **kw):
    pg = new(b, ua, js, **kw); pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore'); pg.wait_for_timeout(500)
    pg.evaluate("async () => { await Core.switchStage(%d); Core.setGuestSec('1.1'); await Core.switchUnit(1); Core.startGuest(); location.hash = '#x'; }" % course)
    if course == 22: enter(pg)
    return pg
def enter(pg):   # the practice of lesson 1.1, at its first sentence to read aloud
    pg.evaluate("location.hash = '#ex-1-1'"); pg.wait_for_selector('.tp-play'); pg.click('.tp-play'); pg.wait_for_timeout(300); pg.at = reading(pg, 0)
def reading(pg, n):
    for i in range(n, pg.locator('.tp-nav .qn').count()):
        pg.click(f'.tp-nav .qn[data-q="{i}"]'); pg.wait_for_timeout(120)
        if pg.query_selector('.tp-mic'): return i
own = "(() => { const s = document.querySelector('.tp-star'); return !s.hidden && s.dataset.self === '1'; })()"
kept = "(() => { const t = document.querySelector('.tp-words').textContent.replace(/\\s+/g, ' ').trim(), q = Object.values(Core.sec('1.1')).filter(Array.isArray).flat().find(q => q && q.tap && q.tap.part === 'speak' && q.tap.show === t), r = Core.cur().items[q.id] || {}; return [!!r.done, r.self === undefined ? null : r.self]; })()"
LINE = "document.querySelector('.tp-words').textContent.replace(/\\s+/g, ' ').trim()"
def say(pg, turn, wait=900): pg.evaluate("t => { window.__turn = t; }", turn); pg.click('.tp-mic'); pg.wait_for_timeout(wait)
item = "(k => { const q = Core.sec('1.0').grq[k], r = Core.cur().items[q.id] || {}; return [!!r.done, r.self === undefined ? null : r.self, r.tries || 0]; })"
miss = "[...document.querySelectorAll('.tp-words span.miss')].map(x => x.textContent).join(' ')"
def practice(b, ua=None, js='', **kw):   # an account in the practice of English 2, lesson 1.1, nothing done yet
    pg = room(b, ua, js, **kw); pg.click('.tp-tools .tp-x'); pg.wait_for_timeout(300); pg.evaluate("window.__L = Core.sec('1.1').req; __L.forEach(q => delete Core.cur().items[q.id]); location.hash = '#ex-1-1'"); pg.wait_for_selector('.tp-play'); pg.click('.tp-play'); pg.wait_for_timeout(300); return pg
def card(pg, part, L='__L', n=0): i = pg.evaluate(f"{L}.map((q, i) => q.tap.part === '{part}' ? i : -1).filter(i => i >= 0)[{n}]"); pg.click(f'.tp-nav .qn[data-q="{i}"]'); pg.wait_for_timeout(300); return i
def tap(pg, i, right, L='__L'): pg.evaluate(f"([i, r]) => document.querySelectorAll('.opts > .opt')[{L}[i].options.findIndex(o => !!o.ok === r)].click()", [i, right])   # the balloons float: no click by place
def account(b, course, by, at='1-1'):   # an account in the practice of one lesson
    pg = new(b); pg.goto(BASE + '?reset=1#home'); pg.wait_for_function('window.Backend && window.Core && Core.C'); pg.evaluate("async ([g, by, at]) => { await Backend.signUp({ email: 'm@example.com', password: 'password123', name: 'Kit Kid', birthYear: by, grade: 'Year 5', country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); await Core.switchStage(g); await Core.switchUnit(+at[0]); Core.vstate(Core.cur(), at.replace('-', '.')).completed = true; location.hash = '#ex-' + at; }", [course, by, at]); pg.wait_for_selector('.fqs .fq, .tp-play'); return pg
def find(pg, sel):   # the first question of the lesson with this microphone
    for i in range(pg.locator('.fqs .fq').count()):
        if pg.query_selector(sel): break
        pg.click(f'.fqs .fq >> nth={i}'); pg.wait_for_timeout(120)
    return pg.evaluate("[...document.querySelectorAll('.fqs .fq')].findIndex(x => x.classList.contains('cur'))")
mics = '[__live, __open]'; own_voice = "__sound.some(x => /^[0-9a-f-]{36}$/.test(x))"
hide = "h => { Object.defineProperty(document, 'hidden', { configurable: true, get: () => h }); document.dispatchEvent(new Event('visibilitychange')); }"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--autoplay-policy=no-user-gesture-required'])
    pg = room(b, IPHONE); st = lambda: pg.inner_text('.tp-state')
    say(pg, {'alts': ['June of third the on is birthday my']}); m = pg.evaluate(miss)
    ok(len(m.split()) >= 6 and pg.is_hidden('.tp-star') and not pg.evaluate(item, pg.k)[0], f'V1 The words in the wrong order are no sentence (red: {m})'); pg.wait_for_timeout(2600)
    say(pg, {'alts': ['my birthday is on 3 July']}); m = pg.evaluate(miss)
    ok(m == 'June.' and '3 July' in st(), f'V2 Another month is refused, and the room says what it heard (red: {m}; {st()})'); pg.wait_for_timeout(2600)
    say(pg, {}, 700); a = st(); pg.wait_for_timeout(2200); say(pg, {'err': 'no-speech'}, 700); pg.wait_for_timeout(2200); say(pg, {}, 700)
    ok('say it again' in a and 'can’t hear you' in st() and 'grown-up' in st() and pg.is_hidden('.tp-star'), f'V3 Silence opens no star, however often (SAY-90-01); the third time a grown-up is asked to look at the microphone ({st()})')
    pg.wait_for_timeout(2200); say(pg, {'alts': ['my birthday was on the first of May', 'My birthday is on 3 June']}, 1500)
    ok(pg.evaluate(item, pg.k)[:2] == [True, False], f'V4 "My birthday is on 3 June", as a phone writes it, is right and counts as heard {pg.evaluate(item, pg.k)}')
    ok(pg.evaluate('__with') == 0 and pg.evaluate('__gum') == 0, 'V5 On an iPhone nothing records while the reading is checked')
    ok(not pg.errs, 'V5b No page errors ' + '; '.join(pg.errs[:2])); pg.close()

    for err, words in (('network', 'needs the internet'), ('audio-capture', 'No microphone'), ('service-not-allowed', 'not available here'), ('not-allowed', 'switched off')):
        pg = room(b, IPHONE); say(pg, {'err': err}, 700); t = pg.inner_text('.tp-state')
        ok(words in t and pg.is_visible('.tp-star'), f'V6 {err}: the reason and the star ({t})')
    pg.click('.tp-star'); pg.wait_for_timeout(700)
    ok(pg.evaluate(item, pg.k)[:2] == [True, True], f'V7 The star of the child\'s own word is kept as such {pg.evaluate(item, pg.k)}'); pg.close()

    pg = room(b, IPHONE); pg.evaluate("window.__turn = { slow: 1, alts: ['my birthday is on the 3rd of June'] }"); pg.click('.tp-mic'); pg.wait_for_timeout(1500)
    on = pg.query_selector('.tp-mic.on') is not None and 'Listening' in pg.inner_text('.tp-state'); then = pg.evaluate("(document.querySelector('.tp-mic').click(), document.querySelector('.tp-state').textContent)"); pg.wait_for_timeout(900)
    ok(on and 'Checking' in then and pg.evaluate(item, pg.k)[0], 'V8 A second tap ends the listening, the room says that it is checking, and what was said counts'); pg.close()

    pg = room(b, IPHONE); pg.evaluate("window.__turn = { never: 1 }"); pg.click('.tp-mic'); pg.wait_for_timeout(1500); pg.click('.tp-nav .qnav:last-child' if pg.k == 0 else '.tp-nav .qn[data-q="0"]'); pg.wait_for_timeout(500); pg.click(f'.tp-nav .qn[data-q="{pg.k}"]'); pg.wait_for_timeout(500)
    say(pg, {'alts': ['my birthday is on the third of June']}, 1200); ok(pg.evaluate(item, pg.k)[0], 'V9 A turn that was left does not block the next one')
    pg.close(); pg = room(b, IPHONE); pg.evaluate("window.__turn = { never: 1 }"); pg.click('.tp-mic'); pg.wait_for_timeout(15500); t = pg.inner_text('.tp-state')
    ok('does not answer' in t and pg.is_visible('.tp-star') and pg.query_selector('.tp-mic.on') is None, f'V10 A recogniser that never answers is given up ({t})'); pg.close()

    pg = room(b, IPHONE); pg.evaluate("window.__turn = { ask: 12000, alts: ['my birthday is on the third of June'] }"); pg.click('.tp-mic'); pg.wait_for_timeout(1500); early = pg.inner_text('.tp-state'), pg.query_selector('.tp-mic.on') is None; pg.wait_for_timeout(12000)
    ok('Get ready' in early[0] and early[1] and pg.evaluate(item, pg.k)[0], f'V14 The browser asks about the microphone for twelve seconds: the room does not say that it listens yet, and the reading counts afterwards ({early[0]})'); pg.close()

    pg = room(b); say(pg, {'alts': ['banana']}, 1200); ok(pg.is_visible('.tp-me'), 'V11 On a computer the child can still hear the own voice'); pg.wait_for_timeout(2600)
    say(pg, {}, 700); g = pg.evaluate('__gum'); pg.wait_for_timeout(2200); say(pg, {'alts': ['my birthday is on the third of June']}, 1500)
    ok(pg.evaluate('__gum') == g and pg.evaluate(item, pg.k)[0], 'V12 A turn without words while recording: the next one listens alone'); ok(not pg.errs, 'V13 No page errors ' + '; '.join(pg.errs[:2]))
    pg.close()

    # a visitor is asked on the card itself, and the yes starts the listening (MIC-ASK-01)
    pg = guest(b); pg.evaluate("window.__turn = { slow: 1 }"); pg.click('.tp-mic'); pg.wait_for_timeout(500); d = pg.query_selector('.modal-bg'); t = d.inner_text() if d else ''
    ok('Before the microphone opens' in t and 'Google, Apple or Microsoft' in t and pg.evaluate('__starts') == 0, f'V15 A visitor who taps the microphone is asked on the card, and nothing listens before the yes ({" ".join(t.split())[:60]})')
    if d: pg.click('.modal-bg button:has-text("Without the microphone")'); pg.wait_for_timeout(300)
    first = pg.evaluate(own); pg.wait_for_timeout(300); n2 = reading(pg, pg.at + 1); ok(first and pg.evaluate(own) and pg.evaluate('__starts') == 0, 'V16 After a no the child goes on with the star, on this card and on the next one')
    w = pg.evaluate(LINE); pg.evaluate("t => { window.__turn = { alts: [t] }; }", w); pg.click('.tp-mic'); pg.wait_for_timeout(400); y = pg.query_selector('.modal-bg button:has-text("A parent says yes")')
    if y: y.click()
    pg.wait_for_timeout(250); k = pg.evaluate(kept) if pg.query_selector('.tp-words') else None; pg.wait_for_timeout(500)
    ok(pg.evaluate('__starts') == 1 and k == [True, False], f'V17 The next tap asks again; a yes starts the listening at once, and the reading counts as heard {k}'); ok(not pg.errs, 'V17b No page errors ' + '; '.join(pg.errs[:2])); pg.close()
    pg = guest(b); pg.click('.tp-mic'); pg.wait_for_timeout(400); x = pg.query_selector('.modal-bg .mclose')
    if x: x.click()
    pg.wait_for_timeout(300); closed = pg.evaluate(own); pg.evaluate("CamMic.yes(); location.hash = '#u-1'"); pg.wait_for_timeout(700); enter(pg); w = pg.evaluate(LINE); say(pg, {'alts': [w]}, 450); k = pg.evaluate(kept)
    ok(closed and k == [True, False] and not pg.query_selector('.modal-bg'), f'V18 The window closed is a no; the yes given later on the speaking card counts here too, without loading the page again {k}'); pg.close()

    # the same window for the other microphones that a visitor can reach: Say the word (Science 5) and Listen and repeat (ESL 3)
    for course, sel, press in ((5, '.micbtn', '.micbtn'), (23, '.lrseg', '.lrseg .sy-mic')):
        pg = guest(b, None, course); pg.evaluate("location.hash = '#ex-1-1'"); pg.wait_for_selector('.fqs .fq')
        for i in range(pg.locator('.fqs .fq').count()):
            if pg.query_selector(sel): break
            pg.click(f'.fqs .fq >> nth={i}'); pg.wait_for_timeout(120)
        pg.evaluate("window.__turn = { alts: [document.querySelector('.sayword, .lrseg .sy-text').textContent] }; document.querySelectorAll('.lrseg .ra').forEach(x => { x.hidden = false; })"); pg.click(press); pg.wait_for_timeout(400); d = pg.query_selector('.modal-bg') is not None and pg.evaluate('__starts + __gum') == 0
        pg.click('.modal-bg button:has-text("A parent says yes")') if d else None; pg.wait_for_timeout(700); t = pg.inner_text('.qcard')
        ok(d and pg.evaluate('__starts + __gum') == 1 and ('You said it clearly' in t or '100%' in t) and not pg.errs, f'V24 course {course}: the visitor is asked first, and the yes starts it at once'); pg.close()

    asked = lambda: (pg.evaluate("location.hash = '#ex-1-1'"), pg.wait_for_selector('.fqs .fq'), find(pg, '.micbtn'), pg.click('.micbtn'), pg.wait_for_selector('.modal-bg')); now = '[__starts, __gum, CamMic.ok()]'
    pg = guest(b, None, 5); asked(); pg.evaluate("location.hash = '#u-1'"); pg.wait_for_timeout(700); a = pg.query_selector('.modal-bg') is None, pg.evaluate(now); asked(); pg.evaluate(hide, True); pg.evaluate(hide, False); pg.click('.modal-bg button:has-text("A parent says yes")'); pg.wait_for_timeout(400); z = pg.evaluate(now), pg.query_selector('.micbtn.on') is None; pg.click('.micbtn'); pg.wait_for_timeout(400)
    ok(a == (True, [0, 0, False]) and z == ([0, 0, True], True) and pg.evaluate('__starts') == 1 and not pg.errs, f'V24b The lesson left while the question stands: it goes with the page, and the next microphone asks again. The tab hidden meanwhile: the yes opens nothing by itself, the next tap does {a, z} {pg.errs[:2]}'); pg.close()

    # whatever ends the listening gives the card back (MIC-CUT-01)
    pg = room(b, IPHONE); st = lambda: pg.inner_text('.tp-state'); pg.evaluate("window.__turn = { never: 1, late: 400 }"); pg.click('.tp-mic'); pg.wait_for_timeout(500); on = 'Listening' in st(); pg.click('.spk.tv'); pg.wait_for_selector('.tp-ov'); pg.wait_for_timeout(300); pg.click('.tp-ov .tp-x')
    ok(on and st() == '' and pg.query_selector('.tp-mic.on') is None, f'V19 The grammar video opened while the room listens: the line and the red button are gone when it closes ({st()})')
    say(pg, {'slow': 1, 'alts': ['my birthday is on the third of June']}, 700); on = pg.query_selector('.tp-mic.on') is not None and 'Listening' in st(); pg.click('.tp-mic'); pg.wait_for_timeout(700)
    ok(on and pg.evaluate(item, pg.k)[:2] == [True, False], f'V20 The next try listens at once, the late end of the first one does not stop it, and the reading is kept {pg.evaluate(item, pg.k)}'); ok(not pg.errs, 'V20b No page errors ' + '; '.join(pg.errs[:2])); pg.close()
    pg = room(b, IPHONE); say(pg, {'broken': 1}, 600); t = pg.inner_text('.tp-state'); ok('Get ready' not in t and 'tap the star' in t and pg.evaluate(own), f'V21 A recogniser that cannot be made: the room says so and shows the star ({t})'); pg.close()
    pg = room(b, IPHONE, "Object.defineProperty(navigator, 'mediaDevices', { get: () => undefined });"); vis = pg.is_visible('.tp-star'); pg.click('.tp-star') if vis else None; pg.wait_for_timeout(500)
    ok(vis and pg.evaluate(item, pg.k)[:2] == [True, True], f'V22 No microphone at all: the star tapped before any listening is the child\'s own word {pg.evaluate(item, pg.k)}'); pg.close()
    pg = room(b, IPHONE); sw = "on => { const M = Core.may; window.__may = window.__may || M; Core.may = k => k === 'voice' ? on : window.__may(k); }"; pg.evaluate(sw, False); say(pg, {'alts': ['my birthday is on the third of June']}, 600); off = pg.evaluate(own), pg.evaluate('__starts'), pg.query_selector('.modal-bg') is None
    pg.evaluate(sw, True); say(pg, {'alts': ['my birthday is on the third of June']}, 900); ok(off == (True, 0, True) and pg.evaluate(item, pg.k)[:2] == [True, False], f'V23 In an account the family decides in Settings: no window here, and once it is on the room listens without a new page {off} {pg.evaluate(item, pg.k)}'); pg.close()

    # the second tap of a hurried finger is no answer to the window that opens under it; the keyboard may answer at once (MIC-TAP-01)
    for w, h in ((390, 664), (360, 612)):
        pg = guest(b, has_touch=True, viewport={'width': w, 'height': h}); r = pg.locator('.tp-mic').bounding_box(); at = r['x'] + r['width'] / 2, r['y'] + r['height'] / 2; pg.evaluate("window.__turn = { slow: 1 }"); pg.touchscreen.tap(*at); pg.wait_for_timeout(180); pg.touchscreen.tap(*at); pg.wait_for_timeout(150)
        x = pg.query_selector('.modal-bg') is not None, pg.evaluate('[CamMic.ok(), __starts]'); pg.wait_for_timeout(300); y = pg.query_selector('.modal-bg button:has-text("A parent says yes")'); y.click() if y else None; pg.wait_for_timeout(300)
        ok(x == (True, [False, 0]) and pg.evaluate('[CamMic.ok(), __starts]') == [True, 1], f'V25 {w} x {h}: two quick taps on the microphone only open the window; the yes is a tap of its own {x}'); pg.close()
    pg = guest(b); pg.focus('.tp-mic'); pg.keyboard.press('Enter'); a = pg.query_selector('.modal-bg') is not None; pg.keyboard.press('Escape'); ok(a and pg.query_selector('.modal-bg') is None, 'V25b The keyboard closes a new window at once'); pg.close()
    # nor does it end the turn that has just begun: the second of two quick taps on the microphone itself is no second tap, a later one is (MIC-TAP-02)
    def quick(sel): pg.locator(sel).first.evaluate('e => { e.click(); setTimeout(() => e.click(), 120); }'); pg.wait_for_timeout(500)
    for name, start, mic, text, done in (('the tap room', lambda: room(b, IPHONE), '.tp-mic', LINE, lambda: pg.evaluate(item, pg.k)[0]), ('Say the word', lambda: account(b, 5, 2015), '.micbtn', "document.querySelector('.sayword').textContent", lambda: 'You said it clearly' in pg.inner_text('.qcard'))):
        pg = start(); find(pg, mic); pg.evaluate("t => { window.__turn = { slow: 1, alts: [t] }; }", pg.evaluate(text)); quick(mic); a = pg.evaluate(mics), pg.query_selector(mic + '.on') is not None, 'Checking' in pg.inner_text('body'), done(); pg.click(mic) if a[1] else None; pg.wait_for_timeout(500)
        ok(a == ([1, 0], True, False, False) and done() and not pg.errs, f'V25c {name}: two quick taps on the microphone are one, it goes on listening; a tap after that ends the turn and what was said counts {a} {pg.errs[:2]}'); pg.close()

    # whatever interrupts a card gives it back alive, not only the listening (CARD-DEAD-01)
    pg = room(b); G = "Core.sec('1.0').grq"; i = card(pg, 'gram', G); tap(pg, i, False, G); pg.wait_for_timeout(300); pg.click('.spk.tv'); pg.wait_for_timeout(500); pg.click('.tp-ov .tp-x'); pg.wait_for_timeout(200); tap(pg, i, True, G); pg.wait_for_timeout(300)
    ok(pg.query_selector('.opt.yes') is not None, 'V26 A wrong balloon, the film opened at once and closed: the right balloon is taken'); j = card(pg, 'gram', G, 1); tap(pg, j, True, G); pg.wait_for_timeout(300); pg.click('.spk.tv'); pg.wait_for_timeout(500); pg.click('.tp-ov .tp-x'); pg.wait_for_timeout(200); tap(pg, j, True, G); pg.wait_for_timeout(4500)
    ok(pg.evaluate("+document.querySelector('.tp-nav .qn.on').dataset.q") == j + 1, 'V26b The film opened after the right balloon: the next tap goes on to the next question'); pg.close()
    pg = practice(b); i = card(pg, 'listen'); pg.wait_for_timeout(3000); tap(pg, i, False); pg.wait_for_timeout(300); pg.click('.spk.bk'); pg.wait_for_timeout(500); tap(pg, i, True); pg.wait_for_timeout(300); a = pg.query_selector('.opt.yes') is not None
    i = card(pg, 'spell'); pg.wait_for_timeout(200); w = pg.evaluate('i => __L[i].tap.show.toLowerCase()', i)
    for c in w.replace(' ', ''): pg.evaluate("c => document.querySelector(`.tile[data-c='${c}']:not([disabled])`).click()", c)
    pg.wait_for_timeout(300); pg.evaluate('history.back()'); pg.wait_for_timeout(400); pg.click('#keepGoing'); pg.wait_for_timeout(200); pg.evaluate("document.querySelector('.tile:not([disabled])').click()"); pg.wait_for_timeout(4500)
    ok(a and pg.evaluate("+document.querySelector('.tp-nav .qn.on').dataset.q") == i + 1, f'V26c A wrong picture and the recording button; Back after a finished word: both cards go on ({w})'); ok(not pg.errs, 'V26d No page errors ' + '; '.join(pg.errs[:2])); pg.close()

    # one listener at a time, a second tap ends it, and whoever leaves takes the microphone along: nothing is counted or played after that (MIC-LEAVE-01)
    pg = practice(b, js='window.__deaf = 1;'); i = card(pg, 'speak'); pg.click('.tp-mic'); pg.wait_for_timeout(500); a = pg.evaluate('__open'); pg.click('.tp-mic'); pg.wait_for_timeout(400); z = pg.evaluate('__open'), pg.is_visible('.tp-star'), pg.evaluate(own_voice)
    ok(a == 1 and z == (0, True, True), f'V27 A browser without a recogniser: the second tap ends the recording, the child hears it, the star is there {a, z}')
    j = card(pg, 'speak', n=1); pg.evaluate('__sound = []'); pg.click('.tp-mic'); pg.wait_for_timeout(500); card(pg, 'speak', n=2); a = pg.evaluate('__open'); pg.wait_for_timeout(4300); z = pg.is_visible('.tp-star'), pg.is_visible('.tp-me'), pg.evaluate(own_voice)
    ok(a == 0 and z == (False, False, False), f'V27b Another sentence while it records: the microphone is given back, and no star for a sentence nobody has said {a, z}')
    pg.click('.tp-mic'); pg.wait_for_timeout(500); pg.click('.tp-tools .tp-x'); pg.wait_for_timeout(1500); ok(pg.evaluate('[__open, ' + own_voice + ']') == [0, False] and not pg.errs, f"V27c The room closed while it records: nothing is played on the next page {pg.evaluate('[__open, ' + own_voice + ']')} {pg.errs[:2]}"); pg.close()
    pg = guest(b, None, js='window.__deaf = 1;'); pg.click('.tp-mic'); pg.click('.modal-bg button:has-text("Without the microphone")'); pg.wait_for_timeout(300); ok('switched off' in pg.inner_text('.tp-state') and pg.evaluate(own), f"V27d The no of a visitor: the reason is said here too ({pg.inner_text('.tp-state')})"); pg.close()
    for way in ('another card', 'the room closed'):
        pg = room(b); pg.evaluate("window.__wait = 1500; window.__turn = { slow: 1, alts: ['my birthday is on the third of June'] }"); pg.click('.tp-mic'); pg.wait_for_timeout(300); pg.click(f'.tp-nav .qn[data-q="{pg.k + 1}"]' if way == 'another card' else '.tp-tools .tp-x'); pg.wait_for_timeout(2200)
        ok(pg.evaluate('[__gum, __live, __open]') == [1, 0, 0], f"V28 A computer asks for the microphone, {way}, then the yes: it is closed again and nobody listens {pg.evaluate('[__gum, __live, __open]')}"); pg.close()
    pg = room(b); pg.evaluate("window.__wait = 1500"); pg.click('.tp-mic'); pg.wait_for_timeout(500); pg.click('.tp-mic'); pg.wait_for_timeout(300); a = pg.inner_text('.tp-state'); pg.wait_for_timeout(1600); pg.evaluate("window.__wait = 0"); say(pg, {'alts': ['my birthday is on the third of June']}, 1200)
    ok(a == '' and pg.evaluate(item, pg.k)[0], f'V28b A second tap while the browser asks ends the turn as well, and the next one works ({a})'); pg.close()
    pg = room(b, js="window.MediaRecorder = class { constructor() { throw new Error('none'); } };"); say(pg, {'alts': ['my birthday is on the third of June']}, 1200); ok(pg.evaluate(mics) == [0, 0] and pg.evaluate(item, pg.k)[0], f'V28c A recorder that cannot be made: the microphone is given back, the reading counts {pg.evaluate(mics)}'); pg.close()

    for ua, name in ((None, 'a computer'), (IPHONE, 'an iPhone')):   # a hidden tab, a call
        pg = room(b, ua); pg.evaluate("window.__turn = { slow: 1, partial: 'my birthday is' }"); green = "document.querySelectorAll('.tp-words span.ok').length"; pg.click('.tp-mic'); pg.wait_for_timeout(600); a = pg.evaluate(mics); live = pg.evaluate(green), 'my birthday is' in pg.inner_text('.tp-state'); pg.evaluate(hide, True); pg.wait_for_timeout(300); z = pg.evaluate(mics), pg.inner_text('.tp-state'), pg.query_selector('.tp-mic.on') is None, pg.evaluate(miss); live += (pg.evaluate(green),); pg.evaluate(hide, False)
        ok(live == (3, True, 0), f'V29b {name}: the words turn green while the child says them, and the line shows what was heard; a turn cut short leaves none of it {live}')
        pg.evaluate("window.__turn = { slow: 1, partial: 'my birthday is' }"); pg.click('.tp-mic'); pg.wait_for_timeout(500); pg.evaluate("__ear.end('aborted')"); pg.wait_for_timeout(400); c = pg.evaluate(miss), pg.evaluate(item, pg.k)[2]; pg.wait_for_timeout(2200)
        say(pg, {'alts': ['my birthday is on the third of June']}, 1200); r = pg.evaluate("k => Core.cur().items[Core.sec('1.0').grq[k].id]", pg.k)
        ok(a == [1, 0 if ua else 1] and z == ([0, 0], '', True, ''), f'V29 {name}: the tab hidden while it listens ends the turn, nothing is marked, the card is ready {a, z}'); ok(c == ('', 0) and r.get('score') == 1, f'V30 {name}: a call in the middle of the sentence is no try: the next reading has the whole star {c, r}'); pg.close()

    pg = practice(b, IPHONE); i = card(pg, 'speak')   # Back asks first; the second time works like the first (BACK-TWICE-01)
    for turn in (1, 2):
        pg.evaluate("window.__turn = { slow: 1, alts: ['x'] }"); pg.click('.tp-mic'); pg.wait_for_timeout(500); a = pg.evaluate(mics); pg.evaluate('history.back()'); pg.wait_for_selector('#keepGoing'); pg.wait_for_timeout(100); z = pg.evaluate(mics), pg.inner_text('.tp-state'), pg.query_selector('.tp-mic.on') is None
        ok(a == [1, 0] and z == ([0, 0], '', True), f'V31 Back no. {turn} while the room listens: the question stands, nobody listens, the card is ready {a, z}')
        if turn == 1: pg.click('#keepGoing'); pg.wait_for_timeout(200)
    pg.click('#keepGoing'); say(pg, {'alts': [pg.evaluate(LINE)]}, 250); pg.evaluate('history.back()'); pg.wait_for_selector('#leaveAnyway'); pg.evaluate('__sound = []'); pg.click('#leaveAnyway'); pg.wait_for_timeout(5000); n = pg.evaluate("__sound.filter(x => /mp3$/.test(x))")
    ok(pg.evaluate('location.hash') != '#ex-1-1' and n == [] and not pg.errs, f'V31b Left for good at the third Back: the closed room says nothing more {n} {pg.errs[:2]}'); pg.close()

    pg = room(b, 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36', has_touch=True, is_mobile=True, viewport={'width': 1280, 'height': 800}); say(pg, {'alts': ['my birthday is on the third of June']}, 900)
    ok(pg.evaluate('[__with, __gum]') == [0, 0] and pg.evaluate(item, pg.k)[0], f"V32 A tablet that shows the site as a computer does: no recorder beside the recogniser {pg.evaluate('[__with, __gum]')}"); pg.close()

    pg = account(b, 21, 2019, '3-4'); pg.click('.tp-play'); pg.wait_for_timeout(300); pg.evaluate("window.__L = Core.sec('3.4').req")   # another word in the place of a little one (WORD-SWAP-01)
    i = pg.evaluate("__L.findIndex(q => q.tap.show === 'The duck is on the table.')"); pg.click(f'.tp-nav .qn[data-q="{i}"]'); pg.wait_for_timeout(300); say(pg, {'alts': ['the duck is under the table', 'the duck is in the table']}, 700); a = pg.evaluate(miss), pg.query_selector('.tp-star.yes') is None; pg.wait_for_timeout(2500); say(pg, {'alts': ['the duck is under the table', 'the duck is on the cable']}, 700); c = pg.evaluate(miss), pg.query_selector('.tp-star.yes') is None; pg.wait_for_timeout(2500); say(pg, {'alts': ['cable', 'table']}, 700)
    ok(a == ('on', True) and c == ('', False) and pg.evaluate("i => Core.cur().items[__L[i].id].score", i) == .5, f'V33 "under" is not "on": the word is red and there is no star. What was right stays green, so the next reading only has to bring the red word {a, c}'); pg.close()

    # nine words in ten let the learner go on (SAY-90-01). English 1 and 2: the red word may be said alone; after five readings with most of it right a grown-up may open the star, after five of another sentence nobody
    pg = practice(b, IPHONE); i = card(pg, 'speak'); W = pg.evaluate(LINE).split(); st = lambda: pg.inner_text('.tp-state'); got = lambda: pg.evaluate('i => { const r = Core.cur().items[__L[i].id] || {}; return [!!r.done, r.self === undefined ? null : r.self, r.tries || 0]; }', i)
    say(pg, {'alts': [' '.join(W[:-1]) + ' zebra']}, 700); a = pg.evaluate(miss), pg.is_hidden('.tp-star'), got()[0]; pg.wait_for_timeout(3000); say(pg, {'alts': [W[-1]]}, 700)
    ok(a == (W[-1], True, False) and got()[:2] == [True, False], f'V38 {" ".join(W)!r}: one wrong word opens nothing; the red word said alone is enough {a, got()}')
    for n, (name, reading_, opens) in enumerate((('four words right, one never', lambda w: ' '.join(w[:-1]) + ' zebra', True), ('another sentence', lambda w: 'blah blah blah', False))):
        i = card(pg, 'speak', n=n + 1); W = pg.evaluate(LINE).split(); seen = []
        for k in range(5): say(pg, {'alts': [reading_(W)]}, 500); seen.append(pg.is_visible('.tp-star')); pg.wait_for_timeout(3300)
        t = st(); pg.click('.tp-star') if seen[-1] else None; pg.wait_for_timeout(500)
        ok(seen == [False] * 4 + [opens] and ('grown-up' in t) == opens and got()[:2] == ([True, True] if opens else [False, None]), f'V38b Five times {name}: {"a grown-up may tap the star, and it is kept as such" if opens else "no star"} {seen, got()} ({t})')
    ok(not pg.errs, 'V38c No page errors ' + '; '.join(pg.errs[:2])); pg.close()

    # Science 5: the same letters or the same sound; after three tries the word may be typed, nine letters in ten right
    pg = account(b, 5, 2015); find(pg, '.micbtn'); w = pg.inner_text('.sayword'); fb = lambda: pg.inner_text('.qcard .fb'); box = '.qcard input[type=text]'; say_ = lambda *h: (pg.evaluate("h => { window.__turn = { alts: h }; }", list(h)), pg.click('.micbtn'), pg.wait_for_timeout(700))
    say_('big ' + w); a = fb(); say_(w[:-1]); pg.wait_for_timeout(100); c = pg.query_selector(box) is None; say_('window'); z = pg.query_selector(box) is not None, pg.query_selector('.micbtn:not([disabled])') is not None
    pg.fill(box, w[:-2]); pg.click('.qcard .numrow >> text=Check'); pg.wait_for_timeout(300); no = fb(); pg.fill(box, w.upper()); pg.click('.qcard .numrow >> text=Check'); pg.wait_for_timeout(300)
    ok('I heard' in a and c and z == (True, True) and 'listen' in no.lower() and 'you said it' in fb() and not pg.errs, f'V39 Say the word, {w!r}: another word beside it or a letter less is not right; after the third try it may be typed, and only the right word counts {a, no, fb()} {pg.errs[:2]}'); pg.close()

    # Listen and repeat (English 3 to 9): the sentence opens with the recording, the question with nine words in ten (SAY-90-01)
    seg = lambda k=0: f'.lrseg >> nth={k}'; part = lambda k=0: pg.evaluate("k => { const s = document.querySelectorAll('.lrseg')[k], v = e => !!e && e.getClientRects().length > 0; return [v(s.querySelector('.sy-text')), v(s.querySelector('.sy-mic')), v(s.querySelector('.ra-keys')), v(s.querySelector('input[aria-label]'))]; }", k); red = lambda k=0: pg.evaluate("k => [...document.querySelectorAll('.lrseg')[k].querySelectorAll('.sy-text .no')].map(x => x.textContent).join(' ')", k)
    hear = lambda k=0: (pg.click(f'{seg(k)} >> .lstn-play'), pg.wait_for_timeout(300)); aloud = lambda t, k=0, wait=700: (pg.evaluate("t => { window.__turn = t; }", t), pg.click(f'{seg(k)} >> .sy-mic'), pg.wait_for_timeout(wait)); words = lambda k=0: pg.evaluate("k => document.querySelectorAll('.lrseg')[k].querySelector('.sy-text').textContent.replace(/\\s+/g, ' ').trim()", k).split(); result = lambda k=0: pg.inner_text(f'{seg(k)} >> .sy-out')
    kept_ = "() => { const q = Core.sec('1.1').req.find(q => q.type === 'repeat'), r = Core.cur().items[q.id] || {}; return [r.spoke || [], r.comp || [], !!r.done]; }"
    pg = account(b, 23, 2017); find(pg, '.lrseg'); a = part(); hear(); z = part(); W = words(); n = len(W)
    ok(a == [False] * 4 and z == [True, True, False, False] and 'I said it' not in pg.inner_text(seg()), f'V40 The sentence and the microphone come with the recording, the question does not; no button for a sentence nobody has heard {a, z}')
    aloud({'alts': [' '.join(W[:-1]) + ' zebra']}); r = result(); ok(red() == W[-1] and f'{n - 1} of {n} words right · {100 * (n - 1) // n}%' in r and 'You need 90%' in r and not part()[3] and pg.evaluate(kept_)[0] == [], f'V40b One word of {n} wrong: it is red, and the question stays closed ({" ".join(r.split())[:90]})')
    aloud({'alts': ['zebra', W[-1]]}); ok(red() == '' and '100%' in result() and part()[3] and not part()[1] and pg.evaluate(kept_)[0] == ['ok'] and pg.is_visible(f'{seg()} >> text=Record yourself'), f'V40c The red word said alone: the sentence is right, the question opens, and who wants to can record the own voice {pg.evaluate(kept_)}')
    Q = pg.evaluate("Core.sec('1.1').req.find(q => q.type === 'repeat').segs.map(g => g.accept.find(a => a[0] !== '/'))"); go = lambda k: (pg.fill(f'{seg(k)} >> input[aria-label]', Q[k]), pg.click(f'{seg(k)} >> text=Check'), pg.wait_for_timeout(200), pg.click(f'{seg(k)} >> .btn.primary'), pg.wait_for_timeout(300))
    go(0); hear(1); W = words(1); [aloud({'err': 'no-speech'}, 1, 500) for _ in range(2)]; a = part(1); aloud({'alts': ['blah blah blah']}, 1); z = part(1); tip = 'type the sentence below' in result(1)
    pg.fill(f'{seg(1)} >> .ra-keys input', ' '.join(W[:-1]) + ' zebra'); pg.keyboard.press('Enter'); pg.wait_for_timeout(200); c = red(1), part(1)[3], result(1); pg.fill(f'{seg(1)} >> .ra-keys input', ' '.join(W).lower()); pg.click(f'{seg(1)} >> .ra-keys button'); pg.wait_for_timeout(200)
    ok(a == [True, True, False, False] and z == [True, True, True, False] and tip and c[:2] == (W[-1], False) and 'type them again' in c[2] and part(1)[2:] == [False, True] and pg.evaluate(kept_)[0] == ['ok', 'typed'], f'V40d Silence or another sentence opens nothing. After three tries the sentence may be typed, nine words in ten right as well {a, z, c}')
    pg.goto('about:blank'); pg.goto(BASE + '#u-1'); pg.wait_for_function('window.Core && Core.C && Core.S.me && window.AtomicApp'); pg.wait_for_timeout(1000); pg.evaluate("location.hash = '#ex-1-1'"); pg.wait_for_selector('.fqs .fq'); find(pg, '.lrseg'); a = pg.evaluate("[...document.querySelectorAll('.lrseg')].map(s => [!!s.querySelector('.sy-mic'), s.querySelector('input[aria-label]').getClientRects().length > 0])"); go(1); z = len(pg.query_selector_all('.lrseg'))
    ok(a == [[False, True], [False, True]] and z == 3, f'V40e The page loaded again: a sentence that was right is not asked again {a, z}')
    sw = "on => { const M = Core.may; window.__may = window.__may || M; Core.may = k => k === 'voice' ? on : window.__may(k); }"; pg.evaluate(sw, False); hear(2); pg.click(f'{seg(2)} >> .sy-mic'); pg.wait_for_timeout(400); a = part(2), 'switched off' in result(2); pg.evaluate(sw, True); pg.fill(f'{seg(2)} >> .ra-keys input', ' '.join(words(2))); pg.keyboard.press('Enter'); pg.wait_for_timeout(200); go(2)
    hear(3); W = words(3); pg.evaluate("t => { window.__turn = { slow: 1, partial: t }; }", ' '.join(W[:2])); pg.click(f'{seg(3)} >> .sy-mic'); pg.wait_for_timeout(300); live = pg.evaluate("[...document.querySelectorAll('.lrseg')[3].querySelectorAll('.sy-text .ok')].length"), ' '.join(W[:2]) in pg.inner_text(f'{seg(3)} >> .ra-said'); pg.evaluate(hide, True); pg.wait_for_timeout(200); pg.evaluate(hide, False); cut_ = part(3), pg.evaluate('__live'); aloud({'alts': [' '.join(W)]}, 3); go(3); t = pg.inner_text('.qcard')
    ok(a == ([True, False, True, False], True) and live == (2, True) and cut_ == ([True, True, False, False], 0) and 'understood 4 of 4' in t and 'You said 2 of 4 sentences aloud' in t and pg.evaluate(kept_) == [['ok', 'typed', 'typed', 'ok'], [True] * 4, True] and not pg.errs, f'V40f A family without the microphone types. The words turn green while they are said; a hidden tab marks nothing. At the end: understood 4 of 4, said 2 {a, live, cut_, pg.evaluate(kept_)} {pg.errs[:2]}'); pg.close()
    pg = new(b, js='window.__deaf = 1;'); pg.close(); pg = guest(b, None, 27, js='window.__deaf = 1;'); pg.evaluate("location.hash = '#ex-1-1'"); pg.wait_for_selector('.fqs .fq'); find(pg, '.lrseg'); hear(); ok(part() == [True, False, True, False] and 'cannot listen' in result() and not pg.errs, f'V40g A browser without a recogniser: the sentence is typed {part()}'); pg.close()

    # the other two microphones of the site: Say the word (Science 5), Record yourself (English 3)
    pg = account(b, 5, 2015); i = find(pg, '.micbtn'); log = "JSON.parse(localStorage.getItem('atomic.v2')).events.filter(e => e.name === 'answer').length"; pg.evaluate("window.__turn = { slow: 1, partial: 'banana', alts: ['banana'] }"); pg.click('.micbtn'); pg.wait_for_timeout(300); a = pg.evaluate(mics); pg.evaluate('__sound = []'); pg.click(f'.fqs .fq >> nth={0 if i else 1}'); pg.wait_for_timeout(500)
    ok(a == [1, 0] and pg.evaluate(mics) == [0, 0] and pg.evaluate(log) == 0 and pg.evaluate('__sound') == [], f"V34 Say the word, another question while it listens: nobody listens, nothing is marked or said {a, pg.evaluate(mics), pg.evaluate(log), pg.evaluate('__sound')}")
    find(pg, '.micbtn'); pg.click('.micbtn'); pg.wait_for_timeout(300); a = pg.evaluate(mics); pg.click('#wordsBtn'); pg.click('.fwords .wplay >> nth=0'); pg.wait_for_timeout(600); z = pg.evaluate(mics), pg.query_selector('.micbtn.on') is None, pg.evaluate('!!Primary.current()'); pg.click('#wordsBtn')
    ok(a == [1, 0] and z == ([0, 0], True, True) and pg.evaluate(log) == 0, f'V34c A card of the words tapped while it listens: the word is played and nobody listens to it (MIC-SOUND-01) {a, z}')
    pg.click('.micbtn'); pg.wait_for_timeout(300); pg.click('.audiobar .listen'); pg.wait_for_timeout(600); a = pg.evaluate(mics), pg.query_selector('.micbtn.on') is None, pg.evaluate('!!Primary.current()'); pg.click('.micbtn'); pg.wait_for_timeout(300); z = pg.evaluate(mics), pg.evaluate('!!Primary.current()')
    ok(a == ([0, 0], True, True) and z == ([1, 0], False) and pg.evaluate(log) == 0, f'V34a "Hear it" ends the listening, and the microphone silences the recording: the recording is never taken for the learner {a, z}'); pg.click('#leaveRoom'); pg.wait_for_timeout(200); a = pg.evaluate(mics), pg.query_selector('.micbtn.on') is None; pg.click('#keepGoing'); pg.evaluate("window.__turn = { slow: 1, alts: [document.querySelector('.sayword').textContent] }"); pg.click('.micbtn'); pg.wait_for_timeout(500); pg.click('.micbtn'); pg.wait_for_timeout(400)
    ok(a == ([0, 0], True) and 'You said it clearly' in pg.inner_text('.qcard') and not pg.errs, f'V34b Exit asks first: nobody listens meanwhile; "Keep going", and a second tap ends the listening and counts {a} {pg.errs[:2]}'); pg.close()
    pg = account(b, 23, 2017); i = find(pg, '.lrseg'); pg.evaluate("document.querySelectorAll('.lrseg .btnrow').forEach(x => { x.hidden = false; })"); tape = 'button:has-text("Record yourself")'; spoke = "() => +(document.querySelector('.lrseg').textContent.includes('Record again'))"
    pg.click(tape); pg.wait_for_timeout(400); a = pg.evaluate('__open'); pg.evaluate(hide, True); pg.wait_for_timeout(300); pg.evaluate(hide, False); z = pg.evaluate('__open'), pg.query_selector(tape) is not None, pg.evaluate(spoke), pg.evaluate(own_voice)
    ok(a == 1 and z == (0, True, 0, False), f'V35 Record yourself, the tab hidden: the microphone is given back, the button is ready, nothing is played {a, z}')
    quick(tape); a = pg.evaluate('__open'), pg.evaluate(spoke); pg.click('.lrseg .lstn-play'); pg.wait_for_timeout(700); z = pg.evaluate('__open'), pg.query_selector(tape) is not None, pg.evaluate('!!Primary.current()'), pg.evaluate(spoke)
    ok(a == (1, 0) and z == (0, True, True, 0), f'V35c Record yourself: two quick taps are one, it goes on recording; "Listen" ends it, so the model is not recorded for the learner (MIC-TAP-02, MIC-SOUND-01) {a, z}')
    pg.click(tape); pg.wait_for_timeout(500); pg.click('.lrseg button:has-text("Stop")'); pg.wait_for_timeout(400); a = pg.evaluate('__open'), pg.evaluate(spoke), pg.evaluate(own_voice); pg.evaluate('__sound = []'); pg.click('.lrseg button:has-text("Record again")'); pg.wait_for_timeout(400); pg.click(f'.fqs .fq >> nth={0 if i else 1}'); pg.wait_for_timeout(500)
    ok(a == (0, 1, True) and pg.evaluate('[__open, ' + own_voice + ']') == [0, False] and not pg.errs, f"V35b A second tap keeps the recording; another question while it records ends it unheard {a} {pg.evaluate('[__open, ' + own_voice + ']')} {pg.errs[:2]}"); pg.close()
    # the speaking room with the Tutor: what was begun when the learner leaves is not sent, and no answer sounds on the next page (SPEAK-LEAVE-01)
    pg = account(b, 22, 2019); pg.goto('about:blank'); pg.goto(BASE + '#u-1'); pg.wait_for_function('window.Core && Core.C && Core.S.me && window.AtomicApp'); pg.wait_for_timeout(1000); pg.evaluate("""() => { window.__sent = 0; window.__spoken = 0; Backend.speak = async () => { __sent++; await new Promise(r => setTimeout(r, 400)); return { via: 'ai', reply: 'Good. Tell me more.' }; }; QE.speak = () => { __spoken++; }; location.hash = '#sp-1-1'; }"""); pg.wait_for_selector('#spMic'); pg.wait_for_timeout(1500)
    now = '[__sent, __spoken, __live]'; pg.evaluate("window.__turn = { slow: 1, partial: 'I have a' }"); pg.click('#spMic'); pg.wait_for_timeout(300); a = pg.evaluate(now), pg.input_value('#spInput'); pg.evaluate(hide, True); pg.wait_for_timeout(700); pg.evaluate(hide, False); h = pg.evaluate(now), pg.query_selector('#spMic.on') is None
    pg.click('#spMic'); pg.wait_for_timeout(300); pg.evaluate("location.hash = '#u-1'"); pg.wait_for_timeout(1500); z = pg.evaluate(now)
    ok(a == ([1, 1, 1], 'I have a') and h == ([1, 1, 0], True) and z == [1, 1, 0], f'V36 The Tutor room, the tab hidden and then the page left while it listens: nobody listens, half a sentence is not sent {a, h, z}')
    pg.evaluate("location.hash = '#sp-1-1'"); pg.wait_for_selector('#spMic'); pg.wait_for_timeout(1500); pg.fill('#spInput', 'I have a book'); pg.click('#spSend'); pg.evaluate("location.hash = '#u-1'"); pg.wait_for_timeout(1500)
    ok(pg.evaluate(now) == [3, 2, 0] and not pg.errs, f'V36b An answer that comes after the page was left is not read aloud there {pg.evaluate(now)} {pg.errs[:2]}')
    # what was begun goes with the turn: the line under the box does not say that it listens, and the next try sends no old words. Nor does the room listen to itself (SPEAK-LEAVE-02)
    pg.evaluate("location.hash = '#sp-1-1'"); pg.wait_for_selector('#spMic'); pg.wait_for_timeout(1500); line = lambda: pg.inner_text('#spStatus'); rest = line(); n = pg.evaluate('__sent')
    def cut(end): pg.evaluate("window.__turn = { slow: 1, partial: 'I have a', alts: ['I have a'] }"); pg.click('#spMic'); pg.wait_for_timeout(300); on = 'Listening' in line(); end(); pg.wait_for_timeout(300); pg.evaluate(hide, False); return on, line() == rest, pg.input_value('#spInput'), pg.evaluate('__live')
    a = cut(lambda: pg.evaluate(hide, True)); pg.evaluate("window.__turn = { err: 'no-speech' }"); pg.click('#spMic'); pg.wait_for_timeout(700); c = pg.evaluate('__sent') - n, 'could not hear you' in line(); z = cut(lambda: pg.click('.sphear >> nth=-1')); pg.wait_for_timeout(700); e = pg.evaluate('__sent') - n
    ok(a == z == (True, True, '', 0) and c == (0, True) and e == 0 and not pg.errs, f'V36c The Tutor room, the tab hidden or "Hear again" while it listens: the box is empty, the line is the first one again, and nothing of it is sent, not by a silent try either {a, z, c, e}')
    pg.evaluate("window.__turn = { slow: 1, alts: ['I have a book'] }"); quick('#spMic'); a = pg.evaluate('__live'); pg.click('#spMic'); pg.wait_for_timeout(1200)
    ok(a == 1 and pg.evaluate('__sent') == n + 1 and line() == rest, f'V36d Two quick taps here are one, too; a later one ends the turn, it is sent, and the line does not say that it still listens {a, pg.evaluate("__sent") - n, line()}'); pg.close()

    # the windows and the keyboard: Escape closes them after a click on their words, too; the focus goes back to what opened them; a key held too long answers nothing (WINDOW-KEYS-01)
    AT = "(() => { const a = document.activeElement; return a.closest('.modal-bg, .tp-ov') ? 'window' : a.id || a.className; })()"
    pg = account(b, 5, 2015); pg.focus('#leaveRoom'); pg.keyboard.press('Enter'); a = pg.evaluate(AT); pg.keyboard.press('Enter'); pg.wait_for_timeout(100); a = a, pg.query_selector('.modal') is None, pg.evaluate(AT); pg.click('#reportQ'); pg.wait_for_timeout(450); pg.click('.modal h3'); pg.keyboard.press('Escape'); pg.wait_for_timeout(100); z = pg.query_selector('.modal') is None, pg.evaluate(AT)
    ok(a == ('window', True, 'leaveRoom') and z == (True, 'reportQ') and not pg.errs, f'V37 "Keep going" and Escape: the window is closed and the focus is on its button again {a, z} {pg.errs[:2]}'); pg.close()
    pg = guest(b, None, 5); pg.evaluate("location.hash = '#ex-1-1'"); pg.wait_for_selector('.fqs .fq'); find(pg, '.micbtn'); pg.focus('.micbtn'); [(pg.keyboard.down('Enter'), pg.wait_for_timeout(40)) for _ in range(3)]; pg.keyboard.up('Enter'); pg.wait_for_timeout(200)
    ok(pg.query_selector('.modal-bg') is not None and pg.query_selector('.micbtn') is not None, 'V37b Enter held on the microphone opens the question and does not answer it'); pg.close()
    pg = room(b); pg.focus('.spk.tv'); pg.keyboard.press('Enter'); pg.wait_for_selector('.tp-ov'); ring = [pg.evaluate(AT)]
    for k in ['Tab'] * 9 + ['Shift+Tab'] * 3: pg.keyboard.press(k); pg.wait_for_timeout(30); ring.append(pg.evaluate(AT))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100); ok(set(ring) == {'window'} and pg.query_selector('.tp-ov') is None and 'tv' in pg.evaluate(AT) and not pg.errs, f'V37c The film window of a tap room has the focus and keeps it, Escape closes it, and the focus is on its button again {sorted(set(ring))} {pg.evaluate(AT)!r} {pg.errs[:2]}'); pg.close()
    b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
