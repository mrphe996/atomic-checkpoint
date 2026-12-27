#!/usr/bin/env python3
"""Films that name another lesson (review of 27 Dec 2026): 81 films were made for an older lesson list and say its numbers, and 33 of them, all English, are the film of another topic.
The film is not changed. `lv.cover` tells the player where to begin (after the greeting that says the other number) and where to end (before "Now practice lesson …"); the player lays the
name of this lesson over the one in the picture. of: the topic of the film when it is another one; the player says so and opens the film with the words of the lesson.
gram: English Stages 4-5, where the film was chosen for its grammar, which is the grammar of the lesson (in Stage 2 it is not).
old: a film with the blue bar of the first series. Found by the words of the film itself: python3 tools/film_cover.py [--check]"""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
norm = lambda t: re.sub(r'[^a-z0-9]+', ' ', t.lower().replace('’', "'").replace("'", '')).strip()
dump = lambda d, s: re.sub(r'(\d)e-0(\d)(?=[,\]}])', r'\1e-\2', json.dumps(d, ensure_ascii=False, separators=s))


def cover(s, stage):
    C = (s.get('lv') or {}).get('captions') or []
    for i, (t, w) in enumerate(C[:12]):
        m = re.search(r'\blesson (\d+\.\d+): (.+)', w, re.I) or re.search(r'In this lesson: (.+)', w)
        if not m: continue
        of, old = m[m.lastindex].strip().rstrip('.'), m.lastindex == 1
        if norm(of) == norm(s['title']) and (old or m[1] == s['id']) or not old and m[1] == s['id']: return None
        nxt = next(j for j in range(i + 1, len(C)) if not old or C[j][1].startswith('Here are some new words'))
        last = re.search(r'practice lesson (\d+\.\d+)', C[-1][1]); end = C[-1][0] - 0.1 if last and last[1] != s['id'] else s['lv']['dur']
        assert t + 1 < C[nxt][0] < end - 60, (s['id'], t, C[nxt], end)
        # + 0.03: the first picture without the line of the greeting; the voice begins 0.08 s after its line
        ch = [c[1] for c in s['lv'].get('chapters') or []]; gram = [b for a, b in zip(ch, ch[1:]) if a.startswith('Read along')]
        return {**({'of': of} if stage > 20 else {}), **({'gram': gram[0]} if stage > 23 else {}), 'from': round(C[nxt][0] + 0.03, 2), 'to': round(end, 2), **({'old': True} if old else {})}


if __name__ == '__main__':
    bad, n, words = 0, 0, 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'web/content/stage*-unit*.json'))):
        raw = open(f, encoding='utf8').read(); d = json.loads(raw)
        for s in d['sections']:
            c = cover(s, int(re.search(r'stage(\d+)', f)[1])); n += bool(c); words += bool(c and c.get('of'))
            if c: s['lv']['cover'] = c
            elif s.get('lv'): s['lv'].pop('cover', None)
        if d != json.loads(raw):
            sep = next(x for x in [(',', ':'), (', ', ': ')] if raw.rstrip('\n') == dump(json.loads(raw), x)); bad += 1
            if '--check' not in sys.argv: open(f, 'w', encoding='utf8').write(dump(d, sep) + ('\n' if raw.endswith('\n') else ''))
    print(f'{n} films with the name of another lesson, {words} of another topic; {bad} files', 'to change' if '--check' in sys.argv else 'changed'); sys.exit(bool(bad) and '--check' in sys.argv)
