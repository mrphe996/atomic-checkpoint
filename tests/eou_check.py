"""Static checks on every End of Unit Test paper in web/content/eou (run with no arguments).
EOU-PART-01: in a question with several parts, a part with no wording of its own must be told apart by its answer label
(as "(a) 60 =", "(b) 140 =") - two bare parts with the same label leave the learner guessing which task each one is.
EOU-QNUM-01: no "question <n>" in the text: papers are renumbered, say "above"."""
import json, os, re, sys
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web/content/eou'); bad = []
C = os.path.join(W, '..')
nums = lambda t: set(re.findall(r'\d+(?:\.\d+)?', t)); words = lambda t: set(re.findall(r'[a-z]{3,}', t.lower()))
def copied(a, b, sci=False):   # same numbers (2+) and at least 70% of the shorter text's words; Science questions without numbers: nearly the same words
    na, nb = nums(a), nums(b); wa, wb = words(a), words(b)
    if sci and not na and not nb: return min(len(wa), len(wb)) >= 6 and len(wa & wb) / len(wa | wb) >= 0.75
    return len(na) >= 2 and na == nb and wa and wb and len(wa & wb) / min(len(wa), len(wb)) >= 0.7
for f in sorted(os.listdir(W)):
    if not f.endswith('.json') or f.endswith('.key.json'): continue
    P = json.load(open(os.path.join(W, f)))
    if re.search(r'\bquestion \d', json.dumps(P, ensure_ascii=False)): bad.append(f'{f}: "question <n>" in the text')
    U = json.load(open(os.path.join(C, f)))
    src = [x['prompt'] for x in U['tests']['A'] + U['tests']['B']] + [x.get('prompt', '') for sec in U['sections'] for k in ('req', 'prac', 'adv', 'ext', 'more') for x in sec.get(k, [])]
    for s in P['sections']:
        for q in s['qs']:
            for t in [' '.join(filter(None, [q.get('q'), p.get('q')])) for p in q['parts']]:
                hit = next((x for x in src if copied(t, x, re.match(r'stage\d-', f))), None)
                if hit: bad.append(f"{f} Q{q['n']}: too close to a unit item: {hit[:70]!r}")
            if len(q['parts']) < 2: continue
            bare = [p for p in q['parts'] if not p.get('q') and not any(p.get(k) for k in ('fig', 'table', 'ring', 'tf', 'order', 'match'))]
            labels = [json.dumps(p.get('a')) for p in bare]
            if len(labels) != len(set(labels)) or any(p.get('a') in (None, '=', 'Answer:') for p in bare):
                bad.append(f"{f} Q{q['n']}: part(s) {', '.join(p.get('l', '?') for p in bare)} have no question of their own")
def selftest():
    assert copied('A bus leaves every 15 minutes and another every 25 minutes.', 'One bus leaves every 15 minutes, another every 25 minutes.') and not copied('Work out 3 + 4.', 'Work out 5 + 6.')
    assert copied('Which part of a plant takes in water from the soil?', 'Which part of the plant takes in water from soil?', True) and not copied('Why does the shadow move?', 'Why does the ice melt?', True)
    q = {'parts': [{'l': 'a', 'a': 't =', 'm': 2}, {'l': 'b', 'a': 't =', 'm': 1}]}; labels = [json.dumps(p.get('a')) for p in q['parts']]
    assert len(labels) != len(set(labels))
selftest()
print('\n'.join(bad) or 'eou papers: 0 problems'); sys.exit(1 if bad else 0)
