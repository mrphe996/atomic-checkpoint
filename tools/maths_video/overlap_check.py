#!/usr/bin/env python3
"""Finds words that sit on top of other things in a lesson video (user, 11 Dec: "pictures cover the words").
  python3 tools/maths_video/overlap_check.py 108 1 1.1      (exit code 1 if anything is found)
At many moments (each spoken step, start, middle and end) it measures what is on screen and reports:
  - a word in a drawing that crosses another visible part of the drawing (a line, a shape's edge, another word):
    a word lying wholly inside a shape (a label on a pill, a name inside a panel) is fine, a word cut by an edge is not
  - an explanation card that touches a drawing, another card or the caption bar
  - a drawing that runs under the caption bar or off the picture"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "content", "authoring"))
import build as B

JS = r"""(t) => {
  seek(t);
  const vis = e => { for (let n = e; n && n.nodeType === 1; n = n.parentNode) { const s = getComputedStyle(n); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < 0.15) return false; } return true; };
  const R = e => { const r = e.getBoundingClientRect(); return {x: r.left, y: r.top, w: r.width, h: r.height}; };
  const hit = (a, b, m = 1) => a.x + m < b.x + b.w && b.x + m < a.x + a.w && a.y + m < b.y + b.h && b.y + m < a.y + a.h;
  const inside = (a, b, m = 2) => a.x >= b.x - m && a.y >= b.y - m && a.x + a.w <= b.x + b.w + m && a.y + a.h <= b.y + b.h + m;
  const out = [], scene = [...document.querySelectorAll('.scene')].find(s => vis(s)); if (!scene) return out;
  const cap = [...document.querySelectorAll('.capbar')].filter(vis).map(R)[0];
  const top = e => e.tagName === 'DIV' && !e.parentElement.closest('.it');   // icons drawn inside a card's words are part of the card
  const cards = [...scene.querySelectorAll('.it')].filter(e => top(e) && vis(e)), arts = [...scene.querySelectorAll('.art')].filter(e => top(e) && vis(e));
  const name = e => (e.textContent || '').trim().slice(0, 40);
  for (const c of cards) {
    const r = R(c);
    if (cap && hit(r, cap)) out.push(['card under captions', name(c)]);
    for (const d of cards) if (d !== c && hit(r, R(d), 2) && name(c) < name(d)) out.push(['card on card', name(c) + ' / ' + name(d)]);
    for (const a of arts) { const box = R(a.querySelector('svg') || a); if (hit(r, box, 6)) out.push(['card on drawing', name(c)]); }
  }
  for (const a of arts) for (const o of arts) if (a !== o && a.compareDocumentPosition(o) & 4 && hit(R(a.querySelector('svg') || a), R(o.querySelector('svg') || o), 4)) out.push(['drawing on drawing', '']);
  for (const a of arts) {
    const svg = a.querySelector('svg') || a, box = R(svg);
    if (cap && hit(box, cap, 4)) out.push(['drawing under captions', '']);
    if (box.x < -2 || box.x + box.w > 1282 || box.y + box.h > 722) out.push(['drawing off the picture', '']);
    const texts = [...svg.querySelectorAll('text')].filter(e => vis(e) && e.textContent.trim());
    const shapes = [...svg.querySelectorAll('path,rect,circle,ellipse,polygon,line,text')].filter(e => vis(e) && !e.closest('defs'));
    for (const tx of texts) {
      const r = R(tx); if (r.w < 2) continue;
      // sample points over the word (screen pixels), then ask each visible shape whether a point is on its fill or its stroke
      const pts = []; for (let i = 0; i <= 6; i++) for (let k = 0; k <= 2; k++) pts.push([r.x + 1 + (r.w - 2) * i / 6, r.y + r.h * (0.25 + 0.25 * k)]);
      for (const s of shapes) {
        if (s === tx || s.contains(tx) || tx.contains(s)) continue;
        if (s.tagName === 'text') { if (hit(r, R(s), 2)) { out.push(['word on word', name(tx) + ' / ' + name(s)]); break; } continue; }
        const b = R(s); if (!hit(r, b, 0)) continue;
        const st = getComputedStyle(s), filled = st.fill !== 'none' && +st.fillOpacity > 0.15, stroked = st.stroke !== 'none' && +st.strokeOpacity > 0.15 && parseFloat(st.strokeWidth) > 0;
        if (!filled && !stroked) continue;
        const m = s.getScreenCTM().inverse(); let inF = 0, onS = 0;
        for (const [x, y] of pts) { const q = new DOMPoint(x, y).matrixTransform(m); if (filled && s.isPointInFill(q)) inF++; if (stroked && s.isPointInStroke(q)) onS++; }
        if (onS > 0) { out.push([filled ? 'word cut by an edge' : 'line through word', name(tx)]); break; }
        if (filled && inF > 0 && inF < pts.length) { out.push(['word half on a shape', name(tx)]); break; }
      }
    }
  }
  return out;
}"""


def check(stage, unit, sec):
    from playwright.sync_api import sync_playwright
    spec, *_ = B.timeline(stage, unit, sec); d = B.work(stage, sec); hp = os.path.join(d, "check.html"); open(hp, "w").write(B.page(spec))
    times = sorted({round(st["start"] + st["dur"] * f, 2) for sc in spec["scenes"] for st in sc["steps"] for f in (0.05, 0.5, 0.97)} | {round(sc["end"] - 0.5, 2) for sc in spec["scenes"]})
    found = {}
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1280, "height": 720}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("file://" + hp); pg.wait_for_timeout(800)
        for e in errs: found.setdefault(("page error (render will fail)", e), 0.0)   # e.g. OUT of a card from an earlier scene
        for t in times:
            for kind, what in pg.evaluate(JS, t):
                found.setdefault((kind, what), t)
        br.close()
    for (kind, what), t in sorted(found.items(), key=lambda x: x[1]):
        print(f"{sec} {t:7.2f}s  {kind}: {what}")
    print(f"{sec}: {len(found)} problems at {len(times)} moments")
    return len(found)


if __name__ == "__main__":
    st, un = int(sys.argv[1]), int(sys.argv[2])
    sys.exit(1 if sum(check(st, un, s) for s in sys.argv[3:]) else 0)
