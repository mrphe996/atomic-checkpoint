"""Every drawn picture of the lessons to read, the films, the Practice, the Unit Tests and the End of Unit papers, as wide as on a phone (318 px): no word lies on another word or is cut off by the edge, and every picture can be drawn.
The review of 27 Dec 2026 found 128 crowded pictures (bars, number lines, grids, atoms side by side) and 15 with a word that was cut (axis titles, names of a double line). The stills taken from the films are among them since 28 Dec. Needs the preview server.   python3 tests/e2e_fig_words.py"""
import glob, os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
JS = r"""async files => { const host = document.createElement('div'); host.style.cssText = 'position:absolute;left:0;top:0;width:318px;background:#fff'; document.body.append(host); window.__seen = window.__seen || new Set(); const bad = []; let n = 0;
  for (const f of files) { const d = await fetch('content/' + f).then(r => r.json()), Q = [], walk = (o, id) => { if (!o || typeof o !== 'object') return; id = o.id || id; if (o.fig) Q.push({ id: f.slice(0, -5) + ' ' + id, fig: o.fig }); Object.entries(o).forEach(([k, v]) => k !== 'reserve' && walk(v, id)); }; walk(d, '');
    for (const q of Q) { const g = q.fig, kind = g && (g.kind || g), key = JSON.stringify(g); if (!g || kind !== 'vfig' && !AtomicFig.F[kind] || __seen.has(key)) continue; __seen.add(key); n++;
      try { host.innerHTML = kind === 'vfig' ? await fetch('library/vfig/' + g.f + '.svg').then(r => r.text()) : AtomicFig.get(kind, typeof g === 'string' ? {} : g).svg; } catch (e) { bad.push([q.id, kind, String(e).slice(0, 80)]); continue; }
      const svg = host.querySelector('svg'); if (!svg) continue; svg.style.width = '100%'; svg.style.height = 'auto';
      const win = e => { const m = e.parentNode.getScreenCTM(), a = k => +e.getAttribute(k) || 0; return { left: m.a * a('x') + m.e, top: m.d * a('y') + m.f, right: m.a * (a('x') + a('width')) + m.e, bottom: m.d * (a('y') + a('height')) + m.f }; }, box = (t, f) => { for (let e = t.parentNode; e !== svg; e = e.parentNode) if (e.tagName === 'svg' && getComputedStyle(e).overflow !== 'visible') f(win(e)); }, off = t => { const r = t.getBoundingClientRect(); let o = false; box(t, E => { if (r.left >= E.right || r.right <= E.left || r.top >= E.bottom || r.bottom <= E.top) o = true; }); return o; };   // a word in the part of an item that its window leaves out (vb) is not on the screen
      const S = svg.getBoundingClientRect(), out = t => { let L = S; box(t, E => { L = { left: Math.max(L.left, E.left), right: Math.min(L.right, E.right) }; }); const r = t.getBoundingClientRect(); return Math.max(L.left - r.left, r.right - L.right); };
      const cut = getComputedStyle(svg).overflow !== 'visible' && [...svg.querySelectorAll('text')].find(t => t.textContent.trim() && !off(t) && out(t) > 3); if (cut) { bad.push([q.id, kind, 'cut: ' + cut.textContent.trim().slice(0, 30), +out(cut).toFixed(1)]); continue; }
      const T = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim() && !(kind === 'vfig' && /\p{Extended_Pictographic}/u.test(t.textContent)) && +getComputedStyle(t).opacity > .3 && !off(t)).map(t => [t.textContent.trim(), t.getBoundingClientRect()]);
      for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) { const [a, A] = T[i], [b, B] = T[j], w = Math.min(A.right, B.right) - Math.max(A.left, B.left), h = Math.min(A.bottom, B.bottom) - Math.max(A.top, B.top);
        if (w > 1.2 && h > .45 * Math.min(A.height, B.height) && !(a === b && (Math.abs(A.left - B.left) < 1.5 || w < .3 * A.width))) { bad.push([q.id, kind, a.slice(0, 18), b.slice(0, 18), +w.toFixed(1)]); i = T.length; break; } } } }
  host.remove(); return [n, bad]; }"""   # reserve: never shown. The same word twice on one spot is a word with an outline, two equal signs side by side may touch
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1280, 'height': 900}); pg.set_default_timeout(400000)
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.AtomicFig'); pg.evaluate('document.fonts.ready.then(() => 1)'); n, bad = 0, []
    files = sorted(os.path.relpath(f, os.path.join(ROOT, 'web/content')) for f in glob.glob(os.path.join(ROOT, 'web/content/**/stage*-unit*.json'), recursive=True) if '/demo/' not in f)
    for i in range(0, len(files), 20): m, x = pg.evaluate(JS, files[i:i + 20]); n += m; bad += x
    b.close()
for x in bad[:20]: print('FAIL  words on top of each other or cut, or no picture:', x)
ok = n > 10000 and not bad; print(('PASS' if ok else 'FAIL') + f'  {n} different pictures, {len(bad)} with words that are cut or on top of each other'); sys.exit(not ok)
