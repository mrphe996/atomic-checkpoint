"""What a lesson is about is asked in the lesson, the rest may be skipped (Codex, 25 Dec 2026: L21, L26, L30, L37, L39), and words on the picture (E103 and the films that say an older lesson number).
  - a new learner: the film waits at the new questions and cannot be moved past them; the older film's question opens at its own second, "Keep watching" goes on without an answer; the lesson finishes without it
  - a learner who finished with the older questions stays finished with the same points, and an old question already answered does not come back; one who was half-way answers only what is new
  - ESL 8 6.7: Lan's home stands on the picture before the question about it, without opening the reading; ESL 2 4.5: the last sentence of the film says 5.1, the picture says 4.5
  - a line on the picture stands at its height of the film, also in full screen (Maths 7 4.3); the page's own full screen (iPhone) fills the screen; "Keep watching" is in sight after an answer
Start the preview first: node tools/write-config.mjs && node tools/dev-server.mjs &   then: python3 tests/e2e_core_stops.py   (PHONE=1 for a phone; SHOTS=folder keeps pictures)"""
import os, sys, json, re
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); SHOTS = os.environ.get('SHOTS'); LOG = []; ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
SIGNUP = re.search(r'^SIGNUP = "(.*)"$', open(os.path.join(ROOT, 'tests/e2e_redo.py')).read(), re.M).group(1).replace('redo@', 'stops@')
def sec(c, l): return next(s for s in json.load(open(f"{ROOT}/web/content/stage{c}-unit{int(l.split('.')[0]):02d}.json"))['sections'] if s['id'] == l)
DO = "(async ([s, u]) => { if (Core.STAGE !== s) await Core.switchStage(s); await Core.switchUnit(u); })"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required']); phone = os.environ.get('PHONE') == '1'
    x = b.new_context(viewport={'width': 390, 'height': 844} if phone else {'width': 1366, 'height': 768}, is_mobile=phone, has_touch=phone); pg = fakevideo(nostory(x.new_page())); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore'); pg.evaluate(SIGNUP); pg.wait_for_timeout(1500)
    def opened(c, l, video=None):
        pg.evaluate(DO, [c, int(l.split('.')[0])]); pg.evaluate("([id, v]) => { const st = Core.cur(); if (v) st.video[id] = v; else delete st.video[id]; Core.persist(); }", [l, video])
        pg.evaluate("location.hash='#x'"); pg.wait_for_timeout(80); pg.evaluate(f"location.hash='#vw-{l.replace('.', '-')}'"); pg.wait_for_selector('.player video'); pg.wait_for_function("document.querySelector('.player video').readyState >= 1", timeout=20000); pg.wait_for_timeout(200)
    at = lambda: pg.evaluate("document.querySelector('.player video').currentTime")
    def play(t): pg.evaluate("t => { const v = document.querySelector('.player video'); v.muted = true; v.currentTime = t; v.play(); }", t)
    def answer(q):
        if pg.locator('#lookGo').count(): pg.click('#lookGo')
        if pg.locator('.qlayer .btn:has-text("Now try it")').count(): pg.click('.qlayer .btn:has-text("Now try it")')
        pg.wait_for_selector('.qlayer .opt'); i = next(k for k, o in enumerate(q['options']) if o['ok']); pg.click(f'.qlayer .opt[data-oi="{i}"]'); pg.click('.qlayer button:has-text("Check")'); pg.wait_for_selector('#continueVideo')
        try: pg.wait_for_function("(() => { const r = document.querySelector('#continueVideo').getBoundingClientRect(); return r.bottom <= innerHeight + 1 && r.top > 0; })()", timeout=2500)   # WAY-ON-01
        except Exception: bad.append('"Keep watching" is out of sight')
    only = os.environ.get('ONLY')
    for c, l in [z for z in ((12, '4.1'), (12, '9.2'), (12, '13.1'), (22, '4.5'), (22, '6.2'), (22, '7.4'), (24, '8.4')) if not only or z[1] == only]:
        s = sec(c, l); T = s['lv']['times']; tag = f'course {c} {l}'; spare = [k for k in s['cards'] if k.get('was')]
        opened(c, l); way = sorted([(T[k['id']], 'stop', k) for k in s['stops']] + [(k['t'], 'card', k) for k in spare], key=lambda z: z[0]); bad = []
        for n, (t, kind, k) in enumerate(way):
            play(max(0, t - .7))
            pg.wait_for_selector('.qlayer .excard' if kind == 'card' else '.qlayer .stop:not(.excard)', timeout=8000); pg.wait_for_timeout(150); txt = pg.inner_text('.qlayer')
            if pg.evaluate("parseFloat((/,\\s*([\\d.]+)\\)$/.exec(getComputedStyle(document.querySelector('.qlayer')).backgroundColor.replace('rgb(', 'rgba(1, ')) || [0, 1])[1])") < .9: bad.append('the subtitle of the film can be read under the question')   # it often says the answer (ANSWER-UNDER-01)
            if abs(at() - t) > .15: bad.append(f'{kind} at {at():.1f}, not {t}')
            if SHOTS: pg.wait_for_timeout(200); pg.locator('.qlayer .stop').screenshot(path=f"{SHOTS}/{c}-{l}-{kind}{n}{'-phone' if phone else ''}.png")
            if kind == 'card':
                if 'NO POINTS' not in txt: bad.append('the card does not say it gives no points')
                pg.click('#cardGo')
            else:
                pg.evaluate("t => { document.querySelector('.player video').currentTime = t; }", t + 9); pg.wait_for_timeout(200)
                if at() > t + .3: bad.append(f'the film was moved past the question at {t}')
                if k.get('clip') and not pg.locator('.qlayer video').count(): bad.append('the part of the other film does not come first')
                if (k.get('look') or {}).get('first') and (not pg.locator('#lookGo').count() or pg.locator('.qlayer .opt').count()): bad.append('the look does not come first')
                answer(k['q']); SHOTS and pg.locator('.qlayer .stop').screenshot(path=f"{SHOTS}/{c}-{l}-{kind}{n}-done{'-phone' if phone else ''}.png"); pg.click('#continueVideo')
            pg.wait_for_timeout(120)
        play((s['lv'].get('cover') or {}).get('to', s['lv']['dur']) - 1.2); pg.wait_for_function("id => Core.vstate(Core.cur(), id).completed || document.querySelector('#cardGo')", arg=l, timeout=9000)
        if pg.locator('#cardGo').count(): pg.click('#cardGo')   # a card in the last second comes before the end (CARD-END-01)
        pg.wait_for_function("id => Core.vstate(Core.cur(), id).completed", arg=l, timeout=9000)
        st = pg.evaluate("id => { const v = Core.vstate(Core.cur(), id); return [Object.keys(v.stops).sort(), Object.values(v.stops).every(r => r.done && !r.extra), Object.values(v.tries || {}).filter(r => r.done).length]; }", l)
        ok(not bad and st == [sorted(k['id'] for k in s['stops']), True, 0], f"{tag}: new learner, {len(s['stops'])} questions to answer, {len(spare)} skipped, finished {bad or ''}"); pg.evaluate("location.hash='#home'"); pg.wait_for_timeout(1200)   # the countdown to Practice looks once a second whether the learner has left
        # finished with the questions of the older film
        old = {k['was']: {'done': True, 'ok': True, 'tries': 1} for k in spare} | {k['id']: {'done': True, 'ok': True, 'tries': 1} for k in s['stops'] if k['id'][:-3] != l}
        opened(c, l, {'pos': 3, 'completed': True, 'stops': dict(old)}); xp = pg.evaluate("[Core.xp(Core.cur()), TestRules.xpOfState({ video: { x: Core.vstate(Core.cur(), '" + l + "') } })]"); seen = []
        for t, kind, k in way:
            play(max(0, t - .5)); pg.wait_for_timeout(900)
            if pg.locator('.qlayer .stop').count(): seen.append((kind, t))
        ok(not seen and xp[1] == 40 and pg.evaluate("[Core.xp(Core.cur()), TestRules.xpOfState({ video: { x: Core.vstate(Core.cur(), '" + l + "') } })]") == xp and pg.evaluate("id => Core.videoDone(Core.cur(), Core.sec(id))", l), f"{tag}: finished before, stays finished with 40 XP, nothing old comes back {seen or ''}")
        # half-way: only what is new is asked, the old points stay
        first = next(k for k in s['stops'] if k['id'] not in old); opened(c, l, {'pos': s['lv']['dur'] - 9, 'stops': dict(old)}); pg.wait_for_timeout(300)
        ok(abs(at() - T[first['id']]) < .2 and (first['look']['t'] if (first.get('look') or {}).get('first') else first['q']['prompt'])[:20] in pg.inner_text('.qlayer') if not first.get('clip') else pg.locator('.qlayer video').count() == 1, f"{tag}: half-way before, only the new question is asked: {first['q']['prompt'][:50]}")
    # words on the picture
    s = sec(28, '6.7'); opened(28, '6.7'); note = pg.locator('.player .fnote'); play(20); pg.wait_for_timeout(300); a = note.is_visible(); play(26); pg.wait_for_timeout(400); t = note.inner_text() if note.is_visible() else ''
    if SHOTS: pg.locator('.pwrap').screenshot(path=f"{SHOTS}/lan{'-phone' if phone else ''}.png")
    play(51.5); pg.wait_for_selector('.qlayer .stop', timeout=6000); q = pg.inner_text('.qlayer')
    ok(not a and t == s['fnotes'][0]['t'] and 'where does Lan live' in q and not note.is_visible() and not pg.locator('.rdover, #book').count(), f'ESL 8 6.7: {t!r} before the question, gone when it is asked, the reading was not opened')
    s = sec(22, '4.5'); opened(22, '4.5', {'completed': True, 'stops': {}}); play(s['lv']['captions'][-1][0] - 2); pg.wait_for_timeout(500); a = note.inner_text() if note.is_visible() else ''; play(s['lv']['captions'][-1][0] + .5); pg.wait_for_timeout(500); t = note.inner_text() if note.is_visible() else ''
    if SHOTS: pg.locator('.pwrap').screenshot(path=f"{SHOTS}/end{'-phone' if phone else ''}.png")
    ok(a == t == '' and s['lv']['captions'][-1][1].endswith('practice lesson 4.5 on Camday.'), f'the repaired film says the key point and the number itself ("{s["lv"]["captions"][-1][1]}"): no line lies over it ({a!r}, {t!r})')   # films that still name another lesson: e2e_film_cards.py
    # every line stands at its own height of the film, also when the same words come a second time and in full screen, where the film is smaller than its box (LINE-PLACE-01)
    s = sec(17, '4.3'); opened(17, '4.3', {'completed': True, 'stops': {}}); bad = []
    for full in (False, True):
        if full:   # as on an iPhone, where the browser has no full screen for a page: the page makes its own, and it fills the screen (FAKE-FULL-01)
            pg.evaluate("() => { Element.prototype.requestFullscreen = Element.prototype.webkitRequestFullscreen = undefined; }"); pg.click('.pwrap [aria-label="Full screen"]'); pg.wait_for_timeout(300)
            r = pg.evaluate("(() => { const r = document.querySelector('.pwrap').getBoundingClientRect(), x = document.querySelector('.pwrap [aria-label=\"Exit full screen\"]').getBoundingClientRect(); return [r.left, r.top, r.right - innerWidth, r.bottom - innerHeight, x.bottom <= innerHeight && x.top > 0]; })()")
            if any(abs(z) > 1 for z in r[:4]) or not r[4]: bad.append(('the full screen of the page does not fill the screen', r))
        for n in s['fnotes']:
            play(n['from'] + .5)
            try: pg.wait_for_function("([t, y]) => { const v = document.querySelector('.player video').getBoundingClientRect(), n = document.querySelector('.player .fnote'), r = n.getBoundingClientRect(), h = Math.min(v.height, v.width * 9 / 16); return n.textContent === t && r.height > 0 && r.height / h < .18 && Math.abs((r.top + r.height / 2 - v.top - (v.height - h) / 2) / h * 100 - y) < 1; }", arg=[n['t'], n.get('y', 65)], timeout=3500)
            except Exception: bad.append((full, n['from'], n.get('y')))
    ok(not bad and len({n['t'] for n in s['fnotes']}) < len(s['fnotes']), f"Maths 7 4.3: {len(s['fnotes'])} lines at their height, in the page and in full screen {bad or ''}")
    ok(pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), 'nothing is wider than the screen'); ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
