import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit04')
def tally(x, y, n):
    return [[[L(x + g * 70 + i * 11, y - 15, x + g * 70 + i * 11, y + 15, sw=3) for i in range(min(4, n - g * 5))], L(x + g * 70 - 7, y + 10, x + g * 70 + 40, y - 10, sw=3) if n - g * 5 >= 5 else ''] for g in range((n + 4) // 5)]
def chart(head, rows):
    return draw(520, 56 + len(rows) * 58, R(10, 8, 500, 42, '#EEF4FC', sw=2), T(100, 36, head, size=21, w=700), T(350, 36, 'Tally', size=21, w=700),
                [[R(10, 50 + i * 58, 500, 58, '#fff', sw=2), T(100, 87 + i * 58, t, size=22), tally(215, 79 + i * 58, n) if n else ''] for i, (t, n) in enumerate(rows)], L(190, 8, 190, 50 + len(rows) * 58, sw=2))
def carroll(cols, rows, things):   # things = [(drawing, x, y)]
    return draw(560, 300, R(150, 50, 400, 240, '#fff', sw=2.5), L(350, 10, 350, 290, sw=2.5), L(10, 170, 550, 170, sw=2.5), R(150, 10, 400, 40, '#EEF4FC', sw=2.5), L(350, 10, 350, 50, sw=2.5), R(10, 50, 140, 240, '#EEF4FC', sw=2.5), L(10, 170, 150, 170, sw=2.5),
                T(250, 37, cols[0], size=21, w=700), T(450, 37, cols[1], size=21, w=700), T(80, 117, rows[0], size=21, w=700), T(80, 237, rows[1], size=21, w=700), things)
E_.section('Carroll diagrams')
dot = lambda x, y, c: C(x, y, 24, COL[c], sw=2.5)
sq = lambda x, y, c: R(x - 22, y - 22, 44, 44, COL[c], sw=2.5)
E_.q('Zara sorts shapes in a Carroll diagram.', part(1, 'How many shapes are red but not circles?', '2'), part(1, 'Draw a blue circle in the correct box.', 'a circle in the top right box (circle, not red)', 'Colouring it blue is not needed.', none=True),
     pic=carroll(('red', 'not red'), ('circle', 'not circle'), [dot(190, 110, 'red'), dot(250, 110, 'red'), dot(310, 110, 'red'), dot(390, 110, 'green'), sq(215, 230, 'red'), poly([(262, 254), (288, 208), (314, 254)], RED2, sw=2.5), sq(400, 230, 'blue'), sq(460, 230, 'yellow')]),
     alt='A Carroll diagram. Columns: red and not red. Rows: circle and not circle. Each box has some shapes.')
E_.q('Look at these animals.', part(2, 'Write each animal in the correct box.', 'can fly and has 2 legs: bird; cannot fly and has 2 legs: girl; can fly, not 2 legs: butterfly; cannot fly, not 2 legs: dog, cat', '2 marks for all five in the right boxes. 1 mark for three or four.', table=(['', 'can fly', 'cannot fly'], [['2 legs', '', ''], ['not 2 legs', '', '']])),
     pic=cards(('bird', 'bird'), ('dog', 'dog'), ('butterfly', 'butterfly'), ('cat', 'cat'), ('girl', 'girl'), cols=5), alt='Cards of a bird, a dog, a butterfly, a cat and a girl.')
E_.q('Sort the numbers 12, 30, 45 and 10.', part(2, 'Write each number in the correct box.', '30: more than 20 and ends in 0; 45: more than 20, does not end in 0; 10: not more than 20, ends in 0; 12: not more than 20, does not end in 0', '2 marks for all four. 1 mark for two or three.', table=(['', 'more than 20', 'not more than 20'], [['ends in 0', '', ''], ['does not end in 0', '', '']])))
E_.q('Kofi puts one thing in the wrong box.', part(1, 'Which thing is in the wrong box?', 'the banana', 'A banana is a fruit but it is not red.'), part(1, 'Move it. Write its new row and column.', 'fruit, not red', 'Both words needed. Accept: the top right box.'),
     pic=carroll(('red', 'not red'), ('fruit', 'not fruit'), [art('apple', 195, 110, 66), art('banana', 290, 110, 70), art('pear', 450, 110, 66), art('car', 420, 230, 80), art('kite', 250, 230, 70)]),
     alt='A Carroll diagram. Columns: red and not red. Rows: fruit and not fruit. Red fruit box: apple and banana. Not red fruit: pear. Red, not fruit: kite. Not red, not fruit: a blue car.', hard=True)
E_.section('Tally charts')
mix = 'apple pear apple banana pear apple pear banana apple pear apple banana pear apple banana pear apple'.split()
E_.q('Mai counts the fruit.', part(3, 'Fill in the tally chart.', 'apple: 卌 || and 7; banana: |||| and 4; pear: 卌 | and 6', '1 mark for each row with the right tally and number.', table=(['Fruit', 'Tally', 'Number'], [['@apple', '', ''], ['@banana', '', ''], ['@pear', '', '']])),
     pic=draw(560, 200, [art(a, 40 + i % 9 * 60, 50 + i // 9 * 90 + (i % 2) * 14, 56) for i, a in enumerate(mix)]), alt='Apples, bananas and pears mixed up in two rows.')
E_.q('Leo counts the cars that go past.', part(1, 'How many blue cars went past?', '12'), part(1, 'How many more red cars than white cars?', '5', '8 red and 3 white.'),
     pic=chart('Car', [('red', 8), ('blue', 12), ('white', 3)]), alt='A tally chart of red, blue and white cars.')
E_.q('Ana uses tally marks.', part(1, 'What number do these marks show?', '13'), part(1, 'Draw tally marks for 16.', '卌 卌 卌 |', 'Three groups of five and one more.', none=True),
     pic=draw(260, 60, tally(30, 30, 13)), alt='Tally marks in groups.')
E_.q('20 children each vote for one game.\nThe last row is missing.', part(1, 'How many children voted for hide and seek?', '5', '9 and 6 make 15. 20 − 15 = 5.'), part(1, 'Draw the tally marks in the empty row.', '卌 (one group of five)', 'Give this mark if the marks match the number written above.', none=True),
     pic=chart('Game', [('football', 9), ('skipping', 6), ('hide and seek', 0)]), alt='A tally chart. Football and skipping have tally marks. The row for hide and seek is empty.', hard=True)
E_.save()
