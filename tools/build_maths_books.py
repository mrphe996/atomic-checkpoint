#!/usr/bin/env python3
"""Rebuild Maths 3–9 lesson books without touching the live lessons: takes only each section's `book` from the Maths notes
(maths_notes_v3.apply on a copy) and the exercise pictures from content/authoring/maths_notes_v4/exfigs.json (tools/maths_ex_figs.py),
then prints with tools/build_books.py (which uses the live lesson blocks). Usage: python3 tools/build_maths_books.py 7 [units …]"""
import copy, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "content", "authoring")); sys.path.insert(0, os.path.join(ROOT, "tools"))
from maths_notes_v3.apply import apply
import build_books
EXF = json.load(open(os.path.join(ROOT, "content/authoring/maths_notes_v4/exfigs.json")))
st = int(sys.argv[1]); units = [int(x) for x in sys.argv[2:]]
for u in units or range(1, 19):
    f = os.path.join(ROOT, "web", "content", f"stage{10 + st}-unit{u:02d}.json")
    if not os.path.exists(f): continue
    d = json.load(open(f, encoding="utf-8")); src, _ = apply(st, u, copy.deepcopy(d))
    for s, t in zip(d["sections"], src["sections"]):
        if t.get("book") is None: continue
        s["book"] = copy.deepcopy(t["book"])
        for i, e in enumerate(s["book"]["exercise"], 1):
            x = EXF.get(f"{st}:{s['id']}:{i}", {})
            if x.get("fig") and not e.get("fig"): e["fig"] = x["fig"]
            for k, g in x.get("parts", {}).items(): e["parts"][int(k)]["fig"] = g
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False)
build_books.build(st, units)
