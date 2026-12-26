import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit14')
E_.section('Venn diagrams, Carroll diagrams and pictograms')
E_.q('Three children found shells.\nOne picture shows one shell.', part(1, 'How many shells did Kofi find?', '5'), part(1, 'Who found the most shells?', 'Mia'), pic=pictogram({'Kofi': ('shell', 5), 'Sam': ('shell', 3), 'Mia': ('shell', 7)}), alt='A pictogram of shells for Kofi, Sam and Mia.')
E_.q('Sort the animals.', part(2, 'Write each name in a box.', 'Can fly: bird, bee. Cannot fly: cat, elephant.', '2 marks for all four. 1 mark for two or three. Spelling does not matter.', table=(['Can fly', 'Cannot fly'], [['', ''], ['', '']])), pic=cards(('bird', 'bird'), ('cat', 'cat'), ('bee', 'bee'), ('elephant', 'elephant')), alt='Pictures of a bird, a cat, a bee and an elephant with their names.')
E_.q('Think about the Cannot fly box.', part(1, 'Write one more animal for it.', 'any animal that cannot fly: dog, fish, cow, frog …', 'Spelling does not matter.'))
things = [[art(a, 62 + i * 125, 40, 70), T(62 + i * 125, 100, t, size=22, w=700)] for i, (a, t) in enumerate([('ball', 'P'), ('banana', 'Q'), ('orange', 'R'), ('book', 'S')])]
E_.q('Sort P, Q, R and S.\nThe box holds all of them.', part(2, 'Write each letter in its place.', 'P in Round only; R in both rings (the middle); Q in Can eat only; S outside both rings', '2 marks for all four. 1 mark for two or three.', none=True),
     pic=draw(500, 390, things, R(8, 120, 484, 262, '#fff', '#777', sw=2), C(190, 270, 100, 'none', '#1F5FBF', sw=3), C(310, 270, 100, 'none', '#C0392B', sw=3), T(105, 150, 'Round', size=22, w=700), T(400, 150, 'Can eat', size=22, w=700)),
     alt='Four things called P, Q, R and S: a ball, a banana, an orange and a book. Under them are two empty crossing rings, Round and Can eat.', hard=True)
E_.section('Lists, tables and block graphs')
E_.q('The graph shows the weather.\nOne block is one day.', part(1, 'How many days were sunny?', '6'), part(1, 'How many more sunny days than rainy?', '4'), pic=blockgraph({'sunny': 6, 'rainy': 2, 'cloudy': 5}, ylabel='days'), alt='A block graph of sunny, rainy and cloudy days.')
fruit = ['apple', 'pear', 'apple', 'banana', 'apple', 'banana', 'pear', 'apple', 'banana']
E_.q('This is Huy\'s list of fruit.', part(2, 'Count the fruit. Fill in the table.', 'apple 4, pear 2, banana 3', '2 marks for all three. 1 mark for two.', table=(['Fruit', 'How many?'], [['@apple', ''], ['@pear', ''], ['@banana', '']])), pic=draw(500, 70, [art(a, 30 + i * 55, 35, 48) for i, a in enumerate(fruit)]), alt='A row of apples, pears and bananas, mixed up.')
E_.q('The table shows books Ana read.', part(1, 'On which day did Ana read most?', 'Tuesday'), part(1, 'How many books did Ana read altogether?', '10'), table=(['Day', 'Books'], [['Monday', '2'], ['Tuesday', '5'], ['Wednesday', '3']]))
E_.q('9 children pick how they travel.\nEach child picks one.', part(1, 'Draw the blocks for bike.', '3 blocks', '9 children take away 4 and 2 leaves 3.', none=True), part(1, 'Which way did most children pick?', 'bus'), pic=blockgraph({'bus': 4, 'car': 2, 'bike': 0}, ylabel='children'), alt='A block graph with blocks for bus and car. The bike column is empty.', hard=True)
E_.save()
