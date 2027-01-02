"""Every Science unit experiment played to its end on the real page: a learner needs it to be allowed into the Unit Test (XP-HOLD-01, XP-REACH-01, XP-PANEL-01, 25 Dec 2026).
The bench itself gives the next move (its own "Show me" hint: from, to); the test only makes the move and looks what happens.
  tap   phone, touch: tap the thing, then tap the place where it goes          side   the same on a phone held sideways (every sixth unit, or the units you name)
  key   computer: Tab, Enter and the arrow keys only                           drag   phone: the finger carries the thing
  old   tap, but the click of a touch that comes to another part of the bench than the finger went down on has no count, as in Chromium 143 (XP-CLICK-01; every sixth unit, Science 7 Unit 14 among them)
Fails when a goal cannot be reached, a thing leaves its place while it is held, a thing or a place cannot be hit or has no name, Tab never gets there, or the page throws an error.
Start the preview first: node tools/write-config.mjs && node tools/dev-server.mjs &   then: python3 tests/e2e_exp.py [tap] [side] [key] [old] [drag] [s7u05 ...]   (default: tap, side, key and old, all 78; PAGES=3 at once in one browser)"""
import asyncio, math, os, re, sys, time
from playwright.async_api import async_playwright
from _nostory import JS as NOSTORY
BASE = os.environ.get('BASE', 'http://localhost:8765/'); ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
MODES = [a for a in sys.argv[1:] if a in ('tap', 'side', 'key', 'old', 'drag')] or ['tap', 'side', 'key', 'old']; ONLY = [a for a in sys.argv[1:] if re.fullmatch(r's\du\d\d', a)]
UNITS = ONLY or [f's{s}u{u:02d}' for s in range(1, 10) for u in range(1, (14 if s >= 7 else 6) + 1)]
SIGNUP = re.search(r'^SIGNUP = "(.*)"$', open(os.path.join(ROOT, 'tests/e2e_redo.py')).read(), re.M).group(1).replace('redo@', 'xp@')
POINT = {'s7u02', 's7u06', 's7u11', 's7u14', 's8u04', 's8u05', 's8u14'}   # one wide place, and the point inside it counts
FAST = {'s6u01': 2, 's7u06': 1, 's8u02': 1}   # the page's clock runs 6 times as fast, except where the learner has to keep time
INIT = NOSTORY + """;(() => { let F = 1, v = 0, r = 0; const now = performance.now.bind(performance), raf = requestAnimationFrame.bind(window), later = setTimeout.bind(window), t = () => v + (now() - r) * F;
  window.__fast = f => { v = t(); r = now(); F = f; }; performance.now = t; window.requestAnimationFrame = f => raf(() => f(t())); window.setTimeout = (f, ms, ...a) => later(f, (ms || 0) / F, ...a);
  const wait = () => { if (!window.CamExp) return later(wait, 5); const add = CamExp.add; CamExp.add = (id, def) => { const b = def.build; def.build = (el, api) => { window.__def = def; return window.__inst = b(el, api) || {}; }; add(id, def); }; }; wait();
  window.X = { svg: () => document.querySelector('.xp-bench svg'), held: () => { const h = document.querySelector('.xp-hold'); return h && h.getAttribute('aria-label'); }, ok: () => document.querySelectorAll('.xp-missions li.ok').length, msg: () => document.querySelector('.xp-msg').textContent,
    at: p => { const s = X.svg(), q = s.createSVGPoint(); q.x = p[0]; q.y = p[1]; const r = q.matrixTransform(s.getScreenCTM()); return [r.x, r.y]; },
    part: q => { const e = document.elementFromPoint(q[0], q[1]); return e && e.closest('.xp-bench .xp-tap, .xp-bench .xp-spot, .xp-bench [role=button]'); },
    mid: e => { const r = e.getBoundingClientRect(), b = X.svg().getBoundingClientRect(); return [r.x + r.width / 2 - b.x, r.y + r.height / 2 - b.y]; }, spot: p => [...document.querySelectorAll('.xp-spot')].find(a => ['x', 'y'].every((k, i) => p[i] >= +a.getAttribute(k) && p[i] <= +a.getAttribute(k) + +a.getAttribute(i ? 'height' : 'width'))),
    near: q => { const far = g => { const r = g.getBoundingClientRect(); return r.width ? Math.hypot(Math.max(r.left - q[0], 0, q[0] - r.right), Math.max(r.top - q[1], 0, q[1] - r.bottom)) : 99; }; return X.part(q) || [...document.querySelectorAll('.xp-bench .xp-tap')].filter(g => far(g) < 12).sort((a, b) => far(a) - far(b))[0]; },   // what a finger gets there
    step: () => { if (!X.svg()) return (Core.cur().exp || {}).done ? { over: true } : { fault: 'the bench is gone' }; const i = [...document.querySelectorAll('.xp-missions li')].findIndex(l => l.classList.contains('cur')); if (i < 0) return { over: true }; let h = null; try { h = __inst.hint(__def.missions[i].id); } catch (e) { return { fault: String(e) }; } if (!h) return {};
      const a = h.from && X.at(h.from), b = h.to && X.at(h.to), t = window.__t = a && X.near(a); return { goal: __def.missions[i].id, key: JSON.stringify([h.say, X.msg(), X.svg().textContent, document.querySelector('.xp-side').textContent]), say: h.say, from: h.from, to: h.to, a, b, label: t && t.getAttribute('aria-label'), role: t && t.getAttribute('role'), thing: !!t && /^translate/.test(t.getAttribute('transform') || '') }; },
    still: () => new Promise(res => { let k = '', n = 0, t = 0; const f = () => { if (!X.svg()) return res(); const q = X.msg() + X.ok() + [...document.querySelectorAll('.xp-bench .xp-tap')].map(g => g.getAttribute('transform')).join(); n = q === k ? n + 1 : 0; k = q; if (n > 5 || ++t > 130) res(); else raf(f); }; f(); }) }; })()"""
OLD = """;(() => { let on = null; addEventListener('pointerdown', e => { if (e.isTrusted) on = e.target; }, true); addEventListener('click', e => { if (!e.isTrusted || on.contains(e.target)) return; e.stopImmediatePropagation();
  e.target.dispatchEvent(new PointerEvent('click', { bubbles: true, cancelable: true, clientX: e.clientX, clientY: e.clientY, pointerType: 'touch', detail: 0 })); }, true); })()"""
async def play(pg, touch, mode, k):
    """plays one experiment; None = every goal reached, otherwise what went wrong"""
    say = lambda s: f"{s['goal']}: {s['say']}"; faults = []; last, same, empty, jumps, again, once, KEY = None, 0, 0, 0, {}, set(), pg.keyboard
    await pg.evaluate("async ([s, u]) => { __fast(1); location.hash = '#home'; if (Core.STAGE !== s) await Core.switchStage(s); await Core.switchUnit(u); delete Core.cur().exp; window.__inst = null; }", [int(k[1]), int(k[3:])])
    await pg.wait_for_timeout(60); await pg.evaluate("location.hash = '#xp'"); await pg.click('.xp-intro .btn.primary'); await pg.wait_for_function('window.__inst && X.svg()')
    await pg.evaluate("document.querySelector('.xp-bench').scrollIntoView({ block: 'center', behavior: 'instant' })"); await pg.evaluate(f"__fast({FAST.get(k, 6)})")
    async def tap(p): await (pg.touchscreen.tap(*p) if mode != 'key' else pg.mouse.click(*p))
    async def until(js, ms=2000):   # the browser sends the click of a tap a moment later
        try: await pg.wait_for_function(js, timeout=ms)
        except Exception: pass
    async def drag(a, b):
        async def ev(kind, p=None): await touch.send('Input.dispatchTouchEvent', {'type': kind, 'touchPoints': [{'x': p[0], 'y': p[1]}] if p else []})
        await ev('touchStart', a)
        for i in range(1, 9): await ev('touchMove', [a[0] + (b[0] - a[0]) * i / 8, a[1] + (b[1] - a[1]) * i / 8])
        await ev('touchEnd')
    async def tab_to(js, arg=None, most=140):
        if not await pg.evaluate('([js, arg]) => { window.__want = (0, eval)(js)(arg); return !!__want; }', [js, arg]): return False
        for i in range(most):
            on = await pg.evaluate("[document.activeElement === __want, !!document.activeElement.closest('.xp')]")
            if on[0]: return True
            if not on[1]: await pg.evaluate("[...document.querySelectorAll('.xp-tools .btn')].pop().focus()")   # the last button above the bench
            await KEY.press('Tab')
        return False
    async def pulse(beat):   # one tap or one Enter on every beat, ten seconds long
        up, end = False, time.time() + 11
        while time.time() < end and await pg.evaluate("X.svg().textContent.includes('Counting')"):
            r = float(await pg.evaluate("document.querySelector('.xp-wr').getAttribute('r')"))
            if r > 17 and not up: await beat()
            up = r > 17 or up and r >= 14
    t0 = time.time()
    while time.time() - t0 < 170:
        s = await pg.evaluate('X.step()')
        if s.get('over'): return '; '.join(faults) or None
        if s.get('fault') or not s.get('say'):   # between two moves
            empty += 1; await pg.wait_for_timeout(80)
            if empty < 60: continue
            return f"no next move: {s.get('fault')} | {await pg.evaluate('X.msg()')}"
        same = same + 1 if s['key'] == last else 0; last = s['key']
        if same > 14: return '; '.join(faults + [f"stuck at {say(s)} | {await pg.evaluate('X.msg()')}"])
        if same > 1: await pg.wait_for_timeout(60 * same)
        if s['from'] is None:   # a button beside the bench
            if mode == 'key' and not await tab_to("() => document.querySelector('.xp-side .btn.primary')"): return 'Tab never gets to the button beside the bench'
            await (KEY.press('Enter') if mode == 'key' else pg.tap('.xp-side .btn.primary')); continue
        if not s['label']:   # still on its way, or the next panel is not there yet
            empty += 1; await pg.wait_for_timeout(80)
            if empty < 30: continue
            return f'nothing to tap where the hand points: {say(s)}'
        empty = 0
        moving = s['to'] and math.dist(s['from'], s['to']) > 3
        if mode != 'key':
            if 'every time it pulses' in s['say']: await pulse(lambda: tap(s['a'])); continue
            if not moving: await tap(s['a']); await pg.evaluate('X.still()'); continue
            if s['role'] == 'slider' or mode == 'drag': await drag(s['a'], s['b']); await pg.evaluate('X.still()'); continue
            before = await pg.evaluate('X.mid(__t)'); await tap(s['a']); await until('X.held()', 400); after = await pg.evaluate('X.mid(__t)')
            if math.dist(before, after) > 6 and await pg.evaluate('X.held()'):   # once: it was still on its way home
                jumps += 1
                if jumps > 2: return f"the {s['label']} leaves its place when it is held: {[round(v) for v in before + after]}"
                await pg.evaluate('X.still()'); continue
            jumps = 0
            if await pg.evaluate('X.held()') != s['label']: await pg.evaluate('X.still()'); continue   # used at once (a proton), or busy
            if not await pg.evaluate("p => X.part(p) && X.part(p).matches('.xp-spot')", s['b']): return f'no place to tap: {say(s)}'
            names = await pg.evaluate("[...document.querySelectorAll('.xp-spot')].map(a => a.getAttribute('aria-label'))")
            if len(set(names)) < len(names) or not all(names): faults.append(f"places without a name of their own for the {s['label']}: {names}")
            was = await pg.evaluate('X.ok()')
            if s['label'] not in once:   # a second tap on the thing itself: it is put down where it was, and nothing is reached (XP-MIDDLE-01, 26 Dec 2026)
                once.add(s['label']); low = await pg.evaluate('Math.min(12, __t.getBoundingClientRect().height * .25)'); await tap([s['a'][0] + low, s['a'][1] + low]); await until('!X.held()'); await pg.evaluate('X.still()'); now = await pg.evaluate('X.mid(__t)')
                if await pg.evaluate('X.ok()') > was or math.dist(before, now) > 3: return f"two taps on the {s['label']} are not nothing: {[round(v) for v in before + now]} | {await pg.evaluate('X.msg()')}"
                continue
            if (s['label'], s['goal']) not in once:   # and both taps a finger's width under it, where the first one still picks it up (26 Dec: a lunar eclipse from two taps under the Moon)
                once.add((s['label'], s['goal'])); await tap(s['a']); await until('!X.held()'); await pg.evaluate('X.still()'); under = await pg.evaluate("() => { const r = __t.getBoundingClientRect(), p = [r.x + r.width / 2, r.bottom + 8]; return !X.part(p) && X.near(p) === __t && p; }")
                if under:
                    before = await pg.evaluate('X.mid(__t)'); await tap(under); await until('X.held()', 400); await tap(under); await until('!X.held()'); await pg.evaluate('X.still()'); now = await pg.evaluate('X.mid(__t)')
                    if await pg.evaluate('X.ok()') > was or math.dist(before, now) > 3: return f"two taps under the {s['label']} are not nothing: {[round(v) for v in before + now]} | {await pg.evaluate('X.msg()')}"
                continue
            if k in POINT and s['goal'] not in once and await pg.evaluate("p => { const a = X.spot(p), n = q => +a.getAttribute(q); return Math.hypot(n('x') + n('width') / 2 - p[0], n('y') + n('height') / 2 - p[1]) > 40; }", s['to']):   # where in the place counts, its middle is not the answer: chosen without a finger, as a screen reader does
                once.add(s['goal']); await pg.evaluate("p => X.spot(p).dispatchEvent(new MouseEvent('click', { bubbles: true }))", s['to']); await until('!X.held()'); await pg.evaluate('X.still()')
                if await pg.evaluate('X.ok()') > was: return f"the middle of the place reaches a goal, the hand points elsewhere: {say(s)}"
                continue
            await tap(s['b']); await until('!X.held()'); await pg.evaluate('X.still()'); continue
        # keys only
        if s['label'] == 'daisy' and await pg.evaluate("document.activeElement.getAttribute('aria-label')") == 'daisy': await KEY.press('Enter'); continue
        if s['label'].endswith(' moth'): await pg.wait_for_timeout(200); continue   # the goals are reached without a catch
        if not await tab_to("() => __t.getAttribute('aria-label') === 'daisy' ? document.querySelector('.xp [aria-label=daisy][tabindex=\"0\"]') : __t"): return f"Tab never gets to the {s['label']}: {say(s)}"   # one daisy of the frame is in the way of Tab, and another may lie on top of it
        if 'every time it pulses' in s['say']: await pulse(lambda: KEY.press('Enter')); continue
        pos = "() => (__want.getAttribute('transform').match(/-?[\\d.]+/g) || []).slice(0, 2).map(Number)"
        if s['role'] == 'slider':
            if s['label'].startswith('handle'):
                for _ in range(4): await KEY.press('ArrowDown' if s['to'][1] > s['from'][1] else 'ArrowUp')
            else:
                for _ in range(130):
                    a = (await pg.evaluate(pos))[0]; way = s['to'][0] - a
                    if abs(way) < 1.5: break
                    await KEY.press('ArrowRight' if way > 0 else 'ArrowLeft'); b = (await pg.evaluate(pos))[0]
                    if b == a or abs(s['to'][0] - b) >= abs(way): break
            await pg.evaluate('X.still()'); continue
        p0 = await pg.evaluate(pos) if moving else None; await KEY.press('Enter'); await pg.wait_for_timeout(20)
        if not moving or await pg.evaluate('X.held()') != s['label']: await pg.evaluate('X.still()'); continue
        if not await tab_to('p => X.spot(p)', s['to'], 14): return f'Tab never gets to the place: {say(s)}'
        n = again[s['say']] = again.get(s['say'], 0) + 1
        if n > 1:   # the middle of the place was not right: the arrow keys bring it to the point
            now = await pg.evaluate("() => document.querySelector('.xp-hold').getAttribute('transform').match(/-?[\\d.]+/g).slice(0, 2).map(Number)")
            for i, (less, more) in enumerate((('ArrowLeft', 'ArrowRight'), ('ArrowUp', 'ArrowDown'))):
                d = p0[i] + s['to'][i] - s['from'][i] - now[i]
                for _ in range(round(abs(d) / 5)): await KEY.press(more if d > 0 else less)
        await KEY.press('Enter'); await pg.evaluate('X.still()')
    return '; '.join(faults + ['time over'])
async def main():
    bad = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--mute-audio'])
        async def worker(todo):
            phone = mode != 'key'; x = await b.new_context(viewport=dict(zip(('width', 'height'), {'key': (1280, 900), 'side': (667, 375)}.get(mode, (390, 844)))), is_mobile=phone, has_touch=phone); pg = await x.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); await pg.add_init_script(INIT + (OLD if mode == 'old' else ''))
            await pg.goto(BASE + '?reset=1'); await pg.wait_for_function('window.Backend && window.Core && window.CamExp && window.StudyCore'); await pg.evaluate(SIGNUP); await pg.wait_for_timeout(1200); touch = await x.new_cdp_session(pg)
            while todo:
                k = todo.pop(0); errs.clear(); t = time.time()
                try: why = await play(pg, touch, mode, k)
                except Exception as e: why = 'the test could not go on: ' + str(e).split('\n')[0]
                if errs: why = '; '.join(filter(None, [why, f'page error {errs[0]}']))
                if why: bad.append(k); print(f'FAIL  {mode} {k}: {why}', flush=True)
                elif os.environ.get('V'): print(f'      {mode} {k} {time.time() - t:.0f} s', flush=True)
            await x.close()
        for mode in MODES:
            n, t, all_ = len(bad), time.time(), UNITS if ONLY else {'side': UNITS[::6], 'old': UNITS[1::6]}.get(mode, UNITS); todo = list(all_); await asyncio.gather(*(worker(todo) for _ in range(int(os.environ.get('PAGES', 3))))); n = len(all_) - len(bad) + n
            print(f"{'PASS' if n == len(all_) else 'FAIL'}  {mode}: {n} of {len(all_)} experiments played to the end ({time.time() - t:.0f} s)", flush=True)
        await b.close()
    raise SystemExit(1 if bad else 0)
asyncio.run(main())
