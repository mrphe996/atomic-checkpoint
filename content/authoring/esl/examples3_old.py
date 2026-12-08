# -*- coding: utf-8 -*-
# Old Stage 3 course (stage3_old.py) only: renamed so the rebuilt Stage 3 lessons do not pick up its word examples and extra grammar lines.
"""English Stage 3: one example sentence, one example question and a small picture scene (2-3 emojis) for every new word,
plus one more line of grammar help for each lesson (GX). Camday's own sentences for ages 7-8.
EX[lesson][word] = (sentence, question, scene)"""

EX, GX = {}, {}

def put(sec, rows):
    EX[sec] = {w: (s, q, e) for w, s, q, e in (r.split(" | ") for r in rows.strip().split("\n"))}

put("1.1", """
happy | I am happy because it is sunny. | What makes you happy? | 😄☀️
sad | Ben is sad because he lost his ball. | Why is Ben sad? | 😢⚽
angry | My brother is angry because I broke his toy. | What makes you angry? | 😠🧸
scared | The kitten is scared of the big dog. | Are you scared of the dark? | 🐱🐕😨
tired | I am tired after the long walk. | Are you tired today? | 🥱🚶
excited | We are excited about the school trip. | Are you excited about your birthday? | 🤩🚌
""")
put("1.2", """
shy | Rosa is shy on her first day. | Are you shy with new people? | 🙈👧
share | Tom shares his crayons with Rosa. | What do you share with your friends? | 🖍️🤝
kind | It is kind to help a friend. | Who is kind in your class? | 💖🤝
smile | Rosa smiles at her new friend. | What makes you smile? | 😊👧
together | We play football together at break. | What do you do together with your friends? | 👫⚽
lonely | The new boy feels lonely at lunch. | What can you do when a friend is lonely? | 😔🪑
""")
put("2.1", """
library | I borrow books from the library. | Is there a library in your town? | 📚🏛️
hospital | The doctor works at the hospital. | Where is the hospital? | 🏥👩‍⚕️
bakery | The bakery sells fresh bread. | What can you buy at the bakery? | 🥖🧁
museum | There are dinosaur bones in the museum. | What can you see in a museum? | 🏛️🦖
station | The train stops at the station. | Is the station near your house? | 🚉🚆
bridge | We walk over the bridge. | Is there a bridge in your town? | 🌉🚶
""")
put("2.2", """
left | Turn left at the bakery. | Which hand is your left hand? | ⬅️🥖
right | The park is on the right. | Do you write with your right hand? | ➡️🌳
straight on | Go straight on to the station. | Do I go straight on to the park? | ⬆️🚉
corner | The shop is on the corner. | What is on the corner of your street? | 📐🏪
opposite | The library is opposite the park. | What is opposite your school? | 🏛️↔️🌳
next to | The bakery is next to the bank. | Who sits next to you in class? | 🥖🏦
""")
put("3.1", """
habitat | The desert is the camel's habitat. | What is a fish's habitat? | 🐪🏜️
mammal | A dog is a mammal. | Is a whale a mammal? | 🐕🍼
insect | An ant is an insect with six legs. | How many legs has an insect got? | 🐜6️⃣
wings | The owl opens its big wings. | Which animals have wings? | 🦉🪽
hunt | Owls hunt mice at night. | When do owls hunt? | 🦉🐭🌙
nest | The bird lays eggs in its nest. | Where do birds build a nest? | 🪺🌳
""")
put("3.2", """
heavy | An elephant is heavier than a horse. | Is your bag heavy? | 🐘🏋️
fast | A cheetah is very fast. | Which animal is the fastest? | 🐆💨
tiny | The ant is tiny. | What tiny animals can you see in the garden? | 🐜🔍
huge | The blue whale is huge. | Which huge animals live in the sea? | 🐋🌊
weigh | We weigh the puppy on the scales. | How much do you weigh? | ⚖️🐶
record | The cheetah holds the speed record. | Who holds the record in your class? | 🏆🐆
""")
put("4.1", """
village | The goat lived in a small village. | Do you live in a village or a city? | 🏘️🐐
clever | The clever goat tricked the wolf. | Who is clever in the story? | 🐐💡
hungry | The wolf was very hungry. | What do you eat when you are hungry? | 🐺🍖
cross | The goat wanted to cross the river. | How can you cross a river? | 🐐🌉
fool | The goat fooled the wolf with a song. | How did the goat fool the wolf? | 🐐🎵🐺
escape | The goat escaped from the wolf. | How did the goat escape? | 🐐🏃🐺
""")
put("4.2", """
first | First, I put on my shoes. | What do you do first in the morning? | 1️⃣👟
next | Next, I ate my breakfast. | What did you do next? | 2️⃣🥣
then | Then we went to the park. | Where did you go then? | 3️⃣🌳
finally | Finally, we found the shoe. | What happened finally? | 🏁👟
suddenly | Suddenly, the dog ran away. | What happened suddenly in the story? | ⚡🐕
afraid | Ben was afraid of the big wave. | What are you afraid of? | 😨🌊
""")
put("5.1", """
rhyme | Cat and hat rhyme. | Which word rhymes with cat? | 🐱🎩
poem | We read a poem about rain. | Do you know a poem? | 📜🌧️
line | The first line of the poem is short. | How many lines has the poem got? | 📝1️⃣
verse | The poem has three verses. | What happens in the second verse? | 📜3️⃣
loud | The thunder is very loud. | What is the loudest sound you know? | ⛈️🔊
quiet | The library is very quiet. | Where is it quiet at school? | 🤫📚
""")
put("5.2", """
buzz | The bee buzzes round the flowers. | Which animal can buzz? | 🐝🌸
crash | The plate fell with a crash. | What made the crash? | 🍽️💥
whisper | Mia whispers a secret to me. | Can you whisper your name? | 🤫👂
sizzle | The eggs sizzle in the pan. | What food can sizzle? | 🍳🔥
creak | The old door creaks. | Does your door creak? | 🚪👻
pop | The balloon went pop! | What can go pop? | 🎈💥
""")
put("6.1", """
healthy | Fruit is healthy food. | What healthy food do you eat? | 🍎💪
exercise | We do exercise every morning. | What exercise do you like? | 🤸☀️
vegetables | I eat vegetables with my dinner. | What vegetables do you like? | 🥦🥕
sugar | There is a lot of sugar in sweets. | Is there sugar in your drink? | 🍬🥤
rest | You should rest when you are ill. | When do you rest? | 🛋️😌
germs | Wash your hands to stop germs. | How can we stop germs? | 🦠🧼
""")
put("6.2", """
always | I always brush my teeth at night. | What do you always do in the morning? | 🪥🌙
usually | I usually walk to school. | How do you usually go to school? | 🚶🏫
sometimes | Sometimes we have pizza for dinner. | What do you sometimes eat for breakfast? | 🍕🤷
never | I never eat sweets for breakfast. | What do you never do? | 🚫🍬
survey | Class 3B did a breakfast survey. | What question can we ask in a survey? | 📋✏️
result | The result shows that most children eat eggs. | What was the result of the survey? | 📊🥚
""")

GX.update({
    "1.1": "Ask Why? and answer with because: Why are you happy? Because it is my birthday.",
    "1.2": "Verbs ending in sh, ch, s or x add -es: she watches, he washes, it fixes.",
    "2.1": "In questions, put is or are first: Is there a bank? Are there any shops?",
    "2.2": "Directions are short: start with the verb and say where to stop: Walk to the bridge and stop.",
    "3.1": "For one animal, add -s to the verb: an owl hunts. For many animals, no -s: owls hunt.",
    "3.2": "Short words ending in -y change to -ier: heavy becomes heavier, tiny becomes tinier.",
    "4.1": "Verbs ending in -e only add -d: like becomes liked, smile becomes smiled.",
    "4.2": "Irregular past verbs are the same for I, you, he, she and they: I went, she went.",
    "5.1": "Some nouns change in a special way: one child, two children; one mouse, two mice.",
    "5.2": "To make many adverbs, add -ly to the describing word: quiet becomes quietly.",
    "6.1": "After should and shouldn't, use the verb with no -s: he should sleep, not he should sleeps.",
    "6.2": "Use How often? to ask about habits. Answer with always, usually, sometimes or never.",
})
