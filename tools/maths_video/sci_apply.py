#!/usr/bin/env python3
"""Science 7–9: put each new lesson video's pause questions and new Practice into web/content/stage{7,8,9}-unitNN.json.
The questions are written with the video, in content/authoring/maths_video/sc{stage}_uNN.py:
  QS[sec]   = {stop id: question}   in the order the video asks them (the stops replace the old ones)
  PRAC[sec] = [questions]           new Practice, put first in the lesson's Practice (fill in, then match, then use it)
Only lessons whose video is in the video storage ("up": true in web/media/mv/index.json) are changed, unless --all
(--all is for local checks only: the lesson would pause an old video at the new questions).
Run before tools/maths_video/apply.py sc{stage}. Running it twice gives the same result.
Usage: python3 tools/maths_video/sci_apply.py 8 [units …] [--all]"""
import glob, importlib, json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "content", "authoring"))
args = [a for a in sys.argv[1:] if a != "--all"]; ALL = "--all" in sys.argv
stage, units = int(args[0]), {int(a) for a in args[1:]}
idx = json.load(open(os.path.join(ROOT, "web", "media", "mv", "index.json"))).get(f"sc{stage}", {})
n = 0
for f in sorted(glob.glob(os.path.join(ROOT, "web", "content", f"stage{stage}-unit[0-9][0-9].json"))):
    u = int(f[-7:-5])
    if units and u not in units: continue
    try: M = importlib.import_module(f"maths_video.sc{stage}_u{u:02d}")
    except ModuleNotFoundError: continue
    d = json.load(open(f, encoding="utf-8")); hit = False
    for s in d["sections"]:
        sid = s["id"]
        if sid not in getattr(M, "QS", {}) or not (ALL or idx.get(sid, {}).get("up")): continue
        s["stops"] = [{"id": k, "note": "", "q": q} for k, q in M.QS[sid].items()]
        new = getattr(M, "PRAC", {}).get(sid, []); ids = {q["id"] for q in new}
        s["prac"] = new + [q for q in s["prac"] if q["id"] not in ids]
        hit = True; n += 1
    if hit: json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False)
print(f"Science stage {stage}: {n} lessons given their video's questions")
