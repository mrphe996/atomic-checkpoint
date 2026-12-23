import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit13')
E_.section('Addition by counting on')
E_.q('Count on from the bigger number.', part(1, '12 + 5 = ☐', '17', none=True), part(1, '2 + 16 = ☐', '18', none=True))
E_.q('Look at the number cards.', part(1, 'Ring two cards that add to 17.', '9 and 8', 'Both cards for the mark.', ring=['4', '9', '6', '8', '12']), part(1, 'Write them. Bigger number first.\n☐ + ☐ = 17', '9 + 8 = 17', none=True), hard=True)
E_.section('Subtraction by counting back')
E_.q('There are 15 balloons.\n6 balloons pop.', part(1, 'Cross out the balloons that pop.', 'any 6 balloons crossed out', none=True), part(1, 'How many balloons are left?', '9'), pic=many(('balloon', 15), per=8, size=50), alt='Two rows of balloons.')
E_.q('Some of these make 8.', part(2, 'Ring all that make 8.', '12 − 4, 17 − 9 and 11 − 3', '2 marks for all three and no other. 1 mark for two.', ring=['12 − 4', '15 − 6', '17 − 9', '11 − 3', '14 − 5']), hard=True)
E_.section('Using the number line')
nl = lambda y: [L(10, y, 490, y, sw=2.5)] + [[L(20 + i * 23, y - 8, 20 + i * 23, y + 8, sw=2), T(20 + i * 23, y + 32, str(i), size=17, w=600)] for i in range(21)]
E_.q('Use the number line for 9 + 6.', part(1, 'Draw the jumps.', '6 jumps of one from 9 to 15 (or one jump of 6)', none=True), part(1, '9 + 6 = ☐', '15', none=True), pic=draw(500, 130, nl(85)), alt='A number line from 0 to 20.')
jumps = [path(f'M{20 + i * 23} 75 Q{20 + (i - .5) * 23} 35 {20 + (i - 1) * 23} 75', 'none', '#1F5FBF', sw=3) for i in range(18, 11, -1)]
E_.q('A frog jumps back on this line.', part(2, 'Write the take away it shows.\n☐ − ☐ = ☐', '18 − 7 = 11', '2 marks for all three numbers. 1 mark for two.', none=True), pic=draw(500, 130, nl(85), jumps, art('frog', 434, 28, 46)), alt='A number line from 0 to 20. A frog makes small jumps going back.', hard=True)
E_.section('Money')
E_.q('Here are some coins.', part(1, 'How much money is this?\n☐ c', '14c', none=True), pic=coins(10, 2, 1, 1), alt='Four coins.')
E_.q('A pencil costs 12c.', part(1, 'Draw coins to pay 12c.\nWrite a number on each coin.', 'any coins (1c, 2c, 5c, 10c) that make 12c, e.g. 10c and 2c', none=True), pic=draw(500, 150, R(10, 10, 480, 130, '#fff', '#777', sw=2, rx=14, dash='7 6')), alt='An empty box to draw coins in.')
E_.q('Leo has these two coins.\nLeo buys the kite.', part(1, 'How much money does Leo have?\n☐ c', '15c', none=True), part(1, 'How much money is left?\n☐ c', '6c', '15c take away 9c.', none=True),
     pic=draw(500, 150, C(60, 75, 40, '#FFE9B0', sw=3), T(60, 83, '10c', size=24, w=700), C(160, 75, 34, '#FFE9B0', sw=3), T(160, 83, '5c', size=24, w=700), art('kite', 340, 75, 130), R(410, 55, 75, 42, '#fff', sw=2.5, rx=6), T(447, 84, '9c', size=26, w=700)), alt='A 10c coin, a 5c coin and a kite with a price of 9c.', hard=True)
E_.save()
