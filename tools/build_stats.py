"""Counts for the home page: lessons, questions, Unit Tests and Checkpoint papers per course and in total → web/content/stats.json.
Run after publishing content: python3 tools/build_stats.py"""
import json, os
D = 'web/content'
out, tot = {}, {'lessons': 0, 'questions': 0, 'tests': 0, 'cp_primary': 0, 'cp_secondary': 0, 'final_primary': 0, 'final_secondary': 0, 'courses': 0}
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
    cp = len((idx.get('cp') or {}).get('papers') or [])
    out[g] = {'units': len(units), 'lessons': les, 'questions': qs, 'tests': len(units), 'cp': cp}
    tot['lessons'] += les; tot['questions'] += qs; tot['tests'] += len(units); tot['courses'] += 1
    fp = (idx.get('final') or {}).get('papers') or 0; fp = fp if isinstance(fp, int) else len(fp)
    pri = 1 <= g % 10 <= 6; tot['cp_primary' if pri else 'cp_secondary'] += cp; tot['final_primary' if pri else 'final_secondary'] += fp
json.dump({'courses': out, 'total': tot}, open(f'{D}/stats.json', 'w'), separators=(',', ':'))
print(tot)
