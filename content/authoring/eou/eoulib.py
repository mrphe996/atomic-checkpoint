"""Shared helpers for End of Unit Test author scripts (see BRIEF.md and BRIEF-primary.md).
P = a part, Q = a question, H = the harder ★ question that ends each section, write() = number, check and save papers + keys."""
import json, os, re
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../web/content/eou')


def P(l=None, q=None, a=None, m=1, **k):
    d = {'l': l, 'q': q, 'a': a, 'm': m, **k}
    return {x: y for x, y in d.items() if y is not None}


def Q(n, q, *parts, **k):
    return {'n': n, 'q': q, 'parts': list(parts), **k}


def H(n, q, *parts, **k):
    return Q(n, q, *parts, hard=True, **k)


def write(papers, marks=(38, 56), questions=(16, 24)):
    """papers: [(paper, key)]; question numbers given to Q/H are placeholders, unique per unit; the key uses the same placeholders."""
    os.makedirs(OUT, exist_ok=True)
    for paper, key in papers:
        i = 0; nk = {}
        for s in paper['sections']:
            assert s['qs'] and s['qs'][-1].get('hard') and sum(1 for q in s['qs'] if q.get('hard')) == 1, (paper['unit'], s['k'], 'each section ends with exactly one H() question')
            for q in s['qs']: i += 1; nk[str(i)] = key[str(q['n'])]; q['n'] = i
        assert len(nk) == len(key), (paper['unit'], 'a key entry has no question')
        parts = {(str(q['n']), p.get('l', '')): p['m'] for s in paper['sections'] for q in s['qs'] for p in q['parts']}
        keyparts = {(n, l) for n, d in nk.items() for l in d}
        assert set(parts) == keyparts, (paper['unit'], set(parts) ^ keyparts)
        total = sum(parts.values())
        assert marks[0] <= total <= marks[1] and questions[0] <= i <= questions[1], (paper['unit'], total, i)
        text = json.dumps(paper, ensure_ascii=False)
        assert not re.search(r'\bquestion \d', text), (paper['unit'], 'say "above", question numbers move')
        assert '✓' not in text
        json.dump(paper, open(f"{OUT}/{paper['unit']}.json", 'w'), ensure_ascii=False, separators=(',', ':'))
        json.dump({'unit': paper['unit'], 'answers': nk}, open(f"{OUT}/{paper['unit']}.key.json", 'w'), ensure_ascii=False, separators=(',', ':'))
        print(paper['unit'], i, 'questions', total, 'marks', len(paper['sections']), 'sections')
