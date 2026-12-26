#!/usr/bin/env python3
"""Camday book pages – the 'Read the PDF' step of a Maths lesson.
Prints Camday's own textbook-style pages (key words, explanation, worked examples, exercise, 'Think like a mathematician', checklist;
answers at the back). The lesson is printed as its lesson file has it today; the notes (maths_notes_v4 BK(...)) give only the page plan: key words,
exercise and checklist, with the exercise pictures of maths_notes_v4/exfigs.json,
then turns every page into an image for the on-site viewer:
  web/media/books/c{stage}u{NN}/p0001.webp …   web/media/books/c{stage}u{NN}.pdf   web/media/books/index.json
and writes each section's `pdf` reference (book, p0, p1, label, note, look) into web/content/stage1N-unitNN.json.
A print changes nothing else in a lesson file. Usage: python3 tools/build_books.py 7 [units …]
Science: python3 tools/build_books.py s7 [units …] takes each lesson's Read blocks and pages from content/authoring/science_read/s7_uNN.py
(READ[sid] = L(blocks…, book=BK(…))), writes them as the section's `read` and `pdf`, books s{stage}u{NN}."""
import copy, glob, html, json, os, re, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
WEB = os.path.join(ROOT, "web")
SCRIPTS = ["shared/grade-core.js", "figures.js", "figures2.js", "figures3.js", "figures4.js", "figures5.js", "figures6.js"]   # grade-core: a line graph asks it which numbers of the axis have room
import base64
LOGO = "data:image/svg+xml;base64," + base64.b64encode(open(os.path.join(WEB, "camday_logo.svg"), "rb").read()).decode()
ICON = "data:image/svg+xml;base64," + base64.b64encode(open(os.path.join(WEB, "camday_icon.svg"), "rb").read()).decode()
KIND = {"hook": "Start here", "recall": "Remember", "idea": "Key idea", "method": "Method", "example": "Worked example", "try": "Try it",
        "error": "Spot the mistake", "mistake": "Common mistake", "tip": "Exam tip", "summary": "Key points", "use": "Use it", "ext": "Beyond the Curriculum · optional"}
CSS = """
@page { size: A4; margin: 12mm 11mm 18mm; }
body { font-family: 'Lexend', 'Inter', Arial, sans-serif; color: #1B1B1B; font-size: 12.5pt; line-height: 1.5; margin: 0; }
.top { display: flex; justify-content: space-between; align-items: center; border-bottom: 3px solid #222; padding-bottom: 6px; }
.top img { height: 26px; } .top span { font-size: 9pt; letter-spacing: .06em; font-weight: 700; color: #444; text-transform: uppercase; }
.title { margin: 12px 0 8px; } .title .chip { display: inline-block; background: #FFE555; font-weight: 800; padding: 2px 10px; border-radius: 6px; font-size: 11pt; }
.title h1 { font-size: 24pt; margin: 6px 0 0; line-height: 1.15; }
.goal { background: #F4F4F4; border-left: 5px solid #222; padding: 6px 12px; font-size: 10.5pt; margin: 8px 0 10px; } .goal p { margin: 2px 0; }
.keys { border: 2px solid #222; border-radius: 10px; padding: 6px 12px; font-size: 10pt; margin: 8px 0 12px; columns: 2; column-gap: 18px; }
.keys h3 { column-span: all; margin: 0 0 4px; font-size: 11pt; } .keys p { margin: 2px 0; break-inside: avoid; } .keys b { background: linear-gradient(transparent 60%, #FFE555 60%); }
.blk { border: 1.5px solid #D8D8D8; border-radius: 10px; margin: 10px 0; break-inside: avoid; overflow: hidden; }
.blk .k { font-size: 8.5pt; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; padding: 4px 12px; background: #F2F2F2; }
.blk .in { padding: 6px 12px 8px; } .blk h3 { margin: 2px 0 4px; font-size: 13pt; } .blk p { margin: 4px 0; }
.k-hook .k { background: #DDEEFF; } .k-example .k { background: #FFF1B8; } .k-method .k { background: #F1E6F7; } .k-try .k, .k-error .k { background: #DFF4EA; }
.k-mistake .k { background: #FDE2E2; } .k-use .k { background: #E4F6E4; } .k-tip .k { background: #E4F6E4; } .k-summary .k { background: #FFE555; } .k-summary { border-color: #222; }
table { border-collapse: collapse; margin: 6px 0; font-size: 10pt; } td, th { border: 1px solid #BDBDBD; padding: 3px 8px; text-align: left; } th { background: #F2F2F2; }
.steps { width: 100%; } .steps td { border: 0; border-top: 1px dotted #D8C77A; vertical-align: top; } .steps td:first-child { font-weight: 700; width: 50%; } .steps td:last-child { color: #555; }
.steps.nr td:first-child { width: 4%; } .steps.nr td:nth-child(2) { width: 48%; }
dl { display: grid; grid-template-columns: max-content 1fr; gap: 1px 10px; margin: 4px 0; font-size: 10pt; } dt { font-weight: 700; } dd { margin: 0; }
.ans { background: #EEF8EE; border-radius: 6px; padding: 3px 8px; display: inline-block; font-weight: 600; } .chk { color: #1E6B35; font-size: 10pt; }
.lines { counter-reset: ln; padding: 0; list-style: none; } .lines li { counter-increment: ln; padding: 2px 0; } .lines li:before { content: 'Line ' counter(ln) '   '; font-weight: 700; color: #8A5A2B; }
.fig { margin: 6px 0; text-align: center; } .fig svg { width: 80%; max-height: 60mm; }
ul.sum { margin: 2px 0 2px 18px; padding: 0; }
.ex h2 { break-after: avoid; font-size: 15pt; border-bottom: 3px solid #222; margin: 16px 0 6px; padding-bottom: 2px; }
.qq { break-inside: avoid; margin: 8px 0; display: grid; grid-template-columns: 22px 1fr; gap: 4px; } .qq .n { font-weight: 800; }
.qq li .fig svg { max-height: 36mm; width: auto; } .wl { border-bottom: 1px dotted #888; height: 9mm; } .wt { width: 100%; margin-top: 6px; } .wt td { height: 10mm; } .cap { font-size: 9pt; color: #555; text-align: center; margin: 2px 0 8px; }
.qq ol { list-style: lower-alpha; margin: 3px 0 0 16px; padding: 0; } .qq li { margin: 2px 0; }
.think { border: 2px dashed #222; border-radius: 8px; padding: 6px 8px; } .think .tag { font-weight: 800; font-size: 8.5pt; letter-spacing: .06em; background: #FFE555; padding: 1px 6px; border-radius: 4px; }
.tip { background: #F4F4F4; border-left: 4px solid #222; padding: 3px 8px; font-size: 9.5pt; margin-top: 4px; }
.check { border: 2px solid #222; border-radius: 10px; padding: 6px 12px; margin-top: 12px; break-inside: avoid; } .end { break-inside: avoid; } .check h3 { margin: 0 0 4px; font-size: 12pt; } .check p:before { content: '☐  '; }
.anshead h2 { font-size: 15pt; } .anshead h3 { font-size: 11pt; margin: 10px 0 2px; break-after: avoid; } .anshead p { margin: 1px 0; font-size: 9.5pt; }
.cover { text-align: center; padding-top: 55mm; } .cover img { height: 46px; } .cover h1 { font-size: 30pt; margin: 18mm 0 4mm; } .cover .st { font-size: 12pt; letter-spacing: .1em; font-weight: 700; }
.cover ol { text-align: left; display: inline-block; font-size: 12pt; margin-top: 10mm; } .cover .bar { height: 10px; background: #FFE555; margin: 14mm 30mm 0; border-radius: 6px; }
"""


def md(t):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(str(t)))


def fig(f):
    if f.get("kind") == "vfig":   # video still: the app fetches it at run time, the printer cannot, so it is inlined here
        sv = os.path.join(WEB, "library", "vfig", re.sub(r"[^\w/]", "", str(f.get("f", ""))) + ".svg")
        return f"<div class='fig'><div class='vfig'>{open(sv, encoding='utf-8').read()}</div></div>"
    return f"<div class='fig' data-fig='{html.escape(json.dumps(f))}'></div>"


def table(t):
    return "<table><tr>" + "".join(f"<th>{md(h)}</th>" for h in t["head"]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{md(c)}</td>" for c in r) + "</tr>" for r in t["rows"]) + "</table>"


def qtext(q):
    p = md(re.sub(r" \(?Type (?:/|\^|only)[^.]*\.\)?", "", q.get("prompt", "")))   # nothing is typed on paper
    if q.get("type") == "table":
        rows = [[("☐" if isinstance(c, dict) else c) for c in r] for r in q["rows"]]
        return p + table({"head": q["head"], "rows": rows})
    if q.get("type") in ("mcq", "multi"):
        return p + "<span style='display:block;margin:4px 0 0 10px;line-height:2.1'>" + "<br>".join(f"<b>{'ABCDEF'[i]}</b>  {md(o['t'])}" for i, o in enumerate(q["options"])) + "</span>"
    if q.get("type") == "grid":
        return p + f" ({', '.join(md(c) for c in q['cols'])})<ol>" + "".join(f"<li>{md(r['l'])}</li>" for r in q["rows"]) + "</ol>"
    if q.get("type") == "order": return p + "<ul>" + "".join(f"<li>{md(x)}</li>" for x in sorted(q["items"])) + "</ul>"   # the lesson keeps them in the right order
    return p


def qanswer(q):
    t = q.get("type")
    if t == "num": return str(q.get("answer")).replace("-", "−")
    if t in ("mcq", "multi"): return "; ".join(o["t"] for o in q["options"] if o.get("ok"))
    if t == "table": return ", ".join(str(c["ans"]).replace("-", "−") for r in q["rows"] for c in r if isinstance(c, dict))
    if t == "short": return str((q.get("accept") or [""])[0])
    if t == "expr": return q.get("show") or q.get("expr", "")
    if t == "grid": return "; ".join(f"{i} {', '.join(r['a'])}" for i, r in enumerate(q["rows"], 1))
    if t == "order": return " → ".join(x.rstrip(".") for x in q["items"])
    return q.get("model") or q.get("reason") or ""


def solved(q):
    """the answer, then the reason where it says more than the answer (7. 7. → 7;  60. 60°. → 60°.)"""
    a, r = qanswer(q).strip().rstrip(","), (q.get("reason") or "").strip()
    if not r or q.get("type") == "explain" or r.rstrip(".") in a: return a
    if SUBJ == "English": r = r[:1].upper() + r[1:]
    if q.get("type") != "num" and re.match(re.escape(a.rstrip(".")) + r"\s*([(,;:–]|=(?! \d+/)|\.(?!\d))", r, re.I): return r
    if q.get("type") == "num" and r.startswith(a) and re.fullmatch(r"(\.0+)?[^\d=]*", r[len(a):]): return r
    if q.get("type") == "num" and q["answer"] % 1 and ("fraction" in q["prompt"] or re.search(r"\.\d{5}", a)): return r   # 5/7 is kept as 0.7142857142857143
    return a + (" " if a[-1:] in ".!?…" else ". ") + r


def block(b, tries):
    k = b.get("k", "idea"); h = [f"<div class='blk k-{k}'><div class='k'>{KIND.get(k, 'Key idea')}</div><div class='in'><h3>{md(b['t'])}</h3>"]
    if k == "summary": h.append("<ul class='sum'>" + "".join(f"<li>{md(p)}</li>" for p in b.get("p", [])) + "</ul>")
    else: h += [f"<p>{md(p)}</p>" for p in b.get("p", [])]
    if b.get("fig"): h.append(fig(b["fig"]))
    if b.get("table"): h.append(table(b["table"]))
    h += [f"<p>{md(p)}</p>" for p in b.get("p2", [])]
    if b.get("q"): h.append(f"<p><b>{'Problem' if k == 'error' else 'Question'}:</b> {md(b['q'])}</p>")
    gf = [(n, b.get(f)) for n, f in (("What we know", "given"), ("What we need", "find"), ("Plan", "plan")) if b.get(f)]
    if gf: h.append("<dl>" + "".join(f"<dt>{n}</dt><dd>{md(v)}</dd>" for n, v in gf) + "</dl>")
    if b.get("steps"): h.append("<table class='steps'>" + "".join(f"<tr><td>{md(x[0])}</td><td>{md(x[1]) if len(x) > 1 else ''}</td></tr>" for x in b["steps"]) + "</table>")
    if b.get("a"): h.append(f"<p><span class='ans'>Answer: {md(b['a'])}</span></p>")
    if b.get("check"): h.append(f"<p class='chk'><b>Check:</b> {md(b['check'])}</p>")
    if k == "error" and b.get("lines"):
        why = b.get("why", ""); right = [f[0] for f in b.get("fix", []) if f[0] not in why]
        tries.append(("Spot the mistake: " + b["t"], f"Line {b['bad'] + 1} is the first wrong line. {why} " + ("; ".join(f[0] for f in b["fix"]) if right else "")))
        h.append("<ol class='lines'>" + "".join(f"<li>{md(l)}</li>" for l in b["lines"]) + "</ol><p><i>Which line is the first one that is wrong? Decide, then check the answers at the back.</i></p>")
    if b.get("qq"):
        tries.append((b["t"], solved(b["qq"])))
        h.append(f"<p><b>Try it ({len(tries)}):</b> {qtext(b['qq'])}</p>{fig(b['qq']['fig']) if b['qq'].get('fig') else ''}")
    return "".join(h) + "</div></div>"


def head(stage, unit_title, unit, s):
    return (f"<div class='top'><img src='{LOGO}' alt='Camday'><span>Stage {stage} {SUBJ} · Unit {unit} {md(unit_title)}</span></div>"
            f"<div class='title'><span class='chip'>Lesson {s['id']}</span><h1>{md(s['title'])}</h1></div>")


def section(stage, unit, s, d):
    b = s["book"]; tries = []
    goals = "".join(f"<p>• {md((d['objectives'].get(o) or {}).get('t', ''))}</p>" for o in s.get("objs", []))
    keys = "".join(f"<p><b>{md(k)}</b> – {md(v)}</p>" for k, v in b["keys"])
    body = "".join(block(x, tries) for x in s.get("lesson") or s.get("read") or [])
    qs = []
    for i, e in enumerate(b["exercise"], 1):
        parts = "".join(f"<li>{md(p['t'])}{fig(p['fig']) if p.get('fig') else ''}</li>" for p in e["parts"])
        q = f"{md(e['q'])}{fig(e['fig']) if e.get('fig') else ''}{table(e['table']) if e.get('table') else ''}{'<ol>' + parts + '</ol>' if parts else ''}{'<div class=tip><b>Hint</b> ' + md(e['tip']) + '</div>' if e.get('tip') else ''}"
        if e.get("think"): q = f"<div class='think'><span class='tag'>REASON IT OUT</span><br>{q}</div>"
        qs.append(f"<div class='qq'><span class='n'>{i}</span><div>{q}</div></div>")
    check = "".join(f"<p>{md(c)}</p>" for c in b["check"])
    s["_tries"] = tries
    return (f"<div class='sec'>{head(stage, d['unit']['title'], unit, s)}<div class='goal'><b>In this lesson you will learn to</b>{goals}</div>"
            f"<div class='keys'><h3>Words to know</h3>{keys}</div>{body}"
            f"<div class='ex'><h2>Practice on paper · Lesson {s['id']}</h2>{''.join(qs[:-1])}<div class='end'>{''.join(qs[-1:])}<div class='check'><h3>Can I …?</h3>{check}</div></div></div></div>")   # the checklist goes to a new page only with the last exercise


def experiment(stage, d, key):
    """the unit experiment on paper: the app's aim, task and goals, the bench as it starts (tools/xp_pics.py), then plan and record"""
    x = XP.get(key); img = os.path.join(WEB, "media", "xp", key + "-bench.webp")
    if not x: return None
    pic = f"<div class='fig'><img src='file://{img}' style='width:100%;box-sizing:border-box;border:1px solid #ccc;border-radius:6px' alt='The experiment bench'></div><p class='cap'>The bench in the app, before you start.</p>" if os.path.exists(img) else ""
    lines = lambda k: "<div class='wl'></div>" * k
    grid = lambda head, n: "<table class='wt'><tr>" + "".join(f"<th>{md(h)}</th>" for h in head) + "</tr>" + ("<tr>" + "<td></td>" * len(head) + "</tr>") * n + "</table>"
    qs = [("Predict", "Before you start: what do you think will happen? Give a reason." + lines(3)),
          ("Plan a fair test", grid(["What I change", "What I measure or observe", "What I keep the same"], 2)),
          ("Record", "Do the experiment in the app (Unit experiment) and record what you find." + grid(["Test", "What happened / result"], 5)),
          ("Conclude", "What did you find out? Was your prediction right? Use your results." + lines(3)),
          ("Improve", "How could you make the test fairer or the results more reliable?" + lines(2))]
    body = "".join(f"<div class='qq'><span class='n'>{i}</span><div><b>{t}.</b> {q}</div></div>" for i, (t, q) in enumerate(qs, 1))
    goals = "".join(f"<li>{md(m)}</li>" for m in x["missions"])
    return (f"<div class='sec'><div class='top'><img src='{LOGO}' alt='Camday'><span>Stage {stage} {SUBJ} · Unit {d['unit']['n']} {md(d['unit']['title'])}</span></div>"
            f"<div class='title'><span class='chip'>Unit experiment</span><h1>{md(x['title'])}</h1></div><div class='goal'><b>Aim</b><p>{md(x['aim'])}</p></div>{pic}"
            f"<div class='blk k-idea'><div class='k'>The task</div><div class='in'><p>{md(x['task'])}</p><p><b>Goals</b></p><ol>{goals}</ol></div></div>"
            f"<div class='ex'><h2>Plan and record on paper</h2>{body}</div></div>")


def answers(stage, d, secs):
    out = [f"<div class='top'><img src='{LOGO}' alt='Camday'><span>Stage {stage} {SUBJ} · Unit {d['unit']['n']} {md(d['unit']['title'])}</span></div><div class='anshead'><h2>Answers</h2>"]
    letters = "abcdefghij"
    for s in secs:
        out.append(f"<h3>Lesson {s['id']} {md(s['title'])} – Try it</h3>")
        out += [f"<p><b>{i}</b> {md(t)}{'' if t.endswith('?') else ':'} {md(a)}</p>" for i, (t, a) in enumerate(s.get("_tries", []), 1)]
        out.append(f"<h3>Lesson {s['id']} – Practice on paper</h3>")
        for i, e in enumerate(s["book"]["exercise"], 1):
            a = "; ".join(f"<b>({letters[k]})</b> {md(p['a'])}" for k, p in enumerate(e["parts"]) if p.get("a"))   # bold = its own text: the typesetting must not read (a) as a factor
            if e.get("a"): a = (a + " " if a else "") + md(e["a"])
            out.append(f"<p><b>{i}</b> {a}</p>")
    return "".join(out) + "</div>"


# the edges of a picture on paper: no empty band above and below a flat one (number line, bar, counters), and nothing cut that stands beside its own edge (the arrow "pull" of 3 5.1)
TRIM = """document.querySelectorAll('.fig svg').forEach(s => {
  const cut = [...s.querySelectorAll('[clip-path]')]; cut.forEach(e => e.setAttribute('display', 'none')); const v = s.viewBox.baseVal, b = s.getBBox(); cut.forEach(e => e.removeAttribute('display'));
  if (!b.height) return; const room = head => Math.max(6, ...[...s.querySelectorAll('[stroke-width]')].map(e => e.getAttribute('stroke-width') * (head && e.hasAttribute('marker-end') ? 2 : .5) + 2));   // getBBox counts neither the width of a line nor its arrowhead
  const p = room(false), q = room(true), flat = b.height + 2 * p < v.height * .7, far = flat ? 0 : 8; let l = v.x, r = l + v.width, t = v.y, u = t + v.height;
  if (l - b.x > far) l = b.x - q; if (b.x + b.width - r > far) r = b.x + b.width + q;
  if (flat) { t = b.y - p; u = b.y + b.height + p; } else { if (t - b.y > far) t = b.y - q; if (b.y + b.height - u > far) u = b.y + b.height + q; }
  s.setAttribute('viewBox', [l, t, r - l, u - t]);
});"""


def page_html(body):
    scripts = "".join(f"<script src='file://{os.path.join(WEB, x)}'></script>" for x in SCRIPTS)
    kx = os.path.join(WEB, "vendor/katex")
    # maths is typeset exactly as in the app (KaTeX via mathtype.js): fractions, powers, equations
    return (f"<!DOCTYPE html><html><head><meta charset='utf-8'><link rel='stylesheet' href='file://{kx}/katex.min.css'><style>{CSS}"
            f" .lblock .katex{{font-size:1.08em}} .lblock .katex .mfrac{{font-size:1.06em}}{(' .fig svg{width:94%;max-height:' + ('62mm' if PRIMARY else '96mm') + '} .vfig text{font-weight:700}') if SUBJ == 'Science' else ''}</style></head><body><div class='lblock'>{body}</div>"
            f"<script>window.AtomicTheme=null;window.Core={{IS_MATHS:{'true' if SUBJ == 'Mathematics' else 'false'}}};</script>{scripts}<script src='file://{kx}/katex.min.js'></script>"
            f"<script src='file://{os.path.join(WEB, 'mathtype.js')}'></script>"
            f"<script>document.querySelectorAll('[data-fig]').forEach(d=>{{const f=JSON.parse(d.dataset.fig);"
            f"const g=window.AtomicFig&&window.AtomicFig.get(f.kind,f);if(g)d.innerHTML=g.svg;}});"
            f"{TRIM if SUBJ != 'English' else ''}{'try{AtomicMath.typeset(document.body)}catch(e){}' if SUBJ == 'Mathematics' else ''}</script></body></html>")


SUBJ = "Mathematics"; PRIMARY = False
_j = lambda *p: (json.load(open(os.path.join(*p), encoding="utf-8")) if os.path.exists(os.path.join(*p)) else {})
XP = _j(WEB, "media", "xp", "print.json")   # unit experiment text (tools/xp_pics.py)
EXF = _j(ROOT, "content", "authoring", "science_read", "exfigs.json")   # paper exercise pictures (tools/book_ex_figs.py)
MXF = _j(ROOT, "content", "authoring", "maths_notes_v4", "exfigs.json")   # the same for Maths (tools/maths_ex_figs.py)


# What a film of English 6–9 still says until it has a new voice (a line on its picture puts it right: film_cards.py) and what the paper says already.
# Key: a sentence of the film's plan, or the first sentence of a pair or a "how to make it" line that is replaced as a whole. An entry must go when the plan is right (esl_plan stops).
TWO = "Both can be right. Which one moves the tense back?"
ESL_PAPER = {
    "e6u02": {"We always say was born.": "I, he or she was born. You, we or they were born."},
    "e6u04": {"Furthermore adds another, more important reason.": "Furthermore adds one more reason."},
    "e6u06": {"When we talk about jobs, we often say what we are good at and interested in. These phrases always use the same small word.": "When we talk about jobs, we often say what we are good at and interested in. Each phrase has its own small word.",
              "Interested always goes with in.": "Before a noun, say interested in.",
              "Some adjectives are always followed by the same preposition. After the preposition, we use a noun or the i n g form.": "Many adjectives go with one preposition. After the preposition, we use a noun or the -ing form."},
    "e6u07": {"When we describe places, many adjectives are followed by the same preposition every time. Learn them together.": "When we describe places, most adjectives go with one preposition, and some go with two (covered in snow, covered with snow). Learn them together.",
              "In a thank-you poem, we talk to the thing we are thanking. We give a reason with for, and we use rhyming words to give the poem rhythm.": "In a thank-you poem, we talk to the thing we are thanking. We give a reason with for, and we use rhyming words and a steady beat (rhythm).",
              "use rhyming words for rhythm": "use rhyming words and a steady beat",
              "Thank you **for** the rain.": ("Thank you **for** the rain.", "Thank you **to** the rain.", "You are glad that it rained. Which line says so?", "Line A. We thank a person for something: thank you **to** my teacher **for** the lesson.")},
    "e6u09": {"Go becomes gone.": "Go becomes gone. (Are you back? Then say: I have been to the Art Quarter.)"},
    "e7u01": {"A short word with one vowel and one consonant: double the consonant. Stop becomes stopped. Plan becomes planned.": "A short word that ends in one vowel and one consonant: double the consonant (but not w, x or y: played). Stop becomes stopped. Plan becomes planned."},
    "e7u03": {"You can see the gold in the sandals, so made of.": "You can see the gold in the sandals, so made of. (You may also hear made from gold.)"},
    "e7u04": {"**Surprisingly,** wood gets harder.": "**Surprisingly,** the palaces stand on wood.",
              "___, wood becomes harder in salt water. (a surprise)": "___, the palaces stand on wooden platforms. (a surprise)",
              "Wood gets harder under water.": ("The palaces stand on wooden platforms.", "**Surprisingly**, the palaces stand on wooden platforms.", "What does B add?", "B shows that the writer thinks this is surprising.")},
    "e7u05": {"Big, the biggest. Double the last letter after one vowel.": "Big, the biggest. One vowel, then one consonant: double the consonant (but not w: newest)."},
    "e7u07": {"An before a vowel sound: an accountant.": "An before a vowel sound: an accountant. (In a big company is right, too.)",
              "Some adjectives are always followed by the same preposition. After the preposition, we use a noun or an i n g form.": "Many adjectives go with one preposition. After the preposition, we use a noun or an -ing form.",
              "A. Interested always takes in.": "A. Before a noun, say interested in.",
              "Not the i n g form: It's hard reading is wrong.": ("People also say hard reading. Here we practise hard + to + verb.", "It's hard **to read**"),
              "It's hard **to read** the menu.": ("It's hard **to read** the menu.", "It's hard **reading** the menu.", "Both are English. Which one has to + verb?", "A. Hard, then to, then the verb."),
              "It's hard reading the menu and I'm embarrassed for ask.": "It's hard read the menu and I'm embarrassed for ask.",
              "B. Enjoy is always followed by the i n g form.": "B. After enjoy, a verb takes the -ing form."},
    "e7u08": {"Neither of them plus a singular verb: likes.": "Neither of them plus a singular verb: likes. (Neither of them like is informal.)", "neither … like ✗ · likes ✓": "neither … likes ✓"},
    "e7u09": {"Live moves back to lived.": "Live moves back to lived. (I live is right, too, if it is still true.)"},
    "e8u03": {"Finland has about five millions people and around of 188,000 lakes.": "Finland has about 5.6 millions people and around of 188,000 lakes.", "Five million, no s.": "5.6 million, no s.",
              "Finland has about five **million** people and **around** 188,000 lakes.": "Finland has about 5.6 **million** people and **around** 188,000 lakes."},
    "e8u06": {"Ha Noi isn't as hot ___ Ho Chi Minh City.": "In winter, Ha Noi isn't as hot ___ Ho Chi Minh City."},
    "e8u07": {"She insisted on **help**.": ("She insisted on **help**.", "She insisted on **helping**.", "She wanted to help. Which one says so?", "B. After a preposition, a verb takes the -ing form."),
              "He said he **has seen** the film.": ("He said he **has seen** the film.", "He said he **had seen** the film.", TWO, "B. One step back: has seen becomes had seen.")},
    "e8u08": {"haven't yet finished ✗ · haven't finished yet ✓": "haven't finished **yet** ✓ (haven't yet finished is right, too, but less common)",
              "I've finished already the book but my brother hasn't yet started it.": "I've finished already the book but my brother hasn't started yet it."},
    "e8u09": {"special for me ✗ · special to me ✓": "special **to** me ✓ (you may also hear special for me)",
              "One song that is special for me are the song we sang at my sister's wedding.": "One song that is special with me are the song we sang at my sister's wedding."},
    "e9u02": {"After the verb.": ("After the verb, or before it.", "He shouted **angrily**. · He **angrily** shouted."),
              "B. We need the adverb after the verb.": "B. Wise is an adjective. With a verb, use the adverb: wisely."},
    "e9u03": {"While we cycled to the lake, it was starting to rain and we were soaking.": "While we are cycling to the lake, it was start to rain and we were soak."},
    "e9u06": {"He asked if he **can** borrow my bike.": ("He asked if he **can** borrow my bike.", "He asked if he **could** borrow my bike.", TWO, "B. One step back: can becomes could.")},
    "e9u07": {"He said he **has been** helped by his coach.": ("He said he **has been** helped by his coach.", "He said he **had been** helped by his coach.", TWO, "B. One step back: has been becomes had been.")},
    "e9u08": {"It often rains.": "More common: it often rains. (It rains often is right, too.)",
              "Some verbs are followed by the -ing form, not to plus infinitive. Common ones are avoid, consider, discuss, feel like, give up, imagine, keep, mention, spend time, stop and suggest.": "Some verbs are followed by the -ing form, not to plus infinitive. Common ones are avoid, consider, discuss, feel like, give up, imagine, keep, mention, spend time and suggest. Stop buying means buy no more; stop to buy means make a stop in order to buy.",
              "My mum suggested to take our own bags and we stopped to buy bottled water.": "My mum suggested to take our own bags and we stopped to buy bottled water. (We don't buy it any more.)"},
    "e9u09": {"She said she **is** training for the Olympics.": ("She said she **is** training for the Olympics.", "She said she **was** training for the Olympics.", TWO, "B. One step back: is becomes was."),
              "He was very happy.": "He was very happy. (He is very happy is right, too, if it is still true.)"},
}


SPELT = re.compile(r"(?<![\w'’])(?:i n g|e r|e s t|l y|e d|e s|n e s s|s h i p|m e n t|i o n|i t y|s e l v e s|s h|c h)(?![\w'’])|(?<![\w'’*…-])(?:ing|ed|er|est|i?ly|ness)(?![\w'’*-])")   # endings the voice says, letter by letter or as a word: -ing
PRACTISE = re.compile(r"\bpractic(?:ing|ed|es)\b|\bPractice(?= plus)|(?:(?<=\bI )|(?<=\bto )|(?<=, )|(?<=love and )|(?<=[(]))practice\b")   # the verb in the films' American spelling
def esl_plan(stage, n):
    """the film plans a revision note is printed from, with the paper's own words"""
    import importlib
    sys.path.insert(0, os.path.join(ROOT, "content", "authoring")); M = importlib.import_module(f"maths_video.e{stage}_u{n:02d}"); new = ESL_PAPER.get(f"e{stage}u{n:02d}", {}); used = set()
    def paper(o):
        key = o if isinstance(o, str) else o[0] if isinstance(o, (list, tuple)) and o and isinstance(o[0], str) else None
        if key in new and isinstance(new[key], str) == isinstance(o, str): used.add(key); return new[key]
        return {a: paper(b) for a, b in o.items()} if isinstance(o, dict) else type(o)(paper(x) for x in o) if isinstance(o, (list, tuple)) else PRACTISE.sub(lambda m: m[0].replace("ractic", "ractis"), SPELT.sub(lambda m: ("" if m[0] in ("s h", "c h") else "-") + m[0].replace(" ", ""), o)) if isinstance(o, str) else o
    plan = {sid: {k: paper(G[k]) for k in ESL_PRINTED if k in G} for sid, G in M.PLAN.items()}
    assert used == set(new), (stage, n, "the film plan no longer says this: take the entry out of ESL_PAPER", set(new) - used)
    return plan, M.LESSONS


def esl_section(stage, unit, s, d, G):
    """English revision note for one lesson: the whole lesson video on paper – goals and why, words, the text, meaning, form,
    worked examples (answer | why | another choice), spot the difference, the common mistake, use it, key points, check questions"""
    from maths_video.esl import timeline
    tries = s["_tries"] = [(q["q"]["prompt"], solved(q["q"])) for q in s.get("stops", [])]
    goals = "".join(f"<p>• {md(t)}</p>" for t in G.get("today", []))
    keys = "".join(f"<p><b>{md(w)}</b> – {md(m)}</p>" for w, m in s.get("_words", []))
    blk = lambda k, t, inner: f"<div class='blk k-{k}'><div class='k'>{KIND.get(k, 'Key idea')}</div><div class='in'><h3>{md(t)}</h3>{inner}</div></div>"
    C, H = G["context"], []
    H.append(blk("hook", C["title"], "".join(f"<p>{md(x)}</p>" for x in C["lines"]) + f"<p><b>Notice:</b> <i>{md(G['notice'][0])}</i> <span class='chk'>{md(G['notice'][2])}</span></p>"))
    line = "" if (stage, s["id"]) in ((7, "2.4"), (7, "9.3")) else f"<div class='fig'>{timeline(G['timeline']['marks'])}</div>" if G.get("timeline") else ""   # the ages of a life (2.4) and per cents (9.3) do not fit a line past – now – future
    tl = line + "".join(f"<p>{md(t)}</p>" for _, t in G["timeline"]["say"]) if G.get("timeline") else ""
    H.append(blk("idea", G["name"], f"<p>{md(G['meaning'])}</p>" + "".join(f"<p>🔎 {md(c)}</p>" for _, c in G["cues"]) + tl))
    H.append(blk("method", "How to make it", "<table class='steps'>" + "".join(f"<tr><td>{md(h)}</td><td>{md(say)}</td></tr>" for say, h in G["form"]) + "</table>"))
    rows = "".join(f"<tr><td><b>{i}</b></td><td>{md(re.sub(r' *[(][^)]*[)]', '', g).replace('___', '**' + a + '**'))}</td><td>{md(w)}{'<br><i>↔ ' + md(alt[1]) + '</i>' if alt else ''}</td></tr>"
                   for i, (g, a, w, alt) in enumerate(G["examples"], 1))
    H.append(blk("example", "Worked examples", f"<table class='steps nr'><tr><th></th><th>Answer</th><th>Why (and what another choice would mean)</th></tr>{rows}</table>"))
    H.append(blk("try", "Spot the difference", "".join(f"<p><b>A</b> {md(a)}<br><b>B</b> {md(b)}<br><i>{md(q)}</i><br><span class='chk'>{md(w)}</span></p>" for a, b, q, w in G["pairs"])))
    E = G["error"]
    H.append(blk("mistake", "Fix the mistake", f"<p>✗ {md(E['wrong'])}</p><ol>" + "".join(f"<li>{md(x)}</li>" for x in E["steps"]) + f"</ol><p><span class='ans'>✓ {md(E['right'])}</span></p>"))
    H.append(blk("use", G["finale"]["title"], "".join(f"<p>{md(x)}</p>" for x in G["finale"]["lines"])))
    points = [t.removesuffix("→ now go to Practice").strip() for _, t in G["recap"]]   # the last words of the film
    H.append(blk("summary", "Key points", "<ul class='sum'>" + "".join(f"<li>{md(t)}</li>" for t in points if t) + "</ul>"))
    qs, at = [], {}
    for i, x in enumerate(s.get("stops", []), 1):   # a question about the lesson's reading has its paragraph above it, as on the screen
        t = x.get("look", {}).get("t"); read = f"It is the text above question {at[t]}." if t in at else "<br>".join(md(p) for p in (t or "").split("\n")); at.setdefault(t, i)
        qs.append(f"<div style='break-inside:avoid'>{f'<div class=tip><b>Read this first.</b> {read}</div>' if t else ''}<div class='qq'><span class='n'>{i}</span><div>{qtext(x['q'])}</div></div></div>")
    check = "".join(f"<p>I can {md(t)}.</p>" for t in G.get("today", []))
    return (f"<div class='sec'>{head(stage, d['unit']['title'], unit, s)}<div class='goal'><b>In this lesson you will learn to</b>{goals}<p><b>Why?</b> {md(G.get('why', ''))}</p></div>"
            f"<div class='keys'><h3>Words to know</h3>{keys}</div>{''.join(H)}"
            f"<div class='ex'><h2>Check yourself · Lesson {s['id']}</h2>{''.join(qs[:-1])}<div class='end'>{''.join(qs[-1:])}<div class='check'><h3>Can I …?</h3>{check}</div></div></div></div>")


ESL_PRINTED = ("today", "why", "context", "notice", "name", "meaning", "cues", "timeline", "form", "examples", "pairs", "error", "finale", "recap")
def esl_print_hash(PLAN, secs):
    """fingerprint of what a revision note prints: the video plan's printed fields, the words and the check questions (tests/check_books.py)"""
    import hashlib
    rows = [[{k: PLAN[x["id"]].get(k) for k in ESL_PRINTED}, [list(w) for w in x.get("_words", [])], x["stops"]] for x in secs]
    return hashlib.sha1(json.dumps(rows, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()[:10]


def esl_answers(stage, d, secs):
    out = [f"<div class='top'><img src='{LOGO}' alt='Camday'><span>Stage {stage} {SUBJ} · Unit {d['unit']['n']} {md(d['unit']['title'])}</span></div><div class='anshead'><h2>Answers</h2>"]
    for s in secs:
        out.append(f"<h3>Lesson {s['id']} {md(s['title'])} – Check yourself</h3>")
        out += [f"<p><b>{i}</b> {md(a)}</p>" for i, (_, a) in enumerate(s.get("_tries", []), 1)]
    return "".join(out) + "</div>"


def build(stage, units, sci=False, esl=False):
    global SUBJ, PRIMARY
    SUBJ = "English" if esl else "Science" if sci else "Mathematics"; PRIMARY = sci and stage <= 6   # younger learners: smaller pictures, more on a page
    out_dir = os.path.join(WEB, "media", "books"); os.makedirs(out_dir, exist_ok=True)
    idx_path = os.path.join(out_dir, "index.json")
    idx = json.load(open(idx_path)) if os.path.exists(idx_path) else {}
    files = sorted(glob.glob(os.path.join(WEB, "content", f"stage{stage if sci else 20 + stage if esl else 10 + stage}-unit[0-9][0-9].json")))
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page()
        for f in files:
            d = json.load(open(f, encoding="utf-8")); n = d["unit"]["n"]
            if units and n not in units: continue
            if sci:
                rd = os.path.join(ROOT, "content", "authoring", "science_read", f"s{stage}_u{n:02d}.py")
                if not os.path.exists(rd): continue
                sys.path.insert(0, os.path.join(ROOT, "content", "authoring")); import importlib
                READ = importlib.import_module(f"science_read.s{stage}_u{n:02d}").READ
                for s in d["sections"]:
                    if s["id"] in READ: s["read"] = s.get("read") or READ[s["id"]]["blocks"]; s["book"] = READ[s["id"]]["book"]
                    if s["id"] in READ:
                        for i, e in enumerate(s["book"]["exercise"], 1): e.update({k: v for k, v in EXF.get(f"{stage}:{s['id']}:{i}", {}).items() if not e.get(k)})   # tools/book_ex_figs.py   # the app's Read blocks win (tools/video_figs.py edits them there), so the PDF matches the lesson
            if not sci and not esl:   # Maths: the lesson as its file has it; only the page plan and its pictures come from the notes
                sys.path.insert(0, os.path.join(ROOT, "content", "authoring")); from maths_notes_v3.apply import notes_for
                N = notes_for(stage)
                for s in d["sections"]:
                    if not s.get("lesson") or not N.get((n, s["id"]), {}).get("book"): continue
                    s["book"] = copy.deepcopy(N[n, s["id"]]["book"])
                    for i, e in enumerate(s["book"]["exercise"], 1):
                        x = MXF.get(f"{stage}:{s['id']}:{i}", {})
                        if x.get("fig") and not e.get("fig"): e["fig"] = x["fig"]
                        for k, g in x.get("parts", {}).items(): e["parts"][int(k)]["fig"] = g
            PLAN = {}
            if esl:   # English: the revision note is written from the lesson video's plan (content/authoring/maths_video/e{stage}_uNN.py)
                vp = os.path.join(ROOT, "content", "authoring", "maths_video", f"e{stage}_u{n:02d}.py")
                if not os.path.exists(vp): continue
                PLAN, LESSONS = esl_plan(stage, n)
                for s in d["sections"]:
                    if s["id"] in PLAN: s["book"] = {}; s["_words"] = [(w[0], w[1]) for w in LESSONS[s["id"]]["W"]]
            secs = [s for s in d["sections"] if s.get("book") is not None and "book" in s]
            if not secs: continue
            for a, b in zip(json.load(open(f, encoding="utf-8"))["sections"], d["sections"]):
                assert all(b[k] == v for k, v in a.items() if k != "pdf"), (f, a["id"], "a print must not change the lesson")
            key = f"{'e' if esl else 's' if sci else 'c'}{stage}u{n:02d}"; tmp = tempfile.mkdtemp(); parts = []
            title = f"Camday {'English' if esl else 'Science' if sci else 'Maths'} Stage {stage} · Unit {n}: {d['unit']['title']}"
            cover = (f"<div class='cover'><img src='{LOGO}' alt='Camday'><p class='st'>STAGE {stage} {SUBJ.upper()}</p><h1>Unit {n}<br>{md(d['unit']['title'])}</h1>"
                     f"<p>{'Revision notes' if esl else 'Lesson notes and practice on paper'}</p><ol>" + "".join(f"<li>Lesson {s['id']} · {md(s['title'])}</li>" for s in secs) + (f"<li>Unit experiment · {md(XP[key]['title'])}</li>" if sci and key in XP else "") + "</ol><div class='bar'></div></div>")
            chunks = [("cover", cover, title)] + [(s["id"], esl_section(stage, n, s, d, PLAN[s["id"]]) if esl else section(stage, n, s, d), f"Lesson {s['id']} · {s['title']}") for s in secs]
            xp = experiment(stage, d, key) if sci else None
            if xp: chunks.append(("experiment", xp, "Unit experiment"))
            chunks.append(("answers", (esl_answers if esl else answers)(stage, d, secs), "Answers"))
            for name, body, label in chunks:
                hp = os.path.join(tmp, f"{len(parts):02d}.html"); open(hp, "w", encoding="utf-8").write(page_html(body))
                pg.goto("file://" + hp); pg.wait_for_timeout(350)
                lost = pg.evaluate("[...document.querySelectorAll('[data-fig]')].filter(d => !d.firstElementChild).map(d => d.dataset.fig)"); assert not lost, (key, name, "pictures that are not drawn", lost)
                pp = os.path.join(tmp, f"{len(parts):02d}.pdf")
                pg.pdf(path=pp, format="A4", print_background=True, display_header_footer=True, header_template="<span></span>",
                       footer_template=(f"<div style='font-size:8px;width:100%;padding:0 10mm;display:flex;justify-content:space-between;align-items:center;color:#555;font-family:Arial'>"
                                        f"<span><img src='{ICON}' style='height:10px;vertical-align:middle'> <b>Camday</b> · Stage {stage} {SUBJ} · {html.escape(label)}</span>"
                                        f"<span>page <span class='pageNumber'></span></span></div>"),
                       margin={"top": "12mm", "bottom": "16mm", "left": "10mm", "right": "10mm"})
                parts.append((name, pp))
            w = PdfWriter(); pages = {}; at = 1
            for name, pp in parts:
                r = PdfReader(pp); k = len(r.pages); pages[name] = (at, at + k - 1); at += k
                for pgx in r.pages: w.add_page(pgx)
            pdf_out = os.path.join(out_dir, key + ".pdf"); w.write(pdf_out)
            img_dir = os.path.join(out_dir, key); os.makedirs(img_dir, exist_ok=True)
            for old in glob.glob(os.path.join(img_dir, "*")): os.remove(old)
            subprocess.run(["pdftoppm", "-r", "220", "-png", pdf_out, os.path.join(tmp, "pg")], check=True)
            pngs = sorted(glob.glob(os.path.join(tmp, "pg-*.png")))
            for i, png in enumerate(pngs, 1):
                im = Image.open(png).convert("RGB"); W_, H_ = im.size
                # on screen, a half-empty A4 page wastes space: cut the blank area between the content and the footer
                body = im.crop((0, 0, W_, int(H_ * 0.92))); gray = body.convert("L").point(lambda v: 0 if v > 245 else 255)
                box = gray.getbbox()
                if box and box[3] < int(H_ * 0.85):   # keep the branded footer: content + a small gap + footer strip
                    foot = im.crop((0, int(H_ * 0.92), W_, H_)); top = im.crop((0, 0, W_, box[3] + int(W_ * 0.04)))
                    im = Image.new("RGB", (W_, top.size[1] + foot.size[1]), "white"); im.paste(top, (0, 0)); im.paste(foot, (0, top.size[1]))
                # on screen the A4 side margins only make the text smaller: keep a thin margin round the content
                g2 = im.convert("L").point(lambda v: 0 if v > 245 else 255).getbbox()
                if g2:
                    pad = int(im.size[0] * 0.025); im = im.crop((max(0, g2[0] - pad), 0, min(im.size[0], g2[2] + pad), im.size[1]))
                im.save(os.path.join(img_dir, f"p{i:04d}.webp"), "WEBP", quality=90)
            import hashlib
            ver = hashlib.sha1(open(pdf_out, "rb").read()).hexdigest()[:10]
            rh = esl_print_hash(PLAN, secs) if esl else hashlib.sha1(json.dumps([x.get("read") or x.get("lesson") for x in secs], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:10]   # what the Read blocks were when printed (tests/check_sci_books.py)
            idx[key] = {"read": rh, "title": title, "pages": len(pngs), "dir": f"media/books/{key}/", "ext": "webp", "pdf": f"media/books/{key}.pdf?v={ver}", "v": ver,
                        "secs": {k: list(v) for k, v in pages.items() if k not in ("cover",)}}
            for s in secs:
                a, b = pages[s["id"]]; bk = s.pop("book")
                s.pop("_tries", None); s.pop("_words", None)
                s["pdf"] = [{"book": key, "p0": a, "p1": b, "label": f"pages {a}–{b}" if b > a else f"page {a}", "title": f"{'Revision note' if esl else 'Lesson ' + s['id'] + ' notes'} · {s['title']}",
                             "note": bk.get("note") or "", "look": bk.get("look") or [], **({"kind": "revision"} if esl else {})}]
            if sci: d["unit"]["read"] = idx[key]["pdf"]   # the unit card's "Download PDF" is this book (it was an older pre-reading pack)
            json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False)
            print(key, len(pngs), "pages", {k: v for k, v in pages.items()})
        br.close()
    json.dump(idx, open(idx_path, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    a = sys.argv[1]   # 7 = Maths, s7 = Science, e7 = English
    build(int(a.lstrip("se")), [int(x) for x in sys.argv[2:]], sci=a.startswith("s"), esl=a.startswith("e"))
