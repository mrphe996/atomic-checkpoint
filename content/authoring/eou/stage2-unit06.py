import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage2-unit06')
E_.section('Where do we use electricity?')
E_.q('Look at the pictures.', part(2, 'Put a ring round the three that use electricity.', 'robot, computer, lamp', '2 marks for all three and no other. 1 mark for two of them.', ring=['@robot', '@drum', '@computer', '@book', '@lamp', '@kite']))
E_.q('Where does each thing get electricity?', part(2, 'Write mains, battery or none.', 'torch: battery; fridge: mains; wall clock with no plug: battery; wooden spoon: none', '2 marks for all four. 1 mark for two or three.', table=(['Thing', 'mains, battery or none'], [['a torch', ''], ['a fridge', ''], ['a ticking clock with no plug', ''], ['a wooden spoon', '']])))
E_.q('Noor uses a tablet in the car.\nThe car has no mains socket.',
     part(1, 'Where does the tablet get electricity?', 'from its battery', 'Also accept: battery, cells.'),
     part(1, 'Later the tablet goes off.\nWhat must Noor do at home?', 'charge it', 'Also accept: plug it in. An adult may help.'), hard=True)
E_.section('Keep safe with electricity')
def socket(x, y): return [R(x, y, 60, 50, '#fff', sw=3, rx=5), R(x + 15, y + 16, 7, 14, '#444'), R(x + 38, y + 16, 7, 14, '#444')]
E_.q('Look at the room.',
     part(2, 'Put a ring round the two dangers.', 'the cup of water tipped beside the socket; the broken (torn) lamp wire', '1 mark for each. No mark for a ring if more than two are drawn.', none=True),
     pic=draw(520, 300, L(10, 270, 510, 270, sw=4),
              socket(40, 190), poly([(115, 232), (160, 215), (178, 258), (133, 270)], '#D6E6FA', sw=3), path('M118 240 Q95 275 60 268 Q45 255 75 245 Z', '#9DC3F2', sw=2),
              art('teddy', 235, 228, 80),
              R(300, 150, 190, 14, '#E8C28A', sw=3), L(315, 164, 315, 270, sw=8), L(475, 164, 475, 270, sw=8), art('lamp', 440, 105, 100),
              path('M440 150 Q420 205 385 215', 'none', '#333', sw=6), path('M360 228 Q330 250 290 268', 'none', '#333', sw=6), L(385, 215, 394, 206, '#C97B2A', sw=3), L(385, 215, 396, 222, '#C97B2A', sw=3), L(360, 228, 357, 215, '#C97B2A', sw=3), L(360, 228, 372, 231, '#C97B2A', sw=3),
              art('book', 110, 60, 80), L(60, 100, 170, 100, sw=4)),
     alt='A room with a socket with a tipped cup of water beside it, a teddy, a lamp on a table with a wire torn in two, and a book on a shelf.')
E_.q('Mia sees a heater wire across the floor.\nHer little brother is running about.',
     part(1, 'Write one bad thing that could happen.', 'he could trip on it / pull the heater over / damage the wire / get an electric shock'),
     part(1, 'What should Mia do?', 'tell an adult', 'Also accept: ask an adult to move it. Not right: she moves the wire herself.'), hard=True)
E_.section('Making circuits')
E_.q('Look at the circuit.\nWords: cell   lamp   switch',
     part(2, 'Write the name of each part.\nP ▭\nQ ▭\nR ▭', 'P cell; Q lamp; R switch', '2 marks for all three. 1 mark for one or two. "Battery" is right for P.', none=True),
     pic=draw(440, 240, series_circuit(80, 60, 360, 180, ['cell'], ['switch']), R(345, 105, 30, 30, '#fff', '#fff'), lamp(360, 120), T(220, 26, 'P', size=28, w=700), T(405, 130, 'Q', size=28, w=700), T(220, 225, 'R', size=28, w=700)),
     alt='A circuit drawing. P is the two lines at the top, Q is the circle with a cross at the side, R is the open lever at the bottom.')
E_.q('Ben wants this lamp to light.',
     part(1, 'Draw the missing wire.', 'one wire joining the two loose ends at the bottom, so the loop goes all round', none=True),
     pic=draw(440, 230, series_circuit(80, 60, 360, 180, ['cell'], []), R(150, 170, 140, 20, '#fff', '#fff'), C(150, 180, 5, INK), C(290, 180, 5, INK), R(345, 105, 30, 30, '#fff', '#fff'), lamp(360, 120)),
     alt='A cell and a lamp joined by wires, with a gap in the bottom wire.')
def circ(x, name, kind):
    out = [series_circuit(x, 30, x + 120, 120, ['cell'], ['switch' if kind == 'open' else 'switch_closed']), R(x + 105, 60, 30, 30, '#fff', '#fff'), lamp(x + 120, 75), T(x + 60, 170, name, size=28, w=700)]
    return out + ([R(x - 12, 58, 24, 34, '#fff', '#fff'), C(x, 58, 4, INK), C(x, 92, 4, INK)] if kind == 'gap' else [])
E_.q('Here are three circuits.',
     part(1, 'In which circuit will the lamp light?', 'R'),
     part(1, 'Why is the lamp off in circuit Q?', 'There is a gap: a wire is missing or not joined.'),
     part(1, 'Ring how to light lamp P.', 'close the switch', ring=['close the switch', 'take out the cell', 'cut a wire', 'open the switch', 'take off the lamp']),
     pic=draw(520, 185, circ(25, 'P', 'open'), circ(200, 'Q', 'gap'), circ(375, 'R', 'ok')),
     alt='Three circuits, each with a cell and a lamp. P has an open switch. Q has a closed switch but a gap in one side wire. R has a closed switch and no gap.', hard=True)
E_.save()
