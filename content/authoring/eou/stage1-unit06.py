import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage1-unit06')
E_.section('Moving things')
E_.q('Some things move fast.', part(2, 'Put a ring round the three fast things.', 'train, car, plane', '2 marks for all three and no other. 1 mark for two of them.', ring=['@snail', '@train', '@tortoise', '@car', '@worm', '@plane']))
lane = lambda y, x, t: [T(24, y + 9, t, size=28, w=700), L(50, y + 34, 500, y + 34, sw=2), art('car', x, y, 80)]
E_.q('Three toy cars start at the same time.\nThe picture shows them a little later.', part(1, 'Which car is the fastest?', 'L', 'L went the furthest in the same time.'), part(1, 'Which car is the slowest?', 'M'),
     pic=draw(520, 250, L(62, 5, 62, 240, '#C0392B', sw=3, dash='7 6'), lane(40, 260, 'K'), lane(115, 440, 'L'), lane(190, 140, 'M')), alt='Three cars and a start line. Car L is furthest from the start, car K is in the middle and car M is nearest.', hard=True)

E_.section('Push and pull forces')
E_.q('A force can be a push or pull.', part(2, 'Write push or pull in each box.', 'press a doorbell: push; tug a rope: pull; roll a pram away: push; pull up a weed: pull', '2 marks for all four. 1 mark for two or three.', table=(['What you do', 'Push or pull?'], [['press a doorbell', ''], ['tug on a rope', ''], ['move a pram away', ''], ['take a weed out of soil', '']])))
E_.q('Kim moves the wagon with a rope.', part(1, 'Draw an arrow to show where it goes.', 'an arrow pointing from the wagon towards Kim (to the left)', 'The arrow can be anywhere near the wagon.', none=True), part(1, 'Is Kim using a push or a pull?', 'a pull'),
     pic=draw(520, 220, art('girl', 90, 110, 150), L(108, 126, 330, 150, '#8B5A2B', sw=5), R(330, 120, 150, 55, '#F19A9A', sw=3, rx=8), C(360, 188, 20, '#555', sw=3), C(450, 188, 20, '#555', sw=3), L(10, 209, 510, 209, sw=2), T(90, 30, 'Kim', size=24, w=700)),
     alt='Kim stands on the left holding a rope tied to a wagon on the right.', hard=True)

E_.section('Making things move')
E_.q('A ball rolls slowly past Noor.', part(1, 'Write one way Noor can stop it.', 'catch it, hold it, put a hand or foot in front of it …', 'Any way that pushes or holds the ball.'), part(1, 'Finish: A hard kick makes it go ▭.', 'faster', 'Also accept: fast, quicker, further.', none=True))
flag = [L(330, 20, 330, 90, sw=4), poly([(330, 20), (375, 33), (330, 46)], '#F19A9A', sw=2.5)]
E_.q('Sam wants a car at the flag.\nThe table shows two pushes.', part(1, 'Which push was harder, P or Q?', 'P', 'The harder push makes the car go further: 9 steps.'), part(1, 'Next push: harder than ▭,\nbut softer than P.', 'Q', 'Q stopped too soon and P went too far.', none=True),
     pic=draw(520, 130, art('car', 60, 68, 90), L(10, 92, 510, 92, sw=2.5), flag, T(330, 122, '6 steps', size=22, w=600)), alt='A toy car at the start and a flag 6 steps away.', table=(['Push', 'Where the car stopped'], [['P', '9 steps'], ['Q', '3 steps']]), hard=True)

E_.section('Floating and sinking')
E_.q('Ana puts a coin and a toy duck\ninto the water.', part(1, 'Draw where the coin ends up.', 'the coin at the bottom of the tank', none=True), part(1, 'Draw where the duck ends up.', 'the duck on top of the water', 'A simple shape is enough.', none=True),
     pic=draw(520, 280, art('coin', 70, 50, 80), art('toyduck', 450, 50, 100), R(120, 90, 280, 180, '#fff', sw=0), R(120, 130, 280, 140, '#CFE8FB', '#CFE8FB', sw=0), L(120, 130, 400, 130, '#1F5FBF', sw=3), path('M120 90 L120 270 L400 270 L400 90', 'none', sw=4)), alt='A coin and a toy duck next to an empty tank of water.')
E_.q('Leo guesses first.\nThen Leo tests each thing in water.', part(1, 'Which guess was right? Write the thing.', 'the beach ball', 'Accept: ball.'), part(1, 'Finish: The big log did not ▭.', 'sink', 'Leo guessed sink, but the log floats. Also accept: go down.', none=True),
     table=(['Thing', 'Leo’s guess', 'What happened'], [['big log', 'sink', 'floats'], ['tiny stone', 'float', 'sinks'], ['beach ball', 'float', 'floats']]), hard=True)

E_.section('Magnets can pull')
E_.q('Tom holds a magnet near things.', part(2, 'Put a ring round the three it pulls.', 'paper clip, steel nail, steel scissors', '2 marks for all three and no other. 1 mark for two of them.', ring=['@socks', '@paperclip', '@book', '@nail', '@leaf', '@scissors']))
def fish(x, t, clip):
    return [path(f'M{x - 45} 150 Q{x} 105 {x + 35} 150 Q{x} 195 {x - 45} 150 Z', '#FFE08A', sw=2.5), poly([(x + 35, 150), (x + 62, 125), (x + 62, 175)], '#FFE08A', sw=2.5), C(x - 24, 142, 4, INK), art('paperclip', x + 2, 122, 62) if clip else '', T(x, 230, t, size=28, w=700)]
E_.q('Mia makes paper fish.\nSome fish have a steel clip.', part(2, 'Which fish can a magnet pick up?\nWrite the letters.', 'K and M', '1 mark for each letter. Take 1 mark off for a wrong letter.'), part(1, 'Finish: The magnet pulls the steel ▭.', 'clip', 'Also accept: paper clip. The paper is not pulled.', none=True),
     pic=draw(540, 245, fish(65, 'K', True), fish(200, 'L', False), fish(335, 'M', True), fish(470, 'N', False)), alt='Four paper fish marked K, L, M and N. Fish K and fish M have a paper clip on them.', hard=True)
E_.save()
