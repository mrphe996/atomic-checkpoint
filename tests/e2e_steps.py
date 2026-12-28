"""Show your working (steps questions), Maths Stage 7 Unit 5: practice feedback (trap message + the angle actually found drawn in red),
either method marked right, the box fits a phone, and the Unit Test paper shows the figure and the working lines.
The question with a reason to choose and a drawn wrong angle is in the reserve since 19 Dec 2026; the Unit Test keys are private, so the marking is tried on it too."""
import json, os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
d = json.load(open('web/content/stage17-unit05.json'))
Q = {q['id']: q for s in d['sections'] for k in ('req', 'prac', 'adv', 'more', 'reserve') for q in s.get(k, [])}
q = Q['m7u05s2p08']
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 360, 'height': 900}, reduced_motion='reduce'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
    pg.evaluate("""(q)=>{ const m=document.querySelector('main')||document.getElementById('main')||document.body; m.innerHTML='<section class="card"><div id=h class="qcard"></div></section>'; QE.practice(q, document.getElementById('h'), {rec:{tries:0}, seed:'s', save(){}, onDone(){}}); }""", q)
    pg.wait_for_selector('.stepsbox')
    ok(pg.query_selector('.qbody > .fig svg') is not None and 'Show your working' in pg.inner_text('.stepsbox'), 'S1 Figure and the working box are shown')
    pg.click('.stepl li:first-child .mqf, .stepl li:first-child input'); pg.keyboard.type('180-130=50'); pg.fill('.stepfin', '50'); pg.click('#h button:has-text("Check")'); pg.wait_for_timeout(300)
    ok('interior' not in pg.inner_text('.fb') and 'inside the triangle at C' in pg.inner_text('.fb'), 'S2 Wrong angle found: the feedback names it')
    ok(pg.evaluate("document.querySelector('.qbody > .fig').innerHTML.includes('#C0392B')"), 'S3 The angle the learner found is drawn in red on the figure')
    pg.click('.stepadd'); ok(len(pg.query_selector_all('.stepl li')) == 2, 'S4 A working line can be added')
    over = pg.evaluate("[...document.querySelectorAll('.stepsbox, .stepsbox *:not(svg):not(svg *)')].some(e => e.getBoundingClientRect().right > innerWidth + 1)")
    ok(not over, 'S5 Phone 360 px: nothing in the working box runs off the screen')
    pg.fill('.stepfin', '75'); pg.select_option('.stepwhy', '0'); pg.click('#h button:has-text("Check again")'); pg.wait_for_timeout(300)
    ok('Correct' in pg.inner_text('.fb'), 'S6 Right answer with the right reason is marked correct')
    r = pg.evaluate("""(q)=>{ const m = q.methods[q.methods.length-1], g = (w, v, why) => GradeCore.grade(q,{w, v:String(v), why}).frac; return [g([m.join(' + 0 = ')], q.answer, q.why.ok), g([String(m[0])], 1, null), g([], q.answer, q.why.ok), g([], q.answer, 1)]; }""", q)
    ok(len(q['methods']) == 2 and r[0] == 1 and 0 < r[1] < 1 and r[2] == 1 and r[3] < 1, f'S7 Marking: other method right, method marks for a right first step, answer alone right, a wrong reason costs its part {r}')
    pub = [x for x in d['tests']['A'] if x['type'] == 'steps'][0]
    ok(all(k not in pub for k in ('answer', 'methods', 'traps', 'model')), 'S8 The public paper has no answers, methods or traps')
    pg.evaluate("""(q)=>{ const m=document.querySelector('main')||document.getElementById('main')||document.body; m.innerHTML='<div id=h class="qcard"></div>'; QE.renderBody(q, document.getElementById('h'), {seed:'x'}); }""", pub)
    ok(pg.query_selector('#h .fig svg') is not None and pg.query_selector('#h .stepfin') is not None, 'S9 Unit Test question shows its figure, working lines and answer box')
    # a wrong answer without a reason of its own: the hint stands there once, and never as the reason why the answer is wrong; each step of the solution has one number
    pg.evaluate("()=>{ const m=document.querySelector('main')||document.body; m.innerHTML='<div id=h class=\"qcard\"></div>'; QE.practice({ id: 'x', type: 'num', prompt: 'Work out 2 + 5.', answer: 7, unit: '', tol: 0, units: [''], hint: 'Count on from 5.', reason: 'Method: count on. Step 1 (M1): start at 5. Step 2 (A1): two more is 7.' }, document.getElementById('h'), { rec: { tries: 0 }, seed: 's', save() {}, onDone() {} }); }")
    pg.fill('#h .qbody input', '3'); pg.click('#h button:has-text("Check")'); pg.wait_for_timeout(250); one = pg.inner_text('#h .fb'); pg.fill('#h .qbody input', '4'); pg.click('#h button:has-text("Check again")'); pg.wait_for_timeout(250); two = pg.inner_text('#h .fb')
    ok(one.count('Count on from 5.') == 1 and 'Count on from 5.' not in two and 'Why that answer' not in two, 'S11 The hint stands under a wrong answer once, and not as the reason why it is wrong')
    ok(pg.eval_on_selector_all('#h .steps .stx', 'l => l.map(x => x.textContent)') == ['Start at 5.', 'Two more is 7.'] and 'Method: count on.' in two and 'Step 1' not in two, 'S12 Each step has one number, and the method stands above them')
    ok(not errs, 'S10 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
