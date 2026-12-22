import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit06')
def thing(x, a, price): return [art(a, x, 55, 92), R(x - 42, 110, 84, 40, YEL, sw=2.5, rx=6), T(x, 138, price, size=24, w=700)]
E_.section('Coins and notes')
E_.q('US coins have names.', part(2, 'Draw lines to match.\nOne amount is not needed.', 'penny – 1c; nickel – 5c; dime – 10c; quarter – 25c', '2 marks for all four. 1 mark for two or three.', match=(['penny', 'nickel', 'dime', 'quarter'], ['10c', '1c', '50c', '25c', '5c'])))
E_.q('Look in Mia\'s purse.', part(1, 'How much money is there?', '41c', 'Accept 41 or 41 cents.', unit='cents'), pic=coins(10, 1, 25, 5), alt='Four coins: 10c, 1c, 25c and 5c.')
E_.q('Omar has these coins.', part(1, 'Ring coins that make exactly 17c.', '10c, 5c, 1c and 1c', 'Any two of the 1c coins and either 5c coin.', ring=['1c', '10c', '5c', '1c', '10c', '5c', '1c']))
E_.q('Ana changes a 1 dollar note.\nShe gets only quarters.', part(1, 'How many quarters does Ana get?', '4', 'Four 25c make 100c, which is 1 dollar.'))
E_.q('Kofi wants to make 30c.\nKofi has lots of 5c, 10c and 25c coins.', part(2, 'Write two different ways to make 30c.', 'any two of: 25 + 5; 10 + 10 + 10; 10 + 10 + 5 + 5; 10 + 5 + 5 + 5 + 5; six 5c coins', '1 mark for each way. The same coins in another order count once.', lines=2),
     part(1, 'What is the fewest number of coins for 30c?', '2', 'One 25c and one 5c.'), pic=coins(5, 10, 25), alt='A 5c coin, a 10c coin and a 25c coin.', hard=True)
E_.section('Paying for things')
E_.q('Look at the shop.', part(1, 'Which thing costs the most?', 'the kite', 'Accept: 60c.'), part(1, 'How much do the ball and the car cost together?', '50c', '30 + 20 = 50.', unit='cents'),
     pic=draw(520, 155, thing(65, 'ball', '30c'), thing(195, 'kite', '60c'), thing(325, 'car', '20c'), thing(455, 'book', '45c')), alt='A shop: a ball for 30c, a kite for 60c, a toy car for 20c, a book for 45c.')
E_.q('Noor has two quarters.', part(2, 'Can Noor buy each thing? Write yes or no.', 'apple: yes; drum: no; teddy: yes', '2 marks for all three. 1 mark for two.', table=(['Thing and price', 'Yes or no?'], [['an apple, 35c', ''], ['a drum, 70c', ''], ['a teddy, 50c', '']])),
     pic=coins(25, 25), alt='Two 25c coins.')
E_.q('Leo has this money.', part(1, 'How many dollars does Leo have?', '$17', 'Accept 17.', unit='dollars'), part(1, 'A game costs $20.\nHow many more dollars does Leo need?', '$3', 'Give this mark if it is right for the answer above.', unit='dollars'), pic=coins('$10', '$5', '$1', '$1'), alt='A 10 dollar note, a 5 dollar note and two 1 dollar pieces.')
E_.q('Zara buys a spoon for 40c.\nShe pays with a quarter and two dimes.', part(1, 'How much money does Zara give?', '45c', '25 + 10 + 10 = 45.', unit='cents'), part(1, 'Which one coin is her change?', 'a nickel / 5c', 'Also give this mark if the coin is right for the amount above.'), pic=draw(160, 155, thing(80, 'spoon', '40c')), alt='A spoon with a price of 40c.', hard=True)
E_.save()
