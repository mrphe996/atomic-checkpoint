#!/usr/bin/env python3
"""Hints for the number questions and short typed answers of Primary Maths (Stages 3-6) that had neither a hint nor a worked reason.
Source: content/authoring/maths_primary_v2/hints/*.txt, one question per line:  id | hint | reason | wrong: feedback ;; wrong: feedback
python3 tools/maths_hints.py          check the lines against web/content and write them there
python3 tools/maths_hints.py --check  only check
Rules checked: the hint never gives the answer away, the reason ends up at the answer, a wrong value is really wrong, no dashes as punctuation."""
import glob, json, os, re, sys
from fractions import Fraction
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(ROOT, 'web/content')
def nums(t):
    t = t.replace('−', '-').replace(' ', '')
    out = []
    for m in re.finditer(r'(?<![\d.])-?\d+/\d+|-?\d[\d,]*(?:\.\d+)?', re.sub(r'(?<=\d) (?=\d{3}\b)', '', t)):
        s = m.group().replace(',', '')
        try: out.append(float(Fraction(s)) if '/' in s else float(s))
        except (ValueError, ZeroDivisionError): pass
        if s.startswith('-'):
            try: out.append(abs(out[-1]))
            except IndexError: pass
    for m in re.finditer(r'(\d+) (\d+)/(\d+)', t): out.append(int(m[1]) + int(m[2]) / int(m[3]))
    return out
near = lambda a, b: abs(a - b) <= 1e-3 * max(1, abs(b)) if abs(b) < 1 else abs(a - b) < 1e-6
def main():
    lines, bad = {}, []
    for f in sorted(glob.glob(os.path.join(ROOT, 'content/authoring/maths_primary_v2/hints/*.txt'))):
        for n, l in enumerate(open(f, encoding='utf8'), 1):
            l = l.strip()
            if not l or l[0] == '#': continue
            p = [x.strip() for x in l.split(' | ')]
            if len(p) not in (3, 4): bad.append(f'{os.path.basename(f)}:{n} has {len(p)} parts'); continue
            if p[0] in lines: bad.append(p[0] + ' twice')
            errs = []
            for e in (p[3].split(' ;; ') if len(p) == 4 else []):
                v, _, fb = e.partition(': '); errs.append({'v': float(v) if '.' in v else int(v), 'fb': fb.strip()})
            lines[p[0]] = (p[1], p[2], errs)
    done = set()
    for f in sorted(glob.glob(os.path.join(WEB, 'stage1[3-6]-unit*.json'))):
        raw = open(f, encoding='utf8').read(); d = json.loads(raw)
        def walk(o):
            if isinstance(o, dict):
                if o.get('id') in lines and 'prompt' in o:
                    i = o['id']; h, r, errs = lines[i]; done.add(i)
                    if o['type'] == 'short':   # typed words, times, lists, points: the reason holds the answer as it is written, the hint does not
                        flat = lambda t: re.sub(r'\s', '', t.replace('−', '-')).lower(); w = flat(o['accept'][0])
                        if w not in flat(r): bad.append(f'{i} reason does not reach {o["accept"][0]}: {r}')
                        if w in flat(h): bad.append(f'{i} hint gives the answer: {h}')
                        if errs: bad.append(i + ' wrong values are for number questions only')
                        if re.search('[–—]', h + r): bad.append(i + ' dash')
                        o['hint'], o['reason'] = h, r; return
                    a = o['answer']
                    given = nums(o['prompt'] + ' ' + re.sub(r'[\d.]*\d{7,}', '', json.dumps(o.get('fig') or '', ensure_ascii=False)))
                    given += [float(x) for x in re.findall(r'\d+(?:\.\d+)?', o['prompt'].replace(',', ''))]
                    if any(near(x, a) for x in nums(h)) and not any(near(x, a) for x in given): bad.append(f'{i} hint gives the answer: {h}')
                    if not any(near(x, a) for x in nums(r)): bad.append(f'{i} reason does not reach {a}: {r}')
                    for e in errs:
                        if near(e['v'], a): bad.append(f'{i} wrong value {e["v"]} is the answer')
                        if any(near(x, a) for x in nums(e['fb'])) and not any(near(x, a) for x in given): bad.append(f'{i} feedback gives the answer: {e["fb"]}')
                    if re.search('[–—]', h + r): bad.append(i + ' dash')
                    o['hint'], o['reason'], o['errs'] = h, r, errs
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        n0 = len(done); walk(d)
        if len(done) == n0: continue
        # keep the file's own style (with or without spaces after , and :), so the diff shows only the hints
        sep = next((x for x in [(',', ':'), (', ', ': ')] if raw.rstrip('\n') == json.dumps(json.loads(raw), ensure_ascii=False, separators=x)), None)
        if not sep: bad.append(f + ' is not written the way this tool writes'); continue
        new = json.dumps(d, ensure_ascii=False, separators=sep) + ('\n' if raw.endswith('\n') else '')
        if '--check' not in sys.argv and not bad and new != raw: open(f, 'w', encoding='utf8').write(new)
    bad += [i + ' not in web/content' for i in lines if i not in done]
    print(len(lines), 'questions,', len(bad), 'problems'); print('\n'.join(bad)); sys.exit(bool(bad))
main()
