#!/usr/bin/env python3
"""Camday lesson documents as PDF: Lesson Notes, Practice Worksheet, Worked Solutions & Mark Scheme (+ Quick Revision, Unit Summary).
The pages are drawn by web/docs.js — the same components and paginator as the browser worksheet — in Playwright, from the unit JSON
(web/content/stageNN-unitUU.json) and the lesson book's key words and checklist (content/authoring, as tools/build_books.py reads them).
Each PDF carries a /CamdayManifest (question ids, marks, figures) for tools/check_docs.py.
Usage: python3 tools/build_docs.py pilot                      the 6 design-pilot lessons (owner brief section 16)
       python3 tools/build_docs.py stage17-unit02 2.4 [kinds]  one lesson; kinds = notes,worksheet,solutions,answers,revision,summary
Output: content/private/align/pdf-pilot/ (or --out DIR). Not for mass rendering until the owner approves the pilot."""
import importlib, json, mimetypes, os, re, sys
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_books import ROOT, WEB, SCRIPTS, LOGO

ORIGIN = "http://camday.docs/"   # served from web/ by a Playwright route, so fetch() (video stills) and fonts work as in the app
OUT = os.path.join(ROOT, "content", "private", "align", "pdf-pilot")
PILOT = [("stage17-unit02", "2.4"), ("stage18-unit11", "11.3"), ("stage19-unit04", "4.2"), ("stage7-unit02", "2.2"), ("stage8-unit01", "1.1"), ("stage9-unit08", "8.3")]
KINDS = {"notes": "Lesson Notes", "worksheet": "Practice Worksheet", "solutions": "Worked Solutions and Mark Scheme", "answers": "Answer Key", "revision": "Quick Revision", "summary": "Unit Summary"}
PAGE = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>@page{size:A4;margin:0}html,body{margin:0;background:#fff}</style>"
        "<link rel='stylesheet' href='styles-oak.css'><link rel='stylesheet' href='vendor/katex/katex.min.css'></head><body><script>window.AtomicTheme=null;window.Core={IS_MATHS:%s};</script>"
        + "".join(f"<script src='{s}'></script>" for s in ["shared/grade-core.js", "shared/practice-levels.js", *SCRIPTS, "vendor/katex/katex.min.js", "mathtype.js", "paper.js", "docs.js"])
        + "</body></html>")
RENDER = """async o => {
  const figs = []; const walk = v => { if (v && typeof v === 'object') { if (v.kind) figs.push(v); Object.values(v).forEach(walk); } }; walk(o.sec);
  await CamDocs.preload(figs); CamDocs.ensureCss();
  await Promise.all([400, 500, 600, 700].map(w => document.fonts.load(`${w} 11pt CamdayLexend`))); await document.fonts.ready;
  document.querySelectorAll('.cd-doc').forEach(d => d.remove());
  const doc = CamDocs[o.fn](o); await document.fonts.ready; return CamDocs.manifest(doc);
}"""


def subject(stem):
    st = int(re.match(r"stage(\d+)", stem).group(1))
    return ("Mathematics", st - 10) if st > 10 else ("Science", st)


def book(stem, sid):
    """the lesson book's key words and 'Can I …?' checklist (build_books reads the same modules)"""
    auth = os.path.join(ROOT, "content", "authoring"); sys.path.insert(0, auth)
    subj, st = subject(stem); n = int(stem.split("unit")[1])
    try:
        if subj == "Science": return importlib.import_module(f"science_read.s{st}_u{n:02d}").READ.get(sid, {}).get("book") or {}
        importlib.import_module(f"maths_notes_v4.s{st}_u{n:02d}_book")
        return importlib.import_module(f"maths_notes_v4.s{st}_u{n:02d}").NOTES.get((n, sid), {}).get("book") or {}
    except ModuleNotFoundError: return {}


def safe(name):   # file names: letters, digits, spaces, '.', '_' and '-' only
    return re.sub(r"\s+", " ", re.sub(r"[^A-Za-z0-9 ._-]", "", name)).strip()


def serve(route):
    path = os.path.normpath(os.path.join(WEB, route.request.url[len(ORIGIN):].split("?")[0]))
    if route.request.url.startswith(ORIGIN + "__docs"):
        return route.fulfill(body=PAGE % ("true" if "maths=1" in route.request.url else "false"), content_type="text/html")
    if not path.startswith(WEB) or not os.path.isfile(path): return route.fulfill(status=404, body="")
    route.fulfill(body=open(path, "rb").read(), content_type=mimetypes.guess_type(path)[0] or "application/octet-stream")


def render(pg, stem, sid, kinds, out):
    d = json.load(open(os.path.join(WEB, "content", stem + ".json"), encoding="utf-8"))
    sec = next(s for s in d["sections"] if s["id"] == sid); subj, st = subject(stem); maths = subj == "Mathematics"
    pg.goto(f"{ORIGIN}__docs.html?maths={int(maths)}"); pg.wait_for_function("window.CamDocs && window.AtomicFig")
    o = {"sec": sec, "objectives": d["objectives"], "book": book(stem, sid), "subject": subj, "stage": st, "maths": maths, "logo": LOGO,
         "unit": {"n": d["unit"]["n"], "title": d["unit"]["title"]}, "unitData": d}
    done = []
    for k in kinds:
        fn = {"answers": "solutions", "revision": "quickRevision", "summary": "unitSummary"}.get(k, k)
        man = pg.evaluate(RENDER, dict(o, fn=fn, full=k == "solutions"))
        name = safe(f"{'Maths' if maths else 'Science'} {st} - {sid} {sec['title']} - {KINDS[k]}") + ".pdf"
        path = os.path.join(out, name); pg.emulate_media(media="print")
        pg.pdf(path=path, prefer_css_page_size=True, print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
        pg.emulate_media(media="screen")
        w = PdfWriter(clone_from=PdfReader(path))
        w.add_metadata({"/Title": f"{sid} {sec['title']} · {KINDS[k]}", "/Author": "Camday", "/Subject": f"{subj} Stage {st} · Unit {d['unit']['n']}",
                        "/CamdayManifest": json.dumps(dict(man, kind=k, unit=stem, sid=sid, subject=subj, stage=st), ensure_ascii=False)})
        w.write(path); done.append((name, man["pages"]))
        print(f"{name}: {man['pages']} pages, {len(man['questions'])} questions, {len(man['figs'])} figures")
    return done


def main(argv):
    out = OUT
    if "--out" in argv: i = argv.index("--out"); out = argv[i + 1]; del argv[i:i + 2]
    os.makedirs(out, exist_ok=True)
    jobs = [(s, x, ["notes", "worksheet", "solutions"]) for s, x in PILOT] if argv[:1] == ["pilot"] else [(argv[0], argv[1], (argv[2] if len(argv) > 2 else "notes,worksheet,solutions").split(","))]
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1000, "height": 1400})
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.route(ORIGIN + "**", serve)
        for stem, sid, kinds in jobs: render(pg, stem, sid, kinds, out)
        br.close()
    if errs: print("page errors:", *errs[:10], sep="\n  "); sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
