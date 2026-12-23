import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage2-unit01')
E_.section('Habitats')
E_.q('Animals live in different places.', part(2, 'Draw a line from each animal to its habitat.\nOne picture is not needed.', 'fish – the lake; camel – desert; squirrel – tree', '2 marks for all three. 1 mark for one or two.', match=(['@fish', '@camel', '@squirrel'], ['@desert', '@tree', '@brick', '@lake'])))
E_.q('Tom takes a pond frog home.\nHe puts it in a dry, empty box.',
     part(2, 'Tick the three things the frog needs.', 'water; food; a safe place to hide', '2 marks for all three and no other. 1 mark for two of them.', tick=['water', 'a toy', 'food', 'a clock', 'a safe place to hide']),
     part(1, 'Where should Tom take the frog now?', 'back to the pond', 'Accept: its pond / the place he found it.'), hard=True)
E_.section('Plants in different habitats')
E_.q('Look at where these two plants live.', part(2, 'Write lots or little in each box.', 'water lily: lots; cactus: little', '1 mark for each box.', table=(['Plant', 'How much water is there?'], [['water lily in a pond', ''], ['cactus in a desert', '']])), pic=cards(('lake', 'pond'), ('desert', 'desert'), cols=2), alt='A card with a pond and a card with a sandy desert with a cactus.')
E_.q('Mai counts plants in two places.', part(1, 'Which place has more flowers?', 'the open field'), part(1, 'The open field gets more ▭ than under the trees.', 'light', 'Also accept: sunlight, sun, rain.', none=True),
     table=(['Place', 'Flowers', 'Moss patches'], [['under thick trees', '2', '9'], ['open field', '14', '1']]), hard=True)
E_.section('Animals in different habitats')
E_.q('Each animal suits its habitat.', part(2, 'Draw lines to match.', 'camel – wide feet for walking on sand; penguin – thick fat to stay warm; fish – a tail for swimming', '2 marks for all three. 1 mark for one.', match=(['@camel', '@penguin', '@fish'], ['a tail for swimming', 'wide feet for sand', 'thick fat to stay warm'])))
E_.q('Sam looks for snails in three places.',
     part(1, 'Where did Sam find the most snails?', 'under a wet log'),
     part(2, 'Put a ring round two words.\nSnails like places that are …', 'wet and shady', '1 mark for each. No mark for a word if more than two are ringed.', ring=['dry', 'wet', 'sunny', 'shady', 'hot']),
     part(1, 'Sam lifted the log to look.\nRing what Sam should do next.', 'put it back gently', ring=['take it home', 'put it back gently', 'leave it upside down', 'throw it away', 'break it up']),
     table=(['Place', 'Snails'], [['on a sunny path', '0'], ['under a wet log', '7'], ['on dry sand', '1']]), hard=True)
E_.section('Rocks and the environment')
E_.q('Kim scratches three rocks with a nail.',
     part(1, 'Which rock is the hardest?', 'Q'),
     part(1, 'Which rock is the softest?', 'P'),
     part(1, 'Which rock is best for a doorstep?', 'Q', 'A doorstep must not wear away, so it needs the hardest rock.'),
     table=(['Rock', 'What the nail did'], [['P', 'made a deep mark'], ['Q', 'made no mark'], ['R', 'made a small mark']]))
def hill(x, after):
    ground = path(f'M{x} 170 L{x+60} 170 Q{x+80} 150 {x+100} 170 L{x+230} 170', 'none', sw=3) if after else path(f'M{x} 170 Q{x+115} -10 {x+230} 170 Z', '#BFE3C6', sw=3)
    return [ground] + ([art('rock', x + 60, 148, 52), art('rock', x + 165, 150, 44)] if after else [art('tree', x + 70, 72, 56), art('tree', x + 160, 72, 56), art('bird', x + 115, 48, 42), art('squirrel', x + 115, 135, 46)]) + [T(x + 115, 205, 'after digging' if after else 'before digging', size=22, w=700)]
E_.q('People dig rock from a hill.',
     part(2, 'Write two ways the place has changed.', 'any two: the hill is gone; the trees are gone; the bird is gone; the squirrel is gone; animals lost their homes; there are loose rocks', '1 mark for each.', lines=2),
     part(1, 'Write one way to help the land after digging.', 'plant trees / plant grass / fill the hole with soil / make a pond for animals'),
     pic=draw(500, 215, hill(5, False), hill(265, True)), alt='Before: a green hill with two trees, a bird and a squirrel. After: flat ground with a dip and some rocks.', hard=True)
E_.section('How can we care for our environment?')
E_.q('An empty bottle can be made into something new.', part(2, 'Write 1, 2, 3 and 4 in the boxes.', '2, 4, 1, 3 (from top to bottom)', 'Order: drink the water (1), put it in the recycling bin (2), factory (3), made into a new thing (4). 2 marks all correct. 1 mark if two are correct.', order=['It goes in the recycling bin.', 'It is made into a new thing.', 'Someone drinks the water.', 'A lorry takes it to a factory.']))
E_.q('Zara counts litter on a beach.\nThen her class puts up a bin.',
     part(1, 'How many fewer pieces are there on Friday?', '5'),
     part(1, 'Did the bin help? Say why.', 'Yes, there is less litter after the bin.', 'Yes and a reason such as: people put litter in the bin.'),
     part(1, 'Ring the animal that could get stuck in beach litter.', 'crab', ring=['cow', 'crab', 'camel', 'squirrel', 'worm']),
     pic=blockgraph({'Monday': 8, 'Friday': 3}, 'pieces'), alt='A block graph of litter pieces: a tall column for Monday and a short column for Friday.', hard=True)
E_.save()
