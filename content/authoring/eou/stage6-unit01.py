import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage6-unit01')
big = lambda xs: [re.sub(r'font-size="(\d+)"', lambda m: f'font-size="{max(17, int(m[1]))}"', x) for x in flat(xs)]
box = lambda x, y, w, t: [R(x, y, w, 50, '#EEF4FC', sw=2.5, rx=8), T(x + w / 2, y + 32, t, size=19, w=700)]

E_.section('The circulatory system')
E_.q('', part(2, 'Put a ring round the three things that the blood carries around the body.', 'oxygen, food, carbon dioxide', '2 marks for all three and no other. 1 mark for two of them.', ring=['oxygen', 'bones', 'food', 'ribs', 'carbon dioxide', 'muscles']))
E_.q('The drawing shows the path of blood. P is an organ.', part(1, 'The blood picks up oxygen in organ P. Write the name of P.', 'the lungs'), part(1, 'Vessel K carries blood from the heart to the body. What kind of blood vessel is K?', 'an artery'),
     pic=draw(420, 310, box(150, 5, 120, 'P'), box(150, 130, 120, 'heart'), box(150, 255, 120, 'body'),
              arrow(175, 128, 175, 58, sw=3), arrow(245, 57, 245, 127, sw=3), arrow(175, 182, 175, 252, sw=3), arrow(245, 253, 245, 183, sw=3), T(150, 224, 'K', 'end', 22, w=700)),
     alt='Three boxes joined by arrows: P at the top, heart in the middle, body at the bottom. Blood goes from the heart to P and back, and from the heart down vessel K to the body and back.')
E_.q('Sam counts 75 beats in 1 minute while sitting. After running, Sam counts 60 beats in 30 seconds. Sam says, “Running made my pulse slower.”', part(2, 'What mistake did Sam make?', 'Sam compared counts over different lengths of time (30 seconds and 1 minute).', '2 marks for: the two times are different, so the counts cannot be compared. 1 mark for only “count for 1 minute”.', lines=2), part(1, 'What was the pulse rate after running, in beats per minute?', '120', unit='beats per minute'), hard=True)

E_.section('The respiratory system')
lung = lambda d: path(d, '#F7C9C9', sw=3)
E_.q('The drawing shows parts of the body that we use to breathe.', part(1, 'Write the name of part P.', 'windpipe (trachea)'), part(1, 'Write the name of part Q.', 'lung'), part(1, 'Write the name of part R, the sheet of muscle.', 'diaphragm'),
     pic=draw(420, 290, lung('M190 90 C130 60 85 140 95 225 Q140 200 190 215 Z'), lung('M230 90 C290 60 335 140 325 225 Q280 200 230 215 Z'), path('M198 10 L198 90 L165 130 M222 10 L222 90 L255 130 M210 108 L180 140 M210 108 L240 140', 'none', sw=7),
              path('M80 250 Q210 195 340 250', 'none', '#B5493B', sw=10), L(225, 30, 320, 30, sw=1.8), T(345, 37, 'P', size=22, w=700), L(290, 150, 365, 135, sw=1.8), T(388, 140, 'Q', size=22, w=700), L(310, 238, 365, 265, sw=1.8), T(388, 278, 'R', size=22, w=700)),
     alt='A tube P leads down into two large soft parts, one labelled Q. Under them is a curved sheet R.')
E_.q('Mai puts a tape measure round her chest. She reads it after breathing in and after breathing out.', part(1, 'Which reading, K or L, did she take after breathing in?', 'L'), part(1, 'What do the ribs do to make this reading bigger?', 'The ribs move up and out.'), table=(['Reading', 'Distance round the chest'], [['K', '66 cm'], ['L', '70 cm']]))
g = line_graph(70, 270, 380, 230, (0, 8), (0, 45), 1, 5, 'Time in minutes', 'Breaths in one minute', [([(0, 18), (1, 30), (2, 38), (3, 40), (4, 40), (5, 30), (6, 22), (7, 18), (8, 18)], '#1F5FBF')])[0]
E_.q('Ana dances and then sits down. The graph shows Ana’s breathing rate. The dancing stops at minute 4.', part(1, 'How many minutes after stopping is the rate back to the rate at minute 0?', '3', 'Back at minute 7, and 7 − 4 = 3.', unit='minutes'),
     part(2, 'Next time, Ana dances much faster. How will the point at minute 3 change? Say why.', 'It will be higher (more than 40 breaths in one minute), because her muscles work harder and need more oxygen.', '1 mark for: higher, or more breaths. 1 mark for: the muscles need more oxygen (or must get rid of more carbon dioxide).', lines=2),
     pic=draw(480, 330, big(g)), alt='A line graph of breaths in one minute against time from 0 to 8 minutes. The line rises, stays high, then falls and becomes flat.', hard=True)

E_.section('Growing up and the reproductive system')
E_.q('', part(2, 'Write 1, 2, 3 and 4 in the boxes to show how a new baby begins.', 'egg leaves an ovary 1, sperm joins the egg in the oviduct 2, the fertilised egg moves to the uterus 3, the baby grows there 4', '2 marks for all four. 1 mark for two in the right place.',
     order=['The fertilised egg moves into the uterus.', 'An egg leaves an ovary.', 'The baby grows for about nine months.', 'A sperm joins the egg in the oviduct.']))
E_.q('', part(2, 'Put one tick in each row.', 'true, false, true, false', '2 marks for all four. 1 mark for three.', table=(['Sentence', 'True', 'False'], [['Hormones carry messages around the body.', '', ''], ['Everyone starts puberty on the same birthday.', '', ''], ['You may sweat more during puberty, so washing matters.', '', ''], ['A sperm cell is bigger than an egg cell.', '', '']])))
E_.q('The table shows the height of two children, P and Q, on their birthdays.', part(1, 'At what age is Q first taller than P?', '14', unit='years'), part(2, 'At age 11, Kofi says, “P will be the taller adult.” Can Kofi know this? Say why.', 'No. Children start puberty and have their growth spurt at different ages, so Q may grow more later.', '1 mark for no. 1 mark for a reason. Also accept: the table shows that Q is taller at 14 and 15.', lines=2),
     table=(['Age in years', '11', '12', '13', '14', '15'], [['P, height in cm', '145', '152', '156', '158', '159'], ['Q, height in cm', '142', '147', '154', '163', '170']]), hard=True)

E_.section('Diseases')
E_.q('The body has defences against germs.', part(1, 'Germs that you breathe in are trapped in sticky ▭ in your nose.', 'mucus', none=True), part(1, 'A cut lets germs in, because it makes a gap in your ▭.', 'skin', none=True))
E_.q('A class puts three slices of bread into three bags and closes them. Some slices are touched first. After one week they count mould spots through the bags.', part(1, 'Which one thing did the class change?', 'how the bread was touched (not touched, washed hands, unwashed hands)'), part(1, 'What kind of living thing is mould?', 'a fungus'), part(1, 'What do the results tell us about washing hands?', 'Washing hands takes away germs, so less mould grows on the bread.', 'Accept: washed hands carry fewer germs.', lines=1),
     table=(['Slice of bread', 'not touched', 'washed hands', 'unwashed hands'], [['Spots of mould', '1', '3', '14']]))
E_.q('Leo says, “I sleep under a bed net, so I cannot catch flu.”', part(1, 'Why is Leo wrong?', 'Flu is not spread by mosquitoes. It spreads in coughs, sneezes and by touch.', lines=1), part(1, 'Write one thing Leo can do so that flu spreads less.', 'wash hands / cover coughs and sneezes / keep away from people with flu / have a flu vaccine', 'Any one.'), part(1, 'Which disease can the bed net help to stop?', 'malaria', 'Also accept other diseases spread by mosquitoes, such as dengue fever.'), hard=True)
E_.save()
