#!/usr/bin/env python3
"""Unit Test A/B hand-over between branches (Codex works on mv-codex-unit-tests, Claude integrates on staging).
  export: python3 tools/tests_ab.py export stage17-unit01 [out.json]   -> {"unit", "tests": {"A", "B", "pass"}}
  apply:  python3 tools/tests_ab.py apply patch.json                   -> replaces ONLY tests.A/B/pass in web/content/<unit>.json
  check:  python3 tools/tests_ab.py check patch.json                   -> validates without writing
Never put answer keys in a patch: tests in web/content carry no keys (the keys live server-side, outside git)."""
import json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
KEYS = ("answer", "accept", "expr", "model", "rubric", "need", "ans", "key", "keys")   # fields that would leak a key


def unit_path(unit):
    return os.path.join(ROOT, "web", "content", unit + ".json")


def problems(patch):
    out, t = [], patch.get("tests") or {}
    if not os.path.exists(unit_path(patch.get("unit", ""))): out.append(f"unknown unit {patch.get('unit')!r}")
    for form in ("A", "B"):
        qs = t.get(form)
        if not isinstance(qs, list) or not qs: out.append(f"tests.{form} missing or empty"); continue
        ids = [q.get("id") for q in qs]
        if len(set(ids)) != len(ids) or None in ids: out.append(f"tests.{form}: ids missing or repeated")
        for q in qs:
            leak = [k for k in KEYS if k in q] + ([1] if any(isinstance(c, dict) and "ans" in c for r in q.get("rows", []) for c in r) else [])
            if leak: out.append(f"{q.get('id')}: answer-key field in a public test item ({leak})")
            if not str(q.get("prompt", "")).strip(): out.append(f"{q.get('id')}: empty prompt")
    return out


def main(a):
    if a[:1] == ["export"]:
        d = json.load(open(unit_path(a[1])))
        out = json.dumps({"unit": a[1], "tests": d["tests"]}, ensure_ascii=False, indent=1)
        open(a[2], "w").write(out) if len(a) > 2 else print(out)
        return 0
    if a[:1] in (["apply"], ["check"]):
        patch = json.load(open(a[1])); bad = problems(patch)
        if bad: print("\n".join("FAIL " + b for b in bad)); return 1
        if a[0] == "check": print("ok"); return 0
        p = unit_path(patch["unit"]); raw = open(p).read(); d = json.loads(raw)
        before = {k: v for k, v in d.items() if k != "tests"}
        d["tests"] = dict(d.get("tests", {}), **{k: patch["tests"][k] for k in ("A", "B", "pass") if k in patch["tests"]})
        assert {k: v for k, v in d.items() if k != "tests"} == before   # nothing but the tests changes
        json.dump(d, open(p, "w"), ensure_ascii="\\u" in raw[:5000], separators=(",", ":"))
        print(f"applied tests.A/B to {patch['unit']}"); return 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
