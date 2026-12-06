#!/usr/bin/env python3
"""CamDay Visual Library – inventory of every ready-made picture use (emoji, icon fonts, outside images) in CamDay.
Writes web/library/inv/summary.json and one file per area (videos-<tag>.json, content.json, ui.json, files.json).
Each use gets a stable id, where it is (lesson, video time / question / screen), the picture now, the context sentence
that says what it must show there, and a status. Replacements are recorded in web/library/inv/replacements.json
(written by hand / by the batch tools) and joined here, so re-running never loses a decision.
Run: python3 tools/library_inventory.py"""
import datetime, glob, hashlib, importlib, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
WEB = os.path.join(ROOT, "web"); OUT = os.path.join(WEB, "library", "inv")
sys.path.insert(0, os.path.join(ROOT, "content", "authoring"))
# pictographic emoji and symbols drawn by the device's emoji font (not plain text like ✓ in a sentence? – those count too: they are someone else's glyphs)
EMO = re.compile("(?:[\U0001F1E6-\U0001F1FF]{2}|[\U0001F000-\U0001FAFF☀-➿⬅-⭕⌚⌛⏩-⏺←-⇿™ℹⓂ〰〽㊗㊙](?:️)?(?:‍[\U0001F000-\U0001FAFF☀-➿](?:️)?)*)")
uid = lambda *p: hashlib.sha1("|".join(map(str, p)).encode()).hexdigest()[:12]
INDEX = json.load(open(os.path.join(WEB, "media", "mv", "index.json")))
REPL = json.load(open(os.path.join(OUT, "replacements.json"))) if os.path.exists(os.path.join(OUT, "replacements.json")) else {}
strip = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>|\$\$[^$]*\$\$", " ", str(h))).strip()

def subj_of(tag): return "ESL" if tag.startswith("e") else "Science" if tag.startswith("sc") else "Maths"   # s7 = Maths Stage 7
def stage_of(tag): return int(re.sub(r"\D", "", tag))
def strings(o, path=""):
    if isinstance(o, str): yield path, o
    elif isinstance(o, dict):
        for k, v in o.items(): yield from strings(v, f"{path}.{k}" if path else k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from strings(v, f"{path}[{i}]")

def caption_time(caps, say, after):
    """time the narration of this step starts: the first caption at or after `after` whose text begins the step's words"""
    w = strip(say)[:24].lower()
    for t, c in caps:
        if t >= after - 0.01 and w and (c.lower().startswith(w[:min(len(w), len(c))]) or w.startswith(c.lower()[:24])): return t
    return None

def videos():
    out = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "content", "authoring", "maths_video", "*_u[0-9][0-9].py"))):
        name = os.path.basename(path)[:-3]; tag = name.split("_")[0]; unit = int(name.split("_u")[1])
        key = tag[1:] if re.fullmatch(r"s\d", tag) else tag   # Maths videos are indexed by the bare stage number
        if key not in INDEX: continue
        try: m = importlib.import_module("maths_video." + name)
        except Exception as e: print("skip", name, e); continue
        for sec, scenes in getattr(m, "VIDEOS", {}).items():
            ent = INDEX[key].get(sec)
            if not ent: continue
            caps = ent.get("captions") or []; t_prev = 0.0; vid = f"{tag}/{sec}"
            for si, sc in enumerate(scenes):
                for pi, st in enumerate(sc.get("steps", [])):
                    t = caption_time(caps, st.get("say", ""), t_prev)
                    if t is not None: t_prev = t
                    for ai, a in enumerate(st.get("do", [])):
                        for p, s in strings(a):
                            if p in ("a", "kind"): continue
                            for k, e in enumerate(EMO.findall(s)):
                                i = uid(vid, si, pi, ai, p, k)
                                out.setdefault(tag, []).append(dict(id=i, subject=subj_of(tag), stage=stage_of(tag), unit=unit, lesson=sec, activity="video",
                                    video=ent["src"].split("?")[0], t=t, t_note=None if t is not None else "time not matched to a caption",
                                    scene=sc.get("title", ""), say=strip(st.get("say", ""))[:300], action=a.get("a"), field=p, current=e,
                                    text=strip(s)[:160], how="emoji action" if a.get("a") == "emoji" else "emoji inside text",
                                    burned=bool(ent.get("burned")), up=bool(ent.get("up"))))
    return out

def template():
    """things the video template itself puts into every video"""
    eng = open(os.path.join(ROOT, "tools", "maths_video", "engine.js")).read(); rows = []
    for m in EMO.finditer(eng):
        line = eng.count("\n", 0, m.start()) + 1; ctx = eng[max(0, m.start() - 80): m.end() + 40].replace("\n", " ")
        rows.append(dict(id=uid("engine", line, m.group()), where=f"tools/maths_video/engine.js:{line}", current=m.group(), text=ctx, affects="every video rendered with this template"))
    if "<img src=\"${spec.icon}\">" in eng: rows.append(dict(id=uid("engine", "spec.icon"), where="tools/maths_video/engine.js header", current="<img spec.icon>", text="header picture of every video", affects="every video"))
    return rows

def content():
    rows = []
    for f in sorted(glob.glob(os.path.join(WEB, "content", "stage*-unit*.json"))):
        st = int(re.search(r"stage(\d+)", f).group(1)); d = json.load(open(f)); unit = int(re.search(r"unit(\d+)", f).group(1))
        subj = "ESL" if 21 <= st <= 29 else "Maths" if 10 < st < 20 else "Science"; stage = st - 20 if subj == "ESL" else st - 10 if subj == "Maths" else st
        def walk(o, ctx):
            if isinstance(o, dict):
                if "id" in o and isinstance(o["id"], str) and re.match(r"^[a-z]\d", o["id"]): ctx = dict(ctx, q=o["id"], prompt=strip(o.get("prompt", ""))[:200])
                for k, v in o.items():
                    if k in ("lv", "captions"): continue   # the video's own captions are covered by the video scan
                    if isinstance(v, str):
                        for n, e in enumerate(EMO.findall(v)):
                            rows.append(dict(id=uid(f, ctx.get("q"), k, v[:40], n), subject=subj, stage=stage, unit=unit, file=os.path.relpath(f, ROOT), q=ctx.get("q"), prompt=ctx.get("prompt"), field=k, current=e, text=strip(v)[:160],
                                             activity="picture card" if k in ("e",) else "text"))
                    else: walk(v, ctx)
            elif isinstance(o, list):
                for v in o: walk(v, ctx)
        walk(d, {})
    return rows

def ui():
    rows = []
    for f in sorted(glob.glob(os.path.join(WEB, "*.js")) + glob.glob(os.path.join(WEB, "*.html")) + glob.glob(os.path.join(WEB, "*.css")) + glob.glob(os.path.join(WEB, "shared", "*.js"))):
        if os.path.basename(f) in ("config.js",): continue
        src = open(f, encoding="utf-8", errors="ignore").read(); rel = os.path.relpath(f, ROOT)
        for m in EMO.finditer(src):
            line = src.count("\n", 0, m.start()) + 1
            rows.append(dict(id=uid(rel, line, m.start()), file=rel, line=line, current=m.group(), text=src[max(0, m.start() - 60): m.end() + 30].replace("\n", " "), how="emoji glyph"))
        for m in re.finditer(r"https?://[^\s\"'()]+\.(?:png|jpe?g|gif|webp|svg)", src):
            line = src.count("\n", 0, m.start()) + 1; rows.append(dict(id=uid(rel, line, m.group()), file=rel, line=line, current=m.group(), text="outside image URL", how="outside image"))
    return rows

def files():
    rows = []
    for f in glob.glob(os.path.join(WEB, "**", "*"), recursive=True):
        if not re.search(r"\.(png|jpe?g|gif|webp|svg|ico)$", f, re.I) or "/media/mv/" in f or "/library/" in f: continue
        rel = os.path.relpath(f, ROOT); rows.append(dict(id=uid(rel), file=rel, bytes=os.path.getsize(f), how="picture file"))
    return rows

def old_footage():
    """Science 7–9 lessons rebuilt over an older video: what the old footage shows can only be checked by eye"""
    rows = []
    for path in sorted(glob.glob(os.path.join(ROOT, "content", "authoring", "maths_video", "sc[789]_u*.py"))):
        m = importlib.import_module("maths_video." + os.path.basename(path)[:-3])
        for sec, src in getattr(m, "OLD", {}).items(): rows.append(dict(id=uid("old", path, sec), file=os.path.relpath(path, ROOT), lesson=sec, old=src, note="narration reused from an old video; picture is new – no old frames in the output"))
    return rows

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    V = videos(); areas = {}
    for tag, rows in V.items(): areas[f"videos-{tag}"] = rows
    areas["template"] = template(); areas["content"] = content(); areas["ui"] = ui(); areas["files"] = files(); areas["old"] = old_footage()
    vstat = json.load(open(os.path.join(OUT, "videos.json"))) if os.path.exists(os.path.join(OUT, "videos.json")) else {}
    summ = {"generated": datetime.date.today().isoformat(), "areas": {}, "videos": {"total": sum(len(v) for v in INDEX.values()), "with_uses": len({(r["video"]) for rows in V.values() for r in rows}), "verified": sum(1 for v in vstat.values() if v.get("status") == "verified")}}
    SYM = {"→": "symarrow", "➡": "symarrow", "↔": "symboth", "✓": "symtick", "✔": "symtick", "✅": "symtick", "☑": "symtick", "✗": "symcross", "✘": "symcross", "❌": "symcross", "❓": "symask", "⏸": "sympause", "✍": "symwrite", "⭐": "symstar", "🌟": "symstar", "👆": "sympoint"}   # web/art2.js CamSym.SYM
    for k, rows in areas.items():
        # a use found once stays on the list: when its source is fixed it is no longer in the scan, but the published video still has it until it is exported again
        old = os.path.join(OUT, k + ".json"); seen = {r["id"] for r in rows}
        if os.path.exists(old): rows += [dict(r, source_fixed=True) for r in json.load(open(old)) if r["id"] not in seen]
        for r in rows:
            r.pop("replacement", None); rp = REPL.get(r["id"]); sym = SYM.get(str(r.get("current", "")).replace("\ufe0f", ""))
            if rp: r["status"] = rp["status"]; r["replacement"] = rp
            elif sym and k.startswith(("videos-", "template")): r["status"] = "replaced"; r["replacement"] = dict(asset=sym, why="CamDay symbol, drawn by the video template (CamSym) in every new export")
            elif r.get("source_fixed"): r["status"] = "replaced"
            else: r["status"] = "open"
        areas[k] = rows
        json.dump(rows, open(os.path.join(OUT, k + ".json"), "w"), ensure_ascii=False, separators=(",", ":"))
        st = {}
        for r in rows: st[r["status"]] = st.get(r["status"], 0) + 1
        summ["areas"][k] = dict(uses=len(rows), status=st, distinct=len({r.get("current") for r in rows}))
    summ["videos"]["with_uses"] = len({r["video"] for k, rows in areas.items() if k.startswith("videos-") for r in rows})
    json.dump(summ, open(os.path.join(OUT, "summary.json"), "w"), ensure_ascii=False, indent=1)
    tot = sum(a["uses"] for k, a in summ["areas"].items() if k.startswith("videos-"))
    print("video uses", tot, "in", summ["videos"]["with_uses"], "of", summ["videos"]["total"], "videos")
    for k, a in summ["areas"].items(): print(f"  {k:14} {a['uses']:6} uses  {a['distinct']:4} distinct")
