#!/usr/bin/env python3
"""Writes the moving-drawing library of each stage (content/authoring/maths_video/lib_sc<N>.py, LIBRARY) as SVG files in
web/library/anim/sc<N>/, with a list (index.json) and a page to browse them (web/library/anim/index.html).
  python3 tools/lib_preview.py 8"""
import importlib, json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "content", "authoring"))
for st in sys.argv[1:]:
    lib = importlib.import_module(f"maths_video.lib_sc{st}")
    out = os.path.join(ROOT, "web", "library", "anim", f"sc{st}"); os.makedirs(out, exist_ok=True)
    items = []
    for name, f in lib.LIBRARY.items():
        open(os.path.join(out, name + ".svg"), "w").write(f().replace("<svg ", "<svg style=\"font-family:Inter,Arial,sans-serif;font-weight:800\" ", 1))
        items.append({"name": name, "file": f"sc{st}/{name}.svg", "parts": (f.__doc__ or "").strip()})
    json.dump(items, open(os.path.join(out, "index.json"), "w"), ensure_ascii=False, indent=1)
    print(f"Science Stage {st}: {len(items)} drawings → {out}")
stages = sorted(d[2:] for d in os.listdir(os.path.join(ROOT, "web", "library", "anim")) if d.startswith("sc"))
open(os.path.join(ROOT, "web", "library", "anim", "index.html"), "w").write("""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Camday – moving drawings by stage</title>
<meta name="robots" content="noindex"><style>body{margin:0;padding:24px;background:#FFFDF6;font:16px Inter,Arial,sans-serif;color:#1B2433}
h2{margin:28px 0 12px}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:16px}
figure{margin:0;background:#fff;border-radius:18px;padding:14px;box-shadow:0 4px 18px rgba(27,36,51,.08)}figure img{width:100%}
figcaption b{display:block;margin:8px 0 4px}figcaption small{color:#556}</style></head><body><h1>Moving drawings for lesson videos</h1>
<script>const S=""" + json.dumps(stages) + """;(async()=>{for(const s of S){const L=await (await fetch('sc'+s+'/index.json')).json();
const h=document.createElement('h2');h.textContent='Science Stage '+s+' ('+L.length+')';document.body.append(h);const g=document.createElement('div');g.className='g';
for(const x of L){const f=document.createElement('figure');f.innerHTML='<img alt=""><figcaption><b></b><small></small></figcaption>';f.querySelector('img').src=x.file;
f.querySelector('b').textContent=x.name;f.querySelector('small').textContent=x.parts;g.append(f)}document.body.append(g)}})();</script></body></html>""")
