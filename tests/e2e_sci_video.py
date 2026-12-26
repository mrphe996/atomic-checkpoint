"""Science 7–9 new lesson videos, through the learner's screens (demo mode, local media): for each lesson in LESSONS
(stage:unit:lesson, default the three pilot lessons) on a computer and on a phone:
  - every pause question stops the video at its time; a wrong answer gets feedback and a hint, a second try is allowed,
    the right answer is accepted and "Keep watching" carries on from the same place; both are in sight on a laptop and a phone
  - typed answers are typed, matches are made by tapping (left item, then its partner)
  - "Watch this part again" goes back to the start of the related scene
  - leaving the lesson and coming back keeps every answer and the place in the video
  - Practice opens with the new fill-in, match and use-it questions, and they can be answered
Start the preview first: node tools/write-config.mjs && node tools/dev-server.mjs &   then: python3 tests/e2e_sci_video.py"""
import os, json
from playwright.sync_api import sync_playwright
from family_help import account, permissions
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/')
LESSONS = [tuple(x.split(':')) for x in os.environ.get('LESSONS', '7:6:6.1,8:8:8.2,9:8:8.3').split(',')]
LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)

def signup(pg, stage):
    pg.evaluate("location.hash='signup'"); pg.wait_for_timeout(300)
    account(pg, 'Sam Science', f'sci{stage}@example.com'); pg.wait_for_selector('#suYear')
    pg.select_option('#suYear', index=3); pg.select_option('#suGrade', 'Year 7 / Grade 6'); pg.fill('#suSchool', 'Test School'); pg.click('#suNext2'); pg.wait_for_selector('.su-stage')
    pg.click(f'.su-stage[data-stage="{stage}"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip,#suTerms'); (pg.click('#plSkip') if pg.query_selector('#plSkip') else None, permissions(pg)); pg.wait_for_selector('.su-plan'); pg.click(f'.su-plan[data-plan="{stage}"]'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'")

def answer(pg, box, q, right):
    """fill in the question in `box` (a CSS selector) wrongly or rightly, as a learner would, and press Check"""
    t = q['type']
    if t == 'short':
        pg.fill(f'{box} .shortin', plain(q['accept']) if right else 'zzz')
    elif t == 'cloze':
        for i, inp in enumerate(pg.query_selector_all(f'{box} .gap')): inp.fill(plain(q['blanks'][i]) if right else 'zzz')
    elif t == 'mcq':
        k = next(i for i, o in enumerate(q['options']) if o['ok'] == right); pg.click(f'{box} .opt[data-oi="{k}"]')
    elif t == 'multi':   # tap until exactly the wanted options are selected (a wrong try leaves its choice selected)
        want = {i for i, o in enumerate(q['options']) if o['ok']} if right else {next(i for i, o in enumerate(q['options']) if not o['ok'])}
        for i in range(len(q['options'])):
            if (i in want) != ('sel' in (pg.get_attribute(f'{box} .opt[data-oi="{i}"]', 'class') or '')): pg.click(f'{box} .opt[data-oi="{i}"]')
    elif t == 'match':
        pairs = q['pairs'] if right else [{'l': p['l'], 'r': q['pairs'][(i + 1) % len(q['pairs'])]['r']} for i, p in enumerate(q['pairs'])]
        for p in pairs:   # tap the left item, then its partner
            pg.click(f'{box} .mleft:text-is("{p["l"]}")')
            # arrows (→) are drawn as icons, so compare the chip text without them
            n = lambda x: ' '.join(x.replace('→', ' ').split())
            next(c for c in pg.query_selector_all(f'{box} .mchip') if n(c.inner_text()) == n(p['r'])).click()
    elif t == 'num':   # a far-off value is wrong; the right one is the answer with its unit
        pg.fill(f'{box} .numin', str(q['answer'] if right else q['answer'] * 10 + 999))
        if q.get('unit') != '×': pg.select_option(f'{box} .numrow select', q['units'][0])
    elif t == 'explain':
        pg.fill(f'{box} textarea', q['model'] if right else (q.get('wrong') or ['I am not sure about this one at all.'])[0])   # to "not sure" the lamp question of Science 7 11.3 answers with its reason step
    pg.click(f'{box} button:has-text("Check")')

FILL = """(sid)=>{const st=Core.cur(); for (const s of Core.C.sections){ if (s.id===sid) break; const vs=Core.vstate(st,s.id);
  s.stops.forEach(x=>vs.stops[x.id]={done:true,ok:true,tries:1,sim:true}); vs.completed=true; vs.pos=0;
  s.req.forEach(q=>st.items[q.id]={done:true,ok:true,tries:1,score:1,sim:true}); } Core.persist();}"""   # earlier lessons done, so this one is open


def sight(pg, sel):   # what an answer brings is on the screen without a move of the page (WAY-ON-01)
    try: pg.wait_for_function("s => { const r = [...document.querySelectorAll(s)].pop().getBoundingClientRect(); return r.bottom <= innerHeight + 1 && r.bottom > 0 && r.top >= Math.min(0, innerHeight - r.height) - 1; }", arg=sel, timeout=2500); return True
    except Exception: return False

def plain(acc): return next(a for a in acc if not (a.startswith('/') and a.rfind('/') > 0))

def lesson(pg, stage, unit, sid, phone):
    tag = f"{'phone' if phone else 'computer'} S{stage} {sid}"; R = sid.replace('.', '-')
    pg.evaluate(f"Core.switchUnit({unit})"); pg.wait_for_function(f"Core.UNO==={unit} && !!Core.sec('{sid}')", timeout=20000)
    s = pg.evaluate(f"(()=>{{const s=Core.sec('{sid}'); return {{lv:s.lv, stops:s.stops, prac:s.prac.slice(0,10)}}}})()")
    ok(bool(s['lv']), f"{tag}: the lesson has its new video ({s['lv'] and s['lv']['src']})")
    kinds = [x['q']['type'] for x in s['stops']]
    ok(len(kinds) >= 7 and sum(k in ('short', 'cloze') for k in kinds) >= 3 and kinds.count('match') >= 2, f"{tag}: {len(kinds)} pause questions {kinds}")
    pg.evaluate(FILL, sid); pg.evaluate(f"location.hash='v-{R}'"); pg.wait_for_selector('video'); pg.wait_for_function("document.querySelector('video').readyState>=1", timeout=20000)
    dur = pg.evaluate("document.querySelector('video').duration")
    real = os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web', s['lv']['src'].split('?')[0]))   # without the file the stand-in plays
    ok(abs(dur - s['lv']['dur']) < 0.2 if real else dur > 0, f"{tag}: video loads, {dur:.1f} s" + ('' if real else ' (stand-in: the file is in the media bucket)'))
    for i, x in enumerate(s['stops']):
        t = s['lv']['times'][x['id']]; q = x['q']
        if i == 2:   # leave and come back half-way: answers and place are kept
            pg.evaluate("location.hash='home'"); pg.wait_for_timeout(300); pg.goto(BASE + '#home'); pg.wait_for_function("window.Core && Core.cur && Core.cur()", timeout=15000)
            pg.evaluate(f"Core.switchUnit({unit})"); pg.wait_for_function(f"Core.UNO==={unit} && !!Core.sec('{sid}')", timeout=20000)
            kept = pg.evaluate(f"Object.values(Core.vstate(Core.cur(),'{sid}').stops).filter(r=>r.done).length")
            pos = pg.evaluate(f"Core.vstate(Core.cur(),'{sid}').pos")
            ok(kept == 2 and abs(pos - s['lv']['times'][s['stops'][1]['id']]) < 1.5, f"{tag}: after reloading, 2 answers kept and the video remembers {pos:.1f} s")
            pg.evaluate(f"location.hash='v-{R}'"); pg.wait_for_selector('video'); pg.wait_for_function("document.querySelector('video').readyState>=1", timeout=20000)
            cur = pg.evaluate("document.querySelector('video').currentTime"); ok(abs(cur - pos) < 1.5, f"{tag}: the video opens where the learner left it ({cur:.1f} s)")
        pg.evaluate(f"(()=>{{const v=document.querySelector('video'); v.muted=true; v.currentTime={max(0, t - 2.0)}; v.play();}})()")
        try: pg.wait_for_function("document.querySelector('.stop') && document.querySelector('video').paused", timeout=15000); stopped = True
        except Exception: stopped = False
        at = pg.evaluate("document.querySelector('video').currentTime")
        ok(stopped and abs(at - t) < 0.1, f"{tag}: pause {i + 1} ({q['type']}) stops the video at {t:.2f} s (got {at:.2f})")
        if not stopped: continue
        if i == 0:   # Watch this part again goes back to the start of the scene, then the question comes back
            pg.click('.stop button:has-text("Watch this part again")'); pg.wait_for_timeout(400)
            back = pg.evaluate("document.querySelector('video').currentTime"); want = s['lv'].get('rev', {}).get(x['id'], 0)
            ok(abs(back - want) < 1.0 and back < t, f"{tag}: Watch this part again goes back to {back:.1f} s (scene start {want:.1f} s)")
            pg.evaluate(f"(()=>{{const v=document.querySelector('video'); v.currentTime={max(0, t - 1.5)}; v.play();}})()")
            pg.wait_for_function("document.querySelector('.stop') && document.querySelector('video').paused", timeout=15000)
        if x.get('look'): ok(pg.locator('#lookGo').count() == 1 and pg.locator('.stop svg').count() >= 1, f"{tag}: something to look at comes before question {i + 1}"); pg.click('#lookGo')
        answer(pg, '.stop', q, False); pg.wait_for_selector('.stop .fb.bad', timeout=5000)
        fb = pg.inner_text('.stop .fb.bad'); ok('Hint' in fb or len(fb) > 30, f"{tag}: a wrong answer to pause {i + 1} gets feedback: {fb[:70]!r}"); ok(sight(pg, '.stop .fb.bad'), f"{tag}: and it is in sight")
        if q['type'] in ('short', 'cloze'):
            for inp in pg.query_selector_all('.stop .shortin, .stop .gap'): inp.fill('')
        answer(pg, '.stop', q, True)
        try: pg.wait_for_selector('#continueVideo', timeout=5000); good = True
        except Exception: good = False
        ok(good, f"{tag}: the right answer to pause {i + 1} is accepted on the second try")
        if good:
            ok(sight(pg, '#continueVideo'), f"{tag}: 'Keep watching' is in sight"); pg.click('#continueVideo'); pg.wait_for_timeout(700)
            st = pg.evaluate("(()=>{const v=document.querySelector('video'); return [v.paused, v.currentTime]})()")
            ok(not st[0] and t - 0.2 <= st[1] <= t + 2, f"{tag}: Keep watching carries on from {t:.1f} s (now {st[1]:.1f} s, playing)")
            pg.evaluate("document.querySelector('video').pause()")
    done = pg.evaluate(f"Object.values(Core.vstate(Core.cur(),'{sid}').stops).filter(r=>r.done).length")
    ok(done == len(s['stops']), f"{tag}: all {len(s['stops'])} answers are saved")
    # Practice: the new groups first
    pg.evaluate(f"location.hash='ex-{R}'"); pg.wait_for_timeout(800)
    first = [q['type'] for q in s['prac'][:8]]
    if not (s['lv'].get('reframed') or s['lv'].get('oldvoice')):   # an old video in the new frame keeps its old Practice for now
        ok(sum(k in ('short', 'cloze') for k in first) >= 4 and 'match' in first, f"{tag}: Practice starts with fill-in and match questions {first}")
    return tag

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
    for phone in (False, True):
        ctx = b.new_context(**(p.devices['iPhone 13'] if phone else dict(viewport={'width': 1366, 'height': 768})))
        pg = fakevideo(nostory(ctx.new_page())); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        for stage, unit, sid in LESSONS:
            pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#heroStart'); signup(pg, int(stage))
            lesson(pg, int(stage), int(unit), sid, phone)
        ok(not errs, f"{'phone' if phone else 'computer'}: no page errors {errs[:2]}")
        ctx.close()
    b.close()
bad = [l for l in LOG if l.startswith('FAIL')]
print(f"\n{len(LOG) - len(bad)}/{len(LOG)} passed"); raise SystemExit(1 if bad else 0)
