"""Put the Dec 2026 question pictures into Science (and ESL) units.
Usage: python3 tools/publish_science_figs.py 7 3 [4 …]      (stage, then unit numbers; ESL: stage 27 …)
Pictures are written in content/authoring/science_figs/s{stage}_u{NN}.py:
  FIGS = {question id: fig}   and/or   rule(q) -> fig | None   (q is the full question, answers included)
Each picture goes into every copy of the unit: web/content (Practice + public papers), server/private (sealed keys),
web/content/demo and content/src, so a rebuild from content/src keeps it. Pictures already in a question are kept;
pictures from this tool carry "src": "sf" and are replaced when the rule changes. Applying twice gives the same result."""
import importlib, json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'content', 'authoring'))


def pick(M, q):
    f = M.FIGS.get(q['id']) if hasattr(M, 'FIGS') else None
    if f is None and hasattr(M, 'rule'): f = M.rule(q)
    return f


def put(M, qs, n):
    for q in qs:
        if not isinstance(q, dict) or 'id' not in q: continue
        old = q.get('fig')
        if old and not (isinstance(old, dict) and old.get('src') == 'sf'): continue
        if q.get('data') or q['type'] in ('graph', 'label', 'table', 'sim'): continue
        f = pick(M, q)
        if f: q['fig'] = dict(f, src='sf'); n[0] += 1
        elif old: del q['fig']
    return qs


def unit(st, u, M=None):
    name = f'stage{st}-unit{u:02d}'; M = M or importlib.import_module(f'science_figs.s{st}_u{u:02d}')
    keyed = json.load(open(os.path.join(ROOT, 'server/private', f'{name}.tests.json')))
    full = {q['id']: q for p in keyed['papers'].values() for q in p}   # rules see answers; only the fig goes public
    n = [0, 0]
    for path in (f'web/content/{name}.json', f'content/src/{name}.json'):
        p = os.path.join(ROOT, path)
        if not os.path.exists(p): continue
        d = json.load(open(p)); c = [0]
        for s in d['sections']:
            for k in ('req', 'prac', 'adv', 'more'): put(M, s.get(k, []), c)
        for f, paper in d.get('tests', {}).items():
            if isinstance(paper, list):
                for q in paper:
                    if q['id'] in full and not (q.get('fig') and not (isinstance(q['fig'], dict) and q['fig'].get('src') == 'sf')):
                        g = pick(M, full[q['id']]); q.pop('fig', None)
                        if g: q['fig'] = dict(g, src='sf')
        json.dump(d, open(p, 'w'), ensure_ascii=False, separators=(',', ':'))
        if path.startswith('web'): n[0] = c[0]
    t = [0]
    for paper in keyed['papers'].values(): put(M, paper, t)
    json.dump(keyed, open(os.path.join(ROOT, 'server/private', f'{name}.tests.json'), 'w'), ensure_ascii=False)
    demo = os.path.join(ROOT, 'web/content/demo', f'{name}.tests.json')
    if os.path.exists(demo): json.dump({'unit': name, 'papers': keyed['papers']}, open(demo, 'w'), ensure_ascii=False)
    print(f'{name}: {n[0]} Practice pictures, {t[0]} Unit Test pictures from this tool')


if __name__ == '__main__':
    st = int(sys.argv[1])
    for u in sys.argv[2:]: unit(st, int(u))
    subprocess.run(['python3', os.path.join(ROOT, 'tools/build_qfigs.py'), str(st)], stdout=subprocess.DEVNULL)
