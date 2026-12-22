import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit01')
E_.section('Numbers to 100')
E_.q('Think about tens and ones.', part(2, 'Draw lines to match.\nOne box is not needed.', '37 – 3 tens 7 ones; 70 – 7 tens 0 ones; 73 – 7 tens 3 ones', '2 marks for all three. 1 mark for one or two.', match=(['37', '70', '73'], ['7 tens 3 ones', '7 ones', '3 tens 7 ones', '7 tens 0 ones'])))
def cell(x, y, t=''): return [R(x, y, 80, 62, '#EEF4FC' if t else '#fff', sw=2.5), T(x + 40, y + 42, t, size=28, w=700) if t else '']
E_.q('This piece comes from a 100 square.', part(2, 'Write the four missing numbers in the boxes.', 'top 46; left 55; right 57; bottom 66', '2 marks for all four. 1 mark for two or three.', none=True),
     pic=draw(260, 200, cell(90, 5), cell(10, 67), cell(90, 67, '56'), cell(170, 67), cell(90, 129)), alt='Five squares in a cross shape. The middle square says 56. The other four are empty.')
E_.q('Omar has a secret number.\nIt has 6 tens.', part(1, 'The ones digit is 2 less than the tens digit.\nWhat is the number?', '64'), part(1, 'What is 10 more than the secret number?', '74', 'Give this mark too if 10 is added correctly to a wrong answer above.'), hard=True)
E_.section('Counting up to 100 objects')
E_.q('Here are some counters.', part(1, 'Draw a ring round each group of ten.', 'three rings, each with 10 counters in it', 'All three rings must hold exactly 10. Any 10 counters in a group will do.', none=True), part(1, 'How many counters are there altogether?', '34'),
     pic=draw(440, 215, [C(40 + i % 9 * 45 + (i // 9 % 2) * 14, 32 + i // 9 * 50, 15, LBL, sw=2.5) for i in range(34)]), alt='A large group of round counters in rows.')
E_.q('Cherries grow in pairs.', part(1, 'Count in twos. How many cherries are there?', '26'), pic=many(('cherry', 13), per=7, size=60), alt='Many pairs of cherries in two rows.')
crayons = [[R(8 + i % 3 * 100, 8 + i // 3 * 62, 90, 52, YEL, sw=2.5, rx=4), T(53 + i % 3 * 100, 42 + i // 3 * 62, '10', size=26, w=700)] for i in range(6)]
loose = [poly([(322 + i % 7 * 26, 20 + i // 7 * 62), (330 + i % 7 * 26, 6 + i // 7 * 62), (338 + i % 7 * 26, 20 + i // 7 * 62), (338 + i % 7 * 26, 60 + i // 7 * 62), (322 + i % 7 * 26, 60 + i // 7 * 62)], RED2, sw=2) for i in range(13)]
E_.q('Mia has 6 full boxes of 10 crayons.\nShe has 13 loose crayons too.', part(1, 'Mia says, "I have 613 crayons."\nHow many does she really have?', '73', '60 in boxes and 13 loose make 73.'), part(1, 'How many more crayons would make 80?', '7', 'Give this mark too if it is right for the answer above.'),
     pic=draw(505, 135, crayons, loose), alt='Six boxes, each marked 10, and thirteen loose crayons.', hard=True)
E_.section('Comparing and ordering numbers')
E_.q('Look at the four numbers.', part(2, 'Write 1, 2, 3, 4 in the boxes.\nStart with the smallest number.', '71 is 3, 17 is 1, 76 is 4, 67 is 2', '2 marks for all four. 1 mark if the smallest and largest are right.', order=['71', '17', '76', '67']))
line = ['frog', 'duck', 'rabbit', 'cat', 'dog']
E_.q('The animals wait at the door.\nThe one next to the door is 1st.', part(1, 'Put a ring round the animal that is 4th.', 'duck', ring=['@frog', '@duck', '@rabbit', '@cat', '@dog']), part(1, 'The dog goes in.\nWhich place is the rabbit in now?', '2nd', 'Accept: second / 2.'),
     pic=draw(600, 120, [art(n, 55 + i * 95, 60, 82) for i, n in enumerate(line)], art('door', 545, 55, 105), L(5, 108, 595, 108, sw=2)), alt='A queue of animals facing a door on the right. From the left: frog, duck, rabbit, cat, dog. The dog is next to the door.')
E_.q('Huy hides one digit under each star.', part(1, '4★ is bigger than 48.\nWhich digit is hidden?', '9'), part(1, '★5 is between 20 and 40.\nWrite one digit that can be hidden.', '2 or 3', 'Either one is right. Both written is also right.'), hard=True)
E_.save()
