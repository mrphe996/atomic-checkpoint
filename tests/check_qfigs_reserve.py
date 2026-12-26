"""Every picture of a reserve question stays in the Visual Library (mistakes.jsonl LIBRARY-RESERVE-01).
Usage: python3 tests/check_qfigs_reserve.py [stage ...]   (default: 7 8 9; run python3 tools/build_qfigs.py <stage> first)"""
import glob, hashlib, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad = 0
for st in sys.argv[1:] or ["7", "8", "9"]:
    have = {p["id"] for p in json.load(open(os.path.join(ROOT, f"web/library/qfigs/stage{st}.json")))["pictures"]}
    for f in sorted(glob.glob(os.path.join(ROOT, f"web/content/stage{st}-unit*.json"))):
        for s in json.load(open(f))["sections"]:
            for q in s.get("reserve") or []:
                fig = q.get("fig")
                if not isinstance(fig, dict) or "kind" not in fig: continue
                pid = "qf-" + hashlib.sha1(json.dumps(fig, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:10]   # = tools/build_qfigs.py
                if pid not in have: bad += 1; print(f"missing from library: {os.path.basename(f)} {q['id']} {pid}")
print(f"{bad} reserve pictures missing"); sys.exit(1 if bad else 0)
