"""Primary Science Stages 3-6: two reasoning questions in the Core of every lesson (same pattern as tools/science_samples.py).
Reads content/authoring/science_primary_reasoning/s{3,4,5,6}.txt. For each lesson the two new questions take places 7 and 8 of Core;
two language questions move to the end of Practice with their recording, their id and the learner's history. In Stages 3-4 these are the
two "missing word" questions (r07, r08), whose words Core still checks; in Stages 5-6 one listening and one say-the-word question,
chosen so that Core keeps as many of the lesson's words as it can. The worksheet does not change (questions with a recording are never on it).
Run: python3 tools/science_reasoning.py [--check]   (safe to run again; --check changes nothing)

File format   @ file lesson objective | ? skill | prompt | T type (mcq if missing) | D head;head | row;row | H hint | R reason
  = right answer | feedback | picture     - wrong answer | feedback | picture
  A number | unit | units,offered   E wrong number | feedback     K point | regex | regex   M model answer
  + / x  sample answers for the marker (right / wrong), used by tests/science-reasoning.test.mjs, not stored in the lesson"""
import json, os, re, sys
HERE = os.path.dirname(__file__)
ROOT = os.path.join(HERE, '..', 'web', 'content')
SRC = os.path.join(HERE, '..', 'content', 'authoring', 'science_primary_reasoning')
THINK = '💡 Think'
sys.path.insert(0, os.path.join(HERE, '..', 'content', 'authoring')); from film_why import PRACTICE, follow   # the three sentences after a typed explanation

def num(x):
    f = float(x); return int(f) if f == int(f) else f

def parse(path):
    lessons, L, q = [], None, None
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if not line.strip(): continue
        k, body = line[0], line[1:].strip(); c = [x.strip() for x in body.split(' | ')] if k != 'K' else [x.strip() for x in re.split(r' \| ', body)]
        if k == '@':
            f, sid, obj = body.split(); L = {'file': f, 'sid': sid, 'obj': obj, 'new': []}; lessons.append(L)
        elif k == '?':
            q = {'type': 'mcq', 'diff': 'M', 'obj': L['obj'], 'skill': c[0], 'tag': THINK, 'prompt': c[1]}; q['_t'] = {'ok': [], 'no': []}; L['new'].append(q)
        elif k == 'T': q['type'] = body
        elif k == 'D': q['data'] = {'head': [x.strip() for x in c[0].split(';')], 'rows': [[x.strip() for x in r.split(';')] for r in c[1:]]}
        elif k == 'H': q['hint'] = body
        elif k == 'R': q['reason'] = body
        elif k in '=-':
            c = [x.strip() for x in body.split('|')]; o = {'t': c[0], 'ok': k == '=', 'fb': c[1]}
            if len(c) > 2 and c[2]: o['e'] = c[2]
            q.setdefault('options', []).append(o)
        elif k == 'A':
            c = [x.strip() for x in body.split('|')]; q['answer'] = num(c[0])
            if c[1]: q['unit'] = c[1]; q['units'] = c[2].split(',')
            else: q['unit'] = '×'; q['units'] = ['×']; q['bare'] = True   # a plain number: no unit menu
            q['tol'] = 0; q['errs'] = []
        elif k == 'E': q['errs'].append({'v': num(c[0]), 'fb': c[1]})
        elif k == 'K': q.setdefault('rubric', []).append({'pt': c[0], 'kw': c[1:]}); q['need'] = len(q['rubric'])
        elif k == 'M': q['model'] = body
        elif k == '+': q['_t']['ok'].append(body)
        elif k == 'x': q['_t']['no'].append(body)
        else: raise SystemExit(f'{path}:{n}: {line[:60]}')
    return lessons

def word(q, vocab):
    if q['type'] == 'say': return q['word']
    if q['type'] == 'short': return q['accept'][0]
    return next(o['t'] for o in q['options'] if o['ok'])

def choose(s):
    r = s['req']
    if not any(q['type'] == 'say' for q in r): return [r[6]['id'], r[7]['id']]
    w = {q['id']: word(q, s) for q in r}; best = None
    for a in [q for q in r if q['type'] == 'mcq' and q['skill'] == 'Listening']:
        for b in [q for q in r if q['type'] == 'say']:
            kept = len({v for i, v in w.items() if i not in (a['id'], b['id'])})
            if best is None or kept > best[0]: best = (kept, [a['id'], b['id']])
    # the words the sample lessons move are the first listening and the last say question; keep that when nothing is lost by it
    a = next(q for q in r if q['type'] == 'mcq' and q['skill'] == 'Listening'); b = [q for q in r if q['type'] == 'say'][-1]
    if len({v for i, v in w.items() if i not in (a['id'], b['id'])}) == best[0]: return [a['id'], b['id']]
    return best[1]

def main():
    check = '--check' in sys.argv; changed = 0; done = 0
    for st in (3, 4, 5, 6):
        for L in parse(os.path.join(SRC, f's{st}.txt')):
            p = os.path.join(ROOT, L['file'] + '.json'); raw = open(p, encoding='utf-8').read(); d = json.loads(raw)
            s = next(x for x in d['sections'] if x['id'] == L['sid']); pre = re.match(r'(p\du\d+s\d+)r', s['req'][0]['id']).group(1)
            assert len(L['new']) == 2, L; assert L['obj'] in s['objs'], (L['file'], L['sid'], s['objs'])
            new = [{'id': f'{pre}r{9 + i:02d}', **{k: v for k, v in q.items() if k != '_t'}} for i, q in enumerate(L['new'])]; ids = {q['id'] for q in new}
            for q in new:
                if q['id'] in PRACTICE: q['follow'] = follow(q['id'])
            if not ids & {q['id'] for q in s['req']}:
                out = choose(s); moved = [q for q in s['req'] if q['id'] in out]
                s['req'] = [q for q in s['req'] if q['id'] not in out] + new; s['prac'] += moved
            else: s['req'] = [q for q in s['req'] if q['id'] not in ids] + new
            assert len(s['req']) == 8, (L['file'], L['sid'], len(s['req']))
            spaced = raw[:200].count('": ') > 0
            txt = json.dumps(d, ensure_ascii=False, separators=(', ', ': ') if spaced else (',', ':')) + ('\n' if raw.endswith('\n') else '')
            if txt != raw:
                changed += 1
                if not check: open(p, 'w', encoding='utf-8').write(txt)
            done += 1
    print(done, 'lessons,', changed, 'would change' if check else 'written')
    if check and changed: sys.exit(1)

if __name__ == '__main__': main()
