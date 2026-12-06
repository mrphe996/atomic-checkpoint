# -*- coding: utf-8 -*-
"""English Stage 2: one example sentence, one example question and a small picture scene (2-3 emojis) for every new word,
plus one more line of grammar help for each lesson (GX). Camday's own short sentences for ages 6-7.
EX[lesson][word] = (sentence, question, scene)"""

EX, GX = {}, {}

def put(sec, rows):
    EX[sec] = {w: (s, q, e) for w, s, q, e in (r.split(" | ") for r in rows.strip().split("\n"))}

put("1.1", """
mother | My mother reads me a story at night. | Where is your mother now? | 👩📖🌙
father | My father cooks rice for us. | What does your father like to cook? | 👨🍚
sister | My sister has a red bike. | Have you got a sister? | 👧🚲
brother | My brother is ten years old. | How old is your brother? | 👦🔟
baby | The baby is sleeping in the cot. | Is the baby happy? | 👶😴
grandma | My grandma makes good cakes. | Where does your grandma live? | 👵🎂
""")
put("1.2", """
kitchen | Mum is in the kitchen. | What is in your kitchen? | 🍳👩
bedroom | My teddy is in my bedroom. | Is your bedroom big or small? | 🛏️🧸
bathroom | I wash my hands in the bathroom. | Where is the bathroom? | 🛁🧼
garden | There are flowers in the garden. | Do you play in the garden? | 🌷🌳
door | Please open the door. | Is the door open? | 🚪🔑
window | The cat is at the window. | What can you see from the window? | 🪟🐱
""")
put("2.1", """
pencil | I draw a cat with my pencil. | Have you got a pencil? | @catdrawing
ruler | I draw a line with my ruler. | Is your ruler long? | @ruler @pencil
rubber | My rubber is in my bag. | Can I use your rubber, please? | @rubber @bag
bag | My bag is blue. | What is in your bag? | @bagblue
book | I read a book about dogs. | What is your book about? | @dogbook
desk | My book is on my desk. | Where is your desk? | @desk
""")
put("2.2", """
teacher | My teacher is very kind. | What is your teacher's name? | 🧑‍🏫😊
friend | Ana is my best friend. | Who is your best friend? | 👧🤝👦
lunch | I eat lunch at twelve o'clock. | What do you eat for lunch? | 🥪🕛
playground | We run in the playground. | Is your playground big? | 🛝🏃
read | I read with my dad every day. | Can you read this word? | 📖👨
write | I write my name on the paper. | Can you write your name? | ✍️📄
""")
put("3.1", """
rabbit | The rabbit has long ears. | Have you got a rabbit? | 🐰🥕
parrot | The parrot can say hello. | What colour is the parrot? | 🦜👋
tortoise | The tortoise is very slow. | Can a tortoise run fast? | 🐢🐌
hamster | My hamster eats seeds. | What does a hamster eat? | 🐹🌻
fur | The cat has soft fur. | Has your pet got fur? | 🐱🧶
cage | The hamster sleeps in its cage. | Is the cage big? | 🐹🏠
""")
put("3.2", """
lion | The lion can roar. | Is a lion big or small? | 🦁📢
elephant | The elephant has a long trunk. | Can an elephant swim? | 🐘💦
monkey | The monkey climbs a tree. | What does a monkey eat? | 🐒🌳🍌
crocodile | The crocodile lives in the river. | Has a crocodile got big teeth? | 🐊🌊
tall | The giraffe is very tall. | Who is tall in your family? | 🦒📏
strong | The elephant is very strong. | Are you strong? | 🐘💪
""")
put("4.1", """
bread | I eat bread with jam. | Do you like bread? | 🍞🍓
rice | We eat rice for dinner. | Do you eat rice every day? | 🍚🥢
egg | Grandma cooks an egg for me. | Do you like eggs? | 🥚🍳
banana | The monkey likes bananas. | Is a banana yellow? | 🍌🐒
carrot | The rabbit eats a carrot. | Do you like carrots? | 🥕🐰
soup | The soup is hot. | What soup do you like? | 🍲🥄
""")
put("4.2", """
market | We buy fruit at the market. | What can you buy at the market? | 🧺🍎
apples | I have got some red apples. | Have you got any apples? | 🍎🍏
tomato | The tomato is red. | Do you like tomatoes? | 🍅🥗
fish | Dad buys a big fish. | Do you eat fish? | 🐟🧺
buy | I want to buy some bananas. | What do you want to buy? | 💰🍌
please | Two apples, please. | Can I have some water, please? | 🙏🍎
""")
put("5.1", """
sunny | It is sunny today. | Is it sunny today? | ☀️😎
rainy | It is rainy, so I take my umbrella. | What do you wear on a rainy day? | 🌧️☂️
windy | It is windy, so we fly a kite. | Is it windy today? | 🌬️🪁
cloudy | It is cloudy and grey. | Is the sky cloudy? | ☁️☁️
hot | It is hot at the beach. | Is it hot today? | 🥵🏖️
cold | It is cold in winter. | Is it cold outside? | 🥶❄️
""")
put("5.2", """
coat | I am wearing a warm coat. | What colour is your coat? | 🧥❄️
hat | Tom is wearing a big hat. | Have you got a hat? | 👒☀️
boots | I wear boots in the rain. | Are your boots new? | 🥾🌧️
scarf | My scarf is long and red. | Are you wearing a scarf? | 🧣🥶
dress | My sister is wearing a pink dress. | Do you like this dress? | 👗💗
shorts | I wear shorts on hot days. | Are you wearing shorts? | 🩳☀️
""")
put("6.1", """
kite | My kite is in the sky. | What colour is your kite? | 🪁☁️
doll | Her doll has got long hair. | Have you got a doll? | 🪆👧
ball | Kick the ball to me! | Where is your ball? | ⚽👟
train | My toy train is very fast. | Is your train long? | 🚂🛤️
robot | His robot can walk. | What can your robot do? | 🤖🚶
puzzle | We do a puzzle together. | Can you do this puzzle? | 🧩👫
""")
put("6.2", """
jump | Frogs can jump high. | Can you jump high? | 🐸⬆️
run | I run in the park. | Can you run fast? | 🏃🌳
throw | Throw the ball to Sam. | Can you throw a ball far? | 🤾⚽
catch | Catch the ball! | Can you catch a ball? | 🧤⚽
turn | It is your turn now. | Whose turn is it? | 🔄🎲
win | I want to win the game. | Who can win the race? | 🏆😄
""")

GX.update({
    "1.1": "Point to one person and say ‘This is my mum.’ Point to two people and say ‘These are my brothers.’",
    "1.2": "In is inside a box or a room, on is on top, and under is below.",
    "2.1": "Listen to the first sound: an apple, an egg, but a bag, a book.",
    "2.2": "We often say I've got and I haven't got. For he and she, say has got and hasn't got.",
    "3.1": "After can and can't, the verb does not change: she can swim, not she can swims.",
    "3.2": "Say the describing word first, then the animal: a big lion, a long snake.",
    "4.1": "Add s for he and she: Tom likes rice. Use doesn't like for no: Mia doesn't like soup.",
    "4.2": "Some means a few or a little. We ask with any: Have you got any milk?",
    "5.1": "It's is short for it is. It isn't is short for it is not.",
    "5.2": "I am wearing, you are wearing, he is wearing, they are wearing: the verb ends in -ing.",
    "6.1": "My is for me, your is for you, his is for a boy and her is for a girl.",
    "6.2": "Start with the doing word: Jump! Run! Stop! Say Let's when everyone does it together.",
})
