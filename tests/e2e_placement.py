"""Sign-up placement quiz: after choosing Stage 2–9 the learner may take a short quiz on the previous stage, see a chart per unit,
go back a stage (after confirming) or carry on; the first home page congratulates them on reaching the stage's islands.
What it may ask and how it counts: PLACE-ASK-01, PLACE-MARK-01 (the rules themselves: tests/placement.test.mjs)."""
import json, os, re, sys
from playwright.sync_api import sync_playwright
from family_help import account, permissions, LOAD, ask, leave, start_quiz, run_quiz, percent
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def to_stage(pg, email, stage, w=1200):
    pg.set_viewport_size({'width': w, 'height': 844 if w == 390 else 900})
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel'); pg.evaluate("location.hash='signup'"); pg.wait_for_selector('#whoParent')
    account(pg, 'Linh Pham', email); pg.wait_for_selector('#suYear')
    pg.select_option('#suYear', index=3); pg.select_option('#suGrade', index=3); pg.fill('#suSchool', 'Test School'); pg.click('#suNext2'); pg.wait_for_selector('.su-stage')
    pg.click(f'.su-stage[data-stage="{stage}"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip,#suTerms')
def word(pg):   # a listening card of English 1 and 2 is answered when its own word has begun to sound: before that it asks nothing yet. One player says everything: a listener left on it by a recording that was cut short must not take the guide of the next card for the word
    say = pg.evaluate("(q => (q.tap.part === 'listen' ? q.tap.say : ''))(__Q[document.querySelector('.pl-q').dataset.qid])")
    if not say: return
    pg.evaluate("own => { window.__w = 0; const P = HTMLMediaElement.prototype, p = window.__play = window.__play || P.play; P.play = function () { const s = this.src; if (s.endsWith(own)) this.addEventListener('playing', () => { if (this.src === s) __w = 1; }, { once: true }); return p.apply(this, arguments); }; }", '/' + re.sub('[^a-z]+', '-', re.sub('[‘’“”]', '', say.lower())).strip('-') + '.mp3'); pg.wait_for_function('window.__w', timeout=15000); pg.wait_for_timeout(60)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(reduced_motion='reduce'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    to_stage(pg, 'pl1@example.com', 5)
    ok(pg.query_selector('#plSkip') is not None and len(pg.query_selector_all('[data-pl]')) == 3, 'P1 Stage 5: quiz offered in Science, Maths and ESL, with Skip')
    units = len([u for u in pg.evaluate("fetch('content/stage14.json').then(r=>r.json())")['units'] if u.get('ready')])
    n = run_quiz(pg, 14)
    ok(n == units * 2 + round(units / 4 + .01), f'P2 Maths quiz: two questions from each of the {units} Stage 4 units, and a hard one in a quarter of them ({n})')
    rows = pg.query_selector_all('.pl-row'); low = pg.query_selector_all('.pl-row.low')
    ok(len(rows) == units and len(low) == units and percent(pg) == 0, 'P3 Every answer wrong: 0%, a bar per unit, every unit marked not secure')
    ok('Stage 4 again' in pg.inner_text('#plAdvice') and 'primary' in pg.get_attribute('#plRedo', 'class'), 'P4 Below 50%: suggests studying Stage 4 again')
    pg.click('#plMore'); pg.wait_for_selector('#plSkip')
    ok(pg.query_selector('[data-pl="14"].on') is not None and '%' in pg.inner_text('[data-pl="14"]') and 'Continue to Stage 5' in pg.inner_text('#plSkip'), 'P4a Back on the list: Maths shows its result, Skip becomes Continue')
    run_quiz(pg, 4); ok(pg.inner_text('#plScore').startswith('Science'), 'P4b A second subject (Science) shows its own result straight away')
    pg.click('#plMore'); pg.wait_for_selector('#plSkip'); ok(len(pg.query_selector_all('[data-pl].on')) == 2, 'P4c Two quizzes done, both kept')
    pg.click('[data-pl="14"]'); pg.wait_for_selector('#plScore'); ok(pg.inner_text('#plScore').startswith('Mathematics'), 'P4d Tapping a done quiz shows its result again')
    pg.click('#plRedo'); pg.wait_for_selector('#plYes'); ok('Are you sure' in pg.inner_text('.plbox'), 'P5 Going back asks to confirm')
    pg.click('#plYes'); permissions(pg)
    ok(pg.query_selector('.su-plan[data-plan="4"]') is not None and pg.query_selector('.su-plan[data-plan="5"]') is None, 'P6 Yes: the plan step is now Stage 4')
    pg.click('.su-plan[data-plan="14"]'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_selector('#arrivedBanner')
    ok('Stage 4 islands' in pg.inner_text('#arrivedBanner'), 'P7 First home page: congratulations on reaching the Stage 4 islands')
    pg.wait_for_timeout(800); saved = pg.evaluate("(async()=>{const st=Core.cur(); const all=await Backend.loadAll ? null : null; const raw=Object.keys(localStorage).map(k=>localStorage.getItem(k)).find(v=>v&&v.includes('\"placement\"'));return raw?JSON.stringify(Object.values(JSON.parse(raw).progress||{}).map(p=>p.placement).filter(Boolean)[0]||null):null})()")
    ok(saved and '"quiz_stage":4' in saved and '"14"' in saved and '"chose_stage":4' in saved, 'P17 The quiz results are kept with the new account (for staff in Admin)')
    pg.evaluate("location.hash='map'"); pg.wait_for_timeout(300); pg.evaluate("location.hash='home'"); pg.wait_for_timeout(500)
    ok(pg.query_selector('#arrivedBanner') is None, 'P8 The congratulations line shows once')
    to_stage(pg, 'pl2@example.com', 3, 360)
    run_quiz(pg, 22, lambda i: i % 2 == 0); pg.screenshot(path='/tmp/pl_mobile.png', full_page=True)
    over = pg.evaluate("document.documentElement.scrollWidth > innerWidth + 1")
    ok(not over, 'P9 Phone (360 px): ESL Stage 2 result chart fits the screen')
    pg.click('#plRedo'); pg.click('#plNo'); permissions(pg)
    ok(pg.query_selector('.su-plan[data-plan="23"]') is not None, 'P10 No: keeps Stage 3')
    to_stage(pg, 'pl3@example.com', 1)
    ok(pg.query_selector('#plSkip') is None and pg.query_selector('#suTerms') is not None, 'P11 Stage 1: no quiz, straight to the permissions')
    to_stage(pg, 'pl4@example.com', 6); pg.click('#plSkip'); permissions(pg)
    ok(pg.query_selector('.su-plan[data-plan="6"]') is not None, 'P12 Skip keeps the chosen stage')
    to_stage(pg, 'pl5@example.com', 5); pg.click('[data-pl="4"]'); pg.wait_for_selector('.plbox #plNext', timeout=20000)
    ok(pg.query_selector('.plbox #plClose') is not None, 'P14 The quiz opens in its own box with a close (X) button')
    pg.click('#plClose'); pg.wait_for_timeout(200)
    ok(pg.query_selector('.plbox') is None and pg.query_selector('#plSkip') is not None, 'P15 X closes the box at once and goes back to the subject list')
    run_quiz(pg, 4); pg.click('#plGo'); permissions(pg)
    ok(pg.query_selector('.plbox') is None and pg.query_selector('.su-plan[data-plan="5"]') is not None, 'P16 From the result in the box, the button goes straight to the plan and payment step')
    ok(not errs, 'P13 No page errors ' + '; '.join(errs[:3]))

    # Q: English. What it asks (PLACE-ASK-01)
    to_stage(pg, 'pl6@example.com', 2, 390)
    pg.evaluate("(() => { window.__src = []; const p = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { __src.push(this.src); return p.apply(this, arguments); }; })()")
    n = start_quiz(pg, 21); seen, bad, over, heard = [], [], [], 0
    for i in range(n):
        word(pg); pg.wait_for_timeout(450)
        q = pg.evaluate("(() => { const h = document.querySelector('.pl-q'), q = __Q[h.dataset.qid]; return { id: q.id, part: q.tap.part, n: h.querySelectorAll('.opt').length, pics: h.querySelectorAll('.tp-big svg').length, text: h.innerText + ' ' + document.querySelector('.plbox .qp').innerText, name: (q.options.find(o => o.ok) || {}).t, fits: document.querySelector('.plbox').scrollHeight <= innerHeight + 2, src: __src.splice(0) }; })()")
        seen.append(q['part']); heard += q['part'] == 'listen' and any('media/practice/s21/' in x for x in q['src'])
        if q['n'] < 2 or q['part'] in ('speak', 'spell') or q['part'] == 'listen' and q['name'].lower() in q['text'].lower(): bad.append(q['id'])
        if not q['fits']: over.append(q['id'])
        pg.evaluate('__ans(true)'); pg.click('#plNext')
    ok(n == 27 and {x: seen.count(x) for x in set(seen)} == {'listen': 9, 'read': 9, 'gram': 9} and not bad, f'Q1 English 1: in each unit a word to hear, one to read and a sentence, never "say it" or "spell it", and no name under a picture {bad}')
    ok(heard == 9, f'Q2 The guide says the word of every listening question ({heard} of 9)'); ok(len(over) <= 2, f'Q3 A question fits a phone screen of 844 px {over}')
    ok(percent(pg) == 100 and 'secure' in pg.inner_text('#plAdvice') and pg.query_selector('.plnote') is None, 'Q4 Every answer right: 100%'); pg.click('#plGo')

    to_stage(pg, 'pl7@example.com', 9, 390); rec = lambda: pg.query_selector('.plbox .lstn.on') is not None
    n = start_quiz(pg, 28); decks, texts, lone, one = 0, 0, [], []
    for i in range(n):
        q = pg.evaluate("(() => { const h = document.querySelector('.pl-q'), q = __Q[h.dataset.qid]; return { id: q.id, l: !!q.listen, c: (q.ctx || '').length, deck: !!h.querySelector('.lstn-play'), text: !!document.querySelector('.plbox .qctx'), n: h.querySelectorAll('.opt').length, p: document.querySelector('.plbox .qp').innerText }; })()")
        decks += q['l'] and q['deck']; texts += q['c'] >= 200 and q['text']
        if q['l'] != q['deck'] or bool(q['c']) != q['text'] or q['n'] < 3 or q['p'].startswith('Listen again'): lone.append(q['id'])
        if i == 0:
            pg.click('.plbox .lstn-play'); pg.wait_for_timeout(900); a = rec(); pg.click('#plNext'); pg.wait_for_timeout(300); off = pg.evaluate("Primary.current()"); pg.click('#plBack'); pg.wait_for_timeout(300); pg.click('.plbox .lstn-play'); pg.wait_for_timeout(900)
            ok(a and off is None and rec(), 'Q5 A recording plays, stops with its question and plays again when the learner comes back')
        one.append(q['id']); pg.evaluate('r => __ans(r)', i < 14); pg.click('#plNext')
    ok(decks == 9 and texts == 9 and not lone, f'Q6 English 8: in every unit a recording with its button and a text to read ({decks}, {texts}), nothing without its sound or text {lone}')
    ok(percent(pg) == 52 and 'You can start Stage 9' in pg.inner_text('#plAdvice') and len(pg.query_selector_all('.pl-chart:not(#plSkills) .pl-row.low')) == 4 and len(pg.query_selector_all('#plSkills .pl-row')) == 3, f'Q7 14 of 27 right is 52%: Stage 9, with the weak units named ({percent(pg)}%)')
    pg.click('#plAgain'); pg.wait_for_selector('#plNext'); two = [(pg.evaluate('r => __ans(r)', i < 13), pg.click('#plNext'))[0] for i in range(27)]; pg.wait_for_selector('#plScore')
    ok(percent(pg) == 48 and 'Stage 8 again first' in pg.inner_text('#plAdvice'), f'Q8 Taken again, 13 of 27 is 48%: Stage 8 first ({percent(pg)}%)')
    ok(len(set(one + two)) == 54, f'Q8a Taken again, the quiz asks 27 other questions (the same: {sorted(set(one) & set(two))})')
    ok(sorted(pg.evaluate("JSON.parse(localStorage.getItem('camday.quizold'))['28']")) == sorted(one + two), 'Q8b The device keeps which questions were asked, so that a brother or a sister gets others too')

    # what goes wrong on the way does not count against the learner (PLACE-MARK-01)
    pg.click('#plAgain'); pg.wait_for_selector('#plNext'); gone = []
    pg.route('**/media/practice/s28/*.mp3', lambda r: r.abort())
    for i in range(27):
        if pg.query_selector('.plbox .lstn-play') and len(gone) < 2: gone.append(i); pg.click('.plbox .lstn-play'); pg.wait_for_selector('.plbox .nosound', timeout=8000); pg.evaluate('__ans(false)')
        else: pg.evaluate('__ans(true)')
        pg.click('#plNext')
    pg.wait_for_selector('#plScore'); ok(percent(pg) == 100 and '2 questions could not be shown or played' in pg.inner_text('.plbox-body'), f'Q9 Two recordings that do not start are left out: 25 of 25 ({percent(pg)}%)'); pg.unroute('**/media/practice/s28/*.mp3')
    pg.route('**/media/practice/s28/*.mp3', lambda r: r.fulfill(status=404) if r.request.method == 'HEAD' else r.continue_())
    pg.click('#plAgain'); pg.wait_for_selector('#plNext', timeout=30000); ids = []
    for i in range(int(pg.inner_text('.plbox h1').split(' of ')[1])): ids.append(pg.get_attribute('.pl-q', 'data-qid')); pg.click('#plNext')
    ok(len(ids) == 18 and not pg.evaluate("ids => ids.some(i => __Q[i].listen)", ids), f'Q10 Recordings that are gone are seen before the quiz starts, and not asked ({len(ids)} questions)'); pg.unroute('**/media/practice/s28/*.mp3')
    ok(pg.query_selector('#plFew') is not None and 'You answered 0 of 27' in pg.inner_text('.plbox-body') and pg.query_selector('#plScore') is None, 'Q11 Nothing answered: no result and no advice')
    pg.click('#plOn'); first = pg.get_attribute('.pl-q', 'data-qid'); ok(first == ids[0], 'Q12 "Go on" leads to the first open question')
    pg.evaluate('__ans(false)'); pg.click('#plNext'); pg.click('#plBack'); pg.evaluate('__ans(true)'); pg.click('#plNext'); [(pg.evaluate('r => __ans(r)', i < 10), pg.click('#plNext')) for i in range(13)]; [pg.click('#plNext') for _ in range(4)]
    pg.wait_for_selector('#plScore'); ok(percent(pg) == 61 and '4 questions were left open' in pg.inner_text('.plbox-body') and 'Listening was not checked' in pg.inner_text('#plAdvice'), f'Q13 A corrected answer counts as the last one; 11 right, 3 wrong, 4 open of the 18 that were there: 61%, and listening was not checked ({percent(pg)}%)')
    pg.click('#plMore'); pg.wait_for_selector('#plSkip'); ok('61%' in pg.inner_text('[data-pl="28"]'), 'Q14 The last result stands on the list')
    pg.route('**/content/stage8-unit0*.json', lambda r: (pg.wait_for_timeout(700), r.continue_())); pg.click('[data-pl="8"]'); pg.wait_for_selector('.plbox #plClose'); pg.click('#plClose'); pg.wait_for_timeout(3500)
    ok(pg.query_selector('.plbox') is None, 'Q15 Closed while it loads: the quiz does not come back by itself'); pg.unroute('**/content/stage8-unit0*.json')

    # after the account is made: the weak units, and a quiz from before the repair
    pg.click('#plSkip'); permissions(pg); pg.click('.su-plan[data-plan="29"]'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(800)
    P = pg.evaluate("Core.S.states.placement"); low = [u['n'] for u in P['results']['28']['units'] if u['pct'] < 60]
    ok(P['v'] == 2 and P['quiz_stage'] == 8 and P['results']['28']['pct'] == 61 and len(low) > 0, f"Q16 The account keeps the result that was shown (61%, weak units {low})")
    def gaps(): pg.evaluate("location.hash='map'"); pg.wait_for_timeout(400); pg.evaluate("location.hash='home'"); pg.wait_for_timeout(900); return [x.inner_text() for x in pg.query_selector_all('#gapCard .wrev b')]
    g = gaps(); ok([int(x.split('Unit ')[1]) for x in g] == low, f'Q17 "Fix the gaps" shows these units, no others {g}')
    pg.evaluate("Object.assign(Core.S.states.placement, { v: undefined, repaired: { '28-1': 80, '8-2': 90 } }); Core.S.states.placement.results['8'] = { pct: 40, units: [{ n: 2, t: 'Two', pct: 0 }] }"); g = gaps(); btn = pg.query_selector('#gapCard #gapAgain a')
    ok(['English' in x for x in g] == [False] and btn is not None, f'Q18 An English result from before the repair is not used, and the learner is asked to take the new quiz; Science stays {g}')
    was = pg.evaluate("JSON.stringify(Core.S.states.placement)"); stage = pg.evaluate("Core.STAGE"); pg.evaluate(LOAD, 28); btn.click(); pg.wait_for_selector('#plNext', timeout=30000); pg.click('#plClose'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(900)
    ok(pg.evaluate("JSON.stringify(Core.S.states.placement)") == was and pg.query_selector('.plbox') is None and pg.query_selector('#gapAgain') is not None, 'Q19 Left before the end: nothing is kept, and it can be taken later')
    pg.click('#gapAgain a'); pg.wait_for_selector('#plNext', timeout=30000); [(pg.evaluate('r => __ans(r)', i < 24), pg.click('#plNext')) for i in range(27)]; pg.wait_for_selector('#plScore')
    ok(percent(pg) == 89 and not pg.query_selector_all('#plRedo,#plMore') and 'Back to the dashboard' in pg.inner_text('#plGo') and 'choose to study' not in pg.inner_text('#plAdvice'), f'Q20 Taken again from the dashboard: a result, and no choice of a stage or a plan ({percent(pg)}%)')
    pg.click('#plGo'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(900); P = pg.evaluate("JSON.parse(JSON.stringify(Core.S.states.placement))")
    ok(P['v'] == 2 and P['results']['28']['pct'] == 89 and P['results']['8']['pct'] == 40 and json.dumps(P['before'], sort_keys=True) == json.dumps(json.loads(was), sort_keys=True) and P['repaired'] == {'8-2': 90} and pg.evaluate("Core.STAGE") == stage, 'Q21 The new result counts, the old one stays on record, the other subjects and the stage are as they were')
    ok(pg.query_selector('#gapAgain') is None and any('English' in x.inner_text() for x in pg.query_selector_all('#gapCard .wrev b')), 'Q22 The dashboard shows the units of the new result'); pg.evaluate("location.hash='quiz-28'"); pg.wait_for_function("location.hash==='#home'")
    ok(pg.query_selector('.plbox') is None, 'Q23 The way there is closed again')

    # a unit that could not be checked is never called secure (Codex, 31 Dec 2026). The pictures really do not come: their requests are stopped (PLACE-LOST-01)
    cut, say, PIC = [], [], "const pic = (q.fig || {}).kind === 'vfig'; "; stop = lambda r: (cut.append(1), r.abort())
    def pictures(come):   # every question right; the pictures of the library come, or not
        n = int(pg.inner_text('.plbox-n').split('/')[1])
        for i in range(n):
            if come: pg.wait_for_function("!document.querySelector('.plbox .vfig:empty')", timeout=15000)
            pg.evaluate('__ans(true)'); pg.click('#plNext')
        pg.wait_for_selector('#plScore,#plFew'); return pg.inner_text('.plbox-body')
    for one, come in (("k === 'E' && k", False), ('null', False), ("k === 'E' && k", True)):   # Unit 1 of Science 7: four questions with such a picture, and one without or none; two without in every other unit
        to_stage(pg, f'pl8{len(say)}@example.com', 8, 1024); ask(pg, f"(q, k, u) => {{ {PIC} return u ? !pic && k !== 'H' && k + u : pic ? q.id : {one}; }}")
        if not come: pg.route('**/library/vfig/**', stop)
        start_quiz(pg, 7); t = pictures(come); say.append((pg.inner_text('#plAdvice'), t)); pg.unroute('**/library/vfig/**')
    ok(len(cut) > 7 and all('that was checked is secure' in a and 'Every Stage' not in a and 'Not checked this time: Unit 1.' in t and '4 questions could not be shown' in t for a, t in say[:2]), f'Q24 The pictures of Unit 1 do not come, one other question or none is left there, all the rest right: no word that every unit is secure ({say[0][0]})')
    ok('Every Stage 7 unit is secure' in say[2][0] and 'Not checked' not in say[2][1] and 'could not be shown' not in say[2][1], f'Q25 The same quiz with its pictures: every unit is secure ({say[2][0]})')
    to_stage(pg, 'pl8b@example.com', 8, 1024); ask(pg, f"(q, k, u) => {{ {PIC} return pic ? 'pic' + u : k === 'E' || k === 'M' && u < 4 ? k + u : ''; }}"); pg.route('**/library/vfig/**', stop); n = start_quiz(pg, 7); t = pictures(False); pg.unroute('**/library/vfig/**')
    ok(pg.query_selector('#plFew') is not None and pg.query_selector('#plAdvice') is None and 'Only 4 of 14 units could be checked' in t and pg.query_selector('#plAgain') is not None, f'Q26 One picture does not come in every unit, the other questions right ({n - 14} of {n}): four units are judged, so there is no result and no advice')

    # sound that does not come, comes late, or comes after all (Codex, CD-QA-1231-R2)
    NOVOICE = "Object.defineProperty(window, 'speechSynthesis', { value: undefined, configurable: true })"; note = lambda: [x.inner_text() for x in pg.query_selector_all('.plnote')]
    def rest(n, skip): [(pg.evaluate('__ans(true)'), pg.click('#plNext')) for _ in range(n - skip)]; pg.wait_for_selector('#plScore,#plFew')
    for st, cut in ((21, True), (22, True), (22, False)):
        to_stage(pg, f'pl9{st}{cut}@example.com', st % 10 + 1, 390); pg.evaluate(NOVOICE); bad = re.compile(rf'/s{st}/(?!listen-and-tap|hello)'); hits = []
        pg.route(bad, lambda r: (hits.append(1), r.abort())); n = start_quiz(pg, st); k = 0   # the guide says what to do, the word itself does not come
        while pg.evaluate("__Q[document.querySelector('.pl-q').dataset.qid].tap.part") != 'listen': pg.evaluate('__ans(true)'); pg.click('#plNext'); k += 1
        pg.wait_for_selector('.plbox .nosound', timeout=15000); told = pg.inner_text('.plbox .nosound'); pg.unroute(bad)
        if not cut:   # once more, and now it is there
            pg.click('.plbox .spk'); pg.wait_for_selector('.plbox .nosound', state='detached', timeout=15000)
        pg.evaluate('__ans(false)'); pg.click('#plNext')
        for i in range(n - k - 1):
            word(pg); pg.evaluate('__ans(true)'); pg.click('#plNext')
        pg.wait_for_selector('#plScore'); pct = percent(pg)
        ok('did not start' in told and hits and (pct == 100 and note() == ['1 question could not be shown or played. It does not count.'] if cut else pct == 96 and note() == []), f'Q27 English {st % 10}: ' + ('the word of a card does not come: the card says so, and a wrong tap on it does not count' if cut else 'heard after a second tap on the speaker, the card counts again') + f' ({pct}%, {note()})')
    to_stage(pg, 'pl10@example.com', 9, 390); wait = []; pg.route('**/media/practice/s28/*.mp3', lambda r: wait.append(r) if r.request.method == 'GET' and not wait else r.continue_())
    n = start_quiz(pg, 28); pg.click('.plbox .lstn-play'); pg.wait_for_timeout(2500); label = pg.inner_text('.plbox .lstn-play'); pg.click('#plNext'); rest(n, 1)
    ok('Loading' in label and 'Pause' not in label and percent(pg) == 100 and note() == ['1 question could not be shown or played. It does not count.'], f'Q28 A recording still on its way: the button says so ("{label.strip()}"), and the question is not one left open ({percent(pg)}%, {note()})')
    wait.clear(); pg.click('#plAgain'); pg.wait_for_selector('#plNext', timeout=30000); pg.click('.plbox .lstn-play'); pg.wait_for_timeout(1500); pg.click('#plNext'); pg.click('#plBack'); pg.click('.plbox .lstn-play'); pg.wait_for_function("document.querySelector('.plbox .lstn-play').innerText.includes('Pause')", timeout=15000); pg.click('#plNext'); rest(n, 1)
    ok(percent(pg) == 96 and note() == ['1 question was left open. It counts as not known yet.'], f'Q29 Back, and the recording plays: heard and not answered is a question left open ({percent(pg)}%, {note()})')
    wait.clear(); pg.click('#plAgain'); pg.wait_for_selector('#plNext', timeout=30000); pg.click('.plbox .lstn-play'); pg.wait_for_selector('.plbox .nosound', timeout=16000)
    ok('Listen' in pg.inner_text('.plbox .lstn-play') and 'did not start' in pg.inner_text('.plbox .nosound'), 'Q30 After twelve seconds the panel gives up, says so and can be tried again'); pg.unroute('**/media/practice/s28/*.mp3')
    pg.click('#plClose'); pg.wait_for_selector('#plSkip'); pg.route('**/media/practice/s28/*.mp3', lambda r: r.fulfill(status=404) if r.request.method == 'HEAD' else r.continue_()); pg.click('[data-pl="28"]'); pg.click('#plAgain'); pg.wait_for_selector('#plNext', timeout=30000); n = int(pg.inner_text('.plbox h1').split(' of ')[1]); rest(n, 0); t = pg.inner_text('.plbox-body'); pg.unroute('**/media/practice/s28/*.mp3')
    ok(n == 18 and percent(pg) == 100 and 'Listening was not checked' in t and 'not checked' in pg.inner_text('#plSkills') and 'You are ready' not in t and 'you are ready for Stage 9' not in t.replace('whether you are ready for Stage 9', '') and 'is secure' not in t, 'Q31 All nine recordings gone, everything else right: no word that the learner is ready or that every unit is secure')
    pg.click('#plGo'); permissions(pg); pg.click('.su-plan[data-plan="29"]'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(1200)
    ok('could not check every skill' in pg.inner_text('#gapAgain') and pg.get_attribute('#gapAgain a', 'href') == '#quiz-28', 'Q32 The sign-up went on, and the dashboard offers the quiz again')
    pg.evaluate(LOAD, 28); pg.click('#gapAgain a'); pg.wait_for_selector('#plNext', timeout=30000); rest(27, 0); pg.click('#plGo'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(900); P = pg.evaluate("Core.S.states.placement")
    ok(pg.query_selector('#gapAgain') is None and not any(x['off'] for x in P['results']['28']['skills']) and P['chose_stage'] == 9 and P['quiz_stage'] == 8, 'Q33 Taken again with its sound: every skill is checked, and the offer goes')
    # a number without its unit is no answer yet: the page says so before it goes on, and it may still be left open (PLACE-HALF-01; Codex, 31 Dec 2026)
    to_stage(pg, 'pl11@example.com', 8, 390); pg.evaluate(LOAD, 7)
    unit = pg.evaluate("(() => { const q = Object.values(__Q).find(q => q.type === 'num' && !GradeCore.oneUnit(q) && !q.units.includes('') && GradeCore.grade(q, { v: '12', u: '' }).answered === false), d = StudyCore.quizDraw; StudyCore.quizDraw = async (...a) => { const R = await d(...a); R[0].q = q; return R; }; return q.unit; })()")
    n = start_quiz(pg, 7); here = lambda: pg.inner_text('.pl-qn'); half = lambda: pg.inner_text('#plHalf') if pg.query_selector('#plHalf') else ''
    pg.fill('.pl-q input', '12'); pg.click('#plNext'); a = here(), half(); pg.select_option('.pl-q select', unit); pg.click('#plNext'); c = here(); pg.click('#plBack'); kept = pg.input_value('.pl-q input'), pg.input_value('.pl-q select'); pg.click('#plNext'); d = here()
    ok('Question 1 of' in a[0] and 'choose a unit' in a[1] and 'leave' in a[1] and 'Question 2 of' in c and kept == ('12', unit) and 'Question 2 of' in d, f'Q35 A number without its unit: the page names what is missing and stays; with the unit it goes on, and coming back both are there {a} {kept}')
    pg.click('#plBack'); pg.select_option('.pl-q select', ''); pg.click('#plNext'); a = here(), half(); pg.click('#plNext'); c = here(); pg.click('#plBack'); pg.fill('.pl-q input', ''); pg.click('#plNext'); e = here()
    ok('Question 1 of' in a[0] and a[1] and 'Question 2 of' in c and 'Question 2 of' in e, 'Q36 Tapped again, it stays open and the quiz goes on; an empty question asks nothing')
    pg.click('#plBack'); pg.select_option('.pl-q select', unit); pg.click('#plNext'); a = half(); pg.click('#plNext'); [(pg.evaluate('__ans(true)'), pg.click('#plNext')) for _ in range(n - 1)]; pg.wait_for_selector('#plScore')
    ok('number' in a and note() == ['1 question was left open. It counts as not known yet.'], f'Q37 Only the unit chosen: the number is asked for, and left open it is a question left open {note()}')
    ask(pg, "q => q.type === 'num' && q.unit === '×' && 'x' + (q.id.length % 2)"); pg.click('#plAgain'); pg.wait_for_selector('#plNext', timeout=30000); at = here(); pg.fill('.pl-q input', '12'); pg.fill('.pl-q input', ''); pg.click('#plNext')
    ok(half() == '' and here() != at, f'Q54 A number without a unit typed and taken away again: nothing is asked ({half()!r})')

    # every word of the box can be read, by day and by night (PLACE-DARK-01)
    DIM = r"""() => { const rgb = s => (s.match(/[\d.]+/g) || []).map(Number), lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); }, over = (a, b) => { const o = a[3] == null ? 1 : a[3]; return [0, 1, 2].map(i => a[i] * o + b[i] * (1 - o)); };
      const back = e => (!e ? [255, 255, 255] : over(rgb(getComputedStyle(e).backgroundColor), back(e.parentElement))), w = document.createTreeWalker(document.querySelector('.modal-bg') || document.querySelector('.plbox'), NodeFilter.SHOW_TEXT), out = [];
      while (w.nextNode()) { const e = w.currentNode.parentElement, t = w.currentNode.nodeValue.trim(); if (!t || e.closest('svg,.sr-only,option,[hidden],.fig') || !e.getClientRects().length) continue; const b = back(e), a = lum(over(rgb(getComputedStyle(e).color), b)), c = lum(b), r = (Math.max(a, c) + .05) / (Math.min(a, c) + .05); if (r < 4.5) out.push(r.toFixed(1) + ' ' + t.slice(0, 24)); }
      return [...new Set(out)]; }"""
    to_stage(pg, 'pl12@example.com', 9, 390); dim = {}
    def look(name):
        for dark in (True, False):
            pg.evaluate("d => document.documentElement.classList.toggle('dark', d)", dark); pg.wait_for_timeout(250); x = pg.evaluate(DIM)
            if x: dim[f'{name}, {"dark" if dark else "light"}'] = x[:4]
    ask(pg, "q => q.type + !!q.ctx + !!q.listen"); start_quiz(pg, 28); look('English 8'); pg.evaluate('__ans(true)'); pg.click('#plClose'); pg.wait_for_selector('.modal'); look('leave?'); pg.click('.modal button:has-text("Leave the quiz")'); pg.wait_for_selector('#plSkip')
    ask(pg); run_quiz(pg, 28, lambda i: i % 2 == 0); look('result'); pg.click('#plRedo'); look('again?'); pg.click('#plClose'); pg.wait_for_selector('#plSkip')
    for k in (8, 18):
        ask(pg, "q => q.type"); n = start_quiz(pg, k)
        for i in range(n): look(f'{k} ' + pg.evaluate("__Q[document.querySelector('.pl-q').dataset.qid].type")); pg.evaluate('r => __ans(r)', i % 2 == 0); pg.click('#plNext')
        pg.wait_for_selector('#plScore,#plFew'); look(f'{k} end'); leave(pg)
    ok(not dim, f'Q38 Light and dark, every word of the quiz has a contrast of 4.5 and more with its paper {dim}')

    # a table to tick: a box left empty is not ticked, as in Practice (PLACE-TICK-01)
    to_stage(pg, 'pl13@example.com', 5, 390); ask(pg, "q => q.type === 'grid' && GradeCore.isTick(q) && q.id"); n = start_quiz(pg, 4)
    for i in range(n):   # what is asked for is ticked, nothing else is touched: "Tick the …" has one column of it, "Does it need energy?" (yes | no) one tick in every row
        pg.evaluate("(() => { const h = document.querySelector('.pl-q'), q = __Q[h.dataset.qid], c = h.querySelectorAll('.cell'); q.rows.forEach((r, i) => r.a.forEach((a, j) => { if (a === '✓' && !(j && /^Tick/.test(q.prompt))) c[i * r.a.length + j].click(); })); })()"); pg.click('#plNext')
    pg.wait_for_selector('#plScore,#plFew', timeout=3000); ok(n > 20 and pg.query_selector('#plScore') is not None and percent(pg) == 100, f'Q39 {n} tables to tick, the right boxes ticked and the others left empty: all right ({pg.inner_text(".plbox h1")})')

    # an answer that is begun and not finished is named once, whatever its kind; then it may stay open. A whole answer never is, right or wrong (PLACE-HALF-01)
    to_stage(pg, 'pl14@example.com', 8, 390); told = {}; PART = {   # the first part of an answer, given like a learner gives it
        'match': lambda: (pg.click('.pl-q .mleft >> nth=0'), pg.click('.pl-q .mchip >> nth=0')), 'grid': lambda: pg.select_option('.pl-q table select >> nth=0', index=1), 'cross': lambda: pg.click('.pl-q .cell >> nth=0'), 'rows': lambda: pg.click('.pl-q .cell >> nth=0'),
        'label': lambda: pg.select_option('.pl-q .selgrid select >> nth=0', index=1), 'table': lambda: pg.fill('.pl-q .cellin >> nth=0', '5'), 'cloze': lambda: pg.fill('.pl-q .gap >> nth=0', 'mass'), 'graph': lambda: pg.click('.pl-q .opts .opt >> nth=0'), 'multi': lambda: pg.click('.pl-q .opt >> nth=0'),
        'num': lambda: pg.fill('.pl-q .numin', '-'), 'expr': lambda: (pg.click('.pl-q .mqf'), pg.keyboard.type('3x+'))}
    KIND = "q => (q.type === 'grid' ? !GradeCore.isTick(q) ? 'grid' : /cross|✗/i.test(q.prompt) ? 'cross' : !/tick/i.test(q.prompt) && 'rows' : q.type === 'multi' ? /\\bTWO\\b/.test(q.prompt) && 'multi' : q.type === 'table' ? q.rows.flat().filter(c => c && c.ans != null).length > 2 && 'table' : q.type === 'cloze' ? q.blanks.length > 1 && 'cloze' : q.type === 'graph' ? q.follow && 'graph' : /^(match|label|num|expr)$/.test(q.type) && q.type)"
    bad = pg.evaluate(LOAD, 7) or pg.evaluate("Object.values(__Q).filter(q => q.type !== 'mcq' && [true, false].some(ok => QE.unfinished(q, __whole(q, ok)))).map(q => q.id)")
    for k in (7, 17):
        ask(pg, KIND); n = start_quiz(pg, k); bad += pg.evaluate("Object.values(__Q).filter(q => q.type !== 'mcq' && [true, false].some(ok => QE.unfinished(q, __whole(q, ok)))).map(q => q.id)")
        for i in range(n):
            x = pg.evaluate(f"({KIND})(__Q[document.querySelector('.pl-q').dataset.qid])"); PART[x](); at = here(); pg.click('#plNext'); told[f'{k} {x}'] = half() if here() == at else 'gone on'
            if here() == at: pg.click('#plNext')
            if pg.query_selector('.plbox-n') and i < n - 1 and here() == at: told[f'{k} {x}'] += ' and stays'
        pg.wait_for_selector('#plFew'); t = pg.inner_text('.plbox-body'); told[f'{k} end'] = f'You answered 0 of {n}' in t; leave(pg)
    ok(len(told) > 12 and all(v is True or 'leave this question open' in str(v) and 'and stays' not in v for v in told.values()), f'Q40 Every kind of answer that is only begun: what is open is said once, then the quiz goes on and counts it as left open {told}')
    ok(not bad, f'Q41 No whole answer of Science 7 and Mathematics 7, right or wrong, is called unfinished {bad[:5]}')

    # one tap, one step: the second tap of a double tap finds nothing under it, neither the next button nor an answer (PLACE-TAP-01)
    def twice(sel):
        e = pg.query_selector(sel); e.scroll_into_view_if_needed(); r = e.bounding_box(); x, y = r['x'] + r['width'] / 2, r['y'] + r['height'] / 2
        pg.mouse.click(x, y); pg.wait_for_timeout(120); pg.mouse.click(x, y); pg.wait_for_timeout(450)
    slow = lambda: (pg.evaluate("document.getElementById('quick').remove()"), pg.wait_for_timeout(450))
    to_stage(pg, 'pl15@example.com', 9, 390); n = start_quiz(pg, 8); slow(); odd = []
    for i in range(n - 1):
        pg.evaluate('r => __ans(r)', i % 2 == 0); twice('#plNext'); x = pg.evaluate("[document.querySelector('.pl-qn').textContent.split(' ')[1], document.querySelectorAll('.pl-q .opt.sel').length]")
        if x != [str(i + 2), 0]: odd.append((i + 2, x))
        if x[0] != str(i + 2): break
    if not odd: pg.evaluate('__ans(true)'); twice('#plNext')
    ok(not odd and pg.query_selector('#plScore') is not None, f'Q42 Every "Next question" tapped twice: each question is seen and nothing is chosen on it, and the results stay on the page {odd[:4]}')
    if pg.query_selector('#plMore'): pg.click('#plMore')
    else: leave(pg)
    ask(pg, "q => q.type === 'match' && q.type"); start_quiz(pg, 18); slow(); PART['match'](); twice('#plNext')
    ok('Still open' in half(), f'Q43 A double tap under a half answer: the page has said what is missing and waits ({half()[:60]!r})')

    # the keyboard: the focus is in the quiz, on its new question, and never on the X; the quiz with answers in it asks before it goes (PLACE-KEYS-01)
    AT = "(() => { const a = document.activeElement, w = a.closest('.modal-bg') ? 'window' : a.closest('.pl-q') ? 'question' : a.closest('.plbox') ? 'quiz' : 'behind'; return w + (a.id ? ' #' + a.id : a.tagName === 'H1' ? ' heading' : a.closest('.btnrow') ? ' ' + a.textContent : ''); })()"
    to_stage(pg, 'pl16@example.com', 8, 1024); ask(pg, "q => q.type"); n = start_quiz(pg, 7); pg.wait_for_timeout(100); first, out, step = [pg.evaluate(AT)], [], []
    for back in (False, True):
        for _ in range(30): pg.keyboard.press('Shift+Tab' if back else 'Tab'); out.append(pg.evaluate(AT))
    for i in range(2, n + 1):   # Enter held a little too long
        pg.evaluate('__ans(true)'); pg.focus('#plNext'); pg.keyboard.press('Enter'); pg.wait_for_timeout(60); first.append(pg.evaluate(AT)); pg.keyboard.press('Enter'); pg.wait_for_timeout(60); step.append((here().split()[1] == str(i), pg.query_selector('.modal') is None))
    ok(all(x == 'quiz heading' or x.startswith('question') for x in first) and set(first) > {'quiz heading'} and all(a and c for a, c in step), f'Q44 The focus stands on the new question, whatever its kind, and a second Enter does nothing {sorted(set(first))}')
    ok(not [x for x in out if x.startswith('behind')] and {'quiz #plClose', 'quiz #plNext'} <= set(out), f'Q45 Tab and Shift+Tab go round inside the quiz {sorted({x for x in out if x.startswith("behind")})[:4]}')
    pg.click('.plbox .pl-un'); pg.keyboard.press('Escape'); pg.wait_for_selector('.modal', timeout=3000); a = pg.evaluate(AT); ring = []
    for _ in range(7): pg.keyboard.press('Tab'); ring.append(pg.evaluate(AT))
    pg.focus('.modal button.primary'); pg.keyboard.press('Enter'); pg.wait_for_timeout(100); c = pg.evaluate(AT), pg.query_selector('.modal') is None, pg.query_selector('.plbox') is not None
    ok(a == 'window Keep going' and all(x.startswith('window') for x in ring) and not c[0].startswith('behind') and c[1:] == (True, True), f'Q46 Escape asks, "Keep going" has the focus and keeps the quiz, and the focus is in the quiz again {a} {sorted(set(ring))} {c}')
    leave(pg); ask(pg, "(q, k, u) => k + u"); n = start_quiz(pg, 7)
    for i in range(n): pg.evaluate('__ans(true)') if i < 5 else None; pg.click('#plNext')
    pg.wait_for_selector('#plFew'); pg.click('#plClose'); pg.wait_for_timeout(200); a = pg.query_selector('.modal') is not None, pg.query_selector('#plFew') is not None
    if a[0]: pg.click('.modal button:has-text("Leave the quiz")')
    pg.wait_for_selector('#plSkip'); start_quiz(pg, 7); pg.click('#plClose'); pg.wait_for_timeout(200); c = pg.query_selector('.modal') is None and pg.query_selector('.plbox') is None
    ok(a == (True, True) and c, f'Q47 "No result yet" with five answers in it asks before it goes, too; a quiz without an answer just closes {a} {c}')

    # Back and Forward while the questions are on their way, and a host that never answers: a quiz, or a message with a way on, within about twelve seconds (PLACE-LOAD-01)
    to_stage(pg, 'pl17@example.com', 9, 390); ask(pg); held = []; hold = lambda r: held.append(r); box = lambda: pg.inner_text('.plbox-body') if pg.query_selector('.plbox') else '(no box)'
    pg.route('**/content/stage28-unit05.json', lambda r: hold(r) if not held else r.continue_()); pg.click('[data-pl="28"]'); pg.wait_for_selector('.plbox'); pg.wait_for_timeout(400); pg.go_back(); pg.wait_for_timeout(500); away = pg.query_selector('.plbox') is None; pg.go_forward(); pg.wait_for_timeout(300); [r.continue_() for r in held]
    try: pg.wait_for_selector('#plNext', timeout=13000)
    except Exception: pass
    ok(away and pg.query_selector('#plNext') is not None, f'Q48 Back and Forward while it loads: the quiz begins ({box()[:60]!r})'); pg.unroute('**/content/stage28-unit05.json'); leave(pg); held.clear()
    pg.route('**/content/stage18-unit0*.json', hold); pg.click('[data-pl="18"]')
    try: pg.wait_for_selector('#plTry', timeout=14000)
    except Exception: pass
    t = box(); again = pg.query_selector('#plTry') is not None; pg.unroute('**/content/stage18-unit0*.json')
    if again: pg.click('#plTry'); pg.wait_for_selector('#plNext', timeout=15000)
    leave(pg); behind = pg.inner_text('.signup .err')
    ok('could not load' in t and again and behind == '', f'Q49 The host does not answer: the box says so and "Try again" brings the quiz; no old message stays on the page behind ({t[:80]!r}, {behind!r})')
    pg.route('**/media/practice/s28/*.mp3', lambda r: hold(r) if r.request.method == 'HEAD' else r.continue_()); pg.click('[data-pl="28"]')
    try: pg.wait_for_selector('#plNext', timeout=15000)
    except Exception: pass
    ok(pg.query_selector('#plNext') is not None and pg.inner_text('.plbox-n').endswith('/ 18'), f'Q50 The host of the recordings does not answer: the quiz begins without them ({box()[:60]!r})'); pg.unroute_all(behavior='ignoreErrors')

    # a child who taps faster than the guide speaks: the word is said before the quiz goes on, and the answer counts; only a word that never comes does not (PLACE-WORD-01)
    for st in (21, 22):
        to_stage(pg, f'pl18{st}@example.com', st % 10 + 1, 390); ask(pg, "(q, k, u) => u < 3 && q.tap && !/^hello/i.test(q.tap.say) && q.tap.part + u"); n = start_quiz(pg, st); slow()   # "Hello." is what the guide says first in every quiz
        pg.evaluate("(() => { window.__began = []; const p = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { const c = document.querySelector('.pl-q'); this.addEventListener('playing', () => __began.push([c && c.dataset.qid, this.src.split('/').pop()]), { once: true }); return p.apply(this, arguments); }; })()")
        words = pg.evaluate("Object.values(__Q).filter(q => (q.tap || {}).part === 'listen').map(q => q.id)"); asked = []
        for i in range(n): asked.append(pg.get_attribute('.pl-q', 'data-qid')); pg.evaluate('__ans(true)'); pg.click('#plNext'); pg.wait_for_function(f"!document.querySelector('.plbox-n') || document.querySelector('.plbox-n').textContent.trim().startsWith('{i + 2} ')", timeout=9000)
        pg.wait_for_selector('#plScore'); said = pg.evaluate("__began.filter(x => !/^(listen|read|look)-and-tap|hello/.test(x[1])).map(x => x[0])"); quick = [x for x in asked if x in words]
        ok(len(quick) == 3 and percent(pg) == 100 and note() == [] and all(x in said for x in quick), f'Q51 English {st % 10}, answer and "Next" at once on every card: each of the {len(quick)} words has been said and every answer counts ({percent(pg)}%, {note()})')
    pg.evaluate(NOVOICE); bad = re.compile(r'/s22/(?!listen-and-tap|hello)'); pg.route(bad, lambda r: r.abort()); pg.click('#plAgain'); pg.wait_for_selector('#plNext', timeout=30000)
    for i in range(n): x = pg.get_attribute('.pl-q', 'data-qid') in words; pg.evaluate('r => __ans(r)', not x); pg.click('#plNext'); pg.wait_for_function(f"!document.querySelector('.plbox-n') || document.querySelector('.plbox-n').textContent.trim().startsWith('{i + 2} ')", timeout=12000)
    pg.wait_for_selector('#plScore,#plFew'); pg.unroute(bad); ok(percent(pg) == 100 and note()[:1] == ['3 questions could not be shown or played. They do not count.'], f'Q52 The words never come: the same quick answers, wrong ones, do not count ({percent(pg)}%, {note()})')

    # easy questions alone do not open the next Stage, also with a few lucky ones beside them (PLACE-LEVEL-01)
    to_stage(pg, 'pl19@example.com', 5, 390); ask(pg); easy = set(pg.evaluate("(async () => { const idx = await (await fetch('content/stage14.json')).json(); return (await Promise.all(idx.units.filter(u => u.ready).map(async u => StudyCore.quizSlots(await (await fetch(`content/${u.id}.json`)).json(), false).E.map(q => q.id)))).flat(); })()"))
    n, luck, hard = start_quiz(pg, 14), 0, 0
    for i in range(n):
        x = pg.get_attribute('.pl-q', 'data-qid') in easy; hard += not x; lucky = not x and luck < 3; luck += lucky; pg.evaluate('r => __ans(r)', x or lucky); pg.click('#plNext')
    pg.wait_for_selector('#plScore'); t = pg.inner_text('#plAdvice'); pct = percent(pg); low = 'primary' in pg.get_attribute('#plRedo', 'class'); pg.click('#plMore'); s = pg.inner_text('.signup')
    ok(pct >= 50 and hard >= n / 2 and 'Stage 4 again first' in t and 'mostly easy questions' in t and 'below 50%' not in t and low and 'mostly easy questions' in s and pg.query_selector('#plSum .low') is not None, f'Q53 All easy questions right and 3 of the {hard} others: {pct}%, and still Stage 4 first, on the result and on the list ({t[:120]!r})')

    # the panel of a recording says Pause, and a pause it is: the same recording goes on from there; on another question it begins again (LISTEN-PAUSE-01)
    to_stage(pg, 'pl20@example.com', 9, 390); ask(pg, "(q, k, u) => u < 2 && q.listen && 'unit' + u"); start_quiz(pg, 28); clock = lambda: (lambda t: int(t.split(':')[0]) * 60 + int(t.split(':')[1]) if t else -1)(pg.inner_text('.plbox .lstn-time').split(' / ')[0].strip())
    press = lambda: pg.click('.plbox .lstn-play'); reach = lambda s: pg.wait_for_function("s => { const t = document.querySelector('.plbox .lstn-time').textContent.split(' / ')[0].split(':'); return t.length > 1 && +t[1] >= s; }", arg=s, timeout=30000)
    press(); reach(4); press(); pg.wait_for_timeout(700); quiet = pg.evaluate('Primary.current()') is None and 'Listen' in pg.inner_text('.plbox .lstn-play'); press(); pg.wait_for_function("document.querySelector('.plbox .lstn-time').textContent", timeout=9000); on = clock()
    pg.click('#plNext'); press(); pg.wait_for_function("document.querySelector('.plbox .lstn-time').textContent", timeout=9000); other = clock(); pg.click('#plBack'); press(); pg.wait_for_function("document.querySelector('.plbox .lstn-time').textContent", timeout=9000); again = clock()
    ok(quiet and on >= 4 and other <= 1 and again <= 1, f'Q55 Pause at 4 s and "Listen": it goes on at {on} s; the next question at {other} s, and back at the first one at {again} s')
    reach(4); press(); pg.evaluate("() => [true, false].forEach(h => { Object.defineProperty(document, 'hidden', { configurable: true, get: () => h }); document.dispatchEvent(new Event('visibilitychange')); })"); press(); pg.wait_for_function("document.querySelector('.plbox .lstn-time').textContent", timeout=9000); on = clock()
    ok(on >= 4, f'Q58 Paused at 4 s, then the screen goes off and on: "Listen" goes on at {on} s (LISTEN-PAUSE-02)')

    # the quiz left by a link, not by its X: the guide of the next page has the voice of its own course again (PLACE-VOICE-01)
    to_stage(pg, 'pl23@example.com', 6, 390); ask(pg); start_quiz(pg, 5); pg.evaluate("location.hash = '#help'"); pg.wait_for_timeout(700); pg.evaluate("Core.switchStage(22)"); pg.wait_for_timeout(500)
    pg.evaluate("(() => { window.__src = ''; const p = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { __src = this.src; return p.apply(this, arguments); }; CamTap.say('Listen, and say it.'); })()"); pg.wait_for_timeout(300); said = pg.evaluate('__src')
    ok('/practice/s22/' in said, f'Q59 A quiz of Science 5 left by a link: the guide of English 2 speaks afterwards ({said[-32:]!r})')

    # a slow line: every answer begins at once and its data take long. Each piece starts the twelve seconds again; a line that stops in the middle still ends in the message (PLACE-LOAD-02)
    to_stage(pg, 'pl24@example.com', 9, 390); ask(pg); pg.evaluate("""() => { const f = window.fetch; window.__cut = false; window.fetch = async (u, o) => { const r = await f(u, o); if (!/stage28-unit/.test(u)) return r; const b = new Uint8Array(await r.arrayBuffer()); let i = 0;
      return new Response(new ReadableStream({ async pull(c) { await new Promise((go, no) => { o.signal.addEventListener('abort', () => no(o.signal.reason)); if (!i || !__cut) setTimeout(go, i ? 4000 : 0); }); c.enqueue(b.slice(i, i += Math.ceil(b.length / 5))); if (i >= b.length) c.close(); } })); }; }"""); end = []
    for cut in (False, True):
        pg.evaluate('c => { __cut = c; }', cut); pg.click('[data-pl="28"]')
        try: pg.wait_for_selector('#plNext,#plTry', timeout=25000)
        except Exception: pass
        end.append('the quiz' if pg.query_selector('#plNext') else box()[:80]); leave(pg)
    ok(end[0] == 'the quiz' and 'could not load' in end[1],f'Q60 The questions come in five pieces, four seconds apart: the quiz begins; they stop after the first piece: the box says so {end}')

    # a browser that keeps nothing (its store is full or shut): the quiz taken again still asks others, as long as the page is open (PLACE-OLD-01)
    to_stage(pg, 'pl21@example.com', 9, 390); ask(pg); pg.evaluate("(() => { const p = Storage.prototype.setItem; Storage.prototype.setItem = function (k, v) { if (k === 'camday.quizold') throw new DOMException('full', 'QuotaExceededError'); return p.call(this, k, v); }; localStorage.removeItem('camday.quizold'); })()"); met = []
    for t in range(3):
        n = start_quiz(pg, 28) if not t else (pg.click('#plAgain'), pg.wait_for_selector('#plNext', timeout=30000), n)[2]
        for i in range(n): met.append(pg.get_attribute('.pl-q', 'data-qid')); pg.evaluate('__ans(true)'); pg.click('#plNext')
        pg.wait_for_selector('#plScore')
    ok(pg.evaluate("localStorage.getItem('camday.quizold')") is None and len(set(met)) == len(met) == 81, f'Q56 Nothing can be kept on the device: three quizzes, {len(set(met))} different questions of {len(met)}')

    # what stands round a question is in the language of the page, also the keys of a phone and what a screen reader says; questions, answers and units stay English (PLACE-LANG-01)
    ROUND = r'''() => { const own = e => { const x = e.closest('[data-tr], .qp, .opt, .opts, [data-notr]'); return x && !x.matches('[data-tr]') || e.closest('[aria-hidden="true"]'); }, out = new Set(), R = document.querySelector('.modal-bg') || document.querySelector('.plbox'), w = document.createTreeWalker(R, NodeFilter.SHOW_TEXT);
      while (w.nextNode()) { const p = w.currentNode.parentElement, t = w.currentNode.nodeValue.trim().replace(/\s+/g, ' '); if (/[A-Za-z]{2}/.test(t) && !p.closest('script, style, svg, textarea, input, code, .katex') && !own(p)) out.add(t); }
      R.querySelectorAll('[placeholder], [aria-label], [title]').forEach(e => ['placeholder', 'aria-label', 'title'].forEach(a => { const t = e.getAttribute(a); if (t && /[A-Za-z]{2}/.test(t) && !own(e)) out.add(t); })); return [...out]; }'''
    SORT = "q => q.type + (q.type === 'graph' ? GradeCore.between(q).some(Boolean) : q.type === 'num' ? q.unit === '×' : q.type === 'grid' ? GradeCore.isTick(q) : '')"; words = {}
    for lang in ('en', 'vi', 'ar', 'hi', 'zh'):
        pg = b.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True, reduced_motion='reduce').new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); pg.add_init_script(f"try {{ localStorage.setItem('camday.lang', '{lang}') }} catch (e) {{ }}"); W = words[lang] = set()
        def see(): pg.wait_for_timeout(120); W.update(pg.evaluate(ROUND))
        for k in (7, 17, 28):
            to_stage(pg, f'pl22{lang}{k}@example.com', k % 10 + 1, 390); ask(pg, SORT if k < 20 else "q => q.listen && q.type"); n = start_quiz(pg, k)
            for i in range(n):
                see(); dot = pg.query_selector('.pl-q .hitc'); box = pg.query_selector('.pl-q .mqf')
                if dot: dot.dispatch_event('click')
                if box: box.click(); pg.keyboard.type('3x+')
                if k == 28: pg.click('.plbox .lstn-play'); pg.wait_for_function("document.querySelector('.plbox .lstn.on:not(.wait)')", timeout=15000)
                see(); pg.click('#plNext')
                if pg.query_selector('#plHalf'): see(); pg.click('#plNext')
            pg.wait_for_selector('#plFew'); see()
        pg.context.close()
    TERMS = r'(Unit \d+:|Answer: .*|Labels|× \(no unit\)|space|minus|times|divide|fraction( bar)?|squared|power|square root|times ten to the power)$'   # subject words stay English in every language (owner, 30 Dec 2026)
    left = {l: sorted(x for x in words['en'] & words[l] if not re.match(TERMS, x)) for l in words if l != 'en'}
    ok(len(words['en']) > 60 and not any(left.values()), f"Q57 {len(words['en'])} texts round the questions on a phone: but for the terms on the maths keys none stays English in Vietnamese, Arabic, Hindi or Chinese {left}")
    ok(not errs, 'Q34 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
