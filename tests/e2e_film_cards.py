"""Films that say an older lesson number, and the extra cards beside them (Codex check of 24 Dec 2026: L01-L62, M74, M82):
  - every film whose words name another lesson shows "Current lesson n.m · title" on its frame and in its picture, begins after its greeting and stops before its last sentence ("Now practice lesson …"), which say the other number (tools/film_cover.py);
    where its topic is another one too, the words of the lesson come first; films that name their own lesson show nothing; Practice opens the lesson the learner is in
  - each card opens at its second; a wrong answer says why, the right one brings the next question, "Keep watching" goes on; it can be skipped
  - a card gives no points and finishes nothing: pauses, points and Practice stay as they were
  - English Stage 2: the card stands on the Grammar page before the game, and its sentences have a recording
Start the preview first: node tools/write-config.mjs && node tools/dev-server.mjs &   then: python3 tests/e2e_film_cards.py   (PHONE=1 for a phone; SHOTS=folder keeps a picture of every question; ONLY=11:8.1,22:1.1 for some lessons, ONLY=end for the end of a film)"""
import os, sys, json, glob, re
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); SHOTS = os.environ.get('SHOTS'); LOG = []; ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
SIGNUP = re.search(r'^SIGNUP = "(.*)"$', open(os.path.join(ROOT, 'tests/e2e_redo.py')).read(), re.M).group(1).replace('redo@', 'cards@')
ONLY = os.environ.get('ONLY', '').split(',') if os.environ.get('ONLY') else None; ALL = []
for f in sorted(glob.glob(os.path.join(ROOT, 'web/content/stage*-unit*.json'))):
    st, u = map(int, re.search(r'stage(\d+)-unit(\d+)', f).groups())
    for s in json.load(open(f))['sections']:
        cap = ((s.get('lv') or {}).get('captions') or [])[:12]; m = next((x for x in (re.search(r'\blesson (\d+\.\d+)', c[1], re.I) for c in cap) if x), None)
        ALL.append({'st': st, 'u': u, 'id': s['id'], 'title': s['title'], 'old': (s.get('lv') or {}).get('cover'), 'other': bool(m and m.group(1) != s['id']), 'cards': s.get('cards') or [], 'vocab': len(s.get('vocab') or []), 'same': bool(m and m.group(1) == s['id'])})
OLD = [x for x in ALL if x['old']]; want = [x for x in ALL if x['old'] or x['cards']]
if ONLY: want = [x for x in want if f"{x['st']}:{x['id']}" in ONLY]
else: ok(len(OLD) == 81 and not [x for x in ALL if x['other'] and not x['old'] or x['same'] and x['old']], f'{len(OLD)} films name another lesson, and all of them are covered')   # 79 say its number, two only its name
# the strip lies on the top right of the picture, inside the film's frame, as high as the strip in the film (0.073 or 0.106 of the picture)
COVER = "(() => { const v = document.querySelector('.player video'), h = document.querySelector('.player .filmhead'), a = v.getBoundingClientRect(), b = h.getBoundingClientRect(), H = v.clientWidth * 9 / 16; return { t: h.textContent, at: v.currentTime, over: Math.abs(b.right - a.right + v.clientLeft) < 9 && b.top >= a.top - 1 && b.top - a.top < 9 && b.height / H > .065 && b.height / H < .11 && b.left - a.left < .42 * a.width }; })()"
STATE = "(id) => { const st = Core.cur(), v = Core.vstate(st, id); return JSON.stringify([Core.xp(st), Object.values(v.stops || {}).filter(r => r.done).length, !!v.completed, Object.keys(st.items || {}).length, Core.reqDone(st, Core.sec(id))]); }"
def pick(pg, box, q, right):
    if q['type'] == 'short': pg.fill(f'{box} .shortin', q['accept'][0] if right else 'zzz')
    elif q['type'] == 'match':
        for i, p in enumerate(q['pairs']): pg.locator(f'{box} .mrow select').nth(i).select_option(q['pairs'][i if right else i - 1]['r'])
    elif q['type'] == 'multi':
        for i, o in enumerate(q['options']):
            e = pg.locator(f'{box} .opt[data-oi="{i}"]')
            if ('sel' in e.get_attribute('class').split()) != (o['ok'] == right): e.click()
    else: pg.click(f'{box} .opt[data-oi="{next(i for i, o in enumerate(q["options"]) if o["ok"] == right)}"]')
    pg.click(f'{box} button:has-text("Check")')
def questions(pg, c, box, tag):
    for i, q in enumerate(c['qs']):
        b = f'{box} .exstep'; pg.wait_for_selector(b + ' .qp', timeout=4000)
        here = lambda: pg.evaluate("s => { const a = document.activeElement; return !!a && a !== document.body && !!a.closest(s); }", b)   # the keyboard and the screen reader go on with what has just come
        if i: ok(q['prompt'][:20] in pg.inner_text(b) and here(), f"{tag[0]} {tag[1]}: the next question comes, and the keyboard is there")
        if SHOTS: pg.wait_for_timeout(250); pg.locator(f'{box} .excard').first.screenshot(path=f'{SHOTS}/{q["id"]}.png')
        fig = pg.locator(b + ' .fig svg, ' + b + ' .qfig svg').count(); bad = [] if fig or not q.get('fig') else ['no picture']
        if q.get('do'):   # the learner tries alone: no answer and no way on before the button, then the words or the next question
            if pg.locator(f'{b} .opt, {b} .fb, {b} .controw').count(): bad.append('something is shown before the learner has tried')
            pg.click(f'{b} .btn.primary'); pg.wait_for_timeout(100); t = pg.inner_text(b)
            if q.get('model'): flat = lambda y: re.sub(r'\s', '', y); bad += [] if all(flat(x) in flat(t) for x in q['model']) else ['the words to compare with do not come']; bad += [] if here() else ['the keyboard is not at the words that came']; c['qs'][i + 1:] and pg.click(b + ' .controw .btn')
            ok(not bad, f"{tag[0]} {tag[1]} {q['id']}: {q['prompt'][:70]} {bad or ''}"); continue
        if q.get('flash'):
            see = lambda: pg.evaluate(f"getComputedStyle(document.querySelector('{b} .fig')).visibility"); a = [see()]; pg.click(b + ' button:has-text("Show the picture")'); a.append(see()); pg.wait_for_timeout(q['flash'] * 1000 + 250); a.append(see())
            if a != ['hidden', 'visible', 'hidden']: bad.append(f'the picture is {a}')
        pick(pg, b, q, False); pg.wait_for_timeout(120)
        if not pg.locator(b + ' .fb.bad').count(): bad.append('a wrong answer says nothing')
        if q['type'] == 'short': pg.fill(b + ' .shortin', '')
        pick(pg, b, q, True); pg.wait_for_timeout(120)
        if not pg.evaluate("([s, q]) => !!(Core.vstate(Core.cur(), s).tries || {})[q].done", [tag[1], q['id']]): bad.append('the right answer is not taken')
        if c['qs'][i + 1:]: pg.click(b + ' .controw .btn')
        ok(not bad, f"{tag[0]} {tag[1]} {q['id']}: {q['prompt'][:70]} {bad or ''}")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required']); phone = os.environ.get('PHONE') == '1'
    x = b.new_context(viewport={'width': 390, 'height': 844} if phone else {'width': 1280, 'height': 900}, is_mobile=phone, has_touch=phone); pg = fakevideo(nostory(x.new_page())); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    miss = []; pg.on('response', lambda r: miss.append(r.url) if r.status == 404 and '/practice/' in r.url else None)
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore'); pg.evaluate(SIGNUP); pg.wait_for_timeout(1500)
    def lesson(s, r): pg.evaluate("async ([s, u]) => { if (Core.STAGE !== s) await Core.switchStage(s); await Core.switchUnit(u); }", [s['st'], s['u']]); pg.evaluate(f"location.hash='#x';location.hash='#{r}-{s['id'].replace('.', '-')}'"); pg.wait_for_timeout(250)
    for s in want:
        tag = (f"course {s['st']}", s['id']); film = [c for c in s['cards'] if c.get('t') is not None]; page = [c for c in s['cards'] if c.get('t') is None]
        if s['old'] or film:
            lesson(s, 'vw'); pg.wait_for_selector('video'); lab = pg.locator('.pwrap .curles')
            t = lab.inner_text().split('\n') if lab.count() else []; of = (s['old'] or {}).get('of'); ok(t[:1] == ([f"Current lesson {s['id']} · {s['title']}"] if s['old'] else []) and len(t) == bool(s['old']) + bool(of) and (not of or of in t[1]), f"{tag[0]} {s['id']}: label {t}")
            pg.wait_for_function("document.querySelector('.player video').readyState >= 1", timeout=20000)
            if s['old']:
                pg.wait_for_timeout(300); g = pg.evaluate(COVER); ok(g['t'] == f"Lesson {s['id']} · {s['title']}" and g['at'] >= s['old']['from'] - .06 and g['over'], f"{tag[0]} {s['id']}: the picture says {g['t']!r}, the film begins at {g['at']:.1f} s")
            if of:
                w = pg.locator('#wordsFirst .wtile').count(); ok(w == s['vocab'] > 0, f"{tag[0]} {s['id']}: {w} words before the film about “{of}”"); pg.click('#cardGo'); pg.wait_for_timeout(150); ok(not pg.locator('#wordsFirst').count() and not pg.evaluate("document.querySelector('.player video').paused"), f"{tag[0]} {s['id']}: then the film plays"); pg.evaluate("document.querySelector('.player video').pause()")
            ch = pg.locator('.side .card b').first.inner_text(); ok(not ch.strip().isdigit(), f"{tag[0]} {s['id']}: the first chapter is called {ch!r}")   # 204 Maths films without chapters showed a number (their planned length)
        # the pauses are answered before the film is played, so only the cards stop it; the points are compared after that
        if film: pg.evaluate("(id) => { const st = Core.cur(), v = Core.vstate(st, id); Core.sec(id).stops.forEach(x => v.stops[x.id] = { done: true, ok: true, tries: 1 }); Core.persist(); }", s['id'])
        for c in film:
            before = pg.evaluate(STATE, s['id']); pg.evaluate(f"(() => {{ const v = document.querySelector('.player video'); v.muted = true; v.currentTime = {c['t'] - .8}; v.play(); }})()")
            try: pg.wait_for_selector('.qlayer .excard', timeout=8000)
            except Exception: ok(False, f"{tag[0]} {s['id']}: the card at {c['t']} s does not open"); continue
            at, paused = pg.evaluate("(() => { const v = document.querySelector('.player video'); return [v.currentTime, v.paused]; })()"); ok(paused and abs(at - c['t']) < .1, f"{tag[0]} {s['id']}: the film waits at {c['t']} s")
            if c.get('clip'): f = pg.locator('.qlayer .excard video'); ok(f.count() == 1 and c['clip']['src'].split('?')[0] in (f.get_attribute('src') or ''), f"{tag[0]} {s['id']}: the part of the other film comes first, {c['clip']['from']}–{c['clip']['to']} s"); SHOTS and pg.locator('.qlayer .excard').screenshot(path=f"{SHOTS}/{c['qs'][0]['id']}-clip.png"); pg.click('.exstep .controw .btn')
            if c.get('look'): t = pg.locator('.qlayer .exstep .qp').first.inner_text(); ok(t == c['look']['t'] and pg.locator('.qlayer .exstep svg').count() >= 1 and pg.locator('.qlayer .opt, .qlayer .mrow').count() == 0, f"{tag[0]} {s['id']}: the short explanation comes first, without the question"); SHOTS and pg.locator('.qlayer .excard').screenshot(path=f"{SHOTS}/{c['qs'][0]['id']}-look.png"); pg.click('#lookGo'); ok(pg.evaluate("!!document.activeElement.closest('.exstep')"), f"{tag[0]} {s['id']}: then the question, and the keyboard is there")
            questions(pg, c, '.qlayer', tag); same = pg.evaluate(STATE, s['id']) == before
            pg.click('#cardGo'); pg.wait_for_timeout(500); at2, paused = pg.evaluate("(() => { const v = document.querySelector('.player video'); return [v.currentTime, v.paused]; })()")
            ok(same and (not paused or s['old'] and at2 >= s['old']['to'] - .1) and c['t'] - .2 < at2 < c['t'] + 2 and not pg.locator('.qlayer .excard').count(), f"{tag[0]} {s['id']}: no points, nothing finished, and the film goes on from {at2:.1f} s")
            pg.evaluate("document.querySelector('.player video').pause()")
        for c in page:
            lesson(s, 'gr'); pg.wait_for_selector('.gvid .excard'); before = pg.evaluate(STATE, s['id'])
            pg.click('.gvid .stopbar .btn'); pg.wait_for_timeout(300); ok(pg.locator('.tp-play').is_visible(), f"{tag[0]} {s['id']}: the card stands before the game")
            questions(pg, c, '.gvid', tag); ok(pg.evaluate(STATE, s['id']) == before and pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), f"{tag[0]} {s['id']}: no points, nothing wider than the screen")
            pg.click('.tp-tools .tp-x'); pg.wait_for_timeout(200)
        if s['old']:   # finished: the way on is the Practice of this lesson
            pg.evaluate("(id) => { const st = Core.cur(), v = Core.vstate(st, id); Core.sec(id).stops.forEach(x => v.stops[x.id] = { done: true, ok: true, tries: 1 }); v.completed = true; Core.persist(); }", s['id'])
            lesson(s, 'vw'); g = pg.locator('.card.done .btn.gold'); g.wait_for(timeout=15000)
            pg.evaluate("t => { const v = document.querySelector('.player video'); v.muted = true; v.currentTime = t; v.play(); }", s['old']['to'] - .8); pg.wait_for_timeout(400); pg.wait_for_function("document.querySelector('.player video').paused", timeout=8000); at = pg.evaluate("document.querySelector('.player video').currentTime")
            ok(s['old']['to'] - .9 < at <= s['old']['to'], f"{tag[0]} {s['id']}: the film stops at {at:.1f} s, before the sentence with the other number")
            name = g.inner_text(); g.click(); pg.wait_for_timeout(200); h = pg.evaluate('location.hash')
            ok(name.startswith(f"Practice {s['id']}") and h == f"#ex-{s['id'].replace('.', '-')}", f"{tag[0]} {s['id']}: {name.split(chr(10))[0]!r} opens {h}")
            if pg.locator('.tp-tools .tp-x').count(): pg.click('.tp-tools .tp-x'); pg.wait_for_timeout(100)
            else: pg.evaluate("location.hash='home'"); pg.wait_for_timeout(200); pg.locator('#leaveAnyway').count() and pg.click('#leaveAnyway'); pg.wait_for_timeout(200)   # the practice room of Stages 3-9 asks before it closes
    if not ONLY or 'end' in ONLY:
        s = next(x for x in ALL if x['same']); lesson(s, 'vw'); pg.wait_for_selector('video'); ok(not pg.locator('.curles').count(), f"course {s['st']} {s['id']} names its own lesson: no label")
        # at the end of the film the page moves on by itself, also to this lesson
        s = next(x for x in OLD if (x['st'], x['id']) == (11, '8.1')); lesson(s, 'u-8'); pg.evaluate("() => { const st = Core.cur(); st.video = {}; st.items = {}; Core.persist(); }"); lesson(s, 'vw'); pg.wait_for_function("document.querySelector('.player video').readyState >= 1")
        pg.evaluate("(id) => { const st = Core.cur(), v = Core.vstate(st, id); Core.sec(id).stops.forEach(x => v.stops[x.id] = { done: true, ok: true, tries: 1 }); const f = document.querySelector('.player video'); f.muted = true; f.currentTime = Core.sec(id).lv.cover.to - 1.5; f.play(); }", s['id'])
        pg.wait_for_function("location.hash === '#ex-8-1'", timeout=20000); ok(True, 'at the end of the film Practice 8.1 opens by itself')
    ok(not miss, f'every sentence of the cards has its recording {miss[:4]}'); ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
