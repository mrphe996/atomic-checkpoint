#!/usr/bin/env python3
"""Pictures of each unit experiment's bench as it starts (no moves made), for the printed lesson books.
Builds the experiment with the app's own code on the dev server (node tools/dev-server.mjs) and screenshots the bench.
→ web/media/xp/s{stage}u{NN}-bench.webp and web/media/xp/print.json (title, aim, task, steps – the text the book prints)   Usage: python3 tools/xp_pics.py 7 8 9 | s7u08"""
import json, os, sys
from playwright.sync_api import sync_playwright
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); BASE = os.environ.get("BASE", "http://localhost:8765/")
JS = """async id => { const def = await CamExp.load(id); if (!def || !def.build) return false;
  const K = CamExp.kit, box = document.createElement('div'); box.id = 'xpshot'; box.style.cssText = 'position:fixed;left:0;top:0;width:960px;background:#fff;z-index:99999';
  document.body.append(box); const nop = () => {};
  const api = { say: nop, slip: nop, done: nop, is: () => false, side: document.createElement('div'), rec: { missions: {} }, save: nop, rnd: K.rnd, shuffle: K.shuffle,
    S: K.S, H: K.H, wait: K.wait, tone: nop, demoing: false, hand: () => Promise.resolve() };
  const inst = def.build(box, api) || {}; await new Promise(r => setTimeout(r, 600)); if (inst.stop) try { inst.stop(); } catch (e) {} return { title: def.title, aim: def.aim || '', goal: def.goal || '', task: (def.brief || {}).task || '', todo: (def.brief || {}).todo || [], missions: (def.missions || []).map(m => m.t) }; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs = []
    PJ = os.path.join(ROOT, "web/media/xp/print.json"); meta = json.load(open(PJ)) if os.path.exists(PJ) else {}
    for a in sys.argv[1:]:   # a whole stage (7) or one unit (s7u08)
        st = int(a[1] if a[0] == 's' else a)
        for u in [int(a[3:])] if a[0] == 's' else range(1, 15):
            pg = b.new_page(viewport={"width": 960, "height": 700}, device_scale_factor=2, reduced_motion="reduce"); pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(BASE); pg.wait_for_function("window.CamExp && CamExp.kit")
            m = pg.evaluate(JS, f"stage{st}-unit{u:02d}")
            if m:
                meta[f"s{st}u{u:02d}"] = m
                out = os.path.join(ROOT, "web/media/xp", f"s{st}u{u:02d}-bench.png"); pg.locator("#xpshot svg").first.screenshot(path=out)
                from PIL import Image; Image.open(out).convert("RGB").save(out[:-4] + ".webp", "WEBP", quality=88); os.remove(out); print(st, u, "ok")
            pg.close()
    b.close(); json.dump(meta, open(PJ, "w"), ensure_ascii=False, indent=1); print("page errors:", errs[:5])
