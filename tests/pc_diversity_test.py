"""tools/pc_diversity.py must catch a number-only change, a name-only change and a family used 3 times, and pass different papers."""
import json, os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools')); import pc_diversity as D
def paper(pid, qs):
    return {'id': pid, 'items': [{'qn': i + 1, 'part': 'a', 'prompt': t, 'id': f'{pid}-q{i+1}a'} for i, t in enumerate(qs)]}
def meta(fams): return {'questions': [{'qn': i + 1, 'family': f.rstrip('!'), **({'repeatOk': 'new angle'} if f.endswith('!') else {}), 'thinkingSkill': 'S', 'questionFormat': 'F', 'solutionStrategy': f + ' steps', 'structuralFingerprint': f + '|x'} for i, f in enumerate(fams)]}
def run(papers):
    with tempfile.TemporaryDirectory() as d:
        D.DEMO, D.META, D.MEDIA = d, os.path.join(d, 'm'), d; os.makedirs(D.META)
        for pid, (qs, fams) in papers.items():
            json.dump(paper(pid, qs), open(os.path.join(d, pid + '.json'), 'w')); json.dump(meta(fams), open(os.path.join(D.META, pid + '.json'), 'w'))
        return D.main('zz8', os.path.join(d, 'r.md')), open(os.path.join(d, 'r.md')).read()
A = 'A school has 480 students and 35% of them travel by bus. How many students travel by bus each day?'
B = 'After a 20% discount a bicycle costs $144. Find the original price of the bicycle before the sale.'
C = 'Daniel says that a price increased by 20% and then decreased by 20% returns to its original value. Is he correct?'
rc, r = run({'zz8-a': ([A, B], ['P1', 'P2']), 'zz8-b': ([C, 'Kofi plots the points on a coordinate grid and joins them to make a square shape.'], ['P3', 'P4'])})
assert rc == 0, r
rc, r = run({'zz8-a': ([A], ['P1']), 'zz8-b': ([A.replace('480', '520').replace('35%', '40%')], ['P9'])})
assert rc == 1 and 'numerical' in r, r
rc, r = run({'zz8-a': ([C], ['P1']), 'zz8-b': ([C.replace('Daniel', 'Amira')], ['P9'])})
assert rc == 1 and 'context' in r, r
rc, r = run({'zz8-a': ([A], ['P1']), 'zz8-b': ([B], ['P1']), 'zz8-c': ([C], ['P1'])})
assert rc == 1 and 'family P1 used in 3 papers' in r, r
rc, r = run({'zz8-a': ([A], ['P1']), 'zz8-b': ([B], ['P1']), 'zz8-c': ([C], ['P1!'])})
assert 'family P1 used in' not in r, r   # a third use marked repeatOk is reported, not failed
print('pc_diversity: 5/5 cases ok')
