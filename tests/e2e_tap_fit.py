"""Stages 1-2 of the three subjects on a phone and a tablet (upright and on its side): every Practice and Unit Test question of the tap room fits the screen (question, picture and all answers visible, no word cut).
English: Practice and the grammar round, with the line that a visitor reads when a recording does not come (TAP-UPRIGHT-01: all 1,092 picture questions of listening and reading had an answer below the edge of an upright tablet).
Usage: python3 tests/e2e_tap_fit.py [course ...]   (default 1 2 11 12 21 22; needs a server on web/; SIZE=390x844 for one size)"""
import glob, json, os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); SIZES = os.environ.get('SIZE', '390x844,768x1024,1024x720').split(','); ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
assert 'rotate(' not in open(os.path.join(ROOT, 'web/art-y1.js')).read(), 'art-y1.js: a rotate about a point is moved by the page (.art *{transform-box:fill-box}); write the coordinates'
courses = [int(a) for a in sys.argv[1:]] or [1, 2, 11, 12, 21, 22]; bad = []; n = 0
JS = """async ([qs, subject, tests, stage]) => { HTMLMediaElement.prototype.play = () => Promise.reject(new DOMException('', 'NotAllowedError')); Core.C.unit.subject = subject; const out = [], room = document.createElement('div'); room.className = 'tp-room'; const inner = document.createElement('div'); inner.className = 'tp-in'; room.append(inner); document.body.append(room);
  // every @name of a figure is a drawing on the screen, not a word, a number or an empty cell
  const drawn = (q, f, why) => { const g = q.fig; if (!g || !f) return; const n = g.kind === 'emojis' ? (g.groups || []).reduce((s, [e, k]) => s + (e[0] === '@' ? k : 0), 0) : (JSON.stringify(g).match(/"@[a-z0-9]+"/gi) || []).length, m = [...f.querySelectorAll('svg.art')].filter(x => x.parentNode.getScreenCTM && x.getBoundingClientRect().height > 8).length; if (m < n) why.push(`${n - m} of ${n} drawings missing in the figure`);
    const X = [...f.querySelectorAll('text')].filter(t => !t.closest('.art') && t.textContent.trim()).map(t => [t.textContent, t.getBoundingClientRect()]); for (let i = 0; i < X.length; i++) for (let j = 0; j < i; j++) { const [a, r] = X[i], [b, s] = X[j]; if (Math.min(r.right, s.right) - Math.max(r.left, s.left) > 1.5 && Math.min(r.bottom, s.bottom) - Math.max(r.top, s.top) > 4) { why.push(`the words ${b} and ${a} stand on each other in the figure`); return; } } };
  // the answers of one question: tall enough, inside the screen, no word cut, no letter over a word
  const answers = (q, why, end) => q.querySelectorAll('.opt, .tile, .tp-mic').forEach(b => { const r = b.getBoundingClientRect(); if (r.height < 44) why.push(`answer ${Math.round(r.height)} px high`); if (r.bottom > end) why.push('answer below the screen'); if (r.right > innerWidth + 1) why.push('answer too wide'); if (!b.matches('.balloon') && (b.scrollWidth > b.clientWidth + 2 || b.scrollHeight > b.clientHeight + 2)) why.push('answer text cut: ' + b.textContent);
    const l = b.querySelector('.optl'), g = document.createRange(), x = [...b.childNodes].find(n => n.nodeType === 3); if (l && x) { g.selectNodeContents(x); const a = l.getBoundingClientRect(); if ([...g.getClientRects()].some(t => t.left < a.right - 1 && t.right > a.left && t.top < a.bottom - 2 && t.bottom > a.top + 2)) why.push('the letter covers the answer: ' + x.nodeValue); } });
  for (const q of qs) { const x = [q.reason, q.hint, ...q.options.map(o => o.fb)].filter(Boolean).sort((a, b) => b.length - a.length)[0]; if (x) q.options.forEach(o => { if (!o.ok) o.fb = x + ' '; }); }   // the longest explanation of a question stands under it after a wrong tap
  const T = CamTap.run(inner, qs, { stage, gram: stage > 20 && qs.every(q => q.tap.part !== 'listen') ? { rule: '' } : null, rec: () => ({}), seen: () => ({}), save() { }, back() { } }); inner.querySelector('.tp-play').click();
  for (let i = 0; i < qs.length; i++) { if (i) { room.querySelectorAll('.tp-nav .qn')[i].click(); } await new Promise(r => setTimeout(r, 12));
    const why = [], q = inner.querySelector('.tp-q'); if (!q) { out.push([qs[i].id, 'not drawn']); continue; }
    answers(q, why, Math.min(innerHeight, room.querySelector('.tp-nav').getBoundingClientRect().top + 2));
    const w = q.querySelector('.tp-words, .gtrain, .tp-tiles, .opts'), wr = w.getBoundingClientRect(); if (w.scrollWidth > w.clientWidth + 2 || wr.right > innerWidth + 1) why.push('question text cut'); if (wr.top < 0) why.push('question above the screen');
    const f = q.querySelector('.tp-fig'); drawn(qs[i], f, why); if (f) { const s = f.querySelector('svg'); if (!s) why.push('picture missing'); else { const r = s.getBoundingClientRect(); if (r.height < 40 || r.width < 60) why.push(`picture ${Math.round(r.width)} x ${Math.round(r.height)} px`); if (r.bottom > q.querySelector('.opts').getBoundingClientRect().top + 2) why.push('picture over the answers'); } }
    if (/@[a-z]{3,}/.test(q.textContent)) why.push('@name left on screen');
    const no = qs[i].reason && qs[i].tap.part === 'look' ? qs[i].options.findIndex(o => !o.ok) : -1; if (no >= 0 && !why.length) { q.querySelectorAll('.opt')[no].click(); if (!q.querySelector('.tp-why')) why.push('no explanation after a wrong tap'); answers(q, why, Math.min(innerHeight, room.querySelector('.tp-nav').getBoundingClientRect().top + 2)); if (why.length) why.unshift('after a wrong tap'); }
    if (why.length) out.push([qs[i].id, [...new Set(why)].join('; ')]); }
  T.stop();
  // the same questions as cards of the exam room (Unit Test), as wide as the room makes them; the head and the question above take about 330 px of the page, which scrolls
  for (const t of tests) { inner.innerHTML = ''; const d = document.createElement('div'); d.style.cssText = `width:${innerWidth < 600 ? innerWidth - 74 : innerWidth < 900 ? innerWidth - 80 : innerWidth * .57}px`; inner.append(d); d.append(CamTap.testCard(t, null, () => { })); await null; const why = [], top = d.getBoundingClientRect().top; drawn(t, d.querySelector('.tp-fig'), why);
    answers(d, why, top + innerHeight - (innerWidth < 600 ? 150 : 100)); if (why.length) out.push([t.id, 'exam room: ' + [...new Set(why)].join('; ')]); }
  room.remove(); return out; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    for size in SIZES:
        W, H = map(int, size.split('x')); pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(1200); pg.wait_for_function('window.CamTap && window.QE'); pg.evaluate("window.Sfx && Sfx.set(false)")
        pg.add_style_tag(content='*{animation:none!important;transition:none!important}')   # measured at rest, not while the answers slide in
        for c in courses:
            for f in sorted(glob.glob(os.path.join(ROOT, f'web/content/stage{c}-unit*.json'))):
                u = json.load(open(f)); tests = [q for k in 'AB' for q in u['tests'][k]] if c < 20 else []
                for qs in [[q for s in u['sections'] for k in ('req', 'prac', 'adv') for q in s[k]] + tests] + ([[q for s in u['sections'] for q in s['grq']]] if c > 20 else []):
                    n += len(qs); bad += [(size, os.path.basename(f)[:-5], *x) for x in pg.evaluate(JS, [qs, u['unit'].get('subject'), tests, c])]
        pg.close()
    b.close()
for x in bad: print('FAIL', *x)
print(f'{n - len(bad)}/{n} questions fit {", ".join(SIZES)}; page errors: {errs[:3]}'); raise SystemExit(1 if bad or errs else 0)
