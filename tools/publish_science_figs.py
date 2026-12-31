"""Put the Dec 2026 question pictures into Science units (ESL: tools/esl_pics.py).
Usage: python3 tools/publish_science_figs.py 7 3 [4 …]      (stage, then unit numbers)
Pictures are written in content/authoring/science_figs/s{stage}_u{NN}.py:
  FIGS = {question id: fig}   and/or   rule(q) -> fig | None   (q is the full question, answers included)
Each picture goes into every copy of the unit: web/content (Practice + public papers), server/private (sealed keys),
web/content/demo and content/src, so a rebuild from content/src keeps it. Pictures already in a question are kept;
pictures from this tool carry "src": "sf" and are replaced when the rule changes. Applying twice gives the same result.
python3 tools/publish_science_figs.py scenes      puts the pictures of science_figs/scenes.txt (question, place, drawings) in the place of the one-icon cards (EMPTY-PIC-01) and of a library picture (vfig) that does not fit, and of nothing else;
an entry there also comes before the rules above, so a rule cannot bring an icon back. A question of the lists without any picture gets one too; so do those of
maths_figs/*.json (exact diagrams)."""
import glob, importlib, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'content', 'authoring'))


def scenes():
    out = {}
    for l in open(os.path.join(ROOT, 'content/authoring/science_figs/scenes.txt'), encoding='utf8'):
        if l[0] == '#' or not l.strip(): continue
        l, _, t = l.partition('|'); qid, bg, *w = l.split(); of = [x for a in w for x in re.split('[>+]', a)]
        out[qid] = {'kind': 'scene', 'bg': bg, 'of': ['@' + x for x in of], **({'sign': '→'} if '>' in l else {'sign': '+'} if '+' in l else {}), **({'t': t.strip()} if t.strip() else {})}
    return out


SCENES = scenes()
EXACT = {k: f for p in sorted(glob.glob(os.path.join(ROOT, 'content/authoring/maths_figs/*.json'))) for k, f in json.load(open(p, encoding='utf8')).items()}   # diagrams drawn from the numbers in the question: practice79 = Practice of Maths 7-9 (and four letters of Maths 3), ut<k> = Unit Tests of course k


def one_icon(f): return isinstance(f, dict) and f.get('kind') == 'sciCards' and len(f.get('cards') or []) == 1


def scene(q, f):   # the words under the old icon become the spoken description of the picture
    t = SCENES[q['id']].get('t') or (f['cards'][0].get('t') if one_icon(f) else (f or {}).get('t')) or ''
    return dict(SCENES[q['id']], **({'t': t} if t else {}))


def pick(M, q):
    if q['id'] in SCENES: return scene(q, q.get('fig'))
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


def put_scenes():
    n, done = set(), []
    def walk(o):
        if isinstance(o, dict):
            old = o.get('fig') or {}
            if 'type' in o and o.get('id') in EXACT and (not old or old.get('src') == 'ex'): new = dict(EXACT[o['id']], src='ex')
            elif 'type' in o and o.get('id') in SCENES and (not old or one_icon(old) or (isinstance(old, dict) and old.get('kind') in ('scene', 'vfig'))): new = dict(scene(o, old), **({'src': old['src']} if old.get('src') else {}))
            else: new = None
            if new:
                n.add(o['id'])
                if new != old: o['fig'] = new; done.append(o['id'])
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    for p in sorted(glob.glob(os.path.join(ROOT, 'web/content/stage*-unit*.json')) + glob.glob(os.path.join(ROOT, 'web/content/demo/*.json')) + glob.glob(os.path.join(ROOT, 'content/src/*.json')) + glob.glob(os.path.join(ROOT, 'server/private/*.tests.json'))):
        a = open(p, encoding='utf8').read(); d = json.loads(a); done.clear(); walk(d)
        if done: open(p, 'w', encoding='utf8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':') if '":"' in a[:4000] else None) + ('\n' if a.endswith('\n') else ''))
    print(len(n), 'questions with a scene or a diagram; in the lists but not found:', sorted((set(SCENES) | set(EXACT)) - n)[:8])


if __name__ == '__main__':
    if sys.argv[1] == 'scenes': put_scenes(); sys.exit()
    st = int(sys.argv[1])
    for u in sys.argv[2:]: unit(st, int(u))
    subprocess.run(['python3', os.path.join(ROOT, 'tools/build_qfigs.py'), str(st)], stdout=subprocess.DEVNULL)
