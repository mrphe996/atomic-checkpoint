#!/bin/sh
# Put edited Maths practice/lesson notes (content/authoring/maths_notes_v4) into the published course files of one stage,
# without rebuilding the Read-the-PDF pages: the book fields used only by tools/build_books.py are dropped again.
# Usage: tools/publish_maths_practice.sh 7
set -e
cd "$(dirname "$0")/.."
python3 tools/apply_notes_v3.py "$1"   # stops here when a lesson file has repairs that the notes do not have
python3 tools/maths_video/apply.py "$1"
python3 - "$1" <<'P'
import glob, json, sys
for f in sorted(glob.glob(f"web/content/stage1{sys.argv[1]}-unit[0-9][0-9].json")):
    d = json.load(open(f, encoding="utf-8")); hit = False
    for s in d["sections"]:
        if "book" in s and s.get("pdf"): s.pop("book"); hit = True
    if hit: json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False)
P
python3 tools/build_qfigs.py "1$1" > /dev/null   # keep the stage's picture library (Visual Library → Hình câu hỏi) in step
