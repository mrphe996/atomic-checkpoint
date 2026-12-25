"""A pause question whose reason counts: a reason the marker does not know is not marked wrong, the learner chooses it from a list (REASON-STEP-01, Codex T03 and T04, 25 Dec 2026).
What the marker accepts is in tests/stop_answers.mjs. Start the preview first, then: python3 tests/e2e_reason_step.py"""
import os, sys
from playwright.sync_api import sync_playwright
from _nostory import nostory
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
SHOW = """async ([f, id]) => { const q = (await (await fetch('content/' + f + '.json')).json()).sections.flatMap(s => s.stops).find(x => x.q.id === id).q; document.querySelectorAll('#tq').forEach(x => x.remove());
  const h = document.createElement('div'); h.id = 'tq'; document.body.prepend(h); window.R = { done: 0 }; window.R.rec = QE.practice(q, h, { rec: {}, seed: 'x', save() { }, onDone() { window.R.done++; } }); }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = nostory(b.new_page(viewport=dict(width=390, height=844))); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.QE && window.Core && window.StudyCore'); pg.wait_for_timeout(500)
    typed = lambda t: (pg.fill('#tq input[type=text], #tq textarea', t), pg.click('#tq .qacts .btn.primary'), pg.wait_for_timeout(150))
    pick = lambda t: (pg.click(f'#tq .whybox >> text="{t}"'), pg.wait_for_timeout(60)); check = lambda: (pg.click('#tq .qacts .btn.primary'), pg.wait_for_timeout(150))
    state = lambda: pg.evaluate("({ done: R.done, tries: R.rec.tries, score: R.rec.score, wrong: !!R.rec.everWrong, step: !document.querySelector('#tq .whybox').hidden, hit: document.querySelectorAll('#tq .rubric .hit').length, open: document.querySelectorAll('#tq .whybox .opt:not([disabled])').length, t: document.querySelector('#tq').innerText })")
    tank, bulb = ['stage8-unit09', 's8u09v2k1q'], ['stage7-unit11', 's7u11v3k7q']
    pg.evaluate(SHOW, tank); typed('Tank A because it is deeper'); s = state(); ok(s['done'] == 1 and s['score'] == 1 and not s['step'], 'Tank A with a right reason: full marks at once')
    pg.evaluate(SHOW, tank); typed('Tank B'); s = state(); ok(not s['step'] and s['tries'] == 1 and 'Width does not matter' in s['t'], 'Tank B is wrong and hears why')
    pg.evaluate(SHOW, tank); typed('Tank A because depth does not matter'); s = state(); ok(s['step'] and s['tries'] == 0 and s['done'] == 0, 'Tank A with a reason that is not known: choose the reason, no try is used')
    check(); ok('Choose a reason first' in state()['t'], 'an empty choice is asked for')
    pick('tank A holds more water.'); check(); s = state(); ok(s['tries'] == 1 and s['done'] == 0 and 'less pressure at the bottom' in s['t'], 'a wrong reason explains itself')
    pick('the water in tank A is deeper.'); check(); s = state(); ok(s['done'] == 1 and s['score'] == 0.5, f"then the right one: done, half ({s['score']})")
    pg.evaluate(SHOW, tank); typed('Tank A as the water presses with a bigger height'); pick('the water in tank A is deeper.'); check(); s = state(); ok(s['done'] == 1 and s['score'] == 1 and not s['wrong'], 'a right reason in unusual words, then chosen: full marks')
    pg.evaluate(SHOW, bulb); typed('The tungsten bulb loses no energy as heat. It is less efficient than the LED.'); s = state(); ok(s['step'] and s['done'] == 0, 'the lamp question: a denied reason is not accepted')
    pick('wastes most of its energy as heat.'); check(); ok('each part' in state()['t'], 'both ideas are needed'); pick('less efficient than the LED.'); check(); s = state(); ok(s['done'] == 1 and s['score'] == 1 and s['hit'] == 2 and s['open'] == 0, 'both chosen: done, both points of the mark scheme, nothing left to press')
    pg.screenshot(path='/tmp/reason.png', full_page=False)
    ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
