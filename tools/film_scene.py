"""Runs with the code of the day a film was made (tools/film_patch.py takes it out of the history): the page with the film's own pictures, as published (O.html) and with the words of content/authoring/film_swaps.py (N.html).
  python3 tools/film_scene.py <folder with that code> <job.json>
The times come from the published subtitles: a spoken step starts with its first sentence and lasts until the pause before the next one."""
import copy, importlib.util, json, os, re, sys

tree, job = sys.argv[1], json.load(open(sys.argv[2])); J = lambda *p: os.path.join(tree, *p)
sys.path[:0] = [J("tools", "maths_video"), J("content", "authoring"), J("content", "authoring", "esl"), J("content", "authoring", "maths_video")]
import build as B

st, unit, sec, caps = job["stage"], job["unit"], job["sec"], job["caps"]; RATE = B.RATE
if hasattr(B, "old_voice"): B.old_voice = lambda *a: None   # the subtitles give the times, not the first recording
real = B.lesson(st, unit, sec); norm = lambda x: re.sub(r"[^a-z0-9]", "", re.sub(r"<[^>]+>", "", x).lower()); parts = lambda t: [p for p in re.split(r"(?<![ap]\.m\.)(?<=[.!?])\s+", t.strip()) if norm(p)]


def run(scenes, dur, starts=None, pcm=None):
    """the film's own timeline for steps of these lengths"""
    B.lesson = lambda *a: (copy.deepcopy(scenes), real[1])
    for i in range(len(dur)): open(os.path.join(B.work(st, sec), f"p{i:03d}.wav"), "w").close()
    size = lambda i: int(round(dur[i] * RATE)) * 2
    B.pcm = lambda p, *a: (lambda i: pcm[int(starts[i] * RATE) * 2:][:size(i)].ljust(size(i), b"\0") if pcm else bytes(size(i)))(int(re.search(r"p(\d+)\.\w+$", p)[1]))
    return B.timeline(st, unit, sec)


B.lesson = lambda *a: (copy.deepcopy(real[0]), real[1]); text = B.paragraphs(st, unit, sec); n = len(text); greeting = caps[0][0] < 3   # the first films have no subtitle for the greeting
if not greeting: caps = [[.6, ""]] + caps
at = [p[0] for p in run(real[0], [1.0] * n)[1]]; gap = [b - a - 1 for a, b in zip(at, at[1:])]; start, i = [None] * n, 0
last = real[0][-1]["steps"][-1].get("pause"); bye = job["times"][last] - .35 + gap[-1] if last else job["dur"] - 4.1   # no goodbye in the subtitles: the closing card of a film on its old voice is silent and comes after the last pause card, or 1.2 + .4 + 2.5 s before the end (build.py)
for k, t in enumerate(text):
    s = parts(t)
    if not s: continue   # a silent step
    j = 0 if k == 0 else next((j for j in range(i, len(caps)) if norm(caps[j][1])[:9 if k == n - 1 else None] == norm(s[0])[:9 if k == n - 1 else None]), None)   # greeting and goodbye may be spelled otherwise
    assert j is not None or k == n - 1, ("not in the subtitles", t[:80])
    start[k], i = bye if j is None else caps[j][0], (j or 0) + (len(s) if k else 1)
dur = [1.2] * n
for k in range(n - 1, -1, -1):
    if start[k] is None: start[k] = start[k + 1] - gap[k] - 1.2
    else: dur[k] = round(start[k + 1] - start[k] - gap[k], 3) if k + 1 < n else max(.5, job["dur"] - start[k] - .4)
s = parts(text[0])
if not greeting: dur[0] = start[1] - (run(real[0], [10.0] * n)[1][1][0] - 10)
elif len(s) > 1: dur[0] = (caps[len(s) - 1][0] - .6) * sum(map(len, s)) / sum(map(len, s[:-1]))
old = run(real[0], dur, start, open(job["old"], "rb").read())[0]; steps = [q for z in old["scenes"] for q in z["steps"]]; off = max(abs(x["start"] - y) for x, y in zip(steps, start[1:])); assert off < .06, ("the steps do not start where the film has them", off)
off = {q["pause"]: round(q["start"] + q["dur"] + .35 - job["times"][q["pause"]], 2) for q in steps if q.get("pause")}; assert max(map(abs, off.values())) < .06, ("the pause cards do not come where the film has them", off)   # S43: a strip of the last card lay on the mantle 0.9 s too early

spec = importlib.util.spec_from_file_location("film_swaps", job["swaps"]); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
scenes = copy.deepcopy(real[0]); c = F.FILMS[job["name"]]; swap = lambda q, e: sorted([x for x in q if not any(a <= x[0] < b for a, b, _ in e["caps"])] + [x for _, _, z in e["caps"] for x in z])
if c.get("after"): past = F.FILMS[c["after"]]; past["pic"](scenes); q = swap(old["caps"], past); old = run(scenes, dur, start, open(job["old"], "rb").read())[0]; old["caps"] = q   # the film shows these changes already
if c.get("pic"): c["pic"](scenes)
new = run(scenes, dur, start, open(job["old"], "rb").read())[0]; pcm = open(job["new"], "rb").read()
if old.get("caps"): new["caps"] = swap(old["caps"], c)
if old.get("talk"):   # the mouth of the guide follows the new voice in the changed seconds
    talk = []
    for t, lv in old["talk"]:
        piece = None
        for i, v in enumerate(lv):
            x = t + i / B.FPS
            if any(p - .04 <= x < q for p, q in c["mute"]): piece = None
            elif piece is None: piece = [round(x, 3), [v]]; talk.append(piece)
            else: piece[1].append(v)
    said = [t for _, t, _ in c["say"]] + [t for *_, t in c.get("keep", [])]; new["talk"] = talk + [[p, B.loudness(pcm[int(p * RATE) * 2:int(q * RATE) * 2])] for p, q in c["mute"] if any(p <= t < q for t in said)]   # seconds without a sentence: the mouth stays shut (the loudness of a piece is measured against itself)
spans = [[a["start"] - .3, a["end"] + .3] for a, b in zip(old["scenes"], new["scenes"]) if json.dumps(a, sort_keys=True) != json.dumps(b, sort_keys=True)]
if old.get("caps"):   # all the seconds that show another subtitle: it stays until the next one comes
    live = lambda q, t: next((x for s, x in reversed(q) if s <= t), ""); cut = sorted({t for q in (old["caps"], new["caps"]) for t, _ in q} | {job["dur"]})
    spans += [[p - .3, q + .3] for p, q in zip(cut, cut[1:]) if live(old["caps"], p) != live(new["caps"], p)]
if old.get("talk"): spans += [[p - .2, q + .3] for p, q in c["mute"]]
if c.get("win"): spans = [c["win"]]
if c.get("lesson"): new["bye"] += f'<br><span style="font-size:30px;font-weight:500">Now practice Lesson {c["lesson"]} on Camday.</span><!--'   # the closing card names the lesson the film stands in; the engine's own line goes into the open comment
moves = [w for z in new["scenes"] for q, r in zip(z["steps"], z["steps"][1:] + [dict(start=z["end"])]) for a in q.get("do", []) if a["a"] == "pausecard" for t, u in ((q["start"] + a.get("at", .2), r["start"] - .3),) for w in ([t - .1, t + .7], [u - .1, u + .45])]   # a pause card opens and closes
for name, x in (("O", old), ("N", new)): open(os.path.join(job["out"], name + ".html"), "w").write(B.page(x))
json.dump(dict(spans=spans, moves=moves, titles=[[round(a["start"], 2), b["title"]] for a, b in zip(old["scenes"], new["scenes"]) if a["title"] != b["title"]]), open(os.path.join(job["out"], "res.json"), "w"))
