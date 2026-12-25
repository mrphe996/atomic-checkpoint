#!/usr/bin/env python3
"""Put the Maths lesson notes v3 into the published course files (web/content/stage1N-unitUU.json).
build_maths.py does the same at build time; this script updates the site without the private sources.
It stops, with nothing written for that unit, where a lesson file no longer says what the notes say: the lessons were repaired there, not in the notes.
Not a step of printing: tools/build_books.py prints the lesson file as it is. Usage: python3 tools/apply_notes_v3.py [stage …]   (default: every stage that has notes)"""
import glob, json, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "content", "authoring"))
from maths_notes_v3.apply import apply, notes_for

stages = [int(a) for a in sys.argv[1:]] or [s for s in range(3, 10) if notes_for(s)]
for st in stages:
    tot = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "web", "content", f"stage{10 + st}-unit[0-9][0-9].json"))):
        unit = int(f[-7:-5]); was = json.load(open(f, encoding="utf-8"))
        d, n = apply(st, unit, json.loads(json.dumps(was))); d = json.loads(json.dumps(d))   # as the file would read
        lost = [a["id"] for a, b in zip(was["sections"], d["sections"]) if any(a.get(k) != b.get(k) for k in {*a, *b} - {"book"})]
        if lost: sys.exit(f"{os.path.basename(f)}: not written. Lessons {', '.join(lost)} were repaired in the lesson file; these notes would put the old text back. Edit the lesson file.")
        if n: json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False); tot += n
    print(f"Maths Stage {st}: {tot} sections with v3 notes")
