"""Question Diversity Engine for Progress Check: compares every pair of papers in a set (20 papers = 190 pairs).
  python3 tools/pc_diversity.py mat8 [--md report.md]      (papers web/content/demo/papers/mat8-*.json, meta content/private/pc2/meta/)
Levels, per question and per part (a, b, c):
  exact       same text after case, spaces and punctuation are ignored
  numerical   same text once every number is replaced by N            (only the numbers changed)
  context     same text once numbers and names/places are replaced    (only names or the setting changed)
  structural  same meta structuralFingerprint
  semantic    content words overlap >= 0.6 (numbers and names normalised)
  solution    same family and solution steps overlap >= 0.6
  visual      the same picture file, or the same drawing with only labels or numbers changed
  cognitive   same family + thinking skill + question format (reported, allowed when the family is basic)
Pair overlap = questions of the smaller paper flagged at any level except cognitive, over its question count.
Fails (exit 1) on: any exact, numerical or context duplicate; a family used more than twice in the set; a pair over 15%;
meta missing for a paper. Prints a matrix and the list of questions to rewrite."""
import json, os, re, sys, glob, hashlib, itertools
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEMO, META, MEDIA = (os.path.join(ROOT, p) for p in ('web/content/demo/papers', 'content/private/pc2/meta', 'web/media/papers'))
STOP = set('a an the of to in on at for and or is are was be it its this that these those with by as from what which how why your you each one two use write work out show give find explain state describe suggest his her their they he she has have does do can will would should there than then into about only all any some more most less number numbers value values'.split())
NAME = re.compile(r"\b[A-Z][a-z]+(?:'s)?\b")

def norm(s): return re.sub(r'\s+', ' ', re.sub(r'[^\w\s/=+<>×÷−-]', ' ', s.lower())).strip()
def nonum(s): return re.sub(r'\d+(?:[.,]\d+)?', 'N', s)
def noname(raw):   # capitalised words not at a sentence start stand for names, places and brands
    return re.sub(r'(?<![.!?]\s)(?<!^)\b[A-Z][a-z]+(?:\'s)?\b', 'X', raw)
def words(s): return {w for w in re.findall(r'[a-z]{3,}', s.lower()) if w not in STOP}
def jac(a, b): return len(a & b) / max(1, len(a | b))

def svgsig(pid, img):
    """a picture's drawing without its text and numbers: two pictures with the same signature differ only in labels"""
    f = os.path.join(MEDIA, pid, img)
    if not os.path.exists(f): return None, None
    raw = open(f, 'rb').read(); s = raw.decode('utf8', 'ignore')
    s = re.sub(r'<text[^>]*>.*?</text>', '', s, flags=re.S); s = re.sub(r'-?\d+(\.\d+)?', 'N', s)
    return hashlib.md5(raw).hexdigest(), hashlib.md5(re.sub(r'\s+', '', s).encode()).hexdigest()

def load(prefix):
    papers = {}
    for f in sorted(glob.glob(os.path.join(DEMO, prefix + '-*.json'))):
        P = json.load(open(f)); pid = P['id']; mf = os.path.join(META, pid + '.json')
        try: M = json.load(open(mf)) if os.path.exists(mf) else None
        except ValueError: M = None   # a broken meta file counts as missing
        mq = {q['qn']: q for q in (M or {}).get('questions', [])}
        Q = {}
        for it in P['items']:
            q = Q.setdefault(it['qn'], {'qn': it['qn'], 'raw': '', 'parts': [], 'imgs': set(), 'meta': mq.get(it['qn'], {})})
            if it.get('lead'): q['raw'] += it['lead'] + ' '
            q['raw'] += it['prompt'] + ' '; q['parts'].append((it['part'], it['prompt']))
            if it.get('img'): q['imgs'].add(it['img'])
        for q in Q.values():
            q['n'] = norm(q['raw']); q['num'] = nonum(q['n']); q['ctx'] = nonum(norm(noname(q['raw']))); q['w'] = words(nonum(norm(noname(q['raw']))))
            q['pics'] = [svgsig(pid, i) for i in q['imgs']]
        papers[pid] = {'meta': M is not None, 'Q': list(Q.values())}
    return papers

def compare(a, b, pa, pb):
    """the levels at which question a (paper pa) duplicates question b (paper pb)"""
    hit = []; ma, mb = a['meta'], b['meta']
    if a['n'] == b['n']: hit.append('exact')
    elif a['num'] == b['num']: hit.append('numerical')
    elif a['ctx'] == b['ctx'] or (jac(a['w'], b['w']) >= 0.8 and a['num'] != b['num']): hit.append('context')
    if ma.get('structuralFingerprint') and ma.get('structuralFingerprint') == mb.get('structuralFingerprint'): hit.append('structural')
    if 'exact' not in hit and jac(a['w'], b['w']) >= 0.6: hit.append('semantic')
    if ma.get('family') and ma.get('family') == mb.get('family') and jac(words(ma.get('solutionStrategy', '')), words(mb.get('solutionStrategy', ''))) >= 0.6: hit.append('solution')
    pics_a = {p for p in a['pics'] if p[0]}; pics_b = {p for p in b['pics'] if p[0]}
    if any(x[0] == y[0] or x[1] == y[1] for x in pics_a for y in pics_b): hit.append('visual')
    if ma.get('family') and all(ma.get(k) == mb.get(k) for k in ('family', 'thinkingSkill', 'questionFormat')): hit.append('cognitive')
    return hit

def part_dupes(a, b):
    """parts a, b, c: the same words or only the numbers changed, in a question about the same thing (a generic
    "Write the word equation for this reaction." about two different reactions is not a repeat). A basic item that must
    come back (meta "repeatOk": reason) is listed in the report, not failed."""
    out = []
    if jac(a['w'], b['w']) < 0.35: return out
    for (pa, ta), (pb, tb) in itertools.product(a['parts'], b['parts']):
        na, nb = norm(ta), norm(tb)
        if len(na) < 25: continue   # "Explain your answer." is not a duplicate
        if na == nb: out.append((pa, pb, 'exact'))
        elif nonum(na) == nonum(nb): out.append((pa, pb, 'numerical'))
    return out

def main(prefix, md=None):
    P = load(prefix); ids = list(P); fails = []; lines = []
    if len(ids) < 2: sys.exit(f'fewer than 2 papers match {prefix}-*')
    for pid in ids:
        if not P[pid]['meta']: fails.append(f'{pid}: no meta file (structural, solution and cognitive levels cannot be checked)')
    # family use across the set
    fam = {}
    for pid in ids:
        for q in P[pid]['Q']:
            f = q['meta'].get('family')
            if f and not q['meta'].get('repeatOk'): fam.setdefault(f, set()).add(pid)   # a use marked repeatOk (new angle, reason given) is reported, not counted
    over = {f: sorted(s) for f, s in fam.items() if len(s) > 2}
    for f, s in over.items(): fails.append(f'family {f} used in {len(s)} papers: {", ".join(s)}')
    allowed = []
    pairs, rewrite, levels = {}, [], {k: 0 for k in ('exact', 'numerical', 'context', 'structural', 'semantic', 'solution', 'visual', 'cognitive')}
    for x, y in itertools.combinations(ids, 2):
        flagged_x = set(); flagged_y = set()
        for a in P[x]['Q']:
            for b in P[y]['Q']:
                h = compare(a, b, x, y)
                for k in h: levels[k] += 1
                hard = [k for k in h if k != 'cognitive']
                if hard: flagged_x.add(a['qn']); flagged_y.add(b['qn'])
                if any(k in h for k in ('exact', 'numerical', 'context')): rewrite.append(f'{y} Q{b["qn"]} repeats {x} Q{a["qn"]} ({", ".join(h)})')
                ok = a['meta'].get('repeatOk') or b['meta'].get('repeatOk')
                for pa, pb, k in part_dupes(a, b):
                    levels[k] += 1
                    if ok: allowed.append(f'{y} Q{b["qn"]}{pb} = {x} Q{a["qn"]}{pa}: {ok}')
                    else: rewrite.append(f'{y} Q{b["qn"]}{pb} repeats {x} Q{a["qn"]}{pa} ({k}, part)')
        small = min(len(P[x]['Q']), len(P[y]['Q']))
        pct = 100 * min(len(flagged_x), len(flagged_y)) / small
        pairs[(x, y)] = pct
        if pct > 15: fails.append(f'{x} / {y}: {pct:.0f}% of questions overlap (> 15%): {sorted(flagged_x)} / {sorted(flagged_y)}')
    fails += rewrite
    n = len(pairs); vals = list(pairs.values())
    lines.append(f'# Diversity report {prefix}: {len(ids)} papers, {n} pairs compared')
    lines.append(f'Overlap per pair: mean {sum(vals)/n:.1f}%, max {max(vals):.1f}%, pairs over 15%: {sum(v > 15 for v in vals)}')
    lines.append('Hits by level (question pairs): ' + ', '.join(f'{k} {v}' for k, v in levels.items()))
    lines.append(f'Families: {len(fam)} used, most used {max((len(s) for s in fam.values()), default=0)} times\n')
    short = [i.split('-', 1)[1] for i in ids]
    lines.append('| | ' + ' | '.join(short) + ' |'); lines.append('|---' * (len(ids) + 1) + '|')
    for i, x in enumerate(ids):
        lines.append(f'| {short[i]} | ' + ' | '.join('' if x == y else f'{pairs.get((x, y), pairs.get((y, x))):.0f}' for y in ids) + ' |')
    if allowed: lines.append('\n## Basic items repeated on purpose (meta repeatOk)\n' + '\n'.join(f'- {x}' for x in allowed))
    lines.append('\n## To rewrite or explain\n' + ('\n'.join(f'- {f}' for f in fails) if fails else 'Nothing.'))
    out = '\n'.join(lines); print(out)
    if md: open(md, 'w').write(out + '\n')
    return 1 if fails else 0

if __name__ == '__main__':
    a = sys.argv[1:]; md = None
    if '--md' in a: i = a.index('--md'); md = a[i + 1]; del a[i:i + 2]
    if len(a) != 1: sys.exit(__doc__)
    sys.exit(main(a[0], md))
