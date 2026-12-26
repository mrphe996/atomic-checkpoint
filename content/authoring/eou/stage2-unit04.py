import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage2-unit04')
E_.section('Comparing animals')
E_.q('Think about these animals.', part(2, 'Fill in the table.', 'hen: 2, yes; cow: 4, no; butterfly: 6, yes; spider: 8, no', '2 marks for all eight boxes. 1 mark for five, six or seven.', table=(['Animal', 'How many legs?', 'Wings? yes or no'], [['a hen', '', ''], ['a cow', '', ''], ['a butterfly', '', ''], ['a spider', '', '']])))
E_.q('Look at the duck and the fish.',
     part(1, 'Both of them can ▭.', 'swim', 'Also accept: see / eat / grow / move.', none=True),
     part(1, 'Only the duck has ▭.', 'feathers', 'Also accept: wings / legs / a beak.', none=True),
     pic=cards(('duck', 'duck'), ('fish', 'fish'), cols=2), alt='A duck on water and a fish.', hard=True)
E_.section('Growing')
E_.q('A frog changes as it grows.', part(2, 'Write 1, 2, 3 and 4 in the boxes.', '3, 1, 4, 2 (from top to bottom)', 'Order: egg (1), tadpole (2), tadpole with legs (3), frog (4). 2 marks all correct. 1 mark if two are correct.', order=['tadpole with legs', 'egg in the pond', 'frog', 'tadpole with no legs']))
E_.q('Tom is measured on three birthdays.',
     part(1, 'How tall was Tom at age 4?', '100 cm', 'Accept 100.'),
     part(1, 'How much did Tom grow from 4 to 6?', '15 cm', 'Accept 15.'),
     part(1, 'Tom\'s dad was 180 cm last year.\nTom\'s dad is an adult.\nRing how tall he is now.', '180 cm', 'Adults have stopped growing.', ring=['90 cm', '140 cm', '180 cm', '195 cm', '210 cm']),
     table=(['Age', '2', '4', '6'], [['Height', '85 cm', '100 cm', '115 cm']]), hard=True)
E_.section('Inheriting characteristics')
def bunny(x, y, fill, long, name):
    h = 56 if long else 16
    return [E(x - 17, y - 26 - h / 2, 11, h / 2 + 8, fill, sw=2.5), E(x + 17, y - 26 - h / 2, 11, h / 2 + 8, fill, sw=2.5), C(x, y, 36, fill, sw=2.5), C(x - 13, y - 6, 4, INK), C(x + 13, y - 6, 4, INK), poly([(x - 6, y + 9), (x + 6, y + 9), (x, y + 16)], '#F19A9A', sw=1.5), T(x, y + 66, name, size=21, w=700)]
E_.q('Here are a mother and father rabbit.',
     part(1, 'Which young rabbit is probably not theirs?', 'R'),
     part(1, 'Say why.', 'Both parents have long ears, but R has short ears.', 'Accept: its ears are not like its parents\' ears.'),
     pic=draw(520, 385, bunny(170, 108, '#FFFFFF', True, 'mother'), bunny(350, 108, '#B9B9B9', True, 'father'), L(20, 190, 500, 190, dash='6 6'), bunny(90, 300, '#FFFFFF', True, 'P'), bunny(260, 300, '#B9B9B9', True, 'Q'), bunny(430, 300, '#B9B9B9', False, 'R')),
     alt='A white mother rabbit and a grey father rabbit, both with long ears. Young P is white with long ears, Q grey with long ears, R grey with very short ears.')
E_.q('Ana has dimples like Mum.\nMum can play the piano. Ana cannot yet.',
     part(2, 'Write inherit or learn in each box.', 'dimples: inherit; playing the piano: learn', '1 mark for each box.', table=(['Thing', 'Inherit or learn?'], [['dimples', ''], ['playing the piano', '']])),
     part(1, 'Ana wants to play the piano.\nWhat must Ana do?', 'practise / have lessons / learn'), hard=True)
E_.section('Keeping healthy')
E_.q('Germs can pass from one person to another.', part(2, 'Tick the three things that stop germs spreading.', 'wash hands with soap; sneeze into a tissue; put used tissues in a bin', '2 marks for all three and no other. 1 mark for two of them.', tick=['wash hands with soap', 'share one cup', 'sneeze into a tissue', 'lick your fingers', 'put used tissues in a bin']))
E_.q('This is Kofi\'s Saturday.', part(2, 'Write two things Kofi should change.', 'any two: eat fruit or vegetables (fewer sweets); play or move more (less TV); go to bed earlier', '1 mark for each different change.', lines=2),
     table=(['Time', 'What Kofi did'], [['morning', 'ate sweets for breakfast'], ['all day', 'sat and watched TV'], ['night', 'went to bed at midnight']]), hard=True)
E_.section('Teeth')
def tooth(x, kind, name):
    top = {'flat': f'M{x-34} 40 L{x+34} 40', 'point': f'M{x-34} 62 L{x} 18 L{x+34} 62', 'wide': f'M{x-58} 46 Q{x-38} 18 {x-18} 44 Q{x} 62 {x+18} 44 Q{x+38} 18 {x+58} 46'}[kind]
    w = 58 if kind == 'wide' else 34
    return [path(f'{top} L{x+w-8} 100 L{x+w-18} 150 L{x} 108 L{x-w+18} 150 L{x-w+8} 100 Z', '#FFFDF2', sw=3.5), T(x, 185, name, size=24, w=700)]
E_.q('Look at the shapes of three teeth.', part(2, 'Write P, Q or R in each box.', 'cuts: P; tears: Q; grinds: R', '2 marks for all three. 1 mark for one.', table=(['Job', 'Tooth'], [['cuts a bite of apple', ''], ['tears tough meat', ''], ['grinds food up small', '']])),
     pic=draw(500, 195, tooth(80, 'flat', 'P'), tooth(220, 'point', 'Q'), tooth(390, 'wide', 'R')), alt='Tooth P has a flat straight edge. Tooth Q has a point. Tooth R is wide with a bumpy top.')
E_.q('A dentist looks at three children.',
     part(1, 'Which child has the most holes?', 'Leo'),
     part(1, 'Ring what Leo should do.', 'brush twice a day', ring=['eat more sweets', 'brush twice a day', 'stop drinking water', 'never see a dentist', 'brush once a week']),
     part(1, 'Mia stops eating sweets.\nMust Mia still brush? Write yes or no.', 'yes', 'Other food and germs stay on teeth, so brushing is still needed.'),
     table=(['Child', 'Brushes each day', 'Sweets each day', 'Holes'], [['Mia', '2', '1', '0'], ['Leo', '1', '6', '3'], ['Noor', '2', '3', '1']]), hard=True)
E_.save()
