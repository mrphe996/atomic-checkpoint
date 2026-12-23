import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit10')
E_.section('Adding and subtracting two 2-digit numbers')
E_.q('The blocks show a number.', part(1, 'Add 25 to the number in the picture.', '59', 'The blocks show 34.'), part(1, '78 − 35 = ☐', '43', none=True), pic=rods(3, 4), alt='Some rods of ten and some single blocks.')
tag = lambda x, a, t: [art(a, x, 55, 90), R(x - 45, 112, 90, 40, '#FFF6DC', sw=2, rx=6), T(x, 140, t, size=24, w=700)]
E_.q('Look at the toy shop.', part(1, 'Sam buys the ball and the kite.\nHow many cents does Sam pay?', '65', '27 + 38 = 65.', unit='cents'), part(1, 'Mia has 80 cents. Mia buys the book.\nHow many cents are left?', '34', '80 − 46 = 34.', unit='cents'),
     pic=draw(470, 160, tag(75, 'ball', '27c'), tag(235, 'kite', '38c'), tag(395, 'book', '46c')), alt='A ball, a kite and a book, each with a price.', hard=True)
E_.section('Connecting addition and subtraction')
E_.q('These three numbers make a fact family.', part(2, 'Write two subtraction facts with them.', '42 − 17 = 25 and 42 − 25 = 17', '1 mark for each fact.', lines=2),
     pic=draw(380, 80, [[R(20 + i * 120, 10, 100, 60, '#EEF4FC', sw=2.5, rx=8), T(70 + i * 120, 51, n, size=30, w=700)] for i, n in enumerate(['17', '25', '42'])]), alt='Three number cards: 17, 25 and 42.')
E_.q('Ink covers a number: ☐ − 24 = 35', part(1, 'Write the missing number in the box above.', '59', none=True), part(1, 'Write an addition to check your number.', '35 + 24 = 59', 'Accept 24 + 35 = 59.'))
E_.q('Leo says 48 + 33 = 71.', part(1, 'Round 48 and 33 to the nearest 10.\nRing the estimate for the total.', '80', '50 + 30 = 80.', ring=['60', '70', '80', '90', '100']), part(1, 'Write the correct total of 48 and 33.', '81'), hard=True)
E_.section('Multiplication')
E_.q('Some of these have the same value.', part(2, 'Draw lines to match.\nOne box on the right is not needed.', 'double 8 goes with 8 × 2; 5 × 4 goes with 2 × 10; 10 × 3 goes with 5 × 6', '2 marks for all three. 1 mark for one or two.', match=(['double 8', '5 × 4', '10 × 3'], ['2 × 10', '2 × 9', '8 × 2', '5 × 6'])))
E_.q('Pens come in packs of 5 or 10.', part(2, 'Fill in the table.', '6 packs: 30 and 60. 8 packs: 40 and 80.', '2 marks for all four numbers. 1 mark for two or three.', table=(['Packs', 'Pens with 5 in a pack', 'Pens with 10 in a pack'], [['3', '15', '30'], ['6', '', ''], ['8', '', '']])),
     part(1, 'Finish: Each 10 answer is ▭ the 5 answer.', 'double', 'Accept: twice, two times, 2 times.', none=True), hard=True)
E_.section('Division')
E_.q('Two children share these strawberries equally.', part(1, 'How many strawberries does each child get?', '8'), part(1, 'Write a multiplication that checks your answer.', '8 × 2 = 16', 'Accept 2 × 8 = 16.'), pic=many(('strawberry', 16), per=8, size=54), alt='Two rows of strawberries.')
E_.q('Lan has only 5 cent coins.\nThe coins make 35 cents.', part(1, 'How many coins does Lan have?', '7', '35 ÷ 5 = 7.'), part(1, 'Lan gives away 2 of the coins.\nHow many cents are left?', '25', '5 coins of 5 cents make 25 cents.', unit='cents'),
     part(1, 'Half of Tom\'s money is 7 cents.\nHow many cents does Tom have?', '14', 'Double 7 is 14.', unit='cents'), hard=True)
E_.save()
