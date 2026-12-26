import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage2-unit05')
E_.section('Light sources')
E_.q('Look at the street at night.',
     part(2, 'Write two letters for things that make light.', 'Q and S', '1 mark for each. No mark for a letter if more than two are written.'),
     part(1, 'The road sign R looks bright.\nWhere does its light come from?', 'from the street lamp or the torch', 'Also accept: from another light.'),
     pic=draw(520, 290, R(4, 4, 512, 282, '#25335A', rx=10), R(4, 225, 512, 61, '#777'),
              art('moon', 70, 60, 90), T(70, 135, 'P', size=28, w=700, fill='#fff'),
              L(190, 225, 190, 60, '#DDD', sw=8), poly([(190, 75), (140, 222), (250, 222)], '#FFF2B0', sw=0), L(190, 225, 190, 60, '#DDD', sw=8), C(190, 62, 20, '#FFE45C', sw=2), T(230, 55, 'Q', size=28, w=700, fill='#fff'),
              L(320, 225, 320, 150, '#DDD', sw=6), R(285, 90, 70, 70, '#EAF2FF', sw=3, rx=6), arrow(300, 125, 340, 125, sw=6, head=14), T(320, 75, 'R', size=28, w=700, fill='#fff'),
              art('torch', 440, 190, 110), T(440, 135, 'S', size=28, w=700, fill='#fff')),
     alt='A night street: the Moon P, a lit street lamp Q, a shiny road sign R and a torch S that is switched on.')
E_.q('Mai says: "My bike reflector makes light."',
     part(1, 'Tick the best test for Mai\'s idea.', 'look at it in a room with no light', tick=['look at it in the sunshine', 'shine a torch on it', 'look at it in a room with no light', 'hold it next to a lamp', 'wash it with water']),
     part(1, 'In that test, can Mai see it shine?', 'no'),
     part(1, 'Is the reflector a light source?', 'no', 'It only sends back light from something else.'), hard=True)
E_.section('Darkness')
E_.q('Kofi\'s coin rolls under the bed.\nIt is very dark there.', part(1, 'Write one thing that can help Kofi see.', 'a torch / a lantern / a lamp', 'Any light source. A mirror is not right.'))
E_.q('Think about how much light there is.', part(2, 'Number from darkest (1) to lightest (4).', '3, 1, 4, 2 (from top to bottom)', 'Order: shut cupboard (1), one candle (2), bright lamps (3), outside at midday (4). 2 marks all correct. 1 mark if two are correct.', order=['a room with bright lamps', 'inside a shut cupboard', 'outside on a sunny midday', 'a dark room with one candle']))
E_.q('Huy looks into a box with 6 shapes.\nHe opens the lid a little more each time.',
     part(1, 'How many shapes can Huy see with the lid shut?', '0', 'Accept: none.'),
     part(1, 'Why is that?', 'No light gets into the box.', 'Also accept: it is dark inside.'),
     part(1, 'More light lets Huy see ▭ shapes.', 'more', none=True),
     table=(['Lid', 'Shapes Huy can see'], [['open a little', '2'], ['open half way', '4'], ['wide open', '6']]), hard=True)
E_.section('Shadows on the move')
E_.q('The Sun shines on a post.',
     part(1, 'Draw the shadow of the post on the ground.', 'a dark line or shape on the ground from the foot of the post, to the right (away from the Sun)', 'Any length. It must start at the post and go away from the Sun.', none=True),
     part(1, 'The post makes a shadow because it ▭ light.', 'blocks', 'Also accept: stops.', none=True),
     pic=draw(520, 200, art('sun', 60, 45, 80), arrow(100, 65, 205, 115, c='#E8A020', sw=4), R(235, 70, 20, 100, '#B98A58', sw=3), L(20, 170, 500, 170, sw=4)),
     alt='The Sun is high on the left and a post stands on flat ground.')
E_.q('Sam holds things in the sunshine.', part(2, 'Write yes or no in each box.', 'window: no; board: yes; hand: yes; glass of clear water: no', '2 marks for all four. 1 mark for two or three.', table=(['Thing', 'Dark shadow?'], [['a clean window', ''], ['a wooden board', ''], ['a hand', ''], ['a glass of clear water', '']])))
def stick(x, name, tip, sun=None):
    return [R(x - 80, 10, 160, 190, '#fff', '#B9C7DA', sw=1.5, rx=8), L(x - 75, 140, x + 75, 140, sw=2), L(x, 140, x, 80, '#8A5A2B', sw=10), L(x, 144, x + tip, 144, '#444', sw=9), art('sun', sun[0] + x, sun[1], 46) if sun else '', T(x, 185, name, size=24, w=700)]
E_.q('The pictures show one stick at three times.',
     part(1, 'Which picture was made at midday?', 'Q', 'At midday the shadow is shortest.'),
     part(1, 'Draw the Sun in picture R.', 'a Sun on the LEFT side of picture R, fairly low', 'It must be on the other side from the shadow.', none=True),
     part(1, 'The stick did not move.\nWhy did the shadow change?', 'The Sun seemed to move across the sky.', 'Accept: the Sun moved across the sky / was in another place.'),
     pic=draw(520, 210, stick(90, 'P', -70, (55, 80)), stick(260, 'Q', 18, (-30, 35)), stick(430, 'R', 70)),
     alt='P: low Sun on the right, long shadow to the left. Q: high Sun on the left, short shadow to the right. R: long shadow to the right, no Sun drawn.', hard=True)
E_.save()
