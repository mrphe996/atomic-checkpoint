"""The speaking try-out of the home page (web/say.js): a visitor says or types real sentences of English Unit 3 and sees which words were clear.
python3 tests/e2e_say.py  (needs `node tools/dev-server.mjs`; SHOT=<folder> for pictures)"""
import json, os, re, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); SHOT = os.environ.get('SHOT'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def course(stage):   # the speaking sentences of Unit 3 as the home page passes them on (tools/build_stats.py)
    out = []
    for s in json.load(open(os.path.join(os.path.dirname(__file__), '..', f'web/content/stage{stage}-unit03.json'), encoding='utf-8'))['sections']:
        for q in s['req'] + (s.get('prac') or []):
            t = q.get('tap') or {}
            if t.get('part') == 'speak': out.append(dict(text=t['show'], audio=f"media/practice/s{stage}/{re.sub(r'[^a-z]+', '-', t['show'].lower()).strip('-')}.mp3", pic=t.get('pic')))
            for x in q.get('segs') or []: out.append(dict(text=x['text'], audio=x['audio'], pic=(x.get('pics') or [{}])[0].get('e'), ask=x['ask'], accept=x['accept'], hint=x['hint'], why=x['why']))
    return out
IT = {g: course(g) for g in (21, 23, 26, 29)}
def one(g, start): return next(x for x in IT[g] if x['text'].startswith(start))
# a stand-in recogniser: it hears __heard (one text or several readings) or fails with __err; __hold: it waits for stop(), __dead: it never answers. The device's voice only writes down what it is asked to say
FAKE = """window.__heard = ''; window.__err = ''; window.__hold = window.__dead = false; window.__n = { start: 0, stop: 0, abort: 0 }; window.__said = [];
window.SpeechRecognition = class {
  start() { __n.start++; if (!__hold && !__dead) setTimeout(() => this.finish(), 40); }
  finish() { if (this.over) return; this.over = true; if (__err) this.onerror({ error: __err }); else if (__heard.length) this.onresult({ results: [[].concat(__heard).map(t => ({ transcript: t }))] }); this.onend(); }
  stop() { __n.stop++; if (!__dead) this.finish(); }
  abort() { __n.abort++; this.over = true; this.onerror({ error: 'aborted' }); this.onend(); } };
if (window.speechSynthesis) { speechSynthesis.speak = u => { __said.push(u.text); setTimeout(() => u.onend && u.onend(), 5); }; }"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required']); errs = []
    def page(w=390, h=844, js=FAKE, **kw):
        g = b.new_context(viewport={'width': w, 'height': h}, **{'reduced_motion': 'reduce', **kw}).new_page(); g.on('pageerror', lambda e: errs.append(str(e))); g.add_init_script(js)
        g.goto(BASE + '?reset=1#help'); g.wait_for_function("window.CamSay && window.AtomicApp && AtomicApp.family && document.querySelector('#main h1')"); return g
    def mount(g, items, w=None):
        g.evaluate("""([items, w]) => { let h = document.getElementById('sayHost'); if (!h) { h = document.createElement('div'); h.id = 'sayHost'; document.querySelector('#main').prepend(h); } h.style.width = w ? w + 'px' : ''; window.__card = CamSay.mount(h, items); }""", [items, w])
    def words(g, k): return g.eval_on_selector_all('.sy-text > .' + k, 'l => l.map(x => x.textContent)')
    def quiet(g): g.wait_for_function("!document.querySelector('.sy-mic.on')"); g.wait_for_timeout(30)
    def say(g, *heard): g.evaluate("h => { __err = ''; __heard = h }", list(heard)); g.click('.sy-mic'); quiet(g)
    def type_(g, t): g.fill('.sy form input', t); g.press('.sy form input', 'Enter'); g.wait_for_timeout(30)
    def out(g): return ' '.join(g.inner_text('.sy').split())
    def fits(g):   # nothing wider than the card or the screen, everything one can press at least 44 px high
        return g.evaluate("""() => { const c = document.querySelector('.sy').getBoundingClientRect(), all = [...document.querySelectorAll('.sy *')].filter(x => x.getClientRects().length && !x.closest('svg'));
          return [document.documentElement.scrollWidth - innerWidth, ...all.filter(x => x.getBoundingClientRect().right > c.right + .5 || x.getBoundingClientRect().left < c.left - .5).map(x => x.className), ...all.filter(x => /BUTTON|INPUT/.test(x.tagName) && x.getBoundingClientRect().height < 43.9).map(x => x.innerText + ' is low')]; }""") == [0]
    def shot(g, name):
        if SHOT: g.query_selector('.sy').screenshot(path=f'{SHOT}/say-{name}.png')

    # ---- a visitor: nothing opens the microphone before the yes ----
    g = page(); sent = []; g.on('request', lambda r: sent.append((r.method, r.url))); kept = '[JSON.stringify(localStorage), Object.keys(sessionStorage).join()]'; store = g.evaluate(kept)
    six = [one(23, 'It drank ten'), one(26, 'The father stands'), one(29, "I'd like to help"), one(29, 'Her dynasty'), one(21, "No, I can't"), one(21, 'I can throw')]; note = six[0]['why'].replace('→ ', '')   # the arrow is drawn
    mount(g, six); ok(g.inner_text('.sy-text').split() == six[0]['text'].split() and '1 of 6' in out(g) and g.query_selector('.sy-top svg') is not None and g.inner_text('.sy-mic') == 'Tap and say it', 'S1 The card shows one sentence with its drawing, "1 of 6" and the microphone')
    g.click('.sy-mic'); t = out(g)
    ok(g.evaluate('__n.start') == 0 and not g.evaluate('CamMic.ok()') and 'Before the microphone opens' in t and 'Google, Apple or Microsoft may receive the sound. Camday does not record or keep it. Under 16, ask a parent first.' in t and not g.query_selector('.sy input'), 'S2 Without a yes the first tap only asks: the recogniser is not started, nothing is ticked in advance')
    rec = "navigator.mediaDevices.getUserMedia({ audio: true }).then(() => 'open', e => e.message)"; g.evaluate('window.__rec = ' + rec + '; 0'); g.click('.modal-bg >> text=Without the microphone'); ok(g.evaluate('__rec') == 'switched off by the family' and not g.evaluate('CamMic.ok()'), 'S2a The recorder of the browser asks in a window first, and a no keeps it closed as well')
    ok(g.evaluate("document.activeElement.textContent") == 'Before the microphone opens' and fits(g), 'S2b The question gets the keyboard focus and fits a phone'); shot(g, 'agree')
    g.click('.sy-agree >> text=Type instead'); ok(g.query_selector('.sy form input') is not None and g.evaluate("[__n.start, CamMic.ok()]") == [0, False], 'S3 "Type instead" costs nothing: the typed way opens, the microphone stays closed')
    g.click('.sy-swap'); g.click('.sy-mic'); ok(g.evaluate('__n.start') == 0 and g.query_selector('.sy-agree') is not None, 'S3b Back at the microphone the question is asked again')
    g.evaluate("__heard = 'it drank 10 buckets of water'"); g.click('.sy-agree >> text=A parent says yes'); quiet(g)
    ok(g.evaluate("[__n.start, CamMic.ok()]") == [1, True], 'S4 After the yes it listens at once, and the yes lasts for this visit')

    # ---- every word clear, then the question ----
    ok(words(g, 'no') == [] and words(g, 'ok') == six[0]['text'].split() and '6 of 6 words clear' in t + out(g) and 'Your browser heard: “it drank 10 buckets of water”' in out(g), 'S5 Every word is green, also when the browser writes "10" for "ten"')
    ok(len(g.query_selector_all('.sy-text .ok svg')) == 6 and 'Now answer the question' in out(g) and six[0]['ask'] in out(g) and g.evaluate("document.activeElement.textContent") == 'Now answer the question', 'S6 Each green word has a tick, and the question comes, with the focus'); shot(g, 'question')
    say(g, 'nine'); ok('Not yet. One more try.' in out(g) and six[0]['hint'] in out(g) and 'Sentence structure' not in out(g) and g.inner_text('.sy-mic') == 'Say it again', 'S7 A wrong answer gets the hint and a second try')
    say(g, '10 buckets'); ok('Right.' in out(g) and 'Sentence structure ' + note in out(g) and g.query_selector('.sy-mic') is None and g.evaluate("document.activeElement.textContent") == 'Next sentence', 'S8 The right answer ("10 buckets" said for ten) shows the note on the structure and the way on')

    # ---- a word that was not clear ----
    g.keyboard.press('Enter'); ok('2 of 6' in out(g) and g.evaluate("document.activeElement.className").startswith('sy-text') and g.evaluate("document.querySelector('.sy-top').getBoundingClientRect().top >= document.querySelector('.top').getBoundingClientRect().bottom - 1"), 'S9 The next sentence comes with the keyboard, its start in view')
    say(g, 'the father stand in the wind and never leaves the egg'); red = g.query_selector('.sy-text .no')
    ok(words(g, 'no') == ['stands'] and len(words(g, 'ok')) == 10 and '10 of 11 words clear' in out(g) and 'Words to practise: stands. Tap a red word to hear it slowly.' in out(g), 'S10 "stand" for "stands": only that word is red, and it is named')
    ok(red.evaluate("e => e.tagName === 'BUTTON' && !!e.querySelector('svg') && getComputedStyle(e).textDecorationLine === 'underline'") and red.get_attribute('aria-label') == 'stands: hear this word slowly' and g.get_attribute('.sy-out', 'role') == 'status', 'S11 Not by colour alone: a cross, a line under the word and a sentence for screen readers'); shot(g, 'red')
    red.click(); ok(g.evaluate('__said') == ['stands'], 'S12 A tap on the red word says it with the voice of the device')
    say(g, 'the father stands in wind and never leaves the egg'); ok(words(g, 'no') == ['the'] and g.evaluate("[...document.querySelectorAll('.sy-text > *')].findIndex(x => x.className === 'no')") == 4, 'S13 One of two small words left out: the right one of them is red')
    ok(g.query_selector('.sy-foot button') is None, 'S14 Two tries: still at this sentence'); say(g, 'the farmer stands in wind', 'the father stands in the wind and never leaves an egg')
    ok(words(g, 'no') == ['the'] and 'an egg”' in out(g) and g.inner_text('.sy-foot') == 'Go on' and g.query_selector('.sy-mic') is not None, 'S15 The best of the five readings counts; after three tries "Go on" stands beside "Say it again"')
    g.click('.sy-foot button'); say(g, 'the wind'); say(g, 'the sea'); ok('Not quite.' in out(g) and 'One good answer: the egg' in out(g) and six[1]['why'] in out(g), 'S16 Two wrong answers: one good answer and why'); g.click('.sy-foot button')

    # ---- short forms, numbers, other words that look alike ----
    say(g, 'I would like to help the frogs in our park'); ok(words(g, 'no') == [], 'S17 "I would" is right for "I\'d"'); say(g, "i'd like to help the bees in our garden"); g.click('.sy-foot button')
    say(g, 'her dynasty ruled the country for 200 years'); ok(words(g, 'no') == [], 'S18 "200" is right for "two hundred"'); say(g, 'a family'); g.click('.sy-foot button')
    say(g, 'no i cannot fly'); ok(words(g, 'no') == [] and g.query_selector('.sy-ask').is_hidden() and g.inner_text('.sy-foot') == 'Next sentence', 'S19 "cannot" is right for "can\'t"; a sentence without a question goes straight on'); g.click('.sy-foot button')
    say(g, 'i can through the ball'); say(g, 'i can throw the ball'); ok(g.inner_text('.sy-foot') == 'See the result', 'S20 The last sentence leads to the result'); g.click('.sy-foot button'); t = out(g)
    ok('6 sentences done' in t and '42 of 44 words clear at the first try' in t and g.eval_on_selector_all('.sy-words button', 'l => l.map(x => x.textContent)') == ['stands', 'throw'] and fits(g), f'S21 The result: words clear at the first try, sentences, words to practise ({t[:120]})'); shot(g, 'result')
    g.click('.sy >> text=Start again'); ok('1 of 6' in out(g) and words(g, 'ok') == [], 'S22 "Start again" begins with the first sentence')
    r = g.evaluate("""all => { const bad = [], N = { two: 2, three: 3, five: 5, six: 6, ten: 10, fourteen: 14, forty: 40, fifty: 50 }; let n = 0;
      for (const t of all) { const W = t.split(/\\s+/), h = t.toLowerCase().replace(/[.,!?]/g, '').replace(/two hundred/, '200').replace(/\\b[a-z]+\\b/g, w => N[w] || w); n++;
        for (const x of [h, h.replace(/\\bi'd\\b/, 'i would').replace(/can't/, 'can not').replace(/\\bit's\\b/, 'it is').replace(/n't/, ' not')]) if (CamSay.clear(W, x).length !== W.length) bad.push(t + ' ← ' + x);
        W.forEach((w, i) => { if (CamSay.clear(W, W.filter((_, k) => k !== i).join(' ')).length !== W.length - 1) bad.push(t + ' without ' + w); }); }
      return [n, bad]; }""", [x['text'] for g_ in IT.values() for x in g_])
    ok(r[0] > 90 and r[1] == [], f'S23 All {r[0]} sentences: small letters, digits and long forms are read as right, one word left out is always seen (problems: {r[1][:3]})')
    r = g.evaluate("""[['The river is clean.', 'the liver is clean', 3], ['Some sand hills can sing.', 'some sandhills can sing', 5], ['I live in a lighthouse.', 'i live in a light house', 5], ['Turn right.', 'turn light', 1], ['My old neighbours', 'my old neighbors', 3], ["It's here.", 'its here', 2], ['It was built in 1920.', 'it was built in nineteen twenty', 5], ['A cat', '', 0]].filter(([s, h, n]) => CamSay.clear(s.split(' '), h).length !== n)""")
    ok(r == [], f'S24 Another word is not clear (river, liver); one word written as two or in another spelling is (problems: {r})')
    away = [u for m, u in sent if m != 'GET' or not u.startswith((BASE, 'data:', 'blob:', 'https://fonts.'))]
    ok(away == [] and g.evaluate(kept) == store, f'S25 Nothing is sent and nothing is kept, only the yes of this visit (problems: {away[:2]})')

    # ---- stopping ----
    mount(g, six); g.evaluate("__hold = true; __heard = 'it drank'; __n.stop = __n.abort = 0"); g.evaluate("() => { const m = document.querySelector('.sy-mic'); m.click(); m.click(); }"); g.wait_for_timeout(450); ok(g.inner_text('.sy-mic') == 'Listening…' and g.evaluate('__n.stop') == 0, 'S26 It says that it listens, and the second of two quick taps does not end it (MIC-TAP-02)'); shot(g, 'listening')
    g.click('.sy-mic'); quiet(g); ok(g.evaluate('__n.stop') == 1 and '2 of 6 words clear' in out(g), 'S27 A second tap stops, and what was said so far counts')
    g.click('.sy-mic'); g.click('.sy-hear >> text=Hear it'); g.wait_for_function('Primary.current()', timeout=8000); ok(g.evaluate('__n.abort') == 1 and g.inner_text('.sy-mic') == 'Say it again' and g.evaluate('Primary.current()') == six[0]['audio'], 'S28 "Hear it" closes the microphone first, so that it does not hear the recording')
    g.click('.sy-mic'); ok(g.evaluate('Primary.current()') is None and g.evaluate('__n.start') > 0, 'S29 The microphone silences the recording'); g.evaluate('__card.stop()'); ok(g.evaluate('__n.abort') == 2 and g.query_selector('.sy-mic.on') is None and '2 of 6 words clear' in out(g), 'S30 stop() closes the microphone, a late answer changes nothing')
    g.click('.sy-hear >> text=Slowly'); g.wait_for_function('Primary.current()', timeout=8000); a = g.evaluate('Primary.current()'); g.evaluate('__card.stop()'); ok(a == six[0]['audio'] and g.evaluate('Primary.current()') is None, 'S31 stop() silences the recording')
    mount(g, [dict(text='Hello there.', audio='media/none.mp3')]); g.evaluate('__said = []'); g.click('.sy-hear >> text=Hear it'); g.wait_for_function('__said.length', timeout=5000); ok(g.evaluate('__said') == ['Hello there.'], 'S32 No recording: the voice of the device reads the sentence')
    g.click('.sy-mic'); n = g.evaluate('__n.abort'); g.evaluate("location.hash = '#contact'"); g.wait_for_function('n => __n.abort > n', arg=n, timeout=8000); ok(g.evaluate('__n.abort') == n + 1 and g.query_selector('.sy') is None, 'S33 Another page closes the microphone'); g.context.close()
    g = page(); g.evaluate('CamMic.yes()'); mount(g, six); g.evaluate("__hold = true; __heard = 'it drank'"); g.click('.sy-mic'); g.evaluate("Object.defineProperty(document, 'hidden', { configurable: true, get: () => true }); document.dispatchEvent(new Event('visibilitychange'))"); g.wait_for_timeout(100)
    ok(g.evaluate('[__n.start, __n.abort]') == [1, 1] and g.inner_text('.sy-mic') == 'Tap and say it' and g.inner_text('.sy-out') == '', f"S34 The tab hidden while it listens: the microphone is closed, nothing is marked, the card is ready (MIC-LEAVE-01) {g.evaluate('[__n.start, __n.abort]')} {g.inner_text('.sy-out')!r}"); g.context.close()
    g = page(375, 553, has_touch=True); mount(g, six); r = g.locator('.sy-mic').bounding_box(); g.touchscreen.tap(r['x'] + r['width'] / 2, r['y'] + r['height'] / 2); r = g.locator('.sy-agree >> text=A parent says yes').bounding_box(); g.touchscreen.tap(r['x'] + r['width'] / 2, r['y'] + r['height'] / 2); g.wait_for_timeout(100); a = g.evaluate('[__n.start, CamMic.ok()]'), g.query_selector('.sy-agree') is not None
    if a[1]: g.click('.sy-agree >> text=A parent says yes')
    ok(a == ([0, False], True) and g.evaluate('[__n.start, CamMic.ok()]') == [1, True], f'S35 The second tap of a hurried finger is no yes, wherever the button stands; the next tap is (MIC-TAP-01) {a}'); g.context.close()

    # ---- typing, and everything that can go wrong with a microphone ----
    g = page(320, 640); mount(g, six); g.click('.sy-swap'); hidden = "getComputedStyle(document.querySelector('.sy-text > *')).color"
    ok('Hear it, then type the sentence' in out(g) and g.evaluate(hidden) == 'rgba(0, 0, 0, 0)' and g.get_attribute('.sy-text', 'aria-hidden') == 'true' and fits(g), 'T1 The typed way: the words are covered until they have been heard and typed'); shot(g, 'typing')
    g.click('.sy >> text=Show the words'); ok(g.evaluate(hidden) != 'rgba(0, 0, 0, 0)' and g.get_attribute('.sy-text', 'aria-hidden') == 'false', 'T2 Who cannot hear shows the words')
    type_(g, ''); ok('words right' not in out(g), 'T3 An empty box is no try'); type_(g, 'It drank ten bucket of water'); ok(words(g, 'no') == ['buckets'] and '5 of 6 words right' in out(g) and 'Your browser heard' not in out(g) and g.input_value('.sy input') == 'It drank ten bucket of water' and fits(g), 'T4 Checked word by word with the same marks; the text stays to be corrected'); shot(g, 'typed')
    type_(g, 'it drank 10 buckets of water'); ok(words(g, 'no') == [] and 'Type your answer' in out(g), 'T5 All right: on to the question, typed too'); type_(g, 'ten'); ok('Right.' in out(g) and note in out(g), 'T6 The typed answer is checked'); g.click('.sy-foot button')
    ok('2 of 6' in out(g) and g.query_selector('.sy form input') is not None and g.evaluate("document.activeElement.textContent") == 'Hear it' and 'hid' in g.get_attribute('.sy-text', 'class'), 'T7 The next sentence stays with the keyboard, starting at "Hear it"')
    g.evaluate("CamMic.yes()"); g.click('.sy-swap'); g.evaluate("__err = 'no-speech'"); g.click('.sy-mic'); quiet(g); ok('No words were heard.' in out(g) and g.inner_text('.sy-mic') == 'Tap and say it' and words(g, 'no') == [], 'T8 Silence is no try: it asks again')
    for err, why in (('not-allowed', 'The microphone is switched off for this site.'), ('audio-capture', 'No microphone was found.'), ('network', 'Speech checking needs the internet.'), ('language-not-supported', 'Speech checking is not available here.')):
        mount(g, six); g.evaluate("e => { __err = e }", err); g.click('.sy-mic'); g.wait_for_selector('.sy form input'); ok(g.inner_text('.sy [role=alert]') == why and g.query_selector('.sy-swap') is not None and fits(g), f'T9 {err}: the reason and the typed way')
    type_(g, six[0]['text']); ok('6 of 6 words right' in out(g), 'T10 And there the card goes on')
    mount(g, six); g.evaluate("__err = ''; __dead = true"); g.click('.sy-mic'); g.wait_for_timeout(450); g.click('.sy-mic'); g.wait_for_function("!document.querySelector('.sy-mic.on')", timeout=6000); ok('No words were heard.' in out(g), 'T11 A recogniser that never answers is given up after the second tap'); g.context.close()
    g = page(js='delete window.SpeechRecognition; delete window.webkitSpeechRecognition;'); mount(g, six)
    ok('This browser cannot listen to speech' in out(g) and g.query_selector('.sy form input') is not None and g.query_selector('.sy-swap') is None and fits(g), 'T12 A browser without a recogniser starts with the typed way'); g.context.close()

    # ---- an account: the family decides, not the yes of a visitor ----
    g = page(); g.evaluate("""(async () => { await Backend.signUp({ email: 'say@example.com', password: 'password123', name: 'Kit Kid', birthYear: 2014, grade: 'Year 6', country: 'VN', schoolOther: 'Camday' }); await Core.boot(Core.C); await Backend.setChoice(Core.cur().id, 'voice', false); await Core.refreshChoices(); CamMic.yes(); })()"""); g.wait_for_function("Core.S.me && !Core.may('voice')")
    mount(g, six); g.click('.sy-mic'); g.wait_for_timeout(150); ok(g.evaluate('[__n.start, CamMic.ok()]') == [0, False] and g.query_selector('.sy-agree') is None and g.query_selector('.sy form input') is not None and 'The microphone is off. Switch it on in Settings' in g.inner_text('body'), 'A1 An account without the permission stays closed, even with the yes of a visitor: the known message and the typed way')
    r = g.evaluate("(async () => { const e = await new Promise(r => { const s = new SpeechRecognition(); s.onerror = x => r(x.error); s.onend = () => { }; s.start(); }); return [e, __n.start]; })()"); ok(r == ['not-allowed', 0], f'A2 The recogniser itself is closed for it, too {r}')
    g.evaluate("Backend.setChoice(Core.cur().id, 'voice', true).then(() => Core.refreshChoices())"); g.wait_for_function("Core.may('voice')"); g.click('.sy-swap'); say(g, 'it drank ten buckets of water'); ok(g.evaluate('__n.start') == 1 and words(g, 'no') == [], 'A3 With the permission of the family it listens and asks nothing more')
    g.evaluate("(async () => { await Backend.signOut(); await Core.boot(Core.C); })()"); g.wait_for_function('!Core.S.me'); mount(g, six); g.click('.sy-mic'); ok(g.evaluate('__n.start') == 1 and g.query_selector('.sy-agree') is not None, 'A4 After signing out a visitor is asked for an own yes'); g.context.close()
    g = page(); g.evaluate('CamMic.yes()'); me = lambda js, on: (g.evaluate('(async () => { ' + js + ' await Core.boot(Core.C); })()'), g.wait_for_function('on => !!Core.S.me === on', arg=on), g.evaluate(f"location.hash = '{'#home' if on else '#help'}'"), g.wait_for_timeout(700))
    me("await Backend.signUp({ email: 'yes@example.com', password: 'password123', name: 'Kit Kid', birthYear: 2014, grade: 'Year 6', country: 'VN', schoolOther: 'Camday' });", True); me('await Backend.signOut();', False); ok(not g.evaluate('CamMic.ok()'), 'A5 The yes of a visitor is gone once an account has been opened, also when nobody spoke in it (MIC-YES-01)'); g.context.close()

    # ---- the look: light and dark, moving and still ----
    lum = "c => { const v = c.match(/[\\d.]+/g).slice(0, 3).map(x => { x /= 255; return x <= .03928 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4; }); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; }"
    for mode in ('light', 'dark'):
        g = page(600, 900, FAKE + f"try {{ localStorage.setItem('atomic.mode', '{mode}'); }} catch (e) {{ }}", reduced_motion='no-preference'); g.evaluate(f"AtomicTheme.setMode('{mode}'); CamMic.yes()"); mount(g, six); say(g, 'it drank 10 bucket of water')
        r = g.evaluate("(() => { const L = " + lum + "; return ['.sy-text .ok', '.sy-text .no', '.sy-out p', '.sy-swap'].map(s => { const e = document.querySelector(s), c = getComputedStyle(e); let q = e; while (/, 0\\)$|transparent/.test(getComputedStyle(q).backgroundColor)) q = q.parentNode; const [a, b] = [L(c.color), L(getComputedStyle(q).backgroundColor)].sort((x, y) => y - x); return +((a + .05) / (b + .05)).toFixed(2); }); })()")
        ok(min(r) >= 4.5 and fits(g), f'L1 {mode}: every text can be read (contrast {r})'); g.evaluate("__hold = true"); g.click('.sy-mic'); moves = g.evaluate("getComputedStyle(document.querySelector('.sy-mic.on .sy-dot')).animationName")
        g.emulate_media(reduced_motion='reduce'); ok(moves == 'syHear' and g.evaluate("getComputedStyle(document.querySelector('.sy-mic.on .sy-dot')).animationName") == 'none', f'L2 {mode}: the listening ring moves, and stands still for who wants no movement'); shot(g, mode); g.context.close()
    ok(not errs, 'Z No page errors ' + '; '.join(errs[:3])); b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); sys.exit(1 if fails else 0)
