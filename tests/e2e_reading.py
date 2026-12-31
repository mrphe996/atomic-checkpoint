"""The reading aloud at the end of an English entry quiz (READ-CHECK-01): the sentence stands on the screen, the words that are heard appear while the learner reads,
then both lines are compared word by word, and a long word part by part. The comparison itself: tests/voice.test.mjs. The recogniser here is a stand-in that says what the test tells it (__say)."""
import os
from playwright.sync_api import sync_playwright
from family_help import account, ask, start_quiz, percent, LOAD
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
# __say: the turns to come; each turn is the list of what has been heard so far, one step every 90 ms; the last step is the result. A turn that is an error name ends with that error; an empty list hears nothing until it is stopped
SR = """window.__aloud = true; window.__say = []; window.__log = []; window.webkitSpeechRecognition = window.SpeechRecognition = class { start() { __log.push('start'); const t = __say.shift() || []; this.out = false; setTimeout(() => { if (this.out) return; this.onstart && this.onstart(); if (typeof t === 'string') { this.onerror && this.onerror({ error: t }); return this.end(); }
  let i = 0; const step = () => { if (this.out) return; if (i < t.length) { const alt = [].concat(t[i++]).map(transcript => ({ transcript })); this.onresult && this.onresult({ results: [alt] }); setTimeout(step, 90); } else if (t.length && !t.wait) this.end(); }; step(); }, 60); }
  end() { if (this.out) return; this.out = true; setTimeout(() => this.onend && this.onend(), 10); } stop() { __log.push('stop'); this.end(); } abort() { __log.push('abort'); this.end(); } };
  Object.defineProperty(window, 'speechSynthesis', { value: undefined, configurable: true });"""
def to_stage(pg, email, stage, w=390, h=844):
    pg.set_viewport_size({'width': w, 'height': h}); pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel'); pg.evaluate("location.hash='signup'"); pg.wait_for_selector('#whoParent')
    account(pg, 'Linh Pham', email); pg.wait_for_selector('#suYear'); pg.select_option('#suYear', index=3); pg.select_option('#suGrade', index=3); pg.click('#suNext2'); pg.wait_for_selector('.su-stage')
    pg.click(f'.su-stage[data-stage="{stage}"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip')
def words(pg): return pg.evaluate("[...document.querySelectorAll('.ra .sy-text>span')].map(x => x.firstChild.textContent)")
def marks(pg): return pg.evaluate("[...document.querySelectorAll('.ra .sy-text>span')].map(x => x.className)")
def bare(w): return ''.join(c for c in w if c.isalnum() or c in "'’-").replace('’', "'").lower()
def grow(l): return [' '.join(l[:i + 1]) for i in range(len(l))]
def say(pg, *turns): pg.evaluate('t => { __say = t; }', list(turns))
def read(pg, yes=False):
    pg.click('#raMic')
    if yes: pg.wait_for_selector('.modal'); pg.wait_for_timeout(450); pg.click('.modal button:has-text("A parent says yes")')
    pg.wait_for_selector('.sy-mic.on', state='detached', timeout=15000); pg.wait_for_timeout(60)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(reduced_motion='reduce'); errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.add_init_script(SR)
    to_stage(pg, 'ra1@example.com', 6); n = start_quiz(pg, 25)
    for i in range(n - 1): pg.evaluate('i => __ans(i % 3 > 0)', i); pg.click('#plNext')
    pg.evaluate('__ans(true)'); name = pg.inner_text('#plNext').strip(); pg.click('#plNext'); pg.wait_for_selector('.ra'); W = words(pg)
    ok('reading aloud' in name and pg.inner_text('.plbox-n') == '1 / 3' and 4 <= len(W) <= 12, f'R1 After the last question of English 5 comes the first of three sentences to read ({len(W)} words)')
    box = lambda s: pg.evaluate("s => { const r = document.querySelector(s).getBoundingClientRect(); return [Math.round(r.top), Math.round(r.bottom)]; }", s)
    ok(box('.ra-box.std')[1] <= box('.ra-said')[0] < box('#raMic')[0] and box('#plNext')[1] <= 844 and pg.evaluate("document.querySelector('.plbox').scrollWidth <= innerWidth"), 'R2 On a phone the sentence stands at the top, what was said under it, then the microphone, and everything is on the screen')
    # the visitor is asked first; a no costs nothing
    pg.click('#raMic'); pg.wait_for_selector('.modal'); pg.wait_for_timeout(450); pg.click('.modal button:has-text("Without the microphone")'); pg.wait_for_timeout(200)
    ok('switched off' in pg.inner_text('.ra .sy-out') and 'go on without this part' in pg.inner_text('.ra .sy-out') and pg.evaluate('__log.length') == 0 and pg.inner_text('#plNext').startswith('Skip'), 'R3 Without the yes of a parent nobody listens, and the quiz goes on')
    pg.click('#plNext'); W = words(pg); low = [bare(w) for w in W]; wrong = low[:]; wrong[1] = 'zebra'
    # live: the words appear while the learner is still reading
    say(pg, grow(wrong)); pg.click('#raMic'); pg.wait_for_selector('.modal'); pg.wait_for_timeout(450); pg.click('.modal button:has-text("A parent says yes")'); seen = []
    while pg.query_selector('.sy-mic.on') or not seen:
        seen.append(pg.evaluate("[document.querySelector('.ra-said').innerText.trim(), document.querySelectorAll('.ra .sy-text .ok').length, document.querySelectorAll('.ra .no,.ra mark').length]")); pg.wait_for_timeout(25)
    grew = [x for x in seen if x[1] and 'zebra' in x[0]]
    ok(len({x[0] for x in seen}) > 3 and len(grew) > 1 and all(x[2] == 0 for x in seen[:-1]), f'R4 While the learner reads, the words appear one after the other and the right ones turn green; nothing is red before the end ({[x[1] for x in seen if x[1]][:1]} … {seen[-1][1]})')
    m = marks(pg); struck = pg.evaluate("[...document.querySelectorAll('.ra-said mark')].map(x => x.textContent)")
    ok(m[1] == 'no' and m.count('ok') == len(W) - 1 and struck == ['zebra'] and f'{len(W) - 1} of {len(W)} words right' in pg.inner_text('.ra .sy-out'), f'R5 Then both lines are compared: the word that was another one is red in the sentence and in what was said ({len(W) - 1} of {len(W)})')
    ok(pg.evaluate("document.querySelectorAll('.ra-miss .btn').length") == 1 and pg.inner_text('.ra-miss .btn').replace('·', '').strip().lower() == low[1] and pg.query_selector('.ra .btn:has-text("Hear the sentence")') is not None, 'R6 The word to practise stands there in its parts, and the sentence can be heard now')
    say(pg, grow(low)); read(pg); ok(marks(pg) == ['ok'] * len(W) and pg.query_selector('#raMic') is None and 'See my results' not in pg.inner_text('#plNext') and pg.evaluate("__log.includes('stop')"), 'R7 Read again and every word right: it stops listening by itself, and the way on is open')
    # a slow reader: the browser takes the pause for the end
    pg.click('#plNext'); W = words(pg); low = [bare(w) for w in W]; half = len(W) // 2; before = pg.evaluate('__log.length')
    say(pg, grow(low[:half]), grow(low[half:])); read(pg); ok(marks(pg) == ['ok'] * len(W) and pg.evaluate("n => __log.slice(n).filter(x => x === 'start').length", before) == 2, 'R8 A pause in the middle of the sentence: it listens on, and both halves count')
    pg.click('#plBack'); ok(marks(pg) and set(marks(pg)) == {'ok'}, 'R9 Back to the sentence before: its result still stands there'); pg.click('#plNext'); pg.click('#plNext'); pg.wait_for_selector('#plScore'); t = pg.inner_text('#plRead'); s1 = percent(pg)
    ok('words right' in t and pg.evaluate("document.querySelectorAll('.ra-list li').length") == 2 and 'does not change your score' in t and s1 == round(100 * sum(1 for i in range(n) if i == n - 1 or i % 3 > 0) / n), f'R10 The result shows the two sentences that were read, and the score is that of the questions alone ({s1}%)')
    # three tries, the best one counts; a word in its parts; nothing heard; an error
    PICK = "(() => { const d = StudyCore.quizRead; StudyCore.quizRead = (...a) => d(...a).map((x, i) => i ? x : { ...x, text: 'An elephant has many parts.', audio: null }); })()"
    pg.evaluate(PICK); pg.evaluate(LOAD, 25); pg.click('#plAgain'); pg.wait_for_selector('#plNext', timeout=30000)
    def through(n):
        for i in range(n): pg.evaluate('__ans(true)'); pg.click('#plNext')
        pg.wait_for_selector('.ra')
    through(n); say(pg, ['an elegant has many parts']); read(pg); part = pg.evaluate("[...document.querySelectorAll('.ra-miss .btn span span')].map(x => [x.textContent, x.className])")
    ok(part == [['e', 'ok'], ['le', 'ok'], ['phant', 'no']], f'R11 "elegant" for "elephant": two parts of the word are right, the last one is not {part}')
    say(pg, ['an element']); read(pg); one = pg.inner_text('.ra .sy-out b'); say(pg, 'no-speech'); read(pg); none = pg.inner_text('.ra .sy-out'); say(pg, ['has many']); read(pg)
    ok('1 of 5' in one and 'No words were heard' in none and pg.query_selector('#raMic') is None, f'R12 A try without a word is no try; after three tries the way goes on ({one})')
    pg.click('#plNext'); pg.click('#plNext'); pg.click('#plNext'); pg.wait_for_selector('#plScore'); ok('4 of 5 words right' in pg.inner_text('#plRead'), 'R13 The best of the tries counts')
    # leaving while it listens
    pg.click('#plAgain'); pg.wait_for_selector('#plNext', timeout=30000); through(n); say(pg, []); pg.click('#raMic'); pg.wait_for_selector('.sy-mic.on'); pg.wait_for_timeout(200); pg.evaluate('__log.length = 0'); pg.click('#plNext'); pg.wait_for_timeout(200)
    ok('abort' in pg.evaluate('__log') and pg.inner_text('.plbox-n') == '2 / 3' and 'Your words appear here' in pg.inner_text('.ra-said'), 'R14 Next while it still listens: the microphone is closed and the next sentence is untouched')
    pg.click('#plClose'); ok(pg.query_selector('.modal') is not None, 'R15 The X asks before the answers are lost'); pg.click('.modal button:has-text("Leave the quiz")')
    # Science has none; a browser that cannot listen
    pg.wait_for_selector('#plSkip'); n = start_quiz(pg, 5)
    for i in range(n): pg.evaluate('__ans(true)'); pg.click('#plNext')
    pg.wait_for_selector('#plScore'); ok(pg.query_selector('#plRead') is None and pg.query_selector('.ra') is None, 'R16 Science has no reading aloud')
    q2 = b.new_page(reduced_motion='reduce'); q2.on('pageerror', lambda e: errs.append(str(e))); q2.add_init_script("window.__aloud = true; delete window.SpeechRecognition; delete window.webkitSpeechRecognition; Object.defineProperty(window, 'webkitSpeechRecognition', { value: undefined }); Object.defineProperty(window, 'SpeechRecognition', { value: undefined });")
    to_stage(q2, 'ra2@example.com', 4, 360, 740); n = start_quiz(q2, 23)
    for i in range(n): q2.evaluate('__ans(true)'); q2.click('#plNext')
    q2.wait_for_selector('.ra', timeout=20000); t = q2.inner_text('.ra'); q2.click('#plNext'); q2.wait_for_selector('#plScore'); ok('cannot listen to speech' in t and q2.query_selector('#plRead') is None and percent(q2) == 100, 'R17 A browser that cannot listen says so once, and the result comes at the next tap')
    # the trial site: the address opens the reading alone, for a visitor; on the real site it does not
    for env, want in (('test', True), ('production', False)):
        q = b.new_context(viewport={'width': 360, 'height': 740}).new_page(); q.on('pageerror', lambda e: errs.append(str(e))); q.add_init_script(SR + "let c; Object.defineProperty(window, 'ATOMIC_CONFIG', { get: () => c, set: v => { c = { ...v, env: '" + env + "' }; } });")
        q.goto(BASE + '#quiz-22-read'); q.wait_for_timeout(4000); got = q.query_selector('.ra') is not None
        if not want:
            ok(not got and q.query_selector('.plbox') is None, f'R18 On the real site {q.evaluate("location.hash")} opens instead'); to_stage(q, 'ra3@example.com', 4, 360, 740); n = start_quiz(q, 23)
            for i in range(n): q.evaluate('__ans(true)'); q.click('#plNext')
            q.wait_for_selector('#plScore', timeout=20000); ok(q.query_selector('.ra') is None and q.query_selector('#plRead') is None and percent(q) == 100, 'R22 Until the owner has tried it, the quiz of the real site ends with its questions'); continue
        W = words(q); say(q, grow([bare(w) for w in W])); read(q, True); fit = q.evaluate("document.querySelector('#plNext').getBoundingClientRect().bottom <= innerHeight"); q.click('#plNext'); q.click('#plNext'); q.click('#plNext'); q.wait_for_selector('#plRead')
        ok(got and fit and f'{len(W)} of {len(W)} words right' in q.inner_text('#plRead'), f'R19 On the trial site a visitor reads three sentences and sees the result; it fits 360 px, too'); q.click('#plAgain'); q.wait_for_selector('.ra', timeout=20000); ok(words(q) != W, 'R20 "Read other sentences" brings other ones')
    ok(not errs, f'R21 No page errors {errs[:2]}'); b.close()
print(f"{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed")
