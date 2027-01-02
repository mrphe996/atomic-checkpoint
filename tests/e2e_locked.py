"""An answer that is done stays as it was given (CALM-LOCK-FIG-01, 2 Jan 2027): once a question is finished no tap, key or dropped label changes it or its drawing, in the plain card and in the room of Stages 7-9,
where the picture stands outside the card of the answer. Before that every one of these can be used, and what only shows something (Zoom) works after it too. Usage: python3 tests/e2e_locked.py"""
import os, sys
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
# one question of every kind that can be changed without typing, by course, section and id
KINDS = [('graph', 7, 1, '1.2', 'u1s2r6'), ('label', 7, 3, '3.1', 's31r1'), ('sim', 7, 3, '3.1', 's31r2')]
TOOLS = """window.T = {
  find: id => Core.C.sections.flatMap(s => ['req', 'prac', 'adv', 'ext', 'more'].flatMap(k => s[k] || [])).find(q => q.id === id),
  first: type => Core.C.sections.flatMap(s => ['req', 'prac', 'adv', 'ext'].flatMap(k => (s[k] || []).map(q => [s.id, q]))).filter(([, q]) => q.type === type && (type !== 'grid' || q.rows[0].a.some(v => v === '✓' || v === '✗'))).map(([s, q]) => [s, q.id])[0],
  right: q => ({ label: () => ({ ...q.spots }), graph: () => ({ pts: (q.plot || q.pts).map(p => p.slice()), f: q.follow ? q.follow.options.findIndex(o => o.ok) : null }), match: () => Object.fromEntries(q.pairs.map(p => [p.l, p.r])), order: () => q.items.slice(),
    grid: () => q.rows.map(r => r.a.slice()), expr: () => '3x+2', steps: () => ({ w: ['1+1=2'], v: '2' }), sim: () => ({ pred: 'fewer', trials: [{ obj: 4, count: '20' }, { obj: 10, count: '8' }], concl: 'fewer' }) })[q.type](),
  // everything a learner can press in the question, and the drawing it makes
  parts: root => [...root.querySelectorAll('.qbody button, .qbody .hitc, .qbody .spot')].filter(e => !e.closest('.fb, .qacts') && !/Zoom|frame/.test(e.textContent)),
  seen: root => [...root.querySelectorAll('.plotted, .spot text.lab, .mxin, .order, .match select, .grid .cell, .simsteps table')].map(e => e.value !== undefined && e.tagName === 'SELECT' ? e.value : e.textContent + e.innerHTML.length).join('|'),
  press: e => { if (e.isConnected) e.click ? e.click() : e.dispatchEvent(new MouseEvent('click', { bubbles: true })); },
  poke: root => { for (let k = 0; k < 2; k++) T.parts(root).forEach(T.press); },
  keys: root => T.parts(root).forEach(e => { if (!e.isConnected) return; e.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true })); const d = new DataTransfer(); d.setData('text/plain', 'dropped'); e.dispatchEvent(new DragEvent('drop', { dataTransfer: d, bubbles: true })); }),
};"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    for tag, w, h in (('phone', 390, 844), ('laptop', 1440, 900)):
        ctx = b.new_context(viewport={'width': w, 'height': h}, is_mobile=w < 700, has_touch=w < 700, reduced_motion='reduce'); pg = fakevideo(nostory(ctx.new_page())); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
        pg.evaluate("(async () => { await Backend.signUp({ email: 'lock@example.com', password: 'password123', name: 'Loc Kay', birthYear: 2014, grade: 'Year 7', country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); Backend.devMultiStage(Core.cur().id); Core.S.multiStage = true; })()"); pg.wait_for_timeout(500); pg.evaluate(TOOLS)
        todo = list(KINDS)
        for g, u, types in ((7, 1, ('match', 'order', 'grid')), (17, 1, ('steps',)), (17, 2, ('expr',))):
            pg.evaluate(f"(async () => {{ await Core.switchStage({g}); await Core.switchUnit({u}); }})()"); pg.wait_for_timeout(300)
            for t in types:
                f = pg.evaluate("t => T.first(t)", t)
                if not f: pg.evaluate(f"Core.switchUnit({u + 1})"); pg.wait_for_timeout(300); f = pg.evaluate("t => T.first(t)", t); todo.append((t, g, u + 1, *f)); pg.evaluate(f"Core.switchUnit({u})"); pg.wait_for_timeout(300)
                else: todo.append((t, g, u, *f))
        for type_, g, u, sec, qid in todo:
            pg.evaluate("location.hash = 'help'"); pg.wait_for_timeout(200)
            if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway'); pg.wait_for_timeout(300)
            pg.evaluate(f"(async () => {{ await Core.switchStage({g}); await Core.switchUnit({u}); }})()"); pg.wait_for_timeout(300)
            # the plain card: first open, then done
            for done in (False, True):
                r = pg.evaluate("""([id, done]) => { const q = T.find(id), box = document.createElement('div'); document.querySelector('#T') && document.querySelector('#T').remove(); box.id = 'T'; document.body.append(box); const rec = done ? { done: true, ok: true, tries: 1, score: 1, resp: T.right(q) } : { resp: T.right(q) };
                  QE.practice(q, box, { rec, seed: 's', free: true, save() {} }); const was = [JSON.stringify(rec.resp), T.seen(box)]; if (!done) { const moved = T.parts(box).some(e => { T.press(e); return JSON.stringify(rec.resp) !== was[0]; }); box.remove(); return moved; } T.poke(box); const tap = [JSON.stringify(rec.resp), T.seen(box)]; T.keys(box); const key = [JSON.stringify(rec.resp), T.seen(box)]; box.remove(); return { was, tap, key }; }""", [qid, done])
                if done: ok(r['was'] == r['tap'] == r['key'], f'K1 {tag} {type_} {qid}: done, no tap or key changes the answer or its drawing' + ('' if r['was'] == r['tap'] == r['key'] else f' {r}'[:400]))
                else: ok(r, f'K2 {tag} {type_} {qid}: still open, it can be changed')
            # what a finished question says of itself: the formula field is read only and takes no caret, a label on a picture is no button (CALM-LOCK-ACCESS-02)
            if type_ in ('expr', 'steps', 'label'):
                r = pg.evaluate("""id => { const q = T.find(id), box = document.createElement('div'); box.id = 'T'; document.body.append(box); QE.practice(q, box, { rec: { done: true, ok: true, tries: 1, score: 1, resp: T.right(q) }, seed: 's', free: true, save() {} });
                  const f = [...box.querySelectorAll('.mqf')]; f.forEach(x => x.dispatchEvent(new MouseEvent('mousedown', { bubbles: true, cancelable: true }))); const out = [f.length, f.filter(x => x.classList.contains('on')).length, f.filter(x => x.getAttribute('aria-readonly') === 'true').length, box.querySelectorAll('svg [role=button]').length, [...box.querySelectorAll('.spot text.lab')].filter(t => t.textContent).length]; box.remove(); return out; }""", qid)
                ok(r[1] == 0 and r[2] == r[0] and r[3] == 0 and (r[0] or r[4]), f'K4 {tag} {type_} {qid}: {r[0]} formula fields read only, none with a caret, no button left in the picture, {r[4]} labels kept')
            # the answer is checked while the caret stands in the field (Enter on a keyboard): no blur comes, and still nothing keeps the caret or the focus
            if type_ in ('expr', 'steps'):
                r = pg.evaluate("""async id => { const q = T.find(id), box = document.createElement('div'), rec = { resp: T.right(q), tries: 1 }; box.id = 'T'; document.body.append(box); QE.practice(q, box, { rec, seed: 's', free: true, save() {} });
                  const f = box.querySelector('.mqf'); f.querySelector('textarea').focus(); const was = f.classList.contains('on'); [...box.querySelectorAll('.qacts button')].find(b => /Check/.test(b.textContent)).click(); await new Promise(r => setTimeout(r, 300));
                  const out = [was, f.getAttribute('aria-readonly') === 'true', box.querySelectorAll('.mqf.on').length, !!(document.activeElement.closest && document.activeElement.closest('.mqf')), f.hasAttribute('tabindex')]; box.remove(); return out; }""", qid)
                ok(r == [True, True, 0, False, False], f'K5 {tag} {type_} {qid}: checked with the caret in the field, the finished field has no caret, no focus and takes none {r}')
            # the room: the picture stands outside the card of the answer; a question that was finished is opened again
            pg.evaluate("([id]) => { const q = T.find(id), st = Core.cur(); st.items = st.items || {}; st.items[id] = { done: true, ok: true, tries: 1, score: 1, resp: T.right(q) }; }", [qid])
            pg.evaluate(f"location.hash = 'ex-{sec.replace('.', '-')}'"); pg.wait_for_selector('.froom .fq'); pg.wait_for_timeout(400)
            at = pg.evaluate("""([sec, id]) => { const L = PracticeLevels.byLevel(Core.sec(sec)); for (const k in L) { const i = L[k].findIndex(q => q.id === id); if (i >= 0) return [Object.keys(L).filter(x => L[x].length).indexOf(k), i]; } }""", [sec, qid])
            pg.locator('.flv').nth(at[0]).click(); pg.wait_for_timeout(250); pg.locator('.fqs .fq').nth(at[1]).click(); pg.wait_for_timeout(350)
            r = pg.evaluate("""id => { const c = document.querySelector('.fcard'), it = Core.cur().items[id], was = [JSON.stringify(it.resp), T.seen(c)], n = T.parts(c).length; T.poke(c); T.keys(c); return { same: JSON.stringify([JSON.stringify(it.resp), T.seen(c)]) === JSON.stringify(was), n, out: !!c.querySelector('.qask .fig, .qask table'), title: c.textContent.slice(0, 60) }; }""", qid)
            ok(r['same'] and r['n'] > 0, f"K3 {tag} {type_} {qid}: the same in the room, {r['n']} places tried, picture apart from the answer: {r['out']}" + ('' if r['same'] else ' ' + str(r)))
        ctx.close()
    ok(not errs, f'K9 No page error {errs[:3]}'); b.close()
print(f'{sum(LOG)} passed, {len(LOG) - sum(LOG)} failed'); sys.exit(0 if all(LOG) else 1)
