#!/usr/bin/env python3
"""Apply reviewed Practice fixes for Maths and Science Stages 3-6 (out-<course>.json, see content/private/align/primary/FIX.md).
Each entry replaces one Practice question in place (same id, same pool, same position) or keeps it. Nothing else changes.
Usage: python3 tools/primary_apply.py [--check] <out.json ...>     (--check: validate only, write nothing)
Refuses: unknown id, changed id, objective not in the lesson, an option question without exactly one / at least one right option,
a wrong option without feedback, a number question without a numeric answer, an empty worked answer, a short prompt,
a near-copy of a Unit Test question of the unit, and a kept picture on a question whose numbers changed (delete it or keep the numbers)."""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POOLS = ('req', 'prac', 'adv', 'more', 'ext')
nums = lambda t: set(re.findall(r'\d+(?:\.\d+)?', t)); words = lambda t: set(re.findall(r'[a-z]{3,}', t.lower()))


def copied(a, b):
    na, nb, wa, wb = nums(a), nums(b), words(a), words(b)
    return len(na) >= 2 and na == nb and wa and wb and len(wa & wb) / min(len(wa), len(wb)) >= 0.7


def problems(new, old, sec, tests):
    p = []; t = new.get('type')
    if new.get('id') != old['id']: p.append('id changed')
    if new.get('obj') not in (sec.get('objs') or []): p.append(f"obj {new.get('obj')} not in the lesson ({sec.get('objs')})")
    if len(str(new.get('prompt') or '')) < 12: p.append('prompt too short')
    if not str(new.get('reason') or '').strip(): p.append('empty worked answer (reason)')
    if t in ('mcq', 'multi'):
        o = new.get('options') or []; ok = [x for x in o if isinstance(x, dict) and x.get('ok')]
        if len(o) < 2 or (t == 'mcq' and len(ok) != 1) or (t == 'multi' and not ok): p.append('options need exactly one right answer (mcq) / at least one (multi)')
        if any(isinstance(x, dict) and not x.get('ok') and not x.get('fb') for x in o): p.append('a wrong option has no feedback (fb)')
        if len({str(x.get('t')) for x in o if isinstance(x, dict)}) != len(o): p.append('two options are the same')
    if t in ('num', 'steps') and not isinstance(new.get('answer'), (int, float)): p.append('numeric answer missing')
    if t == 'short' and not new.get('accept'): p.append('short needs accept')
    if t == 'explain' and not (new.get('rubric') and new.get('model')): p.append('explain needs rubric and model')
    if t == 'order' and len(new.get('items') or []) < 3: p.append('order needs 3+ items')
    if t == 'match' and len(new.get('pairs') or []) < 2: p.append('match needs pairs')
    if t == 'grid' and not (new.get('cols') and all(r.get('a') for r in new.get('rows') or [{}])): p.append('grid needs cols and answered rows')
    if new.get('fig') and new.get('fig') == old.get('fig') and nums(str(new.get('prompt'))) != nums(str(old.get('prompt'))) and isinstance(old.get('fig'), dict) and old['fig'].get('kind') not in ('sciCards', 'vfig'):
        p.append('picture kept but the numbers changed: delete fig or keep the numbers')
    hit = next((x for x in tests if copied(str(new.get('prompt')), x)), None)
    if hit: p.append('too close to a Unit Test question: ' + hit[:60])
    return p


def main(args):
    check = '--check' in args; files = [a for a in args if not a.startswith('--')]; bad = 0; done = {'keep': 0, 'replace': 0, 'patch': 0}
    index = {}
    for f in glob.glob(os.path.join(ROOT, 'web/content/stage*-unit*.json')):
        if re.search(r'stage1?[3-6]-unit', f): index[f] = None
    where = {}
    for f in index:
        U = json.load(open(f))
        for si, s in enumerate(U['sections']):
            for pool in POOLS:
                for qi, q in enumerate(s.get(pool) or []): where[q['id']] = (f, si, pool, qi)
    byfile = {}
    for of in files:
        for e in json.load(open(of)):
            i = e.get('id')
            if i not in where: print(f'{of}: {i}: unknown id'); bad += 1; continue
            if e.get('action') == 'keep': done['keep'] += 1; continue
            if e.get('action') == 'patch' and isinstance(e.get('set'), dict) and not {'id', 'origin'} & set(e['set']): byfile.setdefault(where[i][0], []).append(e); continue
            if e.get('action') != 'replace' or not isinstance(e.get('q'), dict): print(f'{of}: {i}: action must be keep, patch with set, or replace with q'); bad += 1; continue
            byfile.setdefault(where[i][0], []).append(e)
    for f, es in byfile.items():
        raw = open(f).read(); U = json.loads(raw); tests = [q['prompt'] for k in ('A', 'B') for q in U.get('tests', {}).get(k, [])]
        for e in es:
            _, si, pool, qi = where[e['id']]; sec = U['sections'][si]; old = sec[pool][qi]
            # patch: a small correction to some fields of a question (a hint, a picture, a data table); null removes the field
            if e['action'] == 'patch':
                for k, v in e['set'].items(): old.pop(k, None) if v is None else old.__setitem__(k, v)
                done['patch'] += 1; continue
            pr = problems(e['q'], old, sec, tests)
            if pr: print(f"{e['id']}: " + '; '.join(pr)); bad += 1; continue
            # a rewritten new question is still the lesson's new question
            new = dict(e['q']); new['origin'] = 'CREATE_NEW' if old.get('origin') == 'CREATE_NEW' else 'IMPROVE'; sec[pool][qi] = new; done['replace'] += 1
        # keep the file's own formatting (compact or spaced, escaped or not) so the diff shows only the questions
        if not check and not bad: json.dump(U, open(f, 'w'), ensure_ascii='\\u' in raw[:5000], separators=(', ', ': ') if '": ' in raw[:300] else (',', ':'))
    print(f"{bad} problems; keep {done['keep']}, replace {done['replace']}, patch {done['patch']}" + (' (check only)' if check else ''))
    return 1 if bad else 0


def selftest():
    sec = {'objs': ['O1']}; old = {'id': 'x1', 'prompt': '2 + 3?', 'fig': {'kind': 'bars'}}
    good = {'id': 'x1', 'type': 'num', 'obj': 'O1', 'prompt': 'Mai has 12 pens and buys 7 more. How many now?', 'answer': 19, 'reason': '12 + 7 = 19.'}
    assert not problems(good, old, sec, []) and problems({**good, 'obj': 'O9'}, old, sec, []) and problems({**good, 'reason': ''}, old, sec, [])
    assert problems(good, old, sec, ['Mai has 12 pens and buys 7 more pens. How many pens now?']) and problems({**good, 'fig': {'kind': 'bars'}}, old, sec, [])
    assert problems({**good, 'type': 'mcq', 'options': [{'t': 'a', 'ok': True}, {'t': 'b', 'ok': True}]}, old, sec, [])


if __name__ == '__main__':
    selftest(); sys.exit(main(sys.argv[1:]))
