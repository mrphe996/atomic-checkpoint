"""Layout check for ESL lesson videos, without audio and without rendering: builds every lesson's page in the real video engine
(silent clips stand in for the narration), stops at the end of every step and measures the text that is on screen.
Reports text drawn over other text, under the caption bar, under the guide, or off the stage.

  python3 tools/maths_video/layout_check.py 203 204 205      → one line per lesson that has a problem; exit code 1 if any
  python3 tools/maths_video/layout_check.py 205 1.1          → only that lesson
  SHOT=/tmp/shots python3 …                                  → also saves a picture of every problem found

shortcut: measures text items (.it) only, not pictures or tables; add them here if a picture is ever found over text."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

JS = """times => times.map(([si, t]) => { seek(t);
  const st = document.getElementById('stage').getBoundingClientRect(), sc = document.querySelectorAll('#stage > .scene')[si];
  const seen = n => { let o = 1; for (let e = n; e && e.id !== 'stage'; e = e.parentElement) o *= parseFloat(getComputedStyle(e).opacity); return o > 0.5; };
  const box = r => [Math.round(r.left - st.left), Math.round(r.top - st.top), Math.round(r.right - st.left), Math.round(r.bottom - st.top)];
  const ink = n => { const r = document.createRange(); r.selectNodeContents(n); return [...r.getClientRects()].filter(x => x.width > 2 && x.height > 2).map(box); };
  const one = q => [...document.querySelectorAll(q)].filter(seen).map(n => box(n.getBoundingClientRect()));
  return { its: [...sc.querySelectorAll('.it')].filter(seen).map(n => ({ text: n.textContent.slice(0, 40), rects: ink(n) })), cap: one('#stage > .capbar'), guide: one('#stage > .guide') }; })"""


def hit(a, b, m=4):   # two boxes share more than m pixels each way
    return min(a[2], b[2]) - max(a[0], b[0]) > m and min(a[3], b[3]) - max(a[1], b[1]) > m


def problems(shot):
    out, its = [], shot["its"]
    for i, a in enumerate(its):
        for b in its[i + 1:]:
            if any(hit(x, y) for x in a["rects"] for y in b["rects"]): out.append(f"text over text: “{a['text']}” / “{b['text']}”")
        if any(hit(x, c) for x in a["rects"] for c in shot["cap"]): out.append(f"under the caption bar: “{a['text']}”")
        if any(hit(x, g) for x in a["rects"] for g in shot["guide"]): out.append(f"under the guide: “{a['text']}”")
        if any(x[0] < 0 or x[2] > 1280 or x[1] < 56 or x[3] > 720 for x in a["rects"]): out.append(f"off the stage: “{a['text']}”")
    return out


LEN = {}   # timeline() reads the clip lengths: each clip is silence as long as its words would take (empty files, the length is kept here)


def check(pg, stage, unit, sec):
    d = B.work(stage, sec)
    for i, p in enumerate(B.paragraphs(stage, unit, sec)): f = os.path.join(d, f"p{i:03d}.wav"); open(f, "w").close(); LEN[f] = int(B.RATE * max(1, len(p) / 14))
    spec = B.timeline(stage, unit, sec)[0]
    hp = os.path.join(d, "page.html"); open(hp, "w").write(B.page(spec)); pg.goto("file://" + hp); pg.wait_for_timeout(300)
    times = [(si, st["start"] + st["dur"]) for si, sc in enumerate(spec["scenes"]) for st in sc["steps"]]
    found = {}
    for (si, t), shot in zip(times, pg.evaluate(JS, times)):
        for p in problems(shot):
            key = f"{spec['scenes'][si]['title']}: {p}"
            if key not in found and os.environ.get("SHOT"):   # SHOT=folder: keep a picture of each problem
                pg.evaluate(f"seek({t})"); pg.query_selector("#stage").screenshot(path=os.path.join(os.environ["SHOT"], f"{B.TAG(stage)}_{sec}_{len(found)}.jpg"), type="jpeg", quality=70)
            found[key] = 1
    return list(found)


if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    B.work = lambda stage, sec: (os.makedirs(f"/tmp/mv/layout/{stage}_{sec}", exist_ok=True), f"/tmp/mv/layout/{stage}_{sec}")[1]   # never touch a real render's folder
    B.pcm = lambda path: b"\0\0" * LEN[path]
    stages = [int(a) for a in sys.argv[1:] if a.isdigit()]; only = [a for a in sys.argv[1:] if "." in a]
    idx = json.load(open(os.path.join(B.WEB, "media", "mv", "index.json"))); bad = 0
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1280, "height": 720})
        for stage in stages:
            for sec, e in sorted(idx[B.TAG(stage)].items(), key=lambda x: [int(n) for n in x[0].split(".")]):
                if e.get("from") or (only and sec not in only): continue   # a reused older video is not built from this script
                try: found = check(pg, stage, int(sec.split(".")[0]), sec)
                except Exception as err: found = [f"could not build: {type(err).__name__} {err}"]
                if found: bad += 1; print(f"{B.TAG(stage)} {sec}: " + " | ".join(found))
        br.close()
    print(f"{bad} lessons with a layout problem"); sys.exit(1 if bad else 0)
