# -*- coding: utf-8 -*-
"""Camday ESL Stage 8 · Unit 4 Advertising: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE8 recordings (Tracks 26–31); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

PS, PPC, TT, RP, BH, CA = "Prepositions before nouns in sales language", "Past participle clauses with a passive meaning", "The … the … with comparatives", "Reflexive pronouns", "Talking about a brand's history", "Compound adjectives"
PL, NT = "Persuasive language in adverts", "Telling a story: past continuous and past simple"

# ================================================================== 4.1 sales prepositions (Track 26 + repeat parts)
T26 = L("Track 26 · Supermarket adverts", "You will hear five adverts in a supermarket.", "cup:ge8/track26",
        [{"e": "🍞", "t": "Bakery"}, {"e": "🪥", "t": "Dental products"}, {"e": "🍰", "t": "Frozen desserts"}])
L41 = lis([MC("Listen to Track 26. What is the special offer on bread?", "three loaves for the price of two", ["one loaf free with every cake", "half price on all bread"], o="O1", skill=PS, reason="three loaves of bread for the price of two"),
           MC("Listen again. How much is off dental products?", "20%", ["10%", "50%"], o="O1", skill=PS, reason="There's 20% off all dental products."),
           MC("Listen again. How long is the offer on dental products?", "this week only", ["this month", "today only"], o="O1", skill=PS, reason="The offer is for this week only."),
           MC("Listen again. Where are the lemonade and fruit drinks?", "in aisle 6", ["near the checkout", "in the bakery"], o="O1", skill=LI, reason="They're on sale in aisle 6."),
           MC("Listen again. What is the price of the frozen desserts?", "half price", ["two for one", "10% off"], o="O1", skill=PS, reason="delicious frozen desserts on offer this week, at half price")], T26)
LR41 = REP("Track 26 again: listen to each part, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge8/track26-1", "Today we have a special offer of three loaves of bread for the price of two.", "Type the preposition: three loaves ___ the price of two.", "for", "f…", "for the price of", ("🍞", "Bread")),
            seg("cup:ge8/track26-2", "The offer is for this week only.", "Type the preposition: The offer is ___ this week only.", "for", "f…", "for this week only", ("📅", "This week")),
            seg("cup:ge8/track26-3", "They're on sale in aisle 6.", "Type the preposition: They're ___ sale in aisle 6.", "on", "o…", "on sale", ("🥤", "Drinks")),
            seg("cup:ge8/track26-4", "There's 20% off all dental products.", "Type one word: There's 20% ___ all dental products.", "off", "o…", "20% off", ("🪥", "Toothpaste")),
            seg("cup:ge8/track26-5", "Give yourself a treat! We have delicious frozen desserts on offer this week, at half price.", "Type the preposition: desserts ___ offer this week.", "on", "o…", "on offer", ("🍰", "Desserts"))], o="O1")
P41 = [F("Example: Get three loaves for the price of two.\nNow you: Frozen desserts are ___ offer this week.", "on", "", "on offer", sk=PS),
       F("Everything is ___ half price today.", "at", "", "at half price", sk=PS), F("This offer is ___ one week only.", "for", "", "for one week only", sk=PS),
       F("Soft drinks are ___ sale in aisle 6.", "on", "", "on sale", sk=PS), F("There's 20% ___ all school bags.", "off", "", "20% off", sk=PS),
       F("Buy one, get one ___!", "free", "", "buy one, get one free", sk=PS),
       F("Type the word: a short phrase that is easy to remember, used in adverts.", "slogan|a slogan", "s…", "slogan", sk="Vocabulary"),
       # Practice
       F("The new phones will be ___ sale from Monday.", "on", "", "on sale", sk=PS), F("Buy two T-shirts ___ the price of one!", "for", "", "for the price of", sk=PS),
       F("All the winter coats are ___ 30% off.", "at", "", "at 30% off", sk=PS),
       F("Find the mistake. Type the whole sentence correctly: “The biscuits are in offer this week.”", "The biscuits are on offer this week", "", "on offer", sk=PS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Everything is on half price.”", "Everything is at half price|Everything is half price", "", "at half price", sk=PS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “There's 20% of all shoes.”", "There's 20% off all shoes|There is 20% off all shoes", "", "20% off", sk=PS, d="H"),
       F("Type the word: a very large board for adverts beside a road.", "billboard|a billboard", "b…", "billboard", sk="Vocabulary"),
       F("Type the words: the people a company wants to sell to. (two words)", "target audience|the target audience", "t… a…", "target audience", sk="Vocabulary"),
       C("Complete the advert.", "Big Back-to-School Sale! Pens are {0} offer: buy three {1} the price of two. Bags are {2} half price, and there's 10% {3} all notebooks.",
         ["on", "for", "at", "off"], "sales prepositions", "on / for / at / off", sk=PS, d="H"),
       F("Practice: This price is ___ members only.", "for", "", "for members only", sk=PS),
       # Advanced
       F("Write one sentence for a shop advert with 'on offer'.", "/\\bon offer\\b/i", "… are on offer …", "Fresh mangoes are on offer this weekend.", sk=PS, d="H",
         ans="Fresh mangoes are on offer this weekend."),
       F("Write one sentence for a shop advert with 'for the price of'.", "/\\bfor the price of\\b/i", "Buy … for the price of …", "Buy three notebooks for the price of two!", sk=PS, d="H",
         ans="Buy three notebooks for the price of two!"),
       W("Write a short shop announcement (3–4 sentences) about special offers. Use at least three sales phrases with prepositions.",
         [("uses a sales phrase", "\\b(on offer|on sale|at half price|for the price of|for one week only|for this week only|\\d+% off)\\b"),
          ("uses three", "(\\b(on offer|on sale|at half price|for the price of|week only|% off)\\b[\\s\\S]*){3}")],
         "Today we have a special offer on fruit juice: buy two for the price of one! All biscuits are on sale at half price. Hurry – this offer is for one week only!",
         words=25, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: Ice creams are ___ offer today.", "on", "", "on offer", sk=PS),
       MC("Review: which sentence is correct?", "Get three for the price of two!", ["Get three in the price of two!", "Get three at the price of two!"], o="O1", skill=PS, reason="for the price of."),
       ]
BANK_41 = {"r": L41[:2] + P41[0:5], "p": L41[2:] + [LR41] + P41[5:15], "a": P41[15:18], "m": P41[18:]}

# ================================================================== 4.2 past participle clauses (reading)
P42 = [F("Example: The sign, painted by hand, still hangs above the shop.\nNow you: Calendars ___ in Saigon were sent all over the country. (print)", "printed", "", "printed", sk=PPC),
       F("It is a logo ___ by everyone. (recognise)", "recognised|recognized", "", "recognised", sk=PPC),
       F("The advert, ___ in 1995, made the motorbike famous. (film)", "filmed", "", "filmed", sk=PPC),
       F("Leaflets ___ by students were left in every shop. (design)", "designed", "", "designed", sk=PPC),
       F("Most of the commercials ___ on TV today are very short. (show)", "shown", "", "shown", sk=PPC),
       F("The lettering, ___ by a local artist, is still used today. (create)", "created", "", "created", sk=PPC),
       F("Type the word: a small picture or design that shows a company's name.", "logo|a logo", "l…", "logo", sk="Vocabulary"),
       # Practice
       F("The poster, ___ in bright red and yellow, is easy to remember. (paint)", "painted", "", "painted", sk=PPC),
       F("Shoes ___ in Viet Nam are sold all over the world. (make)", "made", "", "made", sk=PPC),
       F("The song, ___ by a famous singer, was used in the advert. (sing)", "sung", "", "sung", sk=PPC),
       F("Find the mistake. Type the whole sentence correctly: “The sign, painting by hand, is very old.”", "The sign, painted by hand, is very old", "", "painted = passive", sk=PPC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Calendars printing in Saigon were given away.”", "Calendars printed in Saigon were given away", "", "printed", sk=PPC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The advert, film in 1995, was famous.”", "The advert, filmed in 1995, was famous", "", "filmed", sk=PPC, d="H"),
       F("Type the word: an advert on TV or radio.", "commercial|a commercial", "c…", "commercial", sk="Vocabulary"),
       F("Type the word: when someone says you are allowed to do something.", "permission", "p…", "permission", sk="Vocabulary"),
       C("Join the ideas with past participles.", "The shop sign, {0} (paint) in the 1930s, is still there. Calendars {1} (give) to customers showed tea hills. The advert, {2} (film) in 1995, used a slogan {3} (remember) by everyone.",
         ["painted", "given", "filmed", "remembered"], "past participle clauses", "painted / given / filmed / remembered", sk=PPC, d="H"),
       F("Practice: The logo, ___ by a student, won a prize. (design)", "designed", "", "designed", sk=PPC),
       F("Practice: Bread ___ this morning tastes the best. (bake)", "baked", "", "baked", sk=PPC),
       # Advanced
       F("Join the sentences with a past participle: The film has been a great success. It is based on a true story.", "/^the film,? based on a true story,? has been a great success\\.?$/i", "The film, based on …, has …", "The film, based on a true story, has been a great success.", sk=PPC, d="H",
         ans="The film, based on a true story, has been a great success."),
       F("Join the sentences: These watches are very expensive. They are sold only in exclusive shops.", "/^these watches,? sold only in exclusive shops,? are very expensive\\.?$/i", "These watches, sold …, are …", "These watches, sold only in exclusive shops, are very expensive.", sk=PPC, d="H",
         ans="These watches, sold only in exclusive shops, are very expensive."),
       W("Describe an old advert, sign or poster you know (3–4 sentences). Use at least two past participle clauses.",
         [("uses a past participle clause", ",\\s*\\w+(ed|en|n|t)\\b[^,]*,"), ("uses two", "(\\b\\w+(ed|en|wn|t)\\s+(by|in|on|for|from|with)\\b[\\s\\S]*){2}")],
         "My favourite old advert is a poster for a bakery near my house. The poster, painted in the 1980s, shows a smiling baker. Bread baked in that shop is still the best in town.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: The sign, ___ by hand, is beautiful. (paint)", "painted", "", "painted", sk=PPC),
       F("Review: It is a brand ___ all over the world. (know)", "known", "", "known", sk=PPC),
       MC("Review: which sentence is correct?", "The poster, designed in 1960, is famous.", ["The poster, designing in 1960, is famous.", "The poster, design in 1960, is famous."], o="O2", skill=PPC, reason="past participle = passive meaning."),
       ]
P42 += [F("Practice: Toys ___ from wood are popular again. (make)", "made", "", "made", sk=PPC), F("Practice: The photo, ___ in 1975, shows my grandmother's shop. (take)", "taken", "", "taken", sk=PPC)]
BANK_42 = {"r": P42[0:7], "p": P42[7:18] + P42[24:], "a": P42[18:21], "m": P42[21:24]}

# ================================================================== 4.3 the … the … (Track 27)
T27 = L("Track 27 · What do you think of this ad?", "Two people talk about an advert with a black and white pattern.", "cup:ge8/track27",
        [{"e": "🐧", "t": "Penguins"}, {"e": "🔲", "t": "Pattern"}, {"e": "🌊", "t": "Ocean"}])
L43 = lis([MC("Listen to Track 27. What colours is the advert?", "black and white", ["blue and green", "red and yellow"], o="O3", skill=LI, reason="it's only in black and white"),
           MC("Listen again. What does the speaker say about looking at it?", "the more you look, the more you see", ["it is boring after a minute", "it is easy to understand"], o="O3", skill=TT, reason="The more you look at it, the more you see."),
           MC("Listen again. What did B see on the top line?", "a line of penguins", ["a line of fish", "a line of birds flying"], o="O3", skill=LI, reason="saw it was a line of penguins"),
           MC("Listen again. What is the advert about?", "penguins in danger of extinction", ["a new zoo", "a holiday in the Antarctic"], o="O3", skill=LI, reason="It's about penguins being in danger of extinction."),
           MC("Listen again. Why is it memorable?", "it draws you in because you can't understand it immediately", ["it is very colourful", "it has a famous slogan"], o="O3", skill=LI, reason="It draws you in because you can't understand it immediately.")], T27)
P43 = [F("Example: The more you look, the more you see.\nNow you: The longer you look, the ___ the message becomes. (clear)", "clearer", "", "the clearer", sk=TT),
       F("The ___ an advert is, the more memorable it is. (simple)", "simpler", "", "the simpler", sk=TT),
       F("The sooner we act, the ___. (good)", "better", "", "the better", sk=TT),
       F("The ___ you read, the more you learn. (much)", "more", "", "the more", sk=TT),
       F("The bigger the billboard, the ___ people notice it. (many)", "more", "", "the more", sk=TT),
       F("The ___ the colours, the more striking the poster. (bright)", "brighter", "", "the brighter", sk=TT),
       F("Type the words: a picture that tricks your eyes. (two words)", "optical illusion|an optical illusion", "o… i…", "optical illusion", sk="Vocabulary"),
       # Practice
       F("The ___ you practice, the better you get. (much)", "more", "", "the more", sk=TT),
       F("The older I get, the ___ I understand. (much)", "more", "", "the more", sk=TT),
       F("The hotter it is, the ___ ice cream we sell. (much)", "more", "", "the more", sk=TT),
       F("Find the mistake. Type the whole sentence correctly: “More you look, more you see.”", "The more you look, the more you see", "", "the … the …", sk=TT, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The simple the advert, the better.”", "The simpler the advert, the better", "", "the + comparative", sk=TT, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The longer I wait, the most angry I get.”", "The longer I wait, the angrier I get|The longer I wait, the more angry I get", "", "comparative, not superlative", sk=TT, d="H"),
       F("Type the word: easy to remember.", "memorable", "m…", "memorable", sk="Vocabulary"),
       F("Type the word: very unusual and easy to notice.", "striking", "s…", "striking", sk="Vocabulary"),
       C("Complete the opinion.", "I love this poster. The {0} (long) I look at it, the {1} (much) details I notice. The {2} (simple) the message, the {3} (good).",
         ["longer", "more", "simpler", "better"], "the … the …", "longer / more / simpler / better", sk=TT, d="H"),
       F("Practice: The earlier we leave, the ___ we'll arrive. (soon)", "sooner", "", "the sooner", sk=TT),
       # Advanced
       F("Finish the sentence: The more you practice English, …", "/^the more you practi[sc]e english,?\\s+the\\s+\\w+/i", "… the …er …", "The more you practice English, the more confident you become.", sk=TT, d="H",
         ans="The more you practice English, the more confident you become."),
       F("Write one sentence about adverts with the … the …", "/^the\\s+\\w+(er)?\\b[^,]*,\\s*the\\s+\\w+/i", "The … , the …", "The funnier an advert is, the more people remember it.", sk=TT, d="H",
         ans="The funnier an advert is, the more people remember it."),
       W("Describe an advert or poster you have seen (3–4 sentences). Say what it shows and why it is effective. Use the … the … and two describing adjectives.",
         [("uses the … the …", "\\bthe\\s+(more|less|\\w+er)\\b[^.]*,\\s*the\\s+(more|less|\\w+er)\\b"), ("uses describing adjectives", "\\b(effective|striking|memorable|clever|simple|artistic|fascinating|colourful|funny)\\b")],
         "The poster shows a small boy holding a bottle of water. At first it looks simple, but the longer you look, the more you notice. The message is about saving water, and it is very effective and memorable.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: The more you look, the ___ you see.", "more", "", "the more", sk=TT),
       F("Review: The ___ the better. (soon)", "sooner", "", "the sooner", sk=TT),
       MC("Review: which sentence is correct?", "The simpler the advert, the more memorable it is.", ["Simpler the advert, more memorable it is.", "The simplest the advert, the most memorable it is."], o="O3", skill=TT, reason="the + comparative, the + comparative."),
       ]
BANK_43 = {"r": L43[:2] + P43[0:5], "p": L43[2:] + P43[5:16], "a": P43[16:19], "m": P43[19:]}

# ================================================================== 4.4 reflexive pronouns (Track 29)
T29 = L("Track 29 · How a supermarket is designed", "A radio reporter walks through a typical supermarket.", "cup:ge8/track29",
        [{"e": "💐", "t": "Flowers"}, {"e": "🥕", "t": "Fruit and veg"}, {"e": "🍫", "t": "Checkout"}])
L44 = lis([MC("Listen to Track 29. What do you find first, near the entrance?", "flowers, newspapers and sandwiches", ["bread and milk", "bottled water"], o="O4", skill=LI, reason="First, we find flowers, newspapers and sandwiches"),
           MC("Listen again. Why aren't fruit and vegetables near the checkout?", "they would get squashed in your basket", ["they are too expensive", "they need to be cold"], o="O4", skill=LI, reason="The fruit and vegetables will get squashed"),
           MC("Listen again. What can you do with the fruit and vegetables?", "weigh them yourself", ["eat them in the shop", "take them for free"], o="O4", skill=RP, reason="You can even select the items you want and weigh them yourself."),
           MC("Listen again. Where is the bottled water?", "right down at the end of the store", ["next to the bakery", "near the entrance"], o="O4", skill=LI, reason="the bottled water, which is right down at the end of the store"),
           MC("Listen again. What does the reporter say at the checkout?", "Go on, why not treat yourself? You deserve it!", ["Don't buy any sweets!", "Help yourself to a free sample."], o="O4", skill=RP, reason="Go on, why not treat yourself? You deserve it!")], T29)
P44 = [F("Example: You can help yourself to a free sample.\nNow you: We treated ___ to ice cream. (we)", "ourselves", "", "ourselves", sk=RP),
       F("She weighed the fruit ___. (she)", "herself", "", "herself", sk=RP), F("Ali and Sara, don't hurt ___!", "yourselves", "", "yourselves", sk=RP),
       F("I bought ___ a new bag. (I)", "myself", "", "myself", sk=RP), F("The customers chose the vegetables ___. (they)", "themselves", "", "themselves", sk=RP),
       F("He made ___ a sandwich. (he)", "himself", "", "himself", sk=RP),
       F("Type the word: the place in a shop where you pay.", "checkout|the checkout", "c…", "checkout", sk="Vocabulary"),
       # Practice
       F("The door opens by ___. (it)", "itself", "", "itself", sk=RP), F("Can you pack your bags ___, or do you need help? (you, one person)", "yourself", "", "yourself", sk=RP),
       F("They were surprised to see ___ on TV. (they)", "themselves", "", "themselves", sk=RP),
       F("Find the mistake. Type the whole sentence correctly: “He made hisself a sandwich.”", "He made himself a sandwich", "", "himself", sk=RP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “They enjoyed theirselves at the party.”", "They enjoyed themselves at the party", "", "themselves", sk=RP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “We bought ourself some snacks.”", "We bought ourselves some snacks", "", "ourselves", sk=RP, d="H"),
       F("Type the word: a passage between shelves in a shop.", "aisle|an aisle", "a…", "aisle", sk="Vocabulary"),
       F("Type the word: very attractive; making you want it.", "tempting", "t…", "tempting", sk="Vocabulary"),
       C("Complete the shopping story.", "I went to the market by {0}. I helped {1} to a free sample of mango. My friends met me later and we treated {2} to iced tea. My brother paid for {3}.",
         ["myself", "myself", "ourselves", "himself"], "reflexive pronouns", "myself / myself / ourselves / himself", sk=RP, d="H"),
       F("Practice: Did you cut ___? (you, one person)", "yourself", "", "yourself", sk=RP),
       # Advanced
       F("Write one sentence about a treat you buy for yourself. Use treat myself.", "/\\btreat(ed)? myself\\b/i", "I sometimes treat myself to …", "I sometimes treat myself to a mango smoothie after school.", sk=RP, d="H",
         ans="I sometimes treat myself to a mango smoothie after school."),
       F("Write one sentence with 'help yourself' or 'help yourselves'.", "/\\bhelp (yourself|yourselves)\\b/i", "Please help yourself to …", "Please help yourselves to some fruit.", sk=RP, d="H",
         ans="Please help yourselves to some fruit."),
       W("Describe your local shop or supermarket (3–4 sentences). How does it make people buy more? Use at least two reflexive pronouns.",
         [("uses a reflexive pronoun", "\\b(myself|yourself|himself|herself|itself|ourselves|yourselves|themselves)\\b"),
          ("uses two", "(\\b(myself|yourself|himself|herself|itself|ourselves|yourselves|themselves)\\b[\\s\\S]*){2}")],
         "My local supermarket has fresh fruit near the door, and you can weigh it yourself. The milk is at the back, so you walk past lots of snacks. At the checkout there are sweets, and people often treat themselves.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: We enjoyed ___ at the beach. (we)", "ourselves", "", "ourselves", sk=RP),
       F("Review: She taught ___ to play the guitar. (she)", "herself", "", "herself", sk=RP),
       MC("Review: which sentence is correct?", "They chose the fruit themselves.", ["They chose the fruit theirselves.", "They chose the fruit themself."], o="O4", skill=RP, reason="they → themselves."),
       ]
BANK_44 = {"r": L44[:2] + P44[0:5], "p": L44[2:] + P44[5:16], "a": P44[16:19], "m": P44[19:]}

# ================================================================== 4.5 the creation of a brand (light, reading)
P45 = [F("In 2012, Hoa went ___ business with her cousin.", "into", "", "go into business", sk=BH), F("The company ___ its first campaign in 2016. (launch)", "launched", "", "launched", sk=BH),
       F("It has ___ a global brand. (become)", "become", "", "has become", sk=BH), F("Type the word: not harming the environment.", "sustainable", "s…", "sustainable", sk="Vocabulary"),
       MC("Why did Hoa's bikes become popular?", "they were light, beautiful and sustainable", ["they were very cheap", "a famous singer used one"], o="O5", skill=RD, reason="Customers loved the idea of a sustainable bike."),
       MC("Which phrase means 'start to make products in large numbers'?", "start to manufacture", ["go into business", "create a sensation"], o="O5", skill=BH, reason="manufacture = make in large numbers."),
       F("Find the mistake. Type the whole sentence correctly: “She went in business with her cousin.”", "She went into business with her cousin", "", "go into business", sk=BH, d="H"),
       F("Write one sentence about what makes a brand successful.", "/\\b(because|quality|logo|slogan|price|design|advert|customers|sustainable|celebrity)\\b/i", "A brand is successful when …", "A brand is successful when its products are good quality and its logo is easy to remember.", sk=BH, d="H",
         ans="A brand is successful when its products are good quality and its logo is easy to remember.")]
BANK_45 = {"r": P45[:7], "p": P45[7:]}

# ================================================================== 4.6 compound adjectives (Track 30)
T30 = L("Track 30 · Calling about an advert", "Someone phones about some baseball boots for sale.", "cup:ge8/track30",
        [{"e": "👟", "t": "Baseball boots"}, {"e": "📞", "t": "Phone call"}, {"e": "📏", "t": "Size"}])
L46 = lis([MC("Listen to Track 30. Why is the caller phoning?", "she saw the advert for the baseball boots", ["she wants to sell a cat", "she lost her boots"], o="O6", skill=LI, reason="I'm calling about the baseball boots. I saw your advert."),
           MC("Listen again. Why is the seller selling the boots?", "they're too small", ["they're broken", "he doesn't like the colour"], o="O6", skill=LI, reason="now they're too small"),
           MC("Listen again. What size are the boots?", "35", ["38", "53"], o="O6", skill=LI, reason="They're size 35."),
           MC("Listen again. What colour are the boots?", "white with yellow, blue and green stripes", ["black with white stripes", "red and white"], o="O6", skill=CA, reason="They're white with yellow, blue and green stripes."),
           MC("Listen again. Who bought the boots?", "the seller's mum", ["the seller's brother", "a friend"], o="O6", skill=LI, reason="My mum bought them for me a few months ago.")], T30)
P46 = [F("Example: multicoloured trainers (many colours)\nNow you: a well-___ dog (it behaves well)", "behaved", "", "well-behaved", sk=CA),
       F("a hand-___ bowl (someone painted it by hand)", "painted", "", "hand-painted", sk=CA), F("family-___ games (good for families)", "friendly", "", "family-friendly", sk=CA),
       F("long-___ batteries (they last a long time)", "lasting", "", "long-lasting", sk=CA), F("a heart-___ box (in the shape of a heart)", "shaped", "", "heart-shaped", sk=CA),
       F("a well-___ singer (many people know her)", "known", "", "well-known", sk=CA),
       F("Type the word: something bought for less than its usual price.", "bargain|a bargain", "b…", "bargain", sk="Vocabulary"),
       # Practice
       F("an egg-___ radio (in the shape of an egg)", "shaped", "", "egg-shaped", sk=CA), F("a ___-used bike (used only a few times)", "hardly", "", "hardly used", sk=CA),
       F("brightly ___ scarves (with bright colours)", "coloured|colored", "", "brightly coloured", sk=CA),
       F("Find the mistake. Type the phrase correctly: “a well-behaving cat”", "a well-behaved cat", "", "well-behaved", sk=CA, d="H"),
       F("Find the mistake. Type the phrase correctly: “a long-lasted battery”", "a long-lasting battery", "", "long-lasting", sk=CA, d="H"),
       F("Find the mistake. Type the phrase correctly: “a family-friend film”", "a family-friendly film", "", "family-friendly", sk=CA, d="H"),
       F("Type the word: how new or damaged something is.", "condition", "c…", "condition", sk="Vocabulary"),
       F("Type the word: exchange one thing for another.", "swap", "s…", "swap", sk="Vocabulary"),
       C("Complete the advert.", "FOR SALE: {0}-coloured skateboard (many colours). Hardly {1}. Comes with a {2}-shaped key ring (like a star) and {3}-lasting wheels.",
         ["multi", "used", "star", "long"], "compound adjectives", "multi / used / star / long", sk=CA, d="H"),
       F("Practice: a ___-made cake (made at home)", "home", "", "home-made", sk=CA),
       # Advanced
       F("Write a short advert line for something you want to sell. Use one compound adjective.", "/\\b(multicoloured|multi-coloured|well-\\w+|hand-\\w+|family-friendly|long-lasting|\\w+-shaped|hardly used|home-made|brand-new)\\b/i", "FOR SALE: …", "FOR SALE: brand-new, multicoloured pencil case.", sk=CA, d="H",
         ans="FOR SALE: brand-new, multicoloured pencil case."),
       F("Write the full sentence for this note: “Bike – hardly used.”", "/\\bbike\\b[\\s\\S]*\\b(has|was)\\b[\\s\\S]*\\b(hardly|only|used)\\b/i", "The bike has …", "The bike has hardly been used.", sk=CA, d="H",
         ans="The bike has hardly been used."),
       W("Write a noticeboard advert (3–4 sentences or notes) for something you want to sell. Give the condition, the reason for sale and the price. Use two compound adjectives.",
         [("gives the reason for sale", "reason|too small|too big|don't need|don't use|grew|moving"), ("uses compound adjectives", "(\\b(multicoloured|multi-coloured|well-\\w+|hand-\\w+|\\w+-friendly|long-lasting|\\w+-shaped|hardly used|home-made|brand-new)\\b[\\s\\S]*){2}")],
         "FOR SALE: multicoloured bike helmet, size M. Hardly used and in very good condition. Reason for sale: it's too small for me now. 100,000 dong – a real bargain! Ask for Nam, 8C.",
         words=25, sent=(3, 6), sk="Writing", d="VH"),
       F("Review: a ___-friendly game (good for families)", "family", "", "family-friendly", sk=CA),
       F("Review: a well-___ cat (it behaves well)", "behaved", "", "well-behaved", sk=CA),
       MC("Review: which phrase is correct?", "a hand-painted dish", ["a hand-painting dish", "a hand-paint dish"], o="O6", skill=CA, reason="hand + past participle."),
       ]
BANK_46 = {"r": L46[:2] + P46[0:5], "p": L46[2:] + P46[5:16], "a": P46[16:19], "m": P46[19:]}

# ================================================================== 4.7 writing an advert (light)
P47 = [F("___ our new mango drink today! (imperative: try)", "Try", "", "imperative", sk=PL), F("It's the ___ juice in town. (fresh, superlative)", "freshest", "", "superlative", sk=PL),
       F("Don't ___ this offer!", "miss", "", "Don't + verb", sk=PL), F("Type the word: make someone want to do or buy something.", "persuade", "p…", "persuade", sk="Vocabulary"),
       MC("Which technique is 'Super Summer Sale'?", "alliteration", ["repetition", "an imperative"], o="O7", skill=PL, reason="Each word starts with s."),
       MC("Which line talks directly to the reader?", "You'll love it!", ["It is a drink.", "The company was founded in 2010."], o="O7", skill=PL, reason="you"),
       F("Find the mistake. Type the whole sentence correctly: “It's the most fresh juice in town.”", "It's the freshest juice in town|It is the freshest juice in town", "", "freshest", sk=PL, d="H"),
       F("Write one slogan for a snack. Use alliteration or an imperative.", "/\\b(\\w)\\w*\\s+\\1\\w*|^(try|buy|taste|eat|grab|enjoy|discover|treat)\\b/i", "Try … ! / Crunchy Coconut …", "Grab a Golden Grain Bar today!", sk=PL, d="H",
         ans="Grab a Golden Grain Bar today!")]
BANK_47 = {"r": P47[:7], "p": P47[7:]}

# ================================================================== 4.9 fiction (Track 31, light)
T31 = L("Track 31 · A story about a fence", "You will hear part of a famous American novel about a boy who has to paint a fence.", "cup:ge8/track31",
        [{"e": "🎨", "t": "Paint"}, {"e": "🍎", "t": "Apple"}, {"e": "🪁", "t": "Kite"}])
L49 = lis([MC("Listen to Track 31. Why does Aunt Polly make Tom paint the fence?", "he ate her best jam and ran away", ["he broke the fence", "he was late for school"], o="O9", skill=LI, reason="You were eating my best jam! … Tom's going to paint the fence."),
           MC("Listen again. How does Tom get Ben to paint?", "he pretends painting is not work but fun", ["he pays him", "he asks Aunt Polly to help"], o="O9", skill=NT, reason="This isn't work. After all, you don't get the chance to paint a fence every day."),
           MC("Listen again. What does Ben give Tom?", "his apple", ["his kite", "a toy soldier"], o="O9", skill=LI, reason="I'll give you all of my apple!")], T31)
P49 = [F("The sun ___ shining. (be)", "was", "", "was shining", sk=NT), F("As Mai was pouring the lemonade, a boy ___. (stop)", "stopped", "", "stopped", sk=NT),
       F("While she ___ waiting, her brother had an idea. (be)", "was", "", "was waiting", sk=NT), F("Type the word: a line of people waiting.", "queue|a queue", "q…", "queue", sk="Vocabulary"),
       W("Write the beginning of a story (5–7 sentences) about someone who solves a problem in a clever way. Use the past continuous for the background and the past simple for the main events.",
         [("uses the past continuous", "\\b(was|were) \\w+ing\\b"), ("uses the past simple", "\\b(\\w+ed|had|went|saw|said|took|made|wrote|came|got|sold|told|thought)\\b"), ("uses while, as or when", "\\b(while|as|when)\\b")],
         "It was raining and the streets were empty. Nam was sitting in his family's noodle shop with nothing to do. While he was looking out of the window, he had an idea. He wrote a sign: 'Free hot tea for anyone who is wet!' Ten minutes later, the first customer came in. By the evening, the shop was full.",
         words=40, sent=(5, 8), sk="Writing", d="VH")]
BANK_49 = {"r": L49 + P49[:4], "p": P49[4:]}

BANK = {"4.1": BANK_41, "4.2": BANK_42, "4.3": BANK_43, "4.4": BANK_44, "4.5": BANK_45, "4.6": BANK_46, "4.7": BANK_47, "4.9": BANK_49}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 8, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "4.1": R("Magazine article", "Read about one student's day of adverts and notice sales language.", "Lesson 4.1 (LB pp. 82–83)", "How many adverts do you see every day?",
             [["count", "find out how many there are"], ["iced tea", "cold tea, often sweet"], ["van", "a small truck"], ["notice", "see and pay attention to"]],
             "As you read, count the types of advert Thu sees.",
             MC("What is the article about?", "how many adverts a teenager sees on one journey", ["how to make an advert", "a new iced tea"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("Where did Thu see a famous singer?", "on a huge billboard", ["on TV", "at the bus stop"], o="O1", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes the minimart signs?", 3, 5, "Paragraph 3.", o="O1"),
              ev(MC("Who does Thu think the adverts are for?", "teenagers", ["old people", "teachers"], o="O1", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What does Thu ask herself now?", "do I really need it?", ["where is the shop?", "how much is it?"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “'Three ___ the price of two!'” Type one word.", "for", "", "for the price of", sk=PS),
              F("Paragraph 3: “'Biscuits ___ offer at half price!'” Type one word.", "on", "", "on offer", sk=PS)],
             W2("Read to write: write two lines for a shop sign. Use sales phrases with prepositions.", [("uses a sales phrase", "\\b(on offer|on sale|at half price|for the price of|week only|% off)\\b"), ("writes two lines", "[.!?][\\s\\S]*[.!?]")],
                "All pens are on offer at half price! Buy two notebooks for the price of one!", words=10)),
    "4.2": R("Information text", "Read about three old adverts and notice past participle clauses.", "Lesson 4.2 (LB pp. 84–85)", "Advertising existed long before TV and the internet.",
             [["tailor", "a person who makes clothes"], ["elegant", "beautiful and stylish"], ["tea hills", "hills where tea plants grow"], ["phrase", "a small group of words"]],
             "As you read, find when each advert was made.",
             MC("What is the text about?", "three adverts from different times", ["how to paint a sign", "the history of TV"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("What does the shop sign show?", "a pair of scissors", ["a cup of tea", "a family"], o="O2", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about the calendar?", 3, 5, "Paragraph 3.", o="O2"),
              ev(MC("What was the motorbike slogan?", "Strong enough for everyone", ["Fresh every morning", "Grown, not made"], o="O2", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What did all three adverts create?", "a brand identity", ["a new shop", "a TV channel"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “The sign, ___ by hand in the 1930s, …” Type the past participle.", "painted", "", "painted", sk=PPC),
              F("Paragraph 4: “The advert, ___ on a busy street in 1995, …” Type the past participle.", "filmed", "", "filmed", sk=PPC)],
             W2("Read to write: describe an old object in your home with a past participle clause.", [("uses a past participle clause", "\\b\\w+(ed|en|wn|t)\\s+(by|in|on|from|for)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "We have an old clock in our living room. The clock, bought by my grandfather in 1970, still works.")),
    "4.3": R("Conversation", "Read two students discussing a poster and notice the … the … with comparatives.", "Lesson 4.3 (LB pp. 86–87)", "Two friends look at an environmental poster.",
             [["tiny", "very small"], ["shape", "the form of something, like a circle"], ["end up", "finally be in a place"], ["ocean", "the sea"]],
             "As you read, find what the poster really shows.",
             MC("What are Minh and Lan doing?", "discussing a poster", ["making a poster", "buying a turtle"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("What is each wave made of?", "tiny plastic bottles and bags", ["fish", "paint"], o="O3", skill=RD, reason="Paragraph 2."), 2),
              EVQ("In which paragraph does Minh see the turtle?", 3, 5, "Paragraph 3.", o="O3"),
              ev(MC("What is the message at the bottom?", "Every bottle ends up somewhere.", ["Save the turtles.", "Recycle more."], o="O3", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Why does Minh think it is memorable?", "it is simple and makes you think", ["it is funny", "it is huge"], o="O3", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “the more you look, the ___ you see.” Type one word.", "more", "", "the more", sk=TT),
              F("Paragraph 5: “The longer I look at it, the ___ I feel.” Type one word.", "sadder", "", "the sadder", sk=TT)],
             W2("Read to write: write two sentences about a picture you like. Use the … the ….", [("uses the … the …", "\\bthe\\s+(more|less|\\w+er)\\b[^.]*,\\s*the\\s+(more|less|\\w+er)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I love the painting in our classroom. The more I look at it, the more colours I find.")),
    "4.4": R("Magazine article", "Read how shops make you buy more and notice reflexive pronouns.", "Lesson 4.4 (LB pp. 88–89)", "Why do we buy more than we planned?",
             [["accident", "something that happens by chance"], ["mood", "how you feel"], ["in control", "able to decide for yourself"], ["eye level", "the height of your eyes"]],
             "As you read, find four tricks that shops use.",
             MC("What is the main idea of the article?", "shops are designed to make us spend more", ["shopping is bad", "fruit is healthy"], o="O4", skill=RD, reason="Paragraph 1."),
             [ev(MC("Why is fruit near the entrance?", "it looks colourful and healthy", ["it is heavy", "it is cheap"], o="O4", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph tells you where expensive products are?", 4, 5, "Paragraph 4.", o="O4"),
              ev(MC("What do people pick up on the way to the essentials?", "things they didn't plan to buy", ["their friends", "free samples"], o="O4", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What do many people tell themselves at the checkout?", "I deserve a treat", ["I spent too much", "I need milk"], o="O4", skill=RP, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “You can choose and weigh them ___.” Type one word.", "yourself", "", "yourself", sk=RP),
              F("Paragraph 5: “it's hard to resist telling ___, 'I deserve a treat!'” Type one word.", "yourself", "", "yourself", sk=RP)],
             W2("Read to write: give a friend two tips for shopping. Use a reflexive pronoun.", [("uses a reflexive pronoun", "\\b(myself|yourself|himself|herself|itself|ourselves|yourselves|themselves)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Write a list before you go and ask yourself if you really need each thing. Don't let yourself buy sweets at the checkout.")),
    "4.5": R("Business article", "Read the story of a brand and notice how its history is told.", "Lesson 4.5 (LB pp. 90–91)", "How did a student's idea become a famous brand?",
             [["rusty", "covered with a brown layer because of water"], ["pay off", "bring good results"], ["workshop", "a room where things are made"], ["rider", "a person on a bike"]],
             "As you read, put the events in order.",
             MC("What is the article about?", "how a bamboo bike became a famous brand", ["how to ride a bike", "a bike race"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("How many bikes did Hoa build before one worked well?", "ten", ["two", "twenty"], o="O5", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes the logo?", 3, 5, "Paragraph 3.", o="O5"),
              ev(MC("Where did the bikes create a sensation?", "at a design show in Singapore", ["in Ha Noi", "on TV"], o="O5", skill=BH, reason="Paragraph 4."), 4),
              ev(MC("Where does every bike still start?", "with bamboo from the village", ["in Singapore", "in a big factory"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “she went ___ business with her cousin”. Type one word.", "into", "", "go into business", sk=BH),
              F("Paragraph 3: “They started to ___ bikes in a small workshop.” Type one word.", "manufacture", "", "manufacture", sk=BH)],
             W2("Read to write: write two sentences about a brand you know and why it is successful.", [("names a reason", "\\b(because|quality|logo|slogan|price|design|cheap|popular|sustainable)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "My favourite brand makes school bags. It is successful because the bags are strong and the logo is easy to remember.")),
    "4.6": R("Short adverts", "Read adverts on a school noticeboard and notice compound adjectives.", "Lesson 4.6 (LB pp. 92–93)", "Students want to sell, swap or find help.",
             [["complete", "with all its parts"], ["patient", "calm and not angry when waiting"], ["provided", "given"], ["rechargeable", "can be filled with power again"]],
             "As you read, find which advert is different.",
             MC("What are the texts?", "short adverts on a school noticeboard", ["a story", "a letter to a friend"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("How many times did Duc wear his boots?", "twice", ["never", "ten times"], o="O6", skill=RD, reason="Advert 1."), 1),
              EVQ("Which advert asks for help with a pet?", 3, 5, "Advert 3.", o="O6"),
              ev(MC("Why would the mirror be a good present?", "for Mother's Day", ["for a birthday", "for a teacher"], o="O6", skill=RD, reason="Advert 4."), 4),
              ev(MC("Where can you find Bao?", "in the library at lunchtime", ["in class 8A", "at the sports hall"], o="O6", skill=RD, reason="Advert 5."), 5)],
             [F("Advert 2: “___-friendly and great fun on rainy days”. Type one word.", "Family", "", "family-friendly", sk=CA),
              F("Advert 3: “my well-___ cat”. Type one word.", "behaved", "", "well-behaved", sk=CA)],
             W2("Read to write: write a short advert to swap something. Use a compound adjective.", [("uses a compound adjective", "\\b(multicoloured|multi-coloured|well-\\w+|hand-\\w+|\\w+-friendly|long-lasting|\\w+-shaped|hardly used|home-made|brand-new)\\b"), ("says what you want", "swap|for|want|wanted")],
                "SWAP: hardly used, multicoloured skateboard. Will swap for a guitar. See Tien in 8D.", words=10)),
    "4.7": R("Model adverts", "Read two adverts and find persuasive techniques.", "Lesson 4.7 (LB pp. 94–95)", "Two adverts try to persuade you.",
             [["crunchy", "making a noise when you bite it"], ["eco-resort", "a hotel that protects nature"], ["limited", "only a small number"], ["dream", "something you really want"]],
             "As you read, find an imperative, a superlative and a word that talks to you.",
             MC("What do the two texts want you to do?", "buy a snack and book a holiday", ["learn about turtles", "make crackers"], o="O7", skill=PL, reason="The whole text."),
             [ev(MC("Where do the coconuts come from?", "Ben Tre", ["Con Dao", "Da Lat"], o="O7", skill=RD, reason="Line 1."), 1),
              EVQ("Which line starts the holiday advert?", 3, 5, "Line 3.", o="O7"),
              ev(MC("What kind of resort is it?", "an award-winning eco-resort", ["a cheap hostel", "a city hotel"], o="O7", skill=RD, reason="Line 4."), 4),
              ev(MC("Which imperative ends the holiday advert?", "Book now", ["Go on", "Try"], o="O7", skill=PL, reason="Line 5."), 5)],
             [F("Line 1: “they're the ___, tastiest snack you can buy”. Type the superlative.", "crunchiest", "", "crunchiest", sk=PL),
              F("Line 4: “Swim in the ___ water in Viet Nam”. Type the superlative.", "clearest", "", "clearest", sk=PL)],
             W2("Read to write: write two persuasive lines for a drink. Use an imperative and a superlative.", [("uses an imperative", "^\\s*(try|buy|taste|drink|grab|enjoy|discover|treat|don't miss)\\b|[.!]\\s*(try|buy|taste|drink|grab|enjoy|discover|treat|don't miss)\\b"), ("uses a superlative", "\\b(\\w+est|most \\w+|best)\\b")],
                "Try Lime Fizz today! It's the most refreshing drink in town.", words=8)),
    "4.9": R("Short story", "Read a story about a clever sign and notice the past continuous and past simple.", "Lesson 4.9 (LB pp. 96–98)", "A girl's lemonade stall has a big problem.",
             [["admit", "say that something bad is true"], ["card", "thick paper"], ["make a face", "show a funny or unhappy expression"], ["share online", "put on the internet for others to see"]],
             "As you read, find the problem and how it is solved.",
             MC("What is the story about?", "a clever sign that saves a lemonade stall", ["a lemon farm", "a cooking competition"], o="O9", skill=RD, reason="The whole story."),
             [ev(MC("How many cups had Mai sold in the morning?", "only two", ["none", "a hundred"], o="O9", skill=RD, reason="Paragraph 1."), 1),
              EVQ("In which paragraph does Khoi write the sign?", 3, 5, "Paragraph 3.", o="O9"),
              ev(MC("What happened to the first teenager?", "he couldn't finish without making a face", ["he loved it", "he paid double"], o="O9", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What does Khoi plan for next week?", "to make it even more sour", ["to add more sugar", "to close the stall"], o="O9", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “Mai ___ sitting behind her lemonade stall.” Type one word.", "was", "", "was sitting", sk=NT),
              F("Paragraph 3: “While Mai ___ wondering what to do, …” Type one word.", "was", "", "was wondering", sk=NT)],
             W2("Read to write: write two sentences that start a story. Use the past continuous and the past simple.", [("uses the past continuous", "\\b(was|were) \\w+ing\\b"), ("uses the past simple", "\\b(\\w+ed|had|went|saw|said|took|came|heard)\\b")],
                "It was raining and everyone was hurrying home. Suddenly, I heard a small cat crying under a car.")),
}

STOPS = {
    "4.1": [K("O1", "In the opening text, how many adverts did Thu count?", "87", "8", "870", "Thu had counted 87 adverts."),
            K("O1", "Which word means “a short phrase that is easy to remember, used in adverts”?", "slogan", "billboard", "pop-up", "slogan."),
            K("O1", "Sales language uses fixed phrases with …", "prepositions", "question words", "pronouns", "for the price of, on offer."),
            K("O1", "Get three loaves ___ the price of two.", "for", "at", "by", "for the price of."),
            K("O1", "Frozen desserts are ___ offer this week.", "on", "in", "at", "on offer."),
            K("O1", "Everything is ___ half price today.", "at", "on", "for", "at half price."),
            K("O1", "Which sentence is correct?", "The drinks are on sale in aisle 6.", "The drinks are in sale in aisle 6.", "The drinks are at sale in aisle 6.", "on sale.")],
    "4.2": [K("O2", "In the opening text, what does the shop sign show?", "a pair of scissors", "a cup of tea", "a motorbike", "a pair of scissors."),
            K("O2", "Which word means “an advert on TV or radio”?", "commercial", "leaflet", "logo", "commercial."),
            K("O2", "A clause beginning with a past participle has …", "a passive meaning", "a future meaning", "a question meaning", "painted = which was painted."),
            K("O2", "The sign, ___ by hand, still hangs above the shop.", "painted", "painting", "paints", "painted."),
            K("O2", "Calendars ___ in Saigon were given to customers.", "printed", "printing", "prints", "printed."),
            K("O2", "Most of the commercials ___ on TV are short.", "shown", "showed", "showing", "shown."),
            K("O2", "Which sentence is correct?", "The advert, filmed in 1995, was famous.", "The advert, filming in 1995, was famous.", "The advert, film in 1995, was famous.", "filmed.")],
    "4.3": [K("O3", "In the opening text, what shape do the waves make?", "a sea turtle", "a boat", "a whale", "a sea turtle."),
            K("O3", "Which word means “easy to remember”?", "memorable", "striking", "effective", "memorable."),
            K("O3", "The more you look, …", "the more you see", "more you see", "the most you see", "the more … the more …"),
            K("O3", "The longer you look, the ___ the message becomes.", "clearer", "more clear", "clearest", "the clearer."),
            K("O3", "The sooner we act, the ___.", "better", "best", "gooder", "the better."),
            K("O3", "The ___ the colours, the more striking the poster.", "brighter", "brightest", "more bright", "the brighter."),
            K("O3", "Which sentence is correct?", "The simpler the advert, the better.", "Simpler the advert, better.", "The simplest the advert, the best.", "the + comparative.")],
    "4.4": [K("O4", "In the opening text, where are the most expensive products?", "at eye level", "on the bottom shelves", "near the door", "at eye level."),
            K("O4", "Which word means “a passage between shelves in a shop”?", "aisle", "trolley", "checkout", "aisle."),
            K("O4", "We use a reflexive pronoun when …", "the object is the same as the subject", "we ask a question", "we talk about the future", "You can help yourself."),
            K("O4", "We treated ___ to ice cream.", "ourselves", "us", "ourself", "ourselves."),
            K("O4", "She weighed the fruit ___.", "herself", "her", "sheself", "herself."),
            K("O4", "He made ___ a sandwich.", "himself", "hisself", "him", "himself."),
            K("O4", "Which sentence is correct?", "They enjoyed themselves.", "They enjoyed theirselves.", "They enjoyed themself.", "themselves.")],
    "4.5": [K("O5", "In the opening text, what was Hoa's bike made of?", "bamboo", "metal", "plastic", "bamboo."),
            K("O5", "Which word means “not harming the environment”?", "sustainable", "exclusive", "global", "sustainable."),
            K("O5", "To start a company with someone is to …", "go into business with them", "create a sensation", "manufacture them", "go into business."),
            K("O5", "In 2012, Hoa went ___ business with her cousin.", "into", "in", "on", "go into business."),
            K("O5", "The bikes created a ___ at the design show.", "sensation", "sensational", "sense", "create a sensation."),
            K("O5", "What is the company's logo?", "a green bamboo leaf", "a bike wheel", "a mountain", "a green bamboo leaf."),
            K("O5", "Why did customers love the bikes?", "they were sustainable", "they were cheap", "they were heavy", "a sustainable bike.")],
    "4.6": [K("O6", "In the opening text, why is Duc selling his boots?", "his feet grew", "they are broken", "he hates football", "my feet grew!"),
            K("O6", "Which word means “something bought for less than its usual price”?", "bargain", "condition", "swap", "bargain."),
            K("O6", "A compound adjective is made of …", "two words together", "a noun and a verb", "three adjectives", "well-behaved."),
            K("O6", "a well-___ cat", "behaved", "behaving", "behaviour", "well-behaved."),
            K("O6", "family-___ games", "friendly", "friend", "friends", "family-friendly."),
            K("O6", "long-___ batteries", "lasting", "lasted", "last", "long-lasting."),
            K("O6", "Which phrase is correct?", "a heart-shaped mirror", "a heart-shaping mirror", "a heart-shape mirrors", "heart-shaped.")],
    "4.7": [K("O7", "In the model advert, where are the coconuts from?", "Ben Tre", "Con Dao", "Ha Noi", "Ben Tre."),
            K("O7", "Which word means “words that start with the same sound”?", "alliteration", "repetition", "superlative", "alliteration."),
            K("O7", "'Try our crackers!' is an example of …", "an imperative", "a superlative", "alliteration", "an imperative."),
            K("O7", "It's the ___ juice in town.", "freshest", "most fresh", "fresher", "freshest."),
            K("O7", "Don't ___ this offer!", "miss", "missed", "missing", "Don't + verb."),
            K("O7", "Which line talks to the reader?", "You'll love it!", "It is a drink.", "The shop opened in 2010.", "you."),
            K("O7", "Which is a persuasive ending?", "Book now – places are limited!", "The hotel has rooms.", "This is a holiday.", "imperative + urgency.")],
    "4.9": [K("O9", "In the opening story, what had Mai forgotten?", "the sugar", "the ice", "the cups", "I forgot the sugar."),
            K("O9", "Which word means “a line of people waiting”?", "queue", "stall", "customer", "queue."),
            K("O9", "In stories, the past continuous is used for …", "the background", "the main events", "the future", "The sun was shining."),
            K("O9", "The sun ___ shining.", "was", "were", "is", "was shining."),
            K("O9", "As Mai was pouring the lemonade, a boy ___.", "stopped", "was stop", "stops", "stopped."),
            K("O9", "People ___ walking past the stall.", "were", "was", "are", "were walking."),
            K("O9", "What did Khoi's sign say?", "the sourest lemonade in Ha Noi", "free lemonade", "the sweetest lemonade", "The sourest lemonade in Ha Noi.")],
}

# ------------------------------------------------------------------ Unit Test
T28t = L("Track 28 · A strange advert", "Two people talk about an advert with a lollipop and some ants.", "cup:ge8/track28", [{"e": "🍭", "t": "Lollipop"}, {"e": "🐜", "t": "Ants"}])
T30t = L("Track 30 · Calling about an advert", "Someone phones about some baseball boots for sale.", "cup:ge8/track30", [{"e": "👟", "t": "Boots"}, {"e": "📞", "t": "Phone"}])
T27t = L("Track 27 · A black and white advert", "Two people discuss an advert that looks like a pattern.", "cup:ge8/track27", [{"e": "🐧", "t": "Penguins"}, {"e": "🔲", "t": "Pattern"}])
T29t = L("Track 29 · Inside a supermarket", "A reporter explains how a supermarket is designed.", "cup:ge8/track29", [{"e": "🛒", "t": "Trolley"}, {"e": "🍞", "t": "Bakery"}])
LA1 = [MC("What does the advert show?", "a lollipop on a path, with grass and ants", ["a girl eating sweets", "a shop window"], reason="It shows a lollipop on a path next to some grass and a line of ants."),
       MC("What do the ants do?", "they go round the lollipop", ["they eat the lollipop", "they carry it away"], reason="they're going round the lollipop"),
       MC("Where is the important text?", "under the logo", ["at the top", "on the lollipop"], reason="the text under the logo saying that the lollipop is sugar-free"),
       C("Complete the summary. (2 marks)", "The advert is for {0}-free lollipops. It's meant to show that they aren't {1} for you.", ["sugar", "bad"], "", "sugar / bad", sk=LI)]
LA2 = [MC("How did the caller find out about the boots?", "she saw the advert", ["a friend told her", "she saw them in a shop"], reason="I saw your advert."),
       MC("What size are the boots?", "35", ["38", "53"], reason="They're size 35."),
       MC("What colour are the laces?", "white", ["green", "yellow"], reason="And white laces? Yes, that's right."),
       C("Complete the summary. (2 marks)", "The boots have never been {0} because they are too {1}.", ["worn", "small"], "", "worn / small", sk=LI)]
LB1 = [MC("What colours is the advert?", "black and white", ["blue and white", "black and red"], reason="it's only in black and white"),
       MC("What kind of picture is it?", "an optical illusion", ["a photo", "a cartoon"], reason="It's a kind of optical illusion."),
       MC("What does the advert want people to know?", "penguins are in danger of extinction", ["penguins are funny", "a new zoo is open"], reason="It's about penguins being in danger of extinction."),
       C("Complete the summary. (2 marks)", "The white shapes between the penguins become {0} themselves. The advert is like a work of {1}.", ["penguins", "art"], "", "penguins / art", sk=LI)]
LB2 = [MC("Who are the flowers, newspapers and sandwiches for?", "people in a hurry", ["children", "people who work in the shop"], reason="for people in a hurry"),
       MC("Why are fruit and vegetables at the start?", "they would get squashed at the bottom of your trolley", ["they are cheap", "they are heavy"], reason="The fruit and vegetables will get squashed"),
       MC("What do you smell at the back of the store?", "freshly baked bread", ["coffee", "flowers"], reason="the lovely smell of freshly baked bread"),
       C("Complete the summary. (2 marks)", "To reach the water you pass the ready {0} section. At the {1} there are small bars of chocolate.", ["meals", "checkout"], "", "meals / checkout", sk=LI)]
TXA = """The Banana-Leaf Lunch Box
Last year, a group of Year 8 students in Da Nang were fed up with seeing plastic lunch boxes in the school bins. They decided to start a small business to sell something better.
Their idea was a lunch box made from dried banana leaves, pressed by hand and sealed with natural wax. The boxes, decorated with a simple green logo, were first sold at the school fair.
To advertise them, the students made a short video. The slogan, 'Lunch, the natural way', was repeated at the end, and the video was shared more than 20,000 times in one week.
Soon, local cafés wanted to buy the boxes. 'The more people saw the video, the more orders we got,' says Phuong, 13. The students now spend Saturday mornings making boxes themselves."""
TXB = """The Shop That Sells Nothing
In a small street in Hue, there is a shop with no prices and no checkout. Customers bring things they no longer use, such as books, toys and clothes, and swap them for something else.
The shop was opened by a retired teacher, Mrs Hanh, who was tired of seeing good things thrown away. 'Everything here is hardly used,' she says. 'It just needs a new home.'
There are no adverts for the shop. Instead, a hand-painted sign outside says: 'Take what you need. Leave what you don't.' Visitors take photos of the sign and post them online.
Last month, a group of students helped themselves to old textbooks and left a box of board games. 'It's the friendliest shop in the city,' says one regular customer."""
RA = [MC("Why did the students start a business?", "they were fed up with plastic lunch boxes in the bins", ["they wanted to get rich", "their teacher told them to"], reason="fed up with seeing plastic lunch boxes in the school bins"),
      MC("What are the lunch boxes made from?", "dried banana leaves", ["paper", "bamboo"], reason="a lunch box made from dried banana leaves"),
      MC("Where were the boxes first sold?", "at the school fair", ["online", "in a supermarket"], reason="were first sold at the school fair"),
      MC("What is the slogan?", "Lunch, the natural way", ["Grown, not made", "Fresh every morning"], reason="The slogan, 'Lunch, the natural way'"),
      MC("Who wanted to buy the boxes soon after?", "local cafés", ["a big supermarket", "teachers"], reason="Soon, local cafés wanted to buy the boxes."),
      F("In paragraph 2, which word means 'made more beautiful'? Type it.", "decorated", "", "The boxes, decorated with a simple green logo", sk=RD),
      C("Evidence (2 marks): was the video popular? Type yes or no, then copy the words that show it.", EV, ["yes", "/shared more than 20,000 times in one week/i || the video was shared more than 20,000 times in one week"], "", "yes – “shared more than 20,000 times in one week”.", sk=RD),
      C("Evidence (2 marks): do the students pay other people to make the boxes? Type yes or no, then copy the words that show it.", EV, ["no", "/making boxes themselves/i || The students now spend Saturday mornings making boxes themselves"], "", "no – “making boxes themselves”.", sk=RD)]
RB = [MC("What is unusual about the shop?", "it has no prices and no checkout", ["it is open all night", "it only sells books"], reason="a shop with no prices and no checkout"),
      MC("What do customers do?", "swap things they no longer use", ["buy new clothes", "sell food"], reason="swap them for something else"),
      MC("Who opened the shop?", "a retired teacher", ["a group of students", "a famous designer"], reason="opened by a retired teacher, Mrs Hanh"),
      MC("Why did she open it?", "she was tired of seeing good things thrown away", ["she wanted to make money", "her house was too full"], reason="tired of seeing good things thrown away"),
      MC("What did the students leave?", "a box of board games", ["old textbooks", "some clothes"], reason="left a box of board games"),
      F("In paragraph 4, which word means 'took freely'? Type the two words: helped ___.", "themselves", "", "helped themselves", sk=RD),
      C("Evidence (2 marks): does the shop use adverts? Type yes or no, then copy the words that show it.", EV, ["no", "/there are no adverts for the shop/i || There are no adverts for the shop"], "", "no – “There are no adverts for the shop”.", sk=RD),
      C("Evidence (2 marks): is the sign hand-painted? Type yes or no, then copy the words that show it.", EV, ["yes", "/a hand-painted sign outside/i || a hand-painted sign outside"], "", "yes – “a hand-painted sign outside”.", sk=RD)]
GA = [F("Use of English: Get three ___ the price of two.", "for", "", "for", sk=PS), F("Use of English: Desserts are ___ offer this week.", "on", "", "on", sk=PS),
      F("Use of English: The sign, ___ by hand, is old. (paint)", "painted", "", "painted", sk=PPC), F("Use of English: The more you look, the ___ you see.", "more", "", "more", sk=TT),
      F("Use of English: We treated ___ to ice cream. (we)", "ourselves", "", "ourselves", sk=RP), F("Use of English: In 2012, she went ___ business with her cousin.", "into", "", "into", sk=BH),
      F("Use of English: a well-___ cat (it behaves well)", "behaved", "", "behaved", sk=CA), F("Use of English: It's the ___ juice in town. (fresh)", "freshest", "", "freshest", sk=PL),
      F("Use of English: The sun ___ shining. (be)", "was", "", "was", sk=NT),
      MC("Use of English: Choose the correct sentence.", "They chose the fruit themselves.", ["They chose the fruit theirselves.", "They chose the fruit themself."], reason="themselves")]
GB = [F("Use of English: Everything is ___ half price.", "at", "", "at", sk=PS), F("Use of English: There's 20% ___ all bags.", "off", "", "off", sk=PS),
      F("Use of English: Calendars ___ in Saigon were given away. (print)", "printed", "", "printed", sk=PPC), F("Use of English: The sooner we act, the ___. (good)", "better", "", "better", sk=TT),
      F("Use of English: She weighed the fruit ___. (she)", "herself", "", "herself", sk=RP), F("Use of English: family-___ games", "friendly", "", "friendly", sk=CA),
      F("Use of English: ___ our new drink today! (try)", "Try", "", "Try", sk=PL), F("Use of English: People ___ walking past the stall. (be)", "were", "", "were", sk=NT),
      F("Use of English: The bikes created a ___ at the show.", "sensation", "", "sensation", sk=BH),
      MC("Use of English: Choose the correct sentence.", "The advert, filmed in 1995, was famous.", ["The advert, filming in 1995, was famous.", "The advert, film in 1995, was famous."], reason="past participle")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE line for a shop sign about a special offer. Use a sales phrase with a preposition.",
            [("uses a sales phrase", "\\b(on offer|on sale|at half price|for the price of|week only|% off)\\b"), ("names a product", "\\b[a-z]{3,}\\b")],
            "All school bags are on offer at half price!", words=6, sent=(1, 1), o="O1", hint="… are on offer … / Buy … for the price of …")
    q28 = W("Q28 (2 marks). Write TWO sentences about shopping: one with a reflexive pronoun and one with the … the ….",
            [("a reflexive pronoun", "\\b(myself|yourself|himself|herself|itself|ourselves|yourselves|themselves)\\b"), ("the … the …", "\\bthe\\s+(more|less|\\w+er)\\b[^.]*,\\s*the\\s+(more|less|\\w+er)\\b")],
            "I sometimes treat myself to a smoothie. The more adverts I see, the more I want to buy.", words=14, sent=(2, 2), o="O4", hint="… myself … · The more …, the more …")
    q29 = W("Q29 (6 marks). Write an advertisement (80–100 words) for a food or drink product, or a holiday. Use at least four persuasive techniques.",
            [("Content: names the product or place", "\\b[A-Z][a-z]+\\b"), ("Content: gives reasons to buy", "because|made from|with|healthy|fresh|natural|relax|enjoy"),
             ("Language: imperative", "\\b(try|buy|book|discover|come|visit|taste|treat yourself|don't miss|grab|enjoy)\\b"), ("Language: superlative", "\\b(\\w+est|the most \\w+|the best)\\b"),
             ("Language: talks to the reader", "\\b(you|your|you'll)\\b"), ("Language: strong adjective", "\\b(amazing|fantastic|delicious|refreshing|wonderful|perfect|incredible|unforgettable)\\b")],
            "Feeling hot and tired? Try Mango Magic, the most refreshing drink in Viet Nam! It's made from the sweetest mangoes from the Mekong Delta, with no added sugar. Drink it after sport, at the beach or with friends after school. You'll love its fresh, fruity taste, and the bottle is fully recyclable. It's perfect for picnics, parties and long summer days. Mango Magic: the taste of summer! Buy one today – you deserve it!",
            words=70, sent=(5, 12), o="O7", hint="Try … · the most … · You'll love … · Buy … today!")
    return [q27, q28, q29]


TESTS = {4: (paper((T28t, LA1), (T30t, LA2), TXA, RA, GA, writing_set()), paper((T27t, LB1), (T29t, LB2), TXB, RB, GB, writing_set()))}
