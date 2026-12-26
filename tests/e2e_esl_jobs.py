"""ESL Stage 2, lesson 2.2 Jobs (Codex check L34): the lesson teaches jobs, not the clothes film it used to play.
  - the lesson opens on its cards, two questions about the job, then Practice; nothing about a coat or Grandpa is needed
  - leaving and coming back keeps the answers; the older film stays as an extra and does not count
  - Grammar opens on its own rule, without a clip of another lesson
  - a learner who finished the lesson with the old film is not sent back, on the page or by the server's rule
  - points: six histories of the lesson, and the same question done again in "Redo wrong answers"
Start the preview first: node tools/write-config.mjs && node tools/dev-server.mjs &   then: python3 tests/e2e_esl_jobs.py   (PHONE=1 for a phone)"""
import os, sys, json, subprocess
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
d = json.load(open(os.path.join(ROOT, 'web/content/stage22-unit02.json'))); s = next(x for x in d['sections'] if x['id'] == '2.2')
need = json.dumps([s['stops'], s['req'], s['prac'], s['lesson'], s['grq']]).lower()
ok('lv' not in s and s['xv']['src'].startswith('media/mv/e2/0-7.mp4'), 'the clothes film is an extra, not the lesson film')
ok(not [w for w in ('coat', 'grandpa', 'postcard', 'wearing a', 'scarf') if w in need], 'no coat, scarf, postcard or Grandpa in what a learner must do')
ok(all(w in need for w in ('she is a firefighter', 'she works at a fire station', 'she uses a hose')), 'the three sentences are taught')
ok(not json.load(open(os.path.join(ROOT, 'web/media/mv/index.json')))['e2']['2.2']['up'], 'apply.py e2 does not attach the old film again')
SIGNUP = "(async()=>{ await Backend.signUp({email:'jobs@example.com',password:'password123',name:'Ana',birthYear:2008,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); Backend.devTester(Core.cur().id); await Core.boot(Core.C); await Core.switchStage(22); await Core.switchUnit(2); })()"
def go(pg, r):
    x = pg.locator('.tp-x').first   # the tap room is left by its own button, and asks once more in the middle of a round
    if x.count() and x.is_visible(): x.click(); pg.wait_for_timeout(500)
    if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway'); pg.wait_for_timeout(500)
    pg.evaluate(f"location.hash='#x';location.hash='#{r}'"); pg.wait_for_timeout(700)
def pick(pg, n, word): c = pg.locator('.lcheck').nth(n); c.locator('.opt', has_text=word).click(); c.locator('button', has_text='Check answer').click(); pg.wait_for_timeout(300); return c
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); phone = os.environ.get('PHONE') == '1'
    c = b.new_context(viewport={'width': 390, 'height': 800} if phone else {'width': 1280, 'height': 800}, is_mobile=phone, has_touch=phone); pg = c.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore'); pg.evaluate(SIGNUP); pg.wait_for_timeout(1200); go(pg, 'v-2-2')
    t = pg.inner_text('#main'); ok(all(w in t for w in ('She is a firefighter.', 'She works at a fire station.', 'She uses a hose.')) and pg.locator('.lblock svg image, .lblock .fig svg, .lblock svg.art').count() >= 4, 'the lesson opens on its picture cards')
    ok(pg.is_disabled('#lessonDone') and not pg.query_selector('#lessonVideo'), 'it cannot be finished before the questions, and offers no film as the lesson')
    w = pick(pg, 0, 'at a school'); ok('Teachers work at a school' in w.inner_text(), 'a wrong tap says why')
    go(pg, 'u-2'); go(pg, 'v-2-2'); w = pg.locator('.lcheck').nth(0); ok(pg.evaluate("Core.vstate(Core.cur(),'2.2').stops['2.2-k1'].tries") == 1, 'leaving and coming back keeps the try')
    pick(pg, 0, 'at a fire station'); pick(pg, 1, 'a hose'); ok(not pg.is_disabled('#lessonDone'), 'fire station and hose chosen from the pictures: the lesson can be finished')
    v = pg.locator('#extraFilm video'); ok(v.count() == 1 and 'What are you wearing?' in pg.inner_text('#extraFilm') and not pg.evaluate("Core.videoDone(Core.cur(), Core.sec('2.2'))"), 'the old film is there as an extra and has finished nothing')
    pg.click('#lessonDone'); pg.wait_for_timeout(300); ok(pg.evaluate("Core.videoDone(Core.cur(), Core.sec('2.2'))") and not pg.evaluate("Core.secDone(Core.cur(), Core.sec('2.2'))"), 'finished lesson, but the goal still needs its Practice')
    ok(pg.evaluate("TestRules.xpOfState({ video: { '2.2': Core.vstate(Core.cur(), '2.2') } })") == 35, 'a new learner has 20 for the lesson, 10 for a question right at once and 5 for one right later')
    pg.click('#toPractice'); pg.wait_for_timeout(900); ok(pg.evaluate("location.hash") == '#ex-2-2' and 'locked' not in pg.inner_text('body').lower()[:4000], 'Practice of Jobs opens')
    go(pg, 'gr-2-2'); ok(pg.evaluate("location.hash") == '#gr-2-2' and not pg.locator('video').count() and 'She uses' in pg.inner_text('.tp-room'), 'Grammar opens on the rule of this lesson, without a clip about clothes')
    ok(pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), 'nothing is wider than the screen')
    # history: finished with the old film (its two pauses), never saw the new questions
    old = pg.evaluate("""() => { const st = Core.cur(); st.video['2.2'] = { pos: 0, completed: true, stops: { '5.2-k1': { done: true, ok: true, tries: 2, everWrong: true }, '5.2-k2': { done: true, ok: true, tries: 1 } } }; st.stopsWrong = { e2u05s2k01: true }; Core.persist();
      return [Core.videoDone(st, Core.sec('2.2')), JSON.stringify(st.video['2.2'].stops['5.2-k1'])]; }""")
    ok(old[0] and '"everWrong":true' in old[1], 'a learner who finished with the old film stays finished; the record is not touched')
    XP = "[Core.xp(Core.cur()), TestRules.xpOfState({ video: { '2.2': Core.vstate(Core.cur(), '2.2') } })]"; xp = pg.evaluate(XP); ok(xp[1] == 35, f'the old film gave 35 {xp}'); go(pg, 'v-2-2'); t = pg.inner_text('#lessonProg') + ' | ' + pg.inner_text('#lessonChoose, #main > div:has(#lessonDone)')
    ok(pg.query_selector('#toPractice') and not pg.query_selector('#lessonDone') and '0/2' not in t, 'opened again, the lesson says it is finished and leads to Practice: ' + ' '.join(t.split())[:150])
    ok(pg.evaluate(XP) == xp, 'opening it gives no points'); chip = pg.locator('.lcheck .qxp').count(); pick(pg, 0, 'at a fire station'); pick(pg, 1, 'a hose'); ok(pg.evaluate(XP) == xp and not chip, 'nor does answering the two questions that came later (Codex, 25 Dec: 35 became 55)'); ok(pg.query_selector('#toPractice') and pg.evaluate("Core.videoDone(Core.cur(), Core.sec('2.2')) && !!Core.cur().video['2.2'].stops['2.2-k1'].ok"), 'the new questions can still be tried')
    pg.click('#toPractice'); pg.wait_for_timeout(900); ok(pg.evaluate("location.hash") == '#ex-2-2', 'and Practice opens from there')
    go(pg, 'profile'); ok(pg.inner_text('#tileWrong small').startswith('0 '), 'and the coat question does not come back under Jobs')
    # six histories of this lesson; until 25 Dec a learner who had opened the new questions without finishing them gained 15 or 20 points later (JOBS-XP-01)
    WAS = {'5.2-k1': {'done': True, 'ok': True, 'tries': 2, 'everWrong': True}, '5.2-k2': {'done': True, 'ok': True, 'tries': 1}}
    SET = "stops => { Object.assign(Core.cur(), { items: {}, drill: {}, mastered: {}, stopsWrong: {}, ws: [], video: stops ? { '2.2': { pos: 0, completed: true, stops } } : {} }); Core.persist(); }"
    XP2 = "async () => { await Core.flush(); return [Core.xp(Core.cur()), TestRules.xpOfState(await Backend.loadProgress(Core.cur().id, Core.UNIT))]; }"   # the page, and the server's rule on what was saved
    STOPS = "JSON.stringify(Core.vstate(Core.cur(), '2.2').stops)"
    for who, stops, slip, x0, x1 in [('finished with the old film, new questions never opened', WAS, False, 35, 35), ('opened them in between and left', {**WAS, '2.2-k1': {'tries': 0}, '2.2-k2': {'tries': 0}}, False, 35, 35),
        ('the first one right in between', {**WAS, '2.2-k1': {'tries': 1, 'resp': 2, 'ok': True, 'done': True, 'score': 1}, '2.2-k2': {'tries': 0}}, False, 45, 45),
        ('the first one tried wrong in between', {**WAS, '2.2-k1': {'tries': 1, 'resp': 0, 'wrong': 1, 'everWrong': True, 'firstWrong': 0}, '2.2-k2': {'tries': 0}}, False, 35, 35),
        ('new learner, both right at once', None, False, 0, 40), ('new learner, one right on the second try', None, True, 0, 35)]:
        pg.evaluate(SET, stops); got = [pg.evaluate(XP2)]; go(pg, 'u-2'); go(pg, 'v-2-2'); once = pg.evaluate(STOPS); go(pg, 'u-2'); go(pg, 'v-2-2'); twice = pg.evaluate(STOPS); got.append(pg.evaluate(XP2))
        if slip: pick(pg, 0, 'at a school')
        for i, w in enumerate(('at a fire station', 'a hose')):
            if pg.locator('.lcheck').nth(i).locator('button', has_text='Check').count(): pg.locator('.lcheck').nth(i).locator('.opt', has_text=w).click(); pg.locator('.lcheck').nth(i).locator('button', has_text='Check').click(); pg.wait_for_timeout(300)
        if stops is None: pg.click('#lessonDone'); pg.wait_for_timeout(300)
        got.append(pg.evaluate(XP2)); ok(got == [[x0, x0], [x0, x0], [x1, x1]] and once == twice and pg.evaluate("Core.stopsLeft(Core.cur(), Core.sec('2.2')).length") == 0, f'{who}: {x0} stays {x1}' if x0 == x1 else f'{who}: {x0} becomes {x1}')
        if got != [[x0, x0], [x0, x0], [x1, x1]] or once != twice: print('      page and server before, opened twice, answered:', got, '' if once == twice else f'· marks {once} then {twice}')
    # done again in "Redo wrong answers": review, so the points of the first time stay and no more come; the page says so
    go(pg, 'profile'); n = pg.inner_text('#tileWrong small'); x0 = pg.evaluate(XP2) + [pg.evaluate('Core.xpNow()')]; pg.click('#tileWrong'); pg.wait_for_timeout(500); top = pg.inner_text('#main > p.muted'); c = pg.locator('.qcard').first; chip = c.locator('.qxp').count()
    ok(n.startswith('1 ') and 'first time you answer' in top and 'review and gives no XP' in top and not chip, f'the list of wrong answers says that doing a question again gives no XP, and the question promises none: {n} · {top}')
    c.locator('.opt', has_text='at a fire station').click(); c.locator('button', has_text='Check').click(); pg.wait_for_timeout(400); x1 = pg.evaluate(XP2) + [pg.evaluate('Core.xpNow()')]
    ok(x1 == x0 and 'Spot on' in c.inner_text() and 'XP' not in c.inner_text(), f'right first time in the drill: page, server and level stay {x0} (Codex, 25 Dec: 35 became 47) {x1}')
    go(pg, 'profile'); ok(pg.inner_text('#tileWrong small').startswith('0 '), 'and it leaves the list')
    # points given by the old rule are kept
    pg.evaluate("() => { const st = Core.cur(), r = st.drill['wrong:' + Core.sec('2.2').stops[0].q.id]; delete r.extra; Core.persist(); }"); x2 = pg.evaluate(XP2); go(pg, 'u-2'); go(pg, 'profile'); ok(x2 == [35, 47] and pg.evaluate(XP2) == x2, f'the 12 points a learner had from such a drill before stay {x2}')
    ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
r = subprocess.run(['node', '-e', """const R=require('./shared/test-rules.js'),C=JSON.parse(require('fs').readFileSync('web/content/stage22-unit02.json')),v={};for(const s of C.sections)v[s.id]={completed:true,stops:{}};
const items=Object.fromEntries(C.sections.flatMap(s=>s.req).map(q=>[q.id,{done:true}]));const a=R.missingForTest(C,{video:v,items},'stage22-unit02').length;delete v['2.2'];const b=R.missingForTest(C,{video:v,items},'stage22-unit02');console.log(a,b.length,b[0].sec)"""], cwd=ROOT, capture_output=True, text=True).stdout.split()
ok(r == ['0', '1', '2.2'], f"the server's rule for the Unit Test agrees {r}")
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
