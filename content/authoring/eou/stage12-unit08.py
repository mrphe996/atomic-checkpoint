import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit08')
E_.section('Numbers in words, rounding and regrouping')
E_.q('Numbers can be written in words.', part(2, 'Draw lines to match.\nOne word is not needed.', '14 – fourteen; 40 – forty; 46 – forty-six; 64 – sixty-four', '2 marks for all four. 1 mark for two or three.', match=(['14', '40', '46', '64'], ['sixty-four', 'forty', 'sixteen', 'fourteen', 'forty-six'])))
E_.q('P is a number on this line.', part(1, 'Write number P in words.', 'sixty-seven', 'Spelling need not be perfect if the word is clear.'), part(1, 'Round P to the nearest 10.', '70'), pic=numline(60, 70, hide=(67,), mark={67: 'P'}), alt='A number line from 60 to 70. An arrow P points to a mark between 66 and 68.')
E_.q('We can break one ten into 10 ones.', part(1, '52 = 4 tens and ☐ ones', '12', none=True), part(1, '75 = ☐ tens and 15 ones', '6', none=True), pic=rods(5, 2), alt='Five rods of ten and two single blocks.')
E_.q('Some numbers round to 40.', part(2, 'Ring the numbers that round to 40.', '35, 38 and 42', '2 marks for all three and no other. 1 mark for two of them, with no more than one wrong ring.', ring=['34', '35', '38', '42', '45', '51']),
     part(1, 'What is the biggest number that rounds to 40?', '44'), hard=True)
E_.section('Fractions of numbers')
E_.q('Here are some fish.', part(1, 'Put a ring round half of the fish.', 'a ring round any 7 fish', none=True), part(1, 'Half of 14 is ☐', '7', none=True), pic=many(('fish', 14), per=7, size=62), alt='Fish in two equal rows.')
E_.q('Here are 16 stars.', part(1, 'Colour one quarter of the stars.', 'any 4 stars coloured', none=True), part(1, 'What is one quarter of 16?', '4'),
     pic=draw(480, 130, [poly([(38 + i % 8 * 58 + r * math.sin(k * math.pi / 5), 34 + i // 8 * 58 - r * math.cos(k * math.pi / 5)) for k in range(10) for r in [25 if k % 2 == 0 else 11]], '#fff', sw=2.5) for i in range(16)]), alt='Sixteen white stars in two rows.')
E_.q('Think about halves and quarters.', part(2, 'Fill in the table.', '12: half 6, quarter 3; 20: half 10, quarter 5', '1 mark for each row with both numbers right.', table=(['Number', 'Half', 'Quarter'], [['12', '', ''], ['20', '', '']])))
E_.q('Leo has 16 grapes.\nLeo gives half of them to Mia.', part(1, 'Leo then eats a quarter of what is left.\nHow many grapes does Leo eat?', '2', 'Leo has 8 grapes. A quarter of 8 is 2.'), part(1, 'How many more grapes does Mia have than Leo?', '2', 'Mia has 8 and Leo has 6. Give this mark if it is right for the number eaten above.'),
     pic=draw(330, 160, [C(30 + i % 8 * 38, 40 + i // 8 * 40, 17, PUR, sw=2.5) for i in range(16)]), alt='Sixteen grapes in two rows.', hard=True)
E_.save()
