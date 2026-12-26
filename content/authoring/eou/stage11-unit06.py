import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit06')
T_ = lambda x, y, t, s=22: T(x, y, t, size=s, w=700)
E_.section('In a line')
animals = ['pig', 'cat', 'duck', 'horse', 'rabbit']
E_.q('Animals stand in a line.\nStart counting at the arrow.', part(1, 'Put a ring round the third animal.', 'the duck', none=True), part(1, 'Which animal is last?', 'rabbit'),
     pic=draw(520, 125, L(20, 108, 90, 108, sw=6), poly([(90, 96), (116, 108), (90, 120)], '#222'), [art(a, 60 + i * 100, 48, 82) for i, a in enumerate(animals)]), alt='Five animals in a line, with an arrow pointing from left to right.')
E_.q('Here are two trees and a house.', part(1, 'Draw a ball between the two trees.', 'a ball (any circle) in the gap between the trees', none=True), part(1, 'Draw a flower next to the house.', 'a flower close beside the house, on either side', none=True),
     pic=draw(520, 130, art('tree', 45, 70, 90), art('tree', 215, 70, 90), art('house', 395, 70, 95), L(5, 116, 515, 116, sw=2)), alt='Two trees with a space between them, and a house.')
E_.q('Look at the flags.', part(1, 'Colour the first flag on the left.', 'flag at the far left', none=True), part(1, 'Cross out the second flag from the right.', 'the fifth flag from the left', none=True),
     pic=draw(520, 100, [[L(30 + i * 85, 10, 30 + i * 85, 95, sw=4), poly([(30 + i * 85, 12), (90 + i * 85, 32), (30 + i * 85, 52)], '#fff', sw=3)] for i in range(6)]), alt='Six flags in a row.')
E_.q('Omar, Mia and Sam wait in a line.\nMia is first. Sam is not last.', part(2, 'Write the names in the table.', 'first Mia; middle Sam; last Omar', '2 marks for all three. 1 mark if one of Sam or Omar is right.', table=(['Place', 'Name'], [['first', ''], ['middle', ''], ['last', '']])), hard=True)

E_.section('Above, below, left and right')
E_.q('Look at the room.', part(1, 'Finish: The cat is ▭ the table.', 'under', 'Accept "below" or "under".', none=True), part(1, 'Finish: The lamp is ▭ the table.', 'above', 'Accept "above" or "over". "On" gets no mark.', none=True),
     pic=draw(420, 270, L(210, 0, 210, 30, sw=3), poly([(175, 75), (192, 30), (228, 30), (245, 75)], '#FFE08A', sw=3), R(60, 140, 300, 18, '#D9A35F', sw=3), L(80, 158, 80, 260, sw=8), L(340, 158, 340, 260, sw=8), art('cat', 210, 222, 90), L(20, 262, 400, 262, sw=2)),
     alt='A room with a hanging lamp, a table and a cat.')
cell = lambda c, r, a: [R(20 + c * 110, 8 + r * 100, 110, 100, '#fff', sw=2.5), art(a, 75 + c * 110, 58 + r * 100, 76)]
E_.q('Toys sit on shelves.', part(1, 'Which toy is above the drum?', 'kite'), part(1, 'Which toy is right of the ball?', 'robot'),
     pic=draw(370, 216, [cell(i % 3, i // 3, a) for i, a in enumerate(['kite', 'teddy', 'car', 'drum', 'ball', 'robot'])]), alt='Two shelves with three toys on each.')
E_.q('Fish swim left or right.', part(2, 'Ring the fish that swim to the left.', 'the 1st, 3rd and 4th fish from the left', '2 marks for these three only. 1 mark for two.', none=True),
     pic=draw(520, 90, [(lambda x, d: [E(x, 45, 32, 22, '#F6A96B', sw=3), poly([(x + d * 30, 45), (x + d * 52, 24), (x + d * 52, 66)], '#F6A96B', sw=3), C(x - d * 16, 39, 4, '#222')])(52 + i * 104 - 10 * d, d) for i, d in enumerate([1, -1, 1, 1, -1])]), alt='Five fish in a row, facing different ways.')
sq = lambda c, r: (20 + c * 90, 10 + r * 90)
E_.q('A mouse walks on the squares.', part(1, 'Go 2 squares right, then 1 up.\nWhat do you find?', 'star'),
     part(1, 'Finish: Go ☐ squares right to the bee.', '3', none=True),
     pic=draw(400, 200, [R(*sq(c, r), 90, 90, '#fff', '#777', sw=2) for c in range(4) for r in range(2)], art('mouse', 65, 145, 75), art('apple', 155, 55, 66), art('star', 245, 55, 66), art('bee', 335, 145, 70)),
     alt='A grid with two rows of four squares. It has a mouse, an apple, a star and a bee.', hard=True)
E_.save()
