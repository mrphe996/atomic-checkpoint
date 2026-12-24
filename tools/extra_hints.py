#!/usr/bin/env python3
"""Hints for tap questions that only said "No." or "Not quite" after a wrong answer, and messages for wrong values in Science 3-6 number questions.
Source: content/authoring/extra_hints/tap_*.txt (id | hint) and sci_num.txt (id | hint or - | wrong: feedback ;; ...). Only empty fields are filled.
calc.txt (id | hint | wrong: feedback) is for Maths 3-6 calculations: it takes the place of a general sentence that stood under every question alike (GENERAL below).
python3 tools/extra_hints.py [--check]"""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = os.path.join(ROOT, 'content/authoring/extra_hints')
GENERAL = ('Use the link between multiplication and division.', 'Use the decimal point or the ones column as a starting point.', 'Count the zeros in the power of ten. Which way should the digits move?',
           'Line up digits with the same place value.', 'Split the first factor into tens and ones.')
flat = lambda t: re.sub(r'[^a-z0-9]+', ' ', str(t).lower()).strip()
js = lambda t: re.sub(r'(?<=\de-)0(?=\d[,}\]])', '', t)   # node writes 2.5e-7, Python 2.5e-07: the same number
def main():
    tap, num, bad = {}, {}, []
    for f in sorted(glob.glob(SRC + '/*.txt')):
        for l in open(f, encoding='utf8'):
            l = l.strip()
            if not l or l[0] == '#': continue
            p = [x.strip() for x in l.split(' | ')]
            if p[0] in tap or p[0] in num: bad.append(p[0] + ' twice')
            if f.endswith(('sci_num.txt', 'calc.txt')): num[p[0]] = (p[1], [{'v': float(v) if '.' in v else int(v), 'fb': fb.strip()} for v, _, fb in (e.partition(': ') for e in (p[2].split(' ;; ') if len(p) > 2 else []))])
            else: tap[p[0]] = p[1]
            if re.search('[–—]', l): bad.append(p[0] + ' dash')
    done = set()
    for f in sorted(glob.glob(os.path.join(ROOT, 'web/content/stage*-unit*.json'))):
        if int(re.search(r'stage(\d+)', f)[1]) > 19: continue
        raw = open(f, encoding='utf8').read(); d = json.loads(raw); n0 = len(done)
        for s in d['sections']:
            for k in ('req', 'prac', 'adv', 'more', 'ext'):
                for q in s.get(k) or []:
                    i = q['id']
                    if i in tap:
                        done.add(i); h = tap[i]; ok = [flat(o['t']) for o in q['options'] if o.get('ok')]
                        if q.get('hint') not in (None, '', h): bad.append(i + ' already has a hint')
                        for o in ok:
                            if o not in ('yes', 'no') and re.search(r'\b' + re.escape(o) + r'\b', flat(h)) and not re.search(r'\b' + re.escape(o) + r'\b', flat(q['prompt'])): bad.append(f'{i} hint gives the answer "{o}": {h}')
                        q['hint'] = h
                    if i in num:
                        done.add(i); h, errs = num[i]
                        if h == '-':
                            if not q.get('hint'): bad.append(i + ' has no hint')
                        elif q.get('hint') not in (None, '', h, *(GENERAL if i[0] == 'm' else ())): bad.append(i + ' already has a hint')
                        else: q['hint'] = h
                        for e in errs:
                            if abs(e['v'] - q['answer']) < 1e-9: bad.append(f'{i} wrong value {e["v"]} is the answer')
                            if re.search(r'(?<![\d.])' + re.escape(str(q['answer'])) + r'(?![\d.])', e['fb']) and str(q['answer']) not in q['prompt']: bad.append(f'{i} feedback gives the answer: {e["fb"]}')
                        if errs and q.get('errs') not in (None, [], errs): bad.append(i + ' already has messages')
                        if errs: q['errs'] = errs
        if len(done) == n0: continue
        sep = next((x for x in [(',', ':'), (', ', ': ')] if js(raw.rstrip('\n')) == js(json.dumps(json.loads(raw), ensure_ascii=False, separators=x))), None)
        if not sep: bad.append(f + ' is not written the way this tool writes'); continue
        new = js(json.dumps(d, ensure_ascii=False, separators=sep)) + ('\n' if raw.endswith('\n') else '')
        if '--check' not in sys.argv and not bad and new != raw: open(f, 'w', encoding='utf8').write(new)
    bad += [i + ' not in web/content' for i in [*tap, *num] if i not in done]
    print(len(tap), 'tap questions,', len(num), 'number questions,', len(bad), 'problems'); print('\n'.join(bad)); sys.exit(bool(bad))
main()
