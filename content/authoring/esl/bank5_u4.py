# -*- coding: utf-8 -*-
"""Stage 5 Unit 4 · Persuade Me!: the first conditional (4.1), fact or opinion and persuasive words (4.2).
Tracks 45, 10 (practice), 44, 46 (Unit Test)."""
from ekit import MC
from bank6 import F, C, W, paper

FC, FO, LI, RD = "First conditional", "Fact or opinion", "Listening", "Reading"
HF = "Plan first. Then check: If + present simple (no will), then will + verb. Facts can be checked; opinions use best, amazing, I think."
EV = "{0}. The words that show it: “{1}”"

# ------------------------------------------------------------------ Lesson 4.1: first conditional (Track 45 · sandstorm safety)
T45 = {"title": "Track 45 · Staying safe in a sandstorm", "set": "A speaker gives advice for a severe sandstorm.", "audio": "cup:ge5/track45", "lines": [],
       "pics": [{"e": "🏠🪟", "t": "At home"}, {"e": "🧕🥽", "t": "Outside"}, {"e": "🚗", "t": "In a car"}, {"e": "🐪🏜️", "t": "In the desert"}]}
L1 = [MC("Listen to Track 45. What is best to do at home during a severe sandstorm?", "close the windows and doors and stay inside", ["open the windows to let the air in", "go out and check the car"], o="O1", skill=LI,
         reason="Best to close all the windows and doors in your house and to stay inside."),
      F("Listen again. If you are outside, your body should be covered in ___.", "clothing|clothes", "What do we wear?", "make sure your body is covered in clothing", sk=LI),
      MC("Listen again. What should you wear to protect your eyes?", "goggles", ["sunglasses", "a cap"], o="O1", skill=LI, reason="You should also wear a mask and goggles to protect your eyes."),
      F("Listen again. You shouldn't drive because you won't be able to see the ___.", "road|the road", "What do drivers need to see?", "you won't be able to see the road", sk=LI),
      MC("Listen again. If you are with a camel in the desert, what should you do?", "sit it down and lie against its side", ["ride it home quickly", "climb on top of it"], o="O1", skill=LI,
         reason="sit it down and lie against its side – camels are used to sandstorms"),
      F("Use the first conditional: If you ___ (not cover) your body, the sand will hurt you.", "don't cover|do not cover", "After If: present simple, not will.",
        "If you don't cover your body, the sand will hurt you: If + present simple.", (("won't cover|will not cover", "No will after If. Use the present simple: don't cover."), ("didn't cover", "This is about the future: present simple after If.")), sk=FC),
      F("Use the first conditional: If you drive in a sandstorm, you ___ (not see) the road.", "won't see|will not see", "The result: will / won't + verb.",
        "you won't see the road: will not + verb.", (("don't see|do not see", "The result part needs will / won't."), ("won't saw", "After won't use the base form: see.")), sk=FC)]
for q in L1: q["listen"] = T45
P1 = F("Example: we / lose the park → the birds / lose their homes = If we lose the park, the birds will lose their homes.\nNow you: If it ___ (rain) tomorrow, we will stay inside.", "rains",
       "After If: present simple. it → -s.", "If it rains: If + present simple.", (("will rain", "No will after If."), ("rain", "it → rains.")), sk=FC)
P2 = F("If you sign the petition, you ___ (help) the park.", "will help|'ll help", "The result: will + verb.", "you will help: will + verb.", (("help", "The result needs will."), ("will helps", "After will use the base form: help.")), sk=FC)
P3 = F("If Kai ___ (finish) his homework, he will play football.", "finishes", "Kai = he → -es.", "If Kai finishes: present simple after If.", (("will finish", "No will after If."), ("finish", "Kai = he → finishes.")), sk=FC)
P4 = F("We ___ (not go) to the beach if it is stormy.", "won't go|will not go", "The result: won't + verb.", "We won't go … if it is stormy.", (("don't go", "The result needs will / won't."),), sk=FC)
P5 = C("Complete the sentence.", "If Astro {0} (find) the map, he {1} (tell) us.", ["finds", "will tell|'ll tell"], "If-part: present simple. Result: will + verb.", "If Astro finds the map, he will tell us.",
       (("will find", "No will after If."), ("tells", "The result needs will.")), sk=FC)
P6 = F("Find the mistake. Type the whole sentence correctly: “If it will snow, we will build a snowman.”", "If it snows, we will build a snowman|If it snows we will build a snowman|If it snows, we'll build a snowman",
       "Look at the If-part.", "If it snows (present simple), we will build …", sk=FC, d="H")
P7 = F("Find the mistake. Type the whole sentence correctly: “If you eat too many sweets, you get toothache tomorrow.”", "If you eat too many sweets, you will get toothache tomorrow|If you eat too many sweets, you'll get toothache tomorrow",
       "tomorrow = the future result.", "… you will get toothache tomorrow: will in the result.", sk=FC, d="H")
P8 = MC("Which sentence is correct?", "If we plant trees, the air will be cleaner.", ["If we will plant trees, the air will be cleaner.", "If we plant trees, the air is cleaner tomorrow."], o="O1", skill=FC,
        reason="If + present simple, will + verb.")
P9 = F("Join with if: “The lake closes. The glow-fish will lose their home.”", "If the lake closes, the glow-fish will lose their home|If the lake closes the glow-fish will lose their home",
       "If + the first sentence, + the second.", "If the lake closes, the glow-fish will lose their home.", sk=FC, d="H")
P10 = F("Finish the sentence with will: “If you don't wear a coat, …”", "/\\b(will|'ll|won't|will not)\\s+\\w+/i", "… you will be cold / you'll catch a cold.", "If you don't wear a coat, you will be cold.", sk=FC, d="H", ans="you will be cold")
P11 = F("Make it a question: you / do / if it rains on Saturday? → What …", "What will you do if it rains on Saturday|What will you do if it rains on Saturday?",
        "What + will + you + do + if + present simple?", "What will you do if it rains on Saturday?", (("What will you do if it will rain on Saturday", "No will after if."),), sk=FC, d="H")
P12 = C("Complete the leaflet.", "If the council {0} (build) the car park, the foxes {1} (lose) their home. If you {2} (sign) our petition, we {3} (stop) them!",
        ["builds", "will lose", "sign", "will stop"], "Each sentence: If + present simple, will + verb.", "builds / will lose / sign / will stop", (("will build", "No will after If."),), sk=FC, d="VH")
P13 = W("Persuade your class to save water (3 sentences). Use the first conditional at least twice.",
        [("uses If + present simple", "\\bif\\s+(we|you|people|everyone|they|i)\\s+(don['’]t\\s+|do not\\s+)?\\w+"), ("uses will / won't + verb", "\\b(will|won['’]t|'ll)\\s+\\w+"), ("asks or tells the reader to act", "please|let['’]s|turn off|save|don['’]t|you should|we should")],
        "If we turn off the tap when we brush our teeth, we will save litres of water every day. If we don't save water, our rivers will dry up. Please turn off the tap!", words=25, sent=(3, 4), d="VH", hint=HF)
P14 = W("Track 45 gives sandstorm advice. Write 3 sentences of advice for another kind of storm (snow, rain, wind). Use if at least twice.",
        [("names a kind of storm or weather", "snow|rain|wind|storm|typhoon|flood|blizzard|thunder|lightning"), ("uses If + present simple", "\\bif\\s+\\w+\\s+\\w+"), ("uses will / should / won't", "\\b(will|won['’]t|should|shouldn['’]t|'ll)\\b")],
        "If there is a blizzard, stay at home. If you go out, you will get very cold, so wear a warm hat and gloves. You shouldn't drive, because the roads will be icy.", words=25, sent=(3, 4), d="VH", hint=HF)

# ------------------------------------------------------------------ Lesson 4.2: fact or opinion (Track 10 · a talk about healthy eating)
T10 = {"title": "Track 10 · Why it is important to eat healthily", "set": "A girl from Class 5B gives a talk to persuade her class to eat well.", "audio": "cup:ge5/track10", "lines": [],
       "pics": [{"e": "🍎🥦", "t": "Fruit and vegetables"}, {"e": "🍚🍞", "t": "Grains"}, {"e": "🥛🧀", "t": "Dairy"}, {"e": "🐟🥚", "t": "Protein"}, {"e": "🍰🍫", "t": "Treats"}]}
L2 = [F("Listen to Track 10. Which class is the speaker from? Type: Class ___.", "5B|5 B", "Listen to the start.", "I'm from Class 5B.", sk=LI),
      MC("Listen again. Why should we eat fruit and vegetables every day?", "They give us vitamins and minerals.", ["They are cheap.", "They taste sweet."], o="O2", skill=LI,
         reason="they give us vitamins and minerals which our body needs"),
      F("Listen again. Carbohydrates (pasta, rice, bread) give us ___.", "energy", "What do we need to do things every day?", "carbohydrates, which give us energy", sk=LI),
      F("Listen again. Calcium makes our bones and ___ strong.", "teeth", "What do we brush every day?", "this makes our bones and teeth strong", sk=LI),
      MC("Listen again. Which foods have protein?", "meat, fish and eggs", ["sweets and cakes", "milk and yogurt only"], o="O2", skill=LI, reason="Foods that have protein are meat, fish and eggs."),
      MC("“Calcium makes our bones and teeth strong.” Is this a fact or an opinion?", "a fact – it can be checked", ["an opinion – it is what she feels", "neither"], o="O2", skill=FO,
         reason="A fact can be checked in a science book."),
      F("Listen again. What does she have for dessert? Type one thing.", "yogurt|a yogurt|fruit|a piece of fruit", "Listen to the end of the talk.", "for dessert I have a yogurt and a piece of fruit", sk=LI)]
for q in L2: q["listen"] = T10
S1 = F("Example: “The bike weighs 9 kg.” → fact (you can check it).\nNow you: “Bananas are the tastiest fruit.” Type fact or opinion.", "opinion", "Can you check it? Do all people agree?", "opinion – tastiest is what someone thinks.",
       (("fact", "Can everybody check this? Some people don't like bananas."),), sk=FO, o="O2")
S2 = F("“The Moon goes round the Earth.” Type fact or opinion.", "fact", "Can it be checked?", "fact – scientists can prove it.", (("opinion", "This can be checked and proved."),), sk=FO, o="O2")
S3 = F("“Football is the most exciting sport.” Type fact or opinion.", "opinion", "Do all people think this?", "opinion – most exciting is a feeling.", sk=FO, o="O2")
S4 = F("“This school bag has three pockets.” Type fact or opinion.", "fact", "Can you count them?", "fact – you can count the pockets.", sk=FO, o="O2")
S5 = F("Type the opinion word in: “It's an amazing film.”", "amazing", "Which word shows what someone thinks?", "amazing = an opinion word.", sk=FO, o="O2")
S6 = F("Type the opinion words in: “I think this is the best café in town.” (two words that show an opinion)", "/\\b(i think|best)\\b.*\\b(best|i think)\\b/i", "Look for I think and a -est word.",
       "I think … best: opinion words.", sk=FO, o="O2", d="H", ans="I think, best")
S7 = MC("Which is an opinion?", "This is the best pizza in town.", ["This pizza costs $5.", "This pizza has four slices."], o="O2", skill=FO, reason="best = an opinion. Price and slices can be checked.")
S8 = MC("Which is a fact?", "The straps glow in the dark.", ["It's the coolest bag ever.", "What a bargain!"], o="O2", skill=FO, reason="You can check whether the straps glow. coolest and bargain are opinions.")
S9 = F("Persuasive question: complete the advert. “___ you want warm feet all winter?” (one word)", "Do", "A yes / no question with you.", "Do you want …? – adverts ask questions to make you think yes!", sk=FO, o="O2")
S10 = F("Turn the fact into an opinion. Fact: “The bag costs $25.” Opinion: “The bag costs $25 – what a ___!” (a good price)", "bargain", "a very good price = a …", "What a bargain! – an opinion (someone thinks it's cheap).", sk=FO, o="O2", d="H")
S11 = F("Write one fact about your school.", "/\\b(is|are|has|have|there (is|are)|was|opens|starts|has got)\\b.*\\d|\\b(is in|is on|has|have|are)\\b/i", "Something everyone can check: a number, a place, a time.",
        "Our school has 600 students.", sk=FO, o="O2", d="H", ans="Our school has 600 students")
S12 = F("Write one opinion about your favourite food. Use best, amazing or I think.", "/\\b(best|amazing|i think|delicious|tastiest|favourite|greatest|perfect)\\b/i", "I think … / … is the best …",
        "I think pho is the best breakfast in the world.", sk=FO, o="O2", d="H", ans="I think pho is the best breakfast in the world")
S13 = C("Complete the advert with persuasive words: best, only, Hurry.", "Glow Socks – the {0} socks in the galaxy! {1} 5 star-coins! {2} – the offer ends on Friday!", ["best", "only", "hurry"],
        "a superlative / a small price / a word that makes you act fast", "the best socks / Only 5 star-coins / Hurry", sk=FO, o="O2", d="H")
S14 = W("Write an advert (3–4 sentences) for a new snack. Use one fact, one opinion and one question to the reader.",
        [("gives a fact (a number, an ingredient, a price)", "\\d|made from|made with|contains|costs|grams|calories"), ("gives an opinion (best, amazing, delicious, I think)", "best|amazing|delicious|tastiest|fantastic|great|i think"),
         ("asks the reader a question", "\\?")],
        "Are you hungry after school? Try Moon Crunch, the tastiest snack in the galaxy! It is made from oats and honey and has only 90 calories. Buy a box today!", words=25, sent=(3, 4), o="O2", d="VH", hint=HF)
CHK = [F("Check 1 · First conditional: “If it ___ (snow), we will build a snowman.”", "snows", "If + present simple", "snows", sk=FC, o="O1"),
       F("Check 2 · First conditional: “If you study, you ___ (pass) the test.”", "will pass|'ll pass", "will + verb", "will pass", sk=FC, o="O1"),
       F("Check 3 · First conditional: “If we ___ (not hurry), we will miss the bus.”", "don't hurry|do not hurry", "If + present simple (negative)", "don't hurry", sk=FC, o="O1"),
       F("Check 4 · “Paris is the capital of France.” Type fact or opinion.", "fact", "Can it be checked?", "fact", sk=FO, o="O2"),
       F("Check 5 · “Maths is the most boring subject.” Type fact or opinion.", "opinion", "Do all people agree?", "opinion", sk=FO, o="O2"),
       F("Check 6 · Type the opinion word: “What a fantastic idea!”", "fantastic", "a feeling word", "fantastic", sk=FO, o="O2")]
REFL = W("Reflect. Look at a sentence you have just corrected. Then finish: “Next time, I will check …” (what will you check, and how?)",
         [("says what to check next time", "next time|i will check|i'll check"), ("names a real point (no will after if, will + verb, can it be checked …)", "if|will|present|check|fact|opinion|prove")],
         "Next time, I will check that there is no will after if, and that the result has will + verb.", words=8, sent=(1, 2), sk="Reflection", o="O2", d="M", reflect=True)
P15 = F("If Mira ___ (win) the race, she will get a medal.", "wins", "Mira = she → -s.", "If Mira wins: present simple after If.", (("will win", "No will after If."), ("win", "Mira = she → wins.")), sk=FC)
P16 = F("If we don't leave now, we ___ (be) late.", "will be|'ll be", "The result: will + verb.", "we will be late", (("are", "The result needs will."),), sk=FC)
P17 = C("Complete the dialogue.", "Kai: What {0} you {1} (do) if the rocket breaks?\nMira: If it {2} (break), I {3} (call) Astro.", ["will", "do", "breaks", "will call|'ll call"],
        "Question: What will you do if …? Answer: If + present simple, will + verb.", "What will you do …? If it breaks, I will call Astro.", sk=FC, d="VH")
P18 = F("Find the mistake. Type the whole sentence correctly: “If the lake close, the fish will die.”", "If the lake closes, the fish will die|If the lake closes the fish will die", "the lake = it → -s.", "If the lake closes: it → closes.", sk=FC, d="H")
P19 = MC("Which ending is correct? “If you don't water the plants, …”", "they will die.", ["they die tomorrow.", "they will to die."], o="O1", skill=FC, reason="The result: will + verb (no to).")

BANK = {
    "4.1": {"r": L1, "p": [P1, P2, P3, P4, P5, P8, P15, P14], "a": [P6, P7, P9, P10, P11, P12, P16], "m": [P17, P18, P19, P13]},
    "4.2": {"r": L2, "p": [S1, S2, S3, S4, S5, S7, S8, S9], "a": [S6, S10, S11, S12, S13, S14], "m": CHK + [REFL]},
}

# ------------------------------------------------------------------ Unit Test (Unit 4)
T44 = {"title": "Track 44 · Extreme weather around the world", "set": "Four children describe extreme weather where they live.", "audio": "cup:ge5/track44", "lines": [],
       "pics": [{"e": "🇶🇦🏜️", "t": "Qatar"}, {"e": "🇨🇦❄️", "t": "Canada"}, {"e": "🇹🇼🌀", "t": "Taiwan"}, {"e": "🇧🇩🌧️", "t": "Bangladesh"}]}
T46 = {"title": "Track 46 · Weather update and news", "set": "A weather update, then the start of a news programme.", "audio": "cup:ge5/track46", "lines": [],
       "pics": [{"e": "🌤️🌡️", "t": "The weather update"}, {"e": "📺🌀", "t": "The news"}]}
LA1 = [MC("Qatar: how fast was the wall of sand travelling?", "about 80 km/h", ["about 8 km/h", "about 180 km/h"], reason="it was travelling at about 80 km/h"),
       F("Qatar: how long did the sandstorm last? Type the number of hours.", "3|three|3 hours|three hours", "", "It lasted for three hours.", sk=LI),
       MC("Canada: what did the family use to make a path out of the front door?", "a shovel", ["a broom", "their car"], reason="we had to use a shovel to make a path"),
       C("Complete the summary. (2 marks)", "In Taiwan they get 3–4 {0} a year. In other parts of the world they are called hurricanes or {1}.", ["typhoons|typhoon", "cyclones"], "", "typhoons / cyclones", sk=LI)]
LB1 = [MC("Canada: how long did it snow without stopping last year?", "a whole week", ["a whole month", "two days"], reason="it snowed for a whole week without stopping"),
       F("Canada: for how many days was there no electricity? Type a number.", "2|two", "", "We had no electricity for two days.", sk=LI),
       MC("Bangladesh: when is flooding most common?", "in the monsoon season, in summer", ["in winter, when it snows", "in spring, when it is windy"], reason="especially in the monsoon season … in the summer"),
       C("Complete the summary. (2 marks)", "Last month a nearby village was {0}. A lot of people lost their homes and {1}.", ["flooded", "animals"], "", "flooded / animals", sk=LI)]
LA2 = [F("What will the temperature be tomorrow? About ___ degrees Celsius. Type a number.", "21|twenty-one|twenty one", "", "temperatures of about 21 degrees Celsius", sk=LI),
       MC("Where might it rain in the afternoon?", "in mountain areas", ["by the sea", "in the city centre"], reason="some rain in mountain areas"),
       MC("What should you take if you go out in the evening?", "a jumper or a coat", ["an umbrella", "sunglasses"], reason="Make sure you have a jumper or a coat."),
       C("Complete the summary. (2 marks)", "The typhoon will be worst at {0} tomorrow. The storm should pass by {1}.", ["4pm|4 pm|4 p.m.|4 o'clock|four o'clock|16:00", "8pm|8 pm|8 p.m.|8 o'clock|eight o'clock|20:00"], "", "4pm / 8pm", sk=LI)]
LB2 = [F("How cold will it be in the evening? About ___ degrees Celsius. Type a number.", "5|five", "", "very cold with temperatures of 5 degrees", sk=LI),
       F("What time will the weather presenter be back? Type: ___ o'clock.", "8|eight", "", "I'll be back at 8 o'clock with a full report.", sk=LI),
       MC("What is the news warning about?", "a typhoon", ["a sandstorm", "a heatwave"], reason="We start with a warning about a typhoon."),
       C("Complete the summary. (2 marks)", "Tomorrow it will be about {0} degrees in the day and extremely {1}.", ["28|twenty-eight", "humid"], "", "28 / humid", sk=LI)]

TXA = """SAVE STARLIGHT LAKE!
The Space Council wants to build a rocket park where Starlight Lake is now. We think this is a terrible idea.
Starlight Lake is the only lake on Planet Pip. More than three hundred glow-fish live in it, and every night they light up the water like a sky full of stars.
If the council builds the rocket park, the glow-fish will lose their home. If the lake disappears, the birds will have nowhere to drink.
Every weekend, families from all over the planet come to swim and have picnics here. Where will they go if the lake closes?
Do you want noise and smoke instead of stars? Of course not!
Please sign our petition at the Moon Café before 1st May. If ten thousand people sign, the council will have to listen.
Kai, Mira and Astro – Friends of Starlight Lake"""
TXB = """COMET BOOTS – the best boots in the galaxy!
Are your feet cold on icy planets? Do you slip on moon dust? Then you need Comet Boots!
Comet Boots have soft wool inside and special grips underneath. They weigh only 600 grams, and they come in five colours.
The lights on the heels flash when you walk, so your friends can find you in the dark.
'They're amazing! I wore them on Planet Frost and my toes were warm all day,' says Mira, age 10.
Only 40 star-coins – a fantastic price!
If you buy a pair this week, we will give you a free pair of glow socks.
Hurry – the offer ends on Sunday!"""
RA = [MC("What does the Space Council want to build?", "a rocket park", ["a new lake", "a café"], reason="wants to build a rocket park where Starlight Lake is now"),
      F("How many glow-fish live in the lake? Type a number.", "300|three hundred|more than 300|more than three hundred", "", "More than three hundred glow-fish", sk=RD),
      MC("What happens every night?", "The glow-fish light up the water.", ["Families swim in the lake.", "The council meets."], reason="every night they light up the water"),
      F("Where can you sign the petition? Type: at the Moon ___.", "Café|Cafe", "", "at the Moon Café", sk=RD),
      F("How many people need to sign? Type a number.", "10000|10,000|ten thousand", "", "If ten thousand people sign …", sk=RD),
      MC("Which sentence is an opinion?", "We think this is a terrible idea.", ["Starlight Lake is the only lake on Planet Pip.", "More than three hundred glow-fish live in it."], reason="We think … terrible = an opinion."),
      C("Persuasion (2 marks): do the writers expect readers to agree with them? Type yes or no, then copy the words that show it.", EV, ["yes", "/of course not/i || Of course not!"], "",
        "yes – they answer their own question: “Of course not!”", sk=RD),
      C("Persuasion (2 marks): what do the writers want readers to do? Type one verb, then copy the words that show it.", EV, ["/^\\s*(sign|sign the petition|sign it)\\s*$/i || sign", "/please sign our petition/i || Please sign our petition"], "",
        "sign – “Please sign our petition”.", sk=RD)]
RB = [MC("Who are Comet Boots for?", "people who visit icy or dusty planets", ["people who play football", "robots only"], reason="Are your feet cold on icy planets? Do you slip on moon dust?"),
      F("How much do the boots weigh? Type: ___ grams.", "600", "", "They weigh only 600 grams.", sk=RD),
      F("How many colours do they come in? Type a number.", "5|five", "", "they come in five colours", sk=RD),
      MC("Why do the heels have lights?", "so your friends can find you in the dark", ["so you can read at night", "so the boots stay warm"], reason="so your friends can find you in the dark"),
      F("What do you get free this week? Type: a pair of glow ___.", "socks", "", "a free pair of glow socks", sk=RD),
      MC("Which sentence is a fact?", "They come in five colours.", ["They're the best boots in the galaxy.", "It's a fantastic price!"], reason="You can count the colours. best and fantastic are opinions."),
      C("Fact or opinion (2 marks): Mira says the boots are amazing. Type fact or opinion, then copy the word that shows it.", EV, ["opinion", "/amazing/i || amazing"], "", "opinion – “amazing”.", sk=RD),
      C("Persuasion (2 marks): why should you buy the boots quickly? Type the day the offer ends, then copy the words that show it.", EV, ["Sunday", "/(hurry|the offer ends on sunday)/i || Hurry – the offer ends on Sunday!"], "",
        "Sunday – “Hurry – the offer ends on Sunday!”", sk=RD)]

GA = [F("Use of English: If it ___ (rain), we will stay inside.", "rains", "", "If + present simple", sk=FC),
      F("Use of English: If you sign the petition, you ___ (help) the lake.", "will help|'ll help", "", "will + verb", sk=FC),
      F("Use of English: We ___ (not go) to the beach if it is stormy.", "won't go|will not go", "", "won't + verb", sk=FC),
      C("Use of English: complete the sentence.", "If Astro {0} (find) the map, he {1} (tell) us.", ["finds", "will tell|'ll tell"], "", "finds / will tell", sk=FC),
      F("Use of English: Type the whole sentence correctly: “If it will snow, we will build a snowman.”", "If it snows, we will build a snowman|If it snows we will build a snowman|If it snows, we'll build a snowman", "", "no will after if", sk=FC),
      F("Use of English: If I miss the bus, I ___ (walk) to school.", "will walk|'ll walk", "", "will walk", sk=FC),
      MC("Use of English: Which is an opinion?", "This is the best pizza in town.", ["This pizza costs $5.", "This pizza has four slices."], o="O2", reason="best = opinion"),
      F("Use of English: “The Moon goes round the Earth.” Type fact or opinion.", "fact", "", "fact", sk=FO, o="O2"),
      F("Use of English: “Football is the most exciting sport.” Type fact or opinion.", "opinion", "", "opinion", sk=FO, o="O2"),
      F("Use of English: Type the opinion word: “It's an amazing film.”", "amazing", "", "amazing", sk=FO, o="O2")]
GB = [F("Use of English: If Mira ___ (win), she will get a medal.", "wins", "", "If + present simple", sk=FC),
      F("Use of English: If we plant trees, the air ___ (be) cleaner.", "will be|'ll be", "", "will + verb", sk=FC),
      F("Use of English: You ___ (not pass) the test if you don't study.", "won't pass|will not pass", "", "won't + verb", sk=FC),
      C("Use of English: complete the sentence.", "If the rocket {0} (break), Kai {1} (fix) it.", ["breaks", "will fix|'ll fix"], "", "breaks / will fix", sk=FC),
      F("Use of English: Type the whole sentence correctly: “If you will eat breakfast, you will have more energy.”", "If you eat breakfast, you will have more energy|If you eat breakfast you will have more energy|If you eat breakfast, you'll have more energy", "", "no will after if", sk=FC),
      F("Use of English: If it is sunny tomorrow, we ___ (go) to the park.", "will go|'ll go", "", "will go", sk=FC),
      MC("Use of English: Which is a fact?", "Water boils at 100 °C.", ["Water is the best drink.", "Cold water is lovely."], o="O2", reason="It can be checked."),
      F("Use of English: “Cats are better pets than dogs.” Type fact or opinion.", "opinion", "", "opinion", sk=FO, o="O2"),
      F("Use of English: “Hanoi is the capital of Vietnam.” Type fact or opinion.", "fact", "", "fact", sk=FO, o="O2"),
      F("Use of English: Type the opinion word: “What a delicious cake!”", "delicious", "", "delicious", sk=FO, o="O2")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE first conditional sentence to persuade people to save water or energy.",
            [("If + present simple", "\\bif\\s+(we|you|people|everyone|they|i)\\s+(don['’]t\\s+|do not\\s+)?\\w+"), ("will / won't + verb in the result", "\\b(will|won['’]t|'ll)\\s+\\w+")],
            "If we turn off the lights, we will save energy.", words=8, sent=(1, 1), hint=HF)
    q28 = W("Q28 (2 marks). Write two sentences for an advert for a new bike: one fact and one opinion.",
            [("a fact (a number, a colour, a price, what it is made of)", "\\d|weighs|made of|made from|costs|colours|gears|kg|wheels"), ("an opinion (best, amazing, fantastic, I think …)", "best|amazing|fantastic|coolest|great|brilliant|i think|wonderful|perfect")],
            "The Rocket Bike weighs only 8 kg. It is the coolest bike in town!", words=10, sent=(2, 2), o="O2", hint=HF)
    q29 = W("Q29 (6 marks). Write a leaflet (70–90 words) to save a place you love (a park, a beach, a library …). Give it a title. Say why it matters, what will happen if it closes, and what readers should do.",
            [("Content: names the place and the problem", "save|close|build|destroy|lose|danger|problem"), ("Content: gives at least two reasons (who uses it, animals, fun …)", "because|children|animals|birds|families|people|fun|play|home"),
             ("Organisation: a title and a call to action at the end (Please …, Sign …, Join us …)", "please|sign|join|help|write|come|vote"), ("Organisation: ideas in order (first, also, finally)", "\\b(first|also|and|but|finally|so)\\b"),
             ("Language: the first conditional (If + present simple, will + verb)", "\\bif\\b[^.!?]*\\b(will|won['’]t|'ll)\\b|\\b(will|won['’]t|'ll)\\b[^.!?]*\\bif\\b"), ("Language: persuasive words (a question to the reader, best, amazing, of course …)", "\\?|best|amazing|of course|terrible|wonderful|fantastic|must")],
            "SAVE RIVER PARK!\nThe council wants to close River Park and build a shopping centre. This is a terrible idea! River Park is the only green space in our town. Hundreds of children play here every day, and ducks and swans live on the river. If the park closes, the birds will lose their homes. Where will our children play? Please sign our petition at the library before Friday. If we work together, we will save our park!",
            words=60, sent=(5, 10), hint="Plan: which place? Two reasons. What will happen if it closes? End with Please … Then check: no will after if.")
    return [q27, q28, q29]


TESTS = {4: (paper((T44, LA1), (T46, LA2), TXA, RA, GA, writing_set()), paper((T44, LB1), (T46, LB2), TXB, RB, GB, writing_set()))}
