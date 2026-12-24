"""Redo wrong answers: a pause question answered wrongly comes back once, as itself, and never brings a question of another lesson with it.
The four pairs that shared one code until 24 Dec 2026 (ESL 4 lessons 2.1 and 2.2, ESL 5 lessons 6.2 and 6.5), each in both directions,
with a mistake made before the codes were split, and no two questions of one unit with the same code anywhere.
Start the preview first: node tools/write-config.mjs && node tools/dev-server.mjs &   then: python3 tests/e2e_redo.py"""
import os, sys, json, glob, collections
from playwright.sync_api import sync_playwright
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
    card = pg.locator('.qcard', has_text=t['2.2']); card.locator('.opt', has_text='in Africa').click(); btn = card.locator('button', has_text='Check'); btn.click() if btn.count() else None; pg.wait_for_timeout(400)
    pg.evaluate("Core.flush()"); pg.wait_for_timeout(300); pg.goto(BASE + '#profile'); pg.wait_for_function('window.Core && Core.C && Core.cur()'); pg.wait_for_timeout(800); n, seen = redo(pg)
    ok(seen == [t['2.1']], f'answered in the drill, page opened again: {n} {seen}')
    ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
