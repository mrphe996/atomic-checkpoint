"""Primary Science: the four sample lessons with two reasoning questions in Core (for the owner's review, 23 Dec 2026).
Core keeps eight questions. Two language questions that repeat a skill move to the end of Practice with their recording,
their id and the learner's history; two new reasoning questions take places 7 and 8. The worksheet does not change
(it leaves out questions with a recording). Run: python3 tools/science_samples.py   (safe to run again)"""
import json, os
ROOT = os.path.join(os.path.dirname(__file__), '..', 'web', 'content')
THINK = '💡 Think'

def opt(t, ok, fb, e=None):
    o = {'t': t, 'ok': ok, 'fb': fb}
    if e: o['e'] = e
    return o

LESSONS = {
  ('stage3-unit02', '2.4'): {'out': ['p3u02s4r07', 'p3u02s4r08'], 'new': [
    {'id': 'p3u02s4r09', 'type': 'mcq', 'diff': 'M', 'obj': 'O4', 'skill': 'Prediction', 'tag': THINK,
     'prompt': 'Chalk grains are in blue water. Look at a grain and a hole in the paper. What will be in the cup?',
     'fig': {'kind': 'sciFilter'},
     'hint': 'Can the grain fit through the hole? Can the water?',
     'reason': 'Water can go through the tiny holes. The chalk grains are too big, so they stay on the paper. Only blue water is in the cup.',
     'options': [opt('water with chalk grains', False, 'Look at the hole again. Can a grain fit through it?', '@filtermix'),
                 opt('only blue water', True, 'Correct. Water goes through. The grains stay on the paper.', '@filtercup'),
                 opt('nothing', False, 'The paper has holes. Water can go through them.', '@filterstay')]},
    {'id': 'p3u02s4r10', 'type': 'mcq', 'diff': 'M', 'obj': 'O4', 'skill': 'Reasoning', 'tag': THINK,
     'prompt': 'A filter keeps sand out of a cup of water. Why does the sand stay on the paper?',
     'hint': 'Compare one grain of sand with one hole in the paper. Which is wider?',
     'reason': 'A filter works by size. The grains of sand are bigger than the holes, so they cannot go through.',
     'options': [opt('The grains are bigger than the holes.', True, 'Correct. A filter works by size.', '@grainbig'),
                 opt('The grains are heavy.', False, 'A small heavy grain still goes through a wide hole. Think about size.', '@grainheavy'),
                 opt('The grains are smaller than the holes.', False, 'Then the grains go through the paper with the water.', '@grainsmall')]}]},
  ('stage4-unit05', '5.6'): {'out': ['p4u05s6r07', 'p4u05s6r08'], 'new': [
    {'id': 'p4u05s6r09', 'type': 'mcq', 'diff': 'M', 'obj': 'O6', 'skill': 'Prediction', 'tag': THINK,
     'prompt': 'At 3 o’clock the Sun is low again, but now it is on the other side. Which picture shows the post at 3 o’clock?',
     'fig': {'kind': 'sciPost'},
     'hint': 'Which side of the post gets no light? Is the shadow of a low Sun long or short?',
     'reason': 'The post blocks the light, so the shadow is on the side away from the Sun. The Sun is low, so the shadow is long.',
     'options': [opt('long, next to the Sun', False, 'The Sun lights that side. Where does the post block the light?', '@posttoward'),
                 opt('short, away from the Sun', False, 'The side is right. Look at 9 o’clock: how long is the shadow when the Sun is low?', '@postshort'),
                 opt('long, away from the Sun', True, 'Correct. The Sun is low and the post blocks its light.', '@postaway')]},
    {'id': 'p4u05s6r10', 'type': 'mcq', 'diff': 'M', 'obj': 'O6', 'skill': 'Reasoning', 'tag': THINK,
     'prompt': 'The shadow of a post is 28 cm at 9 o’clock and 9 cm at 12 o’clock. Why does the shadow get shorter?',
     'hint': 'The post is the same. What is different in the sky?',
     'reason': 'The post does not change. At 12 o’clock the Sun is higher in the sky, so the shadow is shorter.',
     'options': [opt('The Sun is higher in the sky.', True, 'Correct. A high Sun makes a short shadow.', '@sunhigher'),
                 opt('The post gets shorter.', False, 'It is the same post all day. Look at the sky.', '@postsmaller'),
                 opt('The Sun is brighter.', False, 'A brighter light makes a darker shadow, not a shorter one.', '@sunbrighter')]}]},
  ('stage5-unit02', '2.4'): {'out': ['p5u02s4r01', 'p5u02s4r08'], 'new': [
    {'id': 'p5u02s4r09', 'type': 'mcq', 'diff': 'M', 'obj': 'O5', 'skill': 'Data', 'tag': THINK,
     'prompt': 'Two strings are plucked. Use the table. Which string makes the higher note?',
     'data': {'head': ['String', 'Vibrations in 1 second', 'How far it moves'], 'rows': [['A', '90', '4 mm'], ['B', '120', '2 mm']]},
     'hint': 'Which column tells you about pitch? The other column tells you about how loud the sound is.',
     'reason': 'Pitch depends on how many vibrations there are in one second. String B vibrates 120 times and string A only 90, so B is higher. String A moves further, so A is louder.',
     'options': [opt('String A, because it moves further', False, 'A bigger movement makes a louder sound, not a higher one.'),
                 opt('String B, because it vibrates more times in one second', True, 'Correct. More vibrations in one second make a higher note.'),
                 opt('String B, because it moves less', False, 'The string is right, but a smaller movement only makes a quieter sound.'),
                 opt('They make the same note', False, 'Compare the vibrations in one second: 90 and 120.')]},
    {'id': 'p5u02s4r10', 'type': 'explain', 'diff': 'M', 'obj': 'O5', 'skill': 'Reasoning', 'tag': THINK,
     'prompt': 'Mei presses a guitar string onto a fret, so a shorter part of it vibrates. How does the note change, and why? Finish the sentence: The note gets … because the string …',
     'need': 2, 'rubric': [
       {'pt': 'Does the note get higher or lower?', 'kw': ['(is|gets|got|goes|sounds?|be|becomes?|makes?|an?|much|bit|note|pitch) (high|higher)\\b', '(will|would|should|it|note|pitch|makes? it) get (high|higher)\\b', '^\\W*(high|higher)\\b', '(goes|go|went) up|rises|increases']},
       {'pt': 'What happens to the vibrations of a shorter string?', 'kw': ['(faster|quicker|quickly|more often|more (times|vibrations))']}],
     'model': 'The note gets higher because the shorter string vibrates faster.',
     'hint': 'Does a short string vibrate faster or more slowly than a long one?',
     'reason': 'A shorter string vibrates faster. More vibrations in one second make a higher note.'}]},
  ('stage6-unit05', '5.1'): {'out': ['p6u05s1r01', 'p6u05s1r08'], 'new': [
    {'id': 'p6u05s1r09', 'type': 'num', 'diff': 'M', 'obj': 'O1', 'skill': 'Data', 'tag': THINK,
     'prompt': 'A closed box is weighed in two places. On Earth, 1 kg weighs about 10 N. What is the mass of the box on planet P?',
     'data': {'head': ['Place', 'Weight of the box'], 'rows': [['Earth', '30 N'], ['Planet P', '12 N']]},
     'answer': 3, 'unit': 'kg', 'units': ['kg', 'N'], 'tol': 0,
     'errs': [{'v': 12, 'fb': '12 N is its weight on planet P. The question asks for its mass.'},
              {'v': 1.2, 'fb': 'You used 10 N for each kilogram, but that is only true on Earth. Find the mass on Earth first.'},
              {'v': 30, 'fb': '30 N is its weight on Earth. How many kilograms is that?'},
              {'v': 18, 'fb': 'That is how much weight it loses. Does the box lose any matter?'}],
     'hint': 'Use the Earth reading to find the mass. Does the mass change when the box travels?',
     'reason': 'On Earth 30 N means 30 ÷ 10 = 3 kg. The box is closed, so its mass is the same on planet P: 3 kg. Only its weight changes.'},
    {'id': 'p6u05s1r10', 'type': 'explain', 'diff': 'M', 'obj': 'O1', 'skill': 'Reasoning', 'tag': THINK,
     'prompt': 'Leo hangs a closed 1 kg bag of rice on a forcemeter on the Moon. The reading is smaller than on Earth. He says, “Some of the rice has gone.” Is he right? Explain what stays the same and what changes.',
     'need': 2, 'rubric': [
       {'pt': 'What stays the same: is any rice missing?', 'kw': ['mass (is|stays|stayed|remains) (still )?(the )?(same|1 ?kg)', 'same (mass|amount|matter|rice)', '(is|has) still 1 ?kg', 'mass (does not|doesn.t|did not|didn.t|has not|hasn.t) change', '(amount|rice|matter|kilograms?).{0,20}(is|stays|stayed) (still )?(the )?same', '(no|none of the) rice (has |is |was )?(gone|missing|lost|left)', 'rice (has not|hasn.t|is not|isn.t|did not|didn.t) (gone|go|missing|left|leave|disappear\\w*)']},
       {'pt': 'What changes: how strong is gravity on the Moon?', 'kw': ['gravity.{0,45}(weaker|less|smaller|lower|weak|not as strong)', '(weaker|less|smaller|lower|weak) (pull|gravity|gravitational)', 'pulls? (it |the bag |the rice |things )?(down )?(less|more weakly)']}],
     'model': 'No, he is not right. The mass stays the same because the bag is closed. Gravity is weaker on the Moon, so the weight is less.',
     'hint': 'A forcemeter measures the pull of gravity. Is that pull as strong on the Moon?',
     'reason': 'The bag is closed, so the mass is still 1 kg. The Moon’s gravity is weaker, so it pulls the bag less and the forcemeter shows a smaller weight.'}]},
}

for (name, sid), L in LESSONS.items():
    p = os.path.join(ROOT, name + '.json'); raw = open(p, encoding='utf-8').read(); d = json.loads(raw)
    s = next(x for x in d['sections'] if x['id'] == sid); new = {q['id'] for q in L['new']}
    s['req'] = [q for q in s['req'] if q['id'] not in new]
    moved = [q for q in s['req'] if q['id'] in L['out']]
    s['req'] = [q for q in s['req'] if q['id'] not in L['out']] + L['new']
    s['prac'] += moved
    assert len(s['req']) == 8, (name, sid, len(s['req']))
    spaced = raw[:200].count('": ') > 0
    open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(', ', ': ') if spaced else (',', ':')) + ('\n' if raw.endswith('\n') else ''))
    print(name, sid, 'Core', [q['id'][-3:] for q in s['req']], 'moved to Practice', [q['id'] for q in moved])
