"""Unit 3, the free unit, in all 27 courses (the home page shows it, 28 Dec 2026).
  - a visitor: lesson 3.1 opens without a lock and has its film; the film stops at its questions and plays to its end; Practice is open from the start and marks an answer; lesson 3.2 shows the lock and the way to an account
  - a free account of each stage: its page leads to Unit 3 of all three subjects; every lesson opens, Practice waits for the film, one Core question is answered right and one wrong; Unit 4 shows the plan message
  - Stages 1–2: every answer of the tap room is on the screen of a tablet held upright
  - the question cards on a phone: a box shows the whole answer, a unit menu has units, a label stands inside its picture, ticks are enough where the question asks for ticks, a wrong choice is told what to do, the word counter says the number of the task
  - the unit page: each film has the length of the player; no 0/0, no test that is "ready" and no concept map with one box
  - a visitor who presses Listen at a licensed recording reads why nothing is heard and how to get an account
  - no page errors, no missing files (films and the licensed recordings are not in this copy; a stand-in film plays)
Start the preview first: node tools/write-config.mjs && node tools/dev-server.mjs &   then: python3 tests/e2e_unit3.py [course ...]"""
import json, os, sys
from playwright.sync_api import sync_playwright
from family_help import account, child_yes, permissions
from _nostory import fakevideo, nostory
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
def unit(g): return json.load(open(f'{ROOT}/web/content/stage{g}-unit03.json'))['sections']
plain = lambda words: next(a for a in words if not (a[0] == '/' and a.rfind('/') > 0))   # an accepted answer that is not a pattern

def right(box, q):
    """the right answer, given with the controls of the question card, then Check"""
    t, opt = q['type'], lambda i: box.locator(f'.opt[data-oi="{i}"]').first.click()
    if t in ('mcq', 'multi'): [opt(i) for i, o in enumerate(q['options']) if o['ok']]
    elif t == 'num':
        box.locator('.numin').fill(str(q['answer']))
        if box.locator('.numrow select').count(): box.locator('.numrow select').select_option(q['unit'])
    elif t == 'short': box.locator('.shortin').fill(plain(q['accept']))
    elif t == 'explain': box.locator('textarea').fill(q['model'])
    elif t == 'cloze': [box.locator('.gap').nth(i).fill(plain(b)) for i, b in enumerate(q['blanks'])]
    elif t == 'match': [box.locator('.mrow select').nth(i).select_option(p['r']) for i, p in enumerate(q['pairs'])]
    elif t == 'label': [box.locator('.selgrid select').nth(i).select_option(x) for i, x in enumerate(q['spots'].values())]
    elif t == 'grid':
        for r, row in enumerate(q['rows']):
            tr = box.locator('table.grid tr').nth(r + 1)
            if tr.locator('select').count(): tr.locator('select').select_option(row['a'][0])
            else: [tr.locator('.cell').nth(c).click(click_count=1 if a == '✓' else 2) for c, a in enumerate(row['a'])]
    elif t == 'order':
        for i, x in enumerate(q['items']):
            for k in range([li.inner_text() for li in box.locator('.order li > span:first-child').all()].index(x), i, -1): box.locator('.order li').nth(k).locator('.mv').first.click()
    else: raise ValueError(f"{q['id']}: no way to answer {t}")
    box.locator('.qacts .btn.primary').click()
    if box.locator('.whybox:not([hidden])').count():   # the reason step of a typed explanation
        F = q['follow']; good = [o['t'] for l in [F.get('first') or {}] + F['lines'] for o in l.get('options', []) if o.get('ok')]
        for g in box.locator('.whybox [role=group]').all(): next(b for b in g.locator('.opt').all() if b.locator('.ot').inner_text() in good).click()
        box.locator('.qacts .btn.primary').click()

def film(pg, s):
    """the film as the app asks: it stops at each question, goes on after the answer, and the lesson is finished at its end"""
    qs = {x['id']: x['q'] for x in s['stops']}; end = (s['lv'].get('cover') or {}).get('to', s['lv']['dur']); pg.wait_for_function("document.querySelector('.player video').readyState >= 1", timeout=20000)
    for _ in range(len(qs) + 3):
        pg.evaluate("t => { const v = document.querySelector('.player video'); v.muted = true; if (document.querySelector('.qlayer').hidden) { v.currentTime = t; v.play().catch(() => { }); } }", end - .5)   # past the next question: the player goes back to it
        pg.wait_for_selector('.qlayer .stop, .stoppanel .done', timeout=9000)
        if pg.query_selector('.stoppanel .done'): break
        if pg.query_selector('#cardGo'): pg.click('#cardGo'); continue
        if pg.query_selector('#lookGo'): pg.click('#lookGo')
        right(pg.locator('.qlayer .stop'), qs[pg.evaluate("id => Core.stopsLeft(Core.cur(), Core.sec(id))[0].id", s['id'])]); pg.click('#continueVideo')
    pg.click('#autoPractice button'); pg.click('.stoppanel .done .btn.gold')   # Stay here, then Practice: its countdown must not open Practice in the next course

rec = lambda pg, q: pg.evaluate("id => { const r = Core.cur().items[id] || {}; return [!!r.done, !!r.ok, r.tries || 0]; }", q['id'])
TAPS = ('look', 'listen', 'read', 'gram')
def practice(pg, s, wrong):
    """in the open practice room: the first question right; wrong: another Core question gets a wrong answer. Returns what is not as it should be"""
    bad = []; pg.wait_for_selector('.tp-play, .fcard .qp', timeout=9000)
    if pg.query_selector('.tp-play'):   # Stages 1–2: the tap room
        pg.click('.tp-play'); T = [(i, q) for i, q in enumerate(s['req']) if q['tap']['part'] in TAPS]; tap = lambda q, good: pg.click('.tp-q .opt[data-i="%d"]' % next(i for i, o in enumerate(q['options']) if o['ok'] == good))
        for (i, q), good in zip(T[:2] if wrong else T[:1], (True, False)):
            if i: pg.click(f'.tp-nav .qn[data-q="{i}"]')
            tap(q, good); pg.wait_for_selector('.tp-q .opt.yes' if good else '.tp-q .opt.no', timeout=5000)
            if rec(pg, q) != ([True, True, 1] if good else [False, False, 1]): bad.append(f"{q['id']} {'right' if good else 'wrong'} answer marked {rec(pg, q)}")
        return bad
    q = s['req'][0]; card = pg.locator('.fcard'); right(card, q); pg.wait_for_selector('.fcard .fb.ok, .fcard .fb.bad', timeout=5000)
    if rec(pg, q) != [True, True, 1] or not pg.is_enabled('#nextQ'): bad.append(f"{q['id']} right answer marked {rec(pg, q)}: {pg.inner_text('.fcard .fb')[:80]}")
    if wrong:
        q = next(q for q in s['req'][1:] if q['type'] in ('mcq', 'num', 'short')); tab, i = pg.evaluate("""([sec, id]) => { const s = Core.sec(sec), L = PracticeLevels.applies(Core.STAGE) ? PracticeLevels.byLevel(s) : { req: s.req }; for (const k in L) { const i = L[k].findIndex(q => q.id === id); if (i >= 0) return [k, i]; } }""", [s['id'], q['id']])
        pg.click(f'#lv-{tab}'); pg.locator('.fqs .fq').nth(i).click()
        if q['type'] == 'mcq': card.locator('.opt[data-oi="%d"]' % next(i for i, o in enumerate(q['options']) if not o['ok'])).click()
        elif q['type'] == 'num': right(card, {**q, 'answer': 98765})
        else: card.locator('.shortin').fill('zzz')
        if q['type'] != 'num': card.locator('.qacts .btn.primary').click()
        pg.wait_for_selector('.fcard .fb.ok, .fcard .fb.bad', timeout=5000)
        if rec(pg, q) != [False, False, 1] or not card.locator('.fb.bad').count(): bad.append(f"{q['id']} wrong answer marked {rec(pg, q)}")
    return bad

def go(pg, r, sel): pg.evaluate("r => { document.querySelector('#main').replaceChildren(); if (location.hash === '#' + r) AtomicApp.render(); else location.hash = r; }", r); pg.wait_for_selector(sel, timeout=15000)   # emptied first: what is found belongs to the new page
CARDS = r"""async g => { const U = await (await fetch(`content/stage${g}-unit03.json`)).json(), bad = [], box = document.createElement('section'), $ = s => box.querySelector(s), all = s => [...box.querySelectorAll(s)]; box.className = 'card qcard fcard'; document.querySelector('#main').replaceChildren(box);
  const top = l => l.map(String).filter(a => a[0] !== '/').sort((a, b) => b.length - a.length)[0], full = { cloze: q => q.blanks.map(top), short: q => top(q.accept), label: q => ({ ...q.spots }) }, asks = /(\d+)(?: ?(?:–|-|to) ?\d+)? words/, inside = (t, r) => t.left > r.left - 1 && t.right < r.right + 1;
  for (const s of U.sections) for (const k of ['stops', 'req', 'prac', 'adv']) for (const x of s[k] || []) { const q = k === 'stops' ? x.q : x, no = q.type === 'mcq' && q.options.findIndex(o => !o.ok), say = t => bad.push(`${q.id} ${t}`); if (q.tap && k !== 'stops' || !(no !== false || /^(cloze|short|label|num|para|grid)$/.test(q.type))) continue;
    box.replaceChildren(); QE.practice(q, box, { rec: { tries: 0, resp: full[q.type] && full[q.type](q) }, seed: 'x', film: k === 'stops', save() { }, onDone() { } }); if (full[q.type]) await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
    all('.gap, .shortin').forEach(i => { if (i.scrollWidth > i.clientWidth + 1 || i.scrollHeight > i.clientHeight + 1) say(`"${i.value}" is cut`); }); if (all('.numrow option').some(o => !o.text.trim())) say('has an empty unit'); all('text.lab').forEach(t => { if (!inside(t.getBoundingClientRect(), t.ownerSVGElement.getBoundingClientRect())) say(`label ${t.textContent} is cut`); });
    const n = q.type === 'para' && q.minWords && asks.exec(q.prompt); if (n && +n[1] > q.minWords && !$('.pcount').textContent.includes('/ ' + n[1] + ' ')) say('counter: ' + $('.pcount').textContent);
    if (q.type === 'grid' && $('.cell') && /tick/i.test(q.prompt) && !/cross|✗/i.test(q.prompt)) { const C = all('.cell'); q.rows.forEach((r, i) => r.a.forEach((a, c) => { if (a === '✓' && (c === 0 || !r.a.includes('✗') || q.rows.some(z => z.a.join() === '✓,✓'))) C[i * q.cols.length + c].click(); })); $('.qacts .btn.primary').click(); if (!$('.fb.ok')) say('ticked as asked: ' + $('.fb').innerText.slice(0, 60)); }
    if (no !== false) { $(`.opt[data-oi="${no}"]`).click(); $('.qacts .btn.primary').click(); if (/Not quite – (work|look)/.test($('.fb').innerText) && !$('.fb .hint, .fb .lhelp')) say('says "work through the method" and shows none'); } } return bad; }"""
LESSON, LOCK = '.player video, .lockcard', '.lockcard'
def opens(pg, s):   # the lesson page with its film and every question of the film
    if pg.query_selector(LOCK): return [f"{s['id']} is locked: {pg.inner_text(LOCK)[:120]}"]
    n = pg.locator('.player ~ .ctrl .mk').count(); return [] if n == len(s['stops']) and pg.evaluate("!!document.querySelector('.player video').poster") else [f"{s['id']}: {n} of {len(s['stops'])} pause questions, or no picture"]

OFF = []   # tap questions with an answer off the screen of a tablet held upright
def upright(pg, s):
    pg.set_viewport_size({'width': 768, 'height': 1024})
    for i, q in enumerate(s['req']):
        if pg.evaluate("async i => { document.querySelector(`.tp-nav .qn[data-q='${i}']`).click(); await new Promise(r => setTimeout(r, 60)); return [...document.querySelectorAll('.tp-q .opt')].some(o => o.getBoundingClientRect().bottom > innerHeight); }", i): OFF.append(q['id'])
    pg.set_viewport_size({'width': 1280, 'height': 900})

def silent(pg, s):   # Listen without an account: the first Core question with a licensed recording says why nothing is heard, with the way to an account
    i = next((i for i, q in enumerate(s['req']) if '"cup:' in json.dumps(q)), None)
    if i is None: return []
    if pg.query_selector('.tp-nav'): pg.click(f'.tp-nav .qn[data-q="{i}"]'); pg.click('.tp-tools .spk.bk')
    else: go(pg, 'ex-3-1', '.fcard .qp'); pg.locator('.fqs .fq').nth(i).click(); pg.click('.lstn-play')
    try: pg.wait_for_selector('.nosound a[href="#signup"]', timeout=4000); return []
    except Exception: return [f"{s['req'][i]['id']}: Listen is silent and says nothing"]

def visitor(pg, g):
    S = unit(g); s = S[0]; pg.evaluate("async g => { await Core.switchStage(g); Core.setGuestSec('3.1'); }", g); go(pg, 'v-3-1', LESSON); bad = opens(pg, s)
    if bad: return bad
    if not pg.evaluate("Core.practiceOpen(Core.cur(), Core.sec('3.1'))"): bad.append('Practice is closed for a visitor')
    film(pg, s); bad += practice(pg, s, False)
    if pg.query_selector('.tp-q'): upright(pg, s)
    bad += silent(pg, s)
    pg.evaluate("Core.sec('3.1').req.forEach(q => { Core.cur().items[q.id] = { done: true, ok: true, tries: 1, score: 1 }; })")   # so that the room lets the visitor go
    if len(S) > 1:
        go(pg, 'v-3-2', LOCK); t = pg.inner_text(LOCK)
        if 'A free account opens Units 1 and 3' not in t or not pg.locator(LOCK + ' button', has_text='Sign up free').count(): bad.append('3.2 without the way in: ' + t[:120])
    return bad

def learner(pg, g):
    S = unit(g); bad = []; long = {}
    pg.evaluate("async g => { if (Core.STAGE !== g) await Core.switchStage(g); await Core.switchUnit(3); }", g)
    for s in S:
        r = s['id'].replace('.', '-'); go(pg, 'v-' + r, LESSON); bad += opens(pg, s); long[r] = pg.inner_text('.ctrl .time').split('/')[-1].strip()
        if s is S[0] and not pg.evaluate("Core.practiceOpen(Core.cur(), Core.sec('3.1'))"): bad.append('signing up closed the practice of 3.1, which every visitor may do')   # SIGNUP-CLOSES-01
        if s is S[min(1, len(S) - 1)] is not S[0] and not pg.evaluate("Core.unitOpen(Core.UNIT)"):   # Science 7 Unit 3 and English 7–9 have no order
            go(pg, 'ex-' + r, LOCK)
            if 'Watch the whole video' not in pg.inner_text(LOCK): bad.append('Practice does not ask for the film first')
        pg.evaluate("id => { const s = Core.sec(id), v = Core.vstate(Core.cur(), id); s.stops.forEach(x => { v.stops[x.id] = { done: true, ok: true, tries: 1 }; }); v.completed = true; Core.persist(); localStorage.setItem(`camday.isleHop.${Core.STAGE}.${Core.cur().id}`, JSON.stringify({ l: Object.fromEntries(Core.C.sections.map(s => [s.id, 3])), t: {} })); }", s['id'])   # the film itself is played by the visitor; the map has shown its stars already, so it does not come between two lessons
        go(pg, 'ex-' + r, '.tp-play, .fcard .qp, .lockcard'); bad += [f"practice {s['id']} is locked"] if pg.query_selector(LOCK) else practice(pg, s, True)
        pg.evaluate("id => { Core.sec(id).req.forEach(q => { Core.cur().items[q.id] = { done: true, ok: true, tries: 1, score: 1 }; }); Core.persist(); }", s['id'])
    go(pg, 'u-3', '#unitTestCard'); t = pg.inner_text('#wrap'); bad += [f"unit page: film {r.replace('-', '.')} is not {x} long" for r, x in long.items() if f'{x} · ' not in pg.inner_text(f'#topic-{r}')] + (['unit page: 0/0'] if '0/0' in t else []) + (['the Unit Test is not open though every lesson is done'] if g > 9 and 'Ready when you are' not in t else [])   # Science asks for its experiment first
    if pg.evaluate("Core.C.cmap.nodes.length") < 2 and 'oncept map' in t: bad.append('unit page: a concept map with one box')
    pg.set_viewport_size({'width': 390, 'height': 800}); bad += pg.evaluate(CARDS, g)[:6]; pg.set_viewport_size({'width': 1280, 'height': 900})
    go(pg, 'v-4-1', LOCK); t = pg.inner_text(LOCK)
    if 'Opens with a plan.' not in t or not pg.locator(LOCK + ' button', has_text='See the plans').count(): bad.append('Unit 4 without the plan message: ' + t[:120])
    return bad

def subjects(pg, courses):   # by clicking on the subjects of its stage, as a child would; one it has not bought opens with "Open Units 1 and 3 free"
    bad = []
    for g in courses:
        go(pg, 'home', '#stageSwitch'); pg.click(f'#stageSwitch .sw[data-stage="{g}"]')
        try:
            if pg.evaluate("Core.STAGE") != g: pg.click('#tryFree', timeout=3000); pg.wait_for_function("g => Core.STAGE === g && document.querySelector('#tryNow a[href=\"#u-3\"]')", arg=g, timeout=9000)
            go(pg, 'u-3', '#unitTestCard'); pg.wait_for_function("g => Core.STAGE === g && Core.UNO === 3 && !document.querySelector('.lockcard')", arg=g, timeout=5000)
        except Exception: bad.append(f"{g}: {' '.join(pg.inner_text(LOCK).split())[:60] if pg.query_selector(LOCK) else 'does not open'}")
    return bad

def signup(pg, n):   # the real way: a parent signs up for a child, closes the payment window, the child says yes
    pg.evaluate("Backend.buyCourses = async () => { throw { code: 'checkout_closed' }; }; 0"); go(pg, 'signup', '#whoParent'); account(pg, 'Mai Tran', f'unit3-{n}@example.com', who='parent')
    pg.fill('#suChild', 'Bin'); pg.select_option('#suYear', index=n); pg.select_option('#suGrade', index=n); pg.click('#suNext2'); pg.click(f'.su-stage[data-stage="{n}"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip, #suTerms')
    if pg.query_selector('#plSkip'): pg.click('#plSkip')
    permissions(pg); pg.click(f'.su-plan[data-plan="{n}"]'); pg.click('#suBtn'); pg.wait_for_selector('#childYes, #stageSwitch', timeout=15000)
    if pg.query_selector('#childYes'): child_yes(pg); pg.wait_for_selector('#stageSwitch')   # a child under 7 is not asked

def main(courses):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required']); errs, lost = [], []
        ours = lambda u: u.startswith(BASE) and '.mp4' not in u and '/media/esl/cup/' not in u   # films and licensed recordings are not in this copy
        def fresh():   # a browser that has never been here: the work of a visitor would go into the next account
            for c in b.contexts: c.close()
            pg = fakevideo(nostory(b.new_context(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce').new_page())); pg.set_default_timeout(9000); pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.route('**/media/esl/cup/**', lambda r: r.abort())   # a licensed recording needs an account: for a visitor it never comes
            pg.on('response', lambda r: r.status >= 400 and ours(r.url) and lost.append((r.status, r.url))); pg.on('requestfailed', lambda r: r.failure != 'net::ERR_ABORTED' and ours(r.url) and lost.append((r.failure, r.url)))   # aborted: the page was left while a picture or a sound still came
            pg.goto(BASE); pg.wait_for_function('window.Backend && window.Core && Core.C && window.Sfx'); pg.evaluate("Sfx.set(false)"); return pg
        def run(f, x, name):
            try: bad = f(pg, x)
            except Exception as e: bad = [f"stopped at {pg.evaluate('location.hash')}: {' '.join(l.strip() for l in str(e).splitlines() if 'Timeout' in l or 'waiting for' in l or 'intercepts' in l)[:300] or repr(e)}"]
            ok(not bad, f'{name} {bad or ""}')
        pg = fresh(); pg.evaluate("Core.startGuest()")
        for g in courses: run(visitor, g, f'course {g}: a visitor learns 3.1 and is asked for an account at 3.2')
        if any(g % 10 < 3 for g in courses): ok(not OFF, f'Stages 1–2: every answer is on the screen of a tablet held upright {OFF or ""}')
        for n in sorted({g % 10 for g in courses}):
            pg = fresh(); mine = [g for g in (n, 10 + n, 20 + n) if g in courses]; signup(pg, n)
            run(subjects, mine, f'Stage {n}: a free account reaches Unit 3 of its three subjects from its page')
            for g in mine: run(learner, g, f'course {g}: a free account opens every lesson of Unit 3 ({len(unit(g))}), and is asked for a plan at Unit 4')
        ok(not errs, f'no page errors {errs[:3]}'); ok(not lost, f'no missing files {lost[:3]}'); b.close()
    print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
if __name__ == '__main__': main([int(a) for a in sys.argv[1:]] or [s + n for s in (0, 10, 20) for n in range(1, 10)])
