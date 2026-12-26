#!/usr/bin/env python3
"""Automatic PDF QA for the lesson documents of tools/build_docs.py (owner brief section 15). Reads only the PDFs (and the unit JSON they name).
Per page: type sizes (body >= 10 pt, picture text and footer >= 8 pt), empty page, text outside the print margins (overflow / clipping), body text running into the footer, overlapping words,
fonts (Lexend embedded; any fallback font or U+FFFD listed), "Page X of Y" and the footer line, the header on page 1.
Per document (from its /CamdayManifest): the worksheet = the lesson's Practice list (same ids, same order), worksheet = solutions
(ids, numbers, marks), every solution has an answer, every question picture and lesson picture drawn, answer space by type, no trimmed space.
Usage: python3 tools/check_docs.py <pdf or folder> … [--png DIR]   (--png: colour + grayscale PNGs of page 1 and a middle page)
Exit 1 on any FAIL. Self-test: python3 tools/check_docs.py --selftest"""
import glob, json, os, re, subprocess, sys
import pdfplumber
from pypdf import PdfReader
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align_inventory import first_level, POOLS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MM = 72 / 25.4
MARGIN_X, TOP, FOOT_GAP = 15 * MM, 12 * MM, 7 * MM   # docs.js: 16 mm sides, 15 mm top, footer 9-15 mm from the bottom
FONTS_OK = re.compile(r"Lexend|KaTeX|DejaVu|Liberation|Arial|Helvetica|Courier")   # Notes: Lexend; worksheet and mark scheme: the Check Progress paper (Arial)
PAGES = {}
MIN_LINES = {"explain": 3, "num": 2, "expr": 2, "steps": 4, "para": 6}
LEVELS = "EMHC"


def practice_ids(stem, sid):
    d = json.load(open(os.path.join(ROOT, "web", "content", stem + ".json"), encoding="utf-8"))
    s = next(x for x in d["sections"] if x["id"] == sid)
    rows = [(LEVELS.index(first_level(q, p)[0]), q["id"], q) for p in POOLS for q in s.get(p) or []]
    rows.sort(key=lambda r: r[0])   # stable: pool order, then the order in the pool (= PracticeLevels.practiceList)
    return [r[1] for r in rows], {r[1]: r[2] for r in rows}, s


def overlaps(words):
    """pairs of words on different lines whose boxes cover each other (KaTeX glyphs stack by design and are skipped)"""
    ws = [w for w in words if not re.search(r"KaTeX", w.get("fontname", "")) and w["x1"] - w["x0"] > 1]
    bad = []
    for i, a in enumerate(ws):
        for b in ws[i + 1:]:
            if b["top"] > a["bottom"]: break
            ix = min(a["x1"], b["x1"]) - max(a["x0"], b["x0"]); iy = min(a["bottom"], b["bottom"]) - max(a["top"], b["top"])
            if ix > 1 and iy > 1 and ix * iy > 0.3 * min((a["x1"] - a["x0"]) * (a["bottom"] - a["top"]), (b["x1"] - b["x0"]) * (b["bottom"] - b["top"])):
                bad.append(f"'{a['text']}' / '{b['text']}'")
    return bad


def check_pdf(path, out):
    fails, warns = [], []
    man = json.loads(PdfReader(path).metadata.get("/CamdayManifest", "{}") or "{}")
    with pdfplumber.open(path) as pdf:
        n = len(pdf.pages); fonts = {}
        if man and man.get("pages") != n: fails.append(f"manifest says {man.get('pages')} pages, the PDF has {n}")
        for i, p in enumerate(pdf.pages, 1):
            W, H = p.width, p.height; words = sorted(p.extract_words(extra_attrs=["fontname"]), key=lambda w: w["top"])
            for c in p.chars: fonts.setdefault(c["fontname"], set()).add(c["text"])
            if len(p.chars) < 40: fails.append(f"p{i}: empty page ({len(p.chars)} characters)")
            txt = p.extract_text() or ""
            if f"Page {i} of {n}" not in txt: fails.append(f"p{i}: no 'Page {i} of {n}'")
            if man and not ("Camday" in txt and re.search(rf"{man['subject']}( ·)? Stage {man['stage']}", txt)): fails.append(f"p{i}: footer line incomplete")
            pgw = [w for w in words if w["text"] == "Page"]; foot_top = min((w["top"] for w in pgw if w["top"] > H - 25 * MM), default=H - FOOT_GAP - 8)
            out_x = [w["text"] for w in words if w["x0"] < MARGIN_X - 0.5 or w["x1"] > W - MARGIN_X + 0.5]
            out_y = [w["text"] for w in words if w["top"] < TOP or w["bottom"] > H - FOOT_GAP]
            if out_x or out_y: fails.append(f"p{i}: text outside the print margins: {(out_x + out_y)[:6]}")
            into_foot = [w["text"] for w in words if foot_top - 3 * MM < w["bottom"] < foot_top and w["top"] < foot_top - 1]
            if into_foot: fails.append(f"p{i}: body text runs into the footer: {into_foot[:6]}")
            # type sizes (brief 10.3): body >= 10 pt, picture text >= 8 pt (fitted to 9 pt by docs.js), footer >= 8 pt; KaTeX scripts count as picture-size text
            boxes = [f["box"] for f in man.get("figs", []) if f.get("box", {}).get("page") == i] + [g for g in man.get("grids", []) if g.get("page") == i]
            on = lambda zs: [z for z in man.get(zs, []) if z.get("page") == i]
            within = lambda c, zs: any(z["x0"] - 2 <= c["x0"] and c["x1"] <= z["x1"] + 2 and z["top"] - 2 <= c["top"] and c["bottom"] <= z["bottom"] + 2 for z in zs)
            sec_z, small_z = on("security"), on("small")   # seal / microprint: no size rule; front-page code, verification text and document foot: 8 pt like the footer
            inbox = lambda c: within(c, small_z) or any(b["x0"] - 6 <= c["x0"] and c["x1"] <= b["x1"] + 6 and b["top"] - 6 <= c["top"] and c["bottom"] <= b["bottom"] + 6 for b in boxes)   # labels may overhang their SVG box a little
            tiny, small_body = [], []
            for c in p.chars:
                if not c["text"].strip() or any(z["top"] - 2 <= c["top"] and c["bottom"] <= z["bottom"] + 2 for z in sec_z): continue   # microprint runs on past its clipped box
                if not c["upright"]: c = dict(c, size=c["x1"] - c["x0"])   # a 90°-rotated glyph: pdfplumber's size is its advance; the em box is horizontal
                if c["size"] < 7.95: tiny.append(f"{c['text']}@{c['size']:.1f}")
                elif c["size"] < 9.95 and c["top"] < foot_top - 1 and "KaTeX" not in c["fontname"] and not inbox(c): small_body.append(f"{c['text']}@{c['size']:.1f}")
            if tiny: fails.append(f"p{i}: {len(tiny)} characters under 8 pt: {''.join(x[0] for x in tiny[:20])} ({tiny[0]})")
            if small_body: fails.append(f"p{i}: {len(small_body)} body characters under 10 pt: {''.join(x[0] for x in small_body[:20])} ({small_body[0]})")
            ov = overlaps([w for w in words if not within(w, sec_z)])
            if ov: fails.append(f"p{i}: overlapping text {ov[:4]}")
            if man.get("kind") == "solutions":
                for ln in txt.splitlines():
                    if len(re.findall(r"\((?:M|A|B|C)\d", ln)) > 1: fails.append(f"p{i}: two mark tags on one line: {ln[:60]}")
            if "\ufffd" in txt: fails.append(f"p{i}: missing glyph (U+FFFD)")
            if re.search(r"/\^|\(\?[!:=<]|\\[sdwb]", txt): fails.append(f"p{i}: a marker pattern (regex) is printed")   # DOCS-ACCEPT-01
            if i == 1 and man and man.get("kind") in ("worksheet",) and "Practice Worksheet" not in txt.replace("PRACTICE WORKSHEET", "Practice Worksheet"): fails.append("p1: no document header")
        want = "Lexend" if man.get("kind") in ("notes", "revision", "summary") else "Liberation|Arial|Helvetica"   # the paper design is set in Arial
        if not any(re.search(want, f) for f in fonts): fails.append(f"{want} is not embedded (fonts: {list(fonts)[:5]})")
        other = {f.split('+')[-1]: ''.join(sorted(k))[:30] for f, k in fonts.items() if not FONTS_OK.search(f)}
        if other: warns.append(f"fallback fonts (picture labels use Arial; symbols not in Lexend): {other}")
    if man.get("kind") in ("worksheet", "solutions", "answers"):
        want, Q, sec = practice_ids(man["unit"], man["sid"]); got = [q["id"] for q in man["questions"]]
        if got != want: fails.append(f"question list differs from Practice: {len(got)} vs {len(want)}; first difference at {next((k for k, (a, b) in enumerate(zip(got, want)) if a != b), min(len(got), len(want))) + 1}")
        lv = [first_level(Q[i], p)[0] for p in POOLS for i in [q["id"] for q in sec.get(p) or []]]
        cnt = {k: lv.count(k) for k in LEVELS}
        if cnt != {"E": 10, "M": 15, "H": 10, "C": 3}: warns.append(f"levels {cnt} (target 10/15/10/3)")
        for q in man["questions"]:
            src = Q.get(q["id"], {})
            if man["kind"] == "worksheet":
                if src.get("fig") and q["figs"] == 0: fails.append(f"{q['id']}: picture missing on the worksheet")
                if q["lines"] < MIN_LINES.get(q["type"], 0): fails.append(f"{q['id']}: {q['lines']} answer lines for a {q['type']} question (min {MIN_LINES[q['type']]})")
                if q["type"] == "graph" and not q.get("grid"): fails.append(f"{q['id']}: graph question has no drawing grid")
                if q["trimmed"]: warns.append(f"{q['id']}: answer space trimmed to fit a page")
            else:
                if not q["answer"]: fails.append(f"{q['id']}: no answer in the {man['kind']}")
                if man["kind"] == "solutions" and man["subject"] == "Science" and q["marks"] >= 2 and "ms" in q:
                    # Science (batch-rules step 5): marking points one per row (rubric[].pt, B1 each) or tagged steps that add up to the marks
                    src = Q.get(q["id"], {}); need = min(q["marks"], src.get("need") or q["marks"])
                    if len(q["ms"]) < need: fails.append(f"{q['id']}: {q['marks']}-mark Science solution has {len(q['ms'])} marking-point rows (needs {need})")
                for r in q.get("ms", []):   # a mark row is one tagged step; a "Check" line is never marked (DOCS-MS-01)
                    t = r["t"].strip()
                    if len(re.findall(r"\((?:M|A|B|C)\d", t)) > 1: fails.append(f"{q['id']}: mark row holds two mark tags: {t[:60]}")
                    if t.lower().startswith("check"):
                        # from a tagged worked step: a renderer bug. An authored rubric point that starts "check" may be a real marking point: flag it for the author
                        (fails if r["src"] == "tag" else warns).append(f"{q['id']}: {'a Check line is a mark row' if r['src'] == 'tag' else 'rubric point starts with Check (author to confirm or reword)'}: {t[:60]}")
        if out is not None: out[(man["unit"], man["sid"], man["kind"])] = man["questions"]; PAGES[(man["unit"], man["sid"], man["kind"])] = n
    if man.get("mathWrap"): fails.append(f"{len(man['mathWrap'])} maths expressions wrapped inside themselves (scrambled): {man['mathWrap'][:3]}")   # DOCS-MATH-01
    broken = [f["fig"] for f in man.get("figs", []) if not f["ok"] or f["empty"]]
    if broken: fails.append(f"pictures not drawn: {broken[:5]}")
    return n, fails, warns


def pair_check(found, pages={}):
    """worksheet ↔ solutions: same questions, same numbers, same marks; solutions far longer than the worksheet = runaway layout"""
    fails = []
    for (u, s, k), qs in found.items():
        if k != "worksheet": continue
        for k2 in ("solutions", "answers"):
            other = found.get((u, s, k2))
            if other is None: continue
            if [q["id"] for q in qs] != [q["id"] for q in other]: fails.append(f"{s}: worksheet and {k2} list different questions")
            if k2 == "solutions" and pages.get((u, s, k2), 0) > 1.4 * pages.get((u, s, k), 1) + 2: fails.append(f"{s}: solutions run to {pages[(u, s, k2)]} pages against a {pages[(u, s, k)]}-page worksheet (scrambled maths or runaway layout?)")
            diff = [q["id"] for q, r in zip(qs, other) if q["marks"] != r["marks"]]
            if diff: fails.append(f"{s}: marks differ between worksheet and {k2}: {diff[:5]}")
    return fails


def previews(path, d):
    os.makedirs(d, exist_ok=True); n = len(PdfReader(path).pages); base = os.path.join(d, os.path.basename(path)[:-4])
    for pg in sorted({1, (n + 1) // 2}):
        subprocess.run(["pdftoppm", "-r", "110", "-f", str(pg), "-l", str(pg), "-png", "-singlefile", path, f"{base} p{pg}"], check=True)
        subprocess.run(["pdftoppm", "-r", "110", "-f", str(pg), "-l", str(pg), "-png", "-gray", "-singlefile", path, f"{base} p{pg} gray"], check=True)


def selftest():
    a = {"text": "a", "x0": 0, "x1": 10, "top": 0, "bottom": 10}; b = dict(a, text="b", x0=2, x1=12, top=3, bottom=13); c = dict(a, text="c", top=12, bottom=22)
    assert overlaps([a, b]) and not overlaps([a, c]), "overlap rule"
    assert first_level({"lvl": "C"}, "req")[0] == "C"
    print("check_docs self-test OK")


def main(argv):
    if argv[:1] == ["--selftest"]: return selftest()
    png = None
    if "--png" in argv: i = argv.index("--png"); png = argv[i + 1]; del argv[i:i + 2]
    files = sorted(f for a in argv for f in ([a] if a.endswith(".pdf") else glob.glob(os.path.join(a, "*.pdf"))))
    found, bad = {}, 0
    for f in files:
        n, fails, warns = check_pdf(f, found)
        print(f"{'FAIL' if fails else 'PASS'}  {os.path.basename(f)}  ({n} pages)")
        for x in fails: print("   FAIL", x)
        for x in warns: print("   warn", x)
        bad += bool(fails)
        if png: previews(f, png)
    pf = pair_check(found, PAGES)
    for x in pf: print("FAIL", x)
    print(f"{len(files) - bad}/{len(files)} documents pass" + (f"; {len(pf)} worksheet/solution mismatches" if pf else "; worksheet = solutions for every lesson"))
    sys.exit(1 if bad or pf else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
