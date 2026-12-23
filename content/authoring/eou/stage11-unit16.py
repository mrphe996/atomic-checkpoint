import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit16')
E_.section('Moving and turning')
row = [[art(a, 70 + i * 120, 55, 90), T(70 + i * 120, 130, a, size=20, w=600)] for i, a in enumerate(['frog', 'cat', 'duck', 'dog'])]
E_.q('The animals stand in a row.', part(1, 'Write the animal just left\nof the duck.', 'cat'), part(1, 'Put a ring round the animal\njust right of the duck.', 'the dog', none=True), pic=draw(500, 145, row), alt='A frog, a cat, a duck and a dog in a row with their names.')
grid = [R(130 + c * 60, 10 + r * 60, 60, 60, '#fff', '#888', sw=2) for r in range(5) for c in range(5)]
E_.q('The robot faces the top of the page.\nIt goes 3 squares forwards.\nIt turns to the right.\nIt goes 2 squares forwards.', part(2, 'Draw a cross where it stops.', 'the square 3 up and 2 to the right of the robot (second row from the top, fourth square from the left)', '2 marks for the right square. 1 mark for 3 squares up only.', none=True),
     pic=draw(500, 320, grid, art('robot', 220, 280, 52), arrow(105, 300, 105, 240, sw=5)), alt='A grid of squares with a robot on the bottom row. An arrow beside the grid points to the top of the page.')
E_.q('Tom looks at the tree.\nThe arrow shows the way Tom faces.', part(1, 'Tom turns to the right.\nWhat does Tom face now?', 'the door'), part(1, 'Then Tom makes a half turn.\nWhat does Tom face now?', 'the window'),
     pic=draw(500, 330, art('tree', 250, 45, 70), T(250, 100, 'tree', size=20, w=600), art('door', 430, 165, 70), T(430, 222, 'door', size=20, w=600), art('window', 70, 165, 70), T(70, 222, 'window', size=20, w=600), art('bed', 250, 275, 70), T(250, 322, 'bed', size=20, w=600), C(250, 190, 32, YEL, sw=3), T(250, 197, 'Tom', size=20, w=700), arrow(250, 156, 250, 112, sw=5)),
     alt='Tom seen from above in the middle, facing the tree at the top. The door is on the right, the window on the left and the bed at the bottom.')
E_.q('A frog sits on square 8.', part(1, 'It jumps 3 squares forwards.\nWhich square is it on?', '11'), part(1, 'Then it jumps backwards to square 6.\nHow many squares back?', '5'),
     pic=draw(500, 130, [[R(10 + i * 40, 62, 40, 50, '#EEF4FC', sw=2), T(30 + i * 40, 95, str(i + 1), size=20, w=600)] for i in range(12)], art('frog', 310, 32, 50)), alt='A track of numbered squares with a frog above square 8.', hard=True)
E_.section('Repeating patterns')
def arr(i, d): x = 40 + i * 62; dx, dy = [(0, -1), (1, 0), (0, 1), (-1, 0)][d]; return [R(x - 28, 12, 56, 56, '#fff', sw=1.5), arrow(x - 20 * dx, 40 - 20 * dy, x + 20 * dx, 40 + 20 * dy, sw=5)]
E_.q('The arrow turns each time.', part(2, 'Draw the next two arrows.', 'down, then left', '1 mark for each arrow.', none=True), pic=draw(510, 80, [arr(i, i % 4) for i in range(6)], [R(40 + i * 62 - 28, 12, 56, 56, 'none', '#777', sw=2, dash='5 5') for i in (6, 7)]), alt='A row of arrows that turn a little each time, then two empty boxes.')
E_.q('Look at this pattern.', part(1, 'Put one ring round the part\nthat repeats.', 'a ring round square, circle, circle', 'Any one full group. Also accept circle, circle, square, or circle, square, circle.', none=True), pic=pattern(*['square blue', 'circle', 'circle'] * 3), alt='A row of squares and circles that repeats.')
E_.q('Make your own pattern.', part(2, 'Draw a pattern with ○ and △.\nShow your part two times or more.', 'any part with both shapes, repeated at least twice, e.g. ○ △ △ ○ △ △', '2 marks for a part that repeats correctly. 1 mark if there is one mistake.', none=True), pic=draw(500, 120, R(8, 10, 484, 100, '#fff', '#777', sw=2, rx=12, dash='7 6')), alt='An empty box to draw in.')
kinds = ['ball', 'ball', 'kite', 'ball', 'ball', 'kite', 'ball', 'kite', 'kite']
E_.q('Mia makes a pattern.\nOne picture is wrong.', part(1, 'Cross out the wrong picture.', 'the 8th picture (the kite after the 7th, a ball)', 'The 8th from the left.', none=True), part(1, 'What should go there?', 'a ball'), pic=draw(500, 72, [art(a, 30 + i * 55, 36, 80 if a == 'ball' else 58) for i, a in enumerate(kinds)]), alt='A row of balls and kites with one mistake.', hard=True)
E_.save()
