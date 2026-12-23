import sys; sys.path.insert(0, 'tools')
from pc_print import *
from camday_draw import series_circuit, forcemeter, measuring_cylinder, cell, lamp, switch, wire
E_ = UnitTest('stage6-unit05')
big = lambda xs: [re.sub(r'font-size="(\d+)"', lambda m: f'font-size="{max(17, int(m[1]))}"', x) for x in flat(xs)]

E_.section('Mass and weight')
E_.q('', part(1, 'Write kg or N. Amy’s mass is 35 ▭.', 'kg', none=True), part(1, 'Write kg or N. Amy’s weight on Earth is about 350 ▭.', 'N', none=True))
E_.q('A bag of apples hangs from a forcemeter. On Earth, a 100 g mass weighs about 1 N.', part(1, 'What is the weight of the bag?', '7 N', unit='N'), part(1, 'What is the mass of the bag, in grams?', '700 g', unit='g'),
     pic=draw(260, 410, big(forcemeter(130, 40, 7, vmax=10, major=1, minor=0.5, length=250))), alt='A forcemeter from 0 to 10 N holding a load. The pointer is part of the way down the scale.')
E_.q('Omar’s school bag has a mass of 6 kg. Omar says, “On the Moon its mass will be about 1 kg.”', part(1, 'What is the mass of the bag on the Moon?', '6 kg', unit='kg'), part(2, 'Why is the bag easier to lift on the Moon?', 'The Moon’s gravity is weaker than the Earth’s, so the bag weighs less there.', '1 mark for: weaker gravity. 1 mark for: smaller weight.', lines=2), hard=True)

E_.section('The effects of forces')
E_.q('A book rests on a table. It does not move.', part(2, 'Draw two arrows on the picture to show the forces on the book.', 'one arrow down (weight) and one arrow up (the push of the table), the same length, starting at the book', '1 mark for: one arrow up and one arrow down. 1 mark for: the two arrows are the same length.', none=True),
     pic=draw(420, 260, R(150, 100, 140, 36, '#9DC3F2', sw=2.5), T(220, 124, 'book', size=19, w=700), R(60, 136, 320, 16, '#D9C3A0', sw=2.5), R(80, 152, 14, 95, '#D9C3A0'), R(346, 152, 14, 95, '#D9C3A0')), alt='A book lying on a table.')
crate = lambda y, t, l, r: [R(220, y, 100, 56, '#FFE08A', sw=2.5), T(270, y + 36, t, size=24, w=700), arrow(218, y + 28, 218 - l * 20, y + 28, '#C0392B', 4), arrow(322, y + 28, 322 + r * 20, y + 28, '#1F5FBF', 4), T(218 - l * 10, y + 16, f'{l} N', size=19), T(322 + r * 10, y + 16, f'{r} N', size=19)]
E_.q('Each box is moving to the right. The arrows show the forces on it.', part(1, 'Which box has balanced forces?', 'P'), part(1, 'Which box is speeding up?', 'Q'), part(1, 'Which box is slowing down?', 'R'),
     pic=draw(540, 250, crate(10, 'P', 5, 5), crate(90, 'Q', 2, 8), crate(170, 'R', 7, 3)), alt='Box P: 5 N to the left and 5 N to the right. Box Q: 2 N left and 8 N right. Box R: 7 N left and 3 N right.')
E_.q('Mia drops two sheets of the same paper from the same height. One is flat. One is crushed into a ball.', part(1, 'Which sheet lands first?', 'the crushed ball'), part(2, 'Why does it land first? Use the words air resistance.', 'The ball has a smaller surface, so there is less air resistance on it. The flat sheet pushes against more air and is slowed more.', '1 mark for: less air resistance on the ball. 1 mark for: the flat sheet has a bigger surface pushing on the air.', lines=2), hard=True)

E_.section('Floating and sinking')
E_.q('A toy duck floats still on water. Two forces act on it.', part(1, 'Force K pushes up. What is its name?', 'upthrust'), part(1, 'Force L pulls down. What is its name?', 'weight', 'Also accept: gravity.'),
     pic=draw(420, 250, R(40, 140, 340, 90, '#CFE6F7', '#1F5FBF', sw=2), E(210, 135, 70, 36, '#FFE08A', sw=2.5), C(262, 92, 28, '#FFE08A', sw=2.5), C(270, 85, 4, INK), poly([(288, 92), (318, 100), (288, 108)], '#F6A96B', sw=2),
              arrow(180, 150, 180, 40, '#C0392B', 5), T(160, 55, 'K', size=24, w=700), arrow(230, 130, 230, 240, '#1F5FBF', 5), T(252, 228, 'L', size=24, w=700)), alt='A toy duck floating on water, with arrow K pointing up and arrow L pointing down.')
cyl = lambda x, v, t: [big(measuring_cylinder(x, 40, 230, v, lo=0, hi=100, step=2, label_step=20)), T(x + 35, 290, t, size=19, w=700)]
E_.q('Lan puts a stone into a measuring cylinder of water. The stone sinks to the bottom.', part(1, 'How much water does the stone displace?', '20 cm³ (20 ml)', '70 − 50 = 20.', unit='cm³'), part(1, 'What would happen to the water level with a bigger stone?', 'It would rise higher.'),
     pic=draw(440, 305, cyl(80, 50, 'before'), cyl(290, 70, 'after'), E(325, 232, 26, 17, '#9AA6B5', sw=2.5)), alt='Two measuring cylinders marked in cubic centimetres. The first holds water only. The second holds the same water and a stone, and the level is higher.')
E_.q('Tom puts coins into a foil boat, one at a time. With the tenth coin the boat sinks.', part(2, 'Why does the boat sink? Write about the forces on it.', 'The coins make the weight bigger until it is more than the biggest upthrust the water can give the boat.', '1 mark for: the weight gets bigger. 1 mark for: the weight is now more than the upthrust.', lines=2), part(1, 'Write one change to the boat so that it holds more coins.', 'make it wider or bigger / give it higher sides', 'The boat must push aside more water.', lines=1), hard=True)

E_.section('Different circuits and circuit diagrams')
E_.q('Draw the circuit symbol for each part in the table.', part(3, 'Draw one symbol in each empty box.', 'cell: one long thin line beside one short thick line; lamp: a circle with a cross; open switch: two dots with a line lifted from one dot', '1 mark for each symbol.', table=(['Part', 'Symbol'], [['a cell', ''], ['a lamp', ''], ['an open switch', '']])))
circuit = [wire(60, 40, 195, 40), cell(200, 40), wire(205, 40, 340, 40), wire(60, 40, 60, 220), wire(340, 40, 340, 220), wire(60, 130, 185, 130), lamp(200, 130), wire(215, 130, 340, 130), wire(60, 220, 112, 220), switch(130, 220, False), wire(148, 220, 245, 220), lamp(260, 220), wire(275, 220, 340, 220),
           T(200, 108, 'K', size=22, w=700), T(260, 260, 'L', size=22, w=700), T(130, 260, 'switch', size=19)]
E_.q('Look at the circuit.', part(1, 'The switch is open. Which lamp is lit, K or L?', 'K'), part(1, 'Are lamps K and L joined in series or in parallel?', 'in parallel'), pic=draw(400, 272, circuit), alt='A circuit with a cell and two branches. One branch has lamp K. The other branch has an open switch and lamp L.')
E_.q('Noor has one lamp and three cells in a series circuit. Then Noor adds a second lamp in series.', part(1, 'What happens to the brightness of the first lamp?', 'It gets dimmer.'), part(1, 'How can Noor join the two lamps so that both are bright again?', 'join them in parallel', 'Accept: each lamp on its own branch.'), part(1, 'Why must Noor never join the circuit to a wall socket?', 'Mains voltage is very high and can give a deadly electric shock.', 'Accept: it is dangerous, it can kill or start a fire.', lines=1), hard=True)
E_.save()
