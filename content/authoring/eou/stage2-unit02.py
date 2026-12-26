import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage2-unit02')
E_.section('Forces around us')
E_.q('Read what Omar does.', part(2, 'Write push or pull in each box.', 'carrot: pull; balloon: push; net: pull; box: push', '2 marks for all four. 1 mark for two or three.', table=(['Omar …', 'Push or pull?'], [['tugs up a carrot', ''], ['taps a balloon up', ''], ['hauls in a fishing net', ''], ['slides a box away', '']])))
car = lambda x: [R(x, 62, 90, 34, '#9DC3F2', sw=3, rx=8), R(x + 20, 36, 46, 28, '#D6E6FA', sw=3, rx=6), C(x + 20, 100, 14, '#555'), C(x + 70, 100, 14, '#555')]
E_.q('A toy car rolls towards a wall.',
     part(1, 'Draw an arrow to show a push that stops it.', 'an arrow at the front of the car, pointing left (against the way it moves)', 'Any arrow pointing left that touches or points at the car.', none=True),
     part(1, 'No hand stops the car. It hits the wall.\nWhat does the wall do to the car?', 'it stops the car', 'Also accept: pushes it back / makes it bounce back.'),
     pic=draw(520, 165, car(70), arrow(75, 20, 185, 20, sw=5), T(130, 160, 'the car moves this way →', size=20), R(420, 20, 40, 96, '#E8B27A', sw=3), L(10, 116, 510, 116, sw=3)),
     alt='A toy car on a floor with an arrow showing it moves to the right, towards a wall.', hard=True)
E_.section('Changing shape')
def change(y, letter, before, after): return [T(30, y + 8, letter, size=26, w=700), before, arrow(230, y, 300, y, sw=4), after]
E_.q('Each thing changes shape.\nWords: squash   bend   stretch',
     part(2, 'Write one word for each picture.\nP ▭\nQ ▭\nR ▭', 'P squash; Q bend; R stretch', '2 marks for all three. 1 mark for one or two.', none=True),
     pic=draw(520, 300,
              change(50, 'P', C(130, 50, 36, '#D8915F', sw=3), E(400, 70, 70, 16, '#D8915F', sw=3)),
              change(150, 'Q', R(70, 140, 130, 18, '#C9B6EC', sw=3), path('M340 130 Q405 215 470 130', 'none', '#8A6FC4', sw=16)),
              change(250, 'R', E(130, 250, 36, 24, 'none', '#C0533F', sw=9), E(415, 250, 95, 16, 'none', '#C0533F', sw=6))),
     alt='P: a round ball of clay becomes flat. Q: a straight stick-like piece becomes curved. R: a small band becomes long and thin.')
E_.q('Leo puts a brick on three things.\nThen Leo takes the brick away.',
     part(1, 'Which thing was squashed, then went back?', 'P', 'P was 5 cm, went down to 2 cm and came back to 5 cm.'),
     part(1, 'Which thing could be clay? Write its letter.', 'Q', 'Clay is squashed and stays squashed.'),
     part(1, 'Which thing did the brick not squash?', 'R'),
     table=(['Thing', 'Tall at first', 'With the brick on', 'Brick taken off'], [['P', '5 cm', '2 cm', '5 cm'], ['Q', '5 cm', '2 cm', '2 cm'], ['R', '5 cm', '5 cm', '5 cm']]), hard=True)
E_.section('Changing speed')
def floor(y, letter, name, x, fill): return [T(20, y + 4, letter, size=24, w=700), R(40, y + 14, 470, 12, fill, sw=1.5), L(80, y - 22, 80, y + 14, dash='4 4'), art('car', x, y - 6, 52), T(505, y - 8, name, 'end', size=20)]
E_.q('Lan gives a toy car the same push.\nThe picture shows where the car stops.',
     part(1, 'On which floor did the car go farthest?', 'P (wood)'),
     part(1, 'Which floor slowed the car the most?', 'R (the rug)'),
     part(1, 'A rough floor makes the car go ▭.', 'slower', 'Also accept: less far.', none=True),
     pic=draw(520, 245, T(80, 22, 'start', size=20), floor(70, 'P', 'wood', 385, '#E8C28A'), floor(145, 'Q', 'carpet', 265, '#9DC3F2'), floor(220, 'R', 'rug', 155, '#F19A9A')),
     alt='Three floors with a start line. The car stops far along the wood, halfway on the carpet and close to the start on the rug.')
E_.q('Huy blows a paper boat across water.\nHe asks: does a harder blow go faster?',
     part(1, 'What must Huy change?', 'how hard he blows'),
     part(2, 'Tick the three things to keep the same.', 'the boat; the tray of water; the start line', '2 marks for all three and no other. 1 mark for two of them.', tick=['the boat', 'how hard he blows', 'the tray of water', 'the song he sings', 'the start line']), hard=True)
E_.section('Changing direction')
E_.q('A ball rolls along the floor.\nMia taps it at the dot. It turns.',
     part(1, 'Which arrow shows the tap: P, Q or R?', 'P', 'The tap comes from below, so it sends the ball up the picture as it rolls on.'),
     part(1, 'Which arrow shows a tap that slows it?', 'R', 'R pushes against the way the ball is rolling.'),
     pic=draw(520, 225, C(50, 160, 22, '#F19A9A', sw=3), arrow(80, 160, 215, 160, sw=4), C(240, 160, 9, INK), arrow(248, 154, 400, 40, sw=4), C(425, 25, 22, '#F19A9A', sw=3),
              arrow(240, 222, 240, 172, c='#1F5FBF', sw=7, head=16), T(215, 215, 'P', size=28, w=700), arrow(240, 70, 240, 142, c='#1F5FBF', sw=7, head=16), T(215, 100, 'Q', size=28, w=700), arrow(345, 160, 262, 160, c='#1F5FBF', sw=7, head=16), T(365, 170, 'R', size=28, w=700)),
     alt='A ball rolls to the right to a dot, then goes up and to the right. Arrow P points up to the dot, Q points down to it and R points left to it.')
E_.q('A force can change different things.', part(2, 'Write speed, direction or shape in each box.', 'can: shape; wall: direction; grass: speed', '2 marks for all three. 1 mark for one or two.', table=(['What happens', 'What changes most?'], [['A foot squashes a can.', ''], ['A ball hits a wall and comes back.', ''], ['Long grass drags on a rolling ball.', '']])),
     part(1, 'Noor says: "My still ball will start by itself."\nSay why Noor is wrong.', 'It needs a push or a pull (a force) to start moving.'), hard=True)
E_.save()
