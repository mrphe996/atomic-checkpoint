#!/usr/bin/env python3
"""CamDay Visual Library – render every variant of every family once (Chromium), check it and count it.
For each variant: draw its SVG, rasterise it at 160×120, hash the pixels (SHA-256, first 16 hex). A variant counts only if
it rendered, is not blank, and its pixels differ from every variant counted before it (exact duplicates are dropped and
listed). Machine checks: the answer layer exists when the family has an answer, and student mode removes it.
Writes web/library/kho/<family>.json (per variant index: hash or the index it duplicates) and kho/summary.json.
Run: python3 tools/library_render.py [family …]"""
import json, os, sys, time
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
WEB = os.path.join(ROOT, "web"); OUT = os.path.join(WEB, "library", "kho")
SCRIPTS = ["art1.js", "art2.js", "library/lib.js", "library/scenes/maths-fraction-shape.js", "library/scenes/sci7-rust-nails.js", "library/scenes/esl6-carnivorous-plants.js", "library/kho.js", "library/fam/maths.js", "library/fam/science.js", "library/fam/esl.js"]
JS = r"""async ([id, from, to]) => {
  const f = CamKho.FAM[id], all = CamKho.list(id), out = [], cv = document.createElement('canvas'); cv.width = 160; cv.height = 120; const cx = cv.getContext('2d', { willReadFrequently: true });
  const one = async (i) => { const p = all[i]; let s; try { s = CamKho.svg(id, p, 'teacher'); } catch (e) { return [i, 'ERR ' + e.message]; }
    const st = CamKho.svg(id, p, 'student'), hasAns = s.includes('data-layer="answer"'), leak = st.includes('data-layer="answer"');
    const img = new Image(); img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(s);
    try { await img.decode(); } catch (e) { return [i, 'ERR decode']; }
    cx.fillStyle = '#fff'; cx.fillRect(0, 0, 160, 120); cx.drawImage(img, 0, 0, 160, 120); const px = cx.getImageData(0, 0, 160, 120).data;
    let mn = 255, mx = 0; for (let k = 0; k < px.length; k += 16) { mn = Math.min(mn, px[k]); mx = Math.max(mx, px[k]); }
    const h = [...new Uint8Array(await crypto.subtle.digest('SHA-256', px))].slice(0, 8).map(b => b.toString(16).padStart(2, '0')).join('');
    return [i, h, mx - mn < 10 ? 'blank' : !hasAns && f.interact ? 'no answer layer' : leak ? 'answer leaks' : (f.purpose(p) || '').length < 8 ? 'no purpose' : ''];
  };
  for (let i = from; i < to; i++) out.push(await one(i));   // one at a time: the canvas is shared
  return out; }"""

def save(summ, path):
    """totals from the per-family records; written after every family so a stopped run keeps what it finished"""
    F = summ["families"].values()
    summ.update(variants=sum(f["rendered"] for f in F), dupes=sum(f["dupes"] for f in F), failed=sum(f["failed"] for f in F), checked=sum(f["checked"] for f in F), approved=sum(f["approved"] for f in F), goal=200000)
    json.dump(summ, open(path, "w"), ensure_ascii=False, indent=1)

def main(only):
    os.makedirs(OUT, exist_ok=True)
    page_html = "<!doctype html><meta charset=utf-8><body>" + "".join(f"<script src='file://{os.path.join(WEB, s)}'></script>" for s in SCRIPTS)
    hp = "/tmp/kho_render.html"; open(hp, "w").write(page_html)
    summ_p = os.path.join(OUT, "summary.json"); summ = json.load(open(summ_p)) if os.path.exists(summ_p) else {"families": {}}
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.goto("file://" + hp); pg.wait_for_timeout(500)
        assert not errs, errs
        fams = pg.evaluate("Object.values(CamKho.FAM).map(f => ({ id: f.id, v: f.v, subject: f.subject, stages: f.stages, n: CamKho.list(f.id).length }))")
        for F in fams:
            if only and F["id"] not in only: continue
            t0 = time.time(); seen = {}; hashes = []; dupes = []; bad = []
            for a in range(0, F["n"], 400):
                if a and a % 8000 == 0: pg.reload(); pg.wait_for_timeout(500)   # a fresh page now and then: decoded images pile up in a long run
                for i, h, *rest in pg.evaluate(JS, [F["id"], a, min(F["n"], a + 400)]):
                    issue = rest[0] if rest else ""
                    if h.startswith("ERR") or issue: bad.append([i, issue or h]); hashes.append(None); continue
                    if h in seen: dupes.append([i, seen[h]]); hashes.append(None); continue
                    seen[h] = i; hashes.append(h)
            ok = sum(1 for h in hashes if h)
            json.dump({"id": F["id"], "v": F["v"], "n": F["n"], "hash": hashes, "dupes": dupes, "bad": bad}, open(os.path.join(OUT, F["id"] + ".json"), "w"), separators=(",", ":"))
            summ["families"][F["id"]] = {"v": F["v"], "subject": F["subject"], "stages": F["stages"], "generated": F["n"], "rendered": ok, "dupes": len(dupes), "failed": len(bad), "checked": ok, "approved": 0, "date": time.strftime("%Y-%m-%d")}
            save(summ, summ_p)
            print(f"{F['id']:16} {F['n']:7} generated  {ok:7} counted  {len(dupes):5} duplicates  {len(bad):4} failed  ({time.time() - t0:.0f}s)", flush=True)
        parts = pg.evaluate("Object.keys(CamKho.PARTS).length"); arts = pg.evaluate("Art.names().length"); scenes = pg.evaluate("Object.keys(CamLib.REG).length")
        br.close()
    summ.update(base=parts + arts, base_parts=parts, base_drawings=arts, scenes=scenes); save(summ, summ_p)
    print("variants counted:", summ["variants"], " duplicates:", summ["dupes"], " failed:", summ["failed"])

if __name__ == "__main__": main(sys.argv[1:])
