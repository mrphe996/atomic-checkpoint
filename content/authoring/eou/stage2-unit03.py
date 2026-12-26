import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage2-unit03')
E_.section('Natural and made materials')
E_.q('Where did each material start?', part(2, 'Draw lines to match.\nOne is not needed.', 'wool hat – sheep; wooden ruler – tree; glass jar – sand', '2 marks for all three. 1 mark for one or two.', match=(['wool hat', 'wooden ruler', 'glass jar'], ['sand', '@cow', '@tree', '@sheep'])))
E_.q('A brick starts as clay in the ground.',
     part(2, 'Write 1, 2, 3 and 4 in the boxes.', '3, 1, 4, 2 (from top to bottom)', 'Order: dig (1), press into a block (2), bake (3), build (4). 2 marks all correct. 1 mark if two are correct.', order=['The block is baked until hard.', 'Clay is dug from the ground.', 'The brick is used in a wall.', 'The clay is pressed into a block.']),
     part(1, 'Is a brick natural or made?', 'made'), hard=True)
E_.section('Properties of materials')
E_.q('Think about each thing.', part(2, 'Write yes or no in each box.', 'glass jar: no, yes; wool scarf: yes, no; metal spoon: no, no; thin plastic bag: yes, yes', '2 marks for all eight boxes. 1 mark for five, six or seven.', table=(['Thing', 'Easy to bend?', 'See-through?'], [['a glass jar', '', ''], ['a wool scarf', '', ''], ['a metal spoon', '', ''], ['a clear plastic bag', '', '']])))
E_.q('Zara has a secret thing.\nIt is hard. You can see through it.\nIt breaks if you drop it.',
     part(1, 'Which material is it?', 'glass'),
     part(1, 'Write one property of a metal pan.', 'hard / strong / shiny / waterproof / stiff', 'Any one. "Not see-through" is also right.'), hard=True)
E_.section('Using the right material')
E_.q('Look at the parts of a bike.', part(2, 'Draw lines to the best material.\nOne is not needed.', 'tyre – rubber; frame – strong metal; lamp cover – clear plastic', '2 marks for all three. 1 mark for one.', match=(['tyre', 'frame', 'front of the lamp'], ['clear plastic', 'rubber', 'paper', 'strong metal'])), pic=draw(360, 180, art('bike', 150, 90, 200), C(222, 72, 11, '#FFE45C', sw=3), L(233, 70, 270, 58, sw=2), T(310, 64, 'lamp', size=22, w=700)), alt='A bike with a lamp on the front.')
E_.q('Lan needs a roof for a rabbit house.',
     part(1, 'Which material is best? Write the letter.', 'R'),
     part(1, 'Say why it is the best.', 'It keeps water out and it is strong.', 'Both ideas are needed.'),
     part(1, 'Ring what rain would do to roof S.', 'go through it', ring=['go through it', 'run off it', 'turn it to glass', 'make it stronger', 'turn it to wood']),
     table=(['Material', 'Keeps water out?', 'Strong?'], [['P  card', 'no', 'yes'], ['Q  thin plastic', 'yes', 'no'], ['R  wood', 'yes', 'yes'], ['S  cotton cloth', 'no', 'no']]), hard=True)
E_.section('Testing materials')
E_.q('Huy drips water on three cloths.\nHe counts the drops each cloth holds.',
     part(1, 'How many drops did cloth Q hold?', '9'),
     part(1, 'Which cloth is best for a rain hat?', 'Q'),
     part(1, 'How many more drops did Q hold than P?', '6'),
     pic=blockgraph({'cloth P': 3, 'cloth Q': 9, 'cloth R': 5}, 'drops'), alt='A block graph of drops for three cloths.')
E_.q('Leo tests which paper soaks up more water.\nHe uses a big piece of kitchen paper.\nHe uses a tiny piece of newspaper.',
     part(1, 'Why is this test not fair?', 'The two pieces are not the same size.'),
     part(1, 'Ring one more thing to keep the same.', 'the amount of water', ring=['the day', 'the amount of water', 'the name of the test', 'the pencil', 'the chair']),
     pic=draw(500, 135, R(60, 20, 150, 80, '#fff', sw=3), T(135, 125, 'kitchen paper', size=22, w=700), R(345, 70, 40, 30, '#D9D9D9', sw=3), T(365, 125, 'newspaper', size=22, w=700)),
     alt='A large piece of kitchen paper and a very small piece of newspaper, side by side.', hard=True)
E_.section('Changing materials')
E_.q('Some things pour and some keep their shape.', part(2, 'Write solid or liquid in each box.', 'honey: liquid; metal spoon: solid; cooking oil: liquid; ice cube: solid', '2 marks for all four. 1 mark for two or three.', table=(['Thing', 'Solid or liquid?'], [['honey', ''], ['a metal spoon', ''], ['cooking oil', ''], ['an ice cube', '']])))
E_.q('Ana puts six ice cubes in a warm cup.',
     part(1, 'How many ice cubes melted in 10 minutes?', '4'),
     part(1, 'What is in the cup after 20 minutes?', 'water', 'Also accept: liquid.'),
     part(1, 'Ana wants ice again.\nWhat should she do?', 'put the water in a freezer'),
     table=(['Time', 'Ice cubes left'], [['at the start', '6'], ['after 10 minutes', '2'], ['after 20 minutes', '0']]), hard=True)
E_.save()
