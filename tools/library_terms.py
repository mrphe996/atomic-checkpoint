#!/usr/bin/env python3
"""Visual Library – term pictures (Hình minh hoạ thuật ngữ): every ESL vocabulary word, with its stage, lesson, meaning and
the ready-made picture it uses now (from content/authoring/esl/stageN*.py 'W word | meaning | picture').
The library page matches each word to a CamDay picture (Art drawings, people, animals, objects) or lists it as a drawing
request. Words given a CamDay drawing by hand are recorded in tools/library_maps/terms.json ({"stage:lesson:word": "art name"}).
Writes web/library/terms.json. Run: python3 tools/library_terms.py"""
import glob, json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
out, seen = [], set()
for f in sorted(glob.glob(os.path.join(ROOT, "content", "authoring", "esl", "stage[1-9]*.py"))):
    st = int(re.search(r"stage(\d)", f).group(1)); lesson = None
    for line in open(f, encoding="utf-8"):
        m = re.match(r"L (\d+\.\d+) \|\s*([^|]+)", line)
        if m: lesson, title = m.group(1), m.group(2).strip(); continue
        m = re.match(r"W ([^|]+)\|([^|]*)\|(.*)$", line.rstrip("\n"))
        if m and lesson:
            w = m.group(1).strip(); k = (st, lesson, w.lower())
            if k in seen: continue
            seen.add(k); out.append(dict(stage=st, lesson=lesson, title=title, word=w, meaning=m.group(2).strip(), current=m.group(3).strip()))
hand = json.load(open(os.path.join(ROOT, "tools", "library_maps", "terms.json"))) if os.path.exists(os.path.join(ROOT, "tools", "library_maps", "terms.json")) else {}
for t in out:
    h = hand.get(f"{t['stage']}:{t['lesson']}:{t['word']}") or hand.get(t["word"].lower())
    if h: t["art"] = h
json.dump(out, open(os.path.join(ROOT, "web", "library", "terms.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "words,", len({t['word'].lower() for t in out}), "different,", sum(1 for t in out if t.get("art")), "drawn by hand")
