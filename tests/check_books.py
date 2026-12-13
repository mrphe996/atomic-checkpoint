"""Lesson PDFs match what the app shows: Science 3–9 ("Read the lesson") and Maths 3–9 (lesson notes; give 13–19),
English 6–9 (revision notes from the lesson video plan; give 26–29).
For every lesson: each Read block title is printed on that lesson's PDF pages, every video still the app shows exists,
every other figure can be drawn, the PDF was printed from the current Read blocks,
every paper exercise picture exists and every unit experiment is printed. Usage: python3 tests/check_books.py [7 8 9 13 … 19]"""
import glob, hashlib, json, os, re, subprocess, sys
from playwright.sync_api import sync_playwright
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); WEB = os.path.join(ROOT, "web")
norm = lambda t: re.sub(r"[^a-z0-9]", "", re.sub(r"\*\*", "", t).lower())
stages = [int(a) for a in sys.argv[1:]] or [3, 4, 5, 6, 7, 8, 9] + list(range(13, 20)) + [26, 27, 28, 29]; figs, bad, n = [], [], 0
for st in stages:
    for u in range(1, 19):
        f = os.path.join(WEB, "content", f"stage{st}-unit{u:02d}.json")
        if not os.path.exists(f): continue
        d = json.load(open(f, encoding="utf-8"))
        for s in d["sections"]:
            s["read"] = s.get("read") or s.get("lesson")
            if st >= 26 or not s["read"] or not s.get("pdf"): continue   # English: checked from the video plan below
            n += 1; ref = (s.get("pdf") or [{}])[0]; pdf = os.path.join(WEB, "media", "books", f"{ref.get('book')}.pdf")
            if not os.path.exists(pdf): bad.append(f"{st} {s['id']}: no PDF"); continue

            txt = norm(subprocess.run(["pdftotext", "-f", str(ref["p0"]), "-l", str(ref["p1"]), pdf, "-"], capture_output=True, text=True).stdout)
            for b in s["read"]:
                if b.get("t") and (norm(b["t"])[:30] not in txt if st <= 9 else re.sub(r"[^a-z]", "", norm(b["t"]))[:24] not in re.sub(r"[^a-z]", "", txt)):   # Maths titles are typeset (fractions, powers): compare letters only
                    bad.append(f"{st} {s['id']}: block '{b['t']}' missing from PDF pages {ref['p0']}–{ref['p1']}")
                g = b.get("fig")
                if not g: continue
                if g.get("kind") == "vfig":
                    if not os.path.exists(os.path.join(WEB, "library", "vfig", g["f"] + ".svg")): bad.append(f"{st} {s['id']}: video still {g['f']} missing")
                else: figs.append((f"{st} {s['id']} '{b['t']}'", g))
EXF = json.load(open(os.path.join(ROOT, "content/authoring/science_read/exfigs.json"))); XP = json.load(open(os.path.join(WEB, "media/xp/print.json")))
for k, v in EXF.items():   # paper exercise pictures (tools/book_ex_figs.py)
    if int(k[0]) in stages and v.get("fig", {}).get("kind") == "vfig" and not os.path.exists(os.path.join(WEB, "library/vfig", v["fig"]["f"] + ".svg")): bad.append(f"exercise {k}: picture file missing")
for st in [x for x in stages if 13 <= x <= 19]:   # Maths: the notes the book was printed from are the notes the app shows
    for f in sorted(glob.glob(os.path.join(WEB, "content", f"stage{st}-unit[0-9][0-9].json"))):
        key = f"c{st - 10}u{f[-7:-5]}"; ix = json.load(open(os.path.join(WEB, "media/books/index.json"))).get(key, {})
        secs = [x for x in json.load(open(f))["sections"] if x.get("pdf")]
        if ix.get("read") != hashlib.sha1(json.dumps([x.get("read") or x.get("lesson") for x in secs], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:10]: bad.append(f"{key}: lesson notes changed after the book was printed – rebuild it")
for st in [x for x in stages if x >= 26]:   # English: the revision note was printed from the current video plan, words and check questions
    sys.path.insert(0, os.path.join(ROOT, "tools")); sys.path.insert(0, os.path.join(ROOT, "content", "authoring")); import importlib, build_books as B
    for f in sorted(glob.glob(os.path.join(WEB, "content", f"stage{st}-unit[0-9][0-9].json"))):
        key = f"e{st - 20}u{f[-7:-5]}"; M = importlib.import_module(f"maths_video.e{st - 20}_u{f[-7:-5]}"); d = json.load(open(f))
        secs = [x for x in d["sections"] if x["id"] in M.PLAN and x.get("pdf")]
        for x in secs: x["_words"] = [(w[0], w[1]) for w in M.LESSONS[x["id"]]["W"]]
        if json.load(open(os.path.join(WEB, "media/books/index.json"))).get(key, {}).get("read") != B.esl_print_hash(M.PLAN, secs): bad.append(f"{key}: the lesson video plan or check questions changed after the revision note was printed – rebuild it")
MXF = json.load(open(os.path.join(ROOT, "content/authoring/maths_notes_v4/exfigs.json")))
for k, v in MXF.items():   # Maths paper exercise pictures (tools/maths_ex_figs.py) must draw
    if int(k.split(":")[0]) + 10 in stages and int(k.split(":")[0]) <= 9: figs += [(f"Maths exercise {k}", g) for g in ([v["fig"]] if "fig" in v else list(v["parts"].values()))]
for st in [x for x in stages if x <= 9]:   # every unit with an experiment prints it, with its bench picture, before the answers
    for u in range(1, 15):
        if not os.path.exists(os.path.join(WEB, "content", f"stage{st}-unit{u:02d}.json")): continue
        key = f"s{st}u{u:02d}"; ix = json.load(open(os.path.join(WEB, "media/books/index.json"))).get(key, {})
        if key in XP and "experiment" not in ix.get("secs", {}): bad.append(f"{key}: unit experiment '{XP[key]['title']}' not in the PDF")
        secs = [x for x in json.load(open(os.path.join(WEB, "content", f"stage{st}-unit{u:02d}.json")))["sections"] if x.get("pdf")]
        if ix and ix.get("read") != hashlib.sha1(json.dumps([x.get("read") or x.get("lesson") for x in secs], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:10]: bad.append(f"{key}: Read the lesson changed after the PDF was printed – rebuild it")
        uj = json.load(open(os.path.join(WEB, "content", f"stage{st}-unit{u:02d}.json")))["unit"]
        if uj.get("read") != ix.get("pdf"): bad.append(f"{key}: the unit's Download PDF is {uj.get('read')}, not the lesson book")
        if key in XP and not os.path.exists(os.path.join(WEB, "media/xp", key + "-bench.webp")): bad.append(f"{key}: no bench picture")
with sync_playwright() as p:   # every non-still figure must draw with the same scripts the app and the PDF use
    b = p.chromium.launch(); pg = b.new_page(); pg.set_content("<html><body></body></html>")
    pg.evaluate("window.Core={IS_MATHS:true}")
    for x in ["figures.js", "figures2.js", "figures3.js", "figures4.js", "figures5.js", "figures6.js"]: pg.add_script_tag(path=os.path.join(WEB, x))
    ok = pg.evaluate("fs => fs.map(f => { try { const g = AtomicFig.get(f.kind, f); return !!(g && g.svg && g.svg.length > 80); } catch (e) { return false; } })", [g for _, g in figs])
    bad += [f"{w}: figure '{g.get('kind')}' does not draw" for (w, g), k in zip(figs, ok) if not k]; b.close()
for x in bad: print("FAIL ", x)
print(f"{n} lessons, {len(figs)} drawn figures checked, {len(bad)} problems"); sys.exit(1 if bad else 0)
