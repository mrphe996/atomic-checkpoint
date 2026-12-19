#!/usr/bin/env python3
"""Content Inventory for the course alignment (Maths and Science Stages 7-9).
Indexes every Practice question, every End of Unit Test question (assessment only) and every Check Progress
question (assessment only), then writes a work table per lesson: how many questions sit at each level
(Easy / Medium / Hard / Challenge) by a first-pass rule, number-only duplicates, and what is missing
against the 10 / 15 / 10 / 3 target. The level rule is a first pass only: an author or reviewer confirms it.
Usage: python3 tools/align_inventory.py [course ...]   (default: all six)
Writes content/private/align/inventory.json and content/private/align/worktable.md"""
import glob, json, os, re, sys, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COURSES = {'stage7': 'Science 7', 'stage8': 'Science 8', 'stage9': 'Science 9', 'stage17': 'Maths 7', 'stage18': 'Maths 8', 'stage19': 'Maths 9'}
CP = {'stage7': 'sci7', 'stage8': 'sci8', 'stage9': 'sci9', 'stage17': 'mat7', 'stage18': 'mat8', 'stage19': 'mat9'}
TARGET = {'E': 10, 'M': 15, 'H': 10, 'C': 3}
POOLS = ('req', 'prac', 'adv', 'more', 'ext')
OPEN = {'explain', 'steps', 'para', 'evaluate'}
OUT = os.path.join(ROOT, 'content', 'private', 'align')


def text(q):
    return re.sub(r'\s+', ' ', str(q.get('prompt') or q.get('q') or '')).strip()


def shape(q):
    """number-only fingerprint: same words, numbers blanked"""
    return re.sub(r'\d+(?:[.,]\d+)?', '#', re.sub(r'\s*\b(fully|completely)\b', '', text(q).lower()))   # 'Factorise fully 4x + 20' = 'Factorise 5x + 10'


def first_level(q, pool):
    """first-pass level; q['lvl'] (set by an author) always wins"""
    if q.get('lvl') in TARGET: return q['lvl'], 'set'
    d, t, n = q.get('diff'), q.get('type'), len(text(q))
    if pool in ('adv', 'ext') and (d == 'VH' or t in OPEN): return 'C', 'rule'
    if d in ('H', 'VH') or t in OPEN or pool in ('adv', 'ext'): return 'H', 'rule'
    if t in ('mcq', 'num', 'expr', 'short', 'match', 'order', 'multi', 'tf') and n < 110: return 'E', 'rule'
    return 'M', 'rule'


def cp_index(prefix):
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'web', 'content', 'demo', 'papers', prefix + '-*.json'))):
        P = json.load(open(f))
        for it in P.get('items', []):
            out.append({'id': it.get('id'), 'paper': P.get('id'), 'obj': it.get('obj') or it.get('objective'), 'shape': shape(it)})
    return out


def main(courses):
    os.makedirs(OUT, exist_ok=True)
    inv, rows = {}, []
    for c in courses:
        cp = cp_index(CP[c]); cp_shapes = {x['shape'] for x in cp}
        units = []
        for f in sorted(glob.glob(os.path.join(ROOT, 'web', 'content', f'{c}-unit*.json'))):
            U = json.load(open(f))
            tests = [q for v in U.get('tests', {}).values() if isinstance(v, list) for q in v]
            t_shapes = {shape(q) for q in tests}
            lessons = []
            for s in U['sections']:
                qs = [(p, q) for p in POOLS for q in (s.get(p) or [])]
                cnt, items, seen = collections.Counter(), [], collections.Counter(shape(q) for _, q in qs)
                for p, q in qs:
                    lv, how = first_level(q, p)
                    cnt[lv] += 1
                    sh = shape(q)
                    items.append({'id': q.get('id'), 'pool': p, 'type': q.get('type'), 'diff': q.get('diff'), 'lvl': lv, 'how': how,
                                  'obj': q.get('obj'), 'dupInLesson': seen[sh] > 1, 'likeTest': sh in t_shapes, 'likeCP': sh in cp_shapes})
                dup = sum(1 for x in items if x['dupInLesson']) // 2 + sum(1 for x in items if x['likeTest'] or x['likeCP'])
                need = {k: max(0, TARGET[k] - cnt[k]) for k in TARGET}
                spare = {k: max(0, cnt[k] - TARGET[k]) for k in TARGET}
                lessons.append({'id': s['id'], 'title': s['title'], 'count': len(items), 'levels': dict(cnt), 'need': need, 'spare': spare,
                                'duplicates': dup, 'objs': s.get('objs'), 'items': items})
                rows.append((COURSES[c], os.path.basename(f)[:-5], s['id'], s['title'], len(items), cnt, need, spare, dup))
            units.append({'file': os.path.basename(f), 'title': (U.get('unit') or {}).get('title') if isinstance(U.get('unit'), dict) else U.get('unit'),
                          'tests': len(tests), 'lessons': lessons})
        inv[c] = {'name': COURSES[c], 'units': units, 'cpQuestions': len(cp)}
    path = os.path.join(OUT, 'inventory.json')
    if set(courses) != set(COURSES) and os.path.exists(path):   # a partial run keeps the other courses' rows
        old = json.load(open(path)); old.update(inv); inv = {c: old[c] for c in COURSES if c in old}
        rows = [(v['name'], u['file'][:-5], l['id'], l['title'], l['count'], collections.Counter(l['levels']), l['need'], l['spare'], l['duplicates'])
                for v in inv.values() for u in v['units'] for l in u['lessons']]
    json.dump(inv, open(path, 'w'), indent=1, ensure_ascii=False)
    L = ['| Course | Unit | Lesson | Now | E/M/H/C (first pass) | Missing E/M/H/C | Spare | Number-only repeats |', '|---|---|---|---:|---|---|---:|---:|']
    for co, u, sid, t, n, cnt, need, spare, dup in rows:
        L.append(f"| {co} | {u} | {sid} {t} | {n} | {'/'.join(str(cnt[k]) for k in 'EMHC')} | {'/'.join(str(need[k]) for k in 'EMHC')} | {sum(spare.values())} | {dup} |")
    tot = collections.Counter()
    for co, *_ , need, spare, dup in rows: tot[co, 'need'] += sum(need.values()); tot[co, 'spare'] += sum(spare.values())
    L.append('')
    for co in dict.fromkeys(r[0] for r in rows): L.append(f"- {co}: missing {tot[co, 'need']}, spare {tot[co, 'spare']}")
    open(os.path.join(OUT, 'worktable.md'), 'w').write('\n'.join(L) + '\n')
    return rows


if __name__ == '__main__':
    rows = main(sys.argv[1:] or list(COURSES))
    if sys.argv[1:]: assert len(rows) == 330 or not os.path.exists(os.path.join(OUT, 'inventory.json')), len(rows)   # partial runs keep all rows
    # self-check: the level rule is total and every lesson row adds up
    assert all(sum(r[5].values()) == r[4] for r in rows)
    assert first_level({'diff': 'M', 'type': 'num', 'prompt': 'Find 3 + 4.'}, 'req')[0] == 'E'
    assert first_level({'diff': 'VH', 'type': 'explain', 'prompt': 'x'}, 'adv')[0] == 'C'
    assert shape({'prompt': 'Factorise fully 4x + 20.'}) == shape({'prompt': 'Factorise 5x + 10.'})   # QA-CD-009A5876
    assert first_level({'lvl': 'M', 'diff': 'VH'}, 'adv')[0] == 'M'
    print(len(rows), 'lessons ->', os.path.join(OUT, 'worktable.md'))
