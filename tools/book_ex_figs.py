#!/usr/bin/env python3
"""Science 7–9: pictures for the "Practice on paper" exercises of the lesson PDFs (user, 13 Dec 2026).
- An exercise that uses the lesson's graph, chart, table or Periodic Table gets that very figure (or table) from the lesson's Read blocks.
- Any other exercise gets the best video or library drawing of its lesson, picked and cleaned like Practice questions (tools/video_figs.py):
  a label that is the answer is cut (HIDE), and nothing is added to exercises that ask the learner to draw or copy something, or name their own lettered items.
→ content/authoring/science_read/exfigs.json {"7:5.1:3": {"fig": …} | {"table": …}} (used by tools/build_books.py) + new stills in web/library/vfig.
Usage: python3 tools/book_ex_figs.py 7 8 9"""
import importlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import video_figs as V
OUT = os.path.join(V.ROOT, "content/authoring/science_read/exfigs.json")
GENERIC = V.terms("predict prediction investigation investigate experiment result results observe observation conclusion method variable fair test reason explain")
SHORT = lambda cut: {w for c in cut for w in re.findall(r"\b[A-Z][a-z]?\b", c)} | {w.capitalize() for c in cut for w in re.findall(r"\b[a-z]{1,2}\b", c)}
# looked at one by one on the contact sheet: the drawing shows something else ("helium" for the atom with 9 protons, a gas for a metal bar, "plates drift apart" for plates that push together)
SKIP = set("7:7.1:5 7:8.1:4 7:9.2:2 7:9.2:4 7:10.2:2 7:10.2:4 7:11.1:4 7:14.1:2 8:1.1:1 8:1.1:3 8:4.1:3 8:5.2:4 8:6.1:1 8:6.1:2 8:6.1:3 8:9.4:2 8:10.4:2 8:10.5:1 8:10.5:2 8:12.1:1 8:12.1:2 8:12.2:1 9:5.3:3 9:5.4:1 9:9.1:4 9:13.1:2 9:14.1:4 9:14.2:1".split())
# looked at in the same way: here a label is the answer. Everywhere else the drawing keeps all its labels: the words that Practice cuts were names the exercise itself says (liquid, powder), axis titles, parts with a line to nothing
HIDE = set("7:3.1:3 7:4.4:1 8:2.3:5 8:5.1:2 8:5.3:2 8:10.2:3 8:11.1:3 9:2.1:2 9:10.5:1".split())
DRAW = re.compile(r"\b(draw|sketch|copy|plot|construct|design)\b", re.I)
USE = [(re.compile(r"periodic table", re.I), ("sciPeriodic",)), (re.compile(r"\bgraph\b", re.I), ("linegraph", "scatter", "graph")),
       (re.compile(r"\b(chart|bar chart|pie)\b", re.I), ("barchart", "pie", "bars"))]


def lesson_data(read, text):
    """the figure or table of the lesson's Read blocks that an exercise refers to ('Use the graph …'), or None"""
    if not re.search(r"\b(use|using|from|in) (the|this)\b|\bthe (graph|chart|table|periodic table)\b", text, re.I): return None
    for rx, kinds in USE:
        if rx.search(text):
            for b in read:
                if (b.get("fig") or {}).get("kind") in kinds: return {"fig": b["fig"]}
            return None
    if re.search(r"\btable\b", text, re.I):
        tabs = [b["table"] for b in read if b.get("table")]
        if len(tabs) == 1: return {"table": tabs[0]}
    return None


def unit(st, u, out):
    K = V.Pick(st, u); R = importlib.import_module(f"science_read.s{st}_u{u:02d}").READ
    web = json.load(open(os.path.join(V.ROOT, f"web/content/stage{st}-unit{u:02d}.json"), encoding="utf-8"))
    uses, n = set(), [0, 0, 0]
    for s in web["sections"]:
        if s["id"] not in R: continue
        for i, e in enumerate(R[s["id"]]["book"]["exercise"], 1):
            if e.get("fig"): continue
            text = re.sub(r"^Optional \(.*?\)\. ", "", e["q"]) + " " + " ".join(p["t"] for p in e["parts"]); key = f"{st}:{s['id']}:{i}"; n[2] += 1
            g = lesson_data(s.get("read") or [], text)
            if g: out[key] = g; n[0] += 1; continue
            if key in SKIP or DRAW.search(text) or V.REFER.search(text) or V.LETTER.search(text) or not K.D: continue
            cut = {V.norm(x) for x in [e.get("a", "")] + [p.get("a", "") for p in e["parts"]] if V.norm(x)}
            given = {float(x) for x in re.findall(r"\d+(?:\.\d+)?", text)}
            words = V.terms(text) - GENERIC
            for sc, k in K.ranked(words, s["id"]):
                # stricter than Practice: a paper exercise has no feedback, so the drawing must name one of its key ideas
                mine = K.D[k]["sec"] == s["id"]
                if sc < V.LIMIT or len(words & K.lab[k]) < (1 if mine else 2): continue
                if (k, s["id"]) in uses: break   # it stands beside an earlier exercise of the lesson
                if len(given) >= 2 and not given & {float(x) for x in re.findall(r">[^<]*?(\d+(?:\.\d+)?)[^<]*<", K.D[k]["svg"])}: continue   # a calculation: only a drawing that carries its numbers helps
                if SHORT(cut) & set(re.findall(r">\s*([A-Z][a-z]?)\s*<", K.D[k]["svg"])): continue   # a symbol answer (C, Na, Cl) printed in the drawing
                f = K.fig(k, cut, given=given)
                if f and key not in HIDE: f = K.fig(k, set(), given=given)
                if f: out[key] = {"fig": f}; uses.add((k, s["id"])); n[1] += 1; break
    K.write(); print(f"s{st}u{u:02d}: {n[2]} exercises, {n[0]} use the lesson's figure or table, {n[1]} got a lesson drawing")
    return n


if __name__ == "__main__":
    out = json.load(open(OUT)) if os.path.exists(OUT) else {}; tot = [0, 0, 0]
    for st in [int(a) for a in sys.argv[1:]]:
        for k in [k for k in out if k.startswith(f"{st}:")]: del out[k]
        for u in range(1, 15): tot = [a + b for a, b in zip(tot, unit(st, u, out))]
    json.dump(out, open(OUT, "w"), ensure_ascii=False, indent=0); print("total", tot, f"→ {sum(tot[:2])}/{tot[2]} with a picture")
