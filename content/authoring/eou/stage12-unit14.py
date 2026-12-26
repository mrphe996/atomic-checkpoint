import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit14')
def sh(k, x, y, r=19):
    return {'o': lambda: C(x, y, r, '#fff', sw=3), 's': lambda: R(x - r, y - r, 2 * r, 2 * r, '#9AA6B5', sw=3), 't': lambda: poly([(x - r - 2, y + r), (x, y - r - 2), (x + r + 2, y + r)], INK, sw=3)}[k]()
E_.section('Patterns')
E_.q('Look at the pattern.', part(1, 'Draw the next three shapes in the boxes.', 'circle, circle, triangle', 'Shading is not needed. All three must be right.', none=True),
     pic=draw(560, 66, [sh(k, 30 + i * 56, 33) for i, k in enumerate('ootoot')], [R(342 + i * 70, 6, 60, 56, '#fff', '#777', sw=2, dash='6 5') for i in range(3)]), alt='Circle, circle, triangle, circle, circle, triangle, then three empty boxes.')
E_.q('Each row of numbers has a rule.', part(1, '3     8     13     ☐     23', '18', 'The numbers go up in fives.', none=True), part(1, '30     27     24     ☐     18', '21', 'The numbers go down in threes.', none=True))
E_.q('Huy makes three rows of shapes.', part(2, 'Write regular or random for each row.', 'P: regular; Q: random; R: regular', '2 marks for all three. 1 mark for two.', table=(['Row', 'Regular or random?'], [['P', ''], ['Q', ''], ['R', '']])),
     pic=draw(520, 190, [[T(22, 40 + j * 62, t, size=24, w=700), [sh(k, 80 + i * 55, 33 + j * 62) for i, k in enumerate(row)]] for j, (t, row) in enumerate([('P', 'sosososo'), ('Q', 'tooststt'), ('R', 'ttsottso')])]), alt='Three rows of circles, squares and triangles, marked P, Q and R.')
E_.q('Noor made this pattern but one shape is wrong.', part(1, 'Put a ring round the wrong shape.', 'the 8th shape (the square)', 'The rule is square, triangle, triangle.', none=True), part(1, 'Use the correct rule.\nWhat will shape number 12 be?', 'a triangle'),
     pic=draw(560, 100, [[sh(k, 34 + i * 61, 36), T(34 + i * 61, 90, str(i + 1), size=20)] for i, k in enumerate('sttsttsst')]), alt='A row of nine numbered squares and triangles.', hard=True)
E_.section('Chance')
def bag(x, beads, t):
    return [path(f'M{x - 45} 40 L{x + 45} 40 Q{x + 85} 165 {x} 165 Q{x - 85} 165 {x - 45} 40 Z', '#FFF6DC', sw=3), [C(x - 30 + i % 3 * 30, 100 + i // 3 * 34, 13, INK if b == 'b' else '#fff', sw=3) for i, b in enumerate(beads)], T(x, 198, t, size=24, w=700)]
E_.q('Each bag has black beads, white beads or both.\nYou take one bead without looking.', part(1, 'From which bag is a black bead certain?', 'Q'), part(1, 'From which bag is a black bead impossible?', 'R'),
     pic=draw(520, 210, bag(90, 'bwbwwb', 'P'), bag(260, 'bbbbbb', 'Q'), bag(430, 'wwwwww', 'R')), alt='Three bags of beads marked P, Q and R.')
E_.q('Think about what can happen.', part(2, 'Write certain, maybe or impossible in each box.', 'dropped ball: certain; cat lays egg: impossible; rain: maybe', '2 marks for all three. 1 mark for two.', table=(['What happens', 'Your word'], [['A ball you drop falls down.', ''], ['A cat lays an egg.', ''], ['It rains next Monday.', '']])))
def spin(x, parts, t):
    n = len(parts); p = lambda a, r: (x + r * math.sin(2 * math.pi * a / n), 100 - r * math.cos(2 * math.pi * a / n))
    return [C(x, 100, 85, '#fff', sw=3), [L(x, 100, *p(i, 85), sw=3) for i in range(n)], [T(p(i + .5, 55)[0], p(i + .5, 55)[1] + 9, v, size=26, w=700) for i, v in enumerate(parts) if v], T(x, 215, t, size=24, w=700) if t else '']
E_.q('This spinner has six equal parts.', part(1, 'Which number is it more likely to land on?', '1', 'Four of the six parts show 1.'), part(1, 'Write a number it can never land on.', 'any number that is not 1 or 2, such as 3'),
     pic=draw(220, 195, spin(110, ['1', '1', '2', '1', '2', '1'], '')), alt='A spinner with six equal parts. The parts have the number 1 or 2.')
E_.q('Make your own spinners.', part(1, 'Colour K so landing on colour is certain.', 'all 4 parts coloured', none=True), part(1, 'Colour L so landing on colour is unlikely.', 'exactly 1 part coloured', none=True),
     part(1, 'Lan spins L two times and gets colour both times.\nCan the next spin be white? Say why.', 'Yes, because L still has white parts.', 'Accept: yes, most of it is white. "Yes" alone gets no mark.'),
     pic=draw(460, 230, spin(110, ['', '', '', ''], 'K'), spin(350, ['', '', '', ''], 'L')), alt='Two blank spinners, K and L, each with four equal parts.', hard=True)
E_.save()
