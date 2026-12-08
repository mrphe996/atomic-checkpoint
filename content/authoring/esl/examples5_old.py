# -*- coding: utf-8 -*-
# Old Stage 5 course (stage5_old.py) only: renamed so the rebuilt Stage 5 lessons do not pick up its word examples and extra grammar lines.
"""English Stage 5: one example sentence, one example question and a small picture scene (2-3 emojis) for every new word,
plus one more line of grammar help for each lesson (GX). Camday's own sentences for ages 9-10.
EX[lesson][word] = (sentence, question, scene)"""

EX, GX = {}, {}

def put(sec, rows):
    EX[sec] = {w: (s, q, e) for w, s, q, e in (r.split(" | ") for r in rows.strip().split("\n"))}

put("1.1", """
detective | Nina wants to be a detective when she grows up. | What does a detective do? | 🕵️🔍
clue | The blue feather was an important clue. | What clue did Nina find? | 🪶🧩
suspect | The cleaner was the first suspect. | Who was the main suspect? | 🤨🧹
evidence | The tiny footprints were evidence. | What evidence did they find? | 👣🔎
footprint | There was a muddy footprint by the door. | Whose footprint was it? | 👣🚪
solve | Nina solved the mystery in one morning. | How did Nina solve the mystery? | 💡🧩
""")
put("1.2", """
possible | It is possible that the gardener took it. | Is it possible to be in two places at once? | 🤔❓
certain | I am certain that Sam did it. | How can you be certain? | 💯✅
alibi | Mia had an alibi: she was in London. | What was Mia's alibi? | 🧾🏙️
guilty | The guilty boy said sorry. | Who was guilty? | 😳👦
innocent | The cleaner was innocent. | How do we know he was innocent? | 😇🧹
deduce | From the wet bag, we can deduce that Sam was outside. | What can you deduce from the clue? | 🧠🎒💧
""")
put("2.1", """
invent | Who invented the first telephone? | What would you like to invent? | 💡☎️
inventor | The inventor has made a new kind of bike. | Which inventor do you admire? | 🧑‍🔬🚲
machine | This machine makes paper cups. | What machine do you use every day? | ⚙️🥤
design | She has designed a chair for small children. | What would you design for your school? | ✏️🪑
improve | Phones have improved a lot in ten years. | How can we improve our classroom? | 📈📱
electricity | Lights and computers need electricity. | What uses electricity in your home? | ⚡💡
""")
put("2.2", """
explain | Can you explain how a bottle is recycled? | Can you explain this picture? | 🗣️💡
process | Making paper is a long process. | What is the first step in the process? | 🔁📋
material | Glass is a strong material. | What material is your desk made of? | 🧱🪵
recycle | Plastic bottles are recycled into new things. | What do you recycle at home? | ♻️🍼
factory | Cars are made in a factory. | What is made in a factory? | 🏭🚗
melt | The plastic is melted in a hot oven. | What melts in the sun? | 🔥🫠
""")
put("3.1", """
personification | ‘The sun smiled’ is personification. | Can you write some personification about the rain? | ☀️😊
stretch | The city stretches and wakes up. | What do you do when you stretch? | 🙆🏙️
yawn | The sleepy shop yawned and opened its doors. | When do you yawn? | 🥱🏪
hum | The fridge hums all night. | What hums in your house? | 🎵🧊
rush | People rush to catch the bus. | Why do people rush in the morning? | 🏃🚌
dawn | At dawn, the sky turns pink. | What can you hear at dawn? | 🌅🐦
""")
put("3.2", """
haiku | We wrote a haiku about autumn. | Can you write a haiku about the sea? | 📜🍂
syllable | ‘Ba-na-na’ has three syllables. | How many syllables are in your name? | 🍌3️⃣
synonym | ‘Huge’ is a synonym for ‘big’. | What is a synonym for ‘happy’? | 🔁📖
petal | A pink petal fell into the pond. | How many petals has this flower got? | 🌸🍃
ripple | The stone made a ripple on the lake. | What makes a ripple on water? | 🪨💧〰️
shimmer | The lake shimmers in the moonlight. | What shimmers on a hot day? | ✨🌙🌊
""")
put("4.1", """
persuade | We want to persuade the council to save the park. | How can you persuade your parents? | 🗣️👍
campaign | Our class started a campaign to save the park. | What campaign would you start? | 📢🌳
protect | We must protect the birds' homes. | How can we protect wildlife? | 🛡️🐦
wildlife | The park is full of wildlife. | What wildlife lives near your home? | 🦔🦋🐦
council | The council will decide next week. | What does the town council do? | 🏛️👥
petition | Five hundred people signed the petition. | Would you sign a petition to save a park? | 📝✍️
""")
put("4.2", """
advert | The advert says the bag glows in the dark. | Which advert do you remember? | 📺🎒
product | This product is made in Spain. | What new product would you like? | 📦✨
customer | The customer asked for a smaller size. | What does a customer want? | 🛍️🧑
bargain | The bag was a bargain at half price. | Have you ever found a bargain? | 💰🏷️
amazing | The advert says it is an amazing bag. | Is it really amazing? | 🤩🎒
guarantee | The bag comes with a two-year guarantee. | How long is the guarantee? | 📜✅
""")
put("5.1", """
myth | The myth explains why the sea is salty. | Do you know a myth about the moon? | 🌊🧂📖
legend | The legend tells of a brave king. | What legend do you know? | 👑📖
magic | The mill had magic powers. | What magic power would you like? | ✨🪄
greedy | The greedy brother wanted all the salt. | Why was the brother greedy? | 🤑🧂
grind | The mill could grind salt from nothing. | What can a mill grind? | ⚙️🧂
sink | The heavy boat began to sink. | Why did the boat sink? | 🚣🌊⬇️
""")
put("5.2", """
hero | Amara was the hero of the village. | Who is a hero to you? | 🦸‍♀️🏘️
quest | Amara went on a quest to find the river dragon. | What would your quest be? | 🗺️🐉
challenge | Crossing the mountain was a big challenge. | What is a challenge for you? | ⛰️💪
climax | The climax is when Amara meets the dragon. | What is the climax of your favourite story? | 🐉⚡
reward | Her reward was clean water for the village. | What reward did Amara get? | 🏆💧
village elder | The village elder gave Amara a map. | What advice did the village elder give? | 👴🗺️
""")
put("6.1", """
planet | Mars is a red planet. | Which planet is the biggest? | 🪐🔴
orbit | The Earth orbits the sun. | How long does the Earth take to orbit the sun? | 🌍☀️🔄
astronaut | The astronaut floated in the space station. | Would you like to be an astronaut? | 👩‍🚀🛰️
gravity | Gravity keeps our feet on the ground. | Is there gravity on the moon? | ⬇️🌍
atmosphere | Earth's atmosphere gives us air to breathe. | Does Mars have an atmosphere? | 🌍💨
telescope | We looked at Jupiter through a telescope. | What can you see with a telescope? | 🔭🪐
""")
put("6.2", """
discussion | We had a discussion about living on Mars. | What was the discussion about? | 💬🪐
argument | A good argument gives a reason. | What is your best argument? | 🗣️💡
expensive | Space travel is very expensive. | Why is a trip to Mars expensive? | 💸🚀
survive | People could not survive on Mars without air. | What do people need to survive? | 🫁🪐
explore | Robots explore Mars before people go. | Which planet would you like to explore? | 🤖🔍🪐
conclusion | In the conclusion, give your own opinion. | What is your conclusion? | 🏁💭
""")

GX.update({
    "1.1": "We can also use that for people and things: the girl that found the clue. Where is only for places.",
    "1.2": "Might, could, must and can't are followed by the verb with no -s: it might be, she can't be.",
    "2.1": "Use the present perfect when the time is not said. When you say the time, use the past simple: I visited it in 2020.",
    "2.2": "Add by to say who does the action: The bottles are collected by a lorry.",
    "3.1": "To find personification, look for a thing doing a person's action, like the wind sang or the house slept.",
    "3.2": "Choose the synonym that fits best: a tiny ant, but a vast desert.",
    "4.1": "The if part can come first or second. When it comes first, put a comma after it.",
    "4.2": "Ask: Can I check it? If yes, it is a fact. If it is a feeling or a judgement, it is an opinion.",
    "5.1": "The past perfect shows which action happened first. The later action uses the past simple.",
    "5.2": "Meanwhile shows two things happening at the same time in different places.",
    "6.1": "We can add almost or nearly: Venus is nearly as big as Earth.",
    "6.2": "Pronouns and time words change too: I becomes he or she, and today becomes that day.",
})
