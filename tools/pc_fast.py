"""Fast writing kit for Check Progress papers of the lower stages: a paper is a short Python script, the kit writes the marking
patterns, the meta file and the pictures, and types the learner answers given with each part into the real marker.

    from pc_fast import Paper, fig, draw, A
    P = Paper('mat5-a-p1')
    q = P.q('A ferry carries 48 people.', obj='5Nm.02', do='two steps', ctx='a river ferry', pic=fig('clock', h=3, m=20), alt='A clock ...')
    q.num(1, 'How many ...?', 144, unit='people', L=1, why='48 x 3 = 144', slip='51 (3 added)')
    q.say(2, 'Is Ben right? Explain.', [('it is colder at night', 'cold*/cool*', 'night'), ...], verdict='no', of='Ben', model='...', ok=[...], half=[...], bad=[...])
    P.save()

Alternatives in a point: 'heat*/hot' = heat, heats, heated or hot; '~change' = not / never / cannot ... change; two or more groups in one
point must all be found. Every part takes L (level 1-4) and why (worked answer or mark scheme) and slip (common mistake)."""
import atexit, inspect, json, os, re, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PC2 = os.path.join(ROOT, 'content/private/pc2')
sys.path.insert(0, os.path.join(PC2, 'figs'))
MIN = {('Mathematics', 3): 40, ('Mathematics', 4): 40, ('Mathematics', 5): 45, ('Science', 3): 30, ('Science', 4): 30, ('Science', 5): 35}
UNITS = {'cm': 'cms?|centimet(?:re|er)s?', 'mm': 'mms?|millimet(?:re|er)s?', 'm': 'ms?|met(?:re|er)s?', 'km': 'kms?|kilomet(?:re|er)s?', 'g': 'gs?|gm|grams?', 'kg': 'kgs?|kilos?|kilograms?', 'l': 'ls?|lit(?:re|er)s?', 'ml': 'mls?|millilit(?:re|er)s?',
         '°': '°|degrees?', '°C': '° ?c?|degrees?(?: celsius)?|c', 'minutes': 'm|mins?|minutes?', 'hours': 'h|hrs?|hours?', 'seconds': 's|secs?|seconds?', 'cm²': 'cm ?[²2]|cm squared|square (?:cm|centimet(?:re|er)s?)', 'm²': 'm ?[²2]|m squared|square (?:m|met(?:re|er)s?)', 'N': 'n|newtons?', '%': '%|per ?cent'}
SCI = {'3-1': 'BIO', '3-2': 'CHE', '3-3': 'PHY', '3-4': 'BIO', '3-4.4': 'ESS', '3-5': 'PHY', '3-6': 'ESS', '4-1': 'BIO', '4-2': 'PHY', '4-2.4': 'BIO', '4-3': 'CHE', '4-4': 'ESS', '4-4.4': 'BIO',
       '4-5': 'PHY', '4-5.4': 'ESS', '4-5.5': 'ESS', '4-6': 'PHY', '5-1': 'BIO', '5-2': 'PHY', '5-3': 'CHE', '5-4': 'BIO', '5-5': 'PHY', '5-6': 'ESS', '5-6.3': 'BIO', '5-6.4': 'BIO'}   # strand of a Science lesson
SKILL = {1: 'REC', 2: 'IDE', 3: 'EXP', 4: 'CRI'}


import camday_draw as _cd
globals().update({k: v for k, v in vars(_cd).items() if callable(v) and k not in ('P', 'svg', 'draw', 'fig', 'A', 'alt', 'math', 'os') and not k.startswith('_')}); path = _cd.P   # path(...) = its P(...)
globals().update({k: v for k, v in vars(_cd).items() if isinstance(v, str) and k.isupper()})   # its colours


def fig(kind, **k): return {'kind': kind, **k}
def flat(x): return [z for y in x for z in flat(y)] if isinstance(x, (list, tuple)) else [x]
def draw(w, h, *parts): return ('svg', w, h, flat(parts))   # parts: the drawing functions above, lists of them too


def number(n):   # 0 to 100 in words
    a = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); b = 'twenty thirty forty fifty sixty seventy eighty ninety'.split()
    return a[n] if n < 20 else '(?:one|a) hundred' if n == 100 else b[n // 10 - 2] + (f'-{a[n % 10]}' if n % 10 else '')


def alt(a):   # one alternative -> regex source
    a = a.strip(); neg = a.startswith('~'); a = a.lstrip('~').strip(); num = re.fullmatch(r'[−-]?\d[\d.]*', a)
    if num: r = (r'(?<![\d.])' if a[0].isdigit() else r'[-−–]\s?') + re.escape(a.lstrip('−-')) + r'(?!\.?\d|\s*/)'
    else:
        r = r'\s+'.join(re.sub(r'(?<=\d)/(?=\d)', r'\\s*/\\s*', re.escape(w)).replace(r'\*', r'\w*').replace("'", ".?") for w in a.split())
        r = (r'\b' if re.match(r'\w', a) else '') + r + (r'\b' if re.search(r'\w$', a) else '')
    return rf"(?:\bnot|n.?t|\bnever|\bno(?!\s*[,.;]|\s+(?:because|as|since|he|she|it|its|they|the|this|that|these|those|both|i|we|you)\b)|\bnone|\bcannot|\bwithout|\bstop\w*)\b[^.]{{0,30}}{r}" if neg else r


def alts(s): return '(?:' + '|'.join(alt(a.replace('\\/', '/')) for a in re.split(r'(?<!\\)/', str(s))) + ')'   # '/' separates; a fraction is written 14\/5


def guard(verdict, of, no):
    g = ''
    if verdict:
        who = '|'.join([re.escape(of.lower())] if of else []) + ('|' if of else '') + 'he|she|they|it|this|that'
        if verdict == 'no': g += rf"(?!\W*(?:yes|yeah|right|correct|true)\b)(?![\s\S]*\b(?:{who})\s+(?:is|was|are)\s+(?:right|correct|true)\b(?!\s*,?\s*(?:that|about|to say|but)))(?![\s\S]*\bi agree\b(?! that))"
        else: g += rf"(?!\W*(?:no|nope|wrong|incorrect|false)\b(?! more| less))(?![\s\S]*\b(?:{who})\s+(?:is|was|are)(?:n.?t|\s+not)?\s+(?:wrong|incorrect|right|correct)\b(?<!is right)(?<!was right)(?<!are right)(?<!is correct)(?<!was correct)(?<!are correct))(?![\s\S]*\bi disagree\b)"
    if no: g += rf'(?![\s\S]*{alts(no)})'
    return g


class A:   # a gap in a table: A(46), A('habitat', 'home'), A(0.5, tol=0.01), A(rx='^(?=.*x)')
    def __init__(self, v=None, *also, tol=None, rx=None, no=''):
        one = lambda x: re.sub(r'(?<=\d)/(?=\d)', r'\\/', x) if isinstance(x, str) and '\\/' not in x else x; v, also = one(v), [one(x) for x in also]   # 5/12 is one answer, not two
        if rx: self.v = {'ans': f'/{rx}/i'}
        elif isinstance(v, (int, float)) and also: self.v = {'ans': rf'/^\W*(?:{re.escape(f"{v:g}")}(?:\.0+)?|{alts("/".join(map(str, also)))[3:-1]})(?:\s*[a-z°%²³]+)?\W*$/i', 'show': f'{v:g}'}   # show: what the mark scheme writes
        elif isinstance(v, (int, float)): self.v = {'ans': v, **({'tol': tol} if tol else {})}
        elif not also and not no and re.fullmatch(r'[\w ]+', str(v)): self.v = {'ans': str(v)}
        else: self.v = {'ans': '/^' + guard('', '', no) + r'\W*(?:(?:the|a|an|it is)\s+)?' + alts('/'.join([str(v), *map(str, also)])) + r'\W*$/i', 'show': re.sub(r'[~*]', '', re.split(r'(?<!\\)/', str(v))[0]).replace('\\/', '/')}


class Question:
    def __init__(s, P, n, lead, **k): s.P, s.n, s.lead, s.k, s.parts = P, n, lead, k, []

    def strand(s):   # obj is '5Nc.04' (Maths) or '5-2.3' (Science lesson)
        o = s.k['obj']; return {'N': 'NUM', 'A': 'ALG', 'G': 'GEO', 'S': 'STA'}.get(o[1:2]) or SCI.get(o) or SCI.get(o.split('.')[0]) or s.P.fail(s.n, f'unknown obj {o}')

    def add(s, m, typ, prompt, fields, L, why, slip, model, ok=(), half=(), bad=()):
        letter = 'abcdef'[len(s.parts)]; rs = why + (f' Common mistake: {slip}' if slip else '')
        s.parts.append({'l': letter, 'm': m, 'L': L, 'txt': f'--- {letter} [{m}] {typ} {s.strand()}\n{prompt}\n' + ''.join(f'{a}: {b}\n' for a, b in fields if b not in (None, ''))
                        + (f'model: {model}\n' if model else '') + f'reason: {rs}\n'})
        s.P.cases += [(f'{s.n}{letter}', a, w) for g, w in ((ok, m), (half, None), (bad, 0)) for a in g]; return s

    def num(s, m, prompt, v, unit='', L=1, why='', slip='', also=(), need_unit=False, ok=(), bad=()):
        """one number or fraction ('3/4'); need_unit=True when the learner must write the unit"""
        t = f'{v:g}' if isinstance(v, float) else str(v); money = unit == '$'; show = f'${v:.2f}' if money and isinstance(v, float) else f'${t}' if money else f'{t} {unit}'.strip() if unit not in ('°', '%') else t + unit
        n = float(v) if re.fullmatch(r'-?\d+(\.\d+)?', t) else None
        measure = re.fullmatch(r'(k|c|m|d)?(m|g|l|L)[²³23]?|°C?|%|\$|cents?|hours?|minutes?|seconds?|days?|weeks?|N', unit)   # a wrong measure unit is not accepted in a sentence
        core = (r'[-−–]\s?' if t[0] == '-' else r'(?<![-−–]\s)(?<![-−–\d.,:/])') + r'\$?\s?' * (unit == '$') + re.escape(t.lstrip('-')).replace(r',\ ', r'\s*,\s*').replace('/', r'\s*/\s*') + (r'0*' if '.' in t else r'(?:\.0+)?' if n is not None else '') + r'(?!\d|[.,:/]\d|\s*/)'
        u = rf'\s*(?:{UNITS.get("l" if unit == "L" else unit[:-1] + "s" if unit in ("minutes", "hours") else unit, re.escape(unit))})' if unit and unit != '$' else r'\s*(?:dollars?|usd)' if unit else ''; away = 'or|and|not|hundred|thousand|million' + ('' if re.search(r'\b(?:less|fewer)\b', prompt, re.I) else '|less|fewer'); words = rf'(?:\s+(?!(?:{away})\b)[a-z]+){{0,6}}'   # "75 minutes without the break", "12 people more"
        end = (u + words if need_unit and unit != '$' else f'(?:{u}{words})?') if measure else words
        cmp = r'(?:\b(?:less|more|fewer|\w+er)\s+th[ae]n|\b(?:nearly|almost|under|above|below|at\s+(?:least|most)|up\s+to)' + ('' if '/' in t else r'|\bover') + r'|[<>≤≥])\s*[-−$£€]?\s*\d'   # "less than 8 kg" is not 8 kg
        rx = r'/^(?![\s\S]*(?:\bnot\b|n.?t\b|\bor\b))' + rf'(?![\s\S]*{cmp})' + r'(?:[\s\S]*=)?[^\d=]*' + core + end + r'\s*\.?\s*$/i'
        if n is not None and re.fullmatch(r'\d+', t) and n <= 100 and not need_unit:   # "four", "it is fifty-two metres"; never "four hundred"
            rx += r' | /^\W*(?:(?:it|this|that|there|the answer)(?:\s+(?:is|are|was|were)|.?s)\s+)?' + number(int(n)).replace('-', r'[\s-]*') + r'(?!\s+point\b)' + end + r'\s*\.?\s*$/i'
        acc = ' | '.join(dict.fromkeys(([show] if need_unit else [t, show]) + [str(a) for a in also] + [rx]))
        return s.add(m, 'short', prompt, [('accept', acc)], L, why or f'{m} mark for {show}.', slip, why and f'{why} Answer: {show}' or show, (show, f'It is {show}.', *ok), (), ([f'{n + 1:g}', f'{n * 10 or 7:g}'] if n is not None else []) + list(bad))

    def word(s, m, prompt, *words, L=1, why='', slip='', no='', verdict='', of='', ok=(), bad=()):
        """a word or short phrase; the first is shown as the answer. '/'-style alternatives with * are allowed after the first"""
        pats = [w for w in words if '*' in w or '~' in w]; plain = [w for w in words if w not in pats]
        rx = '/^' + guard(verdict, of, no) + r'[\s\S]*' + alts('/'.join(words)) + '/i'
        return s.add(m, 'short', prompt, [('accept', ' | '.join(plain + [rx]) if not (no or verdict) else rx)], L, why or f'{m} mark for {plain[0]}.', slip, plain[0], (plain[0], *ok), (), bad or s.P.fail(s.n, 'word: give 1 or more bad answers'))

    def every(s, m, prompt, items, L=2, why='', slip='', ok=(), bad=()):
        """write ALL numbers or letters that fit, in any order: nothing missing, nothing extra"""
        its = [str(i) for i in items]; num = all(re.fullmatch(r'[-−]?\d+(\.\d+)?', i) for i in its); tok = r'(?<![\d.])\d+(?:\.\d+)?' if num else r'\b[A-Z]\b'
        rx = '/^' + ''.join(rf'(?=[\s\S]*{alt(i)})' for i in its) + rf'(?!(?:[\s\S]*?{tok}){{{len(its) + 1}}})/i'
        return s.add(m, 'short', prompt, [('accept', rx)], L, why or 'All of them and no others.', slip, ', '.join(its), (', '.join(its), ' and '.join(reversed(its)), *ok), (), (', '.join(its[:-1]) or '0', *bad))

    def oneof(s, m, prompt, valid, unit='', L=2, why='', slip='', ok=(), bad=()):
        """'write ONE number that fits': valid = every number that fits; an answer with a second number earns nothing"""
        v = [f'{x:g}' if isinstance(x, float) else str(x) for x in valid]
        w = r'\b' if all(x.isalpha() for x in v) else ''   # letters: "E", not the e of "the"
        rx = r'/^(?![\s\S]*\bor\b)[^\d=]*(?<![\d.])' + w + '(?:' + '|'.join(re.escape(x).replace('/', r'\/') + (r'0*' if '.' in x else '') for x in v) + ')' + w + r'(?!\d|[.,]\d|\s*\/)[^\d]*$/i'
        return s.add(m, 'short', prompt, [('accept', rx)], L, why or 'Any one of: ' + ', '.join(v[:12]) + ('.' if len(v) < 13 else ' ...'), slip, f'{v[0]} {unit}'.strip(), (v[0], f'{v[-1]} {unit}'.strip(), *ok), (), (f'{v[0]} or {v[-1]}' if len(v) > 1 else '0', *bad))

    def time(s, m, prompt, t, half='', L=1, why='', slip='', ok=(), bad=()):
        """a clock time '3:20'; half='pm' or 'am' when the learner must write it; a 24-hour answer is just its digits ('15:20')"""
        h, mi = t.split(':'); body = rf'(?<!\d)0?{int(h)}\s?[:.]\s?{mi}(?!\d)' + (rf'|(?<!\d){int(h)}\s*(?:o.?clock\s*)?(?=[ap]\.?m|$)' if mi == '00' else ''); other = {'am': 'pm', 'pm': 'am'}.get(half, '')
        g = (rf'(?=[\s\S]*{half[0]}\.?\s?m\b)(?![\s\S]*\d\s*{other[0]}\.?\s?m\b)' if half else ''); show = f'{t} {half}'.strip()
        return s.add(m, 'short', prompt, [('accept', f'/^{g}[\\s\\S]*(?:{body})/i')], L, why or f'{m} mark for {show}.', slip, show, (show, f'It is {show}.', *ok), (), (f'{int(h) % 12 + 1}:{mi} {half}', *([f'{t} {other}', t] if half else []), *bad))

    def order(s, m, prompt, items, L=1, why='', slip=''): return s.add(m, 'order', prompt, [('spec', J({'items': list(map(str, items))}))], L, why or 'All in the right order.', slip, ' → '.join(map(str, items)))

    def table(s, m, prompt, head, rows, L=1, why='', slip=''):
        gaps = [(f'{r[0]}: ' if not isinstance(r[0], A) else '') + str(c.v["ans"]) for r in rows for c in r if isinstance(c, A)]; show = why if any(str(c.v['ans']).startswith('/') for r in rows for c in r if isinstance(c, A)) else '; '.join(gaps)
        return s.add(m, 'table', prompt, [('spec', J({'head': head, 'rows': [[c.v if isinstance(c, A) else str(c) for c in r] for r in rows]}))], L, why or 'All gaps right.', slip, show)

    def plot(s, m, prompt, x, y, pts, L=2, why='', slip=''):   # x and y = (min, max, step, label)
        ax = lambda a: dict(zip(('min', 'max', 'step', 'label'), a))
        return s.add(m, 'graph', prompt, [('spec', J({'x': ax(x), 'y': ax(y), 'plot': [list(p) for p in pts]}))], L, why or 'All points in the right place.', slip, 'Points at ' + ', '.join(f'({a:g}, {b:g})' for a, b in pts))

    def work(s, m, prompt, v, unit='', via=(), traps=None, L=3, why='', slip='', tol=0.001, show=''):
        """show working: via = lists of values that a learner's lines give; traps = {wrong value: hint}; show = the answer as the mark scheme writes it ('1 3/4 m')"""
        sp = {'answer': v, **({'unit': unit} if unit else {}), **({'show': show} if show else {}), 'tol': tol, 'methods': [list(x) for x in via] or [[]], 'traps': [{'v': a, 'fb': b} for a, b in (traps or {}).items()]}
        return s.add(m, 'steps', prompt, [('spec', J(sp))], L, f'{m} marks for the answer with working; {m - 1} for right working with a wrong answer. {why}', slip, why, ({'w': [], 'v': f'{v:g}'},), (), ({'w': [], 'v': f'{v + 1:g}'},))

    def gaps(s, m, prompt, text, *answers, L=1, why='', slip=''):   # text with {1} {2}; each answer 'word/other'
        """an answer: 'word/other word' (a fraction is written 1\\/2), or a list whose first entry is plain: ['1/2', 'a half', r'/^one half$/i']"""
        A_ = [a if isinstance(a, (list, tuple)) else [a] if re.fullmatch(r'/.*/[a-z]*', a) else [x.replace('\\/', '/') for x in re.split(r'(?<!\\)/', a)] for a in answers]
        for a in A_:
            if a[0].startswith('/') and len(a[0]) > 1: s.P.fail(s.n, f'gaps: {a[0][:40]}: put a plain answer first: ["1/2", "/pattern/i"]')
            if a not in answers and len(a) == 2 and all(re.fullmatch(r'\d+', x) for x in a): s.P.fail(s.n, f'gaps: {a}: is this the fraction {a[0]}/{a[1]}? Write ["{a[0]}/{a[1]}"]; for two right numbers write a list')
        return s.add(m, 'cloze', prompt, [('text', text)] + [('gap', ' | '.join(a)) for a in A_], L, why or 'All gaps right.', slip, ', '.join(a[0] for a in A_))

    def say(s, m, prompt, pts, need=None, verdict='', of='', no='', L=3, model='', why='', slip='', ok=(), half=(), bad=()):
        """an explanation: pts = [(what it says, group, group ...)]; need = points for full marks"""
        need = need or min(m, len(pts))
        if len(ok) < 1 or len(bad) < 2: s.P.fail(s.n, 'say: give 1 or more ok and 2 or more bad learner answers')
        if '|' in no: s.P.fail(s.n, 'say: no= is separated with /, a | is read as a typed |')
        for p in pts:
            for x in p[1:]:
                if re.search(r'\\(?!/)', x) or any(not a.strip(' *~') for a in re.split(r'(?<!\\)/', x)): s.P.fail(s.n, f'say: "{x}": groups are plain words with / * ~, no patterns, no lone *')
        g = guard(verdict, of, no); f = [('point', f'{p[0].replace(" = ", " is ")} = ^{g}' + ''.join(rf'(?=[\s\S]*{alts(x)})' for x in p[1:])) for p in pts]
        return s.add(m, 'explain', prompt, f + [('need', need)], L, why or f'{m} mark(s): ' + '; '.join(p[0] for p in pts) + '.', slip, model or s.P.fail(s.n, 'say: model missing'), (model, *ok), half, bad)


def J(o): return json.dumps(o, ensure_ascii=False)


class Paper:
    def __init__(s, pid, note=''):
        c, st, x = pid.split('-'); s.id = pid; s.stage = int(c[3:]); s.subject = {'mat': 'Mathematics', 'sci': 'Science'}[c[:3]]; s.set = st.upper(); s.num = int(x[1:])
        s.level = 'normal' if s.set <= 'E' else 'hard'; s.qs, s.cases, s.errs = [], [], []; s.src = os.path.abspath(inspect.stack()[1].filename)
        s.note = note or f"A{' harder' if s.level == 'hard' else ''} Camday paper in the format of an end-of-year Cambridge Primary {s.subject} test. " + (f"You may {'use' if s.num == 2 else 'not use'} a calculator. Show your working: it can earn marks. " if s.subject[0] == 'M' else '') + 'All questions are Camday originals written from the public curriculum framework.'
        s.max = 40 if s.stage == 5 else 30; s.min = MIN[(s.subject, s.stage)]

    def fail(s, n, msg): s.errs.append(f'Q{n}: {msg}'); return '?'

    def q(s, lead='', obj='', do='', ctx='', pic=None, alt=''):
        """one question: lead text (tables as | a | b | lines), obj = objective or lesson code, do = what the learner does, ctx = the setting"""
        q = Question(s, len(s.qs) + 1, lead, obj=obj, do=do, ctx=ctx, pic=pic, alt=alt); s.qs.append(q)
        if not obj or not do or not ctx: s.fail(q.n, 'obj, do and ctx are all needed')
        if pic and len(alt) < 15: s.fail(q.n, 'a picture needs an alt text')
        return q

    def save(s):
        med = os.path.join(ROOT, 'web/media/papers', s.id); os.makedirs(med, exist_ok=True); jobs, out, meta = [], [], []; tot = sum(p['m'] for x in s.qs for p in x.parts) or 1
        for q in s.qs:
            img = ''
            if q.k['pic']:
                name = f'v2-q{q.n}.svg'; img = f'img: {name} | {q.k["alt"]}\n'
                if isinstance(q.k['pic'], dict): jobs.append({'file': os.path.join(med, name), 'fig': q.k['pic']})
                else: import camday_draw; _, w, h, b = q.k['pic']; camday_draw.svg(f'q{q.n}', w, h, b, med)
            out.append(f'=== {q.n}\n' + (q.lead.strip() + '\n' if q.lead.strip() else '') + img + ''.join(p['txt'] for p in q.parts))
            meta.append({'qn': q.n, 'family': f"{q.k['obj']}·{q.k['do']}", 'templateId': f'{s.id}-q{q.n}', 'topic': q.k['obj'], 'objectives': [q.k['obj']], 'thinkingSkill': SKILL[max(p['L'] for p in q.parts)],
                         'questionFormat': q.k['do'], 'solutionStrategy': q.k['do'], 'context': q.k['ctx'], 'representation': 'picture' if img else 'text', 'visualRequired': bool(img),
                         'structuralFingerprint': f"{q.k['obj']}|{q.k['ctx']}|{q.k['do']}", 'origin': 'CREATE NEW', 'parts': [{'part': p['l'], 'marks': p['m'], 'level': p['L'], 'minutes': round(p['m'] * s.min / tot, 2)} for p in q.parts]})
        head = f'paper: {s.id}\nsubject: {s.subject}\nset: {s.set}\nlevel: {s.level}\nstage: {s.stage}\nnumber: {s.num}\nminutes: {s.min}\nnote: {s.note}\n\n'
        open(os.path.join(PC2, 'papers', s.id + '.paper.txt'), 'w', encoding='utf-8').write(head + '\n'.join(out))
        json.dump({'paper': s.id, 'subject': s.subject, 'level': s.level, 'questions': meta}, open(os.path.join(PC2, 'meta', s.id + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        tmp = tempfile.mkdtemp(); atexit.register(shutil.rmtree, tmp, True); run = lambda *a: subprocess.run(a, capture_output=True, text=True, cwd=ROOT)
        if jobs: json.dump(jobs, open(tmp + '/j.json', 'w')); r = run('node', 'tools/pc_figs.mjs', tmp + '/j.json'); s.errs += r.stdout.split('\n')[:-1] + ([r.stderr[:300]] if r.stderr else [])
        r = run('node', 'content/private/pc2/check.cjs', f'content/private/pc2/papers/{s.id}.paper.txt'); print(r.stdout.strip()[-900:] + r.stderr[-400:])
        T = {}; [T.setdefault(k, []).append([a, w]) for k, a, w in s.cases]
        json.dump({s.id: T}, open(tmp + '/t.json', 'w')); r = run('node', 'content/private/pc2/helpers/cases.cjs', tmp + '/t.json'); print(r.stdout.strip()[-3500:] + r.stderr[-400:])
        pics = sum(bool(q.k['pic']) for q in s.qs); print(f'{s.id}: {len(s.qs)} questions, pictures in {pics} ({100 * pics // max(1, len(s.qs))} %)')
        for e in s.errs: print('ERROR', e)
        sys.exit(1) if s.errs or r.returncode else None
