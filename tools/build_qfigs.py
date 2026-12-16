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
    elif isinstance(f, str) and f.strip() and not re.fullmatch(r"[\d.\-]+|#[0-9A-Fa-f]{3,8}", f): out.append(f.strip())
    return out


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
        where = [(s, "Practice " + s["id"], q) for s in d["sections"] for k in ("req", "prac", "adv", "more") for q in s.get(k, []) if isinstance(q, dict)]
        where += [(None, f"Unit Test {form}", q) for form, paper in d.get("tests", {}).items() if isinstance(paper, list) for q in paper]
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
    # Progress Check papers: their pictures are SVG files in web/media/papers/<paper>/ (only the picture, caption and question id are read)
    pcl = C("web/content/pc-papers.json")
    for pp in (json.load(open(pcl, encoding="utf-8")) if os.path.exists(pcl) else []):
        if pp.get("subject") != subj or pp.get("stage") != stage: continue
        pf = C(f"web/content/demo/papers/{pp['id']}.json")
        if not os.path.exists(pf): continue
        for q in json.load(open(pf, encoding="utf-8"))["items"]:
            if not q.get("img"): continue
            src = f"media/papers/{pp['id']}/{q['img']}"
            if not os.path.exists(C("web", src)): continue
            pid = "qf-" + hashlib.sha1(open(C("web", src), "rb").read()).hexdigest()[:10]
            p = pics.get(pid)
            if p is None:
                p = pics[pid] = {"id": pid, "subject": subj, "stage": stage, "group": "1–3" if stage <= 3 else "4–6" if stage <= 6 else "7–9",
                                 "unit": 0, "unitTitle": "Progress Check", "topic": f"Progress Check · Set {pp.get('set', 'A')} · Paper {pp.get('number', 1)}", "kind": "file",
                                 "description": ("file: " + (q.get("cap") or q["img"]))[:160], "version": old.get(pid, {}).get("version", 1), "fig": {"kind": "file", "src": "/" + src}, "usedBy": []}
            p["usedBy"].append({"q": q["id"], "where": "Progress Check " + pp["id"]})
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
