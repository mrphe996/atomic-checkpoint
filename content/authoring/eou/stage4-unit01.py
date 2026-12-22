import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage4-unit01')
bone = '#FFF4D8'
def tag(x, y, px, py, t): return [L(px, py, x, y, '#1F5FBF', sw=2), C(px, py, 4, '#1F5FBF'), T(x + (16 if x > px else -16), y + 8, t, size=24, w=700)]
skeleton = draw(420, 330,
    C(210, 45, 32, bone, sw=3), C(198, 42, 7, INK), C(222, 42, 7, INK), L(198, 62, 222, 62, sw=3),
    [R(203, 80 + i * 17, 14, 13, bone, sw=2, rx=3) for i in range(9)],
    [path(f'M203 {100 + i * 17} Q{150 + i * 3} {94 + i * 17} {162 + i * 4} {122 + i * 17}', 'none', sw=4) + path(f'M217 {100 + i * 17} Q{270 - i * 3} {94 + i * 17} {258 - i * 4} {122 + i * 17}', 'none', sw=4) for i in range(4)],
    L(150, 90, 270, 90, sw=6), L(150, 90, 128, 160, sw=8), L(128, 160, 118, 225, sw=6), L(270, 90, 292, 160, sw=8), L(292, 160, 302, 225, sw=6),
    E(210, 238, 34, 14, bone, sw=3), L(195, 245, 182, 290, sw=10), L(182, 290, 180, 322, sw=8), L(225, 245, 238, 290, sw=10), L(238, 290, 240, 322, sw=8),
    tag(330, 30, 240, 38, 'K'), tag(75, 135, 165, 135, 'L'), tag(345, 215, 213, 215, 'M'))
E_.section('Bones and skeletons')
E_.q('Look at the skeleton. Write the name of each bone or set of bones.', part(1, '', 'skull', a='K:'), part(1, '', 'ribs (rib cage)', a='L:'), part(1, '', 'spine (backbone)', a='M:'), pic=skeleton, alt='A drawing of a human skeleton. K points to the head, L to the curved bones of the chest, M to the line of small bones down the middle.')
E_.q('Kofi says, “The spine is very long, so it is the longest bone.”', part(2, 'What is wrong with Kofi’s idea?', 'The spine is not one bone. It is made of many small bones. (The longest bone is in the leg.)', '1 mark for: the spine is many small bones. 1 mark for: it is not one bone, or the longest bone is in the leg.', lines=2), hard=True)
E_.section('Why we need a skeleton')
E_.q('Bones keep soft parts of the body safe.', part(1, 'Write one soft part that the skull keeps safe.', 'the brain', 'Also accept the eyes.'), part(1, 'Write one soft part that the ribs keep safe.', 'the heart / the lungs', 'Any one.'))
E_.q('Zara makes two clay people. One has sticks inside. She waits one hour.', part(1, 'Which clay person has sticks inside?', 'Q'), part(1, 'How do the results show this?', 'Q stayed the same height. / Q did not sag or fall down (P got shorter).', lines=1), part(1, 'Which job of a skeleton do the sticks do?', 'support (they hold the body up)', 'Do not accept protect or move.'), table=(['Clay person', 'Height at the start', 'Height after one hour'], [['P', '20 cm', '12 cm'], ['Q', '20 cm', '20 cm']]), hard=True)
E_.section('Skeletons and muscles')
muscle = '#F19A9A'
arm = draw(440, 290,
    R(40, 40, 50, 230, '#E8EEF6', '#777', sw=2, rx=14), T(65, 285, 'body', size=18),
    L(85, 70, 220, 210, INK, sw=22), L(85, 70, 220, 210, bone, sw=17), L(220, 210, 345, 90, INK, sw=20), L(220, 210, 345, 90, bone, sw=15),
    path('M95 70 Q205 70 255 178 Q150 160 95 70 Z', muscle, sw=2.5), path('M80 85 Q95 200 215 228 Q130 180 80 85 Z', muscle, sw=2.5),
    C(220, 210, 13, '#fff', sw=3), C(352, 82, 17, bone, sw=2.5), T(215, 92, 'P', size=26, w=700), T(66, 228, 'Q', size=26, w=700), L(208, 98, 180, 115, sw=2), L(80, 212, 118, 180, sw=2), T(260, 245, 'elbow', size=18))
E_.q('Mai bends her arm. P and Q are two muscles.', part(1, 'Which muscle is pulling to bend the arm?', 'P'), part(1, 'What happens to the shape of this muscle when it pulls?', 'It gets shorter and fatter.', 'Either “shorter” or “fatter” is enough. “Bigger” alone is not.'), pic=arm, alt='An arm bent at the elbow. Muscle P is on the front of the upper arm and looks thick. Muscle Q is on the back and looks thin.')
E_.q('Finish each sentence with one word.', part(1, 'A muscle can ▭ a bone.', 'pull', none=True), part(1, 'A muscle cannot ▭ a bone.', 'push', none=True))
E_.q('Mai makes her arm straight again. Leo says, “Muscle P pushes the arm down.”', part(1, 'Which muscle really moves the arm now?', 'Q'), part(1, 'What does muscle P do while the arm goes straight?', 'It relaxes (and gets longer).', lines=1), hard=True)
E_.section('Different kinds of skeletons')
E_.q('Think of your own animals.', part(1, 'Write one animal with a backbone that lives in water.', 'any fish (for example shark, tuna), a whale, dolphin, turtle or frog', 'It must have a backbone. A crab, octopus or jellyfish is wrong.'), part(1, 'Write one animal without a backbone that can fly.', 'any flying insect: butterfly, bee, fly, moth, dragonfly, ladybird, beetle', 'A bird or a bat is wrong: they have backbones.'))
E_.q('A beetle has a hard skeleton on the outside of its body.', part(1, 'How does this hard case protect the beetle?', 'It keeps the soft parts inside safe (from knocks and from animals that bite).', lines=1), part(1, 'Write one other job this skeleton does for the beetle.', 'support (holds its body up or keeps its shape) / movement (muscles pull on it so it can move)', 'Any one.', lines=1), hard=True)
E_.section('Medicines and germs')
E_.q('Omar feels a sneeze coming.', part(2, 'Write 1, 2, 3 and 4 to show what he should do.', 'sneeze into a tissue 1, put the tissue in the bin 2, wash hands with soap 3, dry hands 4', '2 marks for all four. 1 mark for two in the right place.', order=['Wash his hands with soap.', 'Sneeze into a tissue.', 'Dry his hands.', 'Put the tissue in the bin.']))
E_.q('Lan’s little brother finds some pink tablets. He thinks they are sweets.', part(1, 'What should Lan do?', 'Stop him eating them and tell an adult (give them to an adult).', 'The answer must say to get or tell an adult.', lines=1), part(1, 'Why can the tablets be dangerous for him?', 'Medicine can make you very ill if it is not meant for you, or if you take too many.', lines=1))
E_.q('Noor puts glitter on her hand as pretend germs. Then children shake hands in a line.', part(1, 'What happens to the number of glitter spots along the line?', 'It gets smaller (fewer spots each time).'), part(1, 'Sam did not touch Noor. Why does Sam have glitter?', 'It passed from Noor to Mia, then to Tom, then to Sam (from hand to hand).', 'Accept: germs pass from person to person.', lines=1), part(1, 'What could Mia do so that Tom gets no glitter from her?', 'Wash her hands with soap (and water) before she shakes hands with Tom.', 'Also accept: do not shake hands.', lines=1), table=(['Child', 'Noor', 'Mia', 'Tom', 'Sam'], [['Glitter spots', '90', '34', '12', '5']]), hard=True)
E_.save()
