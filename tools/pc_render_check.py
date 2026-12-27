"""Progress Check render check: opens every paper in a real browser and fails if anything a learner sees is broken.
  python3 tools/pc_render_check.py [paper-id ...]      (default: every paper in web/content/demo/papers; server on :8765)
Pages checked per paper: the paper (#pcd-) and the mark scheme (#pcms-), on screen and in print mode,; and every picture file on its own.
  MATH   a formula KaTeX could not build, raw TeX left in the text, site CSS leaking into a formula (the .mclose bug of
         18 Dec 2026: a round close button drawn over ")" and grey bars beside fractions), maths left untypeset in a
         Maths paper (√, ², 3/4 as plain text)
  TEXT   broken characters (\ufffd, mojibake), "undefined", "NaN", "[object Object]", gap markers like {1}, stray ** or $
  IMG    a picture that does not load; in the picture: labels on top of each other or cut off at the edge
  PAGE   a picture covering text, a line of text running out of its box, a page error
Exit 1 when anything fails, so the build stops (npm run check:papers)."""
import json, os, re, subprocess, sys, time, urllib.request
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tests'))
from _nostory import nostory
BASE = os.environ.get('BASE', 'http://localhost:8765/')
DEMO = os.path.join(ROOT, 'web/content/demo/papers')
SIGNUP = """(async()=>{ await Backend.signUp({email:'render@example.com',password:'password123',name:'Render Check',birthYear:2013,grade:'Year 8',stage:8,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); })()"""

# runs in the page: one list of problems for everything inside #pcSheet
PAGE_JS = r"""(maths) => {
  const S = document.querySelector('#pcSheet'); if (!S) return ['PAGE no #pcSheet'];
  const out = [], where = e => { const q = e.closest('[id^=pcq]'); if (q) return 'Q' + q.id.slice(3); const tr = e.closest('.pcms tbody tr'); return tr ? 'Q' + tr.cells[0].textContent.trim() : 'page'; };
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  S.querySelectorAll('.katex-error').forEach(e => out.push(`MATH ${where(e)} KaTeX could not build: ${e.title || e.textContent}`));
  // KaTeX draws with its own spans; any border, fill, shadow or rounding on them comes from site CSS by a shared class name
  const leak = new Set(), OWN = /^(frac-line|overline-line|underline-line|hline|hdashline|rule|fbox|fcolorbox|boxpad|cancel-pad|vertical-separator)$/;   // lines KaTeX draws itself
  S.querySelectorAll('.katex *').forEach(e => { if ([...e.classList].some(c => OWN.test(c))) return; const s = getComputedStyle(e);
    const hit = (s.backgroundColor !== 'rgba(0, 0, 0, 0)' && 'background') || (s.borderRadius !== '0px' && 'rounded') || (s.boxShadow !== 'none' && 'shadow') || (s.outlineStyle !== 'none' && 'outline')
      || (['Left', 'Right', 'Bottom'].some(k => s['border' + k + 'Style'] !== 'none' && parseFloat(s['border' + k + 'Width']) > 0) && 'border');
    if (hit) leak.add(`MATH ${where(e)} site CSS styles the formula part .${[...e.classList].join('.')} (${hit})`); });
  out.push(...leak);
  const walk = document.createTreeWalker(S, NodeFilter.SHOW_TEXT); let n;
  while ((n = walk.nextNode())) { const t = n.nodeValue, p = n.parentElement; if (!t.trim() || !p || p.closest('.katex,script,style,svg') || !vis(p)) continue;
    const w = where(p), bit = s => JSON.stringify(s.trim().slice(0, 60));
    if (/\\(frac|sqrt|left|right|times|div|text|mathrm)\b|\$[^$]*[\\^_{][^$]*\$/.test(t)) out.push(`MATH ${w} raw TeX in the text: ${bit(t)}`);
    if (maths && !p.closest('.pcms-model,[data-notex],.notex') && /[√∛⁰¹²³⁴⁵⁶⁷⁸⁹]|\d\s*\/\s*\d/.test(t.replace(/√\((?=\[|\s*$)/g, ''))) out.push(`MATH ${w} maths left as plain text: ${bit(t)}`);
    if (/\ufffd|Ã.|â€|Â[^\w]/.test(t)) out.push(`TEXT ${w} broken characters: ${bit(t)}`);
    if (/\b(undefined|NaN)\b|\[object Object\]|\bnull\b/.test(t)) out.push(`TEXT ${w} program value shown: ${bit(t)}`);
    if (/\{\d+\}|\*\*/.test(t)) out.push(`TEXT ${w} unfilled marker: ${bit(t)}`); }
  const imgs = [...S.querySelectorAll('img')];
  imgs.forEach(i => { if (!i.complete || !i.naturalWidth) out.push(`IMG ${where(i)} picture does not load: ${i.getAttribute('src')}`); });
  // a picture must not sit on top of text in the same question
  const texts = [...S.querySelectorAll('p,li,td,th,h2,h3,h4,label,.pcpart,.pclines')].filter(vis);
  imgs.filter(vis).forEach(i => { const a = i.getBoundingClientRect();
    texts.forEach(t => { if (t.contains(i) || i.contains(t)) return; const b = t.getBoundingClientRect();
      const x = Math.min(a.right, b.right) - Math.max(a.left, b.left), y = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (x > 4 && y > 4 && x * y > 0.05 * b.width * b.height) out.push(`PAGE ${where(i)} picture ${i.getAttribute('src').split('/').pop()} covers text: ${JSON.stringify(t.textContent.trim().slice(0, 40))}`); }); });
  // text or a formula running out of its box (cut off when printed)
  S.querySelectorAll('p,li,td,.katex-display,.mt,figure').forEach(e => { if (!vis(e) || getComputedStyle(e).overflowX === 'auto') return;
    const box = e.parentElement.getBoundingClientRect(), r = e.getBoundingClientRect();
    if (r.right > box.right + 3 && r.width > 0) out.push(`PAGE ${where(e)} runs ${Math.round(r.right - box.right)}px out of its box: ${JSON.stringify(e.textContent.trim().slice(0, 40))}`); });
  // graphs drawn into the page (plotting grids): their axis numbers must not touch
  S.querySelectorAll('svg').forEach(sv => { if (!vis(sv)) return; const T = [...sv.querySelectorAll('text')].filter(t => t.textContent.trim()).map(t => ({ s: t.textContent.trim(), r: t.getBoundingClientRect() }));
    for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) { const a = T[i].r, b = T[j].r, x = Math.min(a.right, b.right) - Math.max(a.left, b.left), y = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (x > 1 && y > 1) out.push(`PAGE ${where(sv)} graph labels on top of each other: ${JSON.stringify(T[i].s)} and ${JSON.stringify(T[j].s)}`); } });
  return [...new Set(out)];
}"""

# runs on a picture opened on its own: labels must not overlap each other or fall outside the drawing
SVG_JS = r"""() => {
  const svg = document.querySelector('svg'); if (!svg) return ['IMG not an SVG'];
  const out = [], vb = svg.viewBox.baseVal, W = vb && vb.width ? vb : { x: 0, y: 0, width: svg.width.baseVal.value, height: svg.height.baseVal.value };
  const T = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim() && getComputedStyle(t).display !== 'none' && t.getAttribute('opacity') !== '0')
    .map(t => { const b = t.getBBox(), m = t.getCTM(), r = svg.getCTM().inverse().multiply(m); const p = (x, y) => new DOMPoint(x, y).matrixTransform(r);
      const a = p(b.x, b.y), c = p(b.x + b.width, b.y + b.height); return { s: t.textContent.trim(), x1: Math.min(a.x, c.x), y1: Math.min(a.y, c.y), x2: Math.max(a.x, c.x), y2: Math.max(a.y, c.y) }; });
  T.forEach(t => { const pad = 1;
    if (t.x1 < W.x - pad || t.y1 < W.y - pad || t.x2 > W.x + W.width + pad || t.y2 > W.y + W.height + pad) out.push(`IMG label cut off at the edge: ${JSON.stringify(t.s)}`); });
  for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) { const a = T[i], b = T[j];
    const x = Math.min(a.x2, b.x2) - Math.max(a.x1, b.x1), y = Math.min(a.y2, b.y2) - Math.max(a.y1, b.y1);
    const small = Math.min((a.x2 - a.x1) * (a.y2 - a.y1), (b.x2 - b.x1) * (b.y2 - b.y1));
    const same = a.s === b.s && Math.abs(a.x1 - b.x1) < 1 && Math.abs(a.y1 - b.y1) < 1;   // a label drawn twice in one place (a halo copy on top) is one label
    if (!same && x > 1 && y > 1 && x * y > 0.15 * small) out.push(`IMG labels on top of each other: ${JSON.stringify(a.s)} and ${JSON.stringify(b.s)}`); }
  return out;
}"""

def selftest(pg):
    """the check must catch the bug it was built for, and the typesetter keeps the rules fixed on 18 Dec 2026"""
    assert pg.evaluate("AtomicMath.tex('−3/4')").startswith('-\\frac{3}'), 'a minus goes outside the fraction'
    assert pg.evaluate("AtomicMath.runs('Common mistake: 2.25 (6 × 3/8, multiplying').map(r => r.s)") == ['6 × 3/8'] and pg.evaluate("AtomicMath.runs('mistake: 5⁰ = 0 (thinking').map(r => r.s)") == ['5⁰ = 0'] and pg.evaluate("AtomicMath.runs('1.44 m³ (or 1 440 000 cm³); $273.60 (no ÷ 2 for AB² = 9').map(r => r.s)") == ['1.44 m³', '1 440 000 cm³', 'AB² = 9'], 'an open bracket in a sentence does not stop the maths'
    assert pg.evaluate("AtomicMath.runs('mistake: √20.25 (= 4.5). Misconception').map(r => r.s)")[0] == '√20.25', 'an aside "(= 4.5)" does not stop the maths before it (mat9-b-p2, 19 Dec)'
    found = pg.evaluate("(js) => { const st = document.createElement('style'); st.textContent = '.mclose{border-radius:50%;border:1.5px solid #ccc;background:#fff}'; document.head.append(st);"
                        " const r = eval(js)(true); st.remove(); return r.some(x => x.includes('site CSS styles the formula')); }", PAGE_JS)
    assert found, 'the check finds site CSS drawn over a formula'
    print('self-test ok: the check finds the old .mclose bug; minus and bracket rules hold', flush=True)

def server():
    """use the dev server on :8765, or start a plain one on the web folder for the length of the check"""
    try: urllib.request.urlopen(BASE, timeout=3); return None
    except Exception: pass
    s = subprocess.Popen([sys.executable, '-m', 'http.server', BASE.rsplit(':', 1)[-1].strip('/')], cwd=os.path.join(ROOT, 'web'), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(50):
        try: urllib.request.urlopen(BASE, timeout=1); return s
        except Exception: time.sleep(0.2)
    s.kill(); sys.exit('could not start a server on ' + BASE)

def main(ids):
    srv = server()
    try: return run(ids)
    finally:
        if srv: srv.kill()

def run(ids):
    ids = ids or sorted(f[:-5] for f in os.listdir(DEMO) if f.endswith('.json') and f != 'index.json')
    fails = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'))
        pg = nostory(b.new_page(viewport={'width': 1280, 'height': 900})); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core')
        pg.evaluate(SIGNUP); pg.wait_for_timeout(1500)
        P = {i: json.load(open(os.path.join(DEMO, i + '.json'))) for i in ids}
        for c in sorted({{'Mathematics': 10, 'Maths': 10, 'English as a Second Language': 20}.get(P[i]['subject'], 0) + P[i]['stage'] % 10 for i in ids}): pg.evaluate(f"Core.enrol({c}, '0')")
        pg.wait_for_timeout(800)
        checked = False
        for pid in ids:
            maths = P[pid]['subject'] in ('Mathematics', 'Maths'); bad = []
            # the mark scheme opens after one sitting: hand in an empty paper
            pg.evaluate("id => Backend.paper('submit', { id, learnerId: Core.cur().id, answers: {}, clientKey: 'render-' + id })", pid)
            for view in ('pcd', 'pcms'):
                errs.clear()
                pg.evaluate(f"location.hash='x';location.hash='{view}-{pid}'")
                try: pg.wait_for_selector('#pcSheet', timeout=15000)
                except Exception: bad.append(f'PAGE {view}: the page did not open'); continue
                pg.evaluate("document.querySelectorAll('#pcSheet img').forEach(i => i.loading = 'eager')")
                pg.wait_for_function("[...document.querySelectorAll('#pcSheet img')].every(i => i.complete)", timeout=20000)
                pg.wait_for_timeout(600)   # typesetting runs from a MutationObserver
                bad += [f'{view}: {x}' for x in pg.evaluate(PAGE_JS, maths)] + [f'{view}: PAGE error {e}' for e in errs]
                # the same page as the printer gets it (print CSS, the pc-print class the Download button adds)
                pg.evaluate("document.body.classList.add('pc-print')"); pg.emulate_media(media='print')
                bad += [f'{view} printed: {x}' for x in pg.evaluate(PAGE_JS, maths) if 'out of its box' not in x]
                pg.emulate_media(media='screen'); pg.evaluate("document.body.classList.remove('pc-print')")
                if not checked and maths and pg.query_selector('#pcSheet .mclose'): selftest(pg); checked = True   # needs a formula with a closing bracket on the page (mat6-h-p1 has none)
            for f in sorted({q['img'] for q in P[pid]['items'] if q.get('img')}):
                if not f.endswith('.svg'): continue
                r = pg.goto(f'{BASE}media/papers/{pid}/{f}')
                bad += [f'{f}: IMG does not load ({r.status if r else "no answer"})'] if not r or not r.ok else [f'{f}: {x}' for x in pg.evaluate(SVG_JS)]
            pg.goto(BASE); pg.wait_for_function('window.Core && Core.cur()')   # the learner is there again
            print(f"{'FAIL' if bad else 'ok  '} {pid}" + ''.join('\n       ' + x for x in bad), flush=True)
            if bad: fails[pid] = bad
        b.close()
    if not checked and any(P[i]['subject'] in ('Mathematics', 'Maths') for i in ids): print('self-test NOT run: no formula with a bracket on these pages; add another Maths paper to the run')
    print(f"\n{len(ids) - len(fails)}/{len(ids)} papers clean, {sum(map(len, fails.values()))} problems")
    return 1 if fails else 0

if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
