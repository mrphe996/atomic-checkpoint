"""The numbers and the tasters of the visitor home page, read from the published content. Run after publishing content: python3 tools/build_stats.py
web/content/stage<n>.json  per unit: qs = practice questions that count towards the 70 % for the next Stage, xq = the optional ones of English
web/content/stats.json     per course and in total: what a learner who has the course can open, and its Unit 3, which is open to everybody (title, lessons, first film, experiment)
web/content/catalog.json   the text of each course card (`about`)
web/content/home-try.json  Unit 3 to try without an account: practice questions, tap questions, words for the games, sentences to say
Only Practice (its answers are public by design) goes into home-try.json: never a Unit Test, Progress Check or Checkpoint question."""
import glob, json, os, re
D = 'web/content'
load = lambda f: json.load(open(f'{D}/{f}', encoding='utf-8'))
course = lambda p: p.get('course') or p['stage'] + (10 if p['subject'].startswith('Math') else 20 if p['subject'].startswith('English') else 0)
books = json.load(open('web/media/books/index.json', encoding='utf-8'))   # the lesson books: c = Mathematics, s = Science, e = English
papers, checkpoint = load('pc-papers.json') + load('pcp/index.json'), load('cp-papers.json')   # Progress Check: the exam room and, for Stages 1-2, papers to print (no sets)
SIM = re.compile(r"id: '([\w-]+)', subject: '(\w+)', stages: '([^']+)', title: \{ vi: '[^']*', en: '([^']+)'")
sims = [dict(id=m[1], s=dict(maths='Mathematics', science='Science', esl='English')[m[2]], n=m[3], t=m[4]) for m in (SIM.search(open(f, encoding='utf-8').read()) for f in sorted(glob.glob('web/sim/[mse]-*.js')))]


def practice(s, stage):
    """The questions the practice rooms of this lesson show: PracticeLevels.POOLS, without `more` in Stages 1-5 (web/core.js fetchUnit), with the
    grammar game of English 1-2 (grq) and the reading round of English 6-9 (rd: first, close, lang, write; web/app.js viewFocusPractice)."""
    rd = s.get('rd')
    return pool(s, 'req', 'prac', 'adv', 'ext', 'grq', *(() if stage <= 5 else ('more',))) + ([rd['first'], *rd['close'], *rd['lang'], rd['write']] if rd else [])


OPTIONAL = re.compile(r'e\d+u\d+s\d+[egm]\d+')   # ids that do not count: PracticeLevels.counts (shared/practice-levels.js)


def drawing(s, stage):
    """The picture of a lesson: its first word with a picture (Stages 1-6: it stands on the island of the lesson), or for Science and Mathematics 7-9, which keep no words, a drawing of one of its questions."""
    word = next((v['emoji'] for v in s.get('vocab') or [] if v.get('emoji')), '')
    if word or stage < 7: return word
    figs = [q['fig'] for q in pool(s, 'req', 'prac', 'adv') if isinstance(q.get('fig'), dict) and q['fig'].get('kind', 'vfig') != 'vfig']
    return next((f for f in figs if f['kind'] == 'scene'), figs[0])


# ---- tasters from Unit 3 ----
# Stages 3-9: three questions of three kinds from lesson 3.1, the first questions a customer sees: the first one is not hard, the last one asks for some thinking (course: ids).
# Science 8 is the golden reference and is not edited: its three best are all multiple choice (tests/e2e_landing.py L13b answers them)
PICK = {
    3: 'p3u03s1r10 p3u03s1p19 p3u03s1a03', 4: 'p4u03s1r10 p4u03s1p19 p4u03s1n01', 5: 'v2_s5u03_3_1_01 p5u03s1p11 p5u03s1r09', 6: 'p6u03s1p15 p6u03s1p17 p6u03s1a02',
    7: 's31p05 s31r8 s31n01', 8: 's8u03s1n06 s8u03s1r06 s8u03s1n14', 9: 's9u03s1r05 s9u03s1p18 s9u03s1n15',
    13: 'm3u03s1p02 m3u03s1p03 m3u03s1n01', 14: 'm4u03s1n02 m4u03s1p05 m4u03s1n01', 15: 'm5u03s1r01 m5u03s1p08 m5u03s1n01', 16: 'm6u03s1p05 m6u03s1p07 m6u03s1n01',
    17: 'm7u03s1r02 m7u03s1n04 m7u03s1n12', 18: 'm8u03s1r07 m8u03s1p06 m8u03s1n14', 19: 'm9u03s1r02 m9u03s1n03 m9u03s1n17',
    23: 'e3u03s1r01 e3u03s1r06 e3u03s1a01', 24: 'e4u03s1r05 e4u03s1p01 e4u03s1a01', 25: 'e5u03s1p13 e5u03s1r06 e5u03s1p06', 26: 'e6u03s1r04 e6u03s1r05 e6u03s1r06',
    27: 'e7u03s1r05 e7u03s1p04 e7u03s1p05', 28: 'e8u03s1r04 e8u03s1r05 e8u03s1p08', 29: 'e9u03s1p04 e9u03s1r05 e9u03s1p11'}
# words of Unit 3 for the word games where the lessons keep four words (Mathematics 1) or none (Mathematics 3-5): word, meaning, drawing. One drawing for each word: a game never shows two words with one picture
WORDS = {
    11: [('cut', 'make parts with scissors', 'scissors'), ('share', 'give out so each gets the same', 'mathshare'), ('shade', 'colour one part of a shape', 'crayon'), ('circle', 'a round flat shape', 'circle'), ('square', '4 sides, all the same length', 'square')],
    13: [('multiply', 'find how many there are in equal groups', 'mathtimes'), ('divide', 'share into equal groups', 'divide'), ('array', 'equal rows of things', 'matharray'), ('row', 'a line that goes across', 'mathrow'), ('column', 'a line that goes up and down', 'mathcolumn'),
         ('equal groups', 'groups of the same size', 'mathgroups'), ('double', 'two lots of the same number', 'mathdouble'), ('multiple', 'a number in a times table, like 4, 8 or 12', 'mathmultiple'), ('product', 'the answer when you multiply', 'mathproduct'), ('inverse', 'the calculation that undoes another', 'mathinverse')],
    14: [('symbol', 'a shape that stands for a number', 'mathsymbol'), ('unknown', 'a number that you have to find', 'mathunknown'), ('operation', 'adding, subtracting, multiplying or dividing', 'mathoperation'), ('add', 'put two numbers together', 'plus'), ('subtract', 'take one number away from another', 'minus'),
         ('sum', 'the answer when you add', 'mathsum'), ('difference', 'how much bigger one number is', 'mathdifference'), ('odd', 'a number like 5: one is left over from the pairs', 'mathodd'), ('even', 'a number like 6: it makes pairs', 'matheven'), ('digit', 'one of the signs 0 to 9', 'mathdigit')],
    15: [('sequence', 'numbers that follow a rule', 'sequence'), ('term', 'one number in a sequence', 'mathterm'), ('rule', 'it tells you how to get the next number', 'mathrule'), ('linear', 'with steps that are all the same size', 'mathlinear'), ('square number', 'its dots make a square: 1, 4, 9, 16', 'mathsquare'),
         ('triangular', 'its dots make a triangle: 1, 3, 6, 10', 'mathtriangular'), ('prime', 'a number with exactly two factors', 'mathprime'), ('composite', 'a number with more than two factors', 'mathcomposite'), ('factor', 'it divides a number with nothing left over', 'mathfactor'), ('negative', 'less than zero', 'mathnegative')]}
quiet = lambda q: not q.get('teacher') and '"audio"' not in json.dumps(q) and not q.get('listen')
pool = lambda s, *ks: [q for k in ks for q in s.get(k) or []]
slug = lambda t: re.sub(r'^-|-$', '', re.sub(r'[^a-z]+', '-', re.sub('[‘’“”]', '', t.lower())))   # = slug() of web/tap.js: the name of a guide's clip


def questions(g, u):
    """The questions of PICK. The build stops when one of them does not stand alone: whole sentences, a hint, and a reason that says more than the hint."""
    out = [next(q for s in u['sections'] for q in pool(s, 'req', 'prac', 'adv') if q['id'] == i) for i in PICK[g].split()]
    for q in out:
        p = q['prompt'].replace('* Advanced. ', ''); short = [x for x in re.split(r'(?<=[.?!])\s+', p) if len(x.split()) < 3]
        assert len(p.split()) > 4 and p[-1] in '.?!”…' and not short and not re.search(r'\bsame (graph|table|picture|text)|(from|in) the lesson', p), f"{q['id']} does not stand alone: {p}"
        assert q.get('hint') and q.get('reason') and q['hint'] != q['reason'], f"{q['id']} needs a hint, and a reason that says more"
    assert len({q['type'] for q in out}) == (1 if g == 8 else 3) and out[0]['diff'] == 'M', f'course {g}: three kinds, and the first question is not hard'
    return out


def taps(g, u):
    """Stages 1-2: tap questions of lesson 3.1. Science and Maths: pictures to tap; English: the grammar train, listen and tap, spell. No licensed recording (audio) and no microphone here."""
    allq = pool(u['sections'][0], 'req', 'prac', 'adv', 'grq')
    of = lambda part: [q for q in allq if (q.get('tap') or {}).get('part') == part and quiet(q)]
    if g > 20: return (of('gram')[:3] + of('spell')[:1] + of('listen')[:2] + of('read')[:2])[:6]
    out = of('look')[:6]
    for q in out:   # after the first wrong tap the learner reads the words of that answer, after the second one the reason
        assert q.get('fig') or q.get('pic') or all(x.get('e') for x in q['options']), f"{q['id']} has no picture"
        assert all(x['ok'] or x.get('fb') not in (None, '', q['reason']) for x in q['options']), f"{q['id']}: every wrong answer needs its own words"
    return out


def spoken(ask):
    """The question after a sentence: the learner of the home page says the answer or types it, the lesson asks to type it."""
    for a, b in ((r'Say it and type it\.', 'Answer with a whole sentence.'), ('Say and type the', 'Answer with the'), ('say and type', 'say'), (r'Type (\w+ words?\b)', r'Answer with \1'), ('Type a short', 'Give a short'), ('Type', 'Answer')): ask = re.sub(a, b, ask)
    assert not re.search(r'\btyp', ask, re.I), ask
    return ask


def sentences(g, u):
    """English: six sentences of the first lessons, with their recording, picture, question and the note on the structure."""
    out = []
    for s in u['sections'][:3]:
        for q in pool(s, 'req', 'prac'):
            t = q.get('tap') or {}
            if t.get('part') == 'speak': out.append(dict(text=t['show'], audio=f"media/practice/s{g}/{slug(t['show'])}.mp3", pic=t.get('pic')))
            for x in q.get('segs') or []: out.append(dict(text=x['text'], audio=x.get('audio'), pic=(x.get('pics') or [{}])[0].get('e'), ask=spoken(x['ask']), accept=x['accept'], hint=x.get('hint'), why=x.get('why')))
    return out[:6]


def words(g, u):
    """The words of the unit for the word games, each word once."""
    own = [{k: v[k] for k in ('w', 'def', 'emoji', 'audio') if v.get(k)} for s in u['sections'] for v in s.get('vocab') or [] if v.get('w') and v.get('def')] + [dict(w=w, **{'def': d}, emoji='@' + e) for w, d, e in WORDS.get(g, [])]
    out = list({v['w']: v for v in reversed(own)}.values())[::-1]; assert len(out) >= 8, f'course {g}: {len(out)} words'
    return out


courses, tot, tries = {}, dict.fromkeys(('courses', 'units', 'lessons', 'films', 'sec', 'stops', 'questions', 'tests', 'eou', 'xp', 'words', 'books', 'pc', 'cp'), 0), {}
for g in [s + k for k in (0, 10, 20) for s in range(1, 10)]:
    c = dict.fromkeys(tot, 0); c.pop('courses'); u3 = None
    index = load(f'stage{g}.json')
    for u in [u for u in index['units'] if u.get('ready')]:
        d = load(u['id'] + '.json'); c['units'] += 1; c['tests'] += 1; ids = [q['id'] for s in d['sections'] for q in practice(s, g % 10)]
        c['questions'] += len(ids); u['qs'] = sum(not OPTIONAL.fullmatch(i) for i in ids); u.pop('xq', None); u.update({'xq': len(ids) - u['qs']} if len(ids) > u['qs'] else {})
        c['eou'] += os.path.exists(f"{D}/eou/{u['id']}.json"); c['xp'] += os.path.exists(f"web/exp/s{g}u{u['n']:02d}.js")
        for s in d['sections']:
            c['lessons'] += 1; c['stops'] += len(s.get('stops') or []); c['words'] += len(s.get('vocab') or [])
            if s.get('lv'): c['films'] += 1; c['sec'] += round(s['lv']['dur'])
        if u['n'] == 3: u3, first = d, c['lessons'] - len(d['sections'])
    json.dump(index, open(f'{D}/stage{g}.json', 'w', encoding='utf-8'), separators=(',', ':'), ensure_ascii=False)
    c['books'] = sum(b.startswith(f"{'sce'[g // 10]}{g % 10}u") for b in books)
    pc, cp = [p for p in papers if course(p) == g], [p for p in checkpoint if course(p) == g]; c['pc'], c['cp'] = len(pc), len(cp)
    for k in c: tot[k] += c[k]
    tot['courses'] += 1; f = u3['sections'][0]['lv']
    one, sets = {(p['minutes'], p['max']) for p in pc}, len({p['set'] for p in pc if p.get('set')}); assert len(one) == 1, (g, one)   # one length and one mark total in a course
    hard = sorted({p.get('set') or p['number'] for p in pc if p['level'] == 'hard'}); assert g > 20 or not sets or ''.join(hard) == 'FGHIJ', (g, hard)   # the page says: Sets F to J are harder
    c['pcs'] = dict(sets=sets, per=len(pc) // sets if sets else 1, min=pc[0]['minutes'], max=pc[0]['max'], hard=['ABCDEFGHIJ'.index(x) + 1 if x in list('ABCDEFGHIJ') else x for x in hard] if len(pc) == 10 else [])   # single papers: the numbers of the hard ones
    if cp: c['cps'] = [dict(t=' '.join(p['title'].split(' · ')[3:]), min=p['minutes'], max=p['max']) for p in cp if p['set'] == 'A']
    still = f['poster'].replace('_poster', '_home') if f.get('cover') else f['poster']; assert os.path.exists('web/' + still), still   # a film of the older lesson list has its old number in its first picture ("Lesson 8.1"; the lesson page lays the right name over it): here a still without it
    xp = f'web/exp/s{g}u03.js'
    c['u3'] = dict(t=u3['unit']['title'], i=first, l=[[s['id'], s['title'], round((s['lv'].get('cover') or {}).get('to') or s['lv']['dur']), len(practice(s, g % 10)), drawing(s, g % 10)] for s in u3['sections']], **({'x': re.search(r'^ +title: (["\'])(.+)\1,$', open(xp, encoding='utf-8').read(), re.M)[2]} if os.path.exists(xp) else {}), f=dict(src=f['src'], poster=still, dur=round(f['dur']), **({'cover': f['cover']} if f.get('cover') else {})))   # cover: a film that says the number of another lesson
    courses[g] = c; t = tries[g] = {}
    if g % 10 <= 2: t['tap'] = taps(g, u3)
    else: t['q'] = questions(g, u3)
    if g % 10 <= 5: t['words'] = words(g, u3)
    if g > 20: t['say'] = sentences(g, u3)
# the course cards (#courses-science, -maths, -esl): the first three units and the numbers
cat, unitname = load('catalog.json'), {g: [u['t'] for u in load(f'stage{g}.json')['units'] if u.get('ready')] for g in courses}
for x in cat['courses']:
    if x.get('stage') in courses:
        c, n = courses[x['stage']], unitname[x['stage']]
        x['about'] = f"{c['units']} units: {'; '.join(n[:3])} and {len(n) - 3} more. {c['films']} lesson films, {c['questions']:,} practice questions, {c['tests']} Unit Tests, {c['pc']} Progress Check papers{', %d Checkpoint papers' % c['cp'] if c['cp'] else ''}."
tot['sims'] = len(sims); tot['challenge'] = sum(len(load(os.path.basename(f))['papers']) for f in glob.glob(f'{D}/ch-*.json'))
for name, x in (('stats', {'courses': courses, 'total': tot, 'sims': sims}), ('home-try', tries), ('catalog', cat)): json.dump(x, open(f'{D}/{name}.json', 'w', encoding='utf-8'), separators=(',', ':'), ensure_ascii=False)
print(tot)
