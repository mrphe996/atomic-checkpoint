import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage5-unit03')
E_.section('Gases')
E_.q('A pump blows bubbles of air into a fish tank. Water plants grow in the tank.', part(1, 'Which gas in the bubbles do the fish need to breathe?', 'oxygen'), part(1, 'Which gas do the plants take in to make food?', 'carbon dioxide'))
E_.q('Box K shows the particles in a liquid.', part(2, 'In box L, draw the particles of a gas.', 'a few dots, far apart, spread all over the box', '1 mark for dots far apart. 1 mark for dots spread all over the box, not in a heap at the bottom.', none=True),
     pic=draw(520, 210, particle_box(40, 10, 190, 160, 'liquid', n=30, r=10, seed=4), R(300, 10, 190, 160, '#F5F8FD', sw=2), T(135, 200, 'K', size=21, w=700), T(395, 200, 'L', size=21, w=700)), alt='Box K has many dots close together at the bottom. Box L is empty.')
funnel = draw(520, 260, path('M180 110 L180 240 L340 240 L340 110 L285 85 L285 62 L235 62 L235 85 Z', 'none', sw=3), poly([(185, 15), (335, 15), (266, 80), (254, 80)], '#CFE6F7', sw=3), R(254, 80, 12, 55, '#fff', sw=2.5), R(232, 56, 56, 16, '#C98F5A', sw=2),
    T(90, 45, 'water', size=19), L(125, 40, 215, 35, sw=1.5), T(90, 100, 'clay seal', size=19), L(135, 92, 232, 66, sw=1.5), T(90, 190, 'bottle', size=19), L(125, 186, 180, 180, sw=1.5))
E_.q('Tom seals a funnel into an empty bottle with clay. He pours water into the funnel. Very little water goes down.', part(1, 'Why can the water not go into the bottle?', 'The bottle is full of air. The air takes up space and cannot get out.', lines=1),
     part(1, 'What can Tom do so that the water runs in?', 'Make a gap in the clay (or a hole in the bottle) so the air can get out.', lines=1), pic=funnel, alt='A funnel full of water fits into a bottle. Clay seals the gap between the funnel and the bottle neck.', hard=True)

E_.section('Properties of water')
E_.q('Pure water is heating in a pan. It has just started to boil.', part(1, 'What temperature does the thermometer show?', '100 °C', 'The top of the red line is at 100.', unit='°C'), part(1, 'The water boils for two more minutes. What temperature does it show then?', '100 °C', 'It stays the same while the water boils.', unit='°C'),
     pic=draw(230, 300, [x.replace('font-size="13"', 'font-size="17"') for x in thermometer(100, 30, 250, 100, lo=0, hi=120, step=10, label_step=20)]), alt='A thermometer marked from 0 to 120 degrees Celsius, in steps of 10. The red line reaches one of the marks.')
E_.q('Omar puts a cup of pure water in a freezer. He reads its temperature every 10 minutes.', part(1, 'At what temperature does this water freeze?', '0 °C', unit='°C'), part(1, 'What is in the cup at 30 minutes?', 'Ice and water together: it is still freezing.', 'Both ice and water must be named.', lines=1), part(1, 'What is in the cup at 60 minutes?', 'ice only (all solid)'),
     table=(['Time in minutes', '0', '10', '20', '30', '40', '50', '60'], [['Temperature in °C', '18', '7', '0', '0', '0', '−4', '−11']]))
E_.q('Mia sees a white cloud just above a boiling kettle. She says, “That white cloud is water vapour.”', part(1, 'Can we see water vapour?', 'No. Water vapour is an invisible gas.'), part(1, 'What is the white cloud made of?', 'tiny drops of liquid water', 'The vapour has cooled and condensed.', lines=1), hard=True)

E_.section('Evaporation and condensation')
cycle = draw(560, 300, C(60, 50, 28, '#FFE08A', sw=2), [L(60 + 36 * math.cos(a), 50 + 36 * math.sin(a), 60 + 48 * math.cos(a), 50 + 48 * math.sin(a), sw=2) for a in (i * math.pi / 4 for i in range(8))],
    path('M0 240 Q60 225 120 240 T240 240 L300 275 L0 275 Z', '#9DC3F2', sw=2), poly([(240, 260), (430, 110), (560, 260)], '#BFE3C6', sw=2.5), T(80, 266, 'sea', size=19),
    [C(x, y, r, '#E8EDF5', '#7A879A', sw=2) for x, y, r in ((245, 65, 28), (280, 52, 34), (315, 68, 28), (385, 55, 30), (420, 62, 26))],
    arrow(130, 215, 215, 95, sw=4), arrow(400, 90, 418, 135, sw=4), [L(x, y, x - 6, y + 14, '#1F5FBF', sw=3) for x, y in ((380, 92), (440, 92), (455, 115), (370, 115))],
    T(140, 140, 'P', size=24, w=700), T(281, 118, 'Q', size=24, w=700), T(475, 90, 'R', size=24, w=700))
E_.q('The picture shows the water cycle.', part(1, 'P: water from the sea turns into a gas. Name this change.', 'evaporation'), part(1, 'Q: the gas cools and makes clouds. Name this change.', 'condensation (the gas turns into drops)'), part(1, 'R: what is falling from the cloud?', 'rain (precipitation)'),
     pic=cycle, alt='The Sun, the sea and a hill. An arrow P goes up from the sea. Q is under the clouds. At R drops fall from a cloud onto the hill.')
E_.q('Sam puts 80 ml of water in each of three same dishes. He measures what is left after one day.', part(1, 'Which dish lost the most water?', 'dish K'), part(1, 'Why did dish M lose almost no water?', 'The lid stops the water vapour getting away.', 'Accept: the water vapour condenses on the lid and drips back.', lines=1),
     table=(['Dish', 'Place', 'Water left'], [['K', 'sunny, no lid', '35 ml'], ['L', 'shady, no lid', '60 ml'], ['M', 'sunny, with a lid', '79 ml']]))
E_.q('Zara wants to find out if wind makes a wet sock dry faster. She has two same socks, a fan and a kitchen scale.', part(1, 'What will be different for the two socks?', 'one has the fan (wind) and one does not'), part(1, 'Write one thing she must keep the same.', 'the amount of water in each sock / the place (warmth) / how the sock is spread out / the drying time', 'Any one. The sock itself is given, so do not accept it.'),
     part(1, 'How can she use the scale to compare the socks?', 'Weigh each sock before and after: the one that loses more mass dried faster.', lines=2), hard=True)

E_.section('Solutions')
E_.q('Leo stirs sugar and chalk powder into water. He pours the mixture through filter paper.', part(1, 'What stays in the filter paper?', 'the chalk'), part(1, 'What goes through the paper?', 'sugar solution (water with the sugar dissolved in it)', 'Both water and sugar are needed.', lines=1))
E_.q('Noor tests if sugar dissolves faster in warm water. She stirs the warm cup but not the cold cup.', part(2, 'Why is her test not fair? How can she fix it?', 'Only one cup is stirred. Stir both cups in the same way (or stir neither).', '1 mark for: only one cup is stirred. 1 mark for: treat both cups the same.', lines=1))
E_.q('Ana puts a cup with 100 g of water on a scale. She stirs in 6 g of salt until she cannot see it.', part(1, 'What is the mass of the water and salt now?', '106 g', '100 + 6 = 106', unit='g'),
     part(1, 'She cannot see the salt. How does the scale show that it is still there?', 'The mass is 6 g more than the water alone.', 'Accept "the mass went up" or "it is 106 g, not 100 g".', lines=1), hard=True)
E_.save()
