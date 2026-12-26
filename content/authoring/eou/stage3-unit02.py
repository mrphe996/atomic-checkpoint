import re, sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage3-unit02')
big = lambda *b: [re.sub(r'font-size="(\d+)"', lambda m: f'font-size="{max(16, int(m[1]))}"', x) for x in flat(b)]   # numbers a child can read

E_.section('Solids, liquids and gases')
E_.q('', part(2, 'Put a ring round the three solids.', 'a spoon; a biscuit; a brick', '2 marks for all three and no other. 1 mark for two of them.', ring=['a spoon', 'juice', 'a biscuit', 'air', 'honey', 'a brick']))
E_.q('Read each clue.', part(2, 'Write solid, liquid or gas in the table.', 'gas; liquid; solid', '2 marks for all three. 1 mark for two.', table=(['Clue', 'Solid, liquid or gas?'], [['It spreads out to fill a whole room.', ''], ['It can be poured. It takes the shape of a jug.', ''], ['It keeps its own shape on a table.', '']])))
E_.q('Mia holds an “empty” plastic bottle near her cheek. She squeezes it and feels a puff.', part(1, 'What comes out of the bottle?', 'air (a gas)'), part(1, 'Mia first said the bottle had nothing in it. How does the puff show this is wrong?', 'Something came out and pushed on her cheek, so there was something (air) in the bottle.', 'Accept: you can feel the air, so it was there.', lines=2), hard=True)

E_.section('Separating mixtures')
E_.q('The holes in Sam’s sieve are 5 mm wide. Sam shakes this mixture in it.', part(2, 'Put a ring round the things that stay in the sieve.', 'marble, button, walnut', '2 marks for all three and no other. 1 mark for two of them.', ring=['marble 16 mm', 'sand grain 1 mm', 'button 12 mm', 'salt grain 1 mm', 'walnut 30 mm']))
E_.q('Zara has beans, rice and flour mixed together. She has two sieves, P and Q.', part(1, 'Zara shakes the mixture in sieve P. What stays in the sieve?', 'the beans'), part(1, 'She shakes what fell through P in sieve Q. What stays in Q?', 'the rice'), part(1, 'What is in the bowl under sieve Q?', 'the flour'),
     table=(['Sieve', 'What can fall through its holes'], [['P', 'rice and flour'], ['Q', 'only flour']]), hard=True)

E_.section('Dissolving')
E_.q('Huy stirs a spoon of sugar into water. Soon he cannot see the sugar.', part(1, 'Finish the sentence. The sugar has ▭ in the water.', 'dissolved', none=True), part(1, 'Write one solid that does not dissolve in water.', 'sand / a stone / a pebble / rice / glass / metal', 'Any solid that stays in water. Do not accept sugar or salt.'))
E_.q('Noor stirs a spoon of coffee granules into water. She times how long they take to dissolve.', part(1, 'How long did it take in water at 40 °C?', '35 seconds', unit='seconds'), part(1, 'What happens to the time when the water is warmer?', 'The time gets shorter. / The coffee dissolves faster.', lines=1), part(1, 'Noor tries water at 80 °C. Ring the best guess for the time.', '10 seconds', ring=['10 seconds', '40 seconds', '50 seconds', '70 seconds', '90 seconds']),
     pic=draw(500, 290, big(bar_chart(80, 220, 390, 190, [('20 °C', 60), ('40 °C', 35), ('60 °C', 20)], 70, 10, 'water temperature', 'time in seconds', minor=5))), alt='A bar chart of the time to dissolve coffee in water at three temperatures.', hard=True)

E_.section('Filtering')
jar = [path('M150 150 L150 285 L270 285 L270 150', 'none', sw=3)]
funnel = [path('M130 50 L200 150 L200 205 L220 205 L220 150 L290 50', 'none', sw=3), path('M146 56 L210 146 L274 56', 'none', '#B07A3A', sw=3, dash='7 4')]
E_.q('Kofi pours sandy water into a funnel with filter paper.', part(1, 'Draw dots to show where the sand is at the end.', 'dots on the filter paper (inside the funnel), none in the jar', none=True), part(1, 'What is in the jar at the end?', 'water', 'Accept clean or clear water.'),
     pic=draw(500, 300, jar, funnel, L(262, 82, 360, 82, sw=1.5), T(368, 87, 'filter paper', a='start', size=18), L(272, 270, 360, 270, sw=1.5), T(368, 275, 'jar', a='start', size=18)), alt='A funnel with filter paper standing in a jar. The jar is drawn empty.')
E_.q('Sam pours muddy water through a kitchen sieve, not through filter paper.', part(2, 'What will the water under the sieve look like? Say why.', 'Still muddy (dirty). The holes of the sieve are too big, so the tiny bits of mud go through.', '1 mark for still muddy. 1 mark for: the holes are too big.', lines=2), hard=True)

E_.section('Separating materials from rocks')
E_.q('A worker crushes a rock into small bits. Only some bits have iron in them.', part(1, 'What can she use to pull out the iron bits?', 'a magnet', lines=1), part(1, 'Why do the other bits stay behind?', 'They have no iron in them, so the magnet does not pull them.', 'Accept: they are not magnetic.', lines=1))
E_.q('Salt workers fill a shallow pond with sea water. The sun shines for weeks.', part(1, 'The water dries up. What is left in the pond?', 'salt'), part(2, 'Then heavy rain fills the pond again. What happens to the salt? Say why.', 'It dissolves in the rain water, because salt dissolves in water. You cannot see it any more.', '1 mark for: it dissolves. 1 mark for: salt dissolves in water.', lines=2), hard=True)
E_.save()
