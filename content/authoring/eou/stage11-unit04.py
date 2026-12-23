import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit04')
lab = lambda x, y, t, a='middle': T(x, y, t, a, 22, w=700)
pen = lambda x, y, w, f: [R(x, y, w - 30, 26, f, sw=2.5), poly([(x + w - 30, y), (x + w, y + 13), (x + w - 30, y + 26)], '#FFE9B0', sw=2.5)]
cube = lambda x, y, n, f='#fff', s=34: [R(x + i * s, y, s, s, f, sw=2) for i in range(n)]

E_.section('Longer and shorter')
E_.q('Look at the pencils.', part(1, 'Which pencil is the longest?', 'L'), part(1, 'Which pencil is the shortest?', 'M'),
     pic=draw(500, 160, [[lab(25, y + 21, t), pen(55, y, w, f)] for t, y, w, f in (('K', 10, 260, '#9DC3F2'), ('L', 65, 420, '#BFE3C6'), ('M', 120, 160, '#F19A9A'))]), alt='Three pencils K, L and M. Their left ends line up.')
snake = 'M110 40 q25 -25 50 0 t50 0 t50 0 t50 0'
E_.q('Here is a snake.', part(1, 'Under it, draw a longer snake.', 'a snake clearly longer than the one shown', none=True), part(1, 'Then draw a shorter snake.', 'a snake clearly shorter than the one shown', none=True),
     pic=draw(500, 230, path(snake, 'none', '#2E8B57', sw=12), C(312, 40, 11, '#2E8B57'), C(315, 37, 2.5, '#fff')), alt='A snake at the top of an empty space.')
E_.q('Four towers stand in a garden.', part(2, 'Write 1, 2, 3, 4. Start with the shortest.', 'R 1, P 2, S 3, Q 4', '2 marks for all four. 1 mark if two are right.', order=['P', 'Q', 'R', 'S']),
     pic=draw(500, 230, [[R(x, 195 - h, 70, h, '#F3DDB0', sw=3), lab(x + 35, 225, t)] for x, h, t in ((30, 90, 'P'), (150, 180, 'Q'), (270, 45, 'R'), (390, 135, 'S'))], L(10, 195, 490, 195, sw=3)), alt='Four towers P, Q, R and S of different heights.')
E_.q('Leo is taller than Mai.\nMai is taller than Sam.', part(1, 'Who is the tallest?', 'Leo'), part(1, 'Who is the shortest?', 'Sam'), hard=True)

E_.section('Measure with cubes')
E_.q('Count the cubes under each thing.', part(1, 'How many cubes is the long pencil? ☐', '7', none=True), part(1, 'How many cubes is the short pencil? ☐', '4', none=True),
     pic=draw(500, 210, pen(30, 20, 7 * 44, '#9DC3F2'), cube(30, 52, 7, '#FFE08A', 44), pen(30, 115, 4 * 44, '#F19A9A'), cube(30, 147, 4, '#FFE08A', 44)), alt='A long pencil and a short pencil, each with a row of cubes under it.')
E_.q('Use the empty cubes.', part(1, 'Colour row P to be 6 cubes long.', '6 cubes coloured, starting at the left, no gaps', none=True), part(1, 'Make row Q 2 cubes longer than P.', '8 cubes coloured in row Q', 'If row P is wrong, accept 2 more than the child\'s row P.', none=True),
     pic=draw(500, 125, lab(25, 40, 'P'), cube(55, 12, 10, s=43), lab(25, 103, 'Q'), cube(55, 75, 10, s=43)), alt='Two rows of ten empty cubes, P and Q.')
E_.q('Kofi measures three toys with cubes.', part(1, 'Which toy is the longest?', 'kite'), part(1, 'How many cubes longer is drum than car? ☐', '2', none=True),
     table=(['Toy', 'Cubes'], [['kite', '8'], ['car', '3'], ['drum', '5']]))
E_.q('Sam says the key is 7 cubes long.', part(1, 'How long is the key really? ☐ cubes', '5', 'The key starts at the third cube.', none=True), part(1, 'Finish: Sam must count from the key\'s ▭.', 'start', 'Accept "end", "beginning" or "left end".', none=True),
     pic=draw(500, 150, cube(30, 90, 10, '#FFE08A', 44), C(148, 48, 28, '#FFC83D', sw=3), C(148, 48, 10, '#fff', sw=3), poly([(175, 41), (338, 41), (338, 55), (320, 55), (320, 74), (306, 74), (306, 55), (292, 55), (292, 68), (278, 68), (278, 55), (175, 55)], '#FFC83D', sw=3), path('M118 20 L118 90 M338 20 L338 90', 'none', '#777', sw=2)), alt='A key above a row of ten cubes. The key does not start at the first cube.', hard=True)
E_.save()
