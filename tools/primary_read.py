#!/usr/bin/env python3
"""Science Stages 3–6: put "Read the lesson" into the app (web/content/stageS-unitNN.json → section `read`) from
content/authoring/science_read/sS_uNN.py (built with science_read/primary.py), with pictures from the same lesson's video drawings:
each hook, key idea and mistake block gets the best-matching drawing of its own lesson; a drawing is used at most twice per lesson, never as the same still twice.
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
        blocks = json.loads(json.dumps(R[s["id"]]["blocks"])); used = {}
        for b in blocks:
            if b["k"] not in ("hook", "idea", "mistake"): continue
            for sc, i in K.ranked(V.terms(" ".join([b["t"]] + b["p"])), s["id"]):
                # a video reuses one drawing over several scenes (labels appear one by one): at most twice per lesson, never the same still twice
                if K.D[i]["sec"] != s["id"] or used.get(K.D[i]["svg"], 0) >= 2 or sc < V.LIMIT_MINE: continue
                g = K.fig(i, set())
                if g and g["f"] not in used: b["fig"] = g; used[g["f"]] = 1; used[K.D[i]["svg"]] = used.get(K.D[i]["svg"], 0) + 1; n += 1; break
        s["read"] = blocks
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False); K.write()
    print(f"stage{st}-unit{u:02d}: Read the lesson for {sum(1 for s in d['sections'] if s['id'] in R)} lessons, {n} pictures")
    return 1


if __name__ == "__main__":
    st = int(sys.argv[1])
    for u in [int(x) for x in sys.argv[2:]] or range(1, 7): unit(st, u)
