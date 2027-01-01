"""Stages 7-9, what stands beside the film and the practice room (1 Jan 2027): grammar, speaking, worksheet, notes and book, the question in a film, question bank, topics, drill, unit experiment, word games.
On a phone and a laptop: one yellow thing a screen and it is the next step, that step and the first question of the bank stand on the first screen, every tool of before is there, and the eye and the finger of tests/e2e_look.py find no fault.
Then what the new arrangement could break: the level tabs beside the other filters, ticked questions, the list of units, the end of a talk, right and wrong in a film, Next in a drill, the second visit to an experiment; Stages 1-6 keep their pages.
Usage: BASE=http://localhost:8765/ python3 tests/e2e_parts79.py"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TESTS = HERE if os.path.exists(os.path.join(HERE, '_nostory.py')) else os.path.join(HERE, '..', 'tests'); sys.path[:0] = [TESTS]
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
LOOK = re.search(r'LOOK = r"""(.*?)"""', open(os.path.join(TESTS, 'e2e_look.py'), encoding='utf-8').read(), re.S).group(1)
YELLOW = """() => [...(document.querySelector('.rdover, .modal-bg') || document.querySelector('#main')).querySelectorAll('*')].filter(e => e.checkVisibility() && !e.closest('svg, .a4, .xp-bench, #stageSwitch, [aria-hidden=true]') && (e.closest('#gResult') || !e.closest('.garena')) && getComputedStyle(e).backgroundColor === 'rgb(255, 229, 85)').map(e => e.id || e.innerText.trim())"""
SIZES = {'phone': (390, 844), 'laptop': (1440, 900)}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    for size, (w, h) in SIZES.items():
        phone = w < 700; ctx = b.new_context(viewport={'width': w, 'height': h}, is_mobile=phone, has_touch=phone, reduced_motion='reduce'); pg = fakevideo(nostory(ctx.new_page())); pg.set_default_timeout(8000); pg.on('pageerror', lambda e: errs.append(str(e)[:160])); E, W = pg.evaluate, pg.wait_for_timeout
        def go(r, sel, ms=450):
            E(f"location.hash = '{'u-1' if E('location.hash') != '#u-1' else 'news'}'"); W(250); E(f"location.hash = '{r}'"); pg.wait_for_selector(sel); W(ms); E("document.querySelectorAll('.toast, .xptoast, .lvtoast, .confetti').forEach(e => e.remove())")
        def course(g): E("location.hash = 'news'"); W(200); E(f"(async () => {{ await Core.switchStage({g}); await Core.switchUnit(1); }})()"); pg.wait_for_function(f"Core.STAGE === {g} && Core.UNO === 1"); W(300)
        def yellow(name, want): pg.mouse.move(1, 1); W(200); got = E(YELLOW); ok(got == [want], f'Y {size} {name}: one yellow thing, {want} {got}')
        def seen(name, sel): r = E("s => { const r = document.querySelector(s).getBoundingClientRect(); return [Math.round(r.top + scrollY), Math.round(r.bottom + scrollY)]; }", sel); ok(r[1] <= h, f'F {size} {name}: {sel} ends at {r[1]} of {h} px'); return r
        def has(name, *sels): gone = [s for s in sels if not pg.locator(s).count()]; ok(not gone, f'H {size} {name}: {len(sels)} tools and links are there {gone}')
        def look(name, root=''): bad = [x for x in E(LOOK, [phone, True, root]) if '#bell' not in x]; ok(not bad, f'L {size} {name}: {bad[:5]}')
        def stop(sid, i): E("([sid, i]) => { location.hash = 'news'; const st = Core.cur(), s = Core.sec(sid), v = Core.vstate(st, sid); v.completed = false; v.stops = {}; s.stops.forEach((x, k) => { if (k < i) v.stops[x.id] = { done: true, ok: true, tries: 1 }; }); v.pos = s.lv.times[s.stops[i].id]; Core.persist(); }", [sid, i]); W(250); E(f"location.hash = 'v-{sid.replace('.', '-')}'"); pg.wait_for_selector('.qlayer .stop .qp'); W(600)
        pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
        E("(async () => { await Backend.signUp({ email: 'parts@example.com', password: 'password123', name: 'Sam', birthYear: new Date().getFullYear() - 13, grade: 'Year 7', country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); })()"); W(1300); E("document.querySelectorAll('.demobar').forEach(e => e.remove())")
        # ---- English: grammar, speaking
        course(27); go('gr-1-1', '#practiceGrammar'); yellow('grammar', 'practiceGrammar'); seen('grammar', '#practiceGrammar'); look('grammar')
        ok(E("[...document.querySelectorAll('.grvid .cap')].every(e => e.textContent || !e.checkVisibility())"), f'A {size}: no empty box under the grammar film')
        go('sp-1-1', '#spChat .spb.a:not(.wait)'); mic = pg.locator('#spMic').count(); yellow('speaking', 'spMic' if mic else 'spSend'); seen('speaking', '#spInput'); has('speaking', '#spTurn', '.spw >> nth=7', '#spInput', '#spSend', '#spStatus', '.sphear', 'h1'); look('speaking')
        word = pg.inner_text('.spw >> nth=0').strip()
        for k in range(6): pg.fill('#spInput', f'I think the word {word} is good for this story'); pg.click('#spSend'); W(350)
        pg.wait_for_selector('#spSummary'); W(200); r = E("(() => { const r = document.querySelector('#spAgain').getBoundingClientRect(); return [r.bottom <= innerHeight, document.querySelector('#spSummary').contains(document.activeElement)]; })()"); ok(r == [True, True], f'A {size}: after the last turn the result and its buttons are on the screen and the keyboard goes on there {r}'); yellow('end of a talk', 'spAgain')
        # ---- worksheet, notes, book (Mathematics has all three)
        course(17); E("(() => { const st = Core.cur(), s = Core.sec('1.1'), v = Core.vstate(st, '1.1'); v.completed = true; s.stops.forEach(x => { v.stops[x.id] = { done: true, ok: true, tries: 1 }; }); Core.persist(); })()")
        go('ws-1-1', '#wsPages'); yellow('worksheet', 'printWs'); seen('worksheet', '#printWs'); has('worksheet', '#wsLv-all', '#wsLv-E', '#wsLv-M', '#wsLv-H', '#wsLv-C', '#showAns', '#showMs'); look('worksheet')
        pg.click('#wsLv-M'); pg.wait_for_selector('#wsLv-M.on'); ok(pg.get_attribute('#wsLv-M', 'aria-selected') == 'true' and E("getComputedStyle(document.querySelector('#wsLv-M')).borderTopColor !== getComputedStyle(document.querySelector('#wsLv-E')).borderTopColor"), f'A {size}: the worksheet of one level: its tab is the open one')
        pg.click('#showAns'); yellow('window "Get the answers?"', 'I have finished – show the answers'); pg.keyboard.press('Escape')
        go('v-1-1', '#sciRead', 900); n = E("[...document.querySelectorAll('#sciRead .lblock')].findIndex(x => x.querySelector('.ltry'))"); [pg.click('#nextPart') for _ in range(n)]; W(200); got = [x for x in E(YELLOW)]; ok(len(got) == 1 and 'Practise' in got[0], f'Y {size} reading with a question: the way to the practice stays the one yellow thing {got}')
        E("document.querySelector('#readNotes') ? document.querySelector('#readNotes').click() : (location.hash = 'ex-1-1')"); W(600)
        if not pg.locator('#reader').count(): pg.click('#reviewNotes')
        pg.wait_for_selector('#readerClose'); W(400); ok(E(YELLOW) == [], f'Y {size} notes: nothing yellow but the words marked in the text'); has('notes', '#readerSec', '#readerSmall', '#readerBig', '#readerFull', '#readerPdf', '#readerClose'); bad = E(LOOK, [phone, False, '#reader .rdbar']); ok(not bad, f'L {size} notes: a finger reaches every tool {bad[:4]}'); r = E("document.querySelector('#reader .rdbar').offsetHeight"); ok(r <= (112 if phone else 64), f'F {size} notes: the head is {r} px high'); pg.keyboard.press('Escape'); W(200)
        ok(not pg.locator('#reader').count(), f'A {size}: Escape closes the notes')
        if pg.locator('#reviewPdf').count(): pg.click('#reviewPdf')
        else: E("document.querySelector('#sciRead .fold').open = true"); pg.wait_for_selector('#docPdf'); pg.click('#docFull')
        pg.wait_for_selector('#bookClose'); W(500); has('book', '#bookPrev', '#bookNext', '#bookPage', '#bookLesson', '#bookWhere', '#bookSmall', '#bookBig', '#bookFull', '#bookClose'); bad = E(LOOK, [phone, False, '#book .rdbar']); ok(not bad, f'L {size} book: a finger reaches every tool {bad[:4]}'); r = E("document.querySelector('#book .rdbar').offsetHeight"); ok(r <= (124 if phone else 68), f'F {size} book: the head is {r} px high')
        for _ in range(9): pg.click('#bookNext')
        ok(pg.is_visible('#bookWhere'), f'A {size}: outside the lesson the book says so'); pg.keyboard.press('Escape'); W(200)
        if pg.locator('.froom').count(): E("location.hash = 'u-1'"); W(300); pg.locator('#leaveAnyway').count() and pg.click('#leaveAnyway')
        # ---- the question that stops a film
        course(7); stop('1.2', 1); q = E("(() => { const o = Core.sec('1.2').stops[1].q.options; return [o.findIndex(x => !x.ok), o.findIndex(x => x.ok)]; })()"); check = '.qlayer .qacts .btn.primary'
        yellow('film question', 'Check answer'); E('scrollTo(0, 0)'); seen('film question', check); has('film question', '.stopbar .readme', '.stopbar .btn >> nth=2', '.qlayer .hintbtn'); r = E("(() => { const a = document.querySelector('.stopbar').getBoundingClientRect(), q = document.querySelector('.qlayer .qp').getBoundingClientRect(); return [Math.round(a.height), Math.round(q.top - document.querySelector('.player').getBoundingClientRect().top)]; })()"); ok(r[1] <= 90, f'F {size} film question: it starts {r[1]} px below the edge of the film'); look('film question', '.qlayer')
        pg.click('.qlayer .hintbtn'); pg.click(f'.qlayer .opt[data-oi="{q[0]}"]'); pg.click(check); pg.wait_for_selector('.qlayer .fb.bad'); yellow('film question, wrong', 'Check again'); pg.click(f'.qlayer .opt[data-oi="{q[1]}"]'); pg.click(check); pg.wait_for_selector('#continueVideo'); W(200)
        yellow('film question, right', 'continueVideo'); r = E("s => [getComputedStyle(document.querySelector(s)).backgroundColor, getComputedStyle(document.querySelector('.qlayer .fb')).backgroundColor]", f'.qlayer .opt[data-oi="{q[1]}"]'); ok(r == ['rgb(232, 249, 232)', 'rgba(0, 0, 0, 0)'], f'A {size}: the right answer is green, what is said about it stands without a box {r}')
        pg.click('#continueVideo'); W(300); ok(pg.locator('.qlayer .stop').count() == 0, f'A {size}: "Keep watching" gives the film back')
        # ---- a card in a film (no points): the way past it is white while there is something to answer
        course(17); E("(() => { const v = Core.vstate(Core.cur(), '1.5'); Core.sec('1.5').stops.forEach(x => { v.stops[x.id] = { done: true, ok: true, tries: 1 }; }); Core.persist(); })()"); go('vw-1-5', '.player video'); pg.wait_for_function("document.querySelector('.player video').readyState >= 1")
        E("document.querySelector('.player video').currentTime = Core.sec('1.5').cards[0].t"); pg.wait_for_selector('.qlayer .excard'); W(300); yellow('card in a film', 'Check answer'); look('card in a film', '.qlayer')
        for k, i in enumerate(E("Core.sec('1.5').cards[0].qs.map(q => q.options.findIndex(o => o.ok))")): k and pg.click('.exstep .controw .btn'); pg.click(f'.exstep .opt[data-oi="{i}"]'); pg.click('.exstep .qacts .btn.primary'); W(200)
        yellow('card in a film, answered', 'cardGo'); course(7)
        # ---- bank
        go('bank', '#bankTable .lbrow[data-q]'); yellow('bank', 'bankPractise'); r = E("Math.round(document.querySelector('#bankTable .lbrow[data-q]').getBoundingClientRect().bottom + scrollY)"); ok(r < h, f'F {size} bank: the first question ends at {r} of {h} px'); units = E("Core.INDEX.units.filter(u => u.ready).length")
        ok(pg.locator('#bankUnits .bunit').count() == units and pg.locator('.qbtabs[data-k=tier] .chip').count() == 5 and pg.locator('.qbtabs[data-k=sec] .chip').count() == E('Core.C.sections.length') + 1, f'H {size} bank: {units} units, 4 levels and all topics can be chosen'); has('bank', '#bankSearch', '#bf-type', '#bf-status', '#bf-obj', '#bankSort', '#bankAll', '#qkTodo', '#qkWrong', '#qkMark', 'a[href="#topic"]', '.qbacts .chip >> nth=7'); look('bank')
        n0 = int(pg.inner_text('#bankCount').split()[0]); pg.click('.qbtabs[data-k=tier] .chip[data-v=H]'); pg.click('#qkTodo'); W(150); n1 = int(pg.inner_text('#bankCount').split()[0]); r = E("[...document.querySelectorAll('.qbtabs[data-k=tier] .chip.on')].map(e => [e.dataset.v, +e.querySelector('small').textContent])"); ok(0 < n1 < n0 and r == [['H', n1]], f'A {size}: level and "Not done yet" together: {n0} -> {n1}, the tab of the level stays open and counts {r}')
        [pg.locator('#bankTable .lbrow[data-q] input').nth(k).check() for k in (0, 1)]; yellow('bank with ticked questions', 'bankPick'); ok(pg.is_visible('#bankPractise'), f'H {size} bank with ticked questions: "Practise 15" is still there'); pg.click('.qbfold'); W(150); ok(pg.is_visible('#bf-type') and pg.is_visible('#bankSort') and pg.is_visible('#bankSearch'), f'A {size}: "Filters" opens the other filters'); look('bank with open filters')
        pg.click('#bankUnits summary'); W(150); r = E("(() => { const r = document.querySelector('#bankUnits .bankunits').getBoundingClientRect(); return [r.left >= 0, r.right <= innerWidth, r.height > 150]; })()"); ok(all(r), f'A {size}: the list of units opens inside the screen {r}'); pg.click('#bankUnits .bunit[data-unit="2"]'); pg.wait_for_function('Core.UNO === 2'); W(500); ok(pg.inner_text('#bankUnits summary').startswith('Unit 2'), f'A {size}: another unit opens from the list'); course(7)
        go('topic', '.topic'); got = E(YELLOW); ok(len(got) == 1, f'Y {size} topics: one yellow button {got}'); look('topics')
        # ---- drill
        E("location.hash = 'bank'"); pg.wait_for_selector('#bankClear'); pg.click('#bankClear'); pg.click('#bankPractise'); pg.wait_for_selector('.qcard:not([hidden]) .qacts .btn.primary'); W(300); yellow('drill', 'Check answer'); look('drill')
        q = E("(() => { const c = document.querySelector('.qcard:not([hidden])'), q = Core.C.sections.flatMap(s => s.req.concat(s.prac, s.adv, s.more || [], s.ext || [])).find(q => q.type === 'mcq' && c.innerText.includes(q.prompt)); return q ? q.options.findIndex(x => x.ok) : -1; })()")
        if q >= 0: pg.click(f'.qcard:not([hidden]) .opt[data-oi="{q}"]'); pg.click('.qcard:not([hidden]) .qacts .btn.primary'); W(300); yellow('drill, answered', 'nextPart')
        else: ok(False, f'{size} drill: the first question is no longer a multiple choice')
        # ---- experiment, games
        E("(() => { delete Core.cur().exp; Core.persist(); })()"); go('xp', '.xp-intro .btn.primary'); got = E(YELLOW); ok([x.split(' →')[0] for x in got] == ['Start the experiment'], f'Y {size} experiment: {got}'); seen('experiment', '.xp-vidbox .btn.primary'); look('experiment'); pg.click('.xp-vidbox .btn.primary'); pg.wait_for_selector('.xp-missions .cur'); ok(E(YELLOW) == [], f'Y {size} bench: nothing yellow beside the bench'); tools = ".xp-head .btn:visible"; n = pg.locator(tools).count()
        go('xp', '.xp-missions .cur'); ok(n >= 3 and pg.locator(tools).count() == n, f'A {size}: the bench has its {n} tools, on the second visit too ({pg.locator(tools).count()})')
        go('games', '#gamesHub .gg'); ok(E(YELLOW) == [], f'Y {size} word games: the games are the colours of the page'); has('word games', '#gLevel', '#gStage5', '#gSubj-all', '.gg >> nth=4'); look('word games'); go('game-balloon', '#gPrompt > *'); has('a game', '#gMusic', '#gVoice', '#gStop', '.crumb2 a'); pg.click('#gStop'); pg.wait_for_selector('#gResult'); yellow('end of a game', 'gAgain')
        # ---- Stages 1-6 as before
        course(4); stop('1.1', 0); old = pg.locator('.qlayer .stop.calm').count(); go('bank', '#bankTable .lbrow[data-q]'); ok(old == 0 and pg.locator('#bankTabs .qbtabs').count() == 2 and pg.locator('#bankTable .lbrow.h').count() == 1 and not pg.locator('.xtabs, .qblist').count() and pg.locator('nav#bankUnits').count() == 1, f'O {size}: Stage 4 keeps its film question and its bank')
        ctx.close()
    ok(not errs, f'E no page error {errs[:3]}'); b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(f'{len(LOG) - len(bad)} passed, {len(bad)} failed'); sys.exit(bool(bad))
