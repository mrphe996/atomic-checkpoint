# -*- coding: utf-8 -*-
"""Camday ESL Stage 8 · Unit 5 Natural resources: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE8 recordings (Tracks 32–38); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

NP, FP, OE, CN, VP, SH = "Complex noun phrases", "The future passive", "Expressions for giving and responding to opinions", "Connectives of contrast and purpose", "Verbs with prepositions in science", "Should have and shouldn't have"
IA, SP = "Writing an informative account", "Techniques in speeches"

# ================================================================== 5.1 complex noun phrases (Track 32)
T32 = L("Track 32 · An interview about Costa Rica", "A radio presenter talks to an ecologist from Costa Rica.", "cup:ge8/track32",
        [{"e": "🌋", "t": "Mountains"}, {"e": "💧", "t": "Water power"}, {"e": "🌍", "t": "Carbon-neutral"}])
L51 = lis([MC("Listen to Track 32. Where is Costa Rica?", "in Central America", ["in South Asia", "in Africa"], o="O1", skill=LI, reason="Costa Rica is a small country in Central America"),
           MC("Listen again. What is the population of Costa Rica?", "just over 5 million", ["about 50 million", "just over half a million"], o="O1", skill=NP, reason="with a population of just over 5 million"),
           MC("Listen again. What is Costa Rica aiming to be?", "the world's first carbon-neutral country", ["the biggest country in the region", "the world's first nuclear country"], o="O1", skill=LI, reason="Costa Rica is aiming to be the world's first carbon-neutral country"),
           MC("Listen again. Where does most of Costa Rica's energy come from?", "renewable sources", ["coal and oil", "other countries"], o="O1", skill=NP, reason="most of Costa Rica's energy already comes from renewable sources"),
           MC("Listen again. Which kind of power is the main one?", "water power", ["solar power", "wind power"], o="O1", skill=LI, reason="Well actually it's mainly water power.")], T32)
P51 = [F("Example: It's one of the most beautiful places in Asia.\nNow you: Every one of the caves ___ home to rare animals.", "is", "", "every one … is", sk=NP),
       F("Most ___ Viet Nam's coffee comes from the Central Highlands.", "of", "", "most of", sk=NP), F("There are thousands ___ different species.", "of", "", "thousands of", sk=NP),
       F("Order the adjectives: a (green / small) bird → a ___ bird", "small green", "", "size before colour", sk=NP),
       F("Order the adjectives: an (old / beautiful) temple → a ___ temple", "beautiful old", "", "opinion before age", sk=NP),
       F("It's one of the ___ biodiverse countries on Earth.", "most", "", "one of the most", sk=NP),
       F("Type the word: the variety of plants and animals in a place.", "biodiversity", "b…", "biodiversity", sk="Vocabulary"),
       # Practice
       F("Order the adjectives: (round / huge / old) rocks → ___ rocks", "huge old round", "", "size – age – shape", sk=NP),
       F("Order the adjectives: a (red / long / beautiful) scarf → a ___ scarf", "beautiful long red", "", "opinion – size – colour", sk=NP),
       F("There's a lot ___ rain in the mountains.", "of", "", "a lot of", sk=NP),
       F("Find the mistake. Type the phrase correctly: “a green small bird”", "a small green bird", "", "size before colour", sk=NP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “It's one of the most beautiful place in Asia.”", "It's one of the most beautiful places in Asia|It is one of the most beautiful places in Asia", "", "one of the + plural", sk=NP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Every one of the caves are different.”", "Every one of the caves is different", "", "every one … is", sk=NP, d="H"),
       F("Type the word: a type of animal or plant.", "species|a species", "s…", "species", sk="Vocabulary"),
       F("Type the word: a scientist who studies nature and the environment.", "ecologist|an ecologist", "e…", "ecologist", sk="Vocabulary"),
       C("Complete the description.", "Ha Long Bay is one of the {0} beautiful places in Viet Nam. There are thousands {1} limestone islands, and {2} of them has its own shape. You can see {3} old rocks rising from green water.",
         ["most", "of", "each|every one", "huge"], "complex noun phrases", "most / of / each / huge", sk=NP, d="H"),
       F("Practice: Most ___ the visitors come in summer.", "of", "", "most of", sk=NP),
       # Advanced
       F("Write one sentence about your country with 'one of the most …'.", "/\\bone of the most \\w+ \\w+s\\b/i", "… is one of the most … places …", "Da Lat is one of the most beautiful cities in Viet Nam.", sk=NP, d="H",
         ans="Da Lat is one of the most beautiful cities in Viet Nam."),
       F("Describe an animal or tree with two or three adjectives before the noun.", "/\\b(a|an|the)\\s+\\w+,?\\s+\\w+(,?\\s+\\w+)?\\s+(bird|tree|monkey|fish|flower|animal|turtle|elephant|tiger|plant|butterfly)\\b/i", "a beautiful, brightly coloured …", "a beautiful, brightly coloured butterfly", sk=NP, d="H",
         ans="It's a beautiful, brightly coloured butterfly."),
       W("Describe a natural place in your country (3–4 sentences). Use 'one of the most …', a quantifier (most of, a lot of, thousands of) and two adjectives before a noun.",
         [("uses one of the most", "\\bone of the most\\b"), ("uses a quantifier", "\\b(most of|a lot of|thousands of|hundreds of|some of|many of|every one of)\\b"), ("uses two adjectives before a noun", "\\b(beautiful|huge|old|tall|small|green|blue|ancient|tiny|bright|colourful|brightly coloured|wide)\\b,?\\s+\\b(beautiful|huge|old|tall|small|green|blue|ancient|tiny|bright|colourful|brightly coloured|wide)\\b")],
         "Phong Nha is one of the most amazing places in Viet Nam. It has hundreds of caves, and most of them are very old. Inside, you can see huge old rocks and tiny white fish.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: Every one of the trees ___ protected.", "is", "", "every one … is", sk=NP),
       F("Review: Order the adjectives: a (brown / big) dog → a ___ dog", "big brown", "", "size before colour", sk=NP),
       MC("Review: which phrase is correct?", "a beautiful old wooden house", ["a wooden old beautiful house", "an old beautiful wooden house"], o="O1", skill=NP, reason="opinion – age – material."),
       ]
BANK_51 = {"r": L51[:2] + P51[0:5], "p": L51[2:] + P51[5:16], "a": P51[16:19], "m": P51[19:]}

# ================================================================== 5.2 future passive (reading)
P52 = [F("Example: Most electricity will be produced from the sun and wind.\nNow you: Coal power stations will ___ closed.", "be", "", "will be", sk=FP),
       F("Petrol cars will not be ___ after 2035. (sell)", "sold", "", "sold", sk=FP), F("More wind turbines will be ___ along the coast. (build)", "built", "", "built", sk=FP),
       F("___ more solar panels be built?", "Will", "", "Will … be …?", sk=FP), F("Fossil fuels will be ___ out. (phase)", "phased", "", "phased out", sk=FP),
       F("Charging points will be ___ in every car park. (provide)", "provided", "", "provided", sk=FP),
       F("Type the words: coal, oil and gas. (two words)", "fossil fuels", "f… f…", "fossil fuels", sk="Vocabulary"),
       # Practice
       F("By 2050, carbon emissions will be ___. (reduce)", "reduced", "", "reduced", sk=FP), F("Solar energy will be ___ to other countries. (export)", "exported", "", "exported", sk=FP),
       F("No new coal power stations will be ___. (build)", "built", "", "built", sk=FP),
       F("Find the mistake. Type the whole sentence correctly: “More turbines will built next year.”", "More turbines will be built next year", "", "will be + past participle", sk=FP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Petrol cars will be not sold.”", "Petrol cars will not be sold|Petrol cars won't be sold", "", "will not be", sk=FP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Electricity will be generate from the sun.”", "Electricity will be generated from the sun", "", "generated", sk=FP, d="H"),
       F("Type the word: produce energy or electricity.", "generate", "g…", "generate", sk="Vocabulary"),
       F("Type the word: that will end one day; limited.", "finite", "f…", "finite", sk="Vocabulary"),
       C("Complete the predictions.", "In the future, more electricity {0} (generate) by the sun. Wind turbines {1} (build) at sea. Petrol cars {2} (not sell), and fossil fuels {3} (phase) out.",
         ["will be generated", "will be built", "will not be sold|won't be sold", "will be phased"], "future passive", "will be generated / will be built / won't be sold / will be phased", sk=FP, d="H"),
       F("Practice: The old factory will be ___ into a park. (turn)", "turned", "", "turned", sk=FP),
       F("Practice: Will the trees ___ cut down?", "be", "", "will … be", sk=FP),
       # Advanced
       F("Write one prediction about energy in 2050 with the future passive.", "/\\bwill (not )?be \\w+(ed|en|t|n)\\b/i", "By 2050, … will be …", "By 2050, most of our electricity will be produced by solar panels.", sk=FP, d="H",
         ans="By 2050, most of our electricity will be produced by solar panels."),
       F("Rewrite with the future passive: They will build a new solar farm.", "/^a new solar farm will be built\\.?$/i", "A new solar farm will be …", "A new solar farm will be built.", sk=FP, d="H",
         ans="A new solar farm will be built."),
       W("Write 3–4 predictions about how energy will be produced and used in your country in the future. Use the future passive at least twice.",
         [("uses the future passive", "\\bwill (not )?be \\w+(ed|en|t|n)\\b"), ("uses it twice", "(\\bwill (not )?be \\w+(ed|en|t|n)\\b[\\s\\S]*){2}")],
         "In the future, more solar panels will be put on roofs in Viet Nam. Many wind turbines will be built at sea. Petrol motorbikes will be replaced by electric ones, and coal will not be used any more.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: Electric buses will ___ used in the city. (be)", "be", "", "will be", sk=FP),
       F("Review: The coal mine will be ___. (close)", "closed", "", "closed", sk=FP),
       MC("Review: which sentence is correct?", "More wind farms will be built.", ["More wind farms will built.", "More wind farms will be build."], o="O2", skill=FP, reason="will be + past participle."),
       ]
P52 += [F("Practice: Plastic bags will be ___ in many countries. (ban)", "banned", "", "banned", sk=FP), F("Practice: Will electric cars be ___ cheaper? (make)", "made", "", "made", sk=FP)]
BANK_52 = {"r": P52[0:7], "p": P52[7:18] + P52[24:], "a": P52[18:21], "m": P52[21:24]}

# ================================================================== 5.3 opinion expressions (Track 34)
T34 = L("Track 34 · The eco-quiz", "Amaya asks Jamil the questions in an eco-awareness quiz.", "cup:ge8/track34",
        [{"e": "📱", "t": "Charger"}, {"e": "🚿", "t": "Shower"}, {"e": "💡", "t": "Lights"}])
L53 = lis([MC("Listen to Track 34. What eco-friendly product has Jamil got?", "a solar-powered charger", ["an electric car", "a recycled bag"], o="O3", skill=LI, reason="I've got a solar-powered charger for my mobile phone."),
           MC("Listen again. What does Jamil say about two-minute showers?", "It depends, sometimes but not always.", ["It makes sense.", "It's all very well saying that, but it's not enough time."], o="O3", skill=OE, reason="Yes, it depends, sometimes but not always."),
           MC("Listen again. How does Jamil know about geothermal energy?", "he has done it at school", ["he saw it on TV", "his father told him"], o="O3", skill=LI, reason="Oh, I know that. We've done that at school."),
           MC("Listen again. What does Jamil usually do with his laptop?", "puts it into sleep mode", ["switches it off at the wall", "leaves it on all night"], o="O3", skill=LI, reason="I usually put my laptop into sleep mode when I'm not using it."),
           MC("Listen again. What is solar-powered in Jamil's home?", "the lights in the garden", ["the whole house", "the kitchen"], o="O3", skill=LI, reason="we've got lights in the garden that are solar-powered")], T34)
P53 = [F("Example: It makes sense to switch off the lights.\nNow you: It's all very well ___ that, but I'm always late. (say)", "saying", "", "It's all very well saying …", sk=OE),
       F("I haven't got a ___, I'm afraid.", "clue", "", "I haven't got a clue", sk=OE), F("It ___ – sometimes I do, sometimes I don't.", "depends", "", "It depends", sk=OE),
       F("Sorry, I've never ___ of it.", "heard", "", "never heard of it", sk=OE), F("I think it's something to do ___ heating water.", "with", "", "something to do with", sk=OE),
       F("It makes ___ to recycle bottles.", "sense", "", "it makes sense", sk=OE),
       F("Type the word: using only a little energy. (two words with a hyphen)", "energy-efficient|energy efficient", "e…-e…", "energy-efficient", sk="Vocabulary"),
       # Practice
       F("My charger is solar-___.", "powered", "", "solar-powered", sk=OE), F("I put my laptop into sleep ___.", "mode", "", "sleep mode", sk=OE),
       F("It's all very well saying that, ___ it's not easy!", "but", "", "It's all very well …, but …", sk=OE),
       F("Find the mistake. Type the whole sentence correctly: “It makes a sense to recycle.”", "It makes sense to recycle", "", "it makes sense", sk=OE, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I haven't got any clue, I'm afraid.”", "I haven't got a clue, I'm afraid|I haven't got a clue", "", "a clue", sk=OE, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “It's something to do of energy.”", "It's something to do with energy|It is something to do with energy", "", "to do with", sk=OE, d="H"),
       F("Type the words: the amount of carbon dioxide a person produces. (two words)", "carbon footprint|a carbon footprint", "c… f…", "carbon footprint", sk="Vocabulary"),
       F("Type the word: use more of something than you need.", "waste", "w…", "waste", sk="Vocabulary"),
       C("Complete the conversation.", "A: You should walk to school. B: It's all very well {0} that, but it's too far! A: What about the bus? B: It {1} on the weather. A: What's a carbon footprint? B: I haven't got a {2}. I think it's something to do {3} pollution.",
         ["saying", "depends", "clue", "with"], "opinion expressions", "saying / depends / clue / with", sk=OE, d="H"),
       F("Practice: I've never ___ of a green roof. (hear)", "heard", "", "never heard of", sk=OE),
       # Advanced
       F("Respond politely to: 'You should never use plastic bags.' Start: It's all very well saying that, but …", "/^it'?s all very well saying that,? but\\s+\\w+/i", "It's all very well saying that, but …", "It's all very well saying that, but sometimes I forget my cloth bag.", sk=OE, d="H",
         ans="It's all very well saying that, but sometimes I forget my cloth bag."),
       F("Give a reason with 'It makes sense …'.", "/^it makes sense\\b[\\s\\S]*\\b(because|to|so)\\b/i", "It makes sense to … because …", "It makes sense to switch off the lights because it saves energy.", sk=OE, d="H",
         ans="It makes sense to switch off the lights because it saves energy."),
       W("Write two more quiz questions with three answers each (a, b, c) about being eco-friendly. Use at least two expressions from the lesson in the answers.",
         [("writes answer options", "\\b(a\\)|b\\)|c\\)|a\\.|b\\.|c\\.)"), ("uses expressions", "(\\b(it depends|it makes sense|haven't got a clue|it's all very well|never heard of|something to do with)\\b[\\s\\S]*){2}")],
         "1 Do you turn off the tap when you brush your teeth? a) It's all very well saying that, but I forget. b) It depends. c) Yes – it makes sense. 2 What is a green roof? a) I haven't got a clue. b) It's something to do with paint. c) A roof covered with plants.",
         words=35, sent=(2, 12), sk="Writing", d="VH"),
       F("Review: It ___ on the weather.", "depends", "", "it depends", sk=OE),
       F("Review: I haven't got a ___.", "clue", "", "a clue", sk=OE),
       MC("Review: which response means 'I don't know'?", "I haven't got a clue.", ["It makes sense.", "It depends."], o="O3", skill=OE, reason="no idea."),
       ]
BANK_53 = {"r": L53[:2] + P53[0:5], "p": L53[2:] + P53[5:16], "a": P53[16:19], "m": P53[19:]}

# ================================================================== 5.4 connectives (Track 35)
T35 = L("Track 35 · Water for life", "Two presenters give facts about water on a radio programme.", "cup:ge8/track35",
        [{"e": "🌊", "t": "Oceans"}, {"e": "👕", "t": "Cotton"}, {"e": "🏭", "t": "Desalination"}])
L54 = lis([MC("Listen to Track 35. How much of the Earth's surface does water cover?", "more than 70%", ["about 50%", "less than 30%"], o="O4", skill=LI, reason="water covers more than 70% of the Earth's surface"),
           MC("Listen again. How much water do our great-grandparents' use compare with ours?", "we use about 150 litres; they used less than 25", ["we use less than they did", "we use the same"], o="O4", skill=CN, reason="around 150 litres of water a day, whereas our great-grandparents … used less than 25 litres"),
           MC("Listen again. How much water does it take to produce one kilo of cotton?", "20,000 litres", ["2,000 litres", "200 litres"], o="O4", skill=LI, reason="it takes 20,000 litres of water to produce one kilo of cotton"),
           MC("Listen again. How much of the world's fresh water does agriculture use?", "70%", ["20%", "60%"], o="O4", skill=LI, reason="agriculture uses 70% of the world's fresh water supply for irrigation"),
           MC("Listen again. Why are some governments building desalination plants?", "so that sea water can be made into drinking water", ["in order to make electricity", "so that farmers can fish"], o="O4", skill=CN, reason="governments are building desalination plants so that seawater can be made into drinking water")], T35)
P54 = [F("Example: We need water in order to survive.\nNow you: We use 150 litres a day, ___ our grandparents used 25. (contrast)", "whereas|while", "", "whereas = contrast", sk=CN),
       F("They built a reservoir so ___ the town has water.", "that", "", "so that", sk=CN), F("We waste water, ___ we know it is precious.", "although", "", "although", sk=CN),
       F("Farmers use drip irrigation ___ order to save water.", "in", "", "in order to", sk=CN), F("Turn off the tap ___ that you don't waste water.", "so", "", "so that", sk=CN),
       F("___ it rained a lot, the river was still low.", "Although", "", "although", sk=CN),
       F("Type the word: a long time with no rain.", "drought|a drought", "d…", "drought", sk="Vocabulary"),
       # Practice
       F("Some countries have a lot of rain, ___ others have very little. (contrast)", "while|whereas", "", "while", sk=CN),
       F("We collect rainwater in order ___ water the garden.", "to", "", "in order to + verb", sk=CN),
       F("Sun and wind are infinite, ___ water is a finite resource. (contrast)", "whereas|while", "", "whereas", sk=CN),
       F("Find the mistake. Type the whole sentence correctly: “We need water in order survive.”", "We need water in order to survive", "", "in order to", sk=CN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “They save water so that to help farmers.”", "They save water so that they can help farmers|They save water in order to help farmers|They save water to help farmers", "", "so that + clause / in order to + verb", sk=CN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Although it was hot, but we didn't swim.”", "Although it was hot, we didn't swim", "", "although … (no but)", sk=CN, d="H"),
       F("Type the word: bringing water to crops.", "irrigation", "i…", "irrigation", sk="Vocabulary"),
       F("Type the word: difficult to find; not enough.", "scarce", "s…", "scarce", sk="Vocabulary"),
       C("Complete the text.", "Some regions have plenty of rain, {0} others have droughts. Farmers use drip irrigation in {1} to save water, {2} it is quite expensive. Islands build desalination plants so {3} people have drinking water.",
         ["whereas|while", "order", "although", "that"], "connectives", "whereas / order / although / that", sk=CN, d="H"),
       F("Practice: Take a short shower ___ that you save water.", "so", "", "so that", sk=CN),
       # Advanced
       F("Join with 'whereas': A shower uses 40 litres. A bath uses 100 litres.", "/^a shower uses 40 litres,? whereas a bath uses 100( litres)?\\.?$/i", "A shower uses …, whereas …", "A shower uses 40 litres, whereas a bath uses 100 litres.", sk=CN, d="H",
         ans="A shower uses 40 litres, whereas a bath uses 100 litres."),
       F("Join with 'so that': They are building a reservoir. The town will have water in summer.", "/^they are building a reservoir,? so that the town (will have|has|can have) water in summer\\.?$/i", "They are building …, so that …", "They are building a reservoir so that the town will have water in summer.", sk=CN, d="H",
         ans="They are building a reservoir so that the town will have water in summer."),
       W("Write 3–4 sentences about water in your country or home. Use a connective of contrast (whereas, while or although) and a connective of purpose (in order to or so that).",
         [("uses contrast", "\\b(whereas|while|although)\\b"), ("uses purpose", "\\b(in order to|so that)\\b")],
         "In my town, it rains a lot in summer, whereas the winter is very dry. My family collects rainwater so that we can water our plants. Although we have a washing machine, we try to use it only when it's full.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: We need water ___ order to survive.", "in", "", "in order to", sk=CN),
       F("Review: ___ it was sunny, the air was cold.", "Although", "", "although", sk=CN),
       MC("Review: which sentence is correct?", "They saved water so that farmers could grow rice.", ["They saved water so that to grow rice.", "They saved water in order that grow rice."], o="O4", skill=CN, reason="so that + clause."),
       ]
BANK_54 = {"r": L54[:2] + P54[0:5], "p": L54[2:] + P54[5:16], "a": P54[16:19], "m": P54[19:]}

# ================================================================== 5.5 rainforests (light, reading)
P55 = [F("Plants take ___ carbon dioxide from the air.", "in", "", "take in", sk=VP), F("Carbon dioxide and water are converted ___ glucose and oxygen.", "into", "", "convert into", sk=VP),
       F("Animals depend ___ the forest to survive.", "on", "", "depend on", sk=VP), F("Type the word: the gas in the air that we need to breathe.", "oxygen", "o…", "oxygen", sk="Vocabulary"),
       MC("Why are rainforests called 'the lungs of the Earth'?", "they take in carbon dioxide and release oxygen", ["they are very wet", "they are shaped like lungs"], o="O5", skill=RD, reason="take in carbon dioxide from the air and release oxygen into it"),
       MC("What do plants need for photosynthesis?", "sunlight, water and carbon dioxide", ["oxygen and glucose", "only water"], o="O5", skill=VP, reason="water … sunlight … carbon dioxide"),
       F("Find the mistake. Type the whole sentence correctly: “Plants release oxygen in the air.”", "Plants release oxygen into the air", "", "release into", sk=VP, d="H"),
       F("Write one sentence about why rainforests are important. Use depend on, come from or release into.", "/\\b(depend on|depends on|come from|comes from|release|releases)\\b/i", "Many animals depend on …", "Many animals depend on rainforests for food and shelter.", sk=VP, d="H",
         ans="Many animals depend on rainforests for food and shelter.")]
BANK_55 = {"r": P55[:7], "p": P55[7:]}

# ================================================================== 5.6 should have (Track 36)
T36 = L("Track 36 · A debate about the environment", "Students and two politicians discuss the environment on the radio.", "cup:ge8/track36",
        [{"e": "🌳", "t": "Rainforests"}, {"e": "🏛️", "t": "Politicians"}, {"e": "🚶", "t": "Pedestrian street"}])
L56 = lis([MC("Listen to Track 36. What was Jessica horrified about?", "the rainforests disappearing", ["the price of energy", "plastic in the sea"], o="O6", skill=LI, reason="I watched a TV programme about the rainforests disappearing and I was horrified."),
           MC("Listen again. What does Jessica say the government should have done?", "done something to stop a climate disaster", ["built more roads", "planted more rice"], o="O6", skill=SH, reason="The government should have done something to stop a climate disaster happening."),
           MC("Listen again. According to Sonia, why are people cutting down trees?", "so that they can use the land for their animals", ["to build houses", "to make paper"], o="O6", skill=LI, reason="People are cutting down trees so that they can use land for their animals."),
           MC("Listen again. What has happened to the street outside Khaled's school?", "it's now a pedestrian street", ["it's been made wider", "it's been closed for repairs"], o="O6", skill=LI, reason="It's now a pedestrian street and the air is so much better."),
           MC("Listen again. What does Sonia say about renewable energy?", "We shouldn't have waited so long to invest in it.", ["It's too expensive.", "We should have built more coal power stations."], o="O6", skill=SH, reason="We shouldn't have waited so long to invest in renewable sources of energy")], T36)
P56 = [F("Example: We should have acted earlier.\nNow you: They shouldn't have ___ down the trees. (cut)", "cut", "", "shouldn't have cut", sk=SH),
       F("You should ___ brought a bag.", "have", "", "should have", sk=SH), F("I should have ___ the bus. (take)", "taken", "", "taken", sk=SH),
       F("They ___ to have done this years ago.", "ought", "", "ought to have", sk=SH), F("You shouldn't have ___ the window open. (leave)", "left", "", "left", sk=SH),
       F("We should have ___ in solar power. (invest)", "invested", "", "invested", sk=SH),
       F("Type the word: cutting down forests.", "deforestation", "d…", "deforestation", sk="Vocabulary"),
       # Practice
       F("You ___ have thrown the bottles away. You could have recycled them.", "shouldn't|should not", "", "criticism", sk=SH),
       F("I didn't know you were free. You should have ___ me a message. (send)", "sent", "", "sent", sk=SH),
       F("That programme was great. You should have ___ it. (watch)", "watched", "", "watched", sk=SH),
       F("Find the mistake. Type the whole sentence correctly: “We should have act earlier.”", "We should have acted earlier", "", "should have + past participle", sk=SH, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “You should of brought a bag.”", "You should have brought a bag", "", "should have", sk=SH, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “They ought have done it years ago.”", "They ought to have done it years ago", "", "ought to have", sk=SH, d="H"),
       F("Type the word: a person who works in government.", "politician|a politician", "p…", "politician", sk="Vocabulary"),
       F("Type the word: feel sorry about something you did or didn't do.", "regret", "r…", "regret", sk="Vocabulary"),
       C("Complete the regrets.", "The river is dirty. The factory {0} (not put) waste into it. The council {1} (act) sooner. We {2} (organise) a clean-up last year. They {3} (ought / do) this years ago.",
         ["shouldn't have put|should not have put", "should have acted", "should have organised|should have organized", "ought to have done"], "should have", "shouldn't have put / should have acted / should have organised / ought to have done", sk=SH, d="H"),
       F("Practice: It's cold in here. You shouldn't have ___ the door open. (leave)", "left", "", "left", sk=SH),
       # Advanced
       F("Write one regret about the environment with 'We should have …'.", "/^we should have \\w+(ed|en|t|n)\\b/i", "We should have …", "We should have planted more trees in our town.", sk=SH, d="H",
         ans="We should have planted more trees in our town."),
       F("Write one criticism with 'They shouldn't have …'.", "/^they shouldn'?t have \\w+(ed|en|t|n)\\b/i", "They shouldn't have …", "They shouldn't have built a car park in the park.", sk=SH, d="H",
         ans="They shouldn't have built a car park in the park."),
       W("Think about an environmental problem in your area (3–4 sentences). Say what people should have done and shouldn't have done, and what we can do now.",
         [("uses should have", "\\bshould have \\w+(ed|en|t|n)\\b"), ("uses shouldn't have", "\\bshouldn'?t have \\w+(ed|en|t|n)\\b|\\bshould not have\\b")],
         "The beach near my town is full of plastic. People shouldn't have thrown their rubbish on the sand. The council should have put more bins there years ago. Now we can organise a clean-up every month.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: We should have ___ earlier. (start)", "started", "", "started", sk=SH),
       F("Review: You shouldn't have ___ so much. (eat)", "eaten", "", "eaten", sk=SH),
       MC("Review: which sentence is correct?", "They should have recycled the bottles.", ["They should recycled the bottles.", "They should have recycle the bottles."], o="O6", skill=SH, reason="should have + past participle."),
       ]
BANK_56 = {"r": L56[:2] + P56[0:5], "p": L56[2:] + P56[5:16], "a": P56[16:19], "m": P56[19:]}

# ================================================================== 5.7 informative account (light)
P57 = [F("It's a region of mountains, rivers ___ tea hills.", "and", "", "list of three", sk=IA), F("We grow vegetables ___ as cabbages and carrots.", "such", "", "such as", sk=IA),
       F("We collect rainwater ___ that we can water the garden.", "so", "", "so that", sk=IA), F("Type the word: all the subjects taught at a school.", "curriculum|the curriculum", "c…", "curriculum", sk="Vocabulary"),
       MC("What should the first paragraph of an informative account do?", "say where you live and describe the landscape", ["give your opinion", "say goodbye"], o="O7", skill=IA, reason="Structure: paragraph 1."),
       MC("Which sentence gives an example?", "We grow herbs such as mint and basil.", ["It rains a lot.", "I live in Sa Pa."], o="O7", skill=IA, reason="such as gives examples."),
       F("Find the mistake. Type the whole sentence correctly: “We grow fruit such like mangoes.”", "We grow fruit such as mangoes|We grow fruit like mangoes", "", "such as / like", sk=IA, d="H"),
       F("Write one sentence about your area with a list of three.", "/\\b\\w+,\\s+\\w+[\\w\\s]*\\s+and\\s+\\w+/i", "It's a region of …, … and …", "It's a city of rivers, temples and green hills.", sk=IA, d="H",
         ans="It's a city of rivers, temples and green hills.")]
BANK_57 = {"r": P57[:7], "p": P57[7:]}

# ================================================================== 5.9 speeches (Track 38, light)
T38 = L("Track 38 · A famous climate speech", "You will hear extracts from speeches by a young climate campaigner.", "cup:ge8/track38",
        [{"e": "📰", "t": "Headlines"}, {"e": "🔥", "t": "House on fire"}, {"e": "🌍", "t": "Planet"}])
L59 = lis([MC("Listen to Track 38. What would happen if the climate crisis was really taken seriously, according to the speaker?", "everyone would talk about it all the time", ["nobody would watch TV", "people would stop working"], o="O9", skill=LI, reason="we wouldn't be talking about anything else"),
           MC("Listen again. What does the speaker want adults to feel?", "fear, so that they act", ["hope and calm", "happiness"], o="O9", skill=SP, reason="I want you to panic. I want you to feel the fear I feel every day. And then I want you to act."),
           MC("Listen again. Which comparison does the speaker use at the end?", "our house is on fire", ["the planet is a ship", "time is money"], o="O9", skill=SP, reason="I want you to act as if our house is on fire. Because it is.")], T38)
P59 = [F("I ask you to listen. I ask you ___ act.", "to", "", "repetition", sk=SP), F("How ___ we say we love this river and do nothing?", "can", "", "rhetorical question", sk=SP),
       F("A question that doesn't need an answer is a ___ question.", "rhetorical", "", "rhetorical", sk=SP), F("Type the word: the people who listen to a speech.", "audience|the audience", "a…", "audience", sk="Vocabulary"),
       W("Write a short speech (5–7 sentences) about an environmental problem in your area. Use repetition, a rhetorical question and a direct appeal (I ask you to …).",
         [("uses repetition", "(\\b(i ask you to|we need|not tomorrow|we can)\\b[\\s\\S]*){2}"), ("uses a rhetorical question", "\\?"), ("uses a direct appeal", "\\b(i ask you to|please|will you|join us|let's)\\b")],
         "Good morning, everyone. Every day, I walk past the park and see plastic everywhere. How can we call it our park and do nothing? We don't need more promises. We need action. I ask you to bring a cloth bag. I ask you to join our clean-up on Saturday. Will you help us?",
         words=45, sent=(5, 10), sk="Writing", d="VH")]
BANK_59 = {"r": L59 + P59[:4], "p": P59[4:]}

BANK = {"5.1": BANK_51, "5.2": BANK_52, "5.3": BANK_53, "5.4": BANK_54, "5.5": BANK_55, "5.6": BANK_56, "5.7": BANK_57, "5.9": BANK_59}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 8, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "5.1": R("Travel article", "Read about Viet Nam's natural treasures and notice complex noun phrases.", "Lesson 5.1 (LB pp. 106–107)", "Viet Nam has some amazing natural places.",
             [["mangrove", "a tree that grows in salty water by the coast"], ["national park", "a protected area of nature"], ["branch", "an arm of a tree"], ["rare", "not often found"]],
             "As you read, find three natural places and one animal.",
             MC("What is the article about?", "Viet Nam's natural places and wildlife", ["how to build a park", "a trip to Costa Rica"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("What is special about the trees in Cuc Phuong?", "some are more than a thousand years old", ["they are very short", "they have no leaves"], o="O1", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes the caves?", 3, 5, "Paragraph 3.", o="O1"),
              ev(MC("What does the red-shanked douc look like?", "a grey body, red legs and a golden face", ["all black", "white with brown spots"], o="O1", skill=NP, reason="Paragraph 4."), 4),
              ev(MC("What do ecologists say about biodiversity?", "it is one of the most important natural resources", ["it is not important", "it is dangerous"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “Viet Nam is one of the ___ biodiverse countries in Asia.” Type one word.", "most", "", "one of the most", sk=NP),
              F("Paragraph 3: “___ one of them is different”. Type one word.", "Every", "", "every one of", sk=NP)],
             W2("Read to write: describe an animal or place with two adjectives before the noun.", [("uses two adjectives before a noun", "\\b\\w+,?\\s+\\w+\\s+(bird|tree|monkey|fish|flower|animal|place|mountain|lake|beach|forest|cave)s?\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Ba Be Lake is one of the most beautiful places in the north. It has clear blue water and tall green mountains.")),
    "5.2": R("Information text", "Read about energy for the future and notice the future passive.", "Lesson 5.2 (LB pp. 108–109)", "How will we produce energy in the future?",
             [["climate change", "changes in the Earth's weather because of human activity"], ["solar farm", "a large area of solar panels"], ["drive", "make a machine move"], ["whether", "if"]],
             "As you read, find four sources of energy.",
             MC("What is the main idea of the text?", "energy will come more and more from renewable sources", ["fossil fuels are the best", "Viet Nam has no wind"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("Why are fossil fuels a problem?", "they are finite and produce carbon dioxide", ["they are too cheap", "they are renewable"], o="O2", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about wind power?", 3, 5, "Paragraph 3.", o="O2"),
              ev(MC("What do hydro-electric stations use?", "rivers", ["the sun", "coal"], o="O2", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What is the question, according to the experts?", "how fast the change will happen", ["whether the change will happen", "who will pay"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “solar panels will ___ put on the roofs”. Type one word.", "be", "", "will be put", sk=FP),
              F("Paragraph 5: “petrol cars will be ___ out”. Type one word.", "phased", "", "will be phased out", sk=FP)],
             W2("Read to write: write two predictions about your town in 2050 with the future passive.", [("uses the future passive", "\\bwill (not )?be \\w+(ed|en|t|n)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "In 2050, electric buses will be used everywhere in my town. More trees will be planted along the roads.")),
    "5.3": R("Quiz", "Do a quiz about being eco-friendly and notice expressions for opinions.", "Lesson 5.3 (LB pp. 110–111)", "How eco-aware are you?",
             [["close", "near"], ["forget", "not remember"], ["room for improvement", "you can still do better"], ["care about", "think something is important"]],
             "As you read, choose your own answers.",
             MC("What is the quiz about?", "how eco-friendly you are", ["how healthy you are", "how well you know Viet Nam"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("Which answer shows the best way to get to school?", "walk, cycle or take the bus", ["someone drives me", "it depends"], o="O3", skill=RD, reason="Question 1."), 1),
              EVQ("Which question asks about a carbon footprint?", 3, 5, "Question 3.", o="O3"),
              ev(MC("What does 'It's all very well saying that, but …' show?", "the person agrees but has a problem", ["the person strongly agrees", "the person doesn't understand"], o="O3", skill=OE, reason="Question 2."), 2),
              ev(MC("What should you do with plastic bottles?", "recycle them or use them again", ["throw them in the bin", "burn them"], o="O3", skill=RD, reason="Question 4."), 4)],
             [F("Question 2: “It ___ sense – I always do it.” Type one word.", "makes", "", "it makes sense", sk=OE),
              F("Question 3: “I haven't got a ___, I'm afraid.” Type one word.", "clue", "", "a clue", sk=OE)],
             W2("Read to write: answer one quiz question in your own words. Use an expression from the lesson.", [("uses an expression", "\\b(it depends|it makes sense|haven't got a clue|it's all very well|never heard of|something to do with)\\b"), ("gives a reason or detail", "\\b(because|but|so|when|if)\\b")],
                "It depends on the weather. When it's sunny, I cycle, but when it rains, my mum drives me.", words=10)),
    "5.4": R("Magazine article", "Read facts about water and notice connectives of contrast and purpose.", "Lesson 5.4 (LB pp. 112–113)", "Why should we save water?",
             [["tiny", "very small"], ["dry season", "the months with little rain"], ["drip", "a small drop of water"], ["tank", "a large container for water"]],
             "As you read, find three ways to save water.",
             MC("What is the article about?", "why water is precious and how to save it", ["how to swim", "the history of glaciers"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("Where is most of the water on Earth?", "in the sea and in glaciers", ["in rivers", "in clouds"], o="O4", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about farmers?", 3, 5, "Paragraph 3.", o="O4"),
              ev(MC("How does Con Dao get drinking water?", "from desalination plants", ["from glaciers", "from Ha Noi"], o="O4", skill=CN, reason="Paragraph 4."), 4),
              ev(MC("What can you do while you brush your teeth?", "turn off the tap", ["take a bath", "water the plants"], o="O4", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “some regions have plenty of rainfall, ___ others … have long dry seasons”. Type one word.", "whereas", "", "whereas", sk=CN),
              F("Paragraph 3: “use drip irrigation in ___ to give each plant only the water it needs”. Type one word.", "order", "", "in order to", sk=CN)],
             W2("Read to write: give two tips to save water. Use so that or in order to.", [("uses purpose", "\\b(so that|in order to)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Take short showers so that you use less water. Collect rainwater in order to water your plants.")),
    "5.5": R("Science article", "Read about rainforests and photosynthesis and notice verbs with prepositions.", "Lesson 5.5 (LB pp. 114–115)", "Why are rainforests so important?",
             [["planet", "the Earth"], ["survive", "stay alive"], ["feed", "give food to"], ["cut down", "make a tree fall by cutting it"]],
             "As you read, find what plants take in and what they release.",
             MC("What is the article about?", "why rainforests are important", ["how to grow bananas", "the weather in Asia"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("What do the trees release?", "oxygen", ["carbon dioxide", "glucose"], o="O5", skill=VP, reason="Paragraph 2."), 2),
              EVQ("Which paragraph explains photosynthesis?", 3, 5, "Paragraph 3.", o="O5"),
              ev(MC("What comes from rainforest plants?", "many medicines", ["plastic", "oil"], o="O5", skill=VP, reason="Paragraph 4."), 4),
              ev(MC("What happens to large areas of rainforest every year?", "they are cut down", ["they grow bigger", "they become deserts at once"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “their trees take ___ carbon dioxide from the air”. Type one word.", "in", "", "take in", sk=VP),
              F("Paragraph 3: “carbon dioxide and water are converted ___ glucose”. Type one word.", "into", "", "convert into", sk=VP)],
             W2("Read to write: explain photosynthesis in two sentences. Use take in and release into.", [("uses take in", "\\btakes? in\\b"), ("uses release", "\\breleases?\\b")],
                "Plants take in carbon dioxide and water. They use sunlight to make glucose and release oxygen into the air.")),
    "5.6": R("Debate report", "Read about a school debate and notice should have and shouldn't have.", "Lesson 5.6 (LB pp. 116–117)", "Students ask politicians difficult questions.",
             [["waste", "rubbish from factories or homes"], ["spend", "use money to buy something"], ["clean-up", "an event to remove rubbish"], ["better late than never", "it's good that it happened, even if late"]],
             "As you read, find each person's opinion.",
             MC("What is the report about?", "a debate between students and politicians", ["a sports match", "a new factory"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("What does Lan say the council shouldn't have done?", "let factories put waste into the river", ["build a school", "close the street"], o="O6", skill=SH, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes the inconsistency?", 3, 5, "Paragraph 3.", o="O6"),
              ev(MC("What does Ms Thao regret?", "not investing in clean-up projects earlier", ["coming to the debate", "agreeing with the students"], o="O6", skill=SH, reason="Paragraph 4."), 4),
              ev(MC("What will happen next year?", "the street will become a pedestrian street", ["the river will be closed", "a factory will open"], o="O6", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “The council should have ___ years ago.” Type the past participle.", "acted", "", "should have acted", sk=SH),
              F("Paragraph 5: “They ___ to have done it years ago”. Type one word.", "ought", "", "ought to have", sk=SH)],
             W2("Read to write: write two sentences about something people in your town should have done.", [("uses should have / shouldn't have", "\\bshould(n't| not)? have \\w+(ed|en|t|n)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "They should have built a park instead of a car park. People shouldn't have thrown rubbish in the lake.")),
    "5.7": R("Informative account (model)", "Read a model account and notice its structure and style.", "Lesson 5.7 (LB pp. 118–119)", "A student writes about her school in the mountains.",
             [["rice terrace", "steps of rice fields on a hillside"], ["misty", "with a lot of thin cloud"], ["tank", "a large container for liquid"], ["herb", "a plant used to add flavour to food"]],
             "As you read, find the structure: place, resource, opinion.",
             MC("What is the purpose of the account?", "to inform readers about natural resources at the writer's school", ["to sell a holiday", "to tell a story"], o="O7", skill=IA, reason="The whole text."),
             [ev(MC("How is Sa Pa described?", "high mountains, rice terraces and misty forests", ["beaches and islands", "a busy city"], o="O7", skill=IA, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the solar panels?", 3, 4, "Paragraph 3.", o="O7"),
              ev(MC("Why does the school collect rainwater?", "for the toilets and garden", ["to drink", "to sell"], o="O7", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("Where does the writer give an opinion?", "at the end", ["at the start", "nowhere"], o="O7", skill=IA, reason="Paragraph 4."), 4)],
             [F("Paragraph 1: “a holiday destination, ___ for me it is home”. Type one word.", "whereas", "", "whereas", sk=IA),
              F("Paragraph 4: “vegetables ___ as cabbages, carrots and herbs”. Type one word.", "such", "", "such as", sk=IA)],
             W2("Read to write: write the first two sentences of an account about where you live. Include a list of three.", [("uses a list of three", "\\b\\w+,\\s+\\w+[\\w\\s]*\\s+and\\s+\\w+"), ("says where you live", "\\b(i live in|my school is in|my town)\\b")],
                "I live in Can Tho, in the Mekong Delta. It's a region of rivers, rice fields and floating markets.")),
    "5.9": R("Speech", "Read a young campaigner's speech and notice speech techniques.", "Lesson 5.9 (LB pp. 120–123)", "A fourteen-year-old speaks about her river.",
             [["bank", "the land along the side of a river"], ["fix", "repair; make better"], ["hang", "be attached at the top and fall down"], ["grandchildren", "the children of your children"]],
             "As you read, find the techniques the speaker uses.",
             MC("What is the speech about?", "saving a polluted river", ["a swimming competition", "a new bridge"], o="O9", skill=RD, reason="The whole speech."),
             [ev(MC("What was the river like when Ha was small?", "so clear you could see the fish", ["brown and dirty", "dry"], o="O9", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph answers what 'some people say'?", 3, 5, "Paragraph 3.", o="O9"),
              ev(MC("Which technique is 'We don't need your hope. We need your help.'?", "contrast", ["a rhetorical question", "rhyme"], o="O9", skill=SP, reason="Paragraph 4."), 4),
              ev(MC("How does Ha end her speech?", "with a direct question to the audience", ["with a joke", "with a list of numbers"], o="O9", skill=SP, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “Not tomorrow. ___.” Type one word.", "Today", "", "short sentences", sk=SP),
              F("Paragraph 4: “I ask you ___ join our clean-up every Sunday.” Type one word.", "to", "", "I ask you to", sk=SP)],
             W2("Read to write: write two lines for a speech. Use a rhetorical question and repetition.", [("uses a rhetorical question", "\\?"), ("uses repetition", "(\\b(\\w+ \\w+)\\b)[\\s\\S]*\\1")],
                "How can we call this our school and leave it dirty? We can do better. We must do better.")),
}

STOPS = {
    "5.1": [K("O1", "In the opening text, what is Cuc Phuong?", "the oldest national park", "a big city", "a cave", "the oldest national park in the country."),
            K("O1", "Which word means “the variety of plants and animals in a place”?", "biodiversity", "species", "emissions", "biodiversity."),
            K("O1", "With several adjectives, the usual order is …", "opinion – size – age – shape – colour", "colour – size – opinion", "age – opinion – colour", "a beautiful old green bird."),
            K("O1", "It's one of ___ most beautiful places.", "the", "a", "an", "one of the most."),
            K("O1", "There are thousands ___ different species.", "of", "from", "the", "thousands of."),
            K("O1", "Every one of the caves ___ different.", "is", "are", "be", "every one … is."),
            K("O1", "Which phrase is correct?", "a small green bird", "a green small bird", "a small bird green", "size before colour.")],
    "5.2": [K("O2", "In the opening text, where have wind turbines been built?", "along the coast of Bac Lieu", "in Ha Noi", "in the mountains", "along the coast of Bac Lieu."),
            K("O2", "Which word means “that will end one day; limited”?", "finite", "renewable", "geothermal", "finite."),
            K("O2", "The future passive is …", "will be + past participle", "will + verb", "is being + past participle", "will be built."),
            K("O2", "Coal power stations will ___ closed.", "be", "been", "being", "will be."),
            K("O2", "Petrol cars will not be ___ after 2035.", "sold", "sell", "selled", "sold."),
            K("O2", "___ more solar panels be built?", "Will", "Are", "Do", "Will … be …?"),
            K("O2", "Which sentence is correct?", "More turbines will be built.", "More turbines will built.", "More turbines will be build.", "will be + past participle.")],
    "5.3": [K("O3", "In the quiz, what is a carbon footprint?", "the carbon dioxide you produce", "a footprint in a forest", "a shoe", "the amount of carbon dioxide you produce."),
            K("O3", "Which word means “using only a little energy”?", "energy-efficient", "solar-powered", "eco-aware", "energy-efficient."),
            K("O3", "'I haven't got a clue' means …", "I don't know", "I agree", "I'm sure", "I don't know."),
            K("O3", "It makes ___ to switch off the lights.", "sense", "a sense", "sensible", "it makes sense."),
            K("O3", "It's all very well ___ that, but …", "saying", "to say", "said", "It's all very well saying …"),
            K("O3", "I think it's something to do ___ heat.", "with", "for", "of", "to do with."),
            K("O3", "'It depends' means …", "the answer is not always the same", "I strongly agree", "I don't understand", "sometimes yes, sometimes no.")],
    "5.4": [K("O4", "In the opening text, which region sometimes has droughts?", "Ninh Thuan", "the Mekong Delta", "Ha Noi", "Ninh Thuan."),
            K("O4", "Which word means “a long time with no rain”?", "drought", "glacier", "rainfall", "drought."),
            K("O4", "Whereas and while show …", "contrast", "purpose", "time", "contrast."),
            K("O4", "We need water in order ___ survive.", "to", "for", "that", "in order to."),
            K("O4", "They built a reservoir so ___ the town has water.", "that", "to", "as", "so that."),
            K("O4", "We waste water, ___ we know it is precious.", "although", "so that", "in order", "although."),
            K("O4", "Which sentence is correct?", "Although it was hot, we didn't swim.", "Although it was hot, but we didn't swim.", "Although hot, but we didn't swim.", "no but after although.")],
    "5.5": [K("O5", "In the opening text, what do rainforests release?", "oxygen", "carbon dioxide", "glucose", "oxygen."),
            K("O5", "Which word means “change something into something else”?", "convert", "release", "depend", "convert."),
            K("O5", "Plants take ___ carbon dioxide.", "in", "on", "off", "take in."),
            K("O5", "Water is converted ___ glucose and oxygen.", "into", "in", "to the", "convert into."),
            K("O5", "Plants release oxygen ___ the air.", "into", "onto", "at", "release into."),
            K("O5", "Animals depend ___ the forest.", "on", "of", "from", "depend on."),
            K("O5", "Why are rainforests called 'the lungs of the Earth'?", "they take in carbon dioxide and release oxygen", "they are big", "they are wet", "photosynthesis.")],
    "5.6": [K("O6", "In the opening text, what is wrong with the river?", "it's full of plastic", "it's dry", "it's too deep", "it's full of plastic."),
            K("O6", "Which word means “feel sorry about something you did or didn't do”?", "regret", "invest", "debate", "regret."),
            K("O6", "We use should have + past participle to …", "criticise or regret past actions", "talk about the future", "give orders", "We should have acted earlier."),
            K("O6", "We should have ___ earlier.", "acted", "act", "acting", "should have acted."),
            K("O6", "They shouldn't have ___ down the trees.", "cut", "cutted", "cutting", "shouldn't have cut."),
            K("O6", "They ___ to have done this years ago.", "ought", "should", "must", "ought to have."),
            K("O6", "Which sentence is correct?", "You should have brought a bag.", "You should of brought a bag.", "You should have bring a bag.", "should have + past participle.")],
    "5.7": [K("O7", "In the model account, where does the writer live?", "in Sa Pa", "in Hue", "in Can Tho", "Sa Pa."),
            K("O7", "Which word means “all the subjects taught at a school”?", "curriculum", "landscape", "account", "curriculum."),
            K("O7", "An informative account ends with …", "your opinion", "a joke", "a question", "I think …"),
            K("O7", "It's a region of mountains, rivers ___ tea hills.", "and", "or", "but", "a list of three."),
            K("O7", "We grow vegetables ___ as cabbages.", "such", "like", "so", "such as."),
            K("O7", "We collect rainwater ___ that we can water the garden.", "so", "such", "in", "so that."),
            K("O7", "Good writers vary …", "the length of their sentences", "the font", "the paper", "short and long sentences.")],
    "5.9": [K("O9", "In the opening speech, what did Ha use to do in the river?", "swim", "fish", "sail", "I used to swim in the river."),
            K("O9", "Which word means “promise seriously”?", "pledge", "campaign", "act", "pledge."),
            K("O9", "A rhetorical question is asked …", "to make people think", "to get information", "by the audience", "How can we …?"),
            K("O9", "I ask you to listen. I ask you ___ act.", "to", "for", "that", "repetition."),
            K("O9", "'Not tomorrow. Today.' uses …", "short sentences", "a long list", "rhyme", "short sentences."),
            K("O9", "'We don't need your hope. We need your help.' uses …", "contrast", "a question", "alliteration", "contrast."),
            K("O9", "How does Ha end the speech?", "with a question asking people to act", "with a song", "with a joke", "will you act now?")],
}

# ------------------------------------------------------------------ Unit Test
T32t = L("Track 32 · Costa Rica's energy", "An ecologist talks about Costa Rica's natural resources.", "cup:ge8/track32", [{"e": "💧", "t": "Water power"}, {"e": "🌍", "t": "Carbon-neutral"}])
T35t = L("Track 35 · Facts about water", "Two presenters talk about how we use water.", "cup:ge8/track35", [{"e": "🌊", "t": "Water"}, {"e": "🌾", "t": "Agriculture"}])
T33t = L("Track 33 · Trees and birds of Costa Rica", "The ecologist describes Costa Rica's national tree and a special bird.", "cup:ge8/track33", [{"e": "🌳", "t": "Guanacaste"}, {"e": "🐦", "t": "Motmot"}])
T36t = L("Track 36 · A radio debate", "Students and politicians discuss the environment.", "cup:ge8/track36", [{"e": "🎙️", "t": "Debate"}, {"e": "🌳", "t": "Forests"}])
LA1 = [MC("What is Costa Rica well known for?", "its use of natural resources and eco-friendly policies", ["its big cities", "its oil"], reason="it's well-known for its use of natural resources and its eco-friendly policies"),
       MC("When does Costa Rica want to have zero carbon emissions?", "by 2050", ["by 2030", "by 2100"], reason="to have zero carbon emissions by 2050"),
       MC("Why does Costa Rica have plenty of water for power?", "it is mountainous and has a lot of rain", ["it has many glaciers", "it buys water"], reason="a very mountainous country and a lot of rain"),
       C("Complete the summary. (2 marks)", "Costa Rica wants to be the world's first carbon-{0} country. Most of its energy comes from {1} sources.", ["neutral", "renewable"], "", "neutral / renewable", sk=LI)]
LA2 = [MC("About how much of the adult human body is water?", "60%", ["70%", "25%"], reason="about 60% of the adult human body is made up of water"),
       MC("How much water does the average person use a day?", "around 150 litres", ["25 litres", "1,000 litres"], reason="the average person in our country uses around 150 litres of water a day"),
       MC("Why do some countries not have enough water?", "little or no rainfall", ["too many rivers", "too much ice"], reason="due to little or no rainfall, and this leads to drought"),
       C("Complete the summary. (2 marks)", "Agriculture uses most fresh water for {0}. A long time without rain leads to {1}.", ["irrigation", "drought"], "", "irrigation / drought", sk=LI)]
LB1 = [MC("What is the national tree of Costa Rica?", "the guanacaste", ["the palm", "the oak"], reason="the national tree of Costa Rica is the guanacaste"),
       MC("What shape are the trees?", "mushroom-shaped", ["umbrella-shaped", "round"], reason="huge old mushroom-shaped reddish-brown trees"),
       MC("What is the motmot's tail shaped like?", "a badminton racket", ["a fan", "a leaf"], reason="a tail shaped like a badminton racket"),
       C("Complete the summary. (2 marks)", "The trees are also called Elephant-{0} Trees. Biodiversity is one of Costa Rica's greatest tourist {1}.", ["Ear", "attractions"], "", "Ear / attractions", sk=LI)]
LB2 = [MC("What was Jessica's TV programme about?", "rainforests disappearing", ["air quality", "renewable energy"], reason="a TV programme about the rainforests disappearing"),
       MC("Which country does Rafael give as an example?", "Costa Rica", ["Brazil", "Viet Nam"], reason="Look at Costa Rica, for example."),
       MC("What is Khaled concerned about?", "air quality", ["deforestation", "water"], reason="I'm concerned about air quality."),
       C("Complete the summary. (2 marks)", "The street outside Khaled's school is now a {0} street. Rafael wants more electricity from {1} sources.", ["pedestrian", "renewable"], "", "pedestrian / renewable", sk=LI)]
TXA = """The Floating Solar Farm
In 2019, a hydro-electric reservoir in central Viet Nam became home to something unusual: thousands of solar panels floating on the water.
The idea is simple. The reservoir was already being used to generate electricity from water. By adding solar panels on its surface, engineers could produce more power without using any extra land, which is scarce in the area.
There is another advantage. The panels cover part of the water, so that less of it evaporates in the hot sun. The water also keeps the panels cool, whereas panels on land can get very hot and work less well.
Experts believe that many more floating farms will be built in the future. 'We should have thought of this years ago,' says one engineer. 'It's one of the cleverest ideas in renewable energy.'"""
TXB = """The Mangrove Planters
On the coast of Ca Mau, a group of teenagers spends every Saturday morning in the mud. They are planting mangroves, small salt-loving trees that grow along the shore.
Mangroves are one of the most important natural resources on the coast. Their roots hold the soil together so that storms and waves cannot wash it away. They are also home to thousands of fish, crabs and birds.
In the past, many mangroves were cut down in order to make room for shrimp farms. 'People shouldn't have done that,' says Linh, 15. 'Now the sea is eating the land.'
Since the project started, the students have planted more than 20,000 trees. Although the work is hard, they say it makes sense: 'Every tree protects our homes.'"""
RA = [MC("Where are the solar panels?", "floating on a reservoir", ["on a school roof", "in a desert"], reason="thousands of solar panels floating on the water"),
      MC("Why is it useful to put panels on the water?", "no extra land is needed", ["water is cheaper than land", "the panels are easier to clean"], reason="without using any extra land"),
      MC("What else was the reservoir used for?", "generating hydro-electric power", ["fishing", "swimming"], reason="already being used to generate electricity from water"),
      MC("How do the panels help the water?", "less water evaporates", ["the water gets warmer", "fish can eat them"], reason="so that less of it evaporates in the hot sun"),
      MC("What do experts believe?", "many more floating farms will be built", ["the idea will fail", "all panels will be removed"], reason="many more floating farms will be built in the future"),
      F("In paragraph 2, which word means 'difficult to find; not enough'? Type it.", "scarce", "", "which is scarce in the area", sk=RD),
      C("Evidence (2 marks): do panels on land work as well as panels on water? Type yes or no, then copy the words that show it.", EV, ["no", "/panels on land can get very hot and work less well/i || panels on land can get very hot and work less well"], "", "no – “panels on land can get very hot and work less well”.", sk=RD),
      C("Evidence (2 marks): does the engineer regret not having the idea earlier? Type yes or no, then copy the words that show it.", EV, ["yes", "/we should have thought of this years ago/i || We should have thought of this years ago"], "", "yes – “We should have thought of this years ago”.", sk=RD)]
RB = [MC("When do the teenagers plant mangroves?", "every Saturday morning", ["every evening", "once a year"], reason="every Saturday morning"),
      MC("What are mangroves?", "small salt-loving trees", ["a kind of fish", "rice plants"], reason="small salt-loving trees that grow along the shore"),
      MC("How do mangroves protect the coast?", "their roots hold the soil together", ["they stop the rain", "they make the sea colder"], reason="Their roots hold the soil together"),
      MC("Why were many mangroves cut down?", "to make room for shrimp farms", ["to build hotels", "to make paper"], reason="in order to make room for shrimp farms"),
      MC("How many trees have the students planted?", "more than 20,000", ["about 2,000", "200"], reason="more than 20,000 trees"),
      F("In paragraph 3, Linh says people shouldn't have done what? Type two words: cut ___.", "down|them down|down mangroves", "", "cut down", sk=RD),
      C("Evidence (2 marks): are mangroves important for animals? Type yes or no, then copy the words that show it.", EV, ["yes", "/home to thousands of fish, crabs and birds/i || They are also home to thousands of fish, crabs and birds"], "", "yes – “home to thousands of fish, crabs and birds”.", sk=RD),
      C("Evidence (2 marks): is the work easy? Type yes or no, then copy the words that show it.", EV, ["no", "/although the work is hard/i || Although the work is hard"], "", "no – “Although the work is hard”.", sk=RD)]
GA = [F("Use of English: It's one of ___ most beautiful places.", "the", "", "the", sk=NP), F("Use of English: More turbines will ___ built. (be)", "be", "", "be", sk=FP),
      F("Use of English: Petrol cars will not be ___. (sell)", "sold", "", "sold", sk=FP), F("Use of English: It makes ___ to recycle.", "sense", "", "sense", sk=OE),
      F("Use of English: We need water in order ___ survive.", "to", "", "to", sk=CN), F("Use of English: Plants take ___ carbon dioxide.", "in", "", "in", sk=VP),
      F("Use of English: We should have ___ earlier. (act)", "acted", "", "acted", sk=SH), F("Use of English: We grow vegetables ___ as carrots.", "such", "", "such", sk=IA),
      F("Use of English: I ask you ___ act.", "to", "", "to", sk=SP),
      MC("Use of English: Choose the correct phrase.", "a small green bird", ["a green small bird", "a small bird green"], reason="size before colour")]
GB = [F("Use of English: There are thousands ___ species.", "of", "", "of", sk=NP), F("Use of English: Fossil fuels will be ___ out. (phase)", "phased", "", "phased", sk=FP),
      F("Use of English: I haven't got a ___.", "clue", "", "clue", sk=OE), F("Use of English: Turn off the tap so ___ you save water.", "that", "", "that", sk=CN),
      F("Use of English: ___ it rained, the river was low.", "Although", "", "Although", sk=CN), F("Use of English: Animals depend ___ the forest.", "on", "", "on", sk=VP),
      F("Use of English: They shouldn't have ___ the trees down. (cut)", "cut", "", "cut", sk=SH), F("Use of English: They ___ to have done it years ago.", "ought", "", "ought", sk=SH),
      F("Use of English: A question that needs no answer is a ___ question.", "rhetorical", "", "rhetorical", sk=SP),
      MC("Use of English: Choose the correct sentence.", "Although it was hot, we didn't swim.", ["Although it was hot, but we didn't swim.", "Although hot, but we didn't swim."], reason="no but after although")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE prediction about energy in the future. Use the future passive.",
            [("uses the future passive", "\\bwill (not )?be \\w+(ed|en|t|n)\\b"), ("talks about energy", "energy|electricity|solar|wind|power|fuel|car|coal|panel")],
            "More solar panels will be built in my city.", words=6, sent=(1, 1), o="O2", hint="… will be built / produced / used …")
    q28 = W("Q28 (2 marks). Write TWO sentences about water: one with whereas or although and one with so that or in order to.",
            [("contrast", "\\b(whereas|while|although)\\b"), ("purpose", "\\b(so that|in order to)\\b")],
            "Some regions have a lot of rain, whereas others are very dry. We collect rainwater so that we can water the garden.", words=14, sent=(2, 2), o="O4", hint="… whereas … · … so that …")
    q29 = W("Q29 (6 marks). Write an informative account (80–100 words) of how a natural resource is used at your school or in your area. Say where you live, describe the resource and give your opinion.",
            [("Content: says where you live", "\\b(i live in|my school is|my town|my city|my village)\\b"), ("Content: describes a natural resource", "water|sun|solar|wind|rain|forest|bamboo|river|soil"),
             ("Organisation: gives an opinion", "\\b(i think|in my opinion|i believe)\\b"), ("Organisation: uses paragraphs or clear order", "\\n|\\b(also|finally|first)\\b"),
             ("Language: uses connectives", "\\b(whereas|while|although|so that|in order to)\\b"), ("Language: gives examples", "\\b(such as|like|for example)\\b")],
            "I live in Hue, in central Viet Nam. It's a city of rivers, temples and green hills.\nThe sun is an important natural resource for my school. It is hot and sunny for most of the year, so our school has solar panels on the roof. They provide electricity for lights and fans, although we still need power from the city on cloudy days. We also collect rainwater so that we can water the garden.\nWe learn about renewable energy such as solar and wind power. I think it is important to use natural resources carefully.",
            words=70, sent=(5, 12), o="O7", hint="I live in … · … is important for my school … · although / so that · such as … · I think …")
    return [q27, q28, q29]


TESTS = {5: (paper((T32t, LA1), (T35t, LA2), TXA, RA, GA, writing_set()), paper((T33t, LB1), (T36t, LB2), TXB, RB, GB, writing_set()))}
