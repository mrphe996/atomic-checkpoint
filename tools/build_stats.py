"""Counts for the home page: lessons, questions, Unit Tests per course and in total, Progress Check and Checkpoint papers → web/content/stats.json.
Run after publishing content: python3 tools/build_stats.py"""
import json, os
D = 'web/content'
out, tot = {}, {'lessons': 0, 'questions': 0, 'tests': 0, 'pc': 0, 'cp': 0, 'courses': 0}
for g in [s + k for k in (0, 10, 20) for s in range(1, 10)]:
    f = f'{D}/stage{g}.json'
    if not os.path.exists(f): continue
    idx = json.load(open(f)); units = [u for u in idx.get('units', []) if u.get('ready')]
    if not units: continue
    les = qs = 0
    for u in units:
        try: d = json.load(open(f"{D}/{u['id']}.json"))
        except FileNotFoundError: continue
        for s in d.get('sections', []): les += 1; qs += sum(len(s.get(k) or []) for k in ('req', 'prac', 'adv', 'more', 'ext'))   # = PracticeLevels.POOLS (reserve is never shown)
    out[g] = {'units': len(units), 'lessons': les, 'questions': qs, 'tests': len(units)}
    tot['lessons'] += les; tot['questions'] += qs; tot['tests'] += len(units); tot['courses'] += 1
n = lambda f: len(json.load(open(f'{D}/{f}')))
tot['pc'], tot['cp'] = n('pc-papers.json') + n('pcp/index.json'), n('cp-papers.json')   # Progress Check (exam room and print) and Checkpoint
json.dump({'courses': out, 'total': tot}, open(f'{D}/stats.json', 'w'), separators=(',', ':'))
print(tot)
