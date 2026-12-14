#!/usr/bin/env python3
"""Science 7–9 videos rebuilt on the old voice (user, 11 Dec): moves a fresh render to its own name and ships a unit.
  python3 tools/maths_video/sci_redo.py name  8 1.2 1.3      → web/media/mv/sc8/1-2.mp4 → 1-2-2.mp4 (+ srt, poster); the published
                                                              1-2.srt and poster are put back; the index entry points at the new files
  python3 tools/maths_video/sci_redo.py up    8 1.2 1.3      → marks them uploaded and copies them into the lessons (apply.py)
  python3 tools/maths_video/sci_redo.py main  8 1 "msg"      → one commit on origin/main with this unit's lesson file, its index entries
                                                              and the files listed in git as changed for it (no other change from staging)
The new name keeps production's old video untouched until the lesson file that points at it is released."""
import json, os, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
IDX = os.path.join(ROOT, "web", "media", "mv", "index.json")
run = lambda *a, **k: subprocess.run(a, cwd=ROOT, check=True, **k)


def name(stage, secs):
    d = json.load(open(IDX)); mv = os.path.join(ROOT, "web", "media", "mv", f"sc{stage}")
    for sec in secs:
        b = sec.replace(".", "-")
        for ext in (".mp4", ".srt", "_poster.jpg"):
            os.replace(os.path.join(mv, b + ext), os.path.join(mv, b + "-2" + ext))
        for ext in (".srt", "_poster.jpg"):   # the published files of the old video are tracked: restore them
            if subprocess.run(["git", "ls-files", "--error-unmatch", f"web/media/mv/sc{stage}/{b}{ext}"], cwd=ROOT, capture_output=True).returncode == 0:
                run("git", "checkout", "--", f"web/media/mv/sc{stage}/{b}{ext}")
        e = d[f"sc{stage}"][sec]; size = os.path.getsize(os.path.join(mv, b + "-2.mp4"))
        e.update(src=f"media/mv/sc{stage}/{b}-2.mp4?v={size}", poster=f"media/mv/sc{stage}/{b}-2_poster.jpg", srt=f"media/mv/sc{stage}/{b}-2.srt", up=False)
        print(sec, e["src"], e["dur"])
    json.dump(d, open(IDX, "w"), ensure_ascii=False, indent=1)


def up(stage, secs):
    d = json.load(open(IDX))
    for sec in secs: d[f"sc{stage}"][sec]["up"] = True
    json.dump(d, open(IDX, "w"), ensure_ascii=False, indent=1)
    run("python3", "tools/maths_video/apply.py", f"sc{stage}")
    changed = subprocess.run(["git", "diff", "--name-only", "web/content"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    for f in changed:   # apply.py rewrites every unit file; keep only real changes
        if json.loads(subprocess.run(["git", "show", f"HEAD:{f}"], cwd=ROOT, capture_output=True, text=True).stdout) == json.load(open(os.path.join(ROOT, f))):
            run("git", "checkout", "--", f)


def main_release(stage, unit, msg):
    """commit on top of origin/main: this unit's lesson file and its sc{stage} index entries from the working tree, plus the given
    unit's new media files; production's other files stay as they are"""
    env = dict(os.environ, GIT_INDEX_FILE="/tmp/main_release.idx")
    g = lambda *a: subprocess.run(["git", *a], cwd=ROOT, env=env, check=True, capture_output=True, text=True).stdout.strip()
    run("git", "fetch", "-q", "origin", "+refs/heads/main:refs/remotes/origin/main")   # this clone has no fetch refspec
    g("read-tree", "origin/main")
    put = lambda path, data: g("update-index", "--add", "--cacheinfo", "100644," + subprocess.run(["git", "hash-object", "-w", "--stdin"], cwd=ROOT, input=data, capture_output=True, check=True).stdout.decode().strip() + "," + path)
    lesson = f"web/content/stage{stage}-unit{unit:02d}.json"
    put(lesson, open(os.path.join(ROOT, lesson), "rb").read())
    mine = json.load(open(IDX))[f"sc{stage}"]; theirs = json.loads(subprocess.run(["git", "show", "origin/main:web/media/mv/index.json"], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
    secs = [s for s in mine if s.split(".")[0] == str(unit) and mine[s].get("oldvoice")]
    for s in secs: theirs[f"sc{stage}"][s] = mine[s]
    put("web/media/mv/index.json", json.dumps(theirs, ensure_ascii=False, indent=1).encode())
    for s in secs:
        b = s.replace(".", "-")
        for ext in (".srt", "_poster.jpg"): put(f"web/media/mv/sc{stage}/{b}-2{ext}", open(os.path.join(ROOT, "web", "media", "mv", f"sc{stage}", f"{b}-2{ext}"), "rb").read())
    t = g("write-tree"); c = g("commit-tree", t, "-p", "origin/main", "-m", msg)
    run("git", "push", "-q", "origin", f"{c}:refs/heads/main"); print("main ←", c, secs)


if __name__ == "__main__":
    cmd, stage = sys.argv[1], int(sys.argv[2])
    if cmd == "name": name(stage, sys.argv[3:])
    elif cmd == "up": up(stage, sys.argv[3:])
    elif cmd == "main": main_release(stage, int(sys.argv[3]), sys.argv[4])
