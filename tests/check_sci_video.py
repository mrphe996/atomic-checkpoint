#!/usr/bin/env python3
"""Science 7–9 new videos: check every lesson written in content/authoring/maths_video/sc{7,8,9}_uNN.py.
  - the video asks the pause questions of QS, in the same order, and at least 7 of them:
    ≥ 3 typed (fill in), ≥ 2 match, ≥ 2 others (predict, read, explain)
  - Practice has ≥ 4 typed, ≥ 2 match and ≥ 3 others; every question has a hint and a reason or model answer
  - every question's own model answer is marked correct by shared/grade-core.js (the marker the site uses)
  - the question card drawn in the film has no number that the question on the page does not have (CARD-NUMBER-01), and no picture shows the code of a sign, such as \\u201c (RAW-CODE-01)
  - the lesson file has the pause questions of the script word for word (film_cards.py only adds accepted answers and gives a new question its own code): SCRIPT-STEP-01
  - once rendered (web/media/mv/index.json): a pause time for every question, inside the video, in order, with a "Watch this part again" start before it
Usage: python3 tests/check_sci_video.py [sc8_u08 …]"""
import glob, importlib, json, os, re, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "content", "authoring"))
mods = sys.argv[1:] or sorted(os.path.basename(f)[:-3] for f in glob.glob(os.path.join(ROOT, "content", "authoring", "maths_video", "sc[789]_u*.py")))
idx = json.load(open(os.path.join(ROOT, "web", "media", "mv", "index.json")))
TYPED = ("short", "cloze")
from film_cards import bare
import film_why
words = lambda q: {k: bare(v) if k == "accept" else v for k, v in json.loads(json.dumps(q)).items() if k != "id"}
numbers = lambda o: set(re.findall(r"\d+(?:\.\d+)?", re.sub(r"<[^>]+>|(?<=\d),(?=\d{3})", "", json.dumps(o, ensure_ascii=False))))
bad, allq, n = [], [], 0
for name in mods:
    M = importlib.import_module(f"maths_video.{name}"); tag = name.split("_")[0]
    lessons = {s["id"]: {x["id"]: x["q"] for x in s["stops"]} for s in json.load(open(os.path.join(ROOT, "web", "content", f"stage{name[2]}-unit{name[-2:]}.json"), encoding="utf-8"))["sections"]}
    for sec in dict.fromkeys(list(M.VIDEOS) + list(M.QS)):   # QS without VIDEOS: an old video in the new frame (reframe.py), new pause questions only
        n += 1; L = f"{tag} {sec}"; qs = M.QS.get(sec, {}); pr = M.PRAC.get(sec, []); scenes = M.VIDEOS.get(sec)
        asked = [st["pause"] for sc in scenes for st in sc["steps"] if st.get("pause")] if scenes else list(qs)
        if asked != list(qs): bad.append(f"{L}: the video asks {asked}, QS has {list(qs)}")
        for st in [st for sc in scenes or [] for st in sc["steps"]]:
            if re.search(r"\\\\u[0-9a-f]{4}", json.dumps(st)): bad.append(f"{L}: the picture shows the code of a sign: {st['do']}")
            more = numbers([d.get("html") for d in st["do"]]) - numbers(qs.get(st["pause"])) if st.get("pause") else 0
            if more: bad.append(f"{L} {st['pause']}: the card in the film says {sorted(more)}, the question does not")
        for k, q in qs.items():
            x = lessons[sec].get(k) or lessons[sec].get(sec + "-k" + k.split("k")[-1])
            if len(bare(q.get("accept", []))) < len(q.get("accept", [])): bad.append(f"{L} {k}: an accepted pattern starts like those of freer() in film_cards.py and would be thrown away: write it without three brackets at the start")
            if x and x["id"] in film_why.WHY: q = {**q, "follow": film_why.follow(x["id"])}   # the three sentences of a typed explanation are kept in content/authoring/film_why.py
            if not x or words(x) != words(q): bad.append(f"{L} {k}: the lesson has {'no such question' if not x else 'other words: ' + ', '.join(a for a in {**q, **x} if a != 'id' and words(q).get(a) != words(x).get(a))}")
        kinds = [q["type"] for q in qs.values()]
        t, m = sum(k in TYPED for k in kinds), kinds.count("match")
        if len(kinds) < 7 or t < 3 or m < 2 or len(kinds) - t - m < 2: bad.append(f"{L}: pauses {len(kinds)} (typed {t}, match {m}, other {len(kinds) - t - m})")
        pk = [q["type"] for q in pr]; t, m = sum(k in TYPED for k in pk), pk.count("match")
        if scenes and sec not in getattr(M, "OLD", {}) and (t < 4 or m < 2 or len(pk) - t - m < 3): bad.append(f"{L}: new Practice typed {t}, match {m}, other {len(pk) - t - m}")
        for q in list(qs.values()) + pr:
            if not q.get("hint") or not (q.get("reason") or q.get("model")): bad.append(f"{L} {q['id']}: needs a hint and a reason")
            allq.append([L, q])
        v = idx.get(tag, {}).get(sec)
        if v:
            ts = [v["times"].get(k) for k in qs]
            if None in ts or ts != sorted(ts) or max(ts) > v["dur"] - 2: bad.append(f"{L}: pause times {ts} (video {v['dur']} s)")
            if any(v.get("rev", {}).get(k, 0) >= v["times"][k] for k in qs if k in v["times"]): bad.append(f"{L}: a Watch again start is not before its pause")
js = r"""
const G = require(process.argv[1] + '/shared/grade-core.js'); const L = JSON.parse(require('fs').readFileSync(0, 'utf8')); let bad = 0;
const right = q => { switch (q.type) { case 'mcq': return q.options.findIndex(o => o.ok); case 'multi': return q.options.map((o, i) => o.ok ? i : -1).filter(i => i >= 0);
  case 'num': return { v: String(q.answer), u: q.unit }; case 'match': return Object.fromEntries(q.pairs.map(p => [p.l, p.r])); case 'explain': return q.model; case 'order': return q.items.slice();
  case 'grid': return q.rows.map(r => r.a.slice()); case 'short': return G.answerText(q); case 'cloze': return q.blanks.map(b => b.find(a => !(a[0] === '/' && a.lastIndexOf('/') > 0)) || ''); } return null; };
for (const [l, q] of L) { const r = G.grade(q, right(q)); if (!r.ok && !(q.type === 'explain' && r.frac >= 0.99)) { bad++; console.log(`✗ ${l} ${q.id} (${q.type}): its model answer is not marked correct ${JSON.stringify(r.fb || '')}`); } }
console.log(`${L.length} questions marked with their own model answers, ${bad} failed`); process.exit(bad ? 1 : 0);"""
r = subprocess.run(["node", "-e", js, ROOT], input=json.dumps(allq), capture_output=True, text=True)
print(r.stdout.strip() or r.stderr.strip())
for b in bad: print("✗", b)
print(f"{n} lessons checked, {len(bad)} problems")
sys.exit(1 if bad or r.returncode else 0)
