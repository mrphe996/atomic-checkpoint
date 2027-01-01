"""The words of a picture can be read on a phone (PHONE-WORDS-01): 390 px wide, a word stands at 10.5 px or more wherever it has room; because of it no word lies on another, touches a line, leaves the picture or its place,
the numbers of a picture and the words of a row keep one size, and the letters in a library drawing stay as they are. Pictures of the ten most frequent kinds, drawn as in a question, with those of the library that come later;
the phone turned, a label put on a picture, print, an old iPad; at 1366 px the picture is the old one to the letter.   python3 tests/e2e_phone_words.py"""
import glob, json, os, sys, zlib
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); K, LABEL = {k: {} for k in 'scene bars vfig shape numline ctable coord barchart sciCards linegraph'.split()}, []
def walk(o):
    if isinstance(o, list): [walk(x) for x in o]
    elif isinstance(o, dict):
        f = o.get('fig'); o.get('type') == 'label' and LABEL.append(o)
        if isinstance(f, dict) and o.get('type') and f.get('kind') in K and (f['kind'] != 'scene' or f.get('text')): K[f['kind']][json.dumps(f, sort_keys=True)] = [o.get('id'), f]
        [walk(x) for x in o.values()]
for f in sorted(glob.glob(os.path.join(ROOT, 'web/content/stage*-unit*.json'))): walk(json.load(open(f, encoding='utf8')))
PICS = [d[k] for d in K.values() for k in sorted(d, key=lambda k: zlib.crc32(k.encode()))[:12]] + [['calendar', {'kind': 'scene', 'of': ['calendar'], 'bg': 'room'}]]   # the same pictures after every change of the content; a calendar has small numbers of its own
JS = r"""() => { const X = window.__x = {}, wait = ms => new Promise(r => setTimeout(r, ms)); X.big = () => document.querySelectorAll('.fig text[style*="--big"]').length;
  X.after = async () => { await wait(200); for (let n = -1; n !== X.big();) { n = X.big(); await wait(200); } };   // the words are measured in turns of 40 ms
  X.show = L => { document.body.innerHTML = '<main id="main" style="padding:16px"></main>'; L.forEach(([id, f]) => { const c = document.createElement('section'), q = document.createElement('div'); c.className = 'card qcard'; q.className = 'qbody'; q.append(QE.figure(f)); c.append(q); c.dataset.id = id + ' ' + f.kind; main.append(c); }); };
  X.svgs = () => [...document.querySelectorAll('.fig>svg,.fig>.vfig>svg')]; X.px = t => { const m = t.getScreenCTM(); return parseFloat(getComputedStyle(t).fontSize) * Math.hypot(m.a, m.b); };
  X.words = v => [...v.querySelectorAll('text')].filter(t => t.textContent.trim()).map(t => { const r = t.getBoundingClientRect(), turned = r.height > 1.6 * X.px(t), x = .5 + (turned ? r.width * .2 : 0), y = .5 + (turned ? 0 : r.height * .2); return { t, s: t.textContent.trim(), px: X.px(t), l: r.left + x, r: r.right - x, u: r.top + y, d: r.bottom - y }; });   // the box of the letters, without the air around them
  X.on = (a, b) => Math.min(a.r, b.r) - Math.max(a.l, b.l) > .8 && Math.min(a.d, b.d) - Math.max(a.u, b.u) > .8;
  // an outline runs through a box, or ends in it: a point of the box lies on the line, or the box is half inside the shape
  X.cut = (v, b) => [...v.querySelectorAll('path,line,rect,circle,ellipse,polygon,polyline')].some(e => { if (e.closest('defs,clipPath,.scbg')) return false; const q = e.getBoundingClientRect(), c = getComputedStyle(e), w = c.stroke === 'none' ? 0 : parseFloat(c.strokeWidth); if (q.left > b.r + 9 || q.right < b.l - 9 || q.top > b.d + 9 || q.bottom < b.u - 9 || w < 1 && (c.fillOpacity < 1 || c.fill === 'none' || e.tagName === 'line')) return false;
    const m = e.getScreenCTM().inverse(); let inn = 0, all = 0; for (let y = b.u + .5; y < b.d; y += .5) for (let x = b.l + .5; x < b.r; x += .5) { const p = new DOMPoint(x, y).matrixTransform(m); all++; if (w && e.isPointInStroke(p)) return true; if (c.fill !== 'none' && e.isPointInFill(p)) inn++; } return inn > 0 && inn < all; });
  X.look = () => { const bad = [], n = { words: 0, small: 0, was: 0 }, num = s => /[a-z\d]/i.test(s) && !/[a-z]{3}/i.test(s); for (const v of X.svgs()) { const id = v.closest('.qcard').dataset.id, A = X.words(v), T = A.map(a => a.t), big = T.map(t => t.style.getPropertyValue('--big')); T.forEach(t => t.style.removeProperty('--big')); const B = X.words(v), S = v.getBoundingClientRect(), cutB = B.map((b, i) => big[i] && X.cut(v, { l: b.l - 1, r: b.r + 1, u: b.u - 1, d: b.d + 1 })); T.forEach((t, i) => big[i] && t.style.setProperty('--big', big[i]));
      const out = a => Math.max(S.left - a.l, a.r - S.right, S.top - a.u, a.d - S.bottom), went = (a, b) => Math.max(Math.abs(a.l + a.r - b.l - b.r) - (a.r - a.l) + b.r - b.l, Math.abs(a.u + a.d - b.u - b.d) - (a.d - a.u) + b.d - b.u) / 2;
      A.forEach((a, i) => { const b = B[i]; if (T[i].closest('.art')) return big[i] && bad.push([id, a.s, 'belongs to a drawing']); n.words++; n.was += b.px < 10.45; n.small += a.px < 10.45; if (!big[i]) return;
        if (a.px < b.px) bad.push([id, a.s, 'smaller']); if (out(a) > .5 && out(a) > out(b) + .7) bad.push([id, a.s, 'leaves the picture']); if (went(a, b) > 15) bad.push([id, a.s, 'leaves its place']); if (!cutB[i] && X.cut(v, a)) bad.push([id, a.s, 'touches a line']);
        A.forEach((o, j) => { if (j !== i && X.on(a, o) && !X.on(b, B[j])) bad.push([id, a.s, o.s, 'on top of each other']); if (j > i && !T[j].closest('.art') && Math.abs(b.px - B[j].px) < .05 && (num(a.s) && num(o.s) || Math.abs(b.u + b.d - B[j].u - B[j].d) < .5) && Math.abs(a.px - o.px) > .05) bad.push([id, a.s, o.s, 'two sizes']); }); }); } return [n, bad]; };
  // the picture as the library draws it, read by the browser; the numbers in the names of its arrows count on with every drawing, and the page puts drawings of its own for emoji
  X.same = L => X.svgs().filter((v, i) => { const d = document.createElement('div'), plain = s => s.replace(/((?:id="|url\(["']?#|&quot;#)[a-z]+)\d+/gi, '$1'); d.innerHTML = AtomicFig.get(L[i][1].kind, L[i][1]).svg; return !/\p{Extended_Pictographic}/u.test(d.textContent) && plain(v.outerHTML) !== plain(d.querySelector('svg').outerHTML); }).map(v => v.closest('.qcard').dataset.id); }"""
res = []; say = lambda ok, t: res.append(bool(ok)) or print(('PASS  ' if ok else 'FAIL  ') + t)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []; phone = dict(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True, reduced_motion='reduce')
    def open_(before='', **k):
        q = b.new_context(**(k or phone)).new_page(); q.on('pageerror', lambda e: errs.append(str(e))); q.add_init_script(before); q.goto(BASE); q.wait_for_function('window.QE && window.AtomicFig && window.Art'); q.evaluate(JS); q.evaluate("Promise.all(['400 9px Figtree', '700 9px Figtree'].map(f => document.fonts.load(f).catch(() => 0))).then(() => document.fonts.ready).then(() => 1)"); return q
    def show(q): q.evaluate('L => __x.show(L)', PICS); q.wait_for_function(f"document.querySelectorAll('.fig>svg,.fig>.vfig>svg').length === {len(PICS)}"); q.evaluate('__x.after()')   # those of the library come over the network, after the others have their place
    pg = open_(); show(pg); n, bad = pg.evaluate('__x.look()')
    say(n['words'] > 500 and n['was'] > .8 * n['words'] and n['small'] < .15 * n['words'] and not bad, f"W1 {len(PICS)} pictures at 390 px: {n['was']} of {n['words']} words were under 10.5 px, {n['small']} still are {bad[:5]}")
    late = pg.evaluate("document.querySelectorAll('.vfig text[style*=\"--big\"]').length"); say(late > 10, f'W2 {late} of them stand in pictures that came later')
    size = "() => [...document.querySelectorAll('.fig text')].map(t => +__x.px(t).toFixed(1))"; first = pg.evaluate(size); plain = "() => [...document.querySelectorAll('.fig text[style*=\"--big\"]')].filter(t => { const v = t.style.getPropertyValue('--big'), a = getComputedStyle(t).transform; t.style.removeProperty('--big'); const b = getComputedStyle(t).transform; t.style.setProperty('--big', v); return a !== b; }).length"
    grown = pg.evaluate(plain); pg.emulate_media(media='print'); paper = pg.evaluate(plain); pg.emulate_media(media='screen'); pg.set_viewport_size({'width': 844, 'height': 390}); pg.evaluate('__x.after()'); side = pg.evaluate(plain); pg.set_viewport_size({'width': 390, 'height': 844}); pg.evaluate('__x.after()'); again = pg.evaluate(size)
    say(grown > 300 and not paper and not side and again == first, f'W3 {grown} words are larger; none in print ({paper}) or on a phone on its side ({side}), and all again when it is turned back')
    q = LABEL[0]; pg.evaluate("q => { main.innerHTML = '<section class=\"card qcard\" id=\"host\"></section>'; QE.renderBody(q, host, { seed: 'g', onChange: r => { window.__r = r; } }); }", q); pg.evaluate('__x.after()')
    for i in (0, 1): pg.locator('#host .chip').nth(i).tap(); pg.locator('#host .spot .dot').nth(i).tap()
    pg.evaluate('__x.after()'); lab = pg.evaluate("[...document.querySelectorAll('#host .spot')].slice(0, 2).map(g => [g.dataset.k, g.querySelector('.lab').textContent])")
    say(all(t and pg.evaluate('__r')[k] == t for k, t in lab), f'W4 A label is put on a picture with a finger as before {lab}')
    wide = open_(viewport={'width': 1366, 'height': 800}); show(wide); other = wide.evaluate('L => __x.same(L)', PICS); say(not other and not wide.evaluate('__x.big()'), f'W5 At 1366 px the {len(PICS)} pictures are the old ones to the letter {other[:4]}')
    old = open_('delete window.ResizeObserver'); show(old); say(old.evaluate(size) == first, 'W6 Without ResizeObserver (iOS 12) the pictures are measured once, and their words are as large')
    say(not errs, f'W7 No page errors {errs[:3]}'); b.close()
print(f'{sum(res)}/{len(res)} passed'); sys.exit(0 if all(res) else 1)
