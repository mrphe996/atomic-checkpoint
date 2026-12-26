# -*- coding: utf-8 -*-
"""Camday ESL Stage 8 · Unit 6 Natural wonders: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE8 recordings (Tracks 39–46); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

CS, SE, PR, AV, HW, MV = "Comparatives and superlatives of adjectives", "Explaining a process in science", "Pronouns", "Comparatives and superlatives of adverbs", "Describing how something works", "Multi-word verbs"
EA, PV = "Writing an enthusiastic account", "Precise verbs in narrative"

# ================================================================== 6.1 comparatives and superlatives (Track 39)
T39 = L("Track 39 · The Natural Wonders quiz", "A team of students answers a geography quiz on the radio.", "cup:ge8/track39",
        [{"e": "🏔️", "t": "Mountains"}, {"e": "🌊", "t": "Oceans"}, {"e": "🌋", "t": "Volcanoes"}])
L61 = lis([MC("Listen to Track 39. Which is the highest mountain on Earth?", "Mount Everest", ["K2", "Annapurna"], o="O1", skill=CS, reason="I'm certain it's Mount Everest. … That's correct."),
           MC("Listen again. What does the presenter say about the Nile?", "it's much longer than the Rio Grande", ["it's shorter than the Yangtze", "it's the widest river"], o="O1", skill=CS, reason="The Nile is longer than the Yangtze and it's much longer than the Rio Grande."),
           MC("Listen again. Where is the Mariana Trench?", "in the western Pacific Ocean", ["in the Atlantic Ocean", "in the Indian Ocean"], o="O1", skill=LI, reason="it's in the western Pacific Ocean"),
           MC("Listen again. Which is the most active volcano?", "Kilauea", ["Mount Etna", "Popocatépetl"], o="O1", skill=CS, reason="Kilauea in Hawaii is actually more active"),
           MC("Listen again. How many answers did the team get right?", "four out of six", ["six out of six", "two out of six"], o="O1", skill=LI, reason="So that's four correct answers out of six.")], T39)
P61 = [F("Example: Fansipan is the highest mountain in Viet Nam.\nNow you: The Mekong is much ___ than the Red River. (long)", "longer", "", "longer than", sk=CS),
       F("Son Doong is the ___ cave in the world. (large)", "largest", "", "the largest", sk=CS), F("Ha Noi isn't as hot ___ Ho Chi Minh City.", "as", "", "as … as", sk=CS),
       F("The weather today is ___ than yesterday. (bad)", "worse", "", "worse", sk=CS), F("This is the ___ beach I've ever seen. (good)", "best", "", "the best", sk=CS),
       F("Chile is far ___ than Norway. (narrow)", "narrower", "", "narrower", sk=CS),
       F("Type the word: the pointed top of a mountain.", "peak|a peak", "p…", "peak", sk="Vocabulary"),
       # Practice
       F("The Amazon is the most ___ rainforest. (extensive)", "extensive", "", "the most extensive", sk=CS), F("Da Lat is ___ than Ha Noi in summer. (cool)", "cooler", "", "cooler", sk=CS),
       F("The Pacific is the ___ ocean. (big)", "biggest", "", "the biggest", sk=CS),
       F("Find the mistake. Type the whole sentence correctly: “Fansipan is the most high mountain in Viet Nam.”", "Fansipan is the highest mountain in Viet Nam", "", "the highest", sk=CS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The Mekong is more long than the Red River.”", "The Mekong is longer than the Red River", "", "longer", sk=CS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “It's the longest river of the world.”", "It's the longest river in the world|It is the longest river in the world", "", "in the world", sk=CS, d="H"),
       F("Type the word: not wide.", "narrow", "n…", "narrow", sk="Vocabulary"),
       F("Type the word: covering a large area.", "extensive", "e…", "extensive", sk="Vocabulary"),
       C("Complete the facts.", "Fansipan is the {0} (high) mountain in Viet Nam. The Mekong is much {1} (long) than the Red River. Da Lat isn't as {2} (hot) as Ha Noi. Son Doong is the {3} (large) cave in the world.",
         ["highest", "longer", "hot", "largest"], "comparatives and superlatives", "highest / longer / hot / largest", sk=CS, d="H"),
       F("Practice: Ha Long Bay is one of the most ___ places in Asia. (beautiful)", "beautiful", "", "the most beautiful", sk=CS),
       # Advanced
       F("Write one quiz question with a superlative. Start: Which is the …", "/^which is the (\\w+est|most \\w+|best|worst) \\w+/i", "Which is the biggest …?", "Which is the biggest lake in Viet Nam?", sk=CS, d="H",
         ans="Which is the biggest lake in Viet Nam?"),
       F("Compare two places in your country with 'much' or 'far' + comparative.", "/\\b(much|far) (\\w+er|more \\w+)\\b[\\s\\S]*\\bthan\\b/i", "… is much … than …", "Ho Chi Minh City is much bigger than Can Tho.", sk=CS, d="H",
         ans="Ho Chi Minh City is much bigger than Can Tho."),
       W("Write three quiz facts about the geography of your country. Use a superlative, a comparative with much or far, and (not) as … as.",
         [("uses a superlative", "\\bthe (\\w+est|most \\w+|best|worst)\\b"), ("uses much/far + comparative", "\\b(much|far) (\\w+er|more \\w+)\\b"), ("uses as … as", "\\bas \\w+ as\\b")],
         "Fansipan is the highest mountain in Viet Nam. The Mekong is far longer than the Red River. Hue isn't as big as Da Nang.",
         words=22, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: It's the ___ city in the country. (big)", "biggest", "", "the biggest", sk=CS),
       F("Review: My bag is ___ than yours. (heavy)", "heavier", "", "heavier", sk=CS),
       MC("Review: which sentence is correct?", "Mount Everest is the highest mountain in the world.", ["Mount Everest is the most high mountain in the world.", "Mount Everest is the higher mountain of the world."], o="O1", skill=CS, reason="the highest … in the world."),
       ]
BANK_61 = {"r": L61[:2] + P61[0:5], "p": L61[2:] + P61[5:16], "a": P61[16:19], "m": P61[19:]}

# ================================================================== 6.2 light at night (light, reading)
P62 = [F("Some plankton glow ___ the water moves.", "when", "", "when", sk=SE), F("Light ___ produced by a chemical reaction.", "is", "", "passive", sk=SE),
       F("The waves move the plankton, ___ makes them shine.", "which", "", "which", sk=SE), F("Type the word: light made by living things.", "bioluminescence", "b…", "bioluminescence", sk="Vocabulary"),
       MC("Why is the light easier to see on a night with no moon?", "it is completely dark", ["the plankton are bigger", "the water is warmer"], o="O2", skill=SE, reason="the light is easier to see in complete darkness"),
       MC("What is the inconsistency in the article?", "it says go when there is no moon, then go at full moon", ["it says the sand is blue and red", "it says fireflies live in the sea"], o="O2", skill=RD, reason="no moon … However … full moon"),
       F("Find the mistake. Type the whole sentence correctly: “Light are produced by plankton.”", "Light is produced by plankton", "", "light is", sk=SE, d="H"),
       F("Explain in one sentence why the sea glows. Use when or which.", "/\\b(when|which)\\b[\\s\\S]*\\b(glow|light|shine)/i", "The sea glows when …", "The sea glows when the water moves, which makes the plankton shine.", sk=SE, d="H",
         ans="The sea glows when the water moves, which makes the plankton shine.")]
BANK_62 = {"r": P62[:7], "p": P62[7:]}

# ================================================================== 6.3 pronouns (Track 41)
T41 = L("Track 41 · Look at this!", "A girl shows a boy a picture of a famous natural wonder.", "cup:ge8/track41",
        [{"e": "🍄", "t": "Rock towers"}, {"e": "🌋", "t": "Volcanic ash"}, {"e": "🏨", "t": "Cave hotels"}])
L63 = lis([MC("Listen to Track 41. What does the boy think the picture is from?", "a film", ["a book", "a museum"], o="O3", skill=LI, reason="Is it a scene from a film?"),
           MC("Listen again. What does the boy ask about the towers?", "Are these the only ones?", ["Is this one new?", "Does anybody know?"], o="O3", skill=PR, reason="How many are there? Are these the only ones?"),
           MC("Listen again. What did the volcanic ash become?", "soft rock", ["hard metal", "sand"], o="O3", skill=LI, reason="the volcanic ash became soft rock"),
           MC("Listen again. How high are the biggest towers?", "about 40 metres", ["about 14 metres", "about 400 metres"], o="O3", skill=LI, reason="the biggest ones are about 40 metres high"),
           MC("Listen again. What are some of the rock houses now?", "hotels", ["schools", "shops"], o="O3", skill=LI, reason="Some are even hotels where you can stay.")], T41)
P63 = [F("Example: Look at this! (the picture near me)\nNow you: What are ___? (the things over there)", "those", "", "those = plural, far", sk=PR),
       F("Are these the only ___?", "ones", "", "ones", sk=PR), F("There's an old ___ in the picture.", "one", "", "an old one", sk=PR),
       F("___ lives there any more. (no person)", "Nobody|No one", "", "nobody", sk=PR), F("Is there ___ we can do? (question)", "anything", "", "anything", sk=PR),
       F("Some towers are tall, but ___ are short.", "others", "", "others", sk=PR),
       F("Type the word: slowly wear away rock or soil.", "erode", "e…", "erode", sk="Vocabulary"),
       # Practice
       F("There are lots of caves, and ___ of them have names. (nearly all)", "most", "", "most of", sk=PR), F("I've seen both films, and I liked ___ of them.", "both", "", "both", sk=PR),
       F("___ called you, but I don't know who. (a person)", "Somebody|Someone", "", "somebody", sk=PR),
       F("Find the mistake. Type the whole sentence correctly: “There's a old one in the picture.”", "There's an old one in the picture|There is an old one in the picture", "", "an old one", sk=PR, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Are these the only one?”", "Are these the only ones?|Are these the only ones", "", "ones", sk=PR, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Nobody don't live there.”", "Nobody lives there|No one lives there", "", "nobody + positive verb", sk=PR, d="H"),
       F("Type the word: a natural shape made of rock. (two words)", "rock formation|a rock formation", "r… f…", "rock formation", sk="Vocabulary"),
       F("Type the word: below the ground.", "underground", "u…", "underground", sk="Vocabulary"),
       C("Complete the conversation.", "A: Look at {0}! (the photo in my hand) B: What are {1}? (the shapes far away) A: Rock towers. There are hundreds. B: Does {2} live in them? A: Yes, and there's a very old {3} in the picture.",
         ["this", "those", "anybody|anyone", "one"], "pronouns", "this / those / anybody / one", sk=PR, d="H"),
       F("Practice: I haven't got ___ to do this weekend. (no thing, with haven't)", "anything", "", "not … anything", sk=PR),
       # Advanced
       F("Ask a question about a photo with 'those' or 'these'.", "/\\b(what|who|where|how)\\b[\\s\\S]*\\b(those|these)\\b[\\s\\S]*\\?|^(are|is) (those|these)\\b/i", "What are those …?", "What are those tall grey shapes?", sk=PR, d="H",
         ans="What are those tall grey shapes?"),
       F("Write one sentence with 'one' or 'ones' and an adjective.", "/\\b(a|an|the) \\w+ (one|ones)\\b|\\bthe \\w+ ones\\b/i", "There's a big one …", "I like the big one on the left.", sk=PR, d="H",
         ans="I like the big one on the left."),
       W("Write a short conversation (4–6 lines) about a photo of a natural wonder. Use this/that/these/those, one/ones and an indefinite pronoun (somebody, anything, nobody …).",
         [("uses demonstratives", "\\b(this|that|these|those)\\b"), ("uses one or ones", "\\bones?\\b"), ("uses an indefinite pronoun", "\\b(somebody|someone|something|anybody|anyone|anything|nobody|no one|nothing|everybody|everyone|everything)\\b")],
         "A: Look at this! B: What are those? A: They're limestone islands in Ha Long Bay. B: Does anybody live there? A: Yes, there's a floating village. Look at the small one on the left.",
         words=25, sent=(4, 10), sk="Writing", d="VH"),
       F("Review: Look at ___! (the photo in my hand)", "this", "", "this", sk=PR),
       F("Review: These shoes are nice, but I prefer the red ___.", "ones", "", "ones", sk=PR),
       MC("Review: which sentence is correct?", "There's an old one in the picture.", ["There's a old one in the picture.", "There's old one in the picture."], o="O3", skill=PR, reason="an + adjective + one."),
       ]
BANK_63 = {"r": L63[:2] + P63[0:5], "p": L63[2:] + P63[5:16], "a": P63[16:19], "m": P63[19:]}

# ================================================================== 6.4 adverbs (Track 42)
T42 = L("Track 42 · The animal quiz", "In the second round of the quiz, the team answers questions about animals.", "cup:ge8/track42",
        [{"e": "🐆", "t": "Cheetah"}, {"e": "🐢", "t": "Tortoise"}, {"e": "🐨", "t": "Koala"}])
L64 = lis([MC("Listen to Track 42. Which animal runs the fastest?", "the cheetah", ["the leopard", "the antelope"], o="O4", skill=AV, reason="We think a cheetah runs the fastest. … Correct."),
           MC("Listen again. How long can a giant tortoise live?", "up to 150 years", ["up to 50 years", "up to 500 years"], o="O4", skill=AV, reason="It can live up to a hundred and fifty years."),
           MC("Listen again. How many times a minute does a hummingbird's heart beat?", "more than a thousand", ["about a hundred", "about ten thousand"], o="O4", skill=LI, reason="It beats more than a thousand times a minute."),
           MC("Listen again. Which animal remembers faces and places best?", "the elephant", ["the shark", "the swan"], o="O4", skill=AV, reason="An elephant remembers places and faces best."),
           MC("Listen again. How long does a koala sleep a day, on average?", "22 hours", ["12 hours", "8 hours"], o="O4", skill=LI, reason="A koala sleeps on average 22 hours a day.")], T42)
P64 = [F("Example: A cheetah runs the fastest of all.\nNow you: A tortoise lives ___ than an elephant. (long)", "longer", "", "longer than", sk=AV),
       F("An elephant remembers faces ___. (well, superlative)", "best|the best", "", "well → best", sk=AV), F("A hummingbird's heart beats the most ___. (quick)", "quickly", "", "the most quickly", sk=AV),
       F("A cheetah can run far ___ than a leopard. (fast)", "faster", "", "far faster", sk=AV), F("Swallows fly ___ than many other birds. (far)", "further|farther", "", "further", sk=AV),
       F("A koala sleeps the ___ each day. (long)", "longest", "", "the longest", sk=AV),
       F("Type the word: travel to another place every year (birds and animals).", "migrate", "m…", "migrate", sk="Vocabulary"),
       # Practice
       F("A tortoise moves ___ slowly than a rabbit.", "more", "", "more slowly", sk=AV), F("My sister sings ___ than me. (well)", "better", "", "better", sk=AV),
       F("Who arrived the ___? (early)", "earliest", "", "the earliest", sk=AV),
       F("Find the mistake. Type the whole sentence correctly: “A cheetah runs more fast than a lion.”", "A cheetah runs faster than a lion", "", "faster", sk=AV, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She speaks English gooder than me.”", "She speaks English better than me|She speaks English better than I do", "", "better", sk=AV, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “A tortoise walks slowlier than a dog.”", "A tortoise walks more slowly than a dog", "", "more slowly", sk=AV, d="H"),
       F("Type the word: a fast wild cat with black spots.", "cheetah|a cheetah", "c…", "cheetah", sk="Vocabulary"),
       F("Type the word: know someone because you have seen or heard them before.", "recognise|recognize", "r…", "recognise", sk="Vocabulary"),
       C("Complete the facts.", "A cheetah runs {0} (fast) than a horse. A tortoise lives the {1} (long). A hummingbird's heart beats the most {2} (quick). An elephant remembers faces {3} (well, superlative).",
         ["faster", "longest", "quickly", "best"], "adverbs", "faster / longest / quickly / best", sk=AV, d="H"),
       F("Practice: Tuna swim slightly ___ than sharks. (fast)", "faster", "", "slightly faster", sk=AV),
       # Advanced
       F("Write one sentence comparing two animals with an adverb and 'much' or 'far'.", "/\\b(much|far|a lot|slightly) (\\w+er|more \\w+ly)\\b[\\s\\S]*\\bthan\\b/i", "A … runs much faster than a …", "A horse runs much faster than a cow.", sk=AV, d="H",
         ans="A horse runs much faster than a cow."),
       F("Write one quiz question with a superlative adverb. Start: Which animal …", "/^which animal \\w+ (the \\w+est|the most \\w+ly|best|the best|the furthest)\\b/i", "Which animal swims the fastest?", "Which animal swims the fastest?", sk=AV, d="H",
         ans="Which animal swims the fastest?"),
       W("Write 3–4 animal facts. Use a comparative adverb with far/much/slightly and a superlative adverb.",
         [("uses a comparative adverb", "\\b(\\w+er|more \\w+ly|better|worse|further|farther)\\b[\\s\\S]*\\bthan\\b"), ("uses far/much/slightly", "\\b(far|much|slightly|a lot|quite a lot)\\b"), ("uses a superlative adverb", "\\bthe (\\w+est|most \\w+ly|best|furthest)\\b")],
         "A cheetah runs far faster than a horse. A tortoise lives much longer than a dog. A koala sleeps the longest of all animals.",
         words=22, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: An eagle flies ___ than a chicken. (high)", "higher", "", "higher", sk=AV),
       F("Review: She works the ___ in our class. (hard)", "hardest", "", "the hardest", sk=AV),
       MC("Review: which sentence is correct?", "A tortoise moves more slowly than a cat.", ["A tortoise moves slowlier than a cat.", "A tortoise moves more slow than a cat."], o="O4", skill=AV, reason="more slowly."),
       ]
BANK_64 = {"r": L64[:2] + P64[0:5], "p": L64[2:] + P64[5:16], "a": P64[16:19], "m": P64[19:]}

# ================================================================== 6.5 your brain (light, reading)
P65 = [F("Your eyes ___ a signal to your brain.", "send", "", "present simple", sk=HW), F("___, your brain tells your muscles to move.", "Then|Next", "", "sequence", sk=HW),
       F("Your brain ___ every breath.", "controls", "", "it controls", sk=HW), F("Type the word: a nerve cell that carries messages.", "neuron|a neuron", "n…", "neuron", sk="Vocabulary"),
       MC("What happens in your brain when you learn something new?", "it forms new connections", ["it stops working", "it gets heavier"], o="O5", skill=RD, reason="your brain forms new connections"),
       MC("Why should you take a short walk before difficult homework?", "exercise makes your brain more ready to learn", ["you will forget the homework", "your eyes need rest"], o="O5", skill=RD, reason="After a run … your brain is more ready to learn."),
       F("Find the mistake. Type the whole sentence correctly: “The brain control every breath.”", "The brain controls every breath", "", "it controls", sk=HW, d="H"),
       F("Describe in one sentence what your brain does when you catch a ball.", "/\\b(eyes?|brain|muscles?)\\b[\\s\\S]*\\b(send|sends|tell|tells|move|moves|work|works|control|controls)\\b/i", "My eyes send … then my brain …", "My eyes send a signal to my brain, and then my brain tells my muscles to move.", sk=HW, d="H",
         ans="My eyes send a signal to my brain, and then my brain tells my muscles to move.")]
BANK_65 = {"r": P65[:7], "p": P65[7:]}

# ================================================================== 6.6 multi-word verbs (Track 43)
T43 = L("Track 43 · It's up to you", "A boy phones a radio programme about a problem at school.", "cup:ge8/track43",
        [{"e": "📻", "t": "Phone-in"}, {"e": "⏰", "t": "Late for school"}, {"e": "🛌", "t": "Sleep"}])
L66 = lis([MC("Listen to Track 43. What is Suresh's problem?", "he isn't getting on well at school", ["he has no friends", "he is ill"], o="O6", skill=MV, reason="I'm not getting on very well at school."),
           MC("Listen again. Why do the teachers tell Suresh off?", "for not paying attention", ["for talking too much", "for forgetting his books"], o="O6", skill=MV, reason="the teachers tell me off for not paying attention"),
           MC("Listen again. What time does Suresh go to bed?", "about midnight", ["about ten o'clock", "about nine o'clock"], o="O6", skill=LI, reason="About midnight."),
           MC("Listen again. What does Vanessa say is the problem?", "he isn't getting enough sleep", ["he eats too much", "his school is too far away"], o="O6", skill=LI, reason="The problem is that you're not getting enough sleep."),
           MC("Listen again. What should Suresh tell his parents?", "that he could do with some encouragement", ["that he wants a new phone", "that he wants to change school"], o="O6", skill=MV, reason="say that you could do with a bit of encouragement and support")], T43)
P66 = [F("Example: I'm not getting on well at school.\nNow you: The teacher told me ___ for being late.", "off", "", "tell off", sk=MV),
       F("I can't keep ___ with the other students.", "up", "", "keep up with", sk=MV), F("I could ___ with some help.", "do", "", "could do with", sk=MV),
       F("Get on ___ your work!", "with", "", "get on with", sk=MV), F("I can't just go ___ to the teacher and ask.", "up", "", "go up to", sk=MV),
       F("I get ___ trouble a lot.", "into", "", "get into trouble", sk=MV),
       F("Type the word: think carefully about one thing.", "concentrate", "c…", "concentrate", sk="Vocabulary"),
       # Practice
       F("My brain got ___ the habit of going to bed late.", "into", "", "get into the habit", sk=MV), F("You can't do ___ sleep.", "without", "", "do without", sk=MV),
       F("She wants to give ___ sugar. (stop)", "up", "", "give up", sk=MV),
       F("Find the mistake. Type the whole sentence correctly: “The teacher told off me.”", "The teacher told me off", "", "told me off", sk=MV, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I can't keep up the others.”", "I can't keep up with the others", "", "keep up with", sk=MV, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Get on your work!”", "Get on with your work!|Get on with your work", "", "get on with", sk=MV, d="H"),
       F("Type the word: worried.", "anxious", "a…", "anxious", sk="Vocabulary"),
       F("Type the words: when one thing causes other things to happen. (three words with hyphens)", "knock-on effect|a knock-on effect", "k…-o… e…", "knock-on effect", sk="Vocabulary"),
       C("Complete the advice.", "If you go to bed late, you won't keep {0} with your work. Your teachers will tell you {1}. Try to get {2} the habit of sleeping early – then you'll get {3} with your homework.",
         ["up", "off", "into", "on"], "multi-word verbs", "up / off / into / on", sk=MV, d="H"),
       F("Practice: I'm looking forward ___ the holidays.", "to", "", "look forward to", sk=MV),
       # Advanced
       F("Write one sentence about school with 'keep up with' or 'get on with'.", "/\\b(keep|keeps|kept) up with\\b|\\b(get|gets|got|getting) on with\\b/i", "I find it hard to keep up with …", "I find it hard to keep up with my classmates in science.", sk=MV, d="H",
         ans="I find it hard to keep up with my classmates in science."),
       F("Write one sentence with 'could do with'.", "/\\bcould do with\\b/i", "I could do with …", "I could do with a bit more sleep.", sk=MV, d="H",
         ans="I could do with a bit more sleep."),
       W("Write a short message to a phone-in programme (3–4 sentences) about a problem. Use at least three multi-word verbs.",
         [("uses a multi-word verb", "\\b(get on|got on|getting on|tell(s)? me off|told me off|keep up|get into|got into|do with|do without|go up to|give up|look forward to)\\b"),
          ("uses three", "(\\b(get on|got on|getting on|tell(s)? me off|told me off|keep up|get into|got into|do with|do without|go up to|give up|look forward to)\\b[\\s\\S]*){3}")],
         "Hello, I'm Lan. I'm not getting on well in science because I can't keep up with the others. My teacher sometimes tells me off for daydreaming. I could do with some advice!",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I can't do ___ my phone.", "without", "", "do without", sk=MV),
       F("Review: Stop talking and get on ___ your work.", "with", "", "get on with", sk=MV),
       MC("Review: which sentence is correct?", "My teacher told me off.", ["My teacher told off me.", "My teacher told me of."], o="O6", skill=MV, reason="tell + pronoun + off."),
       ]
BANK_66 = {"r": L66[:2] + P66[0:5], "p": L66[2:] + P66[5:16], "a": P66[16:19], "m": P66[19:]}

# ================================================================== 6.7 heritage account (light)
P67 = [F("It's one of the most breathtaking places I have ___ seen.", "ever", "", "I have ever seen", sk=EA), F("You can get there ___ bus from Ha Noi.", "by", "", "by bus", sk=EA),
       F("It deserves ___ be protected.", "to", "", "deserve to", sk=EA), F("Type the word: extremely beautiful.", "breathtaking", "b…", "breathtaking", sk="Vocabulary"),
       MC("What should the last paragraph of the account do?", "say why the place is special", ["say how to get there", "introduce yourself"], o="O7", skill=EA, reason="Paragraph 4: why it is special."),
       MC("Which phrase shows the most enthusiasm?", "one of the most beautiful places I have ever seen", ["quite a nice place", "a place in the north"], o="O7", skill=EA, reason="superlative + ever"),
       F("Find the mistake. Type the whole sentence correctly: “The lake is surrounded with of forests.”", "The lake is surrounded by forests", "", "surrounded by", sk=EA, d="H"),
       F("Write one enthusiastic sentence about a place you love. Use 'one of the most … I have ever seen'.", "/\\bone of the most \\w+ \\w+ i('ve| have) ever (seen|visited|been to)\\b/i", "It's one of the most … places I have ever seen.", "Trang An is one of the most beautiful places I have ever seen.", sk=EA, d="H",
         ans="Trang An is one of the most beautiful places I have ever seen.")]
BANK_67 = {"r": P67[:7], "p": P67[7:]}

# ================================================================== 6.9 fiction (Track 46, light)
T46 = L("Track 46 · A girl and the dolphins", "You will hear the end of a story from a famous New Zealand novel about a girl who dives into the sea.", "cup:ge8/track46",
        [{"e": "🐬", "t": "Dolphins"}, {"e": "🦞", "t": "Crayfish"}, {"e": "🪨", "t": "Stone"}])
L69 = lis([MC("Listen to Track 46. What did Kahu do before she returned to the reef?", "she kissed the dolphins goodbye", ["she swam to the boat", "she called for help"], o="O9", skill=PV, reason="She kissed the dolphins goodbye"),
           MC("Listen again. What did Kahu pick up for Paka's tea?", "a crayfish", ["a fish", "a shell"], o="O9", skill=LI, reason="She picked up a crayfish … 'This is for Paka's tea'"),
           MC("Listen again. What did Kahu place in Nani Flowers' hands?", "the stone", ["the crayfish", "a diving mask"], o="O9", skill=LI, reason="She placed the stone in Nani Flowers' hands.")], T46)
P69 = [F("'Help!' she ___. (shouted loudly)", "yelled|shouted", "", "yell", sk=PV), F("The dolphin ___ slowly towards the sand. (moved slowly on water)", "drifted", "", "drift", sk=PV),
       F("She ___ the bucket and ran. (took quickly)", "grabbed", "", "grab", sk=PV), F("Type the word: stuck on the beach and unable to return to the sea.", "stranded", "s…", "stranded", sk="Vocabulary"),
       W("Write the next scene of the dolphin story (5–7 sentences). Use at least four precise verbs (for example gasp, splash, drift, grab, yell, whisper, dash) and some direct speech.",
         [("uses precise verbs", "(\\b(gasp|gasped|splash|splashed|drift|drifted|grab|grabbed|yell|yelled|whisper|whispered|dash|dashed|sob|sobbed|crawl|crawled|leap|leapt)\\b[\\s\\S]*){4}"), ("uses direct speech", "['\"“‘]")],
         "The next morning, Linh dashed back to the beach. Suddenly she gasped. A dolphin was swimming close to the shore. 'Is that you?' she whispered. The dolphin leapt out of the water and splashed her. Linh laughed and yelled to the fishermen, 'It came back!'",
         words=40, sent=(5, 9), sk="Writing", d="VH")]
BANK_69 = {"r": L69 + P69[:4], "p": P69[4:]}

BANK = {"6.1": BANK_61, "6.2": BANK_62, "6.3": BANK_63, "6.4": BANK_64, "6.5": BANK_65, "6.6": BANK_66, "6.7": BANK_67, "6.9": BANK_69}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 8, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "6.1": R("Quiz", "Do a geography quiz about Viet Nam and notice comparatives and superlatives.", "Lesson 6.1 (LB pp. 128–129)", "How much do you know about Viet Nam's geography?",
             [["Indochina", "the region with Viet Nam, Laos and Cambodia"], ["flow", "move along, like water"], ["storey", "a floor of a building"], ["metre", "a unit for measuring length"]],
             "As you read, answer each question before you read the answer.",
             MC("What is the text?", "a quiz about Viet Nam's geography", ["a story about a mountain", "a travel advert"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("How high is Fansipan?", "3,143 metres", ["1,343 metres", "4,313 metres"], o="O1", skill=RD, reason="Question 1."), 1),
              EVQ("Which question is about a cave?", 3, 5, "Question 3.", o="O1"),
              ev(MC("Which is longer, the Mekong or the Red River?", "the Mekong", ["the Red River", "they are the same"], o="O1", skill=CS, reason="Question 2."), 2),
              ev(MC("Which province is the narrowest part of Viet Nam?", "Quang Binh", ["Ca Mau", "Lao Cai"], o="O1", skill=RD, reason="Question 5."), 5)],
             [F("Question 1: “Which is the ___ mountain in Viet Nam?” Type one word.", "highest", "", "the highest", sk=CS),
              F("Question 2: “It is much ___ than the Red River.” Type one word.", "longer", "", "much longer", sk=CS)],
             W2("Read to write: write one more quiz question and its answer. Use a superlative.", [("uses a superlative", "\\bthe (\\w+est|most \\w+|best)\\b"), ("asks a question", "\\?")],
                "Which is the biggest island in Viet Nam? Answer: Phu Quoc.", words=8)),
    "6.2": R("Travel and science article", "Read about a glowing sea and understand a scientific explanation.", "Lesson 6.2 (LB pp. 130–131)", "Why does the sea glow at night?",
             [["sparkle", "shine with small flashes of light"], ["spark", "a tiny flash of light"], ["complete darkness", "when there is no light at all"], ["recommend", "say that something is good to do"]],
             "As you read, find what causes the light and one inconsistency.",
             MC("What is the article about?", "a beach where the sea glows at night", ["a festival with lights", "how to catch plankton"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("What does the sea look like when you move your hands?", "it glows like sparks", ["it turns red", "it gets cold"], o="O2", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph explains the science?", 3, 5, "Paragraph 3.", o="O2"),
              ev(MC("What is inconsistent in paragraph 4?", "the advice about the moon", ["the name of the island", "the colour of the light"], o="O2", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Where else can bioluminescence be found?", "in fireflies and some mushrooms", ["in all birds", "in rocks"], o="O2", skill=SE, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “a chemical reaction happens inside them, ___ makes them emit … light”. Type one word.", "which", "", "which", sk=SE),
              F("Paragraph 3: “___ the water moves, a chemical reaction happens”. Type one word.", "When", "", "when", sk=SE)],
             W2("Read to write: explain bioluminescence in two sentences for a younger student.", [("explains the cause", "\\b(when|because|which|so)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Some tiny sea animals can make their own light. When the water moves, they glow blue.")),
    "6.3": R("Conversation", "Read a conversation about a natural wonder and notice pronouns.", "Lesson 6.3 (LB pp. 132–133)", "Two friends look at a photo of the Dong Van stone forest.",
             [["plateau", "a large area of high, flat land"], ["column", "a tall, thin shape like a pillar"], ["homestay", "a family home where tourists can sleep"], ["corn", "a tall plant with yellow seeds"]],
             "As you read, find what each pronoun refers to.",
             MC("What are Mai and Bao talking about?", "a photo of rock formations", ["a film", "a school trip"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("What does Bao first think the picture is?", "a scene from a film", ["a painting", "a map"], o="O3", skill=RD, reason="Line 2."), 2),
              EVQ("Which line explains how the rocks were formed?", 3, 5, "Line 3.", o="O3"),
              ev(MC("What does 'others' refer to in line 4?", "other rock columns", ["other people", "other countries"], o="O3", skill=PR, reason="Line 4."), 4),
              ev(MC("What would Bao love to do?", "see one of the homestays", ["live there forever", "build a tower"], o="O3", skill=PR, reason="Line 5."), 5)],
             [F("Line 1: “Look at ___!” Type one word.", "this", "", "this", sk=PR),
              F("Line 4: “Are these the only ___?” Type one word.", "ones", "", "ones", sk=PR)],
             W2("Read to write: write two lines about a photo. Use this/these and one/ones.", [("uses this or these", "\\b(this|these)\\b"), ("uses one or ones", "\\bones?\\b")],
                "Look at this photo of Ha Long Bay! The big one in the middle is called Fighting Cocks Island.", words=10)),
    "6.4": R("Wildlife quiz", "Read animal records and notice comparative and superlative adverbs.", "Lesson 6.4 (LB pp. 134–135)", "Which animals hold the records?",
             [["record", "the best or most ever"], ["shell", "the hard cover of some animals"], ["Arctic", "the very cold area at the top of the Earth"], ["energy", "the power to do things"]],
             "As you read, find the animal for each record.",
             MC("What is the text about?", "animal records", ["how to keep pets", "a trip to the zoo"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("How fast can a cheetah run?", "about 110 kilometres an hour", ["about 30 kilometres an hour", "about 200 kilometres an hour"], o="O4", skill=RD, reason="Question 1."), 1),
              EVQ("Which question is about a bird that travels very far?", 3, 5, "Question 3.", o="O4"),
              ev(MC("Which animal's heart beats slightly more slowly than a hummingbird's?", "a mouse's", ["an elephant's", "a cheetah's"], o="O4", skill=AV, reason="Question 4."), 4),
              ev(MC("How long does a koala sleep?", "about twenty hours a day", ["about eight hours", "all week"], o="O4", skill=RD, reason="Question 5."), 5)],
             [F("Question 1: “Which animal runs the ___?” Type one word.", "fastest", "", "the fastest", sk=AV),
              F("Question 3: “It migrates ___ than any other bird.” Type one word.", "further", "", "further", sk=AV)],
             W2("Read to write: write two animal facts with comparative or superlative adverbs.", [("uses an adverb comparison", "\\b(\\w+er|more \\w+ly|better|further|the \\w+est|the most \\w+ly|best)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "A horse runs faster than a cow. An owl sees the best at night.")),
    "6.5": R("Science magazine article", "Read about the brain and notice how a process is described.", "Lesson 6.5 (LB pp. 136–137)", "What makes your brain so amazing?",
             [["weigh", "have a certain heaviness"], ["pathway", "a route that something travels along"], ["dan bau", "a traditional Vietnamese one-string instrument"], ["badminton", "a game played with rackets and a shuttlecock"]],
             "As you read, find three amazing facts about the brain.",
             MC("What is the article about?", "how the brain works", ["how to play football", "how to build a computer"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("What does the brain control?", "every heartbeat and every breath", ["only thinking", "only movement"], o="O5", skill=HW, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about learning?", 4, 5, "Paragraph 4.", o="O5"),
              ev(MC("How fast can messages travel?", "more than 400 kilometres an hour", ["10 kilometres an hour", "the speed of light"], o="O5", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What helps your brain learn?", "exercise", ["sweets", "TV"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Your eyes ___ a signal to your brain.” Type one word.", "send", "", "send", sk=HW),
              F("Paragraph 4: “your brain ___ new connections”. Type one word.", "forms", "", "forms", sk=HW)],
             W2("Read to write: describe in two sentences what your brain does when you hear your name.", [("uses present simple", "\\b(sends|send|tells|tell|hears|hear|turns|turn|reacts|react)\\b"), ("uses a sequence word", "\\b(first|then|next|finally|and)\\b")],
                "First, your ears send a signal to your brain. Then your brain tells you to turn your head.")),
    "6.6": R("Radio phone-in (summary)", "Read about a radio phone-in and notice multi-word verbs.", "Lesson 6.6 (LB pp. 138–139)", "Two teenagers ask an expert for advice.",
             [["expert", "a person who knows a lot about something"], ["listener", "a person who listens to the radio"], ["PE", "physical education: sport at school"], ["worst", "most bad"]],
             "As you read, find each caller's problem and the advice.",
             MC("What is the text about?", "advice for two teenagers on a radio programme", ["a sports match", "a maths test"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("Why do Khanh's teachers tell him off?", "for daydreaming", ["for talking", "for running"], o="O6", skill=MV, reason="Paragraph 2."), 2),
              EVQ("Which paragraph gives Khanh advice?", 3, 5, "Paragraph 3.", o="O6"),
              ev(MC("What can't Thu keep up with?", "the others in maths", ["her homework", "the bus"], o="O6", skill=MV, reason="Paragraph 4."), 4),
              ev(MC("What does Dr Hoa tell Thu to ask herself?", "what's the worst thing that could happen?", ["why am I here?", "who is my teacher?"], o="O6", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “my teachers tell me ___ for daydreaming”. Type one word.", "off", "", "tell off", sk=MV),
              F("Paragraph 4: “I can't keep ___ with the others”. Type one word.", "up", "", "keep up with", sk=MV)],
             W2("Read to write: give a friend two pieces of advice about sleep. Use a multi-word verb.", [("uses a multi-word verb", "\\b(get into|do without|get on with|keep up with|give up|go to bed)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "You can't do without sleep. Try to get into the habit of going to bed at ten.")),
    "6.7": R("Account (model)", "Read a model account and notice how enthusiasm is shown.", "Lesson 6.7 (LB pp. 140–141)", "A student writes about a lake she loves.",
             [["guesthouse", "a small, cheap hotel"], ["rent", "pay to use something"], ["sunrise", "when the sun comes up"], ["butterfly", "an insect with large colourful wings"]],
             "As you read, find the four parts of the account.",
             MC("What is the purpose of the account?", "to show that Ba Be Lake is special", ["to sell bikes", "to describe a city"], o="O7", skill=EA, reason="The whole text."),
             [ev(MC("How far is Ba Be from Ha Noi?", "about 230 kilometres", ["about 23 kilometres", "about 2,300 kilometres"], o="O7", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes things to do?", 3, 4, "Paragraph 3.", o="O7"),
              ev(MC("Which phrase shows Lan's enthusiasm?", "one of the most beautiful places I have ever seen", ["about 230 kilometres", "small guesthouses"], o="O7", skill=EA, reason="Paragraph 4."), 4),
              ev(MC("What does Lan say in paragraph 1?", "who she is and which place she will describe", ["how to get there", "what to eat"], o="O7", skill=EA, reason="Paragraph 1."), 1)],
             [F("Paragraph 3: “Don't ___ the sunrise over the water”. Type one word.", "miss", "", "Don't miss", sk=EA),
              F("Paragraph 4: “It ___ to be protected for the future.” Type one word.", "deserves", "", "deserves to", sk=EA)],
             W2("Read to write: write two enthusiastic sentences about a place you love.", [("uses a superlative or strong adjective", "\\b(the most \\w+|\\w+est|breathtaking|amazing|stunning|unspoilt|wonderful)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Mui Ne is one of the most amazing places I have ever visited. Don't miss the red sand dunes at sunset!")),
    "6.9": R("Short story", "Read a story about a girl who helps a dolphin and notice precise verbs.", "Lesson 6.9 (LB pp. 142–145)", "A girl finds something on the beach at dawn.",
             [["dawn", "early morning, when the sun comes up"], ["clicking", "a short, sharp sound"], ["blanket", "a large piece of cloth"], ["flick", "a quick, small movement"]],
             "As you read, find the verbs that show sound and movement.",
             MC("What is the story about?", "a girl who saves a stranded dolphin", ["a fishing trip", "a swimming race"], o="O9", skill=RD, reason="The whole story."),
             [ev(MC("What did Linh see on the sand?", "a young dolphin", ["a turtle", "a boat"], o="O9", skill=RD, reason="Paragraph 1."), 1),
              EVQ("In which paragraph do the fishermen help?", 4, 5, "Paragraph 4.", o="O9"),
              ev(MC("How did Linh keep the dolphin cool?", "she splashed water over it", ["she covered it with sand", "she fanned it"], o="O9", skill=PV, reason="Paragraph 3."), 3),
              ev(MC("What did Linh think one dolphin did?", "looked back at the beach", ["swam onto the sand", "followed a boat"], o="O9", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “She ___. It was a young dolphin”. Type one word.", "gasped", "", "gasp", sk=PV),
              F("Paragraph 3: “Linh grabbed her bucket and ___ to the sea.” Type one word.", "dashed", "", "dash", sk=PV)],
             W2("Read to write: rewrite this with precise verbs: “He went to the door and said 'Wait!'”", [("replaces went", "\\b(dashed|ran|rushed|hurried|crept|walked slowly|raced)\\b"), ("replaces said", "\\b(yelled|shouted|whispered|called|cried)\\b")],
                "He dashed to the door and yelled, 'Wait!'", words=6, sent=(1, 2))),
}

STOPS = {
    "6.1": [K("O1", "In the quiz, which is the highest mountain in Viet Nam?", "Fansipan", "Ba Den", "Ngoc Linh", "Fansipan."),
            K("O1", "Which word means “covering a large area”?", "extensive", "narrow", "active", "extensive."),
            K("O1", "Long adjectives form the superlative with …", "the most", "-est", "more", "the most extensive."),
            K("O1", "Fansipan is the ___ mountain in Viet Nam.", "highest", "higher", "most high", "the highest."),
            K("O1", "The Mekong is much ___ than the Red River.", "longer", "more long", "longest", "longer."),
            K("O1", "In winter, Ha Noi isn't as hot ___ Ho Chi Minh City.", "as", "than", "like", "as … as."),
            K("O1", "Which sentence is correct?", "It's the longest river in the world.", "It's the longest river of the world.", "It's the most long river in the world.", "the longest … in the world.")],
    "6.2": [K("O2", "In the opening text, what makes the light?", "plankton", "the moon", "fish", "plankton."),
            K("O2", "Which word means “light made by living things”?", "bioluminescence", "plankton", "chemical", "bioluminescence."),
            K("O2", "Science explanations often use …", "the present simple and the passive", "the future", "questions", "Light is produced …"),
            K("O2", "Some plankton glow ___ the water moves.", "when", "so", "which", "when."),
            K("O2", "Light ___ produced by a chemical reaction.", "is", "are", "has", "is produced."),
            K("O2", "The waves move the plankton, ___ makes them shine.", "which", "who", "what", "which."),
            K("O2", "What is the inconsistency?", "no moon … then full moon", "the island's name", "the light's colour", "the moon advice.")],
    "6.3": [K("O3", "In the opening text, where is the stone forest?", "Ha Giang", "Da Nang", "Ca Mau", "Ha Giang."),
            K("O3", "Which word means “slowly wear away rock or soil”?", "erode", "carve", "erupt", "erode."),
            K("O3", "This and these are for things that are …", "near", "far", "in the past", "near."),
            K("O3", "What are ___? (far away)", "those", "this", "that", "those."),
            K("O3", "Are these the only ___?", "ones", "one", "once", "ones."),
            K("O3", "There's an old ___ in the picture.", "one", "ones", "it", "an old one."),
            K("O3", "Which sentence is correct?", "Nobody lives there now.", "Nobody don't live there now.", "Anybody lives there now.", "nobody + positive verb.")],
    "6.4": [K("O4", "In the opening text, which animal runs the fastest?", "the cheetah", "the horse", "the tortoise", "the cheetah."),
            K("O4", "Which word means “travel to another place every year”?", "migrate", "recognise", "remember", "migrate."),
            K("O4", "Long adverbs form comparatives with …", "more", "-er", "most", "more slowly."),
            K("O4", "A tortoise lives ___ than an elephant.", "longer", "more long", "longest", "longer."),
            K("O4", "An elephant remembers faces ___.", "best", "better", "most well", "well → best."),
            K("O4", "A cheetah can run far ___ than a leopard.", "faster", "fastest", "more fast", "far faster."),
            K("O4", "Which sentence is correct?", "A tortoise moves more slowly.", "A tortoise moves slowlier.", "A tortoise moves more slow.", "more slowly.")],
    "6.5": [K("O5", "In the opening text, how much does the brain weigh?", "about 1.4 kilograms", "about 14 kilograms", "about 140 grams", "about 1.4 kilograms."),
            K("O5", "Which word means “a nerve cell that carries messages”?", "neuron", "muscle", "organ", "neuron."),
            K("O5", "To describe a process, we use …", "the present simple and sequence words", "the past perfect", "only questions", "First … then …"),
            K("O5", "Your eyes ___ a signal to your brain.", "send", "sends", "sending", "send."),
            K("O5", "Your brain ___ every breath.", "controls", "control", "controlling", "controls."),
            K("O5", "When you learn, your brain ___ new connections.", "forms", "form", "forming", "forms."),
            K("O5", "What helps your brain learn?", "exercise", "sweets", "sleeping in class", "exercise.")],
    "6.6": [K("O6", "In the opening text, why was Khanh in trouble?", "he was late and daydreamed", "he was rude", "he lost his bag", "late and daydreaming."),
            K("O6", "Which word means “worried”?", "anxious", "rational", "habit", "anxious."),
            K("O6", "A multi-word verb is …", "a verb + particle", "two nouns", "an adjective + noun", "get on, tell off."),
            K("O6", "The teacher told me ___.", "off", "on", "up", "tell off."),
            K("O6", "I can't keep ___ with the others.", "up", "on", "off", "keep up with."),
            K("O6", "I could ___ with some help.", "do", "make", "get", "could do with."),
            K("O6", "Which sentence is correct?", "Get on with your work!", "Get on your work!", "Get with on your work!", "get on with.")],
    "6.7": [K("O7", "In the model account, where does Lan live?", "in Bac Kan", "in Hue", "in Ninh Binh", "Bac Kan."),
            K("O7", "Which word means “extremely beautiful”?", "breathtaking", "unspoilt", "heritage", "breathtaking."),
            K("O7", "Paragraph 2 of the account is about …", "getting there", "why it's special", "your name", "getting there."),
            K("O7", "It's one of the most beautiful places I have ___ seen.", "ever", "never", "already", "ever."),
            K("O7", "You can get there ___ bus.", "by", "on the", "with", "by bus."),
            K("O7", "It deserves ___ be protected.", "to", "for", "that", "deserve to."),
            K("O7", "Which phrase shows enthusiasm?", "Don't miss the sunrise – it's breathtaking!", "There is a lake.", "It is 230 kilometres away.", "strong adjective + imperative.")],
    "6.9": [K("O9", "In the opening story, what did Linh find?", "a stranded dolphin", "a turtle", "a boat", "a young dolphin."),
            K("O9", "Which word means “breathe in suddenly because you are surprised”?", "gasp", "yell", "drift", "gasp."),
            K("O9", "Precise verbs help readers …", "see and hear the story", "count words", "find the title", "see and hear."),
            K("O9", "'Help!' she ___. (shouted loudly)", "yelled", "whispered", "drifted", "yelled."),
            K("O9", "The dolphin ___ slowly. (moved slowly on water)", "drifted", "dashed", "grabbed", "drifted."),
            K("O9", "She ___ the bucket. (took quickly)", "grabbed", "dropped", "held", "grabbed."),
            K("O9", "Who helped Linh?", "four fishermen", "her teacher", "tourists", "four fishermen.")],
}

# ------------------------------------------------------------------ Unit Test
T40t = L("Track 40 · Writing quiz questions", "Students prepare and ask a quiz question about a lake.", "cup:ge8/track40", [{"e": "🏞️", "t": "Lake"}, {"e": "❓", "t": "Quiz"}])
T44t = L("Track 44 · A second caller", "A girl phones the radio programme because she feels anxious.", "cup:ge8/track44", [{"e": "📞", "t": "Phone-in"}, {"e": "🎾", "t": "Tennis"}])
T45t = L("Track 45 · The girl who dived", "You will hear part of a famous New Zealand novel: a girl dives into the sea.", "cup:ge8/track45", [{"e": "🌊", "t": "Sea"}, {"e": "🐬", "t": "Dolphins"}])
T43t = L("Track 43 · It's up to you", "A boy asks a radio expert for advice.", "cup:ge8/track43", [{"e": "📻", "t": "Radio"}, {"e": "🛌", "t": "Sleep"}])
LA1 = [MC("Which country is the quiz question about?", "Turkey", ["Viet Nam", "Oman"], reason="What's the biggest lake in Turkey?"),
       MC("Which lake is the biggest?", "Lake Van", ["Lake Tuz", "Lake Eber"], reason="The biggest lake in Turkey is Lake Van."),
       MC("Where is Lake Van?", "in the eastern part of the country", ["in the west", "near the capital"], reason="it's in the eastern part of the country"),
       C("Complete the summary. (2 marks)", "Lake Van is far {0} than the others, and it's in the {1} region of Turkey.", ["bigger", "highest"], "", "bigger / highest", sk=LI)]
LA2 = [MC("How does Jamila feel?", "worried and anxious", ["angry", "bored"], reason="I get worried, anxious about lots of things"),
       MC("What is Jamila's best subject?", "English", ["maths", "science"], reason="English."),
       MC("What sport would Jamila like to play?", "tennis", ["football", "swimming"], reason="like playing tennis"),
       C("Complete the summary. (2 marks)", "Vanessa says Jamila's fear is not {0}. Her sports teacher would {1} her.", ["rational", "encourage"], "", "rational / encourage", sk=LI)]
LB1 = [MC("What did Kahu do before anyone could stop her?", "she dived overboard", ["she ran home", "she started crying"], reason="she stood up and dived overboard"),
       MC("What did the narrator first think Kahu was?", "a stingray", ["a shark", "a dolphin"], reason="the stingray turned around and, smiling, waved at me"),
       MC("Why couldn't Nani Flowers swim underwater?", "her dress was filled with air", ["she didn't have a mask", "the water was too cold"], reason="her dress was so filled with air"),
       C("Complete the summary. (2 marks)", "White shapes came out of the dark. They were {0}. Kahu grabbed one around its {1}.", ["dolphins", "body"], "", "dolphins / body", sk=LI)]
LB2 = [MC("What does Suresh say about school?", "he's not getting on very well", ["he loves it", "he wants to leave"], reason="I'm not getting on very well at school."),
       MC("When did Suresh go to bed earlier?", "in Grade 7", ["last week", "when he was five"], reason="I went to bed quite a bit earlier when I was in Grade 7."),
       MC("What activity does Vanessa suggest in the early evening?", "swimming, football or a walk", ["watching TV", "playing video games"], reason="try going swimming, playing football or even going for a walk"),
       C("Complete the summary. (2 marks)", "Vanessa says Suresh needs to go to bed {0}. If he sleeps well, there will be a knock-on {1}.", ["earlier", "effect"], "", "earlier / effect", sk=LI)]
TXA = """The Cave That Breathes
Hang En, in Phong Nha-Ke Bang National Park, is one of the largest caves in the world. Its name means 'Swallow Cave', because thousands of swallows live inside it.
To get there, visitors walk for a whole day through the jungle and cross a river several times. Nobody is allowed to enter without a guide, and only a few small groups visit each week.
Inside, the cave is far bigger than a football stadium. Sunlight shines through a huge opening in the roof, and a small river flows across a sandy beach. Some visitors say it is the most breathtaking place they have ever seen.
At dawn, the swallows fly out much faster than you can follow with your eyes. Then, in the evening, they return to their nests high on the walls. 'It's as if the cave is breathing,' says one guide."""
TXB = """A Night with the Fireflies
Every summer, people in the Mekong Delta take boat trips along the narrow canals at night. They come to see something magical: thousands of fireflies glowing in the trees by the water.
Fireflies are small insects that produce light through a chemical reaction in their bodies. They flash their lights to find each other, and in some places they all flash at the same time.
The best nights are dark and warm, without rain. Guides ask visitors not to use torches or phones, because bright light confuses the fireflies.
Sadly, there are fewer fireflies than there were twenty years ago. Many of the trees along the canals have been cut down. 'We should have protected them earlier,' says one boat owner. 'Now we are planting new ones.'"""
RA = [MC("What does 'Hang En' mean?", "Swallow Cave", ["Big Cave", "River Cave"], reason="Its name means 'Swallow Cave'"),
      MC("How long is the walk to the cave?", "a whole day", ["an hour", "a week"], reason="visitors walk for a whole day through the jungle"),
      MC("Who can enter the cave?", "only visitors with a guide", ["anybody", "only scientists"], reason="Nobody is allowed to enter without a guide"),
      MC("What is inside the cave?", "a small river and a sandy beach", ["a hotel", "a village"], reason="a small river flows across a sandy beach"),
      MC("What do the swallows do at dawn?", "fly out very fast", ["sleep", "sing loudly"], reason="the swallows fly out much faster than you can follow with your eyes"),
      F("In paragraph 3, which word means 'extremely beautiful'? Type it.", "breathtaking", "", "the most breathtaking place", sk=RD),
      C("Evidence (2 marks): is the cave bigger than a football stadium? Type yes or no, then copy the words that show it.", EV, ["yes", "/far bigger than a football stadium/i || the cave is far bigger than a football stadium"], "", "yes – “far bigger than a football stadium”.", sk=RD),
      C("Evidence (2 marks): do many large groups visit every day? Type yes or no, then copy the words that show it.", EV, ["no", "/only a few small groups visit each week/i || only a few small groups visit each week"], "", "no – “only a few small groups visit each week”.", sk=RD)]
RB = [MC("Where do people see the fireflies?", "along canals in the Mekong Delta", ["in the mountains", "in Ha Noi"], reason="boat trips along the narrow canals"),
      MC("How do fireflies produce light?", "through a chemical reaction", ["by eating plankton", "from the moon"], reason="produce light through a chemical reaction in their bodies"),
      MC("Why do fireflies flash their lights?", "to find each other", ["to scare birds", "to keep warm"], reason="They flash their lights to find each other"),
      MC("What are visitors asked not to use?", "torches or phones", ["boats", "cameras without flash"], reason="not to use torches or phones"),
      MC("Why are there fewer fireflies now?", "many trees have been cut down", ["the water is too cold", "too many tourists"], reason="Many of the trees along the canals have been cut down."),
      F("In paragraph 1, which word means 'not wide'? Type it.", "narrow", "", "the narrow canals", sk=RD),
      C("Evidence (2 marks): are rainy nights the best? Type yes or no, then copy the words that show it.", EV, ["no", "/the best nights are dark and warm,? without rain/i || The best nights are dark and warm, without rain"], "", "no – “The best nights are dark and warm, without rain”.", sk=RD),
      C("Evidence (2 marks): does the boat owner regret something? Type yes or no, then copy the words that show it.", EV, ["yes", "/we should have protected them earlier/i || We should have protected them earlier"], "", "yes – “We should have protected them earlier”.", sk=RD)]
GA = [F("Use of English: Fansipan is the ___ mountain in Viet Nam. (high)", "highest", "", "highest", sk=CS), F("Use of English: Ha Noi isn't as hot ___ Ho Chi Minh City.", "as", "", "as", sk=CS),
      F("Use of English: Light ___ produced by a chemical reaction.", "is", "", "is", sk=SE), F("Use of English: Are these the only ___?", "ones", "", "ones", sk=PR),
      F("Use of English: A tortoise lives ___ than an elephant. (long)", "longer", "", "longer", sk=AV), F("Use of English: Your eyes ___ a signal to your brain.", "send", "", "send", sk=HW),
      F("Use of English: The teacher told me ___.", "off", "", "off", sk=MV), F("Use of English: It's one of the best places I have ___ seen.", "ever", "", "ever", sk=EA),
      F("Use of English: 'Help!' she ___. (shouted loudly)", "yelled|shouted", "", "yelled", sk=PV),
      MC("Use of English: Choose the correct sentence.", "A cheetah runs far faster than a leopard.", ["A cheetah runs far more fast than a leopard.", "A cheetah runs far fastest than a leopard."], reason="far + comparative")]
GB = [F("Use of English: The Mekong is much ___ than the Red River. (long)", "longer", "", "longer", sk=CS), F("Use of English: This is the ___ beach I've ever seen. (good)", "best", "", "best", sk=CS),
      F("Use of English: The plankton glow ___ the water moves.", "when", "", "when", sk=SE), F("Use of English: There's an old ___ in the picture.", "one", "", "one", sk=PR),
      F("Use of English: An elephant remembers faces ___. (well, superlative)", "best", "", "best", sk=AV), F("Use of English: I can't keep ___ with the others.", "up", "", "up", sk=MV),
      F("Use of English: You can get there ___ bus.", "by", "", "by", sk=EA), F("Use of English: She ___ the bucket. (took quickly)", "grabbed", "", "grabbed", sk=PV),
      F("Use of English: ___ lives there any more. (no person)", "Nobody|No one", "", "Nobody", sk=PR),
      MC("Use of English: Choose the correct sentence.", "Get on with your work!", ["Get on your work!", "Get with on your work!"], reason="get on with")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE quiz question about geography with a superlative, and give the answer.",
            [("uses a superlative", "\\bthe (\\w+est|most \\w+|best)\\b"), ("asks a question", "\\?")],
            "Which is the longest river in Viet Nam? The Mekong.", words=6, sent=(1, 2), o="O1", hint="Which is the …est …? …")
    q28 = W("Q28 (2 marks). Write TWO sentences about animals: one with a comparative adverb and one with a multi-word verb or pronoun (one/ones, nobody …).",
            [("comparative adverb", "\\b(\\w+er|more \\w+ly|better|further)\\b[\\s\\S]*\\bthan\\b"), ("multi-word verb or pronoun", "\\b(ones?|nobody|somebody|anything|something|look after|look for|give up|keep up|get on)\\b")],
            "A cheetah runs much faster than a horse. I'd love a cat, but I want a small one.", words=14, sent=(2, 2), o="O4", hint="… faster than … · … a small one …")
    q29 = W("Q29 (6 marks). Write an account (80–100 words) of a place in your country that should be a World Heritage Site. Introduce it, say how to get there, what to do and why it is special.",
            [("Content: names and introduces the place", "\\b(i would like to tell you about|is in|is a|lies)\\b"), ("Content: how to get there", "\\b(get there|by bus|by train|by boat|kilometres|hours)\\b"),
             ("Organisation: things to do", "\\b(you can|don't miss|visit|take a|climb|swim)\\b"), ("Organisation: why it is special", "\\b(deserves|special|protected|unspoilt|rare)\\b"),
             ("Language: superlative or 'ever'", "\\b(the most \\w+|\\w+est|ever seen|ever visited)\\b"), ("Language: strong adjectives", "\\b(breathtaking|amazing|stunning|spectacular|unforgettable|beautiful|wonderful)\\b")],
            "I would like to tell you about Trang An, in Ninh Binh. It's about 90 kilometres south of Ha Noi, and you can get there by bus in two hours.\nThe best way to see it is by boat. Guides row you along the river and through cool, dark caves. Don't miss the view from Mua Cave mountain – it's breathtaking!\nTrang An is one of the most beautiful places I have ever seen. Its mountains and rivers are unspoilt, and it deserves to be protected.",
            words=70, sent=(5, 12), o="O7", hint="I would like to tell you about … · You can get there by … · Don't miss … · It deserves to be protected …")
    return [q27, q28, q29]


TESTS = {6: (paper((T40t, LA1), (T44t, LA2), TXA, RA, GA, writing_set()), paper((T45t, LB1), (T43t, LB2), TXB, RB, GB, writing_set()))}
