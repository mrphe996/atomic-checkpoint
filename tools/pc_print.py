"""Check Progress papers to print (Stages 1-2, owner 22 Dec): a short script makes the paper, its separate answer key and the pictures.

    from pc_print import *
    P = Paper('mat2-p1')
    P.q('Look at the blocks.', part(1, 'How many blocks are there?', '47'), pic=draw(...), alt='...')
    P.save()

part(marks, prompt, answer, note='', a='Answer:', unit='', lines=0, ring=[...], ringAll=False, match=(left, right), order=[...], none=True): how the child answers: a line (a=), write-on
lines, a ring around words, a line from each left thing to a right one (left: words or fig(...)), numbers in boxes, or none (draws on the picture)."""
import json, os, re, subprocess, sys, tempfile
from pc_fast import *
import camday_draw
WEB = os.path.join(ROOT, 'web'); OUT = os.path.join(WEB, 'content/pcp'); MARKS, MIN = 20, 30


def part(m, prompt, key, note='', a='Answer:', unit='', lines=0, ring=None, ringAll=False, match=None, order=None, none=False):
    p = {'m': m, 'q': prompt}
    if ring: p['ring'] = ring; p['ringAll'] = ringAll
    elif match: p['match'] = {'l': match[0], 'r': match[1]}
    elif order: p['order'] = order
    elif lines: p['lines'] = lines
    elif not none: p['a'] = a; p.update({'unit': unit} if unit else {})
    return p, {'a': str(key), 'note': note}


class Paper:
    def __init__(s, pid, minutes=MIN):
        m = re.fullmatch(r'(mat|sci)([12])-p(\d+)', pid); s.id = pid; s.stage = int(m[2]) + (10 if m[1] == 'mat' else 0); s.num = int(m[3]); s.minutes = minutes; s.qs, s.key, s.jobs, s.errs = [], {}, [], []
        s.med = os.path.join(WEB, 'media/papers', pid); os.makedirs(s.med, exist_ok=True); os.makedirs(OUT, exist_ok=True)

    def pic(s, name, d):
        if isinstance(d, dict): s.jobs.append({'file': os.path.join(s.med, f'v2-{name}.svg'), 'fig': d})
        else: camday_draw.svg(name, d[1], d[2], d[3], s.med)
        return f'v2-{name}.svg'   # the prefix camday_draw.svg writes

    def q(s, lead, *parts, pic=None, alt='', hard=False):
        n = len(s.qs) + 1; q = {'n': n, 'q': lead, 'parts': []}; s.key[n] = {}
        if pic: q['img'] = s.pic(f'q{n}', pic); q['alt'] = alt or s.errs.append(f'Q{n}: alt missing') or ''
        if hard: q['hard'] = True
        for i, (p, k) in enumerate(parts):
            l = 'abcdef'[i] if len(parts) > 1 else ''; p = ({'l': l} if l else {}) | p
            if 'match' in p: p['match']['l'] = [x if isinstance(x, str) else {'img': s.pic(f'q{n}{l}-{j + 1}', x)} for j, x in enumerate(p['match']['l'])]
            q['parts'].append(p); s.key[n][l] = k
            if not k['a']: s.errs.append(f'Q{n}{l}: no answer')
        for t in [lead] + [p['q'] for p in q['parts']]:
            for x in re.split(r'(?<=[.!?])\s+|\n', t):
                if len(x.split()) > 10: s.errs.append(f'Q{n}: more than 10 words: "{x}"')
        s.qs.append(q)

    def save(s):
        tot = sum(p['m'] for q in s.qs for p in q['parts'])
        if tot != MARKS: s.errs.append(f'{tot} marks, not {MARKS}')
        d = {'id': s.id, 'course': s.stage, 'subject': 'Mathematics' if s.stage > 10 else 'Science', 'number': s.num, 'level': 'normal' if s.num <= 5 else 'hard', 'minutes': s.minutes, 'max': tot, 'sections': [{'k': '', 'title': '', 'qs': s.qs}]}
        w = lambda f, x: open(os.path.join(OUT, f), 'w', encoding='utf-8').write(json.dumps(x, ensure_ascii=False) + '\n')
        w(s.id + '.json', d); w(s.id + '.key.json', {'id': s.id, 'answers': s.key})
        if s.jobs:
            j = os.path.join(tempfile.mkdtemp(), 'j.json'); json.dump(s.jobs, open(j, 'w')); r = subprocess.run(['node', 'tools/pc_figs.mjs', j], capture_output=True, text=True, cwd=ROOT); s.errs += r.stdout.split('\n')[:-1] + ([r.stderr[:300]] if r.stderr else [])
        for f in s.jobs:   # one icon to match: only the icon and its word, not the wide card
            if re.search(r'-\d\.svg$', f['file']): t = open(f['file'], encoding='utf-8').read(); open(f['file'], 'w', encoding='utf-8').write(re.sub(r'width="\d+" height="\d+" viewBox="[^"]+"', 'width="400" height="400" viewBox="150 75 180 180"', t, count=1))
        ids = sorted((f[:-5] for f in os.listdir(OUT) if re.fullmatch(r'\w+-p\d+\.json', f)), key=lambda x: (x[:4], int(x.split('-p')[1])))
        w('index.json', [{k: v for k, v in json.load(open(os.path.join(OUT, i + '.json'))).items() if k != 'sections'} for i in ids])
        print(f'{s.id}: {len(s.qs)} questions, {tot} marks, pictures in {sum("img" in q for q in s.qs)}'); [print('ERROR', e) for e in s.errs]; sys.exit(1 if s.errs else 0)
