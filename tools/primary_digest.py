#!/usr/bin/env python3
"""Compact review digest of a unit for Maths and Science Stages 1-6 (token-lean: reviewers and authors read this, never the raw JSON).
Per unit: objectives, the public Unit Test prompts (keys are sealed, not here), and per lesson its objectives, the reading
blocks that are new or changed since a base commit, and one line per Practice question: id | pool | type | flags | prompt || answer || worked answer.
Flags: N new since the base, E prompt edited since the base, F has a picture (kind). Only what learners see: reserve and the hidden More pool (Stages 3-5) are left out; Science listening / word items are only counted.
Usage: python3 tools/primary_digest.py <course ...> [--base <commit>] [--out <dir>]   (course = 1-6 Science, 11-16 Maths)
Writes <dir>/<unit>.md (default content/private/align/primary/digest)."""
import glob, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POOLS = ('req', 'prac', 'adv', 'more', 'ext', 'reserve')
cut = lambda t, n: (t if len(t) <= n else t[:n - 1] + '…')
one = lambda t: re.sub(r'\s+', ' ', str(t or '')).strip()


def answer(q):
    t = q.get('type')
    if q.get('options'): return ' / '.join(('*' if o.get('ok') else '') + one(o.get('t')) for o in q['options'] if isinstance(o, dict))
    if t in ('num', 'scale', 'steps'): return f"{q.get('answer')} {q.get('unit') if q.get('unit') not in (None, '×') else ''}".strip()
    if q.get('accept'): return ' | '.join(map(str, q['accept'][:3]))
    if q.get('model'): return cut(one(q['model'] if isinstance(q['model'], str) else ' ; '.join(map(str, q['model']))), 200)
    if q.get('pairs'): return ' ; '.join(f"{p.get('l')}→{p.get('r')}" for p in q['pairs'])
    if q.get('items'): return ' > '.join(map(str, q['items']))
    if q.get('rows') and t == 'grid': return ' ; '.join(f"{r.get('l')}→{','.join(r.get('a', []))}" for r in q['rows'])
    if q.get('blanks'): return one(q.get('text')) + ' :: ' + ' ; '.join('/'.join(b[:2]) if isinstance(b, list) else str(b) for b in q['blanks'])
    return cut(one(json.dumps({k: q[k] for k in ('answer', 'rows', 'plot', 'expr') if k in q}, ensure_ascii=False)), 160)


def extra(q):   # what the app shows with the prompt; without it a reviewer reports missing data (DIGEST-CTX-01)
    return ''.join(' {' + k + ': ' + cut(one(q[k] if isinstance(q[k], str) else json.dumps(q[k], ensure_ascii=False)), 220) + '}' for k in ('ctx', 'data', 'table', 'source') if q.get(k))


def block(b):
    parts = [one(b.get('t'))] + [one(x) for x in (b.get('p') or [])] + [one(x) for x in (b.get('li') or b.get('items') or []) if isinstance(x, str)]
    for k in ('q', 'a', 'steps', 'tip', 'note'):
        if isinstance(b.get(k), str): parts.append(one(b[k]))
        elif isinstance(b.get(k), list): parts += [one(x) for x in b[k] if isinstance(x, str)]
    return f"[{b.get('k')}{' +fig' if b.get('fig') else ''}] " + ' · '.join(p for p in parts if p)


def digest(path, base):
    U = json.load(open(path)); rel = os.path.relpath(path, ROOT)
    old = subprocess.run(['git', '-C', ROOT, 'show', f'{base}:{rel}'], capture_output=True, text=True).stdout if base else ''
    O = json.loads(old) if old else {'sections': []}
    oq = {q['id']: q for s in O['sections'] for p in POOLS for q in s.get(p, [])}
    ob = {s['id']: [json.dumps(b, sort_keys=True) for b in (s.get('lesson') or []) + (s.get('read') or [])] for s in O['sections']}
    out = [f"# {os.path.basename(path)[:-5]} · {U['unit']['title']}", 'Objectives: ' + ' ; '.join(f"{k} {v.get('code', '')} {one(v.get('t'))}" for k, v in (U.get('objectives') or {}).items())]
    for f in ('A', 'B'):
        out.append(f'## Unit Test {f} (public prompts, keys sealed)')
        for q in U.get('tests', {}).get(f, []):
            opts = ' / '.join(one(o.get('t') if isinstance(o, dict) else o) for o in q.get('options') or [])
            out.append(f"{q['id']} | {q['type']}{' F:' + q['fig'].get('kind', '') if isinstance(q.get('fig'), dict) else ''} | {q.get('obj', '')} | {one(q['prompt'])}{extra(q)}" + (f' || {opts}' if opts else ''))
    for s in U['sections']:
        out.append(f"## Lesson {s['id']} · {s['title']} · objs {','.join(s.get('objs') or [])}")
        blocks = (s.get('lesson') or []) + (s.get('read') or []); seen = set(ob.get(s['id'], []))
        out.append('Reading headings: ' + ' | '.join(f"{b.get('k')}:{one(b.get('t'))}" for b in blocks))
        for b in blocks:
            if base and json.dumps(b, sort_keys=True) not in seen: out.append('READING NEW/CHANGED ' + block(b))
        skipped = 0
        for p in POOLS:
            if p == 'reserve' or (p == 'more' and U['unit'].get('stage', 6) % 10 <= 5): continue   # never shown to learners (core.js hides More in Stages 1-5)
            for q in s.get(p) or []:
                if q.get('audio') or q.get('word') or q.get('type') == 'say': skipped += 1; continue
                o = oq.get(q['id']); fl = ('N' if base and o is None else '') + ('E' if o and o.get('prompt') != q.get('prompt') else '')
                fig = (' F:' + str(q['fig'].get('kind', ''))) if isinstance(q.get('fig'), dict) else (' F' if q.get('fig') or q.get('pic') else '')
                out.append(f"{q['id']} | {p} | {q['type']} | {q.get('obj', '')} {fl}{fig} | {one(q['prompt'])}{extra(q)} || {answer(q)} || {cut(one(q.get('reason')), 110)}")
        if skipped: out.append(f'({skipped} listening / word items not shown)')
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    a = sys.argv[1:]; base = a.pop(a.index('--base') + 1) if '--base' in a else None; out = a.pop(a.index('--out') + 1) if '--out' in a else os.path.join(ROOT, 'content/private/align/primary/digest')
    a = [x for x in a if not x.startswith('--')]; os.makedirs(out, exist_ok=True); total = 0
    for c in a:
        assert int(c) in (1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16), c
        for f in sorted(glob.glob(os.path.join(ROOT, 'web/content', f'stage{c}-unit*.json'))):
            t = digest(f, base); assert t.count('\n## Lesson') == len(json.load(open(f))['sections'])   # self-check: every lesson is in the digest
            open(os.path.join(out, os.path.basename(f)[:-5] + '.md'), 'w').write(t); total += len(t)
        print(f'course {c}: digests written')
    print(f'{total // 1024} KB in {out}')
