"""Redo wrong answers: a pause question answered wrongly comes back once, as itself, and never brings a question of another lesson with it.
The four pairs that shared one code until 24 Dec 2026 (ESL 4 lessons 2.1 and 2.2, ESL 5 lessons 6.2 and 6.5), each in both directions,
with a mistake made before the codes were split, and no two questions of one unit with the same code anywhere.
A redo can be done again (Codex, 25 Dec: a question put right on the second try opened locked for ever): a go that was not right first time is kept, and opening the
question again starts a new one; a go left half-way goes on. The same in the Question Bank, in Revise by topic, in the review after a test, and with two tabs.
Start the preview first: node tools/write-config.mjs && node tools/dev-server.mjs &   then: python3 tests/e2e_redo.py"""
import os, sys, json, glob, collections
from playwright.sync_api import sync_playwright
from _nostory import at as turn
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
twice = []
for f in sorted(glob.glob(os.path.join(ROOT, 'web/content/stage*-unit*.json'))):
    d = json.load(open(f)); n = collections.Counter(q['id'] for s in d['sections'] for k in ('req', 'prac', 'adv', 'more', 'ext') for q in s.get(k) or []) + collections.Counter(x['q']['id'] for s in d['sections'] for x in s.get('stops', []))
    twice += [f'{os.path.basename(f)[:-5]} {i}' for i, c in n.items() if c > 1]
ok(not twice, f'no question code stands twice in one unit {twice[:6]}')
SIGNUP = "(async()=>{ await Backend.signUp({email:'redo@example.com',password:'password123',name:'Ana',birthYear:2008,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); Backend.devTester(Core.cur().id); await Core.boot(Core.C); })()"
PAIRS = [(24, 2, '2.1', '2.2', 0), (24, 2, '2.1', '2.2', 1), (25, 6, '6.2', '6.5', 0), (25, 6, '6.2', '6.5', 1)]
# state: every pause answered; `wrong` = the lessons whose pause i went wrong the first time; `old` = written by the site before the split (the shared code in stopsWrong)
# `open` = the lessons the learner has been in; the others have no record at all (Codex, 24 Dec: a mistake in the later lesson brought back a question never met)
SET = """([a, b, i, wrong, old, open]) => { const st = Core.cur(), S = id => Core.C.sections.find(s => s.id === id); st.stopsWrong = {}; st.mastered = {}; st.drill = {}; st.items = {};
  st.video = {}; for (const id of open || [a, b]) { const s = S(id); st.video[id] = { completed: true, pos: 0, stops: Object.fromEntries(s.stops.map((x, k) => [x.id, wrong.includes(id) && k === i ? { done: true, ok: true, tries: 2, everWrong: true } : { done: true, ok: true, tries: 1 }])) }; if (wrong.includes(id)) st.stopsWrong[old ? S(a).stops[i].q.id : s.stops[i].q.id] = true; }
  Core.persist(); return Object.fromEntries([a, b].map(id => [id, S(id).stops[i].q.prompt])); }"""
def redo(pg):
    pg.evaluate("location.hash='#x';location.hash='#profile'"); pg.wait_for_selector('#tileWrong'); pg.wait_for_timeout(150); n = pg.inner_text('#tileWrong small'); pg.click('#tileWrong'); pg.wait_for_timeout(250)
    return n, [x.strip() for x in pg.evaluate("[...document.querySelectorAll('.qcard .qp')].map(e => e.textContent)")]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore'); pg.evaluate(SIGNUP); pg.wait_for_timeout(1500)
    for stg, u, a, c, i in PAIRS:
        pg.evaluate("async ([s, u]) => { if (Core.STAGE !== s) await Core.switchStage(s); await Core.switchUnit(u); location.hash = '#u-' + u; }", [stg, u]); pg.wait_for_timeout(500)
        for old in (False, True):
            for wrong in ([a], [c], [a, c]):
                t = pg.evaluate(SET, [a, c, i, wrong, old]); n, seen = redo(pg); want = [t[x] for x in wrong]
                ok(sorted(seen) == sorted(want), f'course {stg} pause {i + 1}, wrong in {" and ".join(wrong)}{" before the split" if old else ""}: {n}' + ('' if sorted(seen) == sorted(want) else f' · shown {seen} · wanted {want}'))
        for old in (False, True):
            for x in (a, c):
                t = pg.evaluate(SET, [a, c, i, [x], old, [x]]); n, seen = redo(pg); o = 'never opened the other lesson' + (', before the split' if old else '')
                ok(seen == [t[x]], f'course {stg} pause {i + 1}, wrong in {x}, {o}: {n}' + ('' if seen == [t[x]] else f' · shown {seen}'))
                pg.evaluate("([id, i]) => { const st = Core.cur(), q = Core.C.sections.find(s => s.id === id).stops[i].q; (st.mastered = st.mastered || {})[q.id] = true; Core.persist(); Core.flush(); }", [x, i])
                n, seen = redo(pg); ok(seen == [], f'course {stg} pause {i + 1}, {x} put right in the drill, {o}: {n} {seen}')
    # right first time in the drill: this one leaves the list, the other lesson's stays; closing and opening the page changes nothing
    pg.evaluate("async () => { await Core.switchStage(24); await Core.switchUnit(2); }"); t = pg.evaluate(SET, ['2.1', '2.2', 1, ['2.1', '2.2'], False]); redo(pg)
    card = pg.locator('.qcard', has_text=t['2.2']); turn(pg, card); card.locator('.opt', has_text='in Africa').click(); btn = card.locator('button', has_text='Check'); btn.click() if btn.count() else None; pg.wait_for_timeout(400)
    pg.evaluate("Core.flush()"); pg.wait_for_timeout(300); pg.goto(BASE + '#profile'); pg.wait_for_function('window.Core && Core.C && Core.cur()'); pg.wait_for_timeout(800); n, seen = redo(pg)
    ok(seen == [t['2.1']], f'answered in the drill, page opened again: {n} {seen}')
    # ---- a redo can be done again ----
    def reopen(pg): pg.evaluate("Core.flush()"); pg.wait_for_timeout(200); pg.goto(BASE + '#x'); pg.reload(); pg.wait_for_function('window.Core && Core.C && Core.cur()'); pg.wait_for_timeout(500)
    def card(pg, prompt): turn(pg, pg.locator('.qcard', has_text=prompt)); return pg.locator('.qcard', has_text=prompt)   # one question at a time: turn to it
    def tap(pg, prompt, o): c = card(pg, prompt); (c.locator(f'.opt[data-oi="{o}"]') if type(o) is int else c.locator('.opt', has_text=o)).click(); c.locator('button', has_text='Check').click(); pg.wait_for_timeout(350); return c.inner_text()
    def is_open(pg, prompt): c = card(pg, prompt); return c.count() == 1 and c.locator('button', has_text='Check').count() == 1 and c.locator('.opt[disabled]').count() == 0
    def is_new(pg, prompt): return is_open(pg, prompt) and card(pg, prompt).locator('.opt.sel').count() == 0 and not card(pg, prompt).locator('.fb').inner_text().strip()
    GOES = "([ns, id]) => { const r = ((Core.cur().drill || {})[ns + ':' + id]) || {}; return [r, ...(r.again || [])].map(g => [g.tries || 0, !!g.ok, !!g.done]); }"
    XP = 'Core.xpNow()'
    for stg, u, a, c, i, no, yes, name in [(24, 2, '2.1', '2.2', 1, 'in India', 'in Africa', 'Sahara'), (24, 2, '2.1', '2.2', 0, 'ocean', 'desert', 'desert'), (25, 6, '6.2', '6.5', 1, 'forests', 'water ice', 'Mars'), (25, 6, '6.2', '6.5', 0, 'argument', 'discussion', 'discussion')]:
        pg.evaluate("async ([s, u]) => { if (Core.STAGE !== s) await Core.switchStage(s); await Core.switchUnit(u); }", [stg, u]); t = pg.evaluate(SET, [a, c, i, [a, c], False]); both = sorted([t[a], t[c]]); gid = ['wrong', pg.evaluate("([id, i]) => Core.C.sections.find(s => s.id === id).stops[i].q.id", [c, i])]; x0 = pg.evaluate(XP)
        redo(pg); r1 = tap(pg, t[c], no); r2 = tap(pg, t[c], yes); reopen(pg); n, seen = redo(pg)
        ok('One more try' in r1 and 'attempt 2' in r2 and sorted(seen) == both, f'{name}: wrong, right on the second try, page opened again: it is still in the list ({n})')
        new = is_new(pg, t[c]); ok(new and pg.evaluate(GOES, gid)[0] == [2, True, True], f'{name}: opened again it can be answered again, and the go before is kept' + ('' if new else ' · the question is locked: ' + ' '.join(card(pg, t[c]).inner_text().split())[:160]))
        r3 = tap(pg, t[c], yes) if new else ''; reopen(pg); n, seen = redo(pg)
        ok('Spot on' in r3 and seen == [t[a]] and pg.evaluate(GOES, gid) == [[2, True, True], [1, True, True]] and pg.evaluate(XP) == x0, f'{name}: right first time, page opened again: it has left the list, the question of lesson {a} stays, {x0} XP before and after ({n}, goes {pg.evaluate(GOES, gid)}, {pg.evaluate(XP)} XP)')
    # wrong twice: the explanation comes; the go is over whether the learner presses the button under it or just leaves
    q, qid = t[c], gid
    for stay in (True, False):
        pg.evaluate(SET, [a, c, i, [c], False]); redo(pg); tap(pg, q, no); r = told = tap(pg, q, 'expensive'); btn = card(pg, q).locator('button', has_text='I understand')
        if stay: btn.click(); pg.wait_for_timeout(200)
        reopen(pg); n, seen = redo(pg); new = is_new(pg, q); r = r and tap(pg, q, yes) if new else ''; g = pg.evaluate(GOES, qid); reopen(pg); n2, left = redo(pg)
        ok(seen == [q] and new and 'step by step' in told and 'similar question' not in told and 'Spot on' in r and g == [[2, False, stay], [1, True, True]] and left == [], f'wrong twice (the steps come; no similar question is promised where there is none), {"read the explanation and went on" if stay else "left at the explanation"}: a new go is open next time, right first time takes it off the list ({n} then {n2}, goes {g})')
    # half-way: one wrong try, page opened again – the same go goes on, so right now is right on the second try
    pg.evaluate(SET, [a, c, i, [c], False]); redo(pg); tap(pg, q, no); reopen(pg); redo(pg); o = is_open(pg, q); g0 = pg.evaluate(GOES, qid); r = tap(pg, q, yes); g1 = pg.evaluate(GOES, qid); reopen(pg); n, seen = redo(pg)
    ok(o and g0 == [[1, False, False]] and 'attempt 2' in r and g1 == [[2, True, True]] and seen == [q], f'left after one wrong try: the same go goes on (goes {g0} then {g1}) and the question stays in the list ({n})')
    ok(is_new(pg, q) and pg.evaluate("id => !(Core.cur().mastered || {})[id]", qid[1]), 'then a new go; only right at the first try takes a question off the list')
    # the finished redo of the version before (no `again`, no mark): it opens for a new go, and its 7 points stay
    pg.evaluate("([a, c, i, id]) => { const st = Core.cur(); st.drill = { ['wrong:' + id]: { tries: 2, resp: 0, wrong: 1, everWrong: true, firstWrong: 1, ok: true, done: true, score: 0.5 } }; Core.persist(); }", [a, c, i, qid[1]]); x1 = pg.evaluate(XP); reopen(pg); redo(pg); new = is_new(pg, q); r = tap(pg, q, yes) if new else ''; x2 = pg.evaluate(XP)
    ok(new and 'Spot on' in r and 'XP' not in r and x1 == x2, f'a redo finished before this version opens for a new go; its points stay and no more come ({x1} then {x2} XP)')
    # ---- the same fault elsewhere: Question Bank, Revise by topic, review after a test (options go by their place in the question's own list) ----
    CLEAR = "() => { Object.assign(Core.cur(), { drill: {}, items: {}, mastered: {}, stopsWrong: {}, video: {}, rem: {} }); Core.persist(); }"; pg.evaluate(CLEAR)
    o, at, (q0, q1, q2) = pg.evaluate("""() => { const O = Object.keys(Core.C.objectives), all = Core.C.sections.flatMap(s => s.req.concat(s.prac)), of = o => all.filter(q => q.obj === o && !q.adv).slice(0, 10).filter(q => q.type === 'mcq' && q.options.length > 2), o = O.find(o => of(o).length > 2);
      return [o, O.indexOf(o), of(o).slice(0, 3).map(q => ({ id: q.id, p: q.prompt, yes: q.options.findIndex(x => x.ok), no: q.options.map((x, k) => (x.ok ? -1 : k)).filter(k => k >= 0) }))]; }""")
    def bank(pg, q): pg.evaluate("location.hash='#x';location.hash='#bank'"); b = pg.locator(f'[data-q="{q["id"]}"] .qbacts .btn'); b.wait_for(); t = b.inner_text(); b.click(); pg.wait_for_timeout(300); return t
    pg.evaluate("id => { Core.cur().items[id] = { done: true, ok: true, tries: 1, score: 1 }; Core.persist(); }", q0['id']); x0 = pg.evaluate(XP)
    label = bank(pg, q0); tap(pg, q0['p'], q0['no'][0]); tap(pg, q0['p'], q0['yes']); reopen(pg); bank(pg, q0); n1 = is_new(pg, q0['p']); n1 and tap(pg, q0['p'], q0['yes']); bank(pg, q0); n2 = is_new(pg, q0['p'])
    ok(label == 'Redo' and n1 and n2 and pg.evaluate(XP) == x0, f'Question Bank, Redo: open again after a second try, and again after right first time (goes {pg.evaluate(GOES, ["bank", q0["id"]])}, XP {x0} and {pg.evaluate(XP)})')
    bank(pg, q1); chip = pg.locator('.qcard .qxp').count(); tap(pg, q1['p'], q1['no'][0]); tap(pg, q1['p'], q1['yes']); x1 = pg.evaluate(XP); reopen(pg); bank(pg, q1); chip2 = pg.locator('.qcard .qxp').count(); n1 = is_new(pg, q1['p']); n1 and tap(pg, q1['p'], q1['yes'])
    ok(chip == 1 and x1 == x0 + 7 and n1 and not chip2 and pg.evaluate(XP) == x1, f'a bank question never done before earns its points once: {x1 - x0} on the second try, {pg.evaluate(XP) - x1} for a new go')
    # … and in Practice after that: its points are counted already, so none are promised and none come (independent check, 25 Dec 2026). The question that Practice shows first
    def practise():
        if pg.locator('#leaveRoom').count(): pg.click('#leaveRoom'); pg.click('#leaveAnyway'); pg.wait_for_timeout(400)
        pg.evaluate("location.hash='#ex-' + Core.C.sections[0].id.replace('.', '-')"); pg.wait_for_selector('.qcard .qacts'); pg.wait_for_timeout(300); return pg.locator('.qcard .qxp').count()
    pg.evaluate("() => { Core.cur().drill = {}; Core.persist(); }"); a = practise(); pid = pg.evaluate("(() => { const t = document.querySelector('.qcard .qp').innerText.trim(); return Core.C.sections[0].req.concat(Core.C.sections[0].prac).find(q => q.prompt.replace(/\\s+/g, ' ').trim().startsWith(t.slice(0, 40).replace(/\\s+/g, ' '))).id; })()")
    pg.evaluate("id => { const st = Core.cur(); (st.drill = st.drill || {})['bank:' + id] = { tries: 1, done: true, ok: true, score: 1 }; Core.persist(); }", pid); x1 = pg.evaluate(XP); c = practise(); pg.evaluate("id => { Core.cur().items[id] = { tries: 1, done: true, ok: true, score: 1 }; Core.persist(); }", pid); x2 = pg.evaluate(XP); x3 = pg.evaluate("id => { delete Core.cur().items[id]; Core.persist(); }", pid); practise(); pg.evaluate("id => { Object.assign(Core.cur().items[id] || {}, { tries: 2, done: true, ok: false, score: 0 }); Core.persist(); }", pid); x3 = pg.evaluate(XP); pg.evaluate("id => { delete Core.cur().items[id]; delete Core.cur().drill['bank:' + id]; Core.persist(); }", pid)
    ok(a == 1 and c == 0 and x1 == x2, f'the same question in Practice after the Question Bank: no points promised, none given (badge {a} before, {c} after; XP {x1} and {x2})'); ok(x3 == x1, f'… and wrong twice in Practice takes none back (XP {x1}, then {x3})'); pg.click('#leaveRoom'); pg.click('#leaveAnyway'); pg.wait_for_timeout(500)
    def topic(pg): pg.evaluate("location.hash='#x';location.hash='#topic'"); pg.wait_for_selector('.topic'); pg.locator('.topic').nth(at).locator('button', has_text='Practise 10').click(); pg.wait_for_timeout(400)
    pg.evaluate(CLEAR); topic(pg); tap(pg, q0['p'], q0['yes']); tap(pg, q1['p'], q1['no'][0]); tap(pg, q1['p'], q1['yes']); tap(pg, q2['p'], q2['no'][0]); reopen(pg); topic(pg); g = [pg.evaluate(GOES, ['topic' + o, x['id']]) for x in (q0, q1, q2)]
    ok([is_open(pg, x['p']) for x in (q0, q1, q2)] == [False, True, True] and is_new(pg, q1['p']) and g == [[[1, True, True]], [[2, True, True], [0, False, False]], [[1, False, False]]], f'Revise by topic, opened again half-way: right first time stays done, a second try opens again, one wrong try goes on (goes {g})')
    pg.evaluate("id => { const st = Core.cur(); st.test.attempts = [{ id: 'a', n: 1, form: 'A', status: 'final', passed: false, weak: [], remed: [id], per: {} }]; location.hash='#x'; location.hash='#remedial'; }", q0['id']); pg.wait_for_selector('.qcard'); LEFT = "Core.remLeft(Core.cur(), Core.lastAttempt(Core.cur())).length"
    tap(pg, q0['p'], q0['no'][0]); tap(pg, q0['p'], q0['no'][1]); l1 = pg.evaluate(LEFT); pg.evaluate("location.hash='#x';location.hash='#remedial'"); pg.wait_for_timeout(400); n1 = is_open(pg, q0['p']); n1 and tap(pg, q0['p'], q0['yes']); l2 = pg.evaluate(LEFT)
    ok(l1 == 1 and n1 and l2 == 0, f'review after a test has no such fault: left at the explanation it is open next time, and done once is done ({l1} left, then {l2})')
    # ---- two tabs of one device: the tab that saves last wins; nothing gets locked and no points come ----
    pg.evaluate("async () => { Core.cur().test.attempts = []; await Core.switchStage(24); await Core.switchUnit(2); }"); t = pg.evaluate(SET, ['2.1', '2.2', 1, ['2.1', '2.2'], False]); q = t['2.2']; pg.evaluate("Core.flush()"); pg.wait_for_timeout(300); x0 = pg.evaluate(XP)
    with pg.expect_popup() as pop: pg.evaluate("window.open(location.pathname + '#x')")
    p2 = pop.value; p2.on('pageerror', lambda e: errs.append(str(e))); p2.wait_for_function('window.Core && Core.C && Core.cur()'); p2.wait_for_timeout(600); p2.evaluate("async () => { if (Core.STAGE !== 24) await Core.switchStage(24); await Core.switchUnit(2); }")
    redo(pg); redo(p2); tap(pg, q, 'in India'); tap(pg, q, 'in Africa'); pg.evaluate("Core.flush()"); pg.wait_for_timeout(200); r = tap(p2, q, 'in Africa'); p2.evaluate("Core.flush()"); p2.wait_for_timeout(300)
    reopen(pg); n, seen = redo(pg); ok('Spot on' in r and seen == [t['2.1']] and pg.evaluate(XP) == x0, f'two tabs, right first time in the tab that saved last: off the list, XP {x0} and {pg.evaluate(XP)} ({n})')
    p2.evaluate("() => { const st = Core.cur(); st.mastered = {}; st.drill = {}; Core.persist(); return Core.flush(); }"); reopen(pg); reopen(p2); redo(pg); redo(p2); tap(p2, q, 'in Africa'); p2.evaluate("Core.flush()"); p2.wait_for_timeout(200); tap(pg, q, 'in India'); tap(pg, q, 'in Africa'); pg.evaluate("Core.flush()"); pg.wait_for_timeout(300)
    reopen(p2); n, seen = redo(p2); ok(sorted(seen) == sorted(t.values()) and is_new(p2, q) and p2.evaluate(XP) == x0, f'two tabs, a second try in the tab that saved last: still in the list, open for a new go, XP {x0} and {p2.evaluate(XP)} ({n})'); p2.close()
    ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
