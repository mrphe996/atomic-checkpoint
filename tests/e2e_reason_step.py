"""A pause question whose reason counts: a reason the marker does not know is not marked wrong, the learner chooses it from a list (REASON-STEP-01, Codex T03 and T04, 25 Dec 2026).
Who chose tank B never reads "Tank A is right"; the same wrong answer or reason checked again costs no try, also after "Watch again", a reload or in English (DOUBLE-CHECK-01); a question that is opened again
says which reason was chosen, on the card and in the film. What the marker accepts is in tests/stop_answers.mjs. Start the preview first, then: python3 tests/e2e_reason_step.py"""
import os, re, sys
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
SHOW = """async ([f, id, rec]) => { const q = f.type ? f : (await (await fetch('content/' + f + '.json')).json()).sections.flatMap(s => s.stops).find(x => x.q.id === id).q; document.querySelectorAll('#tq').forEach(x => x.remove());
  const h = document.createElement('div'); h.id = 'tq'; document.body.prepend(h); window.R = { done: 0, q, rec: rec || {} }; QE.practice(q, h, { rec: R.rec, seed: 'x', save() { }, onDone() { window.R.done++; } }); }"""
AGAIN = "(" + SHOW + ")([R.q, 0, JSON.parse(JSON.stringify(R.rec))])"   # the card is drawn again from what was saved, as after "Watch again" or a reload
SIGNUP = re.search(r'^SIGNUP = "(.*)"$', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'e2e_redo.py')).read(), re.M).group(1).replace('redo@', 'reason@')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required']); pg = fakevideo(nostory(b.new_page(viewport=dict(width=390, height=844)))); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.QE && window.Core && window.StudyCore'); pg.wait_for_timeout(500)
    typed = lambda t: (pg.fill('#tq input[type=text], #tq textarea', t), pg.click('#tq .qacts .btn.primary'), pg.wait_for_timeout(150))
    pick = lambda t: (pg.click(f'#tq .whybox >> text="{t}"'), pg.wait_for_timeout(60)); check = lambda: (pg.click('#tq .qacts .btn.primary'), pg.wait_for_timeout(150))
    state = lambda: pg.evaluate("({ done: R.done, tries: R.rec.tries, score: R.rec.score, wrong: !!R.rec.everWrong, step: !document.querySelector('#tq .whybox').hidden, hit: document.querySelectorAll('#tq .rubric .hit').length, open: document.querySelectorAll('#tq .whybox .opt:not([disabled])').length, t: document.querySelector('#tq').innerText })")
    tank, bulb = ['stage8-unit09', 's8u09v2k1q'], ['stage7-unit11', 's7u11v3k7q']
    pg.evaluate(SHOW, tank); typed('Tank A because it is deeper'); s = state(); ok(s['done'] == 1 and s['score'] == 1 and not s['step'], 'Tank A with a right reason: full marks at once')
    pg.evaluate(SHOW, tank); typed('Tank B'); s = state(); ok(not s['step'] and s['tries'] == 1 and 'Width does not matter' in s['t'], 'Tank B is wrong and hears why')
    pg.evaluate(SHOW, tank); typed('Tank A because depth does not matter'); s = state(); ok(s['step'] and s['tries'] == 0 and s['done'] == 0, 'Tank A with a reason that is not known: choose the reason, no try is used')
    ok(pg.evaluate("(() => { const a = document.activeElement, b = document.querySelector('#tq .whybox'); return b.contains(a) && b.innerText.startsWith(a.innerText.trim().slice(0, 12)) && a.innerText.length > 5; })()"), 'the keyboard and the screen reader are at the first words of the step')
    check(); ok('Choose a reason first' in state()['t'], 'an empty choice is asked for')
    pick('tank A holds more water.'); check(); s = state(); ok(s['tries'] == 1 and s['done'] == 0 and 'less pressure at the bottom' in s['t'], 'a wrong reason explains itself')
    pick('the water in tank A is deeper.'); check(); s = state(); ok(s['done'] == 1 and s['score'] == 0.5, f"then the right one: done, half ({s['score']})")
    pg.evaluate(SHOW, tank); typed('Tank A as the water presses with a bigger height'); pick('the water in tank A is deeper.'); check(); s = state(); ok(s['done'] == 1 and s['score'] == 1 and not s['wrong'], 'a right reason in unusual words, then chosen: full marks')
    pg.evaluate(SHOW, bulb); typed('The tungsten bulb loses no energy as heat. It is less efficient than the LED.'); s = state(); ok(s['step'] and s['done'] == 0, 'the lamp question: a denied reason is not accepted')
    pick('wastes most of its energy as heat.'); check(); ok('each part' in state()['t'], 'both ideas are needed'); pick('less efficient than the LED.'); check(); s = state(); ok(s['done'] == 1 and s['score'] == 1 and s['hit'] == 2 and s['open'] == 0, 'both chosen: done, both points of the mark scheme, nothing left to press')
    pg.screenshot(path='/tmp/reason.png', full_page=False)
    pg.evaluate(AGAIN); s = state(); ok(s['hit'] == 2 and 'You chose the right reason: The tungsten bulb wastes most of its energy as heat. So the tungsten bulb is less efficient than the LED.' in s['t'], 'opened again: the card says which reasons were chosen')
    # a typed explanation with all the key words: the sentence is chosen, whatever was written with them (KEY-WORDS-01)
    crater, no, yes = ['stage9-unit14', 's9u14v1k8q'], 'It hits more slowly, so it has less kinetic energy and makes a wider crater.', 'It hits faster, so it has more kinetic energy and makes a wider crater.'
    pg.evaluate(SHOW, crater); typed('A marble dropped from higher hits slower, so it carries less kinetic energy and makes a wider crater.'); s = state(); ok(s['step'] and s['tries'] == 0 and s['done'] == 0 and 'has the key words' in s['t'], 'the key words say the opposite: choose the sentence, no try is used')
    pg.screenshot(path='/tmp/keywords.png', full_page=False)
    pick(no); check(); s = state(); ok(s['tries'] == 1 and s['done'] == 0 and 'falls for longer' in s['t'], 'the wrong sentence explains itself'); pick(yes); check(); s = state(); ok(s['done'] == 1 and s['score'] == 0.5 and s['hit'] == 3, f"then the right one: done, half, all points of the mark scheme ({s['hit']})")
    pg.evaluate(AGAIN); s = state(); ok(s['hit'] == 3 and 'You chose the right reason: ' + yes in s['t'], 'opened again: the card says which sentence was chosen')
    pg.evaluate(SHOW, crater); typed(pg.evaluate('R.q.model')); pick(yes); check(); s = state(); ok(s['done'] == 1 and s['score'] == 1 and not s['wrong'], 'the model answer and the right sentence: full marks on the first try')
    pg.evaluate(SHOW, crater); typed('Because it comes from higher up and lands harder on it.'); s = state(); ok(not s['step'] and s['tries'] == 1, 'no key words: marked as before')
    # the same step in Practice (REVERSED-1227), two answers in one (T02-1227), the other tank (T03-1227), and the server's word without the AI (SERVER-WORDS-01)
    coin = pg.evaluate("async () => (await (await fetch('content/stage6-unit06.json')).json()).sections.flatMap(s => s.prac).find(q => q.id === 'p6u06s2n01')"); yes = 'Refraction: the light changes direction as it leaves the water, so it reaches the eye.'
    pg.evaluate(SHOW, [coin, 0]); typed('Refraction means that the light never bends in the water.'); s = state(); ok(s['step'] and s['tries'] == 0 and s['done'] == 0, 'Practice: choose the sentence, no try is used')
    pick('Refraction: the light goes straight on as it leaves the water, so it reaches the eye.'); check(); s = state(); ok(s['tries'] == 1 and s['done'] == 0 and 'what must the light do' in s['t'], 'the wrong sentence explains itself'); pick(yes); check(); s = state(); ok(s['done'] == 1 and s['score'] == 0.5 and s['hit'] == 2, 'then the right one: done, half, both points')
    pg.evaluate(SHOW, [coin, 0]); typed(pg.evaluate('R.q.model')); pick(yes); check(); s = state(); ok(s['done'] == 1 and s['score'] == 1, 'the model answer and the right sentence: full marks')
    pg.evaluate("window.keepAi = QE.aiMark; QE.aiMark = async () => ({ ok: true, frac: 1, hits: [true, true], via: 'keywords' })"); pg.evaluate(SHOW, [coin, 0]); typed('The water lifts the coin up so that we can see it.'); s = state(); ok(s['tries'] == 1 and s['done'] == 0, 'the server has not asked the AI: the marker decides')
    pg.evaluate("QE.aiMark = async () => ({ ok: true, frac: 1, hits: [true, true], via: 'ai' })"); typed('The light takes another way out of the water to us.'); s = state(); ok(s['done'] == 1 and s['score'] == 0.5, 'the AI has read it: its word counts'); pg.evaluate('QE.aiMark = window.keepAi')
    blood = ['stage8-unit02', 's8u02v3k7q']; pg.evaluate(SHOW, blood); typed('O positive is O negative'); s = state(); ok(s['tries'] == 0 and s['done'] == 0 and not s['step'] and 'more than one answer' in s['t'], 'two blood groups: asked which one, no try is used'); typed('O negative'); s = state(); ok(s['done'] == 1 and s['score'] == 1, 'one of them: full marks on the first try')
    pg.evaluate(SHOW, tank); typed('Tank B is shallow so I take the other one.'); s = state(); ok(s['step'] and s['tries'] == 0 and 'Choose the tank' in s['t'], '"the other one" is no name: the step asks for the tank as well')
    # the old remedies for a sting: the idea and the doctors' no are two parts, and who praises a remedy does not get past the second (S7-UT-SAFETY-01)
    sting = pg.evaluate("async () => (await (await fetch('content/stage7-unit08.json')).json()).sections.flatMap(s => s.adv).find(q => q.id === 'u8s4n16')"); good, bad = pg.evaluate("q => [true, false].map(w => q.follow.lines.map(l => l.options.find(o => !!o.ok === w).t))", sting)
    for t in ('so put a lot of both on the skin.', 'so the remedies work very well.', 'and doctors are wrong.'):
        pg.evaluate(SHOW, [sting, 0]); typed('Baking soda neutralises the acid of a bee sting and vinegar neutralises the alkali of a wasp sting. The venom is under the skin, ' + t); a = state(); pick(good[0]); pick(bad[1]); check(); s = state()
        ok(a['step'] and a['tries'] == 0 and s['tries'] == 1 and s['done'] == 0, f'the sting, "{t}": all the key words, and the wrong "no" is not right')
    pg.screenshot(path='/tmp/sting.png', full_page=True); pick(good[1]); check(); s = state(); ok(s['done'] == 1 and s['score'] == 0.5 and s['hit'] == 3, 'then both parts right: done, half')
    pg.evaluate(SHOW, [sting, 0]); typed(pg.evaluate('R.q.model')); [pick(t) for t in good]; check(); s = state(); ok(s['done'] == 1 and s['score'] == 1 and s['hit'] == 3, 'the model answer and both right parts: full marks')
    # who is meant
    pg.evaluate(SHOW, tank); typed('It’s A because it is deeper.'); s = state(); ok(s['done'] == 1 and s['score'] == 1 and not s['step'], 'a curly apostrophe changes nothing: full marks at once')
    for t in ('A is wrong, I choose B', 'It isn’t A, it’s B because it is wider', 'B because the water is deeper in A'):
        pg.evaluate(SHOW, tank); typed(t); s = state(); ok(not s['step'] and s['tries'] == 1 and 'Tank A is right' not in s['t'] and 'Width does not matter' in s['t'], f'“{t}” chose B: wrong, told why, never “Tank A is right”')
    pg.evaluate(SHOW, tank); typed('A or B because one is deeper'); s = state(); ok(s['step'] and s['tries'] == 0 and 'Tank A is right' not in s['t'] and 'Choose the tank' in s['t'], 'no clear tank: the step asks for the tank as well, no try is used')
    ok([x[-2] for x in pg.locator('#tq .whybox .opts').first.locator('.ot').all_inner_texts()] == ['A', 'B'], 'the two tanks stand in their own order, so that letter A is tank A')
    pick('tank A.'); check(); ok('each part' in state()['t'], 'the tank alone is not enough'); pick('the water in tank A is deeper.'); check(); s = state(); ok(s['done'] == 1 and s['score'] == 1, 'tank and reason chosen: full marks')
    pg.evaluate(SHOW, tank); typed('A because of its shape'); pg.evaluate(AGAIN); s = state(); ok(not s['step'], 'left before a reason was checked: the text can be changed'); typed('A because it is deeper'); rec = pg.evaluate('R.rec'); ok(rec['typed'] == 'A because of its shape' and rec['resp'] == 'A because it is deeper' and rec['score'] == 1, 'the first answer stays in the record beside the last one')
    # the same wrong answer again
    pg.evaluate(SHOW, tank); typed('Tank B'); check(); check(); s = state(); ok(s['tries'] == 1 and 'Change your answer first' in s['t'], 'the same wrong answer checked three times: one try')
    pg.evaluate(AGAIN); check(); s = state(); ok(s['tries'] == 1 and 'Change your answer first' in s['t'], 'drawn again with the answer still in the box: still one try'); typed('Tank A'); s = state(); ok(s['done'] == 1 and s['score'] == 0.5, 'a changed answer counts')
    pg.evaluate(SHOW, tank); typed('A is 2 m deep. It has higher pressure because it is narrow.'); s = state(); ok(s['step'] and s['tries'] == 0 and 'Tank A is right' in s['t'], 'a true fact as a false cause: choose the reason')
    pick('tank A is narrower.'); check(); check(); s = state(); ok(s['tries'] == 1 and 'Change your answer first' in s['t'], 'the same wrong reason checked twice: one try')
    pg.evaluate(AGAIN); s = state(); ok(s['step'] and pg.inner_text('#tq .whybox .opt.sel .ot') == 'tank A is narrower.', 'drawn again in the middle of the step: it goes on there'); check(); ok(state()['tries'] == 1, 'the same wrong reason after that: still one try')
    pick('the water in tank A is deeper.'); check(); s = state(); rec = pg.evaluate('R.rec'); ok(s['done'] == 1 and s['score'] == 0.5, 'another reason counts: right on the second try')
    ok(rec['typed'] == rec['firstWrong'] == rec['resp'] == 'A is 2 m deep. It has higher pressure because it is narrow.' and rec['why'] == ['The pressure at the bottom is greater because the water in tank A is deeper.'] and rec['ok'] and rec['tries'] == 2, 'the record keeps what was typed, the reason chosen, the result')
    pg.evaluate(AGAIN); ok('You chose the right reason: The pressure at the bottom is greater because the water in tank A is deeper.' in state()['t'], 'opened again: the card says which reason was chosen')
    num = dict(id='t1', type='num', prompt='2 + 3', answer=5, unit='×', units=['×'], tol=0, bare=True, errs=[], diff='M', obj='O1')
    pg.evaluate(SHOW, [num, 0]); typed('4'); pg.fill('#tq input', '6'); pg.evaluate(AGAIN); check(); ok(state()['tries'] == 2, 'a number changed but not yet checked before the card was drawn again counts as a new answer')
    pg.evaluate(SHOW, ['stage24-unit02', 'e4u02s1k01']); wrong = pg.evaluate("R.q.options.findIndex(o => !o.ok)"); tap = lambda i: pg.click(f'#tq .opt[data-oi="{i}"]')
    tap(wrong); check(); check(); pg.evaluate(AGAIN); check(); s = state(); ok(s['tries'] == 1 and 'Change your answer first' in s['t'], 'English: the same wrong option checked again costs no try'); tap(pg.evaluate("R.q.options.findIndex(o => o.ok)")); check(); s = state(); ok(s['done'] == 1 and s['score'] == 0.5, 'English: another option counts')
    # the same answer given in another order: ticks, labels, a space typed after the word (independent check, 25 Dec 2026)
    pg.evaluate(SHOW, [dict(id='t2', type='multi', fixed=True, prompt='Which are even?', options=[dict(t='1'), dict(t='2', ok=True), dict(t='3'), dict(t='4', ok=True)], diff='M', obj='O1'), 0]); tap(0); tap(2); check(); tap(0); tap(0); check(); s = state(); ok(s['tries'] == 1 and 'Change your answer first' in s['t'], 'two options ticked in another order: the same answer, no try'); [tap(i) for i in range(4)]; check(); s = state(); ok(s['done'] == 1 and s['score'] == 0.5, 'other options count')
    q = pg.evaluate("(async () => (await (await fetch('content/stage7-unit03.json')).json()).sections.flatMap(s => s.req).find(q => q.type === 'label'))()"); pg.evaluate(SHOW, [q, 0]); K = list(q['spots']); V = [q['spots'][k] for k in K]; sel = pg.locator('#tq .selgrid select')
    [sel.nth(i).select_option(V[(i + 1) % len(K)]) for i in range(len(K))]; check(); a = state()['tries']; sel.nth(0).select_option(''); sel.nth(0).select_option(V[1 % len(K)]); check(); s = state(); ok(a == s['tries'] == 1, f'a label taken off and put back on the same place: the same answer ({len(K)} labels)')
    pg.evaluate(SHOW, tank); typed('Tank B'); typed('Tank B '); s = state(); ok(s['tries'] == 1, 'a space after the same words: the same answer')
    # in the film
    pg.evaluate("document.querySelector('#tq').remove()"); pg.evaluate(SIGNUP); pg.wait_for_timeout(1200)
    film = "(async () => { if (Core.STAGE !== 8) await Core.switchStage(8); await Core.switchUnit(9); location.hash = '#x'; setTimeout(() => { location.hash = '#v-9-2'; }, 60); })()"
    stop = "Core.cur().video['9.2'].stops.s8u09v2k1"
    def to_question():
        pg.evaluate(film); pg.wait_for_selector('.player video'); pg.wait_for_function("document.querySelector('.player video').readyState >= 1", timeout=20000)
        pg.evaluate("(() => { const v = document.querySelector('.player video'), s = Core.C.sections.find(s => s.id === '9.2'); v.muted = true; v.currentTime = s.lv.times.s8u09v2k1 - 0.7; v.play().catch(() => { }); })()"); pg.wait_for_selector('.qlayer .stop .shortin', timeout=10000)
    to_question(); pg.fill('.qlayer .shortin', 'Tank B'); pg.click('.qlayer .qacts .btn.primary'); pg.wait_for_timeout(200); pg.evaluate("Core.flush && Core.flush()"); pg.goto('about:blank'); pg.goto(BASE); pg.wait_for_function('window.QE && window.Core && Core.cur && Core.cur()'); pg.wait_for_timeout(600)
    to_question(); ok(pg.input_value('.qlayer .shortin') == 'Tank B' and pg.evaluate(stop + '.tries') == 1, 'film, after a reload: the wrong answer is still in the box, one try is used'); pg.click('.qlayer .qacts .btn.primary'); pg.wait_for_timeout(200)
    ok(pg.evaluate(stop + '.tries') == 1 and 'Change your answer first' in pg.inner_text('.qlayer'), 'film, after a reload: the same wrong answer costs no second try')
    pg.fill('.qlayer .shortin', 'A because it is thin'); pg.click('.qlayer .qacts .btn.primary'); pg.click('.qlayer .whybox >> text="the water in tank A is deeper."'); pg.click('.qlayer .qacts .btn.primary'); pg.wait_for_selector('#continueVideo')
    pg.evaluate("(() => { const v = document.querySelector('.player video'); document.querySelector('#continueVideo').click(); v.pause(); document.querySelector('.mk.done').click(); })()"); pg.wait_for_timeout(400); pg.wait_for_selector('.qlayer .stop', timeout=3000); t = pg.inner_text('.qlayer .stop'); r = pg.evaluate(stop)   # all in one breath: the word of the film that it plays comes after the question is open, and must not close it
    ok('You chose the right reason: The pressure at the bottom is greater because the water in tank A is deeper.' in t and pg.input_value('.qlayer .shortin') == '', 'film, a finished question opened again: one line says which reason was chosen, the question starts afresh')
    ok(r['typed'] == r['firstWrong'] == 'Tank B' and r['resp'] == 'A because it is thin' and r['ok'] and r['tries'] == 2 and r['score'] == 0.5, 'film: the record keeps the first answer, the corrected reason, the result')
    pg.locator('.qlayer .stop').screenshot(path='/tmp/reason-film.png')
    ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
