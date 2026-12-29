"""Repairs of the review of 27 Dec 2026, each seen the way a learner or a parent meets it. Needs the preview server.   python3 tests/e2e_fixes_1227.py
  P  a Unit Test with a matching question prints; the matching table of a worksheet keeps its words whole
  S  the speaker button of Stages 1 and 2 (Science, Maths) reads the question, in practice and in the Unit Test
  W  "Say the word" has no internal code; no page of a closed Unit Test says "undefined"; an e-mail address is not turned into a picture
  C  course cards and the Prices page have one price; the four levels have four colours, and Medium is yellow in a lesson, too
  F  an End of Unit paper and a Progress Check table fit a phone; the films of Maths 4 start at 0.8
Films that name another lesson: e2e_film_cards.py. Words and drawings: library.test.mjs, learner-leftovers.test.mjs."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo, testkeys, config
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
HEAR = "() => { window.__said = []; speechSynthesis.speak = u => window.__said.push(u.text); const P = window.Audio; window.Audio = function (u) { window.__said.push('file ' + u); return new P(u); }; }"
DONE = "() => { const st = Core.cur(); Core.C.sections.forEach(s => { const v = Core.vstate(st, s.id); v.completed = true; s.stops.forEach(x => v.stops[x.id] = { done: true, ok: true, tries: 1 }); s.req.forEach(q => st.items[q.id] = { done: true, ok: true, tries: 1, score: 1 }); }); Core.persist(); }"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required']); errs = []
    def page(phone=False, **cfg):
        x = b.new_context(viewport={'width': 390, 'height': 844} if phone else {'width': 1280, 'height': 900}, is_mobile=phone, has_touch=phone, reduced_motion='reduce'); pg = fakevideo(nostory(x.new_page())); pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
        if cfg: config(pg, **cfg)
        pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.AtomicApp'); pg.wait_for_timeout(500); return pg
    def learner(pg, stage, unit=1, tester=True):
        pg.evaluate("""async ([s, u, tester]) => { if (!Core.cur || !Core.cur()) { await Backend.signUp({ email: 'fix1227@example.com', password: 'password123', name: 'Fix Kid', birthYear: 2013, grade: 'Year 7', stage: s, country: 'VN', schoolOther: 'Camday', tester }); await Core.boot(Core.C); }
          try { await Core.enrol(s, '0'); } catch (e) { } await Core.switchStage(s); await Core.switchUnit(u); }""", [stage, unit, tester]); pg.wait_for_timeout(500)
    def go(pg, h, sel=None): pg.evaluate(f"location.hash='x';location.hash='{h}'"); pg.wait_for_selector(sel, timeout=15000) if sel else pg.wait_for_timeout(900)
    text = lambda pg, sel='#main': pg.inner_text(sel)
    pg = page()

    # P: Maths 9 Unit 1 Paper A has a matching question, which the browser gets without its pairs
    learner(pg, 19, 1); pg.evaluate("() => { const f = [{ id: 'f1', n: 1, form: 'A', status: 'final', score: 10, max: 30, pct: 33, passed: false, per: {}, byObj: {}, weak: [], remed: [] }]; Core.cur().test.attempts = f; Backend.attempts = async () => f; }")
    go(pg, 'utprint'); pg.wait_for_timeout(900); n = pg.evaluate("Core.C.tests.A.length"); ok(pg.locator('.pcprint .pcq').count() == n and pg.locator('.pcprint .pcq[data-type=match] table tr').count() > 2, f"P1 Maths 9 Unit 1: {pg.locator('.pcprint .pcq').count()} of {n} questions on the printed Paper A, the matching one with its rows")
    learner(pg, 7, 1); go(pg, 'ws-1-1', '.a4'); pg.wait_for_timeout(700)
    m = pg.evaluate("""() => { const t = [...document.querySelectorAll('.a4 table')].find(t => /Physics/.test(t.innerText) && /planets/.test(t.innerText)); return t && [getComputedStyle(t).display, Math.max(...[...t.rows].map(r => r.getBoundingClientRect().height)), Math.min(...[...t.querySelectorAll('td')].filter(c => c.innerText.trim().length > 6).map(c => c.getBoundingClientRect().width))]; }""")
    ok(m and m[0] == 'table' and m[1] < 60 and m[2] > 60, f'P2 worksheet 1.1 of Science 7: the matching table is a table {m}')

    # S (a new page each time: an exam room does not let go)
    for st, word in ((1, 'ALIVE'), (11, 'ducks')):
        pg.context.close(); pg = page(); testkeys(pg, f'stage{st}-unit01'); learner(pg, st, 1); pg.evaluate(HEAR); pg.evaluate(DONE); pg.evaluate("() => { Core.cur().items = {}; Core.persist(); }"); go(pg, 'ex-1-1', '.tp-play'); pg.click('.tp-play'); pg.wait_for_selector('.spk'); pg.wait_for_timeout(500); pg.click('.spk'); pg.wait_for_timeout(300)
        a = pg.evaluate("window.__said.splice(0)"); ok(a and word in a[-1], f'S practice of course {st}: the button says {a[-1:]}')
        pg.evaluate(DONE); pg.click('.tp-tools .tp-x') if pg.locator('.tp-tools .tp-x').count() else None; go(pg, 'test', '#startTest'); pg.click('#startTest'); pg.wait_for_selector('.tp-test .spk', timeout=15000); pg.wait_for_timeout(600); pg.evaluate("window.__said.splice(0)"); pg.click('.tp-test .spk'); pg.wait_for_timeout(500)
        a = pg.evaluate("window.__said.splice(0)"); q = pg.evaluate("(Core.C.tests.A || [])[0].prompt"); ok(a and any(w in a[-1] for w in q.split() if len(w) > 3), f'S Unit Test of course {st}: the button says {a[-1:]}')
    pg.context.close(); pg = page()

    # W
    learner(pg, 5, 3); pg.evaluate(DONE); s, q = pg.evaluate("(() => { for (const s of Core.C.sections) { const q = s.req.find(q => q.type === 'say'); if (q) return [s.id, q.id]; } })()")
    t = pg.evaluate("""([s, id]) => { const h = document.createElement('div'); document.body.append(h); QE.practice(Core.sec(s).req.find(q => q.id === id), h, { rec: { tries: 0 }, save: () => { }, onDone: () => { } }); const t = h.innerText; h.remove(); return t; }""", [s, q]); ok('Say the word' in t and not re.search(r'p5u\d|\bO\d\b', t), f'W1 the card of {q}: {t[:60]!r}')
    pg.context.close(); pg = page(); learner(pg, 25, 1, tester=False); pg.evaluate(DONE); pg.evaluate("() => { Core.cur().items = {}; Core.persist(); }"); go(pg, 'test'); a = text(pg)
    n = re.findall(r'\n(\d+ Core questions)', a); ok('undefined' not in a and len(n) == 6, f'W2 the closed Unit Test of English 5 names what is left, one line a lesson: {n}')   # every type has a name: learner-leftovers.test.mjs
    a = pg.evaluate("""async () => { const out = []; for (const t of ['Write to an.nguyen@school or me@cat.vn', '@ball@ball@ball shows how many children?']) { const d = document.createElement('p'); d.textContent = t; document.body.append(d); await new Promise(r => setTimeout(r, 80)); out.push([d.querySelectorAll('svg').length, d.textContent.replace(/\\s+/g, ' ').trim()]); d.remove(); } return out; }""")
    ok(a[0] == [0, 'Write to an.nguyen@school or me@cat.vn'] and a[1][0] == 3, f'W3 an e-mail address stays as it is, three pictures side by side are three pictures {a}')

    # C: what a card says is what the Prices page says
    c = pg.evaluate("() => { const h = document.createElement('p'); h.textContent = '🟢🟡🔴⚫'; document.body.append(h); return new Promise(r => setTimeout(() => { const n = [...h.querySelectorAll('svg')].map(s => s.outerHTML); h.remove(); r(new Set(n).size); }, 150)); }")
    d = pg.evaluate("""() => { const f = d => { const h = document.createElement('div'); document.body.append(h); QE.practice({ id: 'x', type: 'mcq', diff: d, prompt: 'p', options: [{ t: 'a', ok: true }, { t: 'b' }] }, h, { rec: { tries: 0 }, save: () => { }, onDone: () => { } }); const c = getComputedStyle(h.querySelector('.qpill i')).backgroundColor; h.remove(); return c; }; return [f('M'), f('H')]; }""")
    ok(c == 4 and d == ['rgb(217, 181, 0)', 'rgb(214, 69, 69)'], f'C1 four levels, {c} different dots; Medium and Hard in a lesson are {d}')
    pg.context.close(); pg = page(PAYOS='on'); go(pg, 'pricing'); price = re.search(r'\d{1,3}(?:\.\d{3})+ ?đ', text(pg)); go(pg, 'courses'); t = text(pg)
    ok(price and 'US$49' not in t and price.group(0).replace(' ', '') in t.replace(' ', ''), f'C2 course cards say {price and price.group(0)}, as the Prices page does')
    pg.context.close(); pg = page(phone=True)

    # F
    wide = []
    for st, u in ((17, 1), (18, 13), (19, 2), (13, 1)):
        learner(pg, st, u); go(pg, 'eou', '#pcSheet'); pg.wait_for_timeout(700); w = pg.evaluate("Math.max(...[...document.querySelectorAll('#pcSheet *')].filter(e => !e.closest('svg, .pclead')).map(e => e.getBoundingClientRect().right)) - document.querySelector('.pcprint').getBoundingClientRect().right"); wide += [(st, u, round(w))] if w > 0 else []
    ok(not wide, f'F1 End of Unit papers of Maths 3, 7, 8 and 9 stay inside the sheet on a phone {wide}')
    learner(pg, 14, 1); pg.evaluate(DONE); go(pg, 'v-1-1', 'button[aria-label="Playback speed"]'); pg.wait_for_function("document.querySelector('.player video').readyState >= 1", timeout=20000); pg.wait_for_timeout(200); a = [pg.inner_text('button[aria-label="Playback speed"]'), pg.evaluate("document.querySelector('.player video').playbackRate")]
    learner(pg, 13, 1); pg.evaluate(DONE); go(pg, 'v-1-1', 'button[aria-label="Playback speed"]'); ok(a == ['0.8×', 0.8] and pg.inner_text('button[aria-label="Playback speed"]') == '1×', f'F2 a film of Maths 4 starts at {a}, a film of Maths 3 at 1×')
    ok(not errs, f'no page errors {errs[:3]}'); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
