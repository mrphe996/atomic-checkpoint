"""Save every question picture into the Visual Library, one file per course stage.
Usage: python3 tools/build_qfigs.py [course ...]   (course = 1–9 Science, 11–19 Maths, 21–29 ESL; default: all)
Writes web/library/qfigs/stage<course>.json and web/library/qfigs/index.json.
Each picture: id (qf- + hash of its drawing data, so an identical picture is stored once and a changed one gets a new id),
subject, stage, stage group (1–3 / 4–6 / 7–9), unit, topic, kind, description, version, the drawing data (fig) and the
questions that use it. Only public pictures are read (Practice and the published Unit Test papers): answer keys and
the 'wrong answer' pictures kept with them never enter the library."""
import glob, hashlib, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = lambda *p: os.path.join(ROOT, *p)
SUBJ = {0: "Science", 1: "Maths", 2: "ESL"}
OUT = C("web/library/qfigs"); os.makedirs(OUT, exist_ok=True)


def words(f, out):
    """the text shown in a picture, for search and the description"""
    if isinstance(f, dict):
        for k, v in f.items():
            if k not in ("kind", "pts", "fill", "c", "w", "src"): words(v, out)
    elif isinstance(f, list):
        for v in f: words(v, out)
    elif isinstance(f, str) and f.strip() and not re.fullmatch(r"[\d.\-]+|#[0-9A-Fa-f]{3,8}", f): out.append(f.strip().lstrip('@'))   # @cave = the CamDay drawing of a cave
    return out


STOPW = set("with from that this they their there which shows showing each into onto over under than then when where what about along between labelled marked drawn using".split())
def tags(cap):   # search words for a picture: the content words of its caption
    return list(dict.fromkeys(w for w in re.findall(r"[a-z]{4,}", cap.lower()) if w not in STOPW))[:8]
# a stage is approved when the owner approved its papers (docs/camday-knowledge/progress/project-status.json readOnlyStages); others are draft
APPROVED = set(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../docs/camday-knowledge/progress/project-status.json"))).get("readOnlyStages", []))

def build(course):
    ix = C(f"web/content/stage{course}.json")
    if not os.path.exists(ix): return None
    subj, stage = SUBJ[course // 10], course % 10
    old = {}
    if os.path.exists(f"{OUT}/stage{course}.json"):
        old = {p["id"]: p for p in json.load(open(f"{OUT}/stage{course}.json", encoding="utf-8"))["pictures"]}
    pics = {}
    for u in json.load(open(ix, encoding="utf-8"))["units"]:
        f = C(f"web/content/{u['id']}.json")
        if not os.path.exists(f): continue
        d = json.load(open(f, encoding="utf-8"))
        where = [(s, "Practice " + s["id"], q) for s in d["sections"] for k in ("req", "prac", "adv", "more", "reserve", "grq") for q in s.get(k, []) if isinstance(q, dict)]
        where += [(None, f"Unit Test {form}", q) for form, paper in d.get("tests", {}).items() if isinstance(paper, list) for q in paper]
        e = C(f"web/content/eou/{u['id']}.json")   # the drawings of the End of Unit Tests of Maths 3-9 (in the other courses they are files, see below)
        if os.path.exists(e): where += [(None, "End of Unit Test", {"id": f"{u['id']}-q{q['n']}", "fig": x["fig"]}) for sec in json.load(open(e, encoding="utf-8"))["sections"] for q in sec["qs"] for x in [q, *q.get("parts", [])] if x.get("fig")]
        for s, place, q in where:
            fig = q.get("fig")
            if not isinstance(fig, dict) or "kind" not in fig: continue
            raw = json.dumps(fig, sort_keys=True, ensure_ascii=False)
            pid = "qf-" + hashlib.sha1(raw.encode()).hexdigest()[:10]
            p = pics.get(pid)
            if p is None:
                w = words(fig, [])
                topic = (s or {}).get("title") or u.get("t") or ""
                p = pics[pid] = {"id": pid, "subject": subj, "stage": stage, "group": "1–3" if stage <= 3 else "4–6" if stage <= 6 else "7–9",
                                 "unit": u["n"], "unitTitle": u.get("t", ""), "topic": topic, "kind": fig["kind"],
                                 "description": (fig["kind"] + (": " + " · ".join(dict.fromkeys(w)) if w else ""))[:160],
                                 "version": old.get(pid, {}).get("version", 1), "fig": fig, "usedBy": []}
            p["usedBy"].append({"q": q["id"], "where": place})
    # Progress Check and Checkpoint papers: their pictures are SVG files in web/media/papers/<paper>/ (only the picture, caption and question id are read)
    # End of Unit Tests of Maths 1-2 and Science 1-6 (tools/pc_print.py UnitTest): their drawings are files too, in web/media/papers/<unit>/
    eou = [{"id": u["id"], "subject": subj, "stage": stage, "number": u["n"], "t": u.get("t", ""), "pcp": 1, "eou": 1} for u in json.load(open(ix, encoding="utf-8"))["units"] if os.path.exists(C(f"web/content/eou/{u['id']}.json"))]
    pcl, away = C("web/content/pc-papers.json"), set()
    prn, cpl = C("web/content/pcp/index.json"), C("web/content/cp-papers.json")   # the print-only papers of Stages 1–2, the Checkpoint papers
    for pp in (json.load(open(pcl, encoding="utf-8")) if os.path.exists(pcl) else []) + ([dict(x, cp=1) for x in json.load(open(cpl, encoding="utf-8"))] if os.path.exists(cpl) else []) + ([dict(x, stage=x["course"] % 10, pcp=1) for x in json.load(open(prn, encoding="utf-8"))] if os.path.exists(prn) else []) + eou:
        if {"Mathematics": "Maths", "English as a Second Language": "ESL"}.get(pp.get("subject"), pp.get("subject")) != subj or pp.get("stage") != stage: continue   # papers say Maths or Mathematics
        pf = C(f"web/content/{'eou' if pp.get('eou') else 'pcp' if pp.get('pcp') else 'demo/papers'}/{pp['id']}.json")
        if not os.path.exists(pf): away.add(pp["id"]); continue   # this workspace has no copy of the paper: its pictures stay in the library as they are (never the older version in content/private/pc2/v1)
        d, what = json.load(open(pf, encoding="utf-8")), "Checkpoint" if pp.get("cp") else "Progress Check"; items = d["items"] if not pp.get("pcp") else [dict(q, id=f"{pp['id']}-q{q['n']}", cap=q.get("alt")) for s in d["sections"] for q in s["qs"]]
        for q in items:
            if not q.get("img"): continue
            src = f"media/papers/{pp['id']}/{q['img']}"
            if not os.path.exists(C("web", src)): continue
            pid = "qf-" + hashlib.sha1(open(C("web", src), "rb").read()).hexdigest()[:10]
            p = pics.get(pid)
            if p is None:
                p = pics[pid] = {"id": pid, "subject": subj, "stage": stage, "group": "1–3" if stage <= 3 else "4–6" if stage <= 6 else "7–9",
                                 "unit": pp["number"] if pp.get("eou") else 0, "unitTitle": pp["t"] if pp.get("eou") else what, "topic": f"End of Unit Test · Unit {pp['number']}" if pp.get("eou") else f"{what} · {'' if pp.get('pcp') else 'Set ' + pp.get('set', 'A') + ' · '}Paper {pp.get('number', 1)}", "kind": "file",
                                 "description": ("file: " + (q.get("cap") or q["img"]))[:160], "version": old.get(pid, {}).get("version", 1), "fig": {"kind": "file", "src": "/" + src}, "usedBy": [],
                                 "status": "approved" if stage in APPROVED else "draft", "tags": tags(q.get("cap") or "")}
            p["usedBy"].append({"q": q["id"], "where": ("End of Unit Test " if pp.get("eou") else what + " ") + pp["id"]})
    for pid, p in old.items():
        kept = [x for x in p["usedBy"] if x["where"].split()[-1] in away]
        if kept: pics.setdefault(pid, dict(p, usedBy=[]))["usedBy"] += kept
    if away: print(f"  {len(away)} papers without a file here: their pictures are kept as they are")
    # a drawing that no question uses any more stays for later (files change in place, icon cards and single CamDay drawings are in catalog.json)
    for pid, p in old.items():
        if pid not in pics and p["kind"] not in ("file", "sciCards") and p["fig"].get("src") != "sf": pics[pid] = dict(p, usedBy=[], status="unused")
    out = sorted(pics.values(), key=lambda p: (p["unit"], p["topic"], p["id"]))
    json.dump({"course": course, "subject": subj, "stage": stage, "count": len(out), "uses": sum(len(p["usedBy"]) for p in out), "pictures": out},
              open(f"{OUT}/stage{course}.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    return {"course": course, "subject": subj, "stage": stage, "count": len(out), "uses": sum(len(p["usedBy"]) for p in out)}


courses = [int(a) for a in sys.argv[1:]] or [k for k in list(range(1, 10)) + list(range(11, 20)) + list(range(21, 30))]
ixf = f"{OUT}/index.json"; index = {s["course"]: s for s in (json.load(open(ixf))["stages"] if os.path.exists(ixf) else [])}
for k in courses:
    r = build(k)
    if r: index[k] = r; print(f"{r['subject']} Stage {r['stage']}: {r['count']} pictures, used {r['uses']} times")
json.dump({"stages": [index[k] for k in sorted(index)]}, open(ixf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
