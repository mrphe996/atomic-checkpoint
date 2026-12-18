#!/usr/bin/env python3
"""Progress Check diversity audit (Question Diversity Engine, first version).

Reads the keyed papers in web/content/demo/papers/*.json (git-ignored) and, for Maths, the generator's own template lists
(content/private/papers/gen/s<stage>.py), then measures how alike the 20 papers of each subject and stage are.

Exact measures:   exact duplicates, number-only swaps, number-or-name swaps, Maths question family (= generator template),
                  same picture kind, pairwise template overlap (190 pairs per set of 20).
Estimated:        Science question family (questions grouped when their wording overlaps strongly once numbers and names
                  are taken out), thinking level (from the question's verbs and answer type).

Usage: python3 tools/pc_audit.py [--out DIR] [mat8 sci8 ...]   (default: every subject and stage found)
Writes DIR/audit.json, DIR/audit.md and DIR/<subject><stage>-pairs.csv (default DIR: content/private/audit).
"""
import json, glob, os, re, sys, itertools, importlib, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPERS = os.environ.get('PC_PAPERS') or os.path.join(ROOT, 'web/content/demo/papers')
GEN = os.path.join(ROOT, 'content/private/papers/gen')
STOP = set('a an the of to is are was were be been in on at and or for this that these those with it its by as from their his her they them he she '
           'you your we our there here which what who whom whose how many much does do did has have had will would can could should may might '
           'one two three four five six seven eight nine ten each every some any all no not than then so if into out up down over under after before'.split())

def names_list():
    sys.path.insert(0, GEN)
    try: return [n.lower() for n in importlib.import_module('mg').NAMES]
    except Exception: return []
NAMES = set(names_list()) | set('ana an bao binh chi dung ha hai hoa hung lan linh long mai minh nam ngoc quan sara tam vy yen leo ali mia zara tom sam ben amir'.split())

def text_of(it):
    return ' '.join(str(it.get(k) or '') for k in ('lead', 'prompt', 'text'))
def norm(s, numbers=False, people=False):
    s = s.lower().replace('−', '-')
    s = re.sub(r'\$|£|€', ' ', s)
    if numbers: s = re.sub(r'-?\d+(?:[.,]\d+)?', '#', s)
    toks = re.findall(r"[a-zà-ỹ#]+|\d+(?:[.,]\d+)?|[⁰¹²³⁴⁵⁶⁷⁸⁹]+|[=<>≤≥×÷+\-/√∛π]", s)
    if people: toks = ['@' if t in NAMES else t for t in toks]
    return ' '.join(toks)
def content_words(s):
    return {t for t in norm(s, True, True).split() if t not in STOP and len(t) > 2}
def pic_kind(img):
    if not img: return None
    stem = re.sub(r'\.svg$', '', img)
    stem = re.sub(r'-(?:\d+[a-j]?|[a-j]\d?|p\d|v\d)$', '', stem)   # drop set or stage tags such as -8c, -c2
    return stem
def level(it):
    p = (it.get('prompt') or '').lower(); t = it['type']
    if re.search(r'\b(plan|design|investigat|improve|suggest how|evaluat|predict and|is .* (right|correct|true)|always|sometimes|never|counter|which .* better|decide)\b', p): return 4 if t == 'explain' and it['pts'] >= 2 else 3
    if t == 'explain' or re.search(r'\b(explain|why|show that|justify|compare|describe the (trend|pattern|relationship))\b', p): return 3
    if t == 'cloze' or re.search(r'\d', p) or re.search(r'\b(work out|calculate|estimate|find|solve|use the)\b', p): return 2
    return 1
def visual(it):
    return bool(it.get('img')) or '|' in (it.get('lead') or '') or bool(re.search(r'\b(graph|table|diagram|chart|picture)\b', (it.get('prompt') or '').lower()))

# Science: the topic (by strand) and the kind of task; a pair with the same topic and task is a "same idea" repeat (estimate)
TOPICS = {
 'BIO': {'skeleton & muscles': 'bone skeleton joint muscle elbow knee tendon ligament', 'blood & heart': 'blood heart artery vein capillar plasma circulat pulse',
         'breathing & respiration': 'lung breath alveol respirat exhal inhal', 'diet & digestion': 'diet food nutrient protein fat vitamin mineral digest stomach intestin carbohydrate fibre lunch',
         'plants': 'plant leaf leaves root stem flower photosynth seed pollin germinat chlorophyll', 'habitats & ecosystems': 'habitat food chain food web predator prey population ecosystem species invasive pond reef consumer producer decomposer',
         'cells': 'cell nucleus membrane microscope tissue organ', 'variation & inheritance': 'variation inherit gene dna chromosome selection adapt extinct classif key',
         'microbes & health': 'bacteri virus pathogen infection vaccin disease microorganism immun smok drug alcohol', 'living things & life processes': 'living alive grow reproduc senses excret mrs gren animal life cycle'},
 'CHE': {'materials & properties': 'material property metal plastic wood glass conduct magnetic transparent waterproof flexible', 'states & particles': 'solid liquid gas particle melt boil freez evaporat condens diffus state',
         'mixtures & separation': 'dissolv solute solution solvent soluble filter chromatograph mixture separat distil saturat', 'acids & alkalis': 'acid alkali indicator neutral litmus salt ph',
         'chemical reactions': 'reaction react product reactant burn combust oxid rust displace corrosion', 'atoms & elements': 'atom element compound periodic proton neutron electron molecule symbol formula'},
 'PHY': {'forces & motion': 'force friction gravity weight mass newton balanced push pull drag air resistance speed motion moment', 'pressure & density': 'pressure density float sink upthrust',
         'energy': 'energy fuel renewable solar dissipat thermal kinetic store transfer insulat conduct convect radiat temperature heat', 'electricity': 'circuit current voltage bulb battery switch series parallel ammeter voltmeter resistance wire',
         'magnetism': 'magnet pole compass electromagnet field', 'light': 'light shadow reflect refract mirror ray colour spectrum lens opaque transparent eye',
         'sound': 'sound vibrat pitch loud amplitude frequency echo wave ear'},
 'ESS': {'earth & space': 'earth moon sun planet orbit star season day night solar system galaxy universe', 'rocks, soils & fossils': 'rock soil fossil sediment igneous metamorphic sedimentary erosion weather volcano tectonic crust mantle',
         'climate & atmosphere': 'climate atmosphere greenhouse carbon cycle global warming weather rain water cycle'}}
def topic(strand, txt):
    t = ' ' + txt.lower() + ' '; best, hit = 'other', 0
    for name, words in TOPICS.get(strand, {}).items():
        n = sum(t.count(w) for w in words.split())
        if n > hit: best, hit = name, n
    return best
def task(it):
    p = (it.get('prompt') or '').lower(); l = (it.get('lead') or '')
    if re.search(r'variable|fair test|plan|method|improve|repeat|reliab|accura|apparatus|equipment|hazard|safe', p): return 'plan or evaluate a method'
    if re.search(r'anomal|conclusion|claim|is .* (right|correct)|evaluat|agree', p): return 'evaluate a claim or result'
    if re.search(r'predict', p): return 'predict'
    if re.search(r'calculat|work out|how (much|many|far|long)|mean|average', p) and re.search(r'\d', p + l): return 'calculate'
    if '|' in l or re.search(r'\b(graph|table|chart|results)\b', p): return 'read data'
    if it['type'] == 'cloze' or p.startswith('complete'): return 'complete sentences or diagram'
    if re.search(r'explain|why|suggest|describe', p): return 'explain'
    return 'recall (name, state, which)'

def maths_templates(stage):
    """paper id -> [template name per question] rebuilt exactly as mg.write() does"""
    sys.path.insert(0, GEN)
    try: mod = importlib.import_module(f's{stage}')
    except Exception: return {}
    out = {}
    for s in 'ABCDEFGHIJ':
        for n in (1, 2):
            blue = list(mod.BLUE[n])
            if s in 'FGHIJ':
                for old, new in mod.HARD[n]['FGHIJ'.index(s) % len(mod.HARD[n])]: blue[blue.index(old)] = new
            out[f'mat{stage}-{s.lower()}-p{n}'] = blue
    return out

class UF:
    def __init__(s): s.p = {}
    def f(s, x): s.p.setdefault(x, x); return x if s.p[x] == x else s.f(s.p[x])
    def u(s, a, b): s.p[s.f(a)] = s.f(b)

def audit(group):
    files = sorted(glob.glob(os.path.join(PAPERS, group + '-*.json')))
    papers = [json.load(open(f)) for f in files]
    if not papers: return None
    subj, stage = papers[0]['subject'], papers[0]['stage']
    # one record per question (qn); parts kept for marks, level and visuals
    Q = []
    tpl = maths_templates(stage) if subj == 'Maths' else {}
    for p in papers:
        by = collections.OrderedDict()
        for it in p['items']: by.setdefault(it['qn'], []).append(it)
        for qn, parts in by.items():
            txt = ' '.join(text_of(i) for i in parts)
            fam = tpl[p['id']][qn - 1] if p['id'] in tpl and qn - 1 < len(tpl[p['id']]) else None
            Q.append(dict(paper=p['id'], level_paper=p.get('level'), qn=qn, obj=parts[0].get('obj'), types=tuple(i['type'] for i in parts),
                          marks=sum(i['pts'] for i in parts), exact=norm(txt), num=norm(txt, True), ctx=norm(txt, True, True),
                          words=content_words(' '.join((i.get('prompt') or '') + ' ' + (i.get('text') or '') for i in parts)),
                          lead=content_words(' '.join(i.get('lead') or '' for i in parts)),
                          pics=[k for k in (pic_kind(i.get('img')) for i in parts) if k], fam=fam,
                          lv=[(level(i), i['pts']) for i in parts], vis=any(visual(i) for i in parts),
                          idea=(topic(parts[0].get('obj'), txt), task(parts[0])) if subj == 'Science' else None))
    # families: Maths from the generator; Science by wording overlap (estimate)
    if not tpl:
        uf = UF()
        for i, a in enumerate(Q):
            uf.f(i)
            for j in range(i):
                b = Q[j]
                if a['paper'] == b['paper'] or a['types'] != b['types']: continue
                w = len(a['words'] & b['words']) / max(1, len(a['words'] | b['words']))
                l = len(a['lead'] & b['lead']) / max(1, len(a['lead'] | b['lead'])) if a['lead'] or b['lead'] else w
                if (w >= 0.5 and l >= 0.3) or a['ctx'] == b['ctx'] or (a['pics'] and a['pics'] == b['pics']): uf.u(i, j)
        for i, q in enumerate(Q): q['fam'] = 'S' + str(uf.f(i))
    ids = [p['id'] for p in papers]
    fams = {pid: [q['fam'] for q in Q if q['paper'] == pid] for pid in ids}
    # duplicates across different papers
    def dup(key):
        seen = collections.defaultdict(set)
        for q in Q: seen[q[key]].add(q['paper'])
        return sum(1 for q in Q if len(seen[q[key]]) > 1)
    exact, numswap = dup('exact'), dup('num')
    ctxswap = dup('ctx')
    fam_papers = collections.defaultdict(set)
    for q in Q: fam_papers[q['fam']].add(q['paper'])
    reused = sum(1 for q in Q if len(fam_papers[q['fam']]) > 1)
    over2 = {f: len(ps) for f, ps in fam_papers.items() if len(ps) > 2}
    pics = collections.Counter(k for q in Q for k in set(q['pics']))
    # 190 pairs: share of questions whose family also appears in the other paper (mean of both directions)
    pairs = []
    for a, b in itertools.combinations(ids, 2):
        A, B = fams[a], fams[b]
        ov = (sum(f in B for f in A) / len(A) + sum(f in A for f in B) / len(B)) / 2
        pairs.append((a, b, round(ov, 3)))
    idea = {}
    if subj == 'Science':
        ideas = collections.Counter(q['idea'] for q in Q)
        ipairs = []
        idf = {pid: [q['idea'] for q in Q if q['paper'] == pid] for pid in ids}
        for a, b in itertools.combinations(ids, 2):
            A, B = idf[a], idf[b]; ipairs.append((sum(f in B for f in A) / len(A) + sum(f in A for f in B) / len(B)) / 2)
        order = collections.Counter(tuple(q['idea'][0] for q in Q if q['paper'] == pid)[:4] for pid in ids if pid.endswith('p1'))
        idea = dict(ideas=len(ideas), idea_pair_mean=round(sum(ipairs) / len(ipairs), 3), idea_pair_max=round(max(ipairs), 3), idea_pairs_over_15=sum(v > 0.15 for v in ipairs),
                    top_ideas=[(f'{t} / {k}', n) for (t, k), n in ideas.most_common(6)], tasks=dict(collections.Counter(q['idea'][1] for q in Q)),
                    same_opening=max(order.values()) if order else 0)
    marks = sum(m for q in Q for _, m in q['lv'])
    lvm = collections.Counter()
    for q in Q:
        for l, m in q['lv']: lvm[l] += m
    strands = collections.Counter(q['obj'] for q in Q)
    return dict(group=group, subject=subj, stage=stage, papers=len(papers), questions=len(Q), parts=sum(len(q['lv']) for q in Q),
                families=len(fam_papers), family_source='generator templates (exact)' if tpl else 'wording overlap (estimate)',
                exact_dup=exact, number_swap=numswap, number_or_name_swap=ctxswap, family_reused=reused, families_in_3plus_papers=len(over2),
                most_reused=sorted(over2.items(), key=lambda x: -x[1])[:8], visual_share=round(sum(q['vis'] for q in Q) / len(Q), 3),
                level_marks={f'L{k}': round(v / marks, 3) for k, v in sorted(lvm.items())}, strands=dict(strands),
                pictures_reused={k: v for k, v in pics.most_common(10) if v > 1},
                pairs_n=len(pairs), pair_mean=round(sum(p[2] for p in pairs) / len(pairs), 3), pair_max=max(p[2] for p in pairs),
                pairs_over_15=sum(p[2] > 0.15 for p in pairs), same_number_pair_mean=round(sum(p[2] for p in pairs if p[0][-1] == p[1][-1]) / max(1, sum(p[0][-1] == p[1][-1] for p in pairs)), 3),
                **idea, pairs=pairs)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else os.path.join(ROOT, 'content/private/audit')
    if '--out' in sys.argv: args.remove(out)
    groups = args or sorted({re.match(r'([a-z]+\d+)-', os.path.basename(f)).group(1) for f in glob.glob(os.path.join(PAPERS, '*-*.json'))})
    os.makedirs(out, exist_ok=True)
    res = [r for r in (audit(g) for g in groups) if r]
    for r in res:
        with open(os.path.join(out, f"{r['group']}-pairs.csv"), 'w') as f:
            f.write('paper_a,paper_b,structural_overlap\n' + ''.join(f'{a},{b},{v}\n' for a, b, v in r['pairs']))
    json.dump([{k: v for k, v in r.items() if k != 'pairs'} for r in res], open(os.path.join(out, 'audit.json'), 'w'), ensure_ascii=False, indent=1)
    lines = ['| Bộ | Đề | Câu | Họ câu hỏi | Trùng hệt | Chỉ đổi số | Đổi số hoặc tên | Câu thuộc họ dùng lại | Trùng cấu trúc TB / max giữa 2 đề | Cặp > 15% | Có hình/bảng | L1/L2/L3/L4 (điểm) |', '|' + '---|' * 12]
    for r in res:
        lv = r['level_marks']
        lines.append(f"| {r['group']} | {r['papers']} | {r['questions']} | {r['families']} | {r['exact_dup']} | {r['number_swap']} | {r['number_or_name_swap']} | {r['family_reused']} ({r['family_reused'] / r['questions']:.0%}) | "
                     f"{r['pair_mean']:.0%} / {r['pair_max']:.0%} | {r['pairs_over_15']}/{r['pairs_n']} | {r['visual_share']:.0%} | "
                     f"{'/'.join(f'{lv.get(f"L{k}", 0):.0%}' for k in range(1, 5))} |")
    open(os.path.join(out, 'audit.md'), 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))

if __name__ == '__main__':
    main()
