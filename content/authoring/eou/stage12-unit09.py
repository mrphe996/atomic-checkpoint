import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit09')
E_.section('Venn diagrams, lists and tables')
bugs = ['butterfly', 'ladybird', 'bird', 'ladybird', 'bird', 'butterfly', 'ladybird', 'butterfly', 'ladybird', 'ladybird', 'bird', 'ladybird', 'butterfly']
E_.q('Kofi saw these animals in the garden.', part(2, 'Count them. Write the numbers in the table.', 'ladybirds 6, butterflies 4, birds 3', '2 marks for all three. 1 mark for two right.', table=(['Animal', 'How many?'], [['ladybird', ''], ['butterfly', ''], ['bird', '']])),
     pic=draw(470, 215, [art(a, 45 + i % 5 * 92 + (i // 5 % 2) * 12, 40 + i // 5 * 68, 58) for i, a in enumerate(bugs)]), alt='A mixed group of ladybirds, butterflies and birds.')
E_.q('The table shows the shells three children found.', part(1, 'Who found the most shells?', 'Ana'), part(1, 'How many shells did Mai and Omar find altogether?', '19', '8 + 11 = 19.'), table=(['Name', 'Shells'], [['Mai', '8'], ['Ana', '15'], ['Omar', '11']]))
E_.q('The Venn diagram shows what children play.', part(1, 'Write the names of children who play both.', 'Sam and Mia', 'Both names are needed. Any order.'), part(1, 'How many children play drums?', '4', 'Sam and Mia play drums too.'), part(1, 'Who plays no drums and no football?', 'Ana'),
     pic=venn('drums', 'football', A=('Leo', 'Noor'), AB=('Sam', 'Mia'), B=('Tom', 'Huy', 'Lan'), outside=('Ana',)), alt='A Venn diagram with the rings drums and football. Names are in the rings. One name is outside both rings.')
E_.q('Sort the numbers into the Venn diagram.', part(2, 'Write 4, 7, 12 and 15 in the right places.', '4: in the middle. 7: only in "less than 10". 12: only in "even". 15: outside both rings.', '2 marks for all four. 1 mark for two or three.', none=True), part(1, 'Write one more number for the middle.', '2, 6 or 8', 'Accept 0 too. The number must be even and less than 10.'),
     pic=venn('even', 'less than 10'), alt='An empty Venn diagram with two rings: even, and less than 10.', hard=True)
E_.section('Pictograms and block graphs')
E_.q('Each book in the pictogram means 2 books.', part(1, 'How many books did Tom read?', '12'), part(1, 'How many more books did Tom read than Leo?', '6', 'Tom read 12 and Leo read 6.'),
     pic=pictogram({'Mai': ('book', 4), 'Tom': ('book', 6), 'Leo': ('book', 3)}), alt='A pictogram of books: 4 pictures for Mai, 6 for Tom and 3 for Leo.')
E_.q('Lan writes down the weather.', part(1, 'Draw the blocks for the cloudy days.', '4 blocks in the cloudy column, up to the number 4', 'The blocks should sit one on top of another. Colour is not needed.', none=True),
     table=(['Weather', 'Days'], [['sunny', '6'], ['rainy', '3'], ['cloudy', '4']]), pic=blockgraph({'sunny': 6, 'rainy': 3, 'cloudy': 0}, 'days'), alt='A block graph with a column for sunny days and a column for rainy days. The cloudy column is empty.')
E_.q('The block graph shows how children get to school.', part(1, 'How do the fewest children get to school?', 'bike'), part(1, 'How many children are there altogether?', '17', '7 + 5 + 2 + 3 = 17.'),
     pic=blockgraph({'walk': 7, 'bus': 5, 'bike': 2, 'car': 3}, 'children'), alt='A block graph with four columns: walk, bus, bike and car.')
E_.q('This pictogram shows pets children like best.\nEach picture means 2 children.', part(1, 'Omar says 3 children like rabbits.\nHow many children really like rabbits?', '6', 'There are 3 pictures and each one means 2 children.'), part(1, '8 children like dogs.\nHow many dog pictures do we need?', '4'),
     part(1, 'How many children like cats or fish?', '14', '10 like cats and 4 like fish.'), pic=pictogram({'cat': ('cat', 5), 'rabbit': ('rabbit', 3), 'fish': ('fish', 2)}), alt='A pictogram with 5 cat pictures, 3 rabbit pictures and 2 fish pictures.', hard=True)
E_.save()
