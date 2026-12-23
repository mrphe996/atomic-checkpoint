import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit05')
E_.section('Addition')
E_.q('Add ones or tens.', part(1, '43 + 5 = ☐', '48', none=True), part(1, '26 + 60 = ☐', '86', none=True), part(1, '☐ + 8 = 20', '12', none=True))
E_.q('Sam picks three of these cards.\nThe three cards add to 17.', part(1, 'Write the three numbers Sam can pick.', '9, 1, 7 or 6, 4, 7', 'Either set is right, in any order.'), part(1, 'Which two of your cards make 10?', '9 and 1, or 6 and 4', 'It must be two of the cards written above.'),
     pic=draw(520, 100, [[R(15 + i * 100, 8, 80, 84, '#FFF6DC', sw=3, rx=8), T(55 + i * 100, 64, str(n), size=38, w=700)] for i, n in enumerate((9, 4, 1, 6, 7))]), alt='Five number cards: 9, 4, 1, 6 and 7.', hard=True)
E_.section('Subtraction')
E_.q('Use the number line.', part(1, '64 − 7 = ☐', '57', none=True), pic=numline(55, 66, mark={64: 'start'}), alt='A number line from 55 to 66. An arrow marks 64.')
E_.q('Ana has 75 beads.\nShe gives 30 beads away.', part(2, 'Fill in the number sentence.\n☐ − ☐ = ☐', '75 − 30 = 45', '1 mark for 75 − 30. 1 mark for 45.', none=True))
E_.q('There are 58 people on a train.', part(1, 'At the first stop, 20 get off.\nHow many are on the train now?', '38'), part(1, 'At the next stop, 6 get off and 2 get on.\nHow many are on now?', '34', '38 − 6 = 32, then 32 + 2 = 34. Give this mark if it is right for the answer above.'), pic=draw(200, 110, art('train', 100, 55, 110)), alt='A train.', hard=True)
E_.section('Multiplication')
def pot(x): return [poly([(x - 55, 80), (x + 55, 80), (x + 40, 175), (x - 40, 175)], ORA, sw=2.5)] + [art('flower', x - 40 + i * 20, 42 + (i % 2) * 32, 46) for i in range(5)]
E_.q('Each pot has 5 flowers.', part(1, 'Fill in the boxes.\n☐ × 5 = ☐', '4 × 5 = 20', 'Both numbers needed. 5 × 4 is not right for these boxes.', none=True), pic=draw(540, 185, [pot(70 + i * 133) for i in range(4)]), alt='Four flower pots with the same number of flowers in each.')
E_.q('Huy draws 2 rows of 7 dots.', part(1, 'How many dots does Huy draw?', '14'), part(1, 'Turn your paper on its side.\nHow many rows of 2 do you see?', '7'),
     pic=draw(400, 115, [C(40 + i % 7 * 53, 32 + i // 7 * 50, 18, LBL, sw=2.5) for i in range(14)]), alt='Dots in two equal rows.')
E_.q('Kim has 3 bags of 10 shells.\nTom has 5 bags of 5 shells.', part(2, 'How many shells does each child have?', 'Kim 30; Tom 25', '1 mark for each.', table=(['Child', 'Shells'], [['Kim', ''], ['Tom', '']])), part(1, 'Who has more shells? How many more?', 'Kim has 5 more', 'Both the name and the number are needed.'), hard=True)
E_.section('Division')
E_.q('Share the strawberries fairly on 3 plates.', part(1, 'Draw a dot on a plate for each strawberry.', '4 dots on each plate', none=True), part(1, '12 ÷ 3 = ☐', '4', none=True),
     pic=draw(540, 215, [art('strawberry', 30 + i * 43, 35, 46) for i in range(12)], [E(95 + i * 175, 150, 78, 52, '#F7FAFE', sw=3) for i in range(3)]), alt='Twelve strawberries above three empty plates.')
E_.q('Two children share some cards equally.\nNo card is left over.', part(2, 'Ring the numbers of cards they can share.', '8, 14 and 20', '2 marks for all three and no other. 1 mark for two of them, with no more than one wrong ring.', ring=['8', '11', '14', '17', '20']), part(1, 'They share 18 cards. How many does each get?', '9'), hard=True)
E_.save()
