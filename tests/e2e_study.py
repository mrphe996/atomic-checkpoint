"""Study tools for a paid course: Today list, Strengths and weaknesses, Target practice, review cards. Server on :8765."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
SIGNUP = """(async()=>{ await Backend.signUp({email:'study7@example.com',password:'password123',name:'Study Kid',birthYear:2013,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); })()"""
MISTAKES = """(async()=>{ const p = await (await fetch('content/' + Core.UNIT + '.json')).json();
  const ids = p.sections.flatMap(s => s.req.concat(s.prac)).filter(q => !['say','explain','para'].includes(q.type) && !q.audio && !q.teacher).map(q => q.id).slice(0, 6);
  const st = Core.cur(); ids.forEach((id, i) => st.items[id] = i < 2 ? { done: true, ok: true, tries: 1 } : { done: true, ok: false, tries: 2 }); Core.persist(); return ids.length; })()"""
def go(pg, h, sel): pg.evaluate(f"location.hash='x';location.hash='{h}'"); pg.wait_for_selector(sel, timeout=15000)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore')
    pg.evaluate(SIGNUP); pg.wait_for_timeout(2000)
    go(pg, 'home', '#todayCard'); ok('full course' in pg.inner_text('#todayCard'), 'S1 Free account: Today card offers the plans')
    go(pg, 'review', '.lockcard, .guestwall, h1, h2'); ok(pg.query_selector('#revHost') is None and pg.query_selector('#guestWall a[href="#plans"]') is not None and pg.query_selector('#guestWall a[href="#signup"]') is None, 'S2 Free account: review cards are closed, with the way to the plans and no second sign-up')
    pg.evaluate("Core.enrol(7, '0')"); pg.wait_for_timeout(1200)
    pg.evaluate("Words.toggle({ w: 'cell', def: 'the smallest unit of life' }, '1.1')")
    go(pg, 'review', '#revShow'); ok('Card 1 of 1' in pg.inner_text('#revCount'), 'S3 A saved word is a review card')
    pg.click('#revShow'); pg.click('#revKnew'); pg.wait_for_selector('#revDone')
    ok('1 of 1 right' in pg.inner_text('#revDone') and pg.evaluate("Core.S.states.review['w|7|cell'].b") == 1, 'S4 "I knew it" moves the card to box 1 and ends the session')
    go(pg, 'review', '#revDone'); ok('No more cards' in pg.inner_text('#revDone'), 'S5 The card is not due again today')
    n = pg.evaluate(MISTAKES); ok(n == 6, 'S6 Six practice answers recorded (4 missed)')
    go(pg, 'home', '#todayCard .todo'); t = pg.inner_text('#todayCard')
    ok('4 cards' in t and 'Target practice' in t and 'Study Unit' in t, f'S7 Today: review, plan unit, target ({t[:120]!r})')
    go(pg, 'strengths', '#swList'); first = pg.inner_text('#swList .swgroup')
    ok(first.startswith('Needs work') and '33%' in first and pg.query_selector('#targetBtn') and len(pg.query_selector_all('.swsq')) >= 10, f'S8 Strengths: map of units, the open unit under Needs work at 33% ({first[:60]!r})')
    go(pg, 'target', '.qcard'); pg.wait_for_timeout(500); ok(len(pg.query_selector_all('.qcard')) >= 6, f"S9 Target practice builds a set ({len(pg.query_selector_all('.qcard'))} questions)")
    # the log of the day tells a review from the work in the lesson (DAY-APART-01)
    pg.evaluate("window.__log = []; const t = Backend.track; Backend.track = function (n, p) { if (n === 'answer') __log.push(p); return t.apply(this, arguments); }")
    TRY = "(() => { for (const c of document.querySelectorAll('.qcard')) { const o = c.querySelector('.opt'), b = [...c.querySelectorAll('button')].find(x => /^Check/.test(x.textContent)); if (o && b) { o.click(); b.click(); return 1; } } return 0; })()"
    one = pg.evaluate(TRY); pg.wait_for_timeout(300)
    go(pg, 'review', '#revHost .qcard'); ok('Card 1 of 4' in pg.inner_text('#revCount'), 'S10 Missed questions are review cards')
    pg.evaluate("(() => { const s = Core.C.sections[0], st = Core.cur(); st.video[s.id] = { pos: 0, stops: {}, completed: true }; s.req.forEach(q => { st.items[q.id] = { done: true, ok: true, tries: 1 }; }); delete st.items[s.req.find(q => q.type === 'mcq').id]; })()")   # one question of the lesson is left
    go(pg, 'ex-1-1', '.qcard .opt'); pg.wait_for_timeout(500); two = pg.evaluate(TRY); pg.wait_for_timeout(300); L = pg.evaluate('__log')
    ok(one and two and len(L) == 2 and L[0].get('apart') == 1 and 'apart' not in L[1], f"S12 An answer in Target practice is marked as a review, one in the lesson is not {[(x['q'], x.get('apart')) for x in L]}")
    ok(not errs, f'S11 No page errors {errs[:2]}')
    b.close()
print(f"{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed"); sys.exit(0 if all(l.startswith('PASS') for l in LOG) else 1)
