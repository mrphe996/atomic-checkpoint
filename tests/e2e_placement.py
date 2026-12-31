"""Sign-up placement quiz: after choosing Stage 2–9 the learner may take a short quiz on the previous stage, see a chart per unit,
go back a stage (after confirming) or carry on; the first home page congratulates them on reaching the stage's islands.
What it may ask and how it counts: PLACE-ASK-01, PLACE-MARK-01 (the rules themselves: tests/placement.test.mjs)."""
import json, os, re, sys
from playwright.sync_api import sync_playwright
from family_help import account, permissions, LOAD, start_quiz, run_quiz, percent
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def to_stage(pg, email, stage, w=1200):
    pg.set_viewport_size({'width': w, 'height': 844 if w == 390 else 900})
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel'); pg.evaluate("location.hash='signup'"); pg.wait_for_selector('#whoParent')
    account(pg, 'Linh Pham', email); pg.wait_for_selector('#suYear')
    pg.select_option('#suYear', index=3); pg.select_option('#suGrade', index=3); pg.fill('#suSchool', 'Test School'); pg.click('#suNext2'); pg.wait_for_selector('.su-stage')
    pg.click(f'.su-stage[data-stage="{stage}"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip,#suTerms')
def word(pg):   # a listening card of English 1 and 2 is answered when its word has begun to sound: before that it asks nothing yet
    if pg.evaluate("__Q[document.querySelector('.pl-q').dataset.qid].tap.part") != 'listen': return
    pg.evaluate("(() => { window.__w = 0; const P = HTMLMediaElement.prototype, p = window.__play = window.__play || P.play; P.play = function () { if (!/listen-and-tap|hello/.test(this.src)) this.addEventListener('playing', () => { __w = 1; }, { once: true }); return p.apply(this, arguments); }; })()"); pg.wait_for_function('window.__w', timeout=15000); pg.wait_for_timeout(60)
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

    # a unit that could not be checked is never called secure (Codex, 31 Dec 2026)
    to_stage(pg, 'pl8@example.com', 9, 1024); GONE = "(document.querySelector('.pl-q').insertAdjacentHTML('beforeend', '<span class=\"vfig\" data-f=\"x\"></span>'), document.querySelector('#plNext').click())"   # a picture that has not come when the learner goes on
    n = start_quiz(pg, 28); say = []
    for lost in ([0, 1], [0, 1, 2], []):   # three questions a unit: one left, none left, all there
        for i in range(n):
            pg.evaluate('__ans(true)'); pg.evaluate(GONE) if i in lost else pg.click('#plNext')
        pg.wait_for_selector('#plScore'); say.append((pg.inner_text('#plAdvice'), pg.inner_text('.plbox-body'))); pg.click('#plAgain'); pg.wait_for_selector('#plNext', timeout=30000)
    ok(all('that was checked is secure' in a and 'Every Stage' not in a and 'Not checked this time: Unit 1.' in t for a, t in say[:2]), f'Q24 Two or all questions of Unit 1 lost, the rest right: no word that every unit is secure ({say[0][0]})')
    ok('Every Stage 8 unit is secure' in say[2][0] and 'Not checked' not in say[2][1], f'Q25 Every question shown and right: every unit is secure ({say[2][0]})'); 
    pg.click('#plClose'); pg.wait_for_timeout(300); pg.click('.modal button.primary') if pg.query_selector('.modal') else None
    pg.wait_for_selector('#plSkip'); n = start_quiz(pg, 18); was = ''
    for i in range(n): u = pg.inner_text('.pl-un'); pg.evaluate('__ans(true)'); pg.evaluate(GONE) if u != was else pg.click('#plNext'); was = u   # the first question of every unit
    pg.wait_for_selector('#plScore,#plFew'); t = pg.inner_text('.plbox-body')
    ok(pg.query_selector('#plFew') is not None and pg.query_selector('#plAdvice') is None and 'Only 4 of 16 units could be checked' in t and pg.query_selector('#plAgain') is not None, f'Q26 One question lost in every unit of Maths 8, the others right ({n - 16} of {n}): four units are judged, so there is no result and no advice')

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
    unit = pg.evaluate("(() => { const q = Object.values(__Q).find(q => q.type === 'num' && (q.units || []).length > 1 && !q.units.includes('')), d = StudyCore.quizDraw; StudyCore.quizDraw = async (...a) => { const R = await d(...a); R[0].q = q; return R; }; return q.unit; })()")
    n = start_quiz(pg, 7); here = lambda: pg.inner_text('.pl-qn'); half = lambda: pg.inner_text('#plHalf') if pg.query_selector('#plHalf') else ''
    pg.fill('.pl-q input', '12'); pg.click('#plNext'); a = here(), half(); pg.select_option('.pl-q select', unit); pg.click('#plNext'); c = here(); pg.click('#plBack'); kept = pg.input_value('.pl-q input'), pg.input_value('.pl-q select'); pg.click('#plNext'); d = here()
    ok('Question 1 of' in a[0] and 'choose a unit' in a[1] and 'leave' in a[1] and 'Question 2 of' in c and kept == ('12', unit) and 'Question 2 of' in d, f'Q35 A number without its unit: the page names what is missing and stays; with the unit it goes on, and coming back both are there {a} {kept}')
    pg.click('#plBack'); pg.select_option('.pl-q select', ''); pg.click('#plNext'); a = here(), half(); pg.click('#plNext'); c = here(); pg.click('#plBack'); pg.fill('.pl-q input', ''); pg.click('#plNext'); e = here()
    ok('Question 1 of' in a[0] and a[1] and 'Question 2 of' in c and 'Question 2 of' in e, 'Q36 Tapped again, it stays open and the quiz goes on; an empty question asks nothing')
    pg.click('#plBack'); pg.select_option('.pl-q select', unit); pg.click('#plNext'); a = half(); pg.click('#plNext'); [(pg.evaluate('__ans(true)'), pg.click('#plNext')) for _ in range(n - 1)]; pg.wait_for_selector('#plScore')
    ok('number' in a and note() == ['1 question was left open. It counts as not known yet.'], f'Q37 Only the unit chosen: the number is asked for, and left open it is a question left open {note()}')
    ok(not errs, 'Q34 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
