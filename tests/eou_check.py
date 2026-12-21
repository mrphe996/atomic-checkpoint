"""Static checks on every End of Unit Test paper in web/content/eou (run with no arguments).
EOU-PART-01: in a question with several parts, a part with no wording of its own must be told apart by its answer label
(as "(a) 60 =", "(b) 140 =") - two bare parts with the same label leave the learner guessing which task each one is.
EOU-QNUM-01: no "question <n>" in the text: papers are renumbered, say "above"."""
import json, os, re, sys
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web/content/eou'); bad = []
for f in sorted(os.listdir(W)):
    if not f.endswith('.json') or f.endswith('.key.json'): continue
    P = json.load(open(os.path.join(W, f)))
    if re.search(r'\bquestion \d', json.dumps(P, ensure_ascii=False)): bad.append(f'{f}: "question <n>" in the text')
    for s in P['sections']:
        for q in s['qs']:
            if len(q['parts']) < 2: continue
            bare = [p for p in q['parts'] if not p.get('q') and not any(p.get(k) for k in ('fig', 'table', 'ring', 'tf'))]
            labels = [json.dumps(p.get('a')) for p in bare]
            if len(labels) != len(set(labels)) or any(p.get('a') in (None, '=', 'Answer:') for p in bare):
                bad.append(f"{f} Q{q['n']}: part(s) {', '.join(p.get('l', '?') for p in bare)} have no question of their own")
def selftest():
    q = {'parts': [{'l': 'a', 'a': 't =', 'm': 2}, {'l': 'b', 'a': 't =', 'm': 1}]}; labels = [json.dumps(p.get('a')) for p in q['parts']]
    assert len(labels) != len(set(labels))
selftest()
print('\n'.join(bad) or 'eou papers: 0 problems'); sys.exit(1 if bad else 0)
