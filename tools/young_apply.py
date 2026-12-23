#!/usr/bin/env python3
"""Maths and Science Stages 1-2: put rewritten one-tap questions into Practice and the Unit Tests (courses 1, 2, 11, 12).
Usage: python3 tools/young_apply.py [--check] <out.jsonl ...>
One line per question: {"id": "y1u01s1a02", "q": "Which one can grow?", "o": ["*a kitten @kitten", "a teddy @teddy"], "r": "A kitten eats and grows.", "fig": {...} or "pic": "@tree", "obj": "O1"}
* = the right answer, @name = its CamDay drawing (all answers of a question or none). The kit adds the tap card, the feedback, the level and a fixed random order of the answers.
A Unit Test question loses its answer in web/content; the full question goes to content/private/align/primary12/ut-keys.json, to be loaded on the server.
Refuses: an unknown id, no or two right answers, long sentences, an unknown drawing or figure, a kind of question the lesson already has, a Unit Test question that repeats Practice."""
import collections, glob, json, os, random, re, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); KEYS = os.path.join(ROOT, 'content/private/align/primary12/ut-keys.json')
NAMES = set('ana ben sam noor leo mia tom ali mai minh lan nam lily omar zara max ella eva jack kai linh huy binh nina dan amy lucy hana tuan sofia ravi maya yusuf aisha chen lee anna adam sara emma noah liam kim'.split())
THINGS = set('apple ball star duck car kite book cake hat dog cat bird flower cup fish balloon teddy tree sock shoe egg banana pear lemon orange butterfly butterflie ladybird rabbit frog pencil sweet toy coin bee doll robot train bus worm ribbon spoon'.split())
FIGS = {'emojis', 'tenframe', 'numline', 'shape', 'pie', 'ctable', 'venn', 'clock', 'barchart', 'thermometer', 'spinner', 'scene'}
LIM = {1: (10, 24, 6), 2: (12, 30, 8)}   # stage: most words in a sentence, in the question, in an answer


def sig(t):   # the kind of a question: its words without names, things and numbers
    t = re.sub(r'^\* advanced\.\s*', '', t.lower()); return ' '.join('N' if x in NAMES else 'T' if x.rstrip('s') in THINGS or x in THINGS else '#' if x[0].isdigit() else x for x in re.findall(r"[a-z']+|\d+(?:\.\d+)?|[^\sa-z\d]", t))
def right(q): return next((o['t'] for o in q['options'] if o.get('ok')), '').lower()
def nums(t): return ' '.join(re.findall(r'\d+', t))
def words(t): return len(re.findall(r"[A-Za-z][\w’'-]*", re.sub(r'@\w+', '', t)))


def problems(e, stage, art):
    p = []; o = e.get('o') or []; q = str(e.get('q') or ''); s, w, a = LIM[stage]
    if sum(x.startswith('*') for x in o) != 1 or not 2 <= len(o) <= 4: p.append('2 to 4 answers, exactly one with *')
    t = [re.sub(r'\s*@\w+$', '', x.lstrip('*')).strip() for x in o]
    if len(set(x.lower() for x in t)) != len(o) or not all(t): p.append('two answers are the same, or one is empty')
    pics = [re.search(r'@(\w+)$', x) for x in o]
    if any(pics) and not all(pics): p.append('a drawing on some answers only: all of them or none')
    for n in re.findall(r'@([a-z]\w*)', json.dumps(e)):
        if n not in art: p.append(f'no drawing @{n}')
    if any(words(x) > a for x in t): p.append(f'an answer of more than {a} words')
    if words(q) > w or any(words(x) > s for x in re.split(r'(?<=[.!?:])\s+', q)): p.append(f'more than {s} words in a sentence or {w} in the question')
    if len(q) < 8 or 'Advanced' in q or re.search('[\U0001F000-\U0001FAFF]', json.dumps(e, ensure_ascii=False)): p.append('question missing, "Advanced" typed, or an emoji')
    if not str(e.get('r') or '').strip(): p.append('r (the reason) is empty')
    if e.get('fig') and (e['fig'].get('kind') not in FIGS or e.get('pic')): p.append(f"fig kind {e['fig'].get('kind')} (allowed: {', '.join(sorted(FIGS))}), or fig and pic together")
    return p


def main(args):
    check = '--check' in args; where, U = {}, {}
    art = set(open(os.path.join(ROOT, 'content/private/pc2/print/art.txt')).read().split())
    for c in (1, 2, 11, 12):
        for f in glob.glob(os.path.join(ROOT, f'web/content/stage{c}-unit*.json')):
            raw = open(f).read(); U[f] = (raw, json.loads(raw))
            for s in U[f][1]['sections']:
                for k in ('req', 'prac', 'adv'):
                    for i, q in enumerate(s[k]): where[q['id']] = (f, s, k, i)
            for k in 'AB':
                for i, q in enumerate(U[f][1]['tests'][k]): where[q['id']] = (f, U[f][1]['tests'], k, i)
    bad = []; new = {}; figs = []; drawn = 0; keys = {k['id']: k for k in json.load(open(KEYS))} if os.path.exists(KEYS) else {}
    for a in [x for x in args if not x.startswith('--')]:
        for n, line in enumerate(open(a, encoding='utf-8'), 1):
            if not line.strip(): continue
            try: e = json.loads(line)
            except ValueError as x: bad.append(f'{a}:{n}: not JSON ({x})'); continue
            i = e.get('id')
            if i not in where: bad.append(f'{a}:{n}: unknown id {i}'); continue
            if 'q' not in e:   # only drawings for a question that stays: {"id": .., "pic": "@tree"}, {"id": .., "e": {"a toy car": "@car", ..}} (every answer) or {"id": .., "fig": {..}}
                f, box, k, at = where[i]; q = box[k][at]; t = {o['t'] for o in q['options']}
                if any(x[1:] not in art for x in [e.get('pic', '@x')[0:]] * ('pic' in e) + list(e.get('e', {}).values())) or 'e' in e and set(e['e']) != t or q.get('fig') or q.get('pic') or e.get('fig') and e['fig'].get('kind') not in FIGS or len({'pic', 'e', 'fig'} & set(e)) != 1:
                    bad.append(f'{i}: one of pic, fig or e (a drawing for every answer: {sorted(t)}); the question may not have a picture already'); continue
                for z in [q] + ([keys[i]] if i in keys else []):
                    if 'e' in e: [o.__setitem__('e', e['e'][o['t']]) for o in z['options']]
                    else: z.update({x: e[x] for x in ('pic', 'fig') if x in e}, **({'skill': 'Figure'} if e.get('fig') else {}))
                if e.get('fig'): figs.append((i, e['fig']))
                drawn += 1; continue
            f, box, k, at = where[i]; old = box[k][at]; test = k in 'AB'; stage = U[f][1]['unit']['stage'] % 10; pr = problems(e, stage, art)
            if e.get('obj', old['obj']) not in (U[f][1]['objectives'] if test else box['objs']): pr.append(f"obj {e.get('obj')} is not in the {'unit' if test else 'lesson'}")
            if pr: bad.append(f'{i}: ' + '; '.join(pr)); continue
            o = []
            for x in e['o']:
                m = re.fullmatch(r'(\*?)(.*?)\s*(@\w+)?', x); o.append({'t': m[2], 'ok': bool(m[1]), 'fb': 'Correct.' if m[1] else e['r'], **({'e': m[3]} if m[3] else {})})
            random.Random(i).shuffle(o); show = e['q'].strip()
            q = {'id': i, 'type': 'mcq', 'prompt': ('* Advanced. ' if k == 'adv' else '') + show, 'diff': 'H' if k == 'adv' else old['diff'], 'obj': e.get('obj', old['obj']), 'skill': 'Figure' if e.get('fig') else 'Reasoning', 'reason': e['r'].strip(),
                 **({'fig': e['fig']} if e.get('fig') else {}), **({'pic': e['pic']} if e.get('pic') else {}), 'options': o, 'tap': {'part': 'look', 'show': show}}
            if test: q.update(pts=old['pts']); keys[i] = q; q = {x: y for x, y in q.items() if x != 'reason'}; q['options'] = [{x: y for x, y in z.items() if x in ('t', 'e')} for z in o]
            else: q['origin'] = 'CREATE_NEW' if old.get('origin') == 'CREATE_NEW' else 'IMPROVE'
            if e.get('fig'): figs.append((i, e['fig']))
            box[k][at] = q; new[i] = e
    for f, (_, u) in U.items():   # the whole unit as it will be: no kind of question too often, no test question that repeats Practice
        P = collections.defaultdict(set)
        for s in u['sections']:
            seen = collections.defaultdict(list)
            for k in ('req', 'prac', 'adv'):
                for q in s[k]: g = sig(q['prompt']); seen[g].append((q['id'], k)); P[g].add((right(q), nums(q['prompt']), json.dumps(q.get('fig'), sort_keys=True)))
            c = [q['id'] for k in ('req', 'prac', 'adv') for q in s[k] if q['id'] in new and 'says:' in q['prompt']]
            if len(c) > 1: bad.append(f"{', '.join(c)}: more than one new \"… says: … Is … right?\" in lesson {s['id']}")
            for g, x in seen.items():
                if any(i in new for i, _ in x) and (len(x) > 2 or any(k == 'adv' and i in new for i, k in x) and len(x) > 1): bad.append(f"{', '.join(i for i, _ in x)}: the same kind of question in lesson {s['id']} ({g[:60]})")
        for t in 'AB':
            yes = 0
            for q in u['tests'][t]:
                yes += {o['t'] for o in q['options']} == {'Yes', 'No'}
                if q['id'] in new and any(r == right(keys[q['id']]) and n == nums(q['prompt']) for r, n, _ in P[sig(q['prompt'])]): bad.append(f"{q['id']}: repeats a Practice question of the unit")
            if yes > 5 and any(q['id'] in new for q in u['tests'][t]): bad.append(f"{os.path.basename(f)} paper {t}: {yes} Yes / No questions (5 at most)")
    if figs:   # every new figure is drawn once
        d = tempfile.mkdtemp(); j = os.path.join(d, 'j.json'); json.dump([{'file': os.path.join(d, i + '.svg'), 'fig': f} for i, f in figs], open(j, 'w'))
        r = subprocess.run(['node', 'tools/pc_figs.mjs', j], capture_output=True, text=True, cwd=ROOT); bad += [x for x in (r.stdout + r.stderr).split('\n') if x.strip()][:20]
    for x in bad: print(x)
    print(f'{len(bad)} problems, {len(new)} questions, {drawn} given a picture' + (' (check only)' if check else ''))
    if bad or check: return 1 if bad else 0
    for f, (raw, u) in U.items():
        t = json.dumps(u, ensure_ascii='\\u' in raw[:5000], separators=(', ', ': ') if '": ' in raw[:300] else (',', ':'))
        if t != raw: open(f, 'w').write(t)
    json.dump(list(keys.values()), open(KEYS, 'w'), ensure_ascii=False, indent=1); print(len(keys), 'Unit Test questions with keys in', os.path.relpath(KEYS, ROOT)); return 0


def selftest():
    art = {'cat', 'teddy'}; e = {'id': 'x', 'q': 'Which one can grow?', 'o': ['*a cat @cat', 'a teddy @teddy'], 'r': 'A cat grows.'}
    assert not problems(e, 1, art) and problems({**e, 'o': ['a cat', 'a teddy']}, 1, art) and problems({**e, 'o': ['*a cat @cat', 'a teddy']}, 1, art) and problems({**e, 'o': ['*a cat @cow', 'a teddy @teddy']}, 1, art)
    assert problems({**e, 'q': 'Which one of all these many different things on the big table can grow?'}, 1, art) and sig('* Advanced. Ana has 5 cakes.') == sig('Ben has 7 cars.')


if __name__ == '__main__': selftest(); sys.exit(main(sys.argv[1:]))
