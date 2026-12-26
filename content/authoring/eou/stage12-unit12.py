import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit12')
E_.section('Reading the time')
E_.q('Look at the three clocks.', part(1, 'Finish: Clock K shows quarter past ▭', '2', none=True), part(1, 'Finish: Clock L shows quarter to ▭', '8', none=True), part(1, 'Write the time on clock M as numbers.', '11:25', 'This is how a digital clock shows it.'),
     pic=clocks((2, 15), (7, 45), (11, 25)), alt='Three clocks with hands, marked K, L and M.')
E_.q('These clocks have no hands.', part(1, 'Draw the hands on clock K to show 4:30.', 'long hand on 6; short hand half way between 4 and 5', 'The long hand must be longer. Accept a short hand close to half way.', none=True), part(1, 'Draw the hands on clock L to show quarter to 6.', 'long hand on 9; short hand near 6', 'The short hand is just before the 6.', none=True),
     pic=clocks(None, None), alt='Two empty clock faces marked K and L.')
E_.q('Digital times can be said in words.', part(2, 'Draw lines to match.\nOne box on the right is not needed.', '3:15 – quarter past 3; 8:45 – quarter to 9; 6:05 – 5 minutes past 6', '2 marks for all three. 1 mark for one or two.', match=(['3:15', '8:45', '6:05'], ['quarter to 9', '5 minutes past 6', 'quarter to 8', 'quarter past 3'])))
E_.q('Lan says this clock shows 4:40. Lan is wrong.', part(1, 'Write the correct time.', '8:20', 'Lan mixed up the two hands.'), part(1, 'Finish: The ▭ hand shows the minutes.', 'long', 'Accept: longer, big, minute.', none=True), pic=clocks((8, 20)), alt='A clock with a short hand and a long hand.', hard=True)
E_.section('Time that passes')
E_.q('Clock K shows when a game starts.\nClock L shows when it ends.', part(1, 'How many minutes does the game last?', '30', unit='minutes'), part(1, 'Lunch is 10 minutes after clock L.\nWrite the lunch time.', '10:45'), pic=clocks((10, 5), (10, 35)), alt='Two clocks with hands, marked K and L.')
E_.q('Omar starts to read at 5:10.\nOmar reads for a quarter of an hour.', part(1, 'What time does Omar stop?', '5:25'))
E_.q('Here is Noor\'s day.', part(2, 'Write 1, 2, 3 and 4 in time order.', '3, 1, 4, 2 (from top to bottom)', 'Swim 9:50, shop 11:45, lunch 12:15, park 2:30. 2 marks all correct. 1 mark if two are correct.', order=['lunch at quarter past 12', 'swim at 9:50', 'park at half past 2', 'shop at quarter to 12']))
E_.q('The table shows when one bus stops.', part(1, 'How long is the ride from Farm to School?', '15', unit='minutes'), part(1, 'Mai gets to the Library stop at 3:55.\nHow long must Mai wait?', '10', unit='minutes'), part(1, 'Sam gets on at Farm and off at Library.\nHow long is Sam\'s ride?', '30', unit='minutes'),
     table=(['Stop', 'Time'], [['Farm', '3:35'], ['School', '3:50'], ['Library', '4:05']]), hard=True)
E_.save()
