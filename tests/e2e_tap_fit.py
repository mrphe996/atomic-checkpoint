"""Maths and Science Stages 1-2 on a phone: every Practice and Unit Test question of the tap room fits the screen (question, picture and all answers visible, no word cut).
Usage: python3 tests/e2e_tap_fit.py [course ...]   (default 1 2 11 12; needs a server on web/; SIZE=390x844)"""
import glob, json, os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); W, H = map(int, os.environ.get('SIZE', '390x844').split('x')); ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
assert 'rotate(' not in open(os.path.join(ROOT, 'web/art-y1.js')).read(), 'art-y1.js: a rotate about a point is moved by the page (.art *{transform-box:fill-box}); write the coordinates'
courses = [int(a) for a in sys.argv[1:]] or [1, 2, 11, 12]; bad = []; n = 0
JS = """async ([qs, subject]) => { Core.C.unit.subject = subject; const out = [], room = document.createElement('div'); room.className = 'tp-room'; const inner = document.createElement('div'); inner.className = 'tp-in'; room.append(inner); document.body.append(room);
  const T = CamTap.run(inner, qs, { rec: () => ({}), seen: () => ({}), save() { }, back() { } }); inner.querySelector('.tp-play').click();
  for (let i = 0; i < qs.length; i++) { if (i) { room.querySelectorAll('.tp-nav .qn')[i].click(); } await new Promise(r => setTimeout(r, 12));
    const why = [], q = inner.querySelector('.tp-q'); if (!q) { out.push([qs[i].id, 'not drawn']); continue; }
    const vh = innerHeight, nav = room.querySelector('.tp-nav').getBoundingClientRect().top;
    q.querySelectorAll('.opt').forEach(b => { const r = b.getBoundingClientRect(); if (r.height < 44) why.push(`answer ${Math.round(r.height)} px high`); if (r.bottom > nav + 2 || r.bottom > vh) why.push('answer below the screen'); if (r.right > innerWidth + 1) why.push('answer too wide'); if (b.scrollWidth > b.clientWidth + 2 || b.scrollHeight > b.clientHeight + 2) why.push('answer text cut: ' + b.textContent); 
      const l = b.querySelector('.optl'), g = document.createRange(), x = [...b.childNodes].find(n => n.nodeType === 3); if (l && x) { g.selectNodeContents(x); const a = l.getBoundingClientRect(); if ([...g.getClientRects()].some(t => t.left < a.right - 1 && t.right > a.left && t.top < a.bottom - 2 && t.bottom > a.top + 2)) why.push('the letter covers the answer: ' + x.nodeValue); } });
    const w = q.querySelector('.tp-words'), wr = w.getBoundingClientRect(); if (w.scrollWidth > w.clientWidth + 2 || wr.right > innerWidth + 1) why.push('question text cut'); if (wr.top < 0) why.push('question above the screen');
    const f = q.querySelector('.tp-fig'); if (f) { const s = f.querySelector('svg'); if (!s) why.push('picture missing'); else { const r = s.getBoundingClientRect(); if (r.height < 40 || r.width < 60) why.push(`picture ${Math.round(r.width)} x ${Math.round(r.height)} px`); if (r.bottom > q.querySelector('.opts').getBoundingClientRect().top + 2) why.push('picture over the answers'); } }
    if (/@[a-z]{3,}/.test(q.textContent)) why.push('@name left on screen');
    if (why.length) out.push([qs[i].id, [...new Set(why)].join('; ')]); }
  T.stop(); room.remove(); return out; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(1200); pg.wait_for_function('window.CamTap && window.QE')
    pg.evaluate("window.Sfx && Sfx.set(false)")
    for c in courses:
        for f in sorted(glob.glob(os.path.join(ROOT, f'web/content/stage{c}-unit*.json'))):
            u = json.load(open(f)); qs = [q for s in u['sections'] for k in ('req', 'prac', 'adv') for q in s[k]] + [q for k in 'AB' for q in u['tests'][k]]; n += len(qs)
            bad += [(os.path.basename(f)[:-5], *x) for x in pg.evaluate(JS, [qs, u['unit']['subject']])]
    b.close()
for x in bad: print('FAIL', *x)
print(f'{n - len(bad)}/{n} questions fit {W} x {H}; page errors: {errs[:3]}'); raise SystemExit(1 if bad or errs else 0)
