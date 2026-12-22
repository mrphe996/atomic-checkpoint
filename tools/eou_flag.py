#!/usr/bin/env python3
"""Mark every unit that has an End of Unit Test paper (web/content/eou/<unit>.json) with unit.eou = true, so the unit menu shows the link.
Edits the text in place (keeps each file's own JSON formatting). Safe to run again."""
import glob, json, os, re
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web', 'content'); n = 0
for p in sorted(glob.glob(os.path.join(W, 'eou', '*.json'))):
    if p.endswith('.key.json'): continue
    f = os.path.join(W, os.path.basename(p)); raw = open(f).read()
    if json.loads(raw)['unit'].get('eou'): continue
    new, k = re.subn(r'\}(\s*,\s*"objectives"\s*:)', (', "eou": true}' if '": ' in raw[:300] else ',"eou":true}') + r'\1', raw, count=1)
    assert k == 1 and json.loads(new)['unit']['eou'] is True and len(json.loads(new)) == len(json.loads(raw)), f
    open(f, 'w').write(new); n += 1
print(n, 'units marked')
