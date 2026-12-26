"""Lesson PDFs match what the app shows: Science 3–9 ("Read the lesson") and Maths 3–9 (lesson notes; give 13–19),
English 6–9 (revision notes from the lesson video plan; give 26–29).
For every lesson: each Read block title is printed on that lesson's PDF pages, every video still the app shows exists,
every other figure can be drawn, the PDF was printed from the current Read blocks,
every paper exercise picture exists and every unit experiment is printed; the old Maths notes are never written over a lesson (tools/apply_notes_v3.py);
the Maths notes to download (tools/build_read_packs.py) bring every picture, choice and answer along.
Usage: python3 tests/check_books.py [7 8 9 13 … 19]   (BOOKS=<folder with content/ and media/>: books printed into a scratch copy of web/)"""
import glob, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools")); import build_books as B, build_read_packs as R
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); WEB = os.environ.get("BOOKS") or os.path.join(ROOT, "web")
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
        d = json.load(open(f, encoding="utf-8")); h = R.page(d, st - 10); bs = [b for s in d["sections"] for b in s.get("lesson") or []]; qs = [b["qq"] for b in bs if b.get("qq")] + [x["q"] for s in d["sections"] for x in s.get("stops") or []]
        if h.count("class='fig'") != sum(bool(x.get("fig")) for x in bs + qs) or any(R.md(o["t"]) not in h for q in qs for o in q.get("options", [])) or re.search(r"Answer:</b>[\s.]*</p>", h): bad.append(f"m{key[1:]}: the notes to download leave out a picture, a choice or an answer")
    with tempfile.TemporaryDirectory() as t:   # the step that once stood before the print, on a copy: whatever it does, no lesson may say something else afterwards
        os.makedirs(t + "/web/content"); os.makedirs(t + "/tools"); shutil.copy(os.path.join(ROOT, "tools/apply_notes_v3.py"), t + "/tools"); os.symlink(os.path.abspath(os.path.join(ROOT, "content")), t + "/content")
        fs = sorted(glob.glob(os.path.join(WEB, "content", f"stage{st}-unit[0-9][0-9].json"))); [shutil.copy(f, t + "/web/content") for f in fs]
        subprocess.run([sys.executable, t + "/tools/apply_notes_v3.py", str(st - 10)], capture_output=True)
        said = lambda f: [{k: v for k, v in s.items() if k != "book"} for s in json.load(open(f, encoding="utf-8"))["sections"]]
        bad += [f"{os.path.basename(f)}: tools/apply_notes_v3.py puts old notes over the lesson" for f in fs if said(f) != said(f"{t}/web/content/{os.path.basename(f)}")]
for st in [x for x in stages if x >= 26]:   # English: the revision note was printed from the current video plan, words and check questions
    for f in sorted(glob.glob(os.path.join(WEB, "content", f"stage{st}-unit[0-9][0-9].json"))):
        key = f"e{st - 20}u{f[-7:-5]}"; PLAN, LESSONS = B.esl_plan(st - 20, int(f[-7:-5])); d = json.load(open(f))
        secs = [x for x in d["sections"] if x["id"] in PLAN and x.get("pdf")]
        for x in secs: x["_words"] = [(w[0], w[1]) for w in LESSONS[x["id"]]["W"]]
        if json.load(open(os.path.join(WEB, "media/books/index.json"))).get(key, {}).get("read") != B.esl_print_hash(PLAN, secs): bad.append(f"{key}: the lesson video plan or check questions changed after the revision note was printed – rebuild it")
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
    for x in B.SCRIPTS: pg.add_script_tag(path=os.path.join(WEB, x))
    ok = pg.evaluate("fs => fs.map(f => { try { const g = AtomicFig.get(f.kind, f); return !!(g && g.svg && g.svg.length > 80); } catch (e) { return false; } })", [g for _, g in figs])
    bad += [f"{w}: figure '{g.get('kind')}' does not draw" for (w, g), k in zip(figs, ok) if not k]; b.close()
for x in bad: print("FAIL ", x)
print(f"{n} lessons, {len(figs)} drawn figures checked, {len(bad)} problems"); sys.exit(1 if bad else 0)
