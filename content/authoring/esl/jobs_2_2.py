#!/usr/bin/env python3
"""ESL Stage 2, lesson 2.2 Jobs: a picture lesson of its own instead of the older film "What are you wearing?" (clothes; Codex check L34, 24 Dec 2026).
The film stays on the page as an extra (`xv`): it has no pause questions there and is not needed to finish the lesson.
Writes the lesson (cards, check questions, rule) into web/content and, when it is on this machine, the private copy; web/media/mv/index.json: `up` off, so apply.py e2 does not attach the film again.
When a film for Jobs exists: give it its own index entry with `up` and times for 2.2-k1 and 2.2-k2, run apply.py e2, and take `xv` out if it is no longer wanted.
Usage: python3 content/authoring/esl/jobs_2_2.py   (running it twice gives the same result)"""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
one = lambda n, z=200, h=230: {"kind": "scene", "h": h, "art": [["@" + n, 240, h / 2, z]]}
RULE = "Talk about a job: ‘She is a firefighter. She works at a fire station. She uses a hose.’ With he and she, the verb ends in -s: works, uses. Say has got, not have got."
WORDS = [("fireengine", "fire engine"), ("helmet", "helmet"), ("boots", "boots"), ("glove", "gloves"), ("campfire", "fire")]
CARDS = [
    {"k": "idea", "t": "She is a firefighter.", "p": ["This is Miss Dilov.", "**She is** a firefighter."], "fig": one("firefighter")},
    {"k": "idea", "t": "She works at a fire station.", "p": ["**She works at** a fire station."], "fig": one("firestation")},
    {"k": "idea", "t": "She uses a hose.", "p": ["**She uses** a hose.", "Water comes out of the hose. It puts out the fire."], "fig": {"kind": "scene", "h": 230, "art": [["@hose", 170, 115, 190], ["@fire", 345, 130, 130]]}}]
def ask(n, after, prompt, right, wrong, reason):
    o = [{"t": t, "ok": ok, "fb": fb, "e": e} for t, e, ok, fb in [(*right, True, "Correct.")] + [(t, e, False, fb) for t, e, fb in wrong]]
    o = o[n:] + o[:n]   # the right answer is not always first
    return {"id": f"2.2-k{n}", "t": n, "after": after, "review": [0, 0], "note": "Check question",
            "q": {"id": f"e2u02s2k0{n}v2", "type": "mcq", "prompt": prompt, "diff": "M", "obj": "O2", "skill": "Reasoning", "reason": reason, "options": o}}
STOPS = [
    ask(1, 1, "Where does she work?", ("at a fire station", "@firestation"), [("at a school", "@school", "Teachers work at a school."), ("at a hospital", "@hospital", "Nurses work at a hospital.")], "She works at a fire station."),
    ask(2, 2, "What does she use?", ("a hose", "@hose"), [("a ball", "@ball", "A ball does not put out a fire."), ("a guitar", "@guitar", "A guitar does not put out a fire.")], "She uses a hose.")]
def lesson(s, film):
    old = {b["t"]: b for b in s["lesson"]}
    words = dict(old["New words"], fig={"kind": "scene", "h": 130, "art": [["@" + a, 48 + 96 * i, 52, 84] for i, (a, _) in enumerate(WORDS)], "text": [[w, 48 + 96 * i, 116, 17] for i, (_, w) in enumerate(WORDS)]})
    rule = dict(old["She is… She works at… She uses…"], p=[RULE, "Example: She is a firefighter.", "Example: She works at a fire station.", "Example: She uses a hose."])
    s["lesson"] = CARDS + [words, rule, old["Miss Dilov's job"]]; s["stops"] = STOPS; s.pop("lv", None)
    s["xv"] = {"title": "What are you wearing?", **{k: film[k] for k in ("src", "poster", "srt", "dur", "captions", "burned") if k in film}}
    for k in ("req", "grq"):
        for q in s[k]:
            if q.get("tap", {}).get("why"): q["tap"]["why"] = RULE
if __name__ == "__main__":
    ip = os.path.join(ROOT, "web/media/mv/index.json"); ix = json.load(open(ip, encoding="utf-8")); film = ix["e2"]["2.2"]
    if film["up"]: film["up"] = False; open(ip, "w", encoding="utf-8").write(json.dumps(ix, ensure_ascii=False, indent=1))
    for p, sep in (("web/content/stage22-unit02.json", (", ", ": ")), ("content/private/align/esl/keyed/stage22-unit02.json", (",", ":"))):
        f = os.path.join(ROOT, p)
        if not os.path.exists(f): continue
        d = json.load(open(f, encoding="utf-8")); lesson(next(s for s in d["sections"] if s["id"] == "2.2"), film)
        open(f, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=sep)); print("written", p)
