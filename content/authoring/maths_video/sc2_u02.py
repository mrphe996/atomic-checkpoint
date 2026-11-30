# -*- coding: utf-8 -*-
"""Science Stage 2 · Unit 2 lesson videos (Camday's own script, spoken by Captain Pearl), with moving drawings (art_kids.py, art_body.py, art_food.py)."""
from maths_video.prim import *
from maths_video.art_kids import growth, grow_on, sort_board, sort_go
from maths_video.art_body import runner, run, hands, wash, cycle4, go_cycle
from maths_video.art_food import plate

VIDEOS = {}
GR, CY, PL, RN, HD, SB = "gr", "cy", "pl", "rn", "hd", "sb"
PEOPLE = ["👶", "🧒", "🧑", "🧔"]
DAY = [("🍌", 0), ("🍭", 1), ("⚽", 0), ("📺", 1), ("🛏️", 0)]

VIDEOS["2.1"] = [
    SC("story", "Baby photos",
       S("Lucy looks at old photos. There she is as a baby! Now she is 7 years old.", EMO("🖼️", 620, 220, 100, on="old photos"), EMO("👶", 780, 250, 70, on="a baby"), EMO("👧", 910, 220, 110, on="7 years old")),
       S("How do living things change as they grow? Let's find out.", T("How do we **change** as we grow?", x=80, y=420, w=460))),
    SC("recall", "Living things grow",
       S("Let's remember. All living things grow.", ART(GR, growth(["🌱", "🌿", "🌳"]), 520, 180, 460), *grow_on(GR, 3, ["remember", "living", "grow"])),
       S("Quick question. Does a rock grow?", EMO("🪨", 700, 470, 70), T("Does a rock grow?", x=80, y=320, id="q"), wait=3),
       S("No! A rock is not alive.", TICK("q"), B("No!", x=80, y=390, color=GREEN))),
    SC("idea", "Growing up",
       S("Animals have young. The young grow into adults.", T("**young** → **adult**", x=80, y=190, on="young grow")),
       S("A puppy grows into a dog. A chick grows into a hen.", ART(GR, growth(["🐶", "🐕"], ["puppy", "dog"]), 520, 110, 440), *grow_on(GR, 2, ["puppy", "a dog"]),
         ART("gr2", growth(["🐥", "🐔"], ["chick", "hen"]), 520, 330, 440), *grow_on("gr2", 2, ["chick", "a hen"])),
       S("A baby grows into a child, then a teenager, then an adult.", OUT(GR), OUT("gr2"), ART("gr3", growth(PEOPLE, ["baby", "child", "teenager", "adult"]), 520, 200, 460), *grow_on("gr3", 4, ["A baby", "a child", "teenager", "an adult"]))),
    SC("idea", "Some young look different",
       S("Some young do not look like their parents at first. A caterpillar becomes a butterfly!", ART(CY, cycle4(["🥚", "🐛", "🫘", "🦋"], ["egg", "caterpillar", "chrysalis", "butterfly"]), 560, 120, 380), *go_cycle(CY, ["first", "caterpillar", "becomes", "butterfly"])),
       S("It changes its whole body shape as it grows.", T("whole body **changes**", x=80, y=200, w=420, on="changes"), GLOW(CY, ["c1", "c3"], on="whole body"))),
    SC("ido", "Watch me",
       S("Watch me match a lamb to its adult. A lamb has woolly fur, and says baa. It grows into a sheep!", ART(GR, growth(["🐑", "🐏"], ["lamb", "sheep"]), 520, 200, 440), *grow_on(GR, 2, ["match a lamb", "a sheep"]), B("sheep", x=80, y=290, color=GREEN, on="a sheep"))),
    SC("wedo", "Together",
       S("Let's think together. A calf grows into which adult? A cow, or a horse? Think with me.", EMO("🐮", 640, 250, 80), EMO("🐄", 800, 250, 100), EMO("🐎", 940, 250, 100), wait=3),
       S("A cow!", B("cow", x=80, y=200, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. What does a kitten grow into? A dog, a hen, or a cat? Pause the video and choose.", EMO("🐱", 700, 240, 90), pause="2.1-k1", do=[PAUSE("What does a kitten grow into?")]),
       S("A cat!", B("cat", x=80, y=200, color=GREEN), EMO("🐈", 860, 240, 110, at=0.1)),
       S("One more. A tadpole lives in a pond. It grows legs, and loses its tail. What does it grow into? Pause the video and choose.", EMO("〰️", 700, 440, 60, on="tadpole"), pause="2.1-k2", do=[PAUSE("What does a tadpole grow into?")]),
       S("A frog!", B("frog", x=80, y=300, color=GREEN), EMO("🐸", 860, 430, 100, at=0.1))),
    SC("error", "Spot the mistake",
       S("Kiko said: a caterpillar grows into a bigger caterpillar. Can you spot the mistake?", EMO("🐛", 700, 260, 110), T("→ bigger caterpillar?", x=80, y=210, w=420, id="bad", on="bigger caterpillar"), wait=3),
       S("A caterpillar changes into a butterfly!", CROSS("bad", on="changes into"), ART(CY, cycle4(["🥚", "🐛", "🫘", "🦋"], ["egg", "caterpillar", "chrysalis", "butterfly"]), 560, 120, 380), *go_cycle(CY, ["A caterpillar", "caterpillar", "changes", "butterfly"]))),
    SC("life", "In real life",
       S("Farmers watch their animals grow. Doctors measure babies, to check they are growing well.", EMO("👩‍🌾", 620, 220, 90, on="Farmers"), EMO("👩‍⚕️", 760, 220, 90, on="Doctors"), EMO("📏", 900, 220, 90, on="measure"))),
    SC("story", "Back to the photos",
       S("So Lucy was a baby. Now she is a child. One day she will be an adult!", ART("gr3", growth(["👶", "👧", "👩"], ["baby", "child", "adult"]), 520, 200, 460), *grow_on("gr3", 3, ["a baby", "a child", "an adult"]))),
    SC("summary", "Remember",
       S("Let's remember. Young animals grow into adults.", T("**Young** grow into **adults**.", x=80, y=190)),
       S("Some young look very different from their parents.", T("Some young look **different**.", x=80, y=260))),
]

VIDEOS["2.2"] = [
    SC("story", "Sleepy Sam",
       S("Sam stayed up late. He ate only sweets, and forgot to drink. Now he feels tired and grumpy.", EMO("👦", 620, 220, 100, on="Sam"), EMO("🍬", 780, 240, 70, on="sweets"), EMO("😫", 920, 220, 90, on="tired")),
       S("How can Sam stay healthy? Let's find out.", T("How do we stay **healthy**?", x=80, y=420))),
    SC("recall", "Growing up",
       S("Let's remember. Children grow into adults.", ART(GR, growth(["🧒", "🧑"], ["child", "adult"]), 520, 200, 400), *grow_on(GR, 2, ["Children", "adults"])),
       S("Quick question. What does a baby grow into?", T("baby → ?", x=80, y=330, id="q"), wait=3),
       S("A child!", TICK("q"), B("child", x=80, y=400, color=GREEN))),
    SC("idea", "What keeps us healthy",
       S("To stay healthy, we eat different kinds of food.", ART(PL, plate(), 560, 130, 380), SHOW(PL, ["veg", "carb", "protein", "dairy", "fat"], stag=0.4, on="different kinds", pt=True), T("**eat** well", x=80, y=190, on="eat")),
       S("We drink, exercise and sleep.", OUT(PL), ART(RN, runner(), 600, 140, 320), *run(RN, at=0.4), T("**drink**, **exercise**, **sleep**", x=80, y=260, w=440, on="drink"), EMO("💧", 920, 200, 60, on="drink"), EMO("😴", 920, 380, 60, on="sleep")),
       S("And we keep clean.", OUT(RN), ART(HD, hands(), 560, 150, 400), *wash(HD, on="clean"), T("keep **clean**", x=80, y=330, on="clean"))),
    SC("ido", "Watch me",
       S("Watch me plan a healthy day. Fruit for breakfast. Play outside. Brush my teeth. Go to bed on time!", ART(GR, growth(["🍌", "⚽", "🪥", "🛏️"], ["fruit", "play", "teeth", "bed"], row=True), 520, 200, 460), *grow_on(GR, 4, ["Fruit", "Play outside", "Brush", "bed on time"], row=True), B("healthy day!", x=80, y=320, color=GREEN, on="bed on time"))),
    SC("wedo", "Together",
       S("Let's think together. Which is better for your body: running in the park, or sitting all day? Think with me.", EMO("🏃", 680, 250, 100), EMO("🛋️", 860, 250, 100), wait=3),
       S("Running in the park! Exercise keeps us strong.", B("exercise", x=80, y=200, color=GREEN), ART(RN, runner(), 600, 140, 320, at=0.3), *run(RN, at=0.4))),
    SC("youtry", "Your turn",
       S("Your turn. Which drink is best for you every day? Water, a fizzy drink, or a milkshake? Pause the video and choose.", EMO("💧", 640, 240, 80), EMO("🥤", 780, 240, 80), EMO("🥛", 920, 240, 80), pause="2.2-k1", do=[PAUSE("Which drink is best for you every day?")]),
       S("Water!", B("water", x=80, y=200, color=GREEN)),
       S("One more. Why do we wash our hands before eating? Pause the video and choose.", EMO("🧼", 700, 440, 70), pause="2.2-k2", do=[PAUSE("Why do we wash our hands before eating?")]),
       S("To wash away germs! Germs are too small to see, and they can make us ill.", B("to wash away germs", x=80, y=300, w=440, color=GREEN), ART(HD, hands(), 560, 150, 400, at=0.1), *wash(HD, on="wash away"))),
    SC("error", "Spot the mistake",
       S("Kiko said: I only need to eat sweets, because they taste nice. Can you spot the mistake?", EMO("🍭", 720, 250, 110), T("only sweets?", x=80, y=210, id="bad", on="only need"), wait=3),
       S("We need different kinds of food, like fruit, vegetables and bread. Sweets are only a treat!", CROSS("bad", on="different kinds"), ART(PL, plate(), 560, 130, 380), SHOW(PL, ["veg", "carb", "protein", "dairy", "fat"], stag=0.4, on="fruit", pt=True))),
    SC("life", "In real life",
       S("Athletes eat well and sleep a lot, so their bodies work their best. Nurses wash their hands many times a day.", EMO("🏅", 660, 220, 90, on="Athletes"), EMO("👩‍⚕️", 840, 220, 90, on="Nurses"))),
    SC("story", "Back to Sam",
       S("So Sam eats fruit, drinks water, plays outside and goes to bed on time. Now he feels great!", ART(SB, sort_board(DAY, ["healthy", "not every day"]), 520, 150, 460), *sort_go(SB, DAY, ["healthy", "not every day"], at=0.2), EMO("😄", 140, 420, 90, on="feels great"))),
    SC("summary", "Remember",
       S("Let's remember. Eat different foods, and drink water.", T("Eat **different foods**, drink **water**.", x=80, y=190, w=460)),
       S("Exercise, sleep, and keep clean.", T("**Exercise**, **sleep**, keep **clean**.", x=80, y=260, w=460)),
       S("Wash your hands to wash away germs.", T("Wash hands: no **germs**.", x=80, y=330))),
]
