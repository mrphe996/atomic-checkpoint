#!/usr/bin/env python3
"""Maths 3–9: pictures for the "Practice on paper" exercises of the lesson books (user, 13 Dec 2026).
- An exercise about "the pie chart / bar chart / graph / table / number line / diagram" gets that figure from its lesson's notes.
- Otherwise the unit's own question-picture rule draws one (pic_primary.pic for Stages 3–6, the unit's _pic for 7–9): the exercise's
  numbers as a model with the answer left as '?'. Only one-part exercises, or a shared stem of a multi-part one, get a rule picture.
- Nothing is added to exercises that ask the learner to draw, copy, construct or design.
→ content/authoring/maths_notes_v4/exfigs.json {"3:1.1:2": {"fig": …} | {"parts": {"0": fig, …}}} (used by tools/build_books.py). Usage: python3 tools/maths_ex_figs.py 3 4 … 9"""
import glob, importlib, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "content", "authoring"))
OUT = os.path.join(ROOT, "content/authoring/maths_notes_v4/exfigs.json")
DRAW = re.compile(r"\b(draw|sketch|copy|construct|design|make up|make your own|write a (short )?story|plot)\b", re.I)
SKIP = {"7:11.2:3", "8:2.4:1", "8:4.1:1"}   # checked on the contact sheet: the rule picture shows the answer or means nothing here
REF = [(re.compile(r"\bpie chart\b", re.I), ("pie",)), (re.compile(r"\bbar (chart|graph)\b", re.I), ("barchart", "bars")), (re.compile(r"\b(line )?graph\b", re.I), ("linegraph", "graph", "coords", "scatter")),
       (re.compile(r"\bnumber line\b", re.I), ("numline",)), (re.compile(r"\btable\b", re.I), ("table", "dtable", "ctable"))]


SCALE = {"kind": "numline", "min": 0, "max": 1, "minor": 0, "ticks": [[0, "impossible"], [0.25, "unlikely"], [0.5, "even chance"], [0.75, "likely"], [1, "certain"]]}
CLOCK = lambda h: {"kind": "clock", "h": h, "m": 0}
# exercises that cannot be done well without a picture; drawn by hand from their own text (the answer stays for the learner)
MANUAL = {
    "6:15.1:2": {"fig": {"kind": "pie", "labels": ["mango", "apple", "banana", "orange"], "values": [4, 8, 5, 3]}},   # mango 4 of 20 = 1/5 (the answer)
    "4:8.3:1": {"parts": {str(k): CLOCK(h) for k, h in enumerate((1, 3, 4, 6))}},
    "7:5.1:5": {"parts": {"0": CLOCK(1), "1": CLOCK(7)}},
    "5:6.1:3": {"fig": {"kind": "cells", "cells": [[0, 1], [1, 1], [2, 1], [3, 1], [1, 0], [1, 2]], "cols": 4, "rows": 3}},
    "7:2.6:5": {"fig": {"kind": "ineq", "min": -2, "max": 7, "a": 0, "b": 5}},
    "4:11.2:3": {"fig": {"kind": "waffle", "n": 0}}, "7:16.3:3": {"fig": {"kind": "waffle", "n": 0}},
    "4:10.2:1": {"fig": {"kind": "venn", "sets": ["odd", "more than 10"]}},
    "3:15.2:1": {"fig": {"kind": "venn", "sets": ["even", "more than 10"]}},
    "4:4.1:2": {"fig": SCALE}, "7:13.1:4": {"fig": SCALE},
    "8:5.1:2": {"fig": {"kind": "parallel", "labels": {"c": "5x − 12", "e": "3x + 20"}}}, "8:5.1:3": {"fig": {"kind": "parallel", "labels": {"a": "81°", "e": "79°"}}},   # the rule read "are 5x − 12", "are 81°"
    "8:14.6:2": {"fig": {"kind": "coord", "x": [0, 7], "y": [0, 7], "polys": [{"pts": [[1, 1], [2, 1], [2, 2], [1, 2]], "l": "A"}]}},
    "9:13.4:2": {"fig": {"kind": "coord", "x": [0, 7], "y": [0, 11], "polys": [{"pts": [[1, 2], [3, 2], [1, 5]], "l": "T"}], "points": [{"x": 0, "y": 1, "l": "centre"}]}},
}


def lesson_fig(blocks, text):
    for rx, kinds in REF:
        m = rx.search(text)
        if m and re.search(r"\b(the|this|that)\s+$", text[:m.start()], re.I):   # 'the pie chart', not 'a plumber's charge graph'
            words = {w.lower() for w in re.findall(r"[A-Za-z]{3,}", text)}
            figs = [b["fig"] for b in blocks if (b.get("fig") or {}).get("kind") in kinds]
            # a chart with labels must be the one the exercise talks about (its words appear on it)
            figs = [g for g in figs if not g.get("labels") or words & {w.lower() for l in g["labels"] for w in re.findall(r"[A-Za-z]{3,}", str(l))}]
            return figs[0] if len(figs) == 1 else None
    return None


def main(stages):
    import maths_notes_v4.pic_primary as PP
    out = json.load(open(OUT)) if os.path.exists(OUT) else {}; tot = [0, 0, 0]
    for st in stages:
        for k in [k for k in out if k.startswith(f"{st}:")]: del out[k]
        for f in sorted(glob.glob(os.path.join(ROOT, f"content/authoring/maths_notes_v4/s{st}_u[0-9][0-9]_book.py"))):
            name = os.path.basename(f)[:-3]; importlib.import_module("maths_notes_v4." + name)
            M = importlib.import_module("maths_notes_v4." + name.replace("_book", ""))
            rule = PP.pic if st <= 6 else getattr(M, "_pic", None)
            for (u, sid), les in M.NOTES.items():
                for i, e in enumerate((les.get("book") or {}).get("exercise", []), 1):
                    tot[2] += 1
                    if e.get("fig"): continue
                    parts = e.get("parts") or []; text = e["q"] + " " + " ".join(p["t"] for p in parts); key = f"{st}:{sid}:{i}"
                    if DRAW.search(text) or key in SKIP: continue   # the learner draws it: a printed picture would be the answer
                    g = lesson_fig(les.get("blocks") or [], text)
                    if g: out[key] = {"fig": g}; tot[0] += 1; continue
                    if not rule: continue
                    if len(parts) <= 1: q = {"id": key, "type": "num", "prompt": (e["q"] + " " + (parts[0]["t"] if parts else "")).strip(), "answer": parts[0]["a"] if parts else e.get("a", "")}
                    else: q = {"id": key, "type": "short", "prompt": e["q"].strip(), "answer": ""}
                    try: r = rule(q)
                    except Exception: r = None
                    if isinstance(r, tuple): r = r[0]   # the rule may also reword a practice prompt; the paper text stays as written
                    if isinstance(r, dict) and r.get("kind"): out[key] = {"fig": r}; tot[1] += 1; continue
                    pf = {}
                    for k, p in enumerate(parts if len(parts) > 1 else []):   # one small picture per part: (a) 1 o'clock, (b) 7 o'clock …
                        try: r = rule({"id": f"{key}{k}", "type": "num", "prompt": (e["q"] + " " + p["t"]).strip(), "answer": p.get("a", "")})
                        except Exception: r = None
                        if isinstance(r, tuple): r = r[0]
                        if isinstance(r, dict) and r.get("kind"): pf[str(k)] = r
                    if pf: out[key] = {"parts": pf}; tot[1] += 1
        for k, v in MANUAL.items():
            if k.startswith(f"{st}:"): tot[1] += k not in out; out[k] = v
        print(f"Stage {st}: running total {tot}")
    json.dump(out, open(OUT, "w"), ensure_ascii=False, indent=0)
    print(f"{tot[0]} lesson figures, {tot[1]} rule pictures → {tot[0] + tot[1]}/{tot[2]} exercises with a picture")


if __name__ == "__main__": main([int(a) for a in sys.argv[1:]] or list(range(3, 10)))
