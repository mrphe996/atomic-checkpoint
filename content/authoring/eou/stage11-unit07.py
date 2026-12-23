import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit07')
E_.section('Sets')
E_.q('Make a set of things to eat.', part(2, 'Put a ring round the things to eat.', 'banana, cake, egg, pizza', '2 marks for all four and no other. 1 mark for two or three.', ring=['@banana', '@chair', '@cake', '@book', '@egg', '@key', '@pizza']))
E_.q('Sort these into two sets.', part(2, 'Draw lines to the right set.', 'legs: dog, chair; no legs: snake, fish, ball', '2 marks for all five. 1 mark for three or four.', match=(['@dog', '@snake', '@chair', '@fish', '@ball'], ['has legs', 'no legs'])))
E_.q('Look at these shapes.', part(1, 'How many are in the set of circles? ☐', '4', none=True), part(1, 'How many are in the set of squares? ☐', '5', none=True),
     pic=draw(500, 150, [C(x, y, 26, '#fff', sw=3) for x, y in ((45, 40), (220, 40), (385, 40), (135, 112))], [R(x - 25, y - 25, 50, 50, '#fff', sw=3) for x, y in ((135, 40), (300, 40), (460, 40), (270, 112), (400, 112))]), alt='Circles and squares mixed together.')
E_.q('All of these are in one set.', part(1, 'Finish: They all have ▭.', 'wings', 'Accept "wings". "They can all fly" also gets the mark.', none=True), part(1, 'Draw one more thing for this set.', 'any thing with wings: bird, bee, butterfly, plane, ladybird …', 'The drawing can be simple.', none=True),
     pic=draw(500, 225, [art(a, 70 + i * 120, 55, 95) for i, a in enumerate(['bird', 'bee', 'plane', 'butterfly'])], R(150, 115, 200, 105, '#fff', sw=2.5, rx=10)), alt='A bird, a bee, a plane and a butterfly, with an empty box under them.', hard=True)

E_.section('Venn diagrams')
def rings(a, b, A, AB, B, out=()):
    put = lambda xs, x: [art(t[1:], x + 15 if x < 200 else x, 140 - (len(xs) - 1) * 33 + i * 66, 60) if t[0] == '@' else T(x, 138 - (len(xs) - 1) * 25 + i * 50, t, size=26, w=600) for i, t in enumerate(xs)]
    return draw(520, 270, R(3, 3, 514, 264, '#fff', '#777', sw=2), C(195, 145, 115, 'none', '#1F5FBF', sw=4), C(325, 145, 115, 'none', '#C0392B', sw=4), T(75, 30, a, size=24, w=700), T(445, 30, b, size=24, w=700),
                put(A, 135), put(AB, 260), put(B, 385), [T(465, 240, t, size=26, w=600) for t in out])
E_.q('Look at this Venn diagram.', part(1, 'How many are in the Pets circle? ☐', '4', 'Dog, cat, rabbit and the bird in the middle.', none=True), part(1, 'What is in both circles?', 'bird'),
     pic=rings('Pets', 'Can fly', ('@dog', '@cat', '@rabbit'), ('@bird',), ('@bee', '@plane')), alt='Two circles named Pets and Can fly, with drawings in them.')
E_.q('The children show what they like.', part(1, 'Who likes both?', 'Sam'), part(1, 'Who is in no circle?', 'Kofi'),
     pic=rings('Football', 'Drums', ('Leo', 'Mai'), ('Sam',), ('Ana',), ('Kofi',)), alt='Two circles named Football and Drums, with names of children.')
two = lambda: [C(185, 130, 105, 'none', '#1F5FBF', sw=4), C(315, 130, 105, 'none', '#C0392B', sw=4)]
pts = [(105, 100), (130, 165), (100, 145), (135, 80), (250, 105), (250, 155), (345, 85), (385, 120), (340, 170), (395, 160), (365, 135)]
E_.q('Each dot is one child.', part(1, 'How many dots are in both circles? ☐', '2', none=True), part(1, 'How many dots are in circle Q? ☐', '7', 'Count the 2 in the middle too.', none=True),
     pic=draw(500, 245, two(), [C(x, y, 11, '#222') for x, y in pts], T(100, 28, 'P', size=26, w=700), T(400, 28, 'Q', size=26, w=700)), alt='Two circles P and Q that cross, with dots inside.')
E_.q('Sort a bee, fish, duck and chair.', part(3, 'Draw or write each one in place.', 'bee: only in Can fly; fish: only in Can swim; duck: in both (the middle); chair: outside both circles', '3 marks for all four. 2 marks for three. 1 mark for one or two.', none=True),
     pic=draw(520, 300, C(195, 155, 130, 'none', '#1F5FBF', sw=4), C(325, 155, 130, 'none', '#C0392B', sw=4), T(75, 28, 'Can fly', size=24, w=700), T(445, 28, 'Can swim', size=24, w=700), R(3, 3, 514, 294, 'none', '#777', sw=2)), alt='An empty Venn diagram with circles named Can fly and Can swim, inside a box.', hard=True)
E_.save()
