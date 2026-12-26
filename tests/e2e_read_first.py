"""English 6-9: a question about the reading comes after its paragraph (READ-FIRST-01, 25 Dec 2026; the pairs are in content/authoring/film_cards.py, tests/film-cards.test.mjs checks their words).
  - the film waits; the paragraph stands alone under "Read this first", fits the player with its button, can be read aloud; "I have read it" closes it and stops the voice, then the question comes and the keyboard is there
  - "Look again" brings the paragraph back and keeps what was chosen or typed; a wrong answer points to the text and costs one try; the page loaded again in the middle goes on at the same place
  - every one of the 136 paragraphs and the question after it fit without scrolling inside the player
  - among the wrong answers of the unit the same question has its paragraph above it; the look of the primary lessons is as it was
Start the preview first: node tools/write-config.mjs && node tools/dev-server.mjs &   then: python3 tests/e2e_read_first.py   (PHONE=1 for a phone; SHOTS=folder keeps pictures; ONLY=one leaves out the 136)"""
import os, sys, json, glob, re
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); SHOTS = os.environ.get('SHOTS'); LOG = []; ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
SIGNUP = re.search(r'^SIGNUP = "(.*)"$', open(os.path.join(ROOT, 'tests/e2e_redo.py')).read(), re.M).group(1).replace('redo@', 'reads@')
ALL = [(int(re.search(r'stage(\d+)', f)[1]), s) for f in sorted(glob.glob(f'{ROOT}/web/content/stage2[2679]-unit*.json') + glob.glob(f'{ROOT}/web/content/stage28-unit*.json')) for s in json.load(open(f))['sections']]
def sec(c, l): return next(s for g, s in ALL if (g, s['id']) == (c, l))
VOICE = "(() => { window.said = []; Object.defineProperty(window, 'speechSynthesis', { value: { speak: u => said.push(u.text), cancel: () => said.push('#'), getVoices: () => [] } }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; })()"
DONE = {'done': True, 'ok': True, 'tries': 1}
STILL = "() => { const y = scrollY; return new Promise(r => setTimeout(() => r(scrollY === y), 120)); }"   # the page glides to the film; beside other work that takes longer than any fixed time
# how the card stands: text, answers on show, what is hidden inside it, its button in the card and in the window, nothing wider than the screen
CARD = """() => { const s = document.querySelector('.qlayer .stop'), r = e => e.getBoundingClientRect(), p = [...s.querySelectorAll('.readit p')].map(x => x.textContent), g = s.querySelector('#lookGo') || [...s.querySelectorAll('button')].find(b => /^Check/.test(b.textContent));
  return { t: p.join('\\n'), head: (s.querySelector('.readit h3') || {}).textContent, opts: s.querySelectorAll('.opt').length, over: s.scrollHeight - s.clientHeight, btn: g ? r(s).bottom - r(g).bottom : -1, below: g ? r(g).bottom - innerHeight : 1, wide: document.documentElement.scrollWidth - innerWidth, q: (s.querySelector('.qp') || {}).textContent, null: /\\bnull\\b/.test(s.textContent) }; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required']); phone = os.environ.get('PHONE') == '1'
    x = b.new_context(viewport={'width': 390, 'height': 844} if phone else {'width': 1280, 'height': 900}, is_mobile=phone, has_touch=phone); pg = fakevideo(nostory(x.new_page())); pg.add_init_script(VOICE); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    ready = lambda: (pg.wait_for_function('window.Backend && window.Core && Core.C && Core.cur && Core.cur() && window.StudyCore'), pg.wait_for_timeout(500))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore'); pg.evaluate(SIGNUP); pg.wait_for_timeout(1500); pg.evaluate("Core.flush && Core.flush()"); pg.goto(BASE + '#home'); ready()
    def unit(c, l): pg.evaluate("async ([s, u]) => { if (Core.STAGE !== s) await Core.switchStage(s); if (Core.UNO !== u) await Core.switchUnit(u); }", [c, int(l.split('.')[0])])
    def show(l): pg.evaluate("location.hash='#x'"); pg.wait_for_timeout(60); pg.evaluate(f"location.hash='#vw-{l.replace('.', '-')}'"); pg.wait_for_selector('.player video'); pg.wait_for_function("document.querySelector('.player video').readyState >= 1", timeout=20000)
    def opened(c, l, video): unit(c, l); pg.evaluate("([id, v]) => { Core.cur().video[id] = v; Core.persist(); }", [l, video]); show(l)
    def at_question(c, l, k): s = sec(c, l); i = next(n for n, z in enumerate(s['stops']) if z['id'] == f'{l}-{k}'); opened(c, l, {'pos': s['lv']['times'][f'{l}-{k}'], 'stops': {z['id']: DONE for z in s['stops'][:i]}}); pg.wait_for_selector('.qlayer .stop'); pg.wait_for_timeout(80); pg.wait_for_function(STILL); return s['stops'][i]
    def again(l): pg.evaluate("Core.flush && Core.flush()"); pg.reload(); ready(); show(l); pg.wait_for_selector('.qlayer .stop'); pg.wait_for_timeout(250)
    at = lambda: pg.evaluate("document.querySelector('.player video').currentTime"); rec = lambda l, k: pg.evaluate("([l, k]) => Core.vstate(Core.cur(), l).stops[k]", [l, k]); focus = lambda: pg.evaluate("document.activeElement.className"); shot = lambda n: SHOTS and pg.locator('.pwrap').screenshot(path=f"{SHOTS}/{n}{'-phone' if phone else ''}.png")
    LOOK, GO = '#lookAgain', '#lookGo'
    # ---- one lesson from its start: ESL 7 9.5 (E93). The film says "If you grow lettuce in a field", the text says "inside an old warehouse"
    s = sec(27, '9.5'); q = s['stops'][0]; T = s['lv']['times'][q['id']]; para = s['rd']['paras'][0]; wrong, good = [next(i for i, o in enumerate(q['q']['options']) if o['t'] == t) for t in ('in a field', 'in an old warehouse')]
    opened(27, '9.5', {'pos': 0, 'stops': {}}); pg.evaluate("t => { const v = document.querySelector('.player video'); v.muted = true; v.currentTime = t; v.play(); }", T - .8); pg.wait_for_selector('.qlayer .stop', timeout=8000); pg.wait_for_timeout(300); c = pg.evaluate(CARD); shot('9-5-read')
    ok(c['t'] == para and c['head'] == 'Read this first' and c['opts'] == 0 and c['q'] is None and abs(at() - T) < .2, f'the film waits at {T} s, the paragraph stands alone, without the question')
    pg.evaluate("t => { document.querySelector('.player video').currentTime = t; }", T + 9); pg.wait_for_timeout(200); ok(abs(at() - T) < .3 and pg.locator('.readit').count() == 1, 'the film cannot be moved past it')
    pg.evaluate('said.length = 0'); pg.click('.qlayer .readme'); told = pg.evaluate('said'); ok(told[0] == '#' and ' '.join(told[1:]) == para and all(len(z) < 130 for z in told), f'"Read to me" reads the paragraph, {len(told) - 1} sentences one by one')
    pg.click(GO); pg.wait_for_timeout(250); c = pg.evaluate(CARD); shot('9-5-question')
    ok(c['q'] == q['q']['prompt'] and c['opts'] == 3 and not c['t'] and para[:40] not in pg.inner_text('.qlayer') and focus() == 'qp' and pg.evaluate('said').pop() == '#', '"I have read it": the text is gone, the voice stops, the question is there and the keyboard with it')
    pg.click(f'.qlayer .opt[data-oi="{wrong}"]'); pg.click(LOOK); pg.wait_for_timeout(150); a = pg.evaluate(CARD); pg.click(GO); pg.wait_for_timeout(150)
    ok(a['t'] == para and a['opts'] == 0 and pg.locator(f'.qlayer .opt.sel[data-oi="{wrong}"]').count() == 1 and not rec('9.5', q['id'])['tries'], '"Look again" brings the paragraph back; the answer chosen before is still chosen, no try is used')
    again('9.5'); a = pg.evaluate(CARD); pg.click(GO); pg.wait_for_timeout(150); ok(a['t'] == para and pg.locator(f'.qlayer .opt.sel[data-oi="{wrong}"]').count() == 1, 'the page loaded again before an answer was checked: the paragraph first, then the question with that answer')
    pg.click('.qlayer button:has-text("Check")'); pg.wait_for_timeout(350); fb = pg.inner_text('.qlayer .fb'); c = pg.evaluate(CARD); shot('9-5-wrong')
    ok('The text gives another answer. Look again.' in fb and rec('9.5', q['id'])['tries'] == 1 and c['over'] <= 1, f'a wrong answer points to the text, and its words stand inside the card ({c["over"]} px hidden)')
    pg.click(LOOK); pg.wait_for_timeout(100); pg.click(GO); pg.wait_for_timeout(150); ok(pg.locator(f'.qlayer .opt.sel[data-oi="{wrong}"]').count() == 1 and rec('9.5', q['id'])['tries'] == 1, 'the text read once more after it: still one try')
    again('9.5'); c = pg.evaluate(CARD); ok(c['q'] == q['q']['prompt'] and pg.locator(LOOK).count() == 1, 'the page loaded again after a try: straight to the question, the paragraph is one press away')
    pg.click(f'.qlayer .opt[data-oi="{good}"]'); pg.click('.qlayer button:has-text("Check")'); pg.wait_for_selector('#continueVideo'); pg.click('#continueVideo'); pg.wait_for_timeout(700); r = rec('9.5', q['id'])
    ok(r['ok'] and r['done'] and r['tries'] == 2 and T - .2 < at() < T + 3 and not pg.locator('.qlayer .stop').count(), f'the right answer, and the film goes on from {at():.1f} s')
    pg.click('.track .mk >> nth=0'); pg.wait_for_selector('.qlayer .stop'); pg.wait_for_timeout(200); c = pg.evaluate(CARD); pg.click(LOOK); pg.wait_for_timeout(100); a = pg.evaluate(CARD); pg.click(GO); pg.wait_for_timeout(150)
    ok(c['q'] == q['q']['prompt'] and a['t'] == para and pg.evaluate(CARD)['opts'] == 3 and pg.locator('.qlayer button:has-text("Close & keep watching")').count() == 1, 'the answered question opened again from the bar: the paragraph is one press away there too')
    # words that are typed (the questions with a reading are all to choose from today: one is changed in the page)
    unit(27, '9.7'); pg.evaluate("() => { const x = Core.sec('9.7').stops[0]; x.q = { id: x.q.id, type: 'short', prompt: 'Where was the project?', accept: ['in Hai Phong'], reason: 'Hai Phong', diff: 'M', obj: x.q.obj }; }"); at_question(27, '9.7', 'k1'); pg.click(GO); pg.fill('.qlayer .shortin', 'in a school'); pg.click(LOOK); pg.wait_for_timeout(100); pg.click(GO); pg.wait_for_timeout(150)
    ok(pg.locator('.qlayer .shortin').input_value() == 'in a school', 'typed words are still there after "Look again"')
    # the same question among the wrong answers of the unit
    pg.evaluate("() => { const st = Core.cur(); st.video['9.5'].stops['9.5-k1'] = { done: true, ok: false, tries: 2, everWrong: true }; Core.persist(); }"); pg.evaluate("location.hash='profile'"); pg.wait_for_timeout(500); w = pg.locator('button:has-text("wrong answer")').first; w.wait_for(timeout=5000); w.click(); pg.wait_for_selector('.qcard .qp'); t = pg.inner_text('.qcard')
    ok(q['q']['prompt'] in t and para in t and t.index(para) < t.index(q['q']['prompt']), 'among the wrong answers of the unit the paragraph stands above the question')
    # the look of a primary lesson: a picture, three words to hear, no reading card
    x0 = at_question(22, '4.5', 'k1'); ok(pg.locator('.qlayer .btn.look').count() == 3 and pg.locator('.qlayer svg').count() > 0 and not pg.locator('.readit').count() and x0['look']['t'] in pg.inner_text('.qlayer .qp'), 'English 2 4.5: the picture and its three words, as before')
    # ---- every reading, and the question after it
    if os.environ.get('ONLY') != 'one':
        for g in (26, 27, 28, 29):
            n = two = 0; bad = []
            for c0, z in ALL:
                for y in z['stops'] if c0 == g else []:
                    if not y.get('look'): continue
                    n += 1; at_question(g, z['id'], y['id'].split('-')[1]); a = pg.evaluate(CARD); two += '\n' in a['t']; pg.click(GO); pg.wait_for_timeout(130); e = pg.evaluate(CARD)
                    if a['t'] != y['look']['t'] or a['opts'] or a['null'] or a['over'] > 1 or a['btn'] < 8 or a['below'] > 0 or a['wide'] > 1: bad.append((y['id'], 'text', {k: a[k] for k in ('opts', 'null', 'over', 'btn', 'below', 'wide')}))
                    if e['q'] != y['q']['prompt'] or e['opts'] != 3 or e['over'] > 1 or e['btn'] < 8 or e['wide'] > 1: bad.append((y['id'], 'question', {k: e[k] for k in ('opts', 'over', 'btn', 'wide')}))
            ok(n and not bad, f'English {g - 20}: {n} paragraphs ({two} times two), each fits the player with its button, and so does the question after it {bad[:4]}')
    ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
