"""Stage 7–9 English (stage from the script name check_esl_sN.py), per unit, from the built web content (no browser): every lesson has a video with ≥7 pauses that match
the pause questions, a Reading round, a Revision Note; grammar lessons have ≥27 practice tasks, ≥2/3 typed; the Unit Test
has two 29-item papers; every original track used is on disk. Usage: python3 tests/check_esl_s8.py 1 [2 …]"""
import json, os, sys, importlib
ROOT = os.path.join(os.path.dirname(__file__), "..")
ST = int(os.path.basename(__file__)[len("check_esl_s"):-3])
sys.path.insert(0, f"{ROOT}/content/authoring/esl"); BK = importlib.import_module(f"bank{ST}")
GRAMMAR = {k for k, v in BK.BANK.items() if "a" in v}   # main grammar lessons; light lessons keep the template rounds
bad = 0
def ok(c, m):
    global bad; bad += not c; print(("PASS  " if c else "FAIL  ") + m)

for n in map(int, sys.argv[1:] or ["2"]):
    d = json.load(open(f"{ROOT}/web/content/stage2{ST}-unit{n:02d}.json"))
    for s in d["sections"]:
        sid, lv, st = s["id"], s.get("lv"), s.get("stops", [])
        ok(bool(lv and lv.get("src")) and len(st) >= 7, f"{sid} video {lv and lv.get('src')} with {len(st)} pause questions")
        ok(bool(s.get("rd")), f"{sid} Reading round")
        ok(any(p.get("kind") == "revision" for p in s.get("pdf", [])), f"{sid} Revision Note")
        qs = [q for k in ("req", "prac", "adv", "more") for q in s.get(k, [])]
        if sid in GRAMMAR:
            typed = sum(q["type"] in ("short", "cloze", "para", "repeat") for q in qs)
            ok(len(qs) >= 27 and typed * 3 >= len(qs) * 2, f"{sid} practice {len(qs)} tasks, {typed} typed")
    for P in "AB":
        ok(len(d["tests"][P]) == 29, f"Unit {n} test paper {P}: {len(d['tests'][P])} items")
    tracks = {a.split(":", 1)[1] for a in json.dumps(d).split('"') if a.startswith(f"cup:ge{ST}/")}
    ok(all(os.path.exists(f"{ROOT}/web/media/esl/cup/{t}.mp3") for t in tracks), f"Unit {n} original audio on disk: {sorted(tracks)}")
sys.exit(1 if bad else 0)
