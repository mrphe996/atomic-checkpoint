"""Science 7–9: lesson, Practice and Unit Test pictures from the drawings in the lesson videos (user, 12 Dec 2026:
"thay hình ảnh và nội dung học ở ngoài, cả practice và unit test, cho khớp với hình ảnh mới trong video và thư viện").
Usage: python3 tools/video_figs.py 7 6 [7 …]   (stage, then unit numbers)   ·   --dry: print the picks, write nothing

Each drawing is shown as it stands when its scene ends (parts hidden at the start and never shown are cut out). A question
gets a drawing from its own lesson (else its unit) only when the words match well. Any label that is, or holds, one of
the question's answers or options is cut out of that copy, so no picture gives an answer away. Files go to
web/library/vfig/sc{stage}/<hash>.svg; the question carries {"kind": "vfig", "f": "sc7/<hash>"}.
Replaced: icon cards (sciCards) and picture-less questions; every other picture (graphs, circuits, tables, particle boxes
with letters…) is kept, because those carry the question's data. Lesson reading: an idea, hook, example or mistake block
without a picture gets the best drawing of its lesson; blocks that already have a picture keep it."""
import copy, hashlib, importlib, json, math, os, re, sys
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'content', 'authoring')); sys.path.insert(0, os.path.join(ROOT, 'tools'))
import publish_science_figs as P
NS = 'http://www.w3.org/2000/svg'; ET.register_namespace('', NS)
STOP = set('''that this with from have they their there what which when where will would could should about into than then them these those
 your were been being does each more most other some such only also very much many just like used uses using make makes made show shows
 shown below above look picture diagram complete sentence sentences answer answers question correct choose write explain describe give
 name state true false best following word words table drawn same different because while after before during'''.split())
CAP = 7   # questions per drawing per lesson
LIMIT_TEST_MINE = 0.3
LIMIT_TEST = 0.6   # Unit Tests: only close matches, so a test picture never hints more than the lesson did
LIMIT_MINE = 0.25   # a drawing made for the question's own lesson needs only a shared idea or two
LIMIT = 0.35   # the least share of a question's key words a drawing must carry (tf-idf weighted); tuned on S7–S9 samples


def stem(w):
    for e in ('ies', 'es', 's', 'ing', 'ed'):
        if len(w) > len(e) + 3 and w.endswith(e): return w[:-len(e)] + ('y' if e == 'ies' else '')
    return w


def terms(s):
    return {stem(w) for w in re.findall(r"[a-z]{4,}", s.lower()) if w not in STOP}


def strings(o, skip=()):
    if isinstance(o, str): yield o
    elif isinstance(o, (int, float)) and not isinstance(o, bool): yield str(o)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in skip: yield from strings(v, skip)
    elif isinstance(o, list):
        for v in o: yield from strings(v, skip)


STEM = {'prompt', 'text', 'hint', 'reason', 'fb', 'id', 'type', 'diff', 'obj', 'skill', 'kind', 'src', 'fig', 'note', 'unit', 'marks', 'tags', 'img'}
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>|[*_]', '', str(s))).strip().lower()


# ---------------------------------------------------------------- the drawings of one unit's videos
def kebab(k): return re.sub(r'[A-Z]', lambda m: '-' + m.group(0).lower(), k)


def drawings(st, u):
    """→ [{sec, svg, state, say, labels}] one per drawing shown, in lesson order"""
    try: m = importlib.import_module(f'maths_video.sc{st}_u{u:02d}')
    except ModuleNotFoundError: return []
    out = []
    for sec, scenes in m.VIDEOS.items():
        for sc in scenes:
            live = {}
            def close(i):
                r = live.pop(i, None)
                if r: out.append(r)
            for stp in sc.get('steps', []):
                if not isinstance(stp, dict): continue
                for a in stp.get('do', []):
                    k = a.get('a')
                    if k == 'art': close(a['id']); live[a['id']] = {'sec': sec, 'svg': a['svg'], 'state': {}, 'say': [], 'hide0': set(), 'new': True}
                    elif k == 'pa' and a.get('art') in live and not (a.get('rep') or a.get('till') or a.get('ist')) and a.get('fill', 'both') in ('both', 'forwards'):
                        last = a['kf'][-1] if a.get('dir') != 'alternate' else a['kf'][0]
                        for pp in (a['p'] if isinstance(a['p'], list) else [a['p']]):   # Stages 3–6 animate several parts at once
                            live[a['art']]['state'].setdefault(pp, {}).update(last)
                            if live[a['art']]['new'] and a.get('nopoint') and not a.get('at') and str(last.get('opacity')) == '0': live[a['art']]['hide0'].add(pp)
                    elif k == 'draw' and a.get('art') in live:
                        for pp in (a['p'] if isinstance(a['p'], list) else [a['p']]): live[a['art']]['state'].setdefault(pp, {})['opacity'] = 1   # a line drawn on stays
                    elif k == 'fadeout': close(a.get('id'))
                for r in live.values(): r['say'].append(stp.get('say', '')); r['new'] = False
            for i in list(live): close(i)
    seen = {r['svg'] for r in out}
    try: lib = importlib.import_module(f'maths_video.lib_sc{st}')
    except ModuleNotFoundError: lib = None   # Stages 3–6 have no stage library: video drawings only
    if lib is None:
        for r in out:
            r['labels'] = ' '.join(t.text or '' for t in ET.fromstring(r['svg']).iter(f'{{{NS}}}text')); r['say'] = ' '.join(x for x in r['say'] if x)
        return out
    own = {nm: [x.split(':')[1] for x in secs if x.startswith(f'{st}:')] for nm, secs in lib.QFIG.items()}
    names = list(lib.LIBRARY) + [nm for nm, ss in own.items() if ss and nm not in lib.LIBRARY]
    for nm in names:   # the stage library's drawings that no video of this unit shows: any lesson, weighed lower, unless drawn for one
        fn = getattr(lib, nm, None) or lib.LIBRARY.get(nm)
        try: s = fn()
        except Exception: continue
        sec = next((x for x in own.get(nm, []) if x.split('.')[0] == str(u)), None)
        if s not in seen: seen.add(s); out.append({'sec': sec, 'svg': s, 'state': {}, 'say': [nm.replace('_', ' '), fn.__doc__ or ''], 'lib': nm})
    for r in out:
        r['labels'] = ' '.join(t.text or '' for t in ET.fromstring(r['svg']).iter(f'{{{NS}}}text'))
        r['say'] = ' '.join(x for x in r['say'] if x)
    return out


def still(r, cut, first=False, given=None):
    """the drawing as its scene leaves it (first: as it first appears, before anything is revealed), with every label in
    `cut` (normalised strings) taken out → svg text or None"""
    root = ET.fromstring(r['svg'])
    SHAPES = {f'{{{NS}}}{t}' for t in ('path', 'rect', 'circle', 'ellipse', 'polygon', 'line', 'polyline')}
    n0 = sum(e.tag in SHAPES for e in root.iter())
    if first: r = dict(r, state={p: {'opacity': 0} for p in r.get('hide0', ())})
    parent = {c: p for p in root.iter() for c in p}
    for el in list(root.iter()):
        p = el.get('data-p')
        if p and p in r['state']:
            s = r['state'][p]
            if str(s.get('opacity', 1)) in ('0', '0.0'):
                if el in parent: parent[el].remove(el)
                continue
            css = ';'.join(f'{kebab(k)}:{v}' for k, v in s.items() if k != 'offset' and str(v) not in ('none', ''))
            if css: el.set('style', f"{css};transform-box:fill-box;transform-origin:{el.get('data-o') or 'center'}")
        if p: del el.attrib['data-p']
        el.attrib.pop('data-o', None)
    parent = {c: p for p in root.iter() for c in p}
    cw = {w for c in cut for w in re.findall(r'[a-z]{3,}', c) if w not in STOP}   # any answer or option word in a label also cuts it
    if cw & {'positive', 'negative', 'charge', 'charged', 'gain', 'gains', 'lose', 'loses', 'lost', 'gained'}: cw |= {'⁺', '⁻', '+', '−'}   # Na⁺ / Cl⁻ give a charge away
    cw6 = {w[:6] for w in cw if len(w) >= 5}   # 'evaporating' cuts for 'evaporation'
    texts = list(root.iter(f'{{{NS}}}text')); gone = 0
    if re.search(r'celsius|newton|joule|watt|pascal|metre|kilogram|ampere|volt|ohm|hertz|decibel', ' '.join(cut)) and \
       any(re.search(r'\([^)]*\)|°|\b(N|J|W|Pa|kg|A|V|Hz|dB)\b', ''.join(t.itertext())) for t in root.iter(f'{{{NS}}}text')): return None   # units on an axis give a unit answer away
    num = lambda s: {float(n) for n in re.findall(r'\d+(?:\.\d+)?', s)}
    shown = set().union(*[num(''.join(t.itertext())) for t in texts]) if texts else set()
    if {n for c in cut for n in num(c)} & shown: return None   # a scale or value that could be read off as the answer
    if given and shown - given - {0.0}: return None   # a calculation: other numbers in the picture would only confuse
    for t in texts:
        s = norm(''.join(t.itertext()))
        if s and (any(len(c) >= 2 and (c == s or (len(c) >= 3 and (c in s or (len(s) >= 3 and s in c)))) for c in cut)
                  or any(w in cw or (len(w) >= 5 and w[:6] in cw6) or any(a.startswith(w) for a in cw) for w in re.findall(r'[a-z]{3,}', s))
                  or any(ch in cw for ch in '⁺⁻+−' if ch in s)):
            parent[t].remove(t); gone += 1
    if gone * 2 > len(texts): return None   # the labels were the point of the drawing: without them it says nothing
    if sum(e.tag in SHAPES for e in root.iter()) * 10 < n0 * 4: return None   # most of the drawing comes later in the video: too bare to show
    root.set('role', 'img'); root.set('aria-label', 'Picture from the lesson video')
    return ET.tostring(root, encoding='unicode')


# ---------------------------------------------------------------- picking
class Pick:
    def __init__(self, st, u):
        self.st, self.D = st, drawings(st, u)
        docs = [terms(r['labels'] + ' ' + r['say']) for r in self.D]
        df = {}
        for d in docs:
            for w in d: df[w] = df.get(w, 0) + 1
        n = max(1, len(docs)); self.idf = lambda w: math.log(1 + n / (1 + df.get(w, 0))) + 0.3
        self.lab = [terms(r['labels']) for r in self.D]; self.doc = docs; self.files = {}

    def best(self, words, sec):
        """→ (score, index) of the drawing that carries most of these words (own lesson first)"""
        r = self.ranked(words, sec)
        return r[0] if r else (0, None)

    def ranked(self, words, sec):
        """→ [(score, index)] of the drawings that share ideas with these words, best first"""
        tot = sum(self.idf(w) for w in words) or 1; out = []
        for i, r in enumerate(self.D):
            hit = words & self.doc[i]
            mine = sec is not None and r['sec'] == sec   # shown in, or drawn for, this very lesson
            if not hit or (not mine and (len(hit) < 2 or not hit & self.lab[i])): continue   # else at least one shared idea must be a named part of the drawing
            sc = sum(self.idf(w) * (1.25 if w in self.lab[i] else 1) for w in hit) / tot * (1 if sec is None or r['sec'] == sec else 0.8 if r['sec'] else 0.75)
            out.append((sc, i))
        return sorted(out, reverse=True)

    def fig(self, i, cut, first=False, given=None):
        s = still(self.D[i], cut, first, given)
        if not s: return None
        h = hashlib.sha1(s.encode()).hexdigest()[:12]; self.files[h] = s
        return {'kind': 'vfig', 'f': f'sc{self.st}/{h}'}

    def write(self):
        d = os.path.join(ROOT, 'web/library/vfig', f'sc{self.st}'); os.makedirs(d, exist_ok=True)
        FIX = json.load(open(os.path.join(ROOT, 'content/authoring/vfig_fixes.json')))   # what a still needs after it is taken from the film: an edge that shows everything, a scene that fits the words
        for h, s in self.files.items():
            for a, b in FIX.get(f'sc{self.st}/{h}', []): assert a in s, (h, a); s = s.replace(a, b)
            with open(os.path.join(d, h + '.svg'), 'w') as f: f.write(s)


def qwords(q):
    return terms(' '.join(strings({k: v for k, v in q.items() if k not in ('hint', 'reason', 'fig')}, skip={'fb', 'id', 'type', 'diff', 'obj', 'skill', 'src', 'kind'})))


def answers(q):
    return {norm(s) for s in strings(q, skip=STEM) if norm(s)}


REFER = re.compile(r'\b(diagram|picture|graph|table|chart|drawing|shown|label|letters?|look at|data|results?|use the)\b', re.I)
LETTER = re.compile(r'\b[a-z]{3,} [A-Z]\b(?![.\'’]\w)|\b[A-Z] (and|or|to) [A-Z]\b')   # 'substance R', 'beaker B', 'X and Y': the question needs its own picture or data
def unit(st, u, dry=False):
    name = f'stage{st}-unit{u:02d}'; K = Pick(st, u)
    if not K.D: print(name, ': no video drawings'); return
    old = importlib.import_module(f'science_figs.s{st}_u{u:02d}')
    secof = {}
    web = json.load(open(os.path.join(ROOT, 'web/content', name + '.json')))
    for s in web['sections']:
        for k in ('req', 'prac', 'adv', 'more'):
            for q in s.get(k, []):
                if isinstance(q, dict): secof[q['id']] = s['id']
    objsec = {}
    for s in web['sections']:
        for o in s.get('objs') or []: objsec.setdefault(o, []).append(s['id'])
    objsec = {o: v[0] for o, v in objsec.items() if len(v) == 1}   # a test question's lesson, from its learning objective
    stats = {'new': 0, 'swap': 0}; seen = {}
    tests = {q['id'] for pp in json.load(open(os.path.join(ROOT, 'server/private', name + '.tests.json')))['papers'].values() for q in pp}

    memo, uses = {}, {}   # one decision per question (it is asked for every copy of the unit); one drawing serves at most CAP questions of a lesson

    class M:   # the unit's own picture rules, with the video drawings first where they fit
        FIGS = {}
        @staticmethod
        def rule(q):
            f0 = P.pick(old, q)
            cur = f0 if f0 is not None else q.get('fig')
            if cur and (not isinstance(cur, dict) or cur.get('kind') not in ('sciCards', 'vfig')): return f0
            if q.get('type') in ('order', 'sort') or REFER.search(q.get('prompt', '')) or LETTER.search(q.get('prompt', '')): return f0   # a drawing could show the order
            if q['id'] in memo: return memo[q['id']] or f0
            sec = secof.get(q['id']) or objsec.get(q.get('obj')); g = None
            for sc, i in K.ranked(qwords(q), sec):   # the best drawing that fits, is not used up and gives nothing away
                mine = K.D[i]['sec'] == sec
                if sc < ((LIMIT_TEST_MINE if mine else LIMIT_TEST) if q['id'] in tests else LIMIT_MINE if mine else LIMIT) or uses.get((i, sec), 0) >= CAP: continue
                g = K.fig(i, answers(q), first=q['id'] in tests, given={float(n) for n in re.findall(r'\d+(?:\.\d+)?', q.get('prompt', '') + ' ' + str(q.get('text', '')))})   # a Unit Test shows the drawing before the lesson reveals anything
                if g: uses[(i, sec)] = uses.get((i, sec), 0) + 1; stats['swap' if cur else 'new'] += 1; break
            memo[q['id']] = g
            return g or f0
    if dry:
        for s in web['sections']:
            for q in [q for k in ('req', 'prac') for q in s.get(k, []) if isinstance(q, dict)][:6]:
                f = M.rule(copy.deepcopy(q)); print(f"{q['id']:12} {(f or {}).get('kind', '-'):8} {q['prompt'][:70]}")
        print(stats); return
    P.unit(st, u, M)
    read(name, K)
    K.write(); print(f"{name}: {stats['new']} questions got a video picture, {stats['swap']} icon cards replaced, {len(K.files)} picture files")


def read(name, K):
    for path in (f'web/content/{name}.json', f'content/src/{name}.json'):
        p = os.path.join(ROOT, path)
        if not os.path.exists(p): continue
        d = json.load(open(p))
        for s in d['sections']:
            for b in s.get('read') or []:
                if b.get('k') not in ('idea', 'hook', 'example', 'mistake') or (b.get('fig') and b['fig'].get('kind') != 'vfig') or b.get('table') or b.get('qq'): continue
                sc, i = K.best(terms(' '.join(strings({k: b.get(k) for k in ('t', 'p', 'p2')}))), s['id'])
                if i is not None and sc >= LIMIT and K.D[i]['sec'] == s['id']:
                    g = K.fig(i, set())
                    if g: b['fig'] = g
                    elif b.get('fig'): del b['fig']
                elif b.get('fig'): del b['fig']
        json.dump(d, open(p, 'w'), ensure_ascii=False, separators=(',', ':'))


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x != '--dry']; st = int(a[0])
    for u in a[1:]: unit(st, int(u), '--dry' in sys.argv)
