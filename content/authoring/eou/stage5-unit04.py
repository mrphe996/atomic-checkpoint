import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage5-unit04')
def tag(x1, y1, x2, y2, t): return [L(x1, y1, x2, y2, sw=1.5), C(x2, y2, 3.5, INK), T(x1 + (-14 if x1 < x2 else 14), y1 + 7, t, size=22, w=700)]
def coil(d, w, col): return [path(d, 'none', INK, sw=w + 4), path(d, 'none', col, sw=w)]
gut = draw(520, 370,
    E(260, 40, 34, 30, '#fff', sw=2.5), path('M244 50 Q260 66 276 50 Q260 56 244 50 Z', '#F19A9A', sw=2),
    coil('M260 62 L260 150', 9, '#F7C6D9'),
    coil('M190 225 L190 340 L330 340 L330 225 L195 215', 24, '#C9B6EC'),
    path('M254 148 Q310 128 318 170 Q322 205 270 208 Q238 208 230 196 Q262 190 258 170 Z', '#F6A96B', sw=2.5),
    coil('M234 200 Q215 225 240 238 L290 240 Q315 255 285 265 L230 265 Q205 280 235 290 L290 292 Q312 305 280 314 L255 316', 13, '#FFE08A'),
    coil('M255 316 L190 340', 8, '#FFE08A'),
    tag(120, 70, 250, 55, 'P'), tag(120, 125, 258, 112, 'Q'), tag(420, 150, 300, 172, 'R'), tag(420, 270, 292, 266, 'S'), tag(110, 300, 188, 290, 'T'))
E_.section('Parts of the digestive system')
E_.q('The picture shows the digestive system.', part(1, 'Write the letter of the stomach.', 'R'), part(1, 'Write the letter of the small intestine.', 'S', 'The narrow coiled tube in the middle.'), part(1, 'Write the name of part Q.', 'oesophagus', 'Accept "esophagus" or "gullet". Accept small spelling mistakes.'),
     pic=gut, alt='A drawing of the digestive system with five labels. P is at the mouth at the top. Q is the long thin tube below it. R is a bag-shaped part. S is a narrow coiled tube. T is a wide tube round the outside of the coil.')
def tooth(x, kind):
    d = {'K': f'M{x - 34} 30 L{x + 34} 30 L{x + 24} 90 L{x + 8} 165 L{x - 8} 165 L{x - 24} 90 Z',
         'L': f'M{x} 15 L{x + 32} 70 L{x + 24} 95 L{x + 6} 175 L{x - 8} 175 L{x - 24} 95 L{x - 32} 70 Z',
         'M': f'M{x - 55} 38 Q{x - 38} 18 {x - 20} 42 Q{x} 18 {x + 20} 42 Q{x + 38} 18 {x + 55} 38 L{x + 48} 95 L{x + 36} 165 L{x + 18} 165 L{x} 110 L{x - 18} 165 L{x - 36} 165 L{x - 48} 95 Z'}[kind]
    return [path(d, '#FFFDF2', sw=3), T(x, 210, kind, size=22, w=700)]
E_.q('Look at the three teeth.', part(1, 'Which tooth is best for grinding hard seeds?', 'M (the molar)'), part(1, 'Which tooth is best for biting a slice off a pear?', 'K (the incisor)'), part(1, 'What is the name of tooth L?', 'canine'),
     pic=draw(520, 220, tooth(90, 'K'), tooth(250, 'L'), tooth(420, 'M')), alt='Tooth K has a flat straight edge. Tooth L has one sharp point. Tooth M is wide with bumps on top.')
E_.q('', part(1, 'Finish. The small intestine passes useful nutrients into the ▭.', 'blood', none=True), part(1, 'Finish. The large intestine takes ▭ back out of the waste.', 'water', none=True))
E_.q('Ana models the mouth. She squashes a dry cracker in a bag. Then she adds water and squashes again.', part(1, 'What does the water stand for?', 'saliva', 'Accept "spit".'), part(1, 'What does the squashing stand for?', 'chewing (the teeth and jaws)'))
E_.q('', part(1, 'Why must bread be digested before your body can use it?', 'It must be broken into very small pieces (nutrients) that can pass into the blood.', lines=1))
E_.q('Leo says, “Food is only broken down in my stomach.”', part(2, 'Name one part after the stomach that also breaks food down. Say what happens there.', 'small intestine: juices break the food into very small pieces (nutrients)', '1 mark for small intestine. 1 mark for breaking food into very small pieces (digestion finishes). Nutrients passing into the blood alone is not breaking down.', lines=2), hard=True)

E_.section('Balanced diets')
E_.q('Kofi’s lunch is rice, grilled chicken and a glass of water.', part(1, 'Which food in the lunch is mainly for growth and repair?', 'chicken'), part(1, 'Which food group is missing: fruit and vegetables, or protein?', 'fruit and vegetables'), part(1, 'Write one food Kofi could add from that group.', 'any fruit or vegetable, for example carrot or banana'))
E_.q('Mia says, “Fat is bad, so I will never eat any.”', part(2, 'Is Mia right? Say why.', 'No. We need a little fat. Only too much fat is unhealthy.', '1 mark for: no, the body needs some fat. 1 mark for: too much fat is unhealthy.', lines=2))
E_.q('Mai plays football on a hot day.', part(1, 'What is the best drink for her?', 'water'), part(1, 'Why does she need to drink more today?', 'She loses water when she sweats.', lines=1))
E_.q('Here is what Sam ate in one day.', part(1, 'How many portions of fruit and vegetables did Sam eat?', '2', 'apple and carrots'), part(1, 'The goal is 5 portions. How many more does Sam need?', '3', '5 − 2 = 3. Follow on from the answer above.'),
     part(1, 'Write a food Sam could eat instead of the sweets to get one more portion.', 'any fruit or vegetable, for example a banana, grapes or carrot sticks', 'Any one fruit or vegetable.', lines=1),
     table=(['Meal', 'Food'], [['breakfast', 'bread and egg, one apple'], ['lunch', 'noodles with carrots, cola'], ['snack', 'sweets'], ['dinner', 'fish and rice, cake']]))
E_.q('Huy does not eat meat or fish.', part(2, 'Write two foods he can eat to get protein.', 'beans / eggs / cheese / milk / yoghurt / nuts / lentils / tofu', '1 mark for each different food, up to 2.', lines=1))
E_.q('Noor wants the yoghurt pot with less sugar in it.', part(1, 'How much sugar is in the whole of pot K?', '12 g', 'two lots of 100 g: 6 + 6 = 12', unit='g'), part(1, 'How much sugar is in the whole of pot L?', '9 g', unit='g'), part(1, 'Which pot should Noor choose?', 'pot L'),
     table=(['Pot', 'Size of pot', 'Sugar in each 100 g'], [['K', '200 g', '6 g'], ['L', '100 g', '9 g']]), hard=True)
E_.save()
