# -*- coding: utf-8 -*-
"""Camday ESL Stage 8 · Unit 2 Design and architecture: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE8 recordings (Tracks 11–18); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

PT, SC, DC, RP, PP, QP = "Partitives", "Second conditional", "Describing design: the past passive", "Relative clauses with prepositions", "Describing a process: the present passive", "Questions beginning with prepositions"
WR, DP = "Writing a report", "Describing a picture"

# ================================================================== 2.1 partitives (Track 11 + repeat parts)
T11 = L("Track 11 · The shopping", "A man unpacks the shopping and a woman checks it against the list.", "cup:ge8/track11",
        [{"e": "🛒", "t": "Shopping"}, {"e": "🍌", "t": "Bananas"}, {"e": "🍫", "t": "Treats"}])
L21 = lis([MC("Listen to Track 11. Why does the woman like the bananas?", "they are small, just the right size", ["they are cheap", "they are very ripe"], o="O1", skill=LI, reason="I like those small bananas. They're just the right size."),
           MC("Listen again. Why did the man buy one slice of cake?", "to have it with his coffee", ["for the woman", "it was free"], o="O1", skill=LI, reason="I thought I'd have it with my coffee."),
           MC("Listen again. What is in the biscuits?", "fruit and nuts", ["chocolate", "cheese"], o="O1", skill=LI, reason="They've got fruit and nuts in them."),
           MC("Listen again. Why is the woman surprised about the chocolates?", "they already have two boxes", ["she doesn't like chocolate", "they were very expensive"], o="O1", skill=LI, reason="we've got two boxes in the cupboard already"),
           MC("Listen again. What is the last thing on the list?", "a bag of potatoes", ["a tin of tomatoes", "a can of cola"], o="O1", skill=PT, reason="last but not least, a bag of potatoes")], T11)
LR21 = REP("Track 11 again: listen to each part, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge8/track11-1", "Here we are, a bunch of bananas.", "Type the partitive word for bananas: a ___ of bananas.", "bunch", "b…", "a bunch of bananas", ("🍌", "Bananas")),
            seg("cup:ge8/track11-2", "A bar of soap and here's a jar of honey.", "Type the word: a ___ of honey.", "jar", "j…", "a jar of honey", ("🍯", "Honey")),
            seg("cup:ge8/track11-3", "We've got a tube of toothpaste, a carton of orange juice and a loaf of bread.", "Type the word: a ___ of bread.", "loaf", "l…", "a loaf of bread", ("🍞", "Bread")),
            seg("cup:ge8/track11-4", "I got a tin of tomatoes.", "Type the word: a ___ of tomatoes.", "tin|can", "t…", "a tin of tomatoes", ("🥫", "Tomatoes")),
            seg("cup:ge8/track11-5", "And last but not least, a bag of potatoes.", "Type the word: a ___ of potatoes.", "bag", "b…", "a bag of potatoes", ("🥔", "Potatoes"))], o="O1")
P21 = [F("Example: a bunch of bananas\nNow you: a ___ of soap (a shape)", "bar", "", "a bar of soap", sk=PT),
       F("a ___ of toothpaste", "tube", "", "a tube of", sk=PT), F("a ___ of bread", "loaf", "", "a loaf of", sk=PT),
       F("a ___ of orange juice (cardboard)", "carton", "", "a carton of", sk=PT), F("Can I give you a ___ of advice?", "piece|bit", "", "a piece of advice", sk=PT),
       F("two ___ of chocolate", "bars", "", "two bars of", (("bar", "Two → bars, with s."),), sk=PT),
       F("Type the word: the boxes, bottles and bags that things are sold in.", "packaging", "p…", "packaging", sk="Vocabulary"),
       # Practice
       F("a ___ of cake (a thin piece)", "slice|piece", "", "a slice of cake", sk=PT), F("a ___ of honey (glass container)", "jar", "", "a jar of honey", sk=PT),
       F("a ___ of flowers", "bunch", "", "a bunch of flowers", sk=PT),
       F("Find the mistake. Type the whole phrase correctly: “an advice”", "a piece of advice", "", "advice is uncountable", sk=PT, d="H"),
       F("Find the mistake. Type the whole phrase correctly: “three loaf of bread”", "three loaves of bread", "", "loaf → loaves", sk=PT, d="H"),
       F("Find the mistake. Type the whole phrase correctly: “a bottle of biscuits”", "a packet of biscuits", "", "a packet of biscuits", sk=PT, d="H"),
       F("Type the word: a cardboard box for milk or juice.", "carton|a carton", "c…", "carton", sk="Vocabulary"),
       F("Type the word: a group of bananas or flowers.", "bunch|a bunch", "b…", "bunch", sk="Vocabulary"),
       C("Complete the shopping list.", "a {0} of rice, two {1} of water, a {2} of jam, a {3} of crisps",
         ["bag|packet", "bottles", "jar", "packet|bag"], "partitives", "bag / bottles / jar / packet", sk=PT, d="H"),
       F("Practice: a ___ of water (a very small amount)", "drop", "", "a drop of water", sk=PT),
       # Advanced
       F("Write what you had for breakfast with two partitives.", "/\\b(a|an|two|three|some) (bowl|glass|cup|slice|piece|carton|bottle|packet|bar|loaf|plate|bunch|jar|can|tin|bit)s? of\\b[\\s\\S]*\\b(bowl|glass|cup|slice|piece|carton|bottle|packet|bar|loaf|plate|bunch|jar|can|tin|bit)s? of\\b/i",
         "I had a bowl of … and a glass of …", "I had a bowl of noodles and a glass of milk.", sk=PT, d="H", ans="I had a bowl of noodles and a glass of milk"),
       F("Give a friend a piece of advice about packaging. Start: Here's a piece of advice: …", "/^here'?s a piece of advice:?\\s+\\w+/i", "Here's a piece of advice: …", "Here's a piece of advice: take your own bag to the shop.", sk=PT, d="H",
         ans="Here's a piece of advice: take your own bag to the shop."),
       W("Write 3–4 sentences about what your family usually buys at the market or supermarket. Use at least four partitives.",
         [("uses four partitives", "(\\b(bunch|bar|tube|loaf|loaves|carton|packet|jar|bottle|can|tin|bag|box|slice|piece|kilo|bowl|cup)s? of\\b[\\s\\S]*){4}"), ("talks about shopping", "buy|bought|market|supermarket|shop")],
         "Every Sunday, my mum goes to the market. She buys a bunch of bananas, a kilo of rice and a bag of vegetables. At the supermarket, we get two cartons of milk and a packet of biscuits.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: a ___ of chocolates (a container)", "box", "", "a box of chocolates", sk=PT),
       MC("Review: which phrase is correct?", "a piece of information", ["an information", "a informations"], o="O1", skill=PT, reason="information is uncountable."),
       ]
BANK_21 = {"r": L21[:2] + P21[0:5], "p": L21[2:] + [LR21] + P21[5:15], "a": P21[15:18], "m": P21[18:]}

# ================================================================== 2.2 second conditional (Track 12)
T12 = L("Track 12 · Shapes all around us", "A radio presenter talks to an author about her new book on shapes.", "cup:ge8/track12",
        [{"e": "📚", "t": "The book"}, {"e": "🌍", "t": "A sphere"}, {"e": "🍦", "t": "A cone"}])
L22 = lis([MC("Listen to Track 12. What is the author's book about?", "the shapes all around us", ["how to draw", "famous buildings"], o="O2", skill=LI, reason="we don't think about how many of these shapes are around us all the time"),
           MC("Listen again. What does the presenter think of first for a sphere?", "the Earth", ["a ball", "an orange"], o="O2", skill=LI, reason="the planet we live on, the Earth"),
           MC("Listen again. Why is a ball a sphere?", "it's the best shape for throwing and catching", ["it's cheap", "it's pretty"], o="O2", skill=LI, reason="it's the best shape for throwing and catching"),
           MC("Listen again. Which object has a conical shape?", "an ice-cream cone", ["a tin of tomatoes", "a football"], o="O2", skill=SC, reason="an ice-cream cone. Why is it conical?"),
           MC("Listen again. What happens when the ice cream melts?", "it collects at the bottom of the cone", ["it falls on the floor", "it turns into water"], o="O2", skill=LI, reason="it is collected in the bottom of the cone")], T12)
P22 = [F("Example: If eggs were spheres, they would roll away.\nNow you: If balls ___ square, they would be hard to catch. (be)", "were|was", "", "if + past", sk=SC),
       F("If balls were square, they ___ be hard to catch.", "would", "", "would + verb", (("will", "For imaginary situations, use would."),), sk=SC),
       F("If I ___ a spaceship, I'd go to the Moon. (have)", "had", "", "if + past", sk=SC),
       F("If cans were cubes, they ___ roll. (would not, short form)", "wouldn't", "", "wouldn't", sk=SC),
       F("What ___ you build if you were an architect?", "would", "", "What would you …?", sk=SC),
       F("If I ___ you, I'd use a cylinder. (be)", "were|was", "", "If I were you", sk=SC),
       F("Type the word: a round 3D shape like a ball.", "sphere|a sphere", "s…", "sphere", sk="Vocabulary"),
       # Practice
       F("If a cone ___ upside down, it would fall over. (stand)", "stood", "", "stood", sk=SC),
       F("If everyone liked the same design, all cities ___ the same. (look)", "would look", "", "would look", sk=SC),
       F("If you had a free day tomorrow, what ___ you do?", "would", "", "would", sk=SC),
       F("Find the mistake. Type the whole sentence correctly: “If eggs are square, they would not roll.”", "If eggs were square, they would not roll|If eggs were square, they wouldn't roll", "", "if + past", sk=SC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “If I had wings, I will fly to school.”", "If I had wings, I would fly to school|If I had wings, I'd fly to school", "", "would", sk=SC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “If I would be an architect, I would design a school.”", "If I were an architect, I would design a school|If I was an architect, I would design a school", "", "no would after if", sk=SC, d="H"),
       F("Type the word: a 3D shape like a can.", "cylinder|a cylinder", "c…", "cylinder", sk="Vocabulary"),
       F("Type the word: not likely to fall over.", "stable", "s…", "stable", sk="Vocabulary"),
       C("Complete the sentences.", "If footballs {0} (be) cubes, they {1} (not roll). If I {2} (have) a 3D printer, I {3} (make) my own toys.",
         ["were|was", "wouldn't roll|would not roll", "had", "would make|'d make"], "second conditional", "were / wouldn't roll / had / would make", sk=SC, d="H"),
       F("Practice: If our school ___ a pool, we would swim every day. (have)", "had", "", "had", sk=SC),
       # Advanced
       F("Finish the sentence: If I were an architect, …", "/^if i (were|was) an architect,?\\s+\\S[\\s\\S]*\\b(would|'d|wouldn't)\\b/i", "If I were an architect, I'd …", "If I were an architect, I'd design a school shaped like a boat.", sk=SC, d="H",
         ans="If I were an architect, I'd design a school shaped like a boat"),
       F("Answer: What would happen if pencils were spheres?", "/\\b(would|wouldn't|'d)\\b/i", "If pencils were spheres, …", "If pencils were spheres, they would roll off the desk and you couldn't write with them.", sk=SC, d="H",
         ans="If pencils were spheres, they would roll off the desk and you couldn't write with them."),
       W("Choose an everyday object. Write 3–4 sentences about what would happen if it had a different shape.",
         [("uses if + past simple", "\\bif\\b[^,.!?]*\\b(were|was|had|\\w+ed)\\b"), ("uses would / wouldn't", "\\b(would|wouldn't|'d)\\b")],
         "Plates are flat circles. If plates were cubes, the food would fall off. If they were spheres, they would roll off the table. So a flat circle is the perfect shape!",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: If I ___ rich, I'd buy a house by the sea. (be)", "were|was", "", "were", sk=SC),
       F("Review: If it rained cola, I ___ be very happy!", "would", "", "would", sk=SC),
       MC("Review: which sentence is correct?", "If eggs were spheres, they would roll away.", ["If eggs are spheres, they would roll away.", "If eggs were spheres, they will roll away."], o="O2", skill=SC, reason="if + past, would + verb."),
       ]
BANK_22 = {"r": L22[:2] + P22[0:5], "p": L22[2:] + P22[5:16], "a": P22[16:19], "m": P22[19:]}

# ================================================================== 2.3 design classics (Track 13, light)
T13 = L("Track 13 · Four design classics", "You will hear descriptions of four famous designs.", "cup:ge8/track13",
        [{"e": "🩴", "t": "Sandals"}, {"e": "💡", "t": "A lamp"}, {"e": "📎", "t": "A clip"}, {"e": "🚗", "t": "A car"}])
L23 = lis([MC("Listen to Track 13. Where did the modern version of the first object come from?", "Japan", ["Egypt", "Italy"], o="O3", skill=LI, reason="the modern version originated in Japan"),
           MC("Listen again. When was the lamp designed?", "in 1932", ["in 1890", "in 1960"], o="O3", skill=DC, reason="This was designed in 1932."),
           MC("Listen again. What was the problem with the old pin?", "it could prick your finger and make holes", ["it was too expensive", "it was too heavy"], o="O3", skill=LI, reason="the pin could prick your finger … a pin left a hole in the paper"),
           MC("Listen again. What is the paper clip now a symbol for?", "an email attachment", ["a school", "a phone call"], o="O3", skill=LI, reason="it is now the standard symbol for an attachment to an email"),
           MC("Listen again. Why was the car's engine placed sideways?", "to save space", ["to go faster", "to look beautiful"], o="O3", skill=DC, reason="The engine was placed sideways to save space.")], T13)
P23 = [F("The hat ___ made from palm leaves.", "was|is", "", "was made", sk=DC), F("The coffee filter was ___ to make one cup. (design)", "designed", "", "designed", sk=DC),
       F("It's very ___: it's useful and easy to use.", "practical", "", "practical", sk=DC), F("Type the words: an object with a perfect design that never goes out of fashion. (two words)", "design classic|a design classic", "d… c…", "design classic", sk="Vocabulary"),
       F("Find the mistake. Type the whole sentence correctly: “The lamp was design in 1932.”", "The lamp was designed in 1932", "", "was + past participle", sk=DC, d="H"),
       F("Write one sentence about when or where an object was invented or made. Use the past passive.", "/\\b(was|were) (designed|invented|made|created|built|first sold|produced)\\b/i", "The … was invented in …", "The bicycle was invented in Europe in the 1800s.", sk=DC, d="H",
         ans="The bicycle was invented in Europe in the 1800s."),
       W("Choose an object you use every day that you think is a design classic. Write 3–4 sentences: what it is made of, when or where it was first made, and why it is a good design.",
         [("uses the past passive", "\\b(was|were) \\w+(ed|en|de|lt|ght)\\b"), ("explains the design", "simple|practical|cheap|light|useful|comfortable|easy|strong|beautiful")],
         "The rice cooker is a design classic. The first electric rice cookers were made in Japan in the 1950s. It is simple and practical: you just press one button, and the rice is cooked perfectly every time.",
         words=28, sent=(3, 6), sk="Writing", d="VH")]
BANK_23 = {"r": L23[:3] + P23[:4], "p": L23[3:] + P23[4:]}

# ================================================================== 2.4 relative clauses with prepositions (Track 14)
T14 = L("Track 14 · Buildings and their surroundings", "You will hear descriptions of a school in Thailand, a house in a forest and an apartment block in Denmark.", "cup:ge8/track14",
        [{"e": "🎋", "t": "A bamboo school"}, {"e": "🌲", "t": "A log cabin"}, {"e": "🌊", "t": "The Wave"}])
L24 = lis([MC("Listen to Track 14. What are the classrooms in Thailand made of?", "bamboo and earth", ["glass and steel", "brick"], o="O4", skill=LI, reason="classrooms made entirely of bamboo and earth"),
           F("Listen again. What is the average temperature in Chiang Mai? Type a number of degrees.", "26|twenty-six", "", "26 degrees all year round", sk=LI),
           MC("Listen again. What can you see from the living room window of the log cabin?", "a pond", ["the sea", "a mountain"], o="O4", skill=RP, reason="a large window from which you can look out over a pond"),
           MC("Listen again. What inspired the design of the Wave?", "the Sydney Opera House and the hills", ["a boat and the sea", "a bird's nest"], o="O4", skill=LI, reason="inspired by the Sydney Opera House and by the hilly landscape"),
           MC("Listen again. How does light enter every apartment in the Wave?", "through skylight windows in the roof", ["through the doors", "through the balconies"], o="O4", skill=RP, reason="skylight windows on the curved roof, through which light enters every apartment")], T14)
P24 = [F("Example: There is a window from which you can see the river.\nNow you: The students, for ___ nature is important, study outside. (people)", "whom", "", "for whom", sk=RP),
       F("The house has a skylight through ___ light enters. (things)", "which", "", "through which", sk=RP),
       F("The architect, ___ whom the building won a prize, is young.", "for", "", "for whom", sk=RP),
       F("This is the bamboo ___ which the classroom was built.", "from|of|with", "", "from which", sk=RP),
       F("The family ___ whom she lives are very kind.", "with", "", "with whom", sk=RP),
       F("It's a famous building, ___ which many photos have been taken.", "of", "", "of which", sk=RP),
       F("Type the word: a window in a roof.", "skylight|a skylight", "s…", "skylight", sk="Vocabulary"),
       # Practice
       F("The hill ___ which the castle stands is very steep.", "on", "", "on which", sk=RP),
       F("The teacher to ___ I gave my report was pleased.", "whom", "", "to whom", sk=RP),
       F("(informal) It's the room I sleep ___.", "in", "", "preposition at the end", sk=RP),
       F("Find the mistake. Type the whole sentence correctly: “There is a balcony from who you can see the sea.”", "There is a balcony from which you can see the sea", "", "things: which", sk=RP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The friend with which I travelled is from Hue.”", "The friend with whom I travelled is from Hue", "", "people: whom", sk=RP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The roof through that light enters is curved.”", "The roof through which light enters is curved", "", "preposition + which", sk=RP, d="H"),
       F("Type the word: the design of buildings.", "architecture", "a…", "architecture", sk="Vocabulary"),
       F("Type the word: the area around a place.", "surroundings", "s…", "surroundings", sk="Vocabulary"),
       C("Join the ideas.", "There is a window. You can see the lake from it. → There is a window from {0} you can see the lake. The children study outside. Nature is important for them. → The children, for {1} nature is important, study outside. The roof has holes. Light enters through them. → The roof has holes {2} which light enters. The prize was given to the architect. → The architect to {3} the prize was given.",
         ["which", "whom", "through", "whom"], "preposition + which / whom", "which / whom / through / whom", sk=RP, d="H"),
       F("Practice: The town in ___ I was born is by the sea.", "which", "", "in which", sk=RP),
       # Advanced
       F("Describe your bedroom window with 'from which'.", "/\\bfrom which\\b/i", "My bedroom has a window from which …", "My bedroom has a window from which I can see the river.", sk=RP, d="H",
         ans="My bedroom has a window from which I can see the river."),
       F("Write one sentence about a person with 'for whom' or 'with whom'.", "/\\b(for|with|to|from) whom\\b/i", "My grandmother, for whom …", "My grandmother, for whom the garden is very important, grows vegetables every day.", sk=RP, d="H",
         ans="My grandmother, for whom the garden is very important, grows vegetables every day."),
       W("Describe a building you like (real or imaginary) in 3–4 sentences. Use at least two relative clauses beginning with prepositions.",
         [("uses preposition + which", "\\b(from|through|in|on|of|for|with|under|to) which\\b"), ("uses another preposition + which / whom", "(\\b(from|through|in|on|of|for|with|under|to) (which|whom)\\b[\\s\\S]*){2}")],
         "My dream house is on a hill above the sea. It has a big glass wall through which the sunlight comes in. There is a garden from which you can see the boats, and a quiet room in which I can read.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: The house in ___ he lives is very old.", "which", "", "in which", sk=RP),
       F("Review: The friend with ___ I study is very kind.", "whom", "", "with whom", sk=RP),
       MC("Review: which sentence is correct?", "There is a balcony from which you can see the forest.", ["There is a balcony from whom you can see the forest.", "There is a balcony from that you can see the forest."], o="O4", skill=RP, reason="things: from which."),
       ]
BANK_24 = {"r": L24[:2] + P24[0:5], "p": L24[2:] + P24[5:16], "a": P24[16:19], "m": P24[19:]}

# ================================================================== 2.5 homes from rubbish (Track 15, light)
T15 = L("Track 15 · Homes from plastic bottles", "You will hear an article about an engineer who builds houses in the desert from plastic bottles.", "cup:ge8/track15",
        [{"e": "🏜️", "t": "The desert"}, {"e": "🧴", "t": "Bottles"}, {"e": "🏠", "t": "Round houses"}])
L25 = lis([MC("Listen to Track 15. What kind of house was Tateh born in?", "a sun-dried brick house", ["a bottle house", "a tent"], o="O5", skill=LI, reason="I was born in a sun-dried brick house"),
           MC("Listen again. Who did Tateh first build a house for?", "his grandmother", ["his parents", "his teacher"], o="O5", skill=LI, reason="to build a place for my grandmother to live"),
           MC("Listen again. What are the bottles filled with?", "sand and straw", ["water", "cement"], o="O5", skill=PP, reason="The bottles are filled with sand and straw."),
           MC("Listen again. Why are the walls painted white?", "to reflect the sun's rays", ["to look clean", "to stop the rain"], o="O5", skill=PP, reason="painted white to reflect the sun's rays"),
           MC("Listen again. What did people call Tateh at first?", "the crazy bottle man", ["the bottle king", "the sand doctor"], o="O5", skill=LI, reason="they called me 'the crazy bottle man'")], T15)
P25 = [F("First, the bottles ___ collected.", "are", "", "are collected", sk=PP), F("Then they are ___ with sand. (fill)", "filled", "", "filled", sk=PP),
       F("Finally, the house is ___ white. (paint)", "painted", "", "painted", sk=PP), F("Type the word: used again in a new way.", "recycled", "r…", "recycled", sk="Vocabulary"),
       F("Find the mistake. Type the whole sentence correctly: “The bottles is filled with sand.”", "The bottles are filled with sand", "", "bottles → are", sk=PP, d="H"),
       F("Describe one step in making paper with the present passive. Start: First, …", "/^first,?\\s[\\s\\S]*\\b(is|are) \\w+(ed|en|t)\\b/i", "First, the wood is …", "First, the wood is cut into small pieces.", sk=PP, d="H", ans="First, the wood is cut into small pieces."),
       W("Describe how something is made or recycled (for example, glass bottles, paper or a cake) in 4 steps. Use the present passive and sequence words.",
         [("uses the present passive", "\\b(is|are) \\w+(ed|en|t)\\b"), ("uses sequence words", "\\b(first|then|next|after that|finally)\\b")],
         "First, the glass bottles are collected and washed. Then they are broken into small pieces. Next, the pieces are melted in a very hot oven. Finally, the hot glass is made into new bottles.",
         words=28, sent=(4, 6), sk="Writing", d="VH")]
BANK_25 = {"r": L25[:3] + P25[:4], "p": L25[3:] + P25[4:]}

# ================================================================== 2.6 questions beginning with prepositions (Track 16)
T16 = L("Track 16 · The famous buildings quiz", "You will hear the answers to a quiz about famous buildings around the world.", "cup:ge8/track16",
        [{"e": "🗼", "t": "Eiffel Tower"}, {"e": "🕌", "t": "Taj Mahal"}, {"e": "🏟️", "t": "A stadium"}])
L26 = lis([MC("Listen to Track 16. From which building can you see the Eiffel Tower?", "the Louvre Museum", ["the Taj Mahal", "the Alhambra"], o="O6", skill=QP, reason="You can see it from the Louvre Museum."),
           MC("Listen again. For whom was the Taj Mahal built?", "the emperor's wife", ["a king's son", "tourists"], o="O6", skill=QP, reason="in memory of the third wife of Emperor Shah Jahan"),
           MC("Listen again. Why is Petra called the Rose City?", "because of the colour of the rock", ["because of its gardens", "because of its perfume"], o="O6", skill=LI, reason="because of the colour of the rock"),
           MC("Listen again. For which event was the Beijing National Stadium built?", "the 2008 Olympic Games", ["a football World Cup", "a music festival"], o="O6", skill=QP, reason="built for the 2008 Olympic Games"),
           MC("Listen again. From which building can you watch the sun set twice?", "the Burj Khalifa", ["the Sydney Opera House", "Machu Picchu"], o="O6", skill=QP, reason="You can see the sun set twice from the Burj Khalifa")], T16)
P26 = [F("Example: In which city is the Alhambra?\nNow you: ___ which city is the Opera House? (preposition)", "In", "", "In which city", sk=QP),
       F("For ___ was the palace built? (people)", "whom", "", "For whom", sk=QP),
       F("From ___ building can you see the river?", "which", "", "From which", sk=QP),
       F("___ which event was the stadium built? (preposition)", "For", "", "For which event", sk=QP),
       F("(informal) Which city is it ___?", "in", "", "preposition at the end", sk=QP),
       F("___ whom was the pagoda designed? (by)", "By", "", "By whom", sk=QP),
       F("Type the word: a famous building or place.", "landmark|a landmark", "l…", "landmark", sk="Vocabulary"),
       # Practice
       F("In ___ country is the ancient city of Petra?", "which", "", "In which country", sk=QP),
       F("(informal) Who was it built ___?", "for", "", "Who was it built for?", sk=QP),
       F("___ which island is there a cable car over the sea? (preposition)", "On", "", "On which island", sk=QP),
       F("Find the mistake. Type the whole question correctly: “For who was the palace built?”", "For whom was the palace built?|For whom was the palace built", "", "preposition + whom", sk=QP, d="H"),
       F("Find the mistake. Type the whole question correctly: “In what city which is the bridge?”", "In which city is the bridge?|In which city is the bridge", "", "In which city …?", sk=QP, d="H"),
       F("Find the mistake. Type the whole question correctly: “From which building you can see the sea?”", "From which building can you see the sea?|From which building can you see the sea", "", "can you", sk=QP, d="H"),
       F("Type the word: very old.", "ancient", "a…", "ancient", sk="Vocabulary"),
       F("Type the words: to remember someone who has died. (three words)", "in memory of", "i… m… o…", "in memory of", sk="Vocabulary"),
       C("Make formal quiz questions.", "Which city is the Citadel in? → {0} which city is the Citadel? Who was the temple built for? → For {1} was the temple built? Which bridge can you see the dragon from? → {2} which bridge can you see the dragon? Which bay are the islands in? → In {3} bay are the islands?",
         ["In", "whom", "From", "which"], "preposition + which / whom", "In / whom / From / which", sk=QP, d="H"),
       F("Practice: ___ whom was the letter written? (to)", "To", "", "To whom", sk=QP),
       # Advanced
       F("Write a formal quiz question about a building in Viet Nam that starts with 'In which'.", "/^in which [a-z ]+(is|are|was|were|can|did)\\b[^?]*\\?$/i", "In which city …?", "In which city is the One Pillar Pagoda?", sk=QP, d="H", ans="In which city is the One Pillar Pagoda?"),
       F("Write a formal quiz question with 'For whom'.", "/^for whom (was|were|is|are)\\b[^?]*\\?$/i", "For whom was … built?", "For whom was the Citadel in Hue built?", sk=QP, d="H", ans="For whom was the Citadel in Hue built?"),
       W("Write a 4-question quiz about famous places in your country. Start each question with a preposition (In which …? For whom …? From which …? On which …?). Add the answers.",
         [("starts questions with prepositions", "(\\b(in|for|from|on|at|by|to) (which|whom)\\b[\\s\\S]*){3}"), ("asks questions", "\\?[\\s\\S]*\\?")],
         "1 In which city is the Dragon Bridge? (Da Nang) 2 For whom was the Citadel built? (the Nguyen emperors) 3 On which mountain can you take a cable car to the 'Roof of Indochina'? (Fansipan) 4 On which island is Sao Beach? (Phu Quoc)",
         words=30, sent=(4, 8), sk="Writing", d="VH"),
       F("Review: ___ which country is Machu Picchu? (preposition)", "In", "", "In which country", sk=QP),
       F("Review: For ___ was the Taj Mahal built?", "whom", "", "whom", sk=QP),
       MC("Review: which question is correct?", "From which building can you see the Eiffel Tower?", ["From who building can you see the Eiffel Tower?", "From which building you can see the Eiffel Tower?"], o="O6", skill=QP, reason="From which + question word order."),
       ]
BANK_26 = {"r": L26[:2] + P26[0:5], "p": L26[2:] + P26[5:16], "a": P26[16:19], "m": P26[19:]}

# ================================================================== 2.7 report (light)
P27 = [F("___, the classrooms need more light. (first point)", "Firstly|First", "", "Firstly", sk=WR), F("It would be a good idea ___ plant more trees.", "to", "", "a good idea to", sk=WR),
       F("We recommend ___ a covered area. (build)", "building", "", "recommend + -ing", sk=WR), F("Type the word: the rooms and equipment a place has.", "facilities", "f…", "facilities", sk="Vocabulary"),
       MC("What should each section of a report have?", "a heading", ["a joke", "a question for the reader"], o="O7", skill=WR, reason="headings for each section"),
       MC("Which is the best suggestion for a report?", "We recommend building a covered area for rainy days.", ["Build it now!!!", "I don't know what to do."], o="O7", skill=WR, reason="a clear, polite suggestion"),
       F("Find the mistake. Type the whole sentence correctly: “If we have solar panels, we could save energy.”", "If we had solar panels, we could save energy", "", "if + past, could", sk=WR, d="H"),
       F("Write one suggestion for your school with 'It would be a good idea to'.", "/\\bit would be a good idea to \\w+/i", "It would be a good idea to …", "It would be a good idea to put more bins in the playground.", sk=WR, d="H",
         ans="It would be a good idea to put more bins in the playground.")]
BANK_27 = {"r": P27[:7], "p": P27[7:]}

# ================================================================== 2.9 non-fiction (Track 18, light)
T18 = L("Track 18 · A history of pictures", "You will hear part of a book about pictures for young people.", "cup:ge8/track18",
        [{"e": "🖌️", "t": "Brushes"}, {"e": "🐦", "t": "A bird"}, {"e": "🍐", "t": "Fruit"}])
L29 = lis([MC("Listen to Track 18. According to the artist, what makes a mark interesting?", "movement", ["colour", "size"], o="O9", skill=LI, reason="I think it's movement"),
           MC("Listen again. How did Chinese painters practise?", "by drawing the same images again and again", ["by copying photographs", "by painting with their fingers"], o="O9", skill=LI, reason="by drawing the same images over and over again"),
           MC("Listen again. What did Muqi paint in the 13th century?", "six pieces of fruit", ["a bird", "a mountain"], o="O9", skill=LI, reason="six pieces of fruit with ink on silk")], T18)
P29 = [F("The picture ___ a mouse wedding.", "shows", "", "shows", sk=DP), F("___ the centre, there is a mouse on a horse.", "In", "", "in the centre", sk=DP),
       F("In the ___, there are some trees. (behind the main things)", "background", "", "background", sk=DP), F("Type the word: a powder that gives colour.", "pigment|a pigment", "p…", "pigment", sk="Vocabulary"),
       W("Describe a picture or photo you like in 3–4 sentences. Say what it shows, where things are, what colours are used and how it makes you feel.",
         [("says where things are", "\\b(in the (centre|center|foreground|background)|on the (left|right))\\b"), ("describes colour or feeling", "red|blue|green|yellow|black|white|colour|color|bright|dark|makes me|feel|happy|calm|smile")],
         "My favourite photo shows my grandparents' rice field. In the foreground, there is a small path. In the background, you can see green mountains and a bright blue sky. It makes me feel calm and happy.",
         words=30, sent=(3, 6), sk="Writing", d="VH")]
BANK_29 = {"r": L29 + P29[:4], "p": P29[4:]}

BANK = {"2.1": BANK_21, "2.2": BANK_22, "2.3": BANK_23, "2.4": BANK_24, "2.5": BANK_25, "2.6": BANK_26, "2.7": BANK_27, "2.9": BANK_29}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 8, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "2.1": R("Blog post", "Read about packaging and notice partitives.", "Lesson 2.1 (LB pp. 36–37)", "A student looks at the packaging on the family shopping.",
             [["wrapped", "covered in paper or plastic"], ["tray", "a flat container"], ["loose", "not in a packet"], ["rubbish", "things you throw away"]],
             "As you read, list everything the family bought.",
             MC("What is the blog post about?", "how much packaging the family's shopping had", ["how to cook bananas", "a new supermarket"], o="O1", skill=RD, reason="Paragraph 1."),
             [ev(MC("Which item came in a jar?", "honey", ["milk", "bread"], o="O1", skill=PT, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes the worst packaging?", 3, 5, "Paragraph 3."),
              ev(MC("What does the family take to the market now?", "a basket", ["plastic bags", "a trolley"], o="O1", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What would happen if every family did the same?", "there would be much less rubbish", ["food would be cheaper", "markets would close"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “a ___ of bananas”. Type one word.", "bunch", "", "a bunch of", sk=PT),
              F("Paragraph 4: “My mum gave me a ___ of advice”. Type one word.", "piece", "", "a piece of advice", sk=PT)],
             W2("Read to write: give a piece of advice about reducing packaging in two sentences, with a partitive.", [("uses a partitive", "\\b\\w+ of (advice|water|bread|rice|fruit|vegetables|milk|soap)\\b|\\b(bunch|bar|packet|bottle|bag|jar|carton|loaf|piece) of\\b"), ("gives advice", "should|take|buy|use|try|don't")],
                "Here's a piece of advice: take your own bag. Buy a bunch of bananas, not bananas in a plastic box.")),
    "2.2": R("Information text", "Read about everyday shapes and notice the second conditional.", "Lesson 2.2 (LB pp. 38–39)", "Why do objects have the shapes they have?",
             [["purpose", "the reason something exists"], ["nest", "a bird's home"], ["corner", "where two edges meet"], ["wind", "moving air"]],
             "As you read, find the shape of each object.",
             MC("What is the main idea of the text?", "objects have the right shape for their job", ["eggs are the best food", "traffic cones are orange"], o="O2", skill=RD, reason="Paragraph 1."),
             [ev(MC("What would happen if eggs were spheres?", "they would roll out of the nest", ["they would be bigger", "they would not break"], o="O2", skill=SC, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about cans?", 3, 5, "Paragraph 3."),
              ev(MC("Why is a traffic cone stable?", "it has a wide base", ["it is heavy", "it is tall"], o="O2", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What question does the writer want you to ask?", "what would happen if it had a different shape", ["how much does it cost", "who made it"], o="O2", skill=SC, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “If eggs ___ perfect spheres …”. Type one word.", "were", "", "if + past", sk=SC),
              F("Paragraph 3: “they ___ be more difficult to pick up”. Type one word.", "would", "", "would", sk=SC)],
             W2("Read to write: what would happen if books were spheres? Answer in two sentences.", [("uses would", "\\b(would|wouldn't|'d)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "If books were spheres, they would roll off the shelves. You couldn't open them easily either!")),
    "2.3": R("Magazine article", "Read about three design classics and notice how they are described.", "Lesson 2.3 (LB pp. 40–41)", "Three everyday objects from Viet Nam that never go out of fashion.",
             [["frame", "the hard structure that holds something"], ["drip", "fall in small drops"], ["stall", "a small shop in the street"], ["stackable", "can be put one on top of another"]],
             "As you read, find why each object is a good design.",
             MC("What do the three objects have in common?", "they are simple and practical", ["they are expensive", "they are new"], o="O3", skill=RD, reason="Paragraph 5."),
             [ev(MC("How long has the conical hat been worn?", "for hundreds of years", ["for ten years", "since 2000"], o="O3", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about coffee?", 3, 5, "Paragraph 3."),
              ev(MC("Where are plastic stools found?", "outside street-food stalls", ["in offices", "in schools only"], o="O3", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What doesn't the phin filter need?", "electricity", ["water", "coffee"], o="O3", skill=RD, reason="Paragraph 3."), 3)],
             [F("Paragraph 2: “It is ___ from palm leaves”. Type the past participle.", "made", "", "is made", sk=DC),
              F("Paragraph 5: “Each one is simple and ___”. Type one word.", "practical", "", "practical", sk=DC)],
             W2("Read to write: name another design classic and say why it is good in two sentences.", [("names an object", "\\b(is|was)\\b"), ("explains the design", "simple|practical|cheap|light|useful|comfortable|easy|strong")],
                "The bicycle is a design classic. It is simple, cheap and very practical in a busy city.")),
    "2.4": R("Online article", "Read about a bamboo school and notice relative clauses with prepositions.", "Lesson 2.4 (LB pp. 42–43)", "A school in the hills is built from bamboo.",
             [["airy", "with lots of fresh air"], ["valley", "low land between hills"], ["dream project", "work you have always wanted to do"], ["green", "good for the environment"]],
             "As you read, find what you can see and do in each part of the school.",
             MC("What is special about the school?", "it is built almost entirely from bamboo", ["it is underground", "it has no teachers"], o="O4", skill=RD, reason="Paragraph 1."),
             [ev(MC("What can the children see from the balcony?", "the pine forest and the valley", ["the city", "the sea"], o="O4", skill=RP, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about the architect?", 3, 4, "Paragraph 3."),
              ev(MC("Why did the architect choose bamboo?", "it grows quickly and is strong", ["it is colourful", "it smells nice"], o="O4", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What is the most important award?", "a prize for green architecture", ["a sports prize", "a maths prize"], o="O4", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 1: “The children, for ___ nature is an important part …”. Type one word.", "whom", "", "for whom", sk=RP),
              F("Paragraph 2: “a curved roof, ___ which soft light enters”. Type one word.", "through", "", "through which", sk=RP)],
             W2("Read to write: describe your classroom with one relative clause beginning with a preposition.", [("uses preposition + which / whom", "\\b(from|through|in|on|of|for|with|to) (which|whom)\\b"), ("describes a room", "room|class|window|door|wall|board|desk")],
                "Our classroom has a big window through which we can see the school garden.", words=10, sent=(1, 3))),
    "2.5": R("News article", "Read about classrooms made from bottles and notice the present passive.", "Lesson 2.5 (LB pp. 44–45)", "A village builds classrooms from plastic bottles.",
             [["row", "a line of things side by side"], ["soil", "earth that plants grow in"], ["thick", "wide from one side to the other"], ["laugh at", "think something is silly"]],
             "As you read, number the steps of the building process.",
             MC("What is the article about?", "classrooms built from plastic bottles", ["a beach clean-up", "a new market"], o="O5", skill=RD, reason="Paragraph 1."),
             [ev(MC("What happens after the bottles are filled?", "they are placed next to each other in rows", ["they are painted", "they are sold"], o="O5", skill=PP, reason="Paragraph 2."), 2),
              EVQ("Which paragraph explains why the classrooms stay cool?", 3, 4, "Paragraph 3."),
              ev(MC("What is the last step?", "the building is painted white", ["the bottles are collected", "the roof is added"], o="O5", skill=PP, reason="Paragraph 2."), 2),
              ev(MC("How do people feel about the classrooms now?", "they think rubbish can be useful", ["they still laugh", "they are angry"], o="O5", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “First, the bottles ___ collected”. Type one word.", "are", "", "are collected", sk=PP),
              F("Paragraph 2: “Finally, the building is ___ white”. Type the past participle.", "painted", "", "is painted", sk=PP)],
             W2("Read to write: describe the first two steps of building the classrooms in your own words, with the present passive.", [("uses the present passive", "\\b(is|are) \\w+(ed|en)\\b"), ("uses a sequence word", "\\b(first|then|next|after that|finally)\\b")],
                "First, plastic bottles are collected from the beach. Then they are filled with sand.")),
    "2.6": R("Quiz with answers", "Read a quiz about Viet Nam's landmarks and notice questions that start with prepositions.", "Lesson 2.6 (LB pp. 46–47)", "How much do you know about Viet Nam's landmarks?",
             [["pillar", "a tall post that holds up a building"], ["lotus", "a water flower"], ["emperor", "a ruler of an empire"], ["limestone", "a white or grey rock"]],
             "Before you read the answers, try to answer each question.",
             MC("What kind of text is this?", "a quiz with answers", ["a story", "a letter"], o="O6", skill=RD, reason="Numbered questions and answers."),
             [ev(MC("When was the One Pillar Pagoda first built?", "1049", ["1802", "1945"], o="O6", skill=RD, reason="Question 1."), 1),
              EVQ("Which question is about a bridge?", 3, 5, "Question 3."),
              ev(MC("What is inside some of the islands in Ha Long Bay?", "huge caves", ["hotels", "lakes"], o="O6", skill=RD, reason="Question 4."), 4),
              ev(MC("What is special about the cable car on Phu Quoc?", "it is one of the longest sea cable cars in the world", ["it is the oldest", "it is free"], o="O6", skill=RD, reason="Question 5."), 5)],
             [F("Question 2: “___ whom was the Citadel in Hue built?” Type one word.", "For", "", "For whom", sk=QP),
              F("Question 4: “In ___ bay are there nearly 2,000 limestone islands?” Type one word.", "which", "", "In which", sk=QP)],
             W2("Read to write: write one more formal quiz question about a place in Viet Nam, and give the answer.", [("starts with a preposition + which / whom", "^\\s*\\W*(in|for|from|on|at|by|to) (which|whom)\\b"), ("asks a question", "\\?")],
                "In which city is the Golden Bridge with the giant hands? Da Nang.", words=8, sent=(1, 3))),
    "2.7": R("Report (model)", "Read a model report and see how it is organised.", "Lesson 2.7 Improve your writing (LB pp. 48–49)", "Students suggest improvements to their school.",
             [["shade", "an area out of the sun"], ["covered area", "a place with a roof but no walls"], ["corner", "a small area in a room"], ["renewable", "that will not run out, like sun power"]],
             "As you read, find one suggestion in each section.",
             MC("Who is the report for?", "the head teacher", ["parents", "a newspaper"], o="O7", skill=WR, reason="ideas for improving the school"),
             [ev(MC("What do they suggest for the dark classrooms?", "lighter colours and skylights", ["new desks", "more teachers"], o="O7", skill=WR, reason="Section 2."), 2),
              EVQ("Which section is about the library?", 4, 5, "Section 4."),
              ev(MC("Why do they want a covered area?", "for rainy days", ["for parking", "for parties"], o="O7", skill=RD, reason="Section 3."), 3),
              ev(MC("What would solar panels teach students about?", "renewable power", ["history", "music"], o="O7", skill=RD, reason="Section 5."), 5)],
             [F("Section 3: “We recommend ___ more trees”. Type the -ing form.", "planting", "", "recommend + -ing", sk=WR),
              F("Section 4: “If we ___ more space, we could add a quiet reading corner”. Type one word.", "had", "", "if + past", sk=WR)],
             W2("Read to write: write one more section of the report with a heading and a suggestion.", [("has a heading", "^[A-Z][a-z]+( [a-z]+)?:"), ("makes a suggestion", "recommend|good idea|suggest|would like|should|could")],
                "Sports: We would like a new basketball court. It would be a good idea to build it next to the playground.")),
    "2.9": R("Non-fiction (Camday)", "Read about Dong Ho paintings and notice how a picture is described.", "Lesson 2.9 Non-fiction (LB pp. 52–54)", "In one village, paintings sparkle.",
             [["bark", "the hard outer covering of a tree"], ["seashell", "the shell of a sea animal"], ["proudly", "feeling pleased about yourself"], ["message", "an important idea"]],
             "As you read, find how the paintings are made.",
             MC("What is the text about?", "how Dong Ho folk paintings are made and what they show", ["a famous painter's life", "a painting competition"], o="O9", skill=RD, reason="The whole text."),
             [ev(MC("What is the paper made from?", "the bark of a tree", ["rice", "cotton"], o="O9", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes 'The Mouse Wedding'?", 4, 5, "Paragraph 4."),
              ev(MC("Where does yellow come from?", "flowers", ["earth", "leaves"], o="O9", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("How does the writer end the text?", "with a question to the reader", ["with a list", "with a date"], o="O9", skill=DP, reason="Paragraph 5."), 5)],
             [F("Paragraph 4: “___ the centre, a mouse rides proudly on a horse.” Type one word.", "In", "", "in the centre", sk=DP),
              F("Paragraph 4: “In the ___, other mice carry gifts”. Type one word.", "foreground", "", "in the foreground", sk=DP)],
             W2("Read to write: describe what is in the centre of a picture in your home or classroom.", [("says where", "\\b(in the (centre|center|foreground|background)|on the (left|right))\\b"), ("describes what is there", "there is|there are|you can see|shows")],
                "In the centre of the picture in our classroom, there is a big red flower.", words=10, sent=(1, 3))),
}

STOPS = {
    "2.1": [K("O1", "In the opening text, what came in a jar?", "honey", "milk", "bread", "a jar of honey."),
            K("O1", "Which word means “the boxes, bottles and bags that things are sold in”?", "packaging", "container", "carton", "packaging."),
            K("O1", "Partitives help us to …", "count uncountable things", "make questions", "talk about the past", "a piece of advice."),
            K("O1", "a ___ of bananas", "bunch", "bar", "slice", "a bunch of."),
            K("O1", "a ___ of bread", "loaf", "bar", "drop", "a loaf of."),
            K("O1", "Can I give you a ___ of advice?", "piece", "bar", "slice", "a piece of advice."),
            K("O1", "Which phrase is correct?", "two bars of chocolate", "two bar of chocolates", "two chocolate of bars", "two bars of.")],
    "2.2": [K("O2", "In the opening text, what would happen if eggs were spheres?", "they would roll out of the nest", "they would float", "they would be stronger", "they would roll out of the nest."),
            K("O2", "Which word means “a 3D shape like a can”?", "cylinder", "sphere", "cone", "cylinder."),
            K("O2", "The second conditional is for …", "imaginary situations", "facts that are always true", "the past", "If I had wings …"),
            K("O2", "If eggs ___ spheres, they would roll away.", "were", "are", "would be", "if + past."),
            K("O2", "If balls were square, they ___ be hard to catch.", "would", "will", "are", "would."),
            K("O2", "If I ___ a spaceship, I'd go to the Moon.", "had", "have", "would have", "if + past."),
            K("O2", "Which sentence is correct?", "If I were you, I'd use a cylinder.", "If I am you, I'd use a cylinder.", "If I would be you, I'd use a cylinder.", "If I were you.")],
    "2.3": [K("O3", "In the opening text, what is the conical hat made from?", "palm leaves", "plastic", "metal", "palm leaves on bamboo rings."),
            K("O3", "Which word means “useful and easy to use”?", "practical", "original", "popular", "practical."),
            K("O3", "To say when something was made, we use …", "the past passive", "the future", "the present continuous", "It was designed in 1932."),
            K("O3", "The hat ___ made from palm leaves.", "is", "are", "be", "is made."),
            K("O3", "The filter was ___ to make one cup.", "designed", "design", "designing", "past participle."),
            K("O3", "These stools ___ first sold in the 1980s.", "were", "was", "are", "were + past participle."),
            K("O3", "Which word describes a design classic?", "simple", "complicated", "broken", "simple and practical.")],
    "2.4": [K("O4", "In the opening text, what is the school built from?", "bamboo", "brick", "glass", "built almost entirely from bamboo."),
            K("O4", "Which word means “a window in a roof”?", "skylight", "balcony", "surroundings", "skylight."),
            K("O4", "After a preposition, we use which for things and … for people.", "whom", "who", "that", "for whom."),
            K("O4", "There is a window from ___ you can see the river.", "which", "whom", "who", "things: which."),
            K("O4", "The students, for ___ nature is important, study outside.", "whom", "which", "who", "people: whom."),
            K("O4", "The house has a skylight ___ which light enters.", "through", "for", "at", "through which."),
            K("O4", "Which sentence is correct?", "The friend with whom I study is kind.", "The friend with which I study is kind.", "The friend with who I study is kind.", "people: whom.")],
    "2.5": [K("O5", "In the opening text, how many bottles were used?", "8,000", "800", "80", "8,000 plastic bottles."),
            K("O5", "Which word means “used again in a new way”?", "recycled", "resistant", "reflected", "recycled."),
            K("O5", "We use the present passive to describe …", "a process", "a person's feelings", "the future", "First, the bottles are collected."),
            K("O5", "First, the bottles ___ collected.", "are", "is", "be", "are."),
            K("O5", "Then they are ___ with sand.", "filled", "fill", "filling", "past participle."),
            K("O5", "White paint ___ the sun's heat.", "reflects", "reflect", "is reflect", "reflects."),
            K("O5", "Which sentence is correct?", "The walls are covered with cement.", "The walls is covered with cement.", "The walls are cover with cement.", "are + past participle.")],
    "2.6": [K("O6", "In the opening text, in which city is the One Pillar Pagoda?", "Ha Noi", "Hue", "Da Nang", "Ha Noi."),
            K("O6", "Which word means “a famous building or place”?", "landmark", "palace", "stadium", "landmark."),
            K("O6", "In formal questions, the preposition can go …", "at the start, before which or whom", "after the verb only", "nowhere", "In which city …?"),
            K("O6", "___ which city is the Opera House?", "In", "At", "For", "In which city."),
            K("O6", "For ___ was the palace built?", "whom", "which", "who", "For whom."),
            K("O6", "(informal) Which city is it ___?", "in", "at", "from", "preposition at the end."),
            K("O6", "Which question is correct?", "From which building can you see the river?", "From which building you can see the river?", "From whom building can you see the river?", "From which + can you.")],
    "2.7": [K("O7", "In the model report, what is the problem with the ground-floor classrooms?", "they are dark", "they are noisy", "they are cold", "dark."),
            K("O7", "Which word means “the rooms and equipment a place has”?", "facilities", "improvements", "headings", "facilities."),
            K("O7", "A report has …", "headings and one topic per paragraph", "no paragraphs", "only questions", "headings."),
            K("O7", "___, the classrooms need more light.", "Firstly", "At first", "First of", "Firstly."),
            K("O7", "We recommend ___ a covered area.", "building", "to build", "build", "recommend + -ing."),
            K("O7", "If we ___ solar panels, we could save energy.", "had", "have", "would have", "if + past."),
            K("O7", "Which is a polite suggestion?", "It would be a good idea to plant more trees.", "Plant trees now!", "Trees. Do it.", "It would be a good idea to …")],
    "2.9": [K("O9", "In the opening text, why does the paper sparkle?", "it is covered with seashell powder", "it is wet", "it has glitter", "a powder made from seashells."),
            K("O9", "Which word means “a powder that gives colour”?", "pigment", "woodblock", "foreground", "pigment."),
            K("O9", "To describe where things are in a picture, we say …", "in the foreground, in the background, on the left", "yesterday, tomorrow", "because, so", "in the centre."),
            K("O9", "The picture ___ a mouse wedding.", "shows", "show", "is showing of", "shows."),
            K("O9", "___ the centre, there is a mouse on a horse.", "In", "On", "At", "in the centre."),
            K("O9", "___ the left, there is a big cat.", "On", "In", "At", "on the left."),
            K("O9", "Which line describes a feeling?", "It makes me smile.", "The paper is made from bark.", "It is printed with woodblocks.", "makes me smile.")],
}

# ------------------------------------------------------------------ Unit Test
T13t = L("Track 13 · Design classics", "Descriptions of four famous designs.", "cup:ge8/track13", [{"e": "🩴", "t": "Sandals"}, {"e": "📎", "t": "A clip"}])
T15t = L("Track 15 · The bottle houses", "An article about houses built from plastic bottles in the desert.", "cup:ge8/track15", [{"e": "🏜️", "t": "Desert"}, {"e": "🧴", "t": "Bottles"}])
T16t = L("Track 16 · Famous buildings", "The answers to a quiz about famous buildings.", "cup:ge8/track16", [{"e": "🕌", "t": "Buildings"}, {"e": "⛰️", "t": "Mountains"}])
T17t = L("Track 17 · An artist introduces himself", "A famous artist talks about the pictures he makes.", "cup:ge8/track17", [{"e": "🎨", "t": "Artist"}, {"e": "📱", "t": "Tablets"}])
LA1 = [MC("Where did the first sandals of this type come from?", "ancient Egypt", ["Japan", "China"], reason="The original of these were a type of sandal worn in ancient Egypt."),
       MC("Who has used the lamp since 1932?", "students, artists, office workers and others", ["only doctors", "only children"], reason="students, artists, people who work in offices and anybody who needs a good light"),
       MC("When did the new paper clip design appear?", "in the 1890s", ["in 1932", "in the 1990s"], reason="Then in the 1890s, a new design appeared."),
       C("Complete the summary. (2 marks)", "The small car had space for four {0}. Today's version is much more {1} than the original.", ["passengers|people", "expensive"], "", "passengers / expensive", sk=LI)]
LA2 = [F("How old is Tateh? Type a number.", "27|twenty-seven", "", "Tateh, 27", sk=LI),
       MC("What did Tateh study in Algeria?", "renewable energy", ["architecture", "medicine"], reason="studied renewable energy at Tlemcen University in Algeria"),
       MC("Why is the house round?", "to stop direct light and sand building up", ["because it is cheaper", "so it can roll"], reason="the shape prevents light rays entering directly … prevents sand from accumulating"),
       C("Complete the summary. (2 marks)", "Tateh needed {0} empty bottles for the first house. The bottles are filled with sand and {1}.", ["6000|6,000|six thousand", "straw"], "", "6000 / straw", sk=LI)]
LB1 = [MC("Why is Petra famous?", "for buildings half cut out of rock", ["for its tall towers", "for its gardens"], reason="half cut out of rock and half built"),
       MC("What does the roof of the Sydney Opera House look like?", "the sails on a ship", ["a bird's nest", "a mountain"], reason="designed to look like the sails on a ship"),
       MC("How high is Machu Picchu?", "2,430 metres above sea level", ["243 metres", "24,300 metres"], reason="2430 metres above sea level"),
       C("Complete the summary. (2 marks)", "At the spring equinox, the sun makes a shadow like a {0} at El Castillo. The Alhambra Palace is in {1}, in the south of Spain.", ["snake", "Granada"], "", "snake / Granada", sk=LI)]
LB2 = [MC("What is the speaker's job?", "an artist", ["a teacher", "a photographer only"], reason="I am an artist. I make pictures."),
       MC("Which tools does he use?", "pencils, paint, cameras, computers and tablets", ["only paint", "only computers"], reason="I draw, paint, take photographs and create work using computers and tablets"),
       MC("What else does he do while he works?", "looks at other artists' work and discusses art", ["sings", "teaches children"], reason="I also look carefully at the work of other artists and discuss art"),
       C("Complete the summary. (2 marks)", "He makes {0}. He also discusses art with other {1}.", ["pictures", "people"], "", "pictures / people", sk=LI)]
TXA = """The Library in a Bus
In a small town near Can Tho, an old city bus has been turned into a library. The bus, which was going to be thrown away, now visits six villages every week.
Inside, the seats were removed and wooden shelves were added along both sides. There is a skylight in the roof through which sunlight falls onto a reading corner with cushions. About 2,000 books are kept on the shelves.
The idea came from a retired teacher, for whom reading has always been important. 'If every village had a library, children would read much more,' she says. 'But building libraries is expensive, so we brought the library to them.'
Since the bus started its journeys, more than 900 children have borrowed books. Many parents now borrow books too."""
TXB = """A Tower That Breathes
In a busy part of Ho Chi Minh City, there is a tall apartment block covered in plants. From the street, it looks like a green tower.
Every balcony has a large concrete box in which trees and bushes are grown. The plants are watered automatically by a system that collects rainwater from the roof.
The architect, for whom the environment is very important, says the plants make the building about four degrees cooler than its neighbours. 'If all buildings were like this, our cities would be cooler, quieter and healthier,' he explains.
Some people are worried about insects and the cost of looking after the plants. However, most residents love their 'forest in the sky'."""
RA = [MC("What was the bus going to be before it became a library?", "thrown away", ["sold to another city", "painted"], reason="which was going to be thrown away"),
      F("How many villages does the bus visit every week? Type a number.", "6|six", "", "visits six villages every week", sk=RD),
      MC("What was added inside the bus?", "wooden shelves", ["more seats", "a kitchen"], reason="wooden shelves were added along both sides"),
      MC("What falls through the skylight?", "sunlight", ["rain", "leaves"], reason="a skylight in the roof through which sunlight falls"),
      MC("Whose idea was the library bus?", "a retired teacher's", ["a bus driver's", "a child's"], reason="The idea came from a retired teacher"),
      F("How many books are kept on the shelves? Type a number.", "2,000|2000|two thousand", "", "About 2,000 books", sk=RD),
      C("Evidence (2 marks): is it cheap to build libraries? Type yes or no, then copy the words that show it.", EV, ["no", "/building libraries is expensive/i || building libraries is expensive"], "", "no – “building libraries is expensive”.", sk=RD),
      C("Evidence (2 marks): is the library only used by children? Type yes or no, then copy the words that show it.", EV, ["no", "/many parents now borrow books too/i || Many parents now borrow books too"], "", "no – “Many parents now borrow books too”.", sk=RD)]
RB = [MC("Where is the green tower?", "in Ho Chi Minh City", ["in Ha Noi", "in Da Lat"], reason="In a busy part of Ho Chi Minh City"),
      MC("What does the building look like from the street?", "a green tower", ["a ship", "a glass box"], reason="it looks like a green tower"),
      MC("Where are the trees grown?", "in concrete boxes on the balconies", ["on the roof only", "in the car park"], reason="Every balcony has a large concrete box in which trees and bushes are grown."),
      MC("How are the plants watered?", "automatically, with collected rainwater", ["by the residents every day", "with river water"], reason="watered automatically by a system that collects rainwater"),
      F("How much cooler is the building than its neighbours? Type a number of degrees.", "4|four", "", "about four degrees cooler", sk=RD),
      MC("What are some people worried about?", "insects and the cost", ["the colour", "the noise from the street"], reason="worried about insects and the cost of looking after the plants"),
      C("Evidence (2 marks): does the architect care about the environment? Type yes or no, then copy the words that show it.", EV, ["yes", "/for whom the environment is very important/i || for whom the environment is very important"], "", "yes – “for whom the environment is very important”.", sk=RD),
      C("Evidence (2 marks): do most residents like the building? Type yes or no, then copy the words that show it.", EV, ["yes", "/most residents love their/i || most residents love their 'forest in the sky'"], "", "yes – “most residents love their 'forest in the sky'”.", sk=RD)]
GA = [F("Use of English: a ___ of bananas", "bunch", "", "bunch", sk=PT), F("Use of English: Can I give you a ___ of advice?", "piece|bit", "", "piece", sk=PT),
      F("Use of English: If eggs ___ spheres, they would roll away. (be)", "were|was", "", "were", sk=SC), F("Use of English: If I had a spaceship, I ___ go to the Moon.", "would|'d", "", "would", sk=SC),
      F("Use of English: The filter was ___ to make one cup. (design)", "designed", "", "designed", sk=DC), F("Use of English: There is a window from ___ you can see the river.", "which", "", "which", sk=RP),
      F("Use of English: First, the bottles ___ collected.", "are", "", "are", sk=PP), F("Use of English: ___ which city is the Opera House? (preposition)", "In", "", "In", sk=QP),
      F("Use of English: We recommend ___ more trees. (plant)", "planting", "", "planting", sk=WR),
      MC("Use of English: Choose the correct sentence.", "If balls were square, they would be hard to catch.", ["If balls are square, they would be hard to catch.", "If balls were square, they will be hard to catch."], reason="if + past, would")]
GB = [F("Use of English: a ___ of bread", "loaf", "", "loaf", sk=PT), F("Use of English: two ___ of chocolate", "bars", "", "bars", sk=PT),
      F("Use of English: If I ___ you, I'd use a cylinder. (be)", "were|was", "", "were", sk=SC), F("Use of English: If cans were cubes, they ___ roll. (would not, short form)", "wouldn't", "", "wouldn't", sk=SC),
      F("Use of English: The students, for ___ nature is important, study outside.", "whom", "", "whom", sk=RP), F("Use of English: Then they are ___ with sand. (fill)", "filled", "", "filled", sk=PP),
      F("Use of English: For ___ was the palace built?", "whom", "", "whom", sk=QP), F("Use of English: It would be a good idea ___ plant more trees.", "to", "", "to", sk=WR),
      F("Use of English: ___ the centre, there is a mouse on a horse.", "In", "", "In", sk=DP),
      MC("Use of English: Choose the correct question.", "From which building can you see the Eiffel Tower?", ["From which building you can see the Eiffel Tower?", "From whom building can you see the Eiffel Tower?"], reason="From which + can you")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about what you would do if you were an architect. Use the second conditional.",
            [("uses if + past", "\\bif\\b[^,.!?]*\\b(were|was|had)\\b"), ("uses would", "\\b(would|'d)\\b")],
            "If I were an architect, I would design a school shaped like a boat.", words=8, sent=(1, 1), o="O2", hint="If I were …, I would …")
    q28 = W("Q28 (2 marks). Write TWO sentences about a building: one with a relative clause beginning with a preposition (from which / in which / for whom) and one with the present passive.",
            [("a relative clause with a preposition", "\\b(from|through|in|on|of|for|with|to) (which|whom)\\b"), ("the present passive", "\\b(is|are) \\w+(ed|en|t)\\b")],
            "Our school has a balcony from which you can see the river. It is painted yellow every summer.", words=14, sent=(2, 2), o="O4", hint="… from which … · It is …ed …")
    q29 = W("Q29 (6 marks). Write a report (80–100 words) for your head teacher with ideas for improving your school. Use headings, Firstly / Finally and at least two suggestions.",
            [("Content: describes problems at the school", "classroom|playground|library|canteen|hot|dark|small|crowded|noisy|no shade"), ("Content: makes suggestions", "(recommend|good idea|suggest|would like|should|could)[\\s\\S]*(recommend|good idea|suggest|would like|should|could)"),
             ("Organisation: uses headings", "^[A-Z][a-z]+( [a-z]+)?:"), ("Organisation: orders ideas", "\\b(firstly|secondly|finally|first|next)\\b"),
             ("Language: uses if + past + would / could", "\\bif\\b[^.]*\\b(had|were|was)\\b[^.]*\\b(would|could)\\b"), ("Language: uses recommend + -ing or a good idea to", "recommend \\w+ing|a good idea to")],
            "Introduction: This report gives our ideas for improving our school.\nBuildings: Firstly, the classrooms get very hot. It would be a good idea to install fans.\nOutdoor areas: The playground has no shade. We recommend planting more trees and building a covered area.\nFacilities: If we had a bigger library, students could read there at lunchtime.\nConclusion: Finally, we suggest starting a school garden so that we can grow vegetables.",
            words=70, sent=(5, 12), o="O7", hint="Heading: … · Firstly, … · We recommend …ing · If we had …, we could …")
    return [q27, q28, q29]


TESTS = {2: (paper((T13t, LA1), (T15t, LA2), TXA, RA, GA, writing_set()), paper((T16t, LB1), (T17t, LB2), TXB, RB, GB, writing_set()))}
