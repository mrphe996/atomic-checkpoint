#!/usr/bin/env python3
"""Small wording repairs from the outside reviews of 23 and 24 Dec 2026 (the answers do not change).
python3 tools/wording_repairs.py [--check]"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = [
 ('stage13-unit17', 'm3u17s1m03', [('Lines in the letter O (round)?', 'Lines in the letter O (oval)?')]),   # a round O has endless lines of symmetry, not 2
 ('stage2-unit06', 'y2u06s3r05', [('A circuit needs a cell, wires and a lamp.', 'This lamp circuit needs a cell, wires and a lamp.')]),   # other circuits have no lamp
 ('stage9-unit09', 's9u09s3n07', [('Which floats higher in the water, and why?', 'Which boat has the smaller part of its hull under water, and why?'),
   ('Boat B: smaller objects always float higher.', 'Boat B: a smaller object always has a smaller part of it under water.'),
   ('Both float at the same height, because they have the same mass.', 'It is the same part for both, because they have the same mass.'),
   ('the lower the average density compared with water, the higher an object floats.', 'the lower the average density compared with water, the smaller the part of the hull that is under water.')]),   # "higher" did not say what is compared
 ('stage9-unit09', 's9u09s3n12', [('pours sand into it through a small hole.', 'pours sand into it through a small hole and then seals the hole.')]),   # an open hole lets water in
 # blood groups (Codex S35, 24 Dec 2026): "safely to anyone" was said of whole blood; it is about red cells and the ABO and Rh groups, and the blood is still checked
 ('stage8-unit02', 's8u02s3r07', [('It can be given safely to anyone.', 'Doctors can use its red cells before they know the patient\'s blood group.'),
   ("O negative red cells can be given safely to anyone (universal donor), so they are used in emergencies before the patient's group is known.", "O negative is the universal donor of red cells: they may be used in an emergency, before the patient's group is known. The blood is still checked.")]),
 ('stage8-unit02', 's8u02s3p18', [('Match the blood group to its special role.', 'Match the blood group to its special role when red cells are given.'), ('"universal donor"', '"universal red cell donor"'), ('"universal recipient"', '"universal red cell recipient"'),
   ('O negative = universal donor (can give to anyone); AB positive = universal recipient (can receive any group).', 'For red cells and the ABO and Rh groups: O negative = universal donor, AB positive = universal recipient. The blood is still checked before it is given.')]),
 ('stage8-unit02', 's8u02s3n11', [('O negative is also given to anyone in emergencies, so extra O is needed', 'O negative red cells are also used in emergencies, so extra O is needed'),
   ('O negative can also be given to anyone in an emergency, so it needs extra O.', "O negative red cells are also used in an emergency, before the patient's group is known, so it needs extra O."),
   ('O negative is the universal donor, used when the group is not known.', 'O negative is the universal donor of red cells, used when the group is not known.')]),
 ('stage8-unit02', 's8u02s3a05', [('O negative can be given to anyone / universal donor', 'its red cells can be used for any ABO and Rh group (universal donor of red cells)'), ('"anyone|everyone|universal|all blood"', '"anyone|everyone|universal|all blood|any (?:other )?(?:ABO|blood|patient|group)|every (?:blood )?group"'),
   ('O negative red cells can be given safely to anyone, so hospitals and ambulances use them in emergencies when there is no time to find the patient\'s blood type.', 'O negative red cells can be used for patients of any ABO and Rh group, so hospitals and ambulances use them in emergencies when there is no time to find the patient\'s blood type.'),
   ('O negative can be given to anyone (universal donor); it is used', 'O negative red cells can be used for any ABO and Rh group (universal donor); they are used')]),
 ('stage8-unit02', 's8u02s3p11', [('A universal recipient has blood group…', 'A universal recipient of red cells has blood group…')]),
 ('stage8-unit02', '2.3', [('each Rh positive or negative.', 'each Rh positive or negative. Together this is the ABO/Rh type.'),   # a lesson number: its Read page
   ("**O negative** people are universal **donors**; **AB positive** people are universal **recipients**.", "Most transfusions give only one part of the blood, such as the red cells. For red cells, **O negative** is the universal **donor** and **AB positive** the universal **recipient**. In an emergency doctors may use O negative red cells before they know the patient's group, but the blood is still checked."),
   ('O negative is the universal donor.', 'O negative is the universal donor of red cells.')]),
]
FILL = {'m3u17s1m03': {'hint': 'An oval is longer one way. Fold it up and down, then side to side.', 'reason': 'One line along it and one line across it: 2 lines.',
  'errs': [{'v': 1, 'fb': 'Try the other way too.'}, {'v': 4, 'fb': 'The slanted folds do not match, because an oval is longer one way.'}]}}
todo = 0
for f, i, pairs in W:
    p = os.path.join(ROOT, 'web/content', f + '.json'); raw = open(p, encoding='utf8').read(); d = json.loads(raw)
    for s in d['sections']:
        if s['id'] == i:
            t = json.dumps(s['read'], ensure_ascii=False)
            for a, b in pairs:
                a, b = (json.dumps(x, ensure_ascii=False)[1:-1] for x in (a, b)); assert b in t or a in t, (i, a); t = t if b in t else t.replace(a, b)
            s['read'] = json.loads(t)
        for k in ('req', 'prac', 'adv', 'more', 'reserve'):
            for n, q in enumerate(s.get(k) or []):
                if q['id'] != i: continue
                t = json.dumps(q, ensure_ascii=False)
                for a, b in pairs:
                    assert a in t or b in t, (i, a); t = t if b in t else t.replace(a, b)
                s[k][n] = {**json.loads(t), **FILL.get(i, {})}
    sep = next(x for x in [(',', ':'), (', ', ': ')] if raw.rstrip('\n') == json.dumps(json.loads(raw), ensure_ascii=False, separators=x))
    new = json.dumps(d, ensure_ascii=False, separators=sep) + ('\n' if raw.endswith('\n') else '')
    if new != raw:
        todo += 1
        if '--check' not in sys.argv: open(p, 'w', encoding='utf8').write(new)
print(todo, 'to change' if '--check' in sys.argv else 'changed'); sys.exit(bool(todo) and '--check' in sys.argv)
