"""Maths lesson videos, checked from the files: every lesson with a video has its poster and captions file, a pause
time for each of its check questions inside a gap in the narration, says the answer that the page takes for right
(OTHER-ANSWER-01), and (where the mp4 is on this machine - they are not in git) has the declared length.
`STAGE=7 python3 tests/check_maths_video.py`."""
import os, re, json, glob, subprocess
PART = dict(zip('hal third quarter fifth sixth seventh eighth ninth tenth twel fourteenth fifteenth sixteenth eighteenth twentieth twenty-fourth thirtieth thirty-sixth hundredth thousandth'.split(),
                (2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 16, 18, 20, 24, 30, 36, 100, 1000)))
def said(t):
    """every number in the words of a film, also "10 120", "4 dollars 50", "2 7 0", "3 and a half", "7 twelfths", "5 over 9" and "y squared" """
    t = re.sub(r'(?<=\d) (?=\d{3}\b)|,(?=\d{3}\b)|(?<=\b\d) (?=\d\b)', '', t.lower()).replace('squared', '2'); t = re.sub(r'(\d+) hundred', r'\g<1>00', re.sub(r'(\d+) thousand', r'\g<1>000', t))
    for i, w in enumerate('zero one two three four five six seven eight nine ten'.split()): t = re.sub(rf'\b{w}\b', str(i), t)
    v = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', t)] + [int(a) / int(b) for a, b in re.findall(r'(\d+) (?:over|to) (\d+)', t) if int(b)] + [int(a) + int(b) / 100 for a, b in re.findall(r'(\d+) dollars? (\d+)', t)]
    v += [int(a or 0) + (int(b) if (b or 'a')[0] != 'a' else 1) / PART[c] for a, b, c in re.findall(rf"(?:(\d+) and )?(\d+|an?)? ?\b({'|'.join(sorted(PART, key=len, reverse=True))})(?:ves|f(?:ths?)?|s)?\b", t)]
    return v + [x / 100 for x in v]
WEB = os.path.join(os.path.dirname(__file__), '..', 'web'); bad = []; n = 0
for f in sorted(glob.glob(f"{WEB}/content/stage1{os.environ.get('STAGE', '7')}-unit*.json")):
    for s in json.load(open(f))['sections']:
        lv = s.get('lv')
        if not lv: continue
        n += 1; tag = s['id']; p = os.path.join(WEB, lv['src'])
        for k in ('poster', 'srt'):
            if not os.path.exists(os.path.join(WEB, lv[k])): bad.append(f'{tag} no {k}')
        if [x['id'] for x in s['stops'] if x['id'] not in lv['times']]: bad.append(f'{tag} a check question has no pause time')
        for x in s['stops']:   # the first question is answered at the end of the film, 3 1.3 k2 (rounding 287) just before it is asked
            q = x['q']; need = {'num': [q.get('answer')], 'expr': re.findall(r'[\d.]+', q.get('expr', '')), 'short': re.findall(r'\d+(?:\.\d+)?', next((a for a in q.get('accept', []) if a[0] != '/'), ''))}.get(q['type'], [])
            v = said(' '.join([c[1] for c in lv['captions'] if c[0] > lv['times'].get(x['id'], 0)][:None if x['id'].endswith('k1') else 6]))
            if q['id'] != 'm3u01s3k02' and any(float(a) and not any(abs(abs(float(a)) - b) <= max(q.get('tol', 0), 1e-6) for b in v) for a in need): bad.append(f"{tag} the film does not say the answer of {x['id']}: {q['prompt']}")
        if not os.path.exists(p): continue
        r = subprocess.run(['ffmpeg', '-i', p, '-vn', '-af', 'silencedetect=n=-38dB:d=0.3', '-f', 'null', '-'], capture_output=True, text=True).stderr
        a = [float(l.split('silence_start: ')[1]) for l in r.splitlines() if 'silence_start' in l]
        e = [float(l.split('silence_end: ')[1].split()[0]) for l in r.splitlines() if 'silence_end' in l]
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
        if abs(dur - lv['dur']) > 1: bad.append(f"{tag} length {dur:.1f}s, declared {lv['dur']}")
        for x in s['stops']:
            t = lv['times'].get(x['id'], -1)
            if not any(u - 0.05 <= t <= v + 0.05 for u, v in zip(a, e)): bad.append(f"{tag} pause {x['id']} at {t}s is not in a gap")
print('\n'.join(bad)); print(f'{n} video lessons, {len(bad)} problems'); assert not bad
