# -*- coding: utf-8 -*-
# Old Stage 4 course (stage4_old.py) only: renamed so the rebuilt Stage 4 lessons do not pick up its word examples and extra grammar lines.
"""English Stage 4: one example sentence, one example question and a small picture scene (2-3 emojis) for every new word,
plus one more line of grammar help for each lesson (GX). Camday's own sentences for ages 8-9.
EX[lesson][word] = (sentence, question, scene)"""

EX, GX = {}, {}

def put(sec, rows):
    EX[sec] = {w: (s, q, e) for w, s, q, e in (r.split(" | ") for r in rows.strip().split("\n"))}

put("1.1", """
character | Lucy is the main character in the story. | Who is your favourite character? | 👧📖
setting | The setting is an old house on a hill. | What is the setting of the story? | 🏚️⛰️
brave | Lucy was brave and opened the door. | When were you brave? | 🦸‍♀️🚪
curious | The curious cat looked inside the box. | What are you curious about? | 🐱📦❓
grumpy | Grandpa is grumpy in the morning. | What makes you grumpy? | 👴😒
mysterious | A mysterious light was shining in the window. | Have you ever seen something mysterious? | 🔦🏚️❓
""")
put("1.2", """
whisper | ‘Who's there?’ whispered Lucy. | Why did Lucy whisper? | 🤫👧
shout | ‘Help!’ shouted Tom. | When do people shout? | 📢👦
reply | ‘It's only me,’ replied a voice. | How did the voice reply? | 💬↩️
gasp | Lucy gasped when the door opened. | Why did Lucy gasp? | 😮🚪
creep | We crept up the dark stairs. | Why did they creep up the stairs? | 🦶🪜🌙
torch | Tom switched on his torch. | Why do you need a torch? | 🔦🌑
""")
put("2.1", """
desert | The Sahara is a hot desert. | What animals live in the desert? | 🏜️🐪
volcano | Smoke is coming out of the volcano. | Have you ever seen a volcano? | 🌋💨
ocean | The Pacific is the biggest ocean. | Which ocean is near your country? | 🌊🐋
rainforest | It rains almost every day in the rainforest. | What lives in the rainforest? | 🌳🌧️🦜
continent | Africa is a very big continent. | Which continent do you live on? | 🌍🗺️
temperature | The temperature in the desert is very high. | What is the temperature today? | 🌡️☀️
""")
put("2.2", """
guide | Our guide showed us the way up the volcano. | What does a guide do? | 🧑‍🦯🌋
crater | We looked down into the crater. | What is inside the crater? | 🌋🕳️
lava | Hot red lava ran down the mountain. | Why is lava dangerous? | 🌋🔥
erupt | The volcano is going to erupt soon. | What happens when a volcano erupts? | 🌋💥
hike | We are going to hike up the hill. | Where would you like to hike? | 🥾⛰️
explore | We are going to explore the cave. | What place would you like to explore? | 🔦🕳️🧭
""")
put("3.1", """
simile | ‘As white as snow’ is a simile. | Can you make a simile with ‘as fast as’? | ❄️⚪
compare | We compare the moon to a silver coin. | What can you compare the sun to? | 🌕🪙
sparkle | The stars sparkle in the night sky. | What sparkles at night? | ✨🌌
silent | The garden was silent at midnight. | When is your house silent? | 🤫🌙
gentle | The wind was as gentle as a feather. | Which animal is gentle? | 🪶🍃
fierce | The fierce dog barked at the gate. | Is a tiger fierce? | 🐕‍🦺😠
""")
put("3.2", """
alliteration | ‘Silly snakes slide slowly’ uses alliteration. | Can you make alliteration with your name? | 🐍🐍🔤
slither | The snake slithers through the grass. | Which animal can slither? | 🐍🌿
splash | The seal jumped in with a big splash. | What makes a splash? | 🦭💦
tumble | The squirrel tumbled down the tree. | Have you ever tumbled down a hill? | 🐿️🌳⬇️
wriggle | The worm wriggles in the mud. | Can you wriggle like a worm? | 🪱🟫
glisten | The wet rocks glisten in the sun. | What glistens after the rain? | 🪨💧☀️
""")
put("4.1", """
headline | The headline was ‘Dog saves boy’. | What is a good headline for today? | 📰🐕
reporter | The reporter spoke to the boy's mum. | What questions does a reporter ask? | 🎤🧑‍💼
event | The school fair is a big event. | What is the next big event at your school? | 🎪📅
witness | A witness saw the dog jump into the river. | What did the witness see? | 👀🐕🌊
rescue | The dog rescued the boy from the water. | Who rescued the boy? | 🐕🛟👦
local | The story was in the local newspaper. | What is your local park called? | 🏘️📰
""")
put("4.2", """
short | A headline must be short. | Is this headline short enough? | ✂️📰
catchy | ‘Garden Grows a Prize!’ is a catchy headline. | Can you write a catchy headline? | 🎵📰
fact | It is a fact that the garden won a prize. | Can you tell me a fact about your school? | ✅📋
opinion | In my opinion, our garden is the best. | What is your opinion of the story? | 💭👍
quote | The article has a quote from the head teacher. | Who gave a quote in the article? | 💬📰
article | I read an article about the school garden. | What was the article about? | 📰🌻
""")
put("5.1", """
script | Each actor has a copy of the script. | Who wrote the script? | 📜🎭
scene | The first scene is in a small village. | Where is the first scene? | 🎬🏘️
stage directions | The stage directions say ‘Ma Liang smiles.’ | What do the stage directions tell the actors? | 🎭📝
audience | The audience clapped at the end. | How big was the audience? | 👏👥
rehearse | We rehearse the play every Friday. | When do you rehearse? | 🎭🔁
costume | Ma Liang wears a blue costume. | What costume would you like to wear? | 🧥🎭
""")
put("5.2", """
expression | Read the line with expression. | Can you say ‘Oh no!’ with expression? | 🎭😮
volume | Speak at a good volume so everyone can hear. | Is your volume too loud? | 🔊🎤
pause | Pause before the surprise. | Where should you pause in this line? | ⏸️🎭
nervous | Ana felt nervous before the show. | Do you feel nervous on stage? | 😬🎤
confident | Sam was confident and spoke clearly. | When do you feel confident? | 😎🎤
bow | The actors bow at the end of the play. | When do actors bow? | 🙇👏
""")
put("6.1", """
ingredients | The ingredients are fruit and sticks. | What ingredients do you need for a cake? | 🍓🍌🥝
recipe | Follow the recipe step by step. | What is your favourite recipe? | 📋🍳
slice | Slice the banana into rounds. | Can you slice an apple? | 🍌🔪
mix | Mix the yoghurt and the honey. | What do you mix to make a cake? | 🥣🥄
skewer | Push the fruit onto a skewer. | How many pieces fit on one skewer? | 🍢🍓
serve | Serve the kebabs on a plate. | When do you serve the dessert? | 🍽️🍢
""")
put("6.2", """
spicy | The curry is very spicy. | Do you like spicy food? | 🌶️🍛
delicious | The noodles are delicious. | What is the most delicious food you know? | 😋🍜
noodles | We eat noodles with chopsticks. | How do you eat noodles? | 🍜🥢
bowl | I have a bowl of soup. | What is in your bowl? | 🥣🍲
menu | The menu has five desserts. | What is on the menu today? | 📋🍽️
dessert | Ice cream is my favourite dessert. | What dessert do you like? | 🍨🍰
""")

GX.update({
    "1.1": "Use the past continuous for the long action and the past simple for the short one: I was reading when the phone rang.",
    "1.2": "The speech goes first, then who said it: ‘Run!’ shouted Tom. Each new speaker starts a new line.",
    "2.1": "Some superlatives are special: good becomes the best, bad becomes the worst.",
    "2.2": "Use going to for a plan you made before you speak: We are going to visit Grandma on Sunday.",
    "3.1": "A simile helps the reader see a picture: as quiet as a mouse, as busy as a bee.",
    "3.2": "Opinion words like lovely or ugly always come first: a lovely big garden.",
    "4.1": "Reports say who, what, where and when in the first sentence, with verbs in the past simple.",
    "4.2": "Choose he or she for one person, it for a thing and they for more than one.",
    "5.1": "Must is a strong rule. Mustn't means do not do it. After must, use the verb with no -s.",
    "5.2": "An adverb tells us how: say it sadly, happily, quietly or loudly.",
    "6.1": "Instructions do not say you: just start with the verb, like cut, put or wash.",
    "6.2": "Ask How many? about things you can count and How much? about things you cannot count.",
})
