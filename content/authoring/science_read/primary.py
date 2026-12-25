# -*- coding: utf-8 -*-
"""Science Stages 3–6 "Read the lesson" + lesson book: a shorter Stage 7–9 format for younger learners (user, 13 Dec 2026).
A unit file gives, per lesson, only the text Camday writes for it: SPEC[sid] = P(hook, ideas, mistake, points).
Everything else comes from the lesson itself, so the reading, the video and Practice agree:
  - "Try it" questions = the lesson video's pause questions (with their answers and reasons)
  - Words to know = the lesson's vocabulary
  - Practice on paper = the lesson's Practice questions that work on paper (multiple choice, short answer, explain, table)
  - Can I …? = the lesson's objectives
Pictures (video drawings of the same lesson) are added to the app's copy by tools/primary_read.py.
make(st, u, SPEC) → READ[sid] = {"blocks": […], "book": {…}} in the Stage 7–9 shape, for tools/build_books.py."""
import json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))


def P(hook, ideas, mistake, points):
    """hook = (title, text); ideas = [(title, text), …]; mistake = (title, wrong idea, right idea); points = [key point, …]"""
    return {"hook": hook, "ideas": ideas, "mistake": mistake, "points": points}


PAPER = ("mcq", "multi", "short", "explain", "table", "num")


def paper_q(q):
    """an app question as a paper exercise {q, parts, a, fig} or None"""
    t = q.get("type")
    if t not in PAPER: return None
    if t in ("mcq", "multi"):
        opts = q.get("options") or []
        if not opts or len(opts) > 5: return None
        text = q["prompt"] + "  " + "   ".join(f"**{'ABCDE'[i]}** {o['t']}" for i, o in enumerate(opts))
        a = "; ".join(f"{'ABCDE'[i]} {o['t']}" for i, o in enumerate(opts) if o.get("ok"))
    elif t == "table":
        return None   # tables need their grid printed; they stay in the app
    elif t == "explain":
        text, a = q["prompt"], q.get("model") or q.get("reason") or ""
    elif t == "num":
        text, a = q["prompt"], str(q.get("answer")) + (" " + q["unit"] if q.get("unit") else "")
    else:
        text, a = q["prompt"], str((q.get("accept") or [""])[0])
    if not a: return None
    e = {"q": text, "parts": [], "a": a}
    if q.get("fig"): e["fig"] = q["fig"]
    return e


def make(st, u, SPEC):
    d = json.load(open(os.path.join(ROOT, "web", "content", f"stage{st}-unit{u:02d}.json"), encoding="utf-8")); READ = {}
    for s in d["sections"]:
        sp = SPEC.get(s["id"])
        if not sp: continue
        stops = [x["q"] for x in s.get("stops") or [] if x.get("q")]
        blocks = [{"k": "hook", "t": sp["hook"][0], "p": [sp["hook"][1]]}]
        for i, (t, p) in enumerate(sp["ideas"]):
            blocks.append({"k": "idea", "t": t, "p": [p]})
            if i < len(stops) and i < 2: blocks.append({"k": "try", "t": "Your turn", "p": [], "qq": stops[i]})
        w, r = sp["mistake"][1], sp["mistake"][2]
        blocks.append({"k": "mistake", "t": sp["mistake"][0], "p": [f"✗ {w}", f"✓ {r}"]})
        blocks.append({"k": "summary", "t": "Key points", "p": list(sp["points"])})
        ex, seen = [], set()
        for q in (s.get("prac") or []) + (s.get("adv") or []) + (s.get("req") or []):
            e = paper_q(q)
            if e and e["q"] not in seen and len(ex) < 5: seen.add(e["q"]); ex.append(e)
        for i, e in enumerate(ex):   # the same picture again under the next exercise says nothing new and fills a third of the page
            if e.get("fig") and e["fig"] in [x.get("fig") for x in ex[:i]]: del e["fig"]
        keys = [(v["w"], v["def"]) for v in s.get("vocab") or []][:8]
        check = [re.sub(r"\.$", "", (d["objectives"].get(o) or {}).get("t", "")) for o in s.get("objs") or []]
        READ[s["id"]] = {"blocks": blocks, "book": {"keys": keys, "intro": [], "examples": [], "exercise": ex,
                                                   "check": [f"Can I {c[0].lower() + c[1:]}?" for c in check if c], "look": [], "note": ""}}
    return READ
