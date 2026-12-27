"""The Transcript tab of a lesson film never shows words after a pause question that is still open (they often start with its answer).
Every film of every course, in the real page: first visit, then after each pause question, then with the film finished (all words).
A line that stands on the picture (fnotes) is in the words too; no line says the number of an older lesson list (the greeting and the last sentence of such a film are not played, so their words are not shown either: lv.cover); the words after a question that may be skipped are in e2e_rewatch.py.
  python3 tests/e2e_transcript.py            all 27 courses (about 4 minutes)
  STAGES=27,8 python3 tests/e2e_transcript.py
Start the preview first: node tools/write-config.mjs && node tools/dev-server.mjs &"""
import os, sys, json
from playwright.sync_api import sync_playwright
from _nostory import fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
SIGNUP = "(async()=>{ await Backend.signUp({email:'words@example.com',password:'password123',name:'Ana',birthYear:2008,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); })()"
STAGES = [int(x) for x in os.environ['STAGES'].split(',')] if os.environ.get('STAGES') else [7, 8, 9] + list(range(1, 7)) + list(range(11, 20)) + list(range(21, 30))
# one unit in the page: open each lesson, look at the lines on show, answer its pause questions one by one (in the state only), look again
UNIT = r"""async ([stage, unit]) => {
  const wait = ms => new Promise(r => setTimeout(r, ms)), out = { films: 0, stops: 0, bad: [], full: 0 };
  const C = await (await fetch(`content/stage${stage}-unit${String(unit).padStart(2, '0')}.json`)).json(); if (Core.STAGE !== stage) await Core.switchStage(stage); await Core.switchUnit(unit);
  const secs = s => { const [m, x] = s.split(':'); return m * 60 + +x; };
  for (const s of C.sections) {
    const own = (s.fnotes || []).map(n => [n.from]), cv = (s.lv || {}).cover, V = s.lv ? { caps: (s.lv.captions || []).filter(c => !cv || c[0] > cv.from - .05 && c[0] < cv.to).concat(own), t: x => s.lv.times[x.id] } : { caps: s.captions || [], t: x => x.t }; if (!V.caps.length) continue;
    const st = Core.cur(), vs = Core.vstate(st, s.id); vs.stops = {}; vs.completed = false; vs.pos = 0; out.films++; (s.cards || []).forEach(c => { if (c.was) vs.stops[c.was] = { done: true, ok: true, tries: 1 }; });
    location.hash = '#x'; location.hash = '#' + (s.lv && s.lesson ? 'vw-' : 'v-') + s.id.replace('.', '-');
    let tab = null; for (let i = 0; i < 200 && !tab; i++) { await wait(10); const h = document.querySelector('#sub .ttl'); if (h && h.textContent.includes('Lesson ' + s.id + ' ')) tab = [...document.querySelectorAll('.side .tabs button')].find(b => /Transcript/.test(b.textContent)); }
    if (!tab) { out.bad.push(s.id + ' did not open'); continue; }
    const lines = () => { [...document.querySelectorAll('.side .tabs button')].find(b => /Transcript/.test(b.textContent)).click(); return document.querySelectorAll('.side .trans p').length; };
    for (const x of s.stops) { const want = V.caps.filter(c => c[0] <= V.t(x)).length, got = lines(); out.stops++; if (got !== want) out.bad.push(`${s.id} ${x.id}: ${got} lines on show, ${want} before the question`); vs.stops[x.id] = { done: true, ok: true, tries: 1 }; }
    vs.completed = true; if (lines() === V.caps.length) out.full++; else out.bad.push(s.id + ': words missing in a finished film');
    const nos = [...document.querySelectorAll('.side .trans p')].map(p => /\blesson (\d+\.\d+)/i.exec(p.textContent)).filter(m => m && m[1] !== s.id); if (nos.length) out.bad.push(`${s.id}: the words say lesson ${nos[0][1]}`);
  }
  return out; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore'); pg.evaluate(SIGNUP); pg.wait_for_timeout(1500)
    pg.evaluate("(async()=>{ Backend.devTester(Core.cur().id); await Core.boot(Core.C); })()"); pg.wait_for_timeout(800)   # a tester may open every course
    fakevideo(pg)   # a film with a length: without one the player lets nobody move (PLAYER-STUCK-01)
    # a line of the words is a button for the keyboard too: Enter and Space go to its second, never past the open question
    pg.evaluate("(async()=>{ await Core.switchStage(8); await Core.switchUnit(2); const st = Core.cur(); st.video['2.3'] = { pos: 0, stops: {}, completed: false }; location.hash = '#x'; location.hash = '#v-2-3'; })()"); pg.wait_for_timeout(1200)
    pg.locator('.side .tabs button', has_text='Transcript').click(); go = lambda i, key: (pg.locator('.side .trans p').nth(i).focus(), pg.keyboard.press(key), pg.wait_for_timeout(250), pg.evaluate("[document.querySelector('.player video').currentTime, document.activeElement.closest('.trans') ? 1 : 0]"))[-1]
    pg.wait_for_function("document.querySelector('.player video').readyState >= 1", timeout=20000)
    a, z = go(3, 'Enter'), go(5, ' '); want = pg.evaluate("Core.sec('2.3').lv.captions.slice(0, 6).map(c => c[0])")
    ok(abs(a[0] - want[3]) < .3 and abs(z[0] - want[5]) < .3 and a[1] and z[1], f'the words answer to Enter and Space, and the place is kept: {a}, {z} for {want[3]}, {want[5]}')
    ok(pg.locator('.side .trans p').first.get_attribute('role') == 'button', 'and a screen reader calls them buttons')
    r = pg.evaluate("""async () => { const st = Core.cur(); Core.sec('2.3').stops.forEach(x => { st.video['2.3'].stops[x.id] = { done: true, ok: true, tries: 1 }; }); [...document.querySelectorAll('.side .tabs button')].find(b => /Transcript/.test(b.textContent)).click();
      const box = () => document.querySelector('.side .trans'), p = box().querySelectorAll('p')[20]; box().scrollTop = 300; p.focus({ preventScroll: true }); await new Promise(r => setTimeout(r, 1700)); document.querySelector('.player video').dispatchEvent(new Event('timeupdate'));
      return [box().contains(p), box().scrollTop, [...box().querySelectorAll('p')].indexOf(document.activeElement)]; }""")
    ok(r == [False, 300, 20], f'drawn again while the film plays, the words stay where the learner was reading {r}')
    pg.unroute('**/media/mv/**/*.mp4*')   # the words of every lesson: no film is needed
    tot = [0, 0, 0]; cat = pg.evaluate("fetch('content/catalog.json').then(r => r.json())")
    for stg in STAGES:
        films = stops = full = 0; bad = []; pg.goto('about:blank'); pg.goto(BASE + '#home'); pg.wait_for_function('window.Core && Core.C && Core.cur()')   # a fresh page for each course: 900 lessons in one page fill the memory of the tab
        for u in range(1, 20):
            if not pg.evaluate(f"fetch('content/stage{stg}-unit{u:02d}.json',{{method:'HEAD'}}).then(r=>r.ok)"): break
            r = pg.evaluate(UNIT, [stg, u]); films += r['films']; stops += r['stops']; full += r['full']; bad += [f'Unit {u} {x}' for x in r['bad']]
        tot = [tot[0] + films, tot[1] + stops, tot[2] + full]; ok(not bad and full == films, f'course {stg}: {films} films, {stops} pause questions' + (': ' + '; '.join(bad[:3]) + f' ({len(bad)})' if bad else ''))
    ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed · {tot[0]} films, {tot[1]} pause questions, {tot[2]} shown in full when finished'); sys.exit(0 if all(LOG) else 1)
