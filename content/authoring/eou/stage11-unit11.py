import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit11')
E_.section('Half of a set')
E_.q('Here are some fish.', part(1, 'Put a ring round half of them.', 'a ring round any 4 of the 8 fish', none=True), pic=many(('fish', 8), per=4, size=72), alt='Two rows of fish.')
E_.q('Two children share the strawberries fairly.', part(1, 'Draw the strawberries on the plates.\nUse a small ring for each.', '5 rings on each plate', none=True), part(1, 'Half of 10 is ☐', '5', none=True),
     pic=draw(500, 270, [art('strawberry', 55 + i % 5 * 97, 35 + i // 5 * 62, 55) for i in range(10)], E(130, 205, 115, 55, '#fff', sw=3), E(370, 205, 115, 55, '#fff', sw=3)), alt='Ten strawberries above two empty plates.')
def pair(x, y, a, b, t):
    return [R(x, y, 150, 84, '#fff', sw=2), L(x + 75, y, x + 75, y + 84, sw=2), [[C(x + 75 * k + 22 + i % 2 * 30, y + 16 + i // 2 * 26, 9, INK) for i in range(n)] for k, n in enumerate((a, b))], T(x + 75, y + 112, t, size=22, w=700)]
E_.q('Each card has two groups.', part(2, 'Which cards show two halves?\nPut a ring round the letters.', 'P, R and T', '2 marks for all three and no other. 1 mark for two.', ring=['P', 'Q', 'R', 'S', 'T']),
     pic=draw(500, 250, pair(5, 5, 3, 3, 'P'), pair(175, 5, 4, 2, 'Q'), pair(345, 5, 5, 5, 'R'), pair(90, 130, 1, 3, 'S'), pair(260, 130, 2, 2, 'T')), alt='Five cards, each cut into two parts with dots.')
E_.q('Ana has 12 cookies.\nShe gives half to Leo.\nLeo gives half of his to Noor.', part(1, 'How many cookies does Leo get first?', '6'), part(1, 'How many cookies does Noor get?', '3', 'Half of 6 is 3.'), pic=many(('cookie', 12), per=6, size=56), alt='Two rows of cookies.', hard=True)
E_.section('Double and half')
E_.q('Think about halves.', part(2, 'Draw lines from each number\nto its half.', '8 and 4; 14 and 7; 20 and 10; 6 and 3', '2 marks for all four. 1 mark for two or three.', match=(['8', '14', '20', '6'], ['3', '10', '4', '7'])))
E_.q('This butterfly needs the same spots\non both wings.', part(1, 'Draw the spots on the other side.', '5 spots on the right wing', none=True), part(1, 'How many spots are there altogether?', '10'),
     pic=draw(500, 250, E(150, 85, 105, 75, '#FFE9B0', sw=3), E(350, 85, 105, 75, '#FFE9B0', sw=3), E(175, 190, 75, 48, '#FFE9B0', sw=3), E(325, 190, 75, 48, '#FFE9B0', sw=3), E(250, 130, 17, 105, '#8A6240', sw=3), [C(x, y, 14, INK) for x, y in ((100, 65), (160, 50), (175, 105), (110, 110), (170, 190))]), alt='A butterfly. The left wings have spots. The right wings are empty.')
E_.q('Double each number.', part(2, 'Fill in the table.', '1: 2; 6: 12; 9: 18', '2 marks for all three. 1 mark for two.', table=(['Number', 'Double'], [['1', ''], ['6', ''], ['9', '']])))
E_.q('Omar says: "Half of 8 is 16."', part(1, 'Write half of 8.', '4'), part(1, 'What did Omar do by mistake?\nOmar ▭ the 8.', 'doubled', 'Accept "double".', none=True), hard=True)
E_.save()
