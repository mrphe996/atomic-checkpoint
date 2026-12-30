"""The tap rooms of English Stages 1-2: how a child's reading is heard and checked (MIC-TWO-01, HEAR-END-01, SELF-SAID-01).
A stand-in recogniser answers what the test puts in window.__turn: { alts, err, never, slow, ask: how long the browser's own question stands }. An iPhone gives the microphone to one listener at a time."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
IPHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1'
FAKE = """window.__turn = {}; window.__gum = 0; window.__with = 0; window.__open = 0;
window.__starts = 0;
window.SpeechRecognition = class { constructor() { if (window.__turn.broken) throw new Error('no service'); }
  start() { const t = window.__turn; this.t = t; window.__starts++; if (window.__open) window.__with++;
    const end = () => { if (this.over) return; this.over = 1; if (t.err) this.onerror && this.onerror({ error: t.err }); else if (t.alts) this.onresult && this.onresult({ results: [t.alts.map(x => ({ transcript: x }))] }); this.onend && this.onend(); };
    this.end = end; setTimeout(() => { if (this.over) return; this.onstart && this.onstart(); if (!t.never && !t.slow) setTimeout(end, 200); }, t.ask || 0); }
  stop() { if (!this.t.never) setTimeout(this.end, 50); } abort() { if (this.over) return; this.over = 1; setTimeout(() => { this.onerror && this.onerror({ error: 'aborted' }); this.onend && this.onend(); }, this.t.late || 0); } };
if (navigator.mediaDevices) { const g = navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices); navigator.mediaDevices.getUserMedia = c => { window.__gum++; return g(c).then(s => { window.__open++; s.getTracks().forEach(t => { const f = t.stop.bind(t); t.stop = () => { window.__open--; f(); }; }); return s; }); }; }"""
def room(b, ua=None, js=''):
    pg = b.new_page(viewport={'width': 390, 'height': 780}, user_agent=ua) if ua else b.new_page(viewport={'width': 1024, 'height': 720}); pg.errs = []
    pg.add_init_script(js + FAKE); pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("(async()=>{ await Backend.signUp({email:'v'+Date.now()+'@example.com',password:'password123',name:'Kit Kid',birthYear:2019,grade:'Year 2',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.switchStage(22); })()")
    pg.wait_for_timeout(2500); pg.evaluate("location.hash='profile'"); pg.wait_for_timeout(1000); pg.click('#simAll'); pg.wait_for_timeout(600)
    pg.evaluate("Core.sec('1.0').grq.forEach(q => delete Core.cur().items[q.id]); location.hash='gr-1-0'"); pg.wait_for_selector('.tp-play'); pg.click('.tp-play'); pg.wait_for_timeout(400)
    k = pg.evaluate("Core.sec('1.0').grq.findIndex(q => /third of June/.test(q.tap.show))"); pg.click(f'.tp-nav .qn[data-q="{k}"]'); pg.wait_for_selector('.tp-mic'); pg.k = k; return pg
def guest(b, ua=IPHONE, course=22):
    pg = b.new_page(viewport={'width': 390, 'height': 780}, user_agent=ua) if ua else b.new_page(viewport={'width': 1024, 'height': 720}); pg.errs = []; pg.add_init_script(FAKE); pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore'); pg.wait_for_timeout(500)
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
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--autoplay-policy=no-user-gesture-required'])
    pg = room(b, IPHONE); st = lambda: pg.inner_text('.tp-state')
    say(pg, {'alts': ['June of third the on is birthday my']}); m = pg.evaluate(miss)
    ok(len(m.split()) >= 6 and pg.is_hidden('.tp-star') and not pg.evaluate(item, pg.k)[0], f'V1 The words in the wrong order are no sentence (red: {m})'); pg.wait_for_timeout(2600)
    say(pg, {'alts': ['my birthday is on 3 July']}); m = pg.evaluate(miss)
    ok(m == 'June.' and '3 July' in st(), f'V2 Another month is refused, and the room says what it heard (red: {m}; {st()})'); pg.wait_for_timeout(2600)
    say(pg, {}, 700); a = st(), pg.is_hidden('.tp-star'); pg.wait_for_timeout(2200); say(pg, {'err': 'no-speech'}, 700)
    ok('can’t hear you' in a[0] and a[1] and pg.is_visible('.tp-star') and 'tap the star' in st(), f'V3 Silence twice: the child is told, and may go on with the star ({st()})')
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

    # the same window for the other microphones that a visitor can reach: Say the word (Science 5) and Record yourself (ESL 3)
    for course, sel, press in ((5, '.micbtn', '.micbtn'), (23, '.lrseg', 'button:has-text("Record yourself")')):
        pg = guest(b, None, course); pg.evaluate("location.hash = '#ex-1-1'"); pg.wait_for_selector('.fqs .fq')
        for i in range(pg.locator('.fqs .fq').count()):
            if pg.query_selector(sel): break
            pg.click(f'.fqs .fq >> nth={i}'); pg.wait_for_timeout(120)
        pg.evaluate("window.__turn = { alts: [(document.querySelector('.sayword') || {}).textContent || ''] }; document.querySelectorAll('.lrseg .btnrow').forEach(x => { x.hidden = false; })"); pg.click(press); pg.wait_for_timeout(400); d = pg.query_selector('.modal-bg') is not None and pg.evaluate('__starts + __gum') == 0
        pg.click('.modal-bg button:has-text("A parent says yes")') if d else None; pg.wait_for_timeout(700); t = pg.inner_text('.qcard')
        ok(d and pg.evaluate('__starts + __gum') == 1 and ('You said it clearly' in t or 'Stop' in t) and not pg.errs, f'V24 course {course}: the visitor is asked first, and the yes starts it at once'); pg.close()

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
    b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
