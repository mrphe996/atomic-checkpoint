#!/usr/bin/env python3
"""Science Stages 3–6: put "Read the lesson" into the app (web/content/stageS-unitNN.json → section `read`) from
content/authoring/science_read/sS_uNN.py (built with science_read/primary.py), with pictures from the same lesson's video drawings:
each hook, key idea and mistake block gets the best-matching drawing of its own lesson (each drawing once per lesson).
Then print the books: python3 tools/build_books.py sS [units].   Usage: python3 tools/primary_read.py 3 [units …]"""
import importlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import video_figs as V


def unit(st, u):
    try: R = importlib.import_module(f"science_read.s{st}_u{u:02d}").READ
    except ModuleNotFoundError: return 0
    K = V.Pick(st, u); f = os.path.join(V.ROOT, "web/content", f"stage{st}-unit{u:02d}.json"); d = json.load(open(f, encoding="utf-8")); n = 0
    for s in d["sections"]:
        if s["id"] not in R: continue
        blocks = json.loads(json.dumps(R[s["id"]]["blocks"])); used = set()
        for b in blocks:
            if b["k"] not in ("hook", "idea", "mistake"): continue
            for sc, i in K.ranked(V.terms(" ".join([b["t"]] + b["p"])), s["id"]):
                if K.D[i]["sec"] != s["id"] or i in used or sc < V.LIMIT_MINE: continue
                g = K.fig(i, set())
                if g: b["fig"] = g; used.add(i); n += 1; break
        s["read"] = blocks
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False); K.write()
    print(f"stage{st}-unit{u:02d}: Read the lesson for {sum(1 for s in d['sections'] if s['id'] in R)} lessons, {n} pictures")
    return 1


if __name__ == "__main__":
    st = int(sys.argv[1])
    for u in [int(x) for x in sys.argv[2:]] or range(1, 7): unit(st, u)
