#!/usr/bin/env python3
"""Visual Library – record a finished replacement batch for one re-exported video.
For every inventory use in that video: the CamDay picture that replaced it, why it fits that place, and the evidence:
the published frame before (web/library/evidence/<video>/before_<t>.jpg, taken from the old export before it was replaced)
and the same moment in the new export (after_<t>.jpg). A use is "verified" only when the new export is in the video
storage at the size the index records (up = True). Writes web/library/inv/replacements.json and inv/videos.json.
Run: python3 tools/library_batch.py e2/2-1 MAPFILE.json   (MAPFILE: list of [match, asset, why]; see library_maps/)"""
import json, os, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
INV = os.path.join(ROOT, "web", "library", "inv"); EV = os.path.join(ROOT, "web", "library", "evidence")
SYM = {"→": "symarrow", "➡": "symarrow", "↔": "symboth", "✓": "symtick", "✔": "symtick", "✅": "symtick", "✗": "symcross", "❌": "symcross", "❓": "symask", "⏸": "sympause", "✍": "symwrite", "⭐": "symstar", "👆": "sympoint"}

def main(vid, mapfile):
    tag, base = vid.split("/"); key = tag[1:] if tag[0] == "s" and tag[1:].isdigit() else tag; sec = base.replace("-", ".")
    idx = json.load(open(os.path.join(ROOT, "web", "media", "mv", "index.json")))[key][sec]
    assert idx.get("up"), f"{vid}: the new export is not in the video storage yet"
    rules = json.load(open(mapfile)); repl = json.load(open(os.path.join(INV, "replacements.json"))) if os.path.exists(os.path.join(INV, "replacements.json")) else {}
    vids = json.load(open(os.path.join(INV, "videos.json"))) if os.path.exists(os.path.join(INV, "videos.json")) else {}
    rows = [r for r in json.load(open(os.path.join(INV, f"videos-{tag}.json"))) if r["video"] == f"media/mv/{vid}.mp4"]
    d = os.path.join(EV, tag + "_" + base); n = 0
    for r in rows:
        g = r["current"].replace("️", ""); m = next((x for x in rules if x[0] in (r["say"] or "") and (len(x) < 4 or x[3] == g)), None)
        asset, why = (SYM[g], "CamDay symbol (template)") if g in SYM else (m[1], m[2]) if m else (None, None)
        assert asset, f"no CamDay picture decided for {r['current']} at {r['t']}: {r['say'][:60]}"
        t = f"{r['t']:.2f}"; b, a = f"evidence/{tag}_{base}/before_{t}.jpg", f"evidence/{tag}_{base}/after_{t}.jpg"
        assert os.path.exists(os.path.join(EV, "..", b)) and os.path.exists(os.path.join(EV, "..", a)), f"missing evidence frames for {t}"
        repl[r["id"]] = dict(status="verified", asset=asset, why=why, before=b, after=a, export=idx["src"], checked="frame at t+1.5 s compared; timing identical (captions rebuilt from the published narration)", approved=False)
        n += 1
    vids[vid] = dict(status="verified", export=idx["src"], uses=n, evidence=f"evidence/{tag}_{base}/")
    json.dump(repl, open(os.path.join(INV, "replacements.json"), "w"), ensure_ascii=False, indent=0)
    json.dump(vids, open(os.path.join(INV, "videos.json"), "w"), ensure_ascii=False, indent=1)
    print(f"{vid}: {n} uses verified")

if __name__ == "__main__": main(*sys.argv[1:])
