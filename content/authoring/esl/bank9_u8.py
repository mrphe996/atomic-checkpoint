# -*- coding: utf-8 -*-
"""Camday ESL Stage 9 · Unit 8 The environment: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE9 recordings (Tracks 46–50); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

AF, ES, MV, VI = "Adverbs of frequency", "Words for environmental science", "Multi-word verbs", "Verbs followed by the -ing form"
UF, NP, RP, PO = "Words for urban farming", "Complex noun phrases", "Writing a report", "Language in poetry"

# ================================================================== 8.1 adverbs of frequency (Track 46)
T46 = L("Track 46 · Let's talk about the weather", "An interviewer asks Anya about the weather where she lives.", "cup:ge9/track46",
        [{"e": "❄️", "t": "Winter"}, {"e": "⛈️", "t": "Storms"}, {"e": "🔥", "t": "Wildfires"}])
L81 = lis([MC("Listen to Track 46. How cold can it get at night in winter?", "minus 15", ["minus 5", "zero"], o="O1", skill=LI, reason="even minus 15 at night"),
           MC("Listen again. How often does it snow in the valleys?", "hardly ever", ["very often", "every day in winter"], o="O1", skill=AF, reason="it hardly ever snows"),
           MC("Listen again. When do thunderstorms happen most frequently?", "in July and August", ["in March and April", "in November"], o="O1", skill=AF, reason="They happen most frequently in July and August."),
           MC("Listen again. What was unusual about this spring?", "it was extremely wet", ["it snowed", "it was very cold"], o="O1", skill=LI, reason="this year it was extremely wet"),
           MC("Listen again. What has changed about wildfires?", "they have happened much more frequently", ["they have stopped", "they only happen in winter"], o="O1", skill=AF, reason="they've happened much more frequently in the last two or three years")], T46)
P81 = [F("Example: It hardly ever gets cold here.\nNow you: It ___ snows in Da Nang. (0% of the time)", "never", "", "never", sk=AF),
       F("It ___ ever snows in Da Nang. (almost never)", "hardly", "", "hardly ever", sk=AF), F("Typhoons happen most ___ in October.", "frequently|often", "", "most frequently", sk=AF),
       F("It rains more ___ now than in the past.", "often|frequently", "", "more often", sk=AF), F("We ___ have light showers in spring. (from time to time)", "occasionally|sometimes", "", "occasionally", sk=AF),
       F("Storms come more ___ than they did fifty years ago.", "often|frequently", "", "more often", sk=AF),
       F("Type the word: a report about the weather that is coming.", "forecast|a forecast", "f…", "forecast", sk="Vocabulary"),
       F("Heatwaves happen ___ frequently in May. (superlative)", "most", "", "most frequently", sk=AF), F("We ___ have snow here – maybe once in ten years. (rarely)", "rarely|hardly ever", "", "rarely", sk=AF),
       F("Expect ___ rain and strong winds tonight.", "heavy", "", "heavy rain", sk="Vocabulary"),
       F("Find the mistake. Type the whole sentence correctly: “It snows hardly ever here.”", "It hardly ever snows here", "", "adverb before the main verb", sk=AF, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Storms happen more frequent now.”", "Storms happen more frequently now|Storms happen more often now", "", "adverb, not adjective", sk=AF, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “It is cold often in January.”", "It is often cold in January", "", "after be", sk=AF, d="H"),
       F("Type the words: short times when the sun shines between clouds. (two words)", "sunny intervals", "s… i…", "sunny intervals", sk="Vocabulary"),
       F("Type the word: a storm with thunder and lightning.", "thunderstorm|a thunderstorm", "t…", "thunderstorm", sk="Vocabulary"),
       C("Complete the text.", "In my town, it {0} (0%) snows, and it {1} (almost never) gets below 15 °C. We {2} (from time to time) have strong winds in winter. Floods happen {3} (most + frequently) in October.",
         ["never", "hardly ever|rarely", "occasionally|sometimes", "most frequently|most often"], "adverbs of frequency", "never / hardly ever / occasionally / most frequently", sk=AF, d="H"),
       F("Practice: We are ___ late for school. (almost never)", "hardly ever|rarely", "", "after be", sk=AF),
       F("Write one sentence about the weather where you live with hardly ever or occasionally.", "/\\b(hardly ever|occasionally|rarely|sometimes|never)\\b/i", "It hardly ever …", "It hardly ever snows in my city.", sk=AF, d="H",
         ans="It hardly ever snows in my city."),
       F("Write one sentence with more often or most frequently.", "/\\b(more often|more frequently|most often|most frequently)\\b/i", "… happen more often …", "Floods happen more often now than in the past.", sk=AF, d="H",
         ans="Floods happen more often now than in the past."),
       W("Describe the weather in your town or city through the year (3–4 sentences). Use at least three adverbs of frequency, including one comparative or superlative form.",
         [("uses adverbs of frequency", "(\\b(never|hardly ever|rarely|occasionally|sometimes|often|frequently|usually|always)\\b[\\s\\S]*){3}"), ("uses a comparative or superlative form", "\\b(more often|more frequently|most often|most frequently)\\b")],
         "In Hanoi, it never snows, but it is sometimes cold in January. In summer, we often have thunderstorms in the afternoon. Heavy rain happens most frequently in August. My parents say heatwaves happen more often now than in the past.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: It ___ ever snows here.", "hardly", "", "hardly ever", sk=AF),
       F("Review: Typhoons happen most ___ in October.", "frequently|often", "", "most frequently", sk=AF),
       MC("Review: which sentence is correct?", "It is often windy in October.", ["It often is windy in October.", "It is windy often in October."], o="O1", skill=AF, reason="after be."),
       ]
BANK_81 = {"r": L81[:2] + P81[0:5], "p": L81[2:] + P81[5:16], "a": P81[16:19], "m": P81[19:]}

# ================================================================== 8.2 environmental science (light)
P82 = [F("A long time with no rain is a ___.", "drought", "", "drought", sk=ES), F("The gases around the Earth form the ___.", "atmosphere", "", "atmosphere", sk=ES),
       F("In hot weather, water ___ from rivers and lakes.", "evaporates", "", "evaporate", sk=ES), F("Type the word: several days of very hot weather.", "heatwave|a heatwave", "h…", "heatwave", sk="Vocabulary"),
       MC("What do greenhouse gases do?", "They trap heat in the atmosphere.", ["They cool the oceans.", "They stop rain."], o="O2", skill=ES, reason="trap heat"),
       MC("Why does warmer air cause heavier rain?", "It holds more moisture.", ["It is lighter.", "It moves more slowly."], o="O2", skill=ES, reason="more moisture"),
       F("Find the mistake. Type the whole sentence correctly: “Long drougths have become more common.”", "Long droughts have become more common", "", "spelling", sk=ES, d="H"),
       F("Write one sentence that explains a cause and an effect of climate change. Use so or as a result.", "/\\b(so|as a result|because|this means)\\b[\\s\\S]{5,}/i", "…, so …", "The sea is getting warmer, so more water evaporates.", sk=ES, d="H",
         ans="The sea is getting warmer, so more water evaporates.")]
BANK_82 = {"r": P82[:7], "p": P82[7:]}

# ================================================================== 8.3 multi-word verbs (Track 47)
T47 = L("Track 47 · I'm very concerned about ...", "Four teenagers talk about the environmental issues that worry them most.", "cup:ge9/track47",
        [{"e": "🗑️", "t": "Waste"}, {"e": "📱", "t": "Resources"}, {"e": "🌡️", "t": "Warming"}])
L83 = lis([MC("Listen to Track 47. What is Aisha most concerned about?", "waste", ["global warming", "energy"], o="O3", skill=LI, reason="I'm very concerned about waste"),
           MC("Listen again. What does Aisha say plastic is doing to fish?", "wiping them out", ["feeding them", "helping them to grow"], o="O3", skill=MV, reason="It's wiping out fish and other species"),
           MC("Listen again. What does Raashid say making new electronic appliances uses up?", "precious metals such as gold, silver and platinum", ["clean water", "old clothes"], o="O3", skill=MV, reason="we are using up precious metals such as gold, silver and platinum"),
           MC("Listen again. What does Sana say we need to do?", "call for action on reducing global warming", ["buy more clothes", "stop using phones"], o="O3", skill=MV, reason="We need to call for action on reducing global warming"),
           MC("Listen again. What is the world running out of, according to Vinesh?", "energy sources such as oil and coal", ["water", "space for rubbish"], o="O3", skill=MV, reason="the world is running out of energy sources such as oil and coal")], T47)
P83 = [F("Example: We need to cut down on plastic.\nNow you: We should cut ___ on sugar too.", "down", "", "cut down on", sk=MV),
       F("Don't throw ___ your old phone.", "away", "", "throw away", sk=MV), F("We're running ___ of time.", "out", "", "run out of", sk=MV),
       F("Making new phones uses ___ precious metals.", "up", "", "use up", sk=MV), F("Pollution can wipe ___ whole species.", "out", "", "wipe out", sk=MV),
       F("Students called ___ action on climate change.", "for", "", "call for", sk=MV),
       F("Type the word: able to continue without harming the environment.", "sustainable", "s…", "sustainable", sk="Vocabulary"),
       F("We should look ___ the things we have.", "after", "", "look after", sk=MV), F("My old jacket? I gave it to my cousin. I didn't throw it ___.", "away", "", "throw it away", sk=MV),
       F("We have run out ___ milk.", "of", "", "run out of", sk=MV),
       F("Find the mistake. Type the whole sentence correctly: “We need to cut down plastic.”", "We need to cut down on plastic", "", "cut down on", sk=MV, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Don't throw away it.”", "Don't throw it away|Do not throw it away", "", "pronoun in the middle", sk=MV, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “We are running out time.”", "We are running out of time|We're running out of time", "", "run out of", sk=MV, d="H"),
       F("Type the words: take care of. (two words)", "look after", "l… a…", "look after", sk="Vocabulary"),
       F("Type the words: destroy completely. (two words)", "wipe out", "w… o…", "wipe out", sk="Vocabulary"),
       C("Complete the text.", "Our school uses too much paper. We need to cut {0} on printing. Students often throw {1} paper that is only used on one side. If we don't change, we will use {2} our budget. Our eco-club has called {3} a recycling box in every classroom.",
         ["down", "away", "up", "for"], "multi-word verbs", "down / away / up / for", sk=MV, d="H"),
       F("Practice: Please turn ___ the lights when you leave.", "off", "", "turn off", sk=MV),
       F("Write one sentence with cut down on.", "/\\bcut(ting)? down on\\b/i", "We should cut down on …", "We should cut down on the plastic we use.", sk=MV, d="H",
         ans="We should cut down on the plastic we use."),
       F("Write one sentence with run out of or throw away.", "/\\b(run(ning)? out of|ran out of|throw(ing|s)? away|threw away|throw it away|throw them away)\\b/i", "We are running out of …", "We are running out of clean water in some places.", sk=MV, d="H",
         ans="We are running out of clean water in some places."),
       W("Which environmental issue worries you most? Explain why and say what we should do (3–4 sentences). Use at least three multi-word verbs.",
         [("uses multi-word verbs", "(\\b(cut down on|throw away|throw (it|them) away|run out of|running out of|use up|using up|wipe out|wiping out|call for|look after|turn off|clean up)\\b[\\s\\S]*){3}"),
          ("gives a reason", "\\b(because|so|that's why|this means)\\b")],
         "I'm most concerned about plastic in the sea, because it is wiping out fish and turtles. We throw away too many bottles and bags. We should cut down on single-use plastic and call for more recycling bins on our beaches.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: We need to cut down ___ plastic.", "on", "", "cut down on", sk=MV),
       F("Review: The world is running ___ of oil.", "out", "", "run out of", sk=MV),
       MC("Review: which sentence is correct?", "Don't throw it away – fix it!", ["Don't throw away it – fix it!", "Don't throw it out away – fix it!"], o="O3", skill=MV, reason="pronoun in the middle."),
       ]
BANK_83 = {"r": L83[:2] + P83[0:5], "p": L83[2:] + P83[5:16], "a": P83[16:19], "m": P83[19:]}

# ================================================================== 8.4 verbs + -ing (Track 48)
T48 = L("Track 48 · Zero waste", "Two young people share tips for reducing waste in their videos.", "cup:ge9/track48",
        [{"e": "🧼", "t": "Shampoo bar"}, {"e": "🪥", "t": "Bamboo"}, {"e": "♻️", "t": "Tips"}])
L84 = lis([MC("Listen to Track 48. What does the young woman suggest instead of liquid shampoo?", "a shampoo bar", ["no shampoo", "shampoo in a glass bottle"], o="O4", skill=VI, reason="have you considered trying a shampoo bar?"),
           MC("Listen again. How long can a plastic toothbrush take to decompose?", "up to 500 years", ["five years", "fifty days"], o="O4", skill=LI, reason="it can take up to 500 years for a plastic toothbrush to decompose"),
           MC("Listen again. What comes in a cardboard container?", "deodorant", ["toothpaste", "shampoo"], o="O4", skill=LI, reason="I've started buying deodorant that comes in a cardboard container"),
           MC("Listen again. What is the young man's first tip?", "start talking to your parents about the environment", ["buy a new bag", "stop eating fruit"], o="O4", skill=VI, reason="Start talking to your parents"),
           MC("Listen again. What should you keep in the fridge?", "a reusable water bottle", ["your compost", "plastic bags"], o="O4", skill=LI, reason="Keep a reusable water bottle full of water in the fridge")], T48)
P84 = [F("Example: Avoid buying single-use plastic.\nNow you: Avoid ___ plastic bags. (use)", "using", "", "avoid + -ing", sk=VI),
       F("Have you considered ___ a bamboo toothbrush? (try)", "trying", "", "consider + -ing", sk=VI), F("We gave up ___ plastic bags. (use)", "using", "", "give up + -ing", sk=VI),
       F("My brother suggested ___ our own juice. (make)", "making", "", "suggest + -ing", sk=VI), F("Keep ___ your fruit peelings. (compost)", "composting", "", "keep + -ing", sk=VI),
       F("I can't imagine ___ without a fridge. (live)", "living", "", "imagine + -ing", sk=VI),
       F("Type the word: can be used again.", "reusable", "r…", "reusable", sk="Vocabulary"),
       F("We discussed ___ waste with our families. (reduce)", "reducing", "", "discuss + -ing", sk=VI), F("I don't feel like ___ out today. (go)", "going", "", "feel like + -ing", sk=VI),
       F("She mentioned ___ a cardboard box instead. (use)", "using", "", "mention + -ing", sk=VI),
       F("Find the mistake. Type the whole sentence correctly: “Avoid to buy packaged food.”", "Avoid buying packaged food", "", "avoid + -ing", sk=VI, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Have you considered to try a shampoo bar?”", "Have you considered trying a shampoo bar", "", "consider + -ing", sk=VI, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He suggested to make our own soap.”", "He suggested making our own soap", "", "suggest + -ing", sk=VI, d="H"),
       F("Type the word: can break down naturally.", "biodegradable", "b…", "biodegradable", sk="Vocabulary"),
       F("Type the word: slowly break down naturally.", "decompose", "d…", "decompose", sk="Vocabulary"),
       C("Complete the tips.", "Avoid {0} (buy) water in plastic bottles. Consider {1} (carry) your own bottle. Keep {2} (sort) your rubbish into paper, plastic and food. And never give up {3} (try)!",
         ["buying", "carrying", "sorting", "trying"], "verbs + -ing", "buying / carrying / sorting / trying", sk=VI, d="H"),
       F("Practice: We spent the afternoon ___ the beach. (clean)", "cleaning", "", "spend time + -ing", sk=VI),
       F("Write one tip with Avoid + -ing.", "/^avoid \\w+ing\\b/i", "Avoid …ing …", "Avoid buying fruit in plastic boxes.", sk=VI, d="H",
         ans="Avoid buying fruit in plastic boxes."),
       F("Write one sentence with suggest, consider or give up + -ing.", "/\\b(suggest(ed|s)?|consider(ed|s)?|gave up|give up|given up) \\w+ing\\b/i", "I suggest …ing …", "I suggest taking a reusable bag to the market.", sk=VI, d="H",
         ans="I suggest taking a reusable bag to the market."),
       W("Give three tips for reducing waste at home (3–4 sentences). Use at least three verbs followed by the -ing form.",
         [("uses verbs + -ing", "(\\b(avoid|consider|keep|give up|stop|start|suggest|try|imagine|discuss|spend time)\\w* \\w+ing\\b[\\s\\S]*){3}"), ("gives tips", "\\b(you|we|your)\\b")],
         "First, avoid buying drinks in plastic bottles. Instead, consider carrying your own water bottle. You should also keep composting your fruit peelings. Finally, try asking the shops near you to use paper bags.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: Avoid ___ single-use plastic. (buy)", "buying", "", "avoid + -ing", sk=VI),
       F("Review: Have you considered ___ a shampoo bar? (try)", "trying", "", "consider + -ing", sk=VI),
       MC("Review: which sentence is correct?", "We gave up using plastic straws.", ["We gave up to use plastic straws.", "We gave up use plastic straws."], o="O4", skill=VI, reason="give up + -ing."),
       ]
BANK_84 = {"r": L84[:2] + P84[0:5], "p": L84[2:] + P84[5:16], "a": P84[16:19], "m": P84[19:]}

# ================================================================== 8.5 urban farming (light)
P85 = [F("Growing plants in water without soil is ___.", "hydroponics", "", "hydroponics", sk=UF), F("Plants need light, water and ___.", "nutrients", "", "nutrients", sk=UF),
       F("A person who buys food is a ___.", "consumer", "", "consumer", sk=UF), F("Type the word: a chemical that kills insects on plants.", "pesticide|a pesticide", "p…", "pesticide", sk="Vocabulary"),
       MC("Which is an advantage of growing food in the city?", "The supply chain is shorter.", ["It needs no work.", "It uses more pesticides."], o="O5", skill=UF, reason="food travels less"),
       MC("Which is a disadvantage of the school garden?", "It needs work every day.", ["It makes classrooms hotter.", "It uses a lot of pesticides."], o="O5", skill=UF, reason="from the article"),
       F("Find the mistake. Type the whole sentence correctly: “Plants receive all the nutriants they need.”", "Plants receive all the nutrients they need", "", "spelling", sk=UF, d="H"),
       F("Write one sentence about an advantage or a disadvantage of urban farming.", "/\\b(advantage|disadvantage|good|problem|benefit|because)\\b[\\s\\S]{5,}/i", "One advantage is that …", "One advantage is that the food does not travel far.", sk=UF, d="H",
         ans="One advantage is that the food does not travel far.")]
BANK_85 = {"r": P85[:7], "p": P85[7:]}

# ================================================================== 8.6 complex noun phrases (Track 49)
T49 = L("Track 49 · The air we breathe", "Sania helps her brother Nieran prepare for a class discussion about sustainable cities.", "cup:ge9/track49",
        [{"e": "🚌", "t": "Transport"}, {"e": "🌳", "t": "Trees"}, {"e": "🏙️", "t": "Cities"}])
L86 = lis([MC("Listen to Track 49. What is Nieran's class discussion about?", "making cities sustainable for the future", ["saving water at home", "electric bikes"], o="O6", skill=LI, reason="It's about making cities sustainable for the future."),
           MC("Listen again. Why should all vehicles be electric?", "to avoid burning fossil fuels and improve air quality", ["to make them faster", "to make them cheaper"], o="O6", skill=NP, reason="To avoid burning fossil fuels … and to improve air quality"),
           MC("Listen again. Why does Sania suggest good public transport systems?", "so that people don't need to use their cars", ["so that people can travel abroad", "because buses are fun"], o="O6", skill=NP, reason="So that people don't need to use their cars in the city."),
           MC("Listen again. By how much can trees cool cities?", "between 2 and 8 degrees", ["by 20 degrees", "by half a degree"], o="O6", skill=LI, reason="trees can cool cities by between 2 and 8 degrees"),
           MC("Listen again. What is 'nature deficit disorder'?", "when people lose touch with the natural world", ["a disease of trees", "a kind of pollution"], o="O6", skill=NP, reason="people spend so much time indoors that they lose touch with the natural world")], T49)
P86 = [F("Example: Streets where cars aren't allowed are safer.\nNow you: Parks ___ children can play are important.", "where", "", "relative clause", sk=NP),
       F("The trees along the river ___ to cool the city.", "help", "", "plural head noun", sk=NP), F("Clean air outside schools ___ important.", "is", "", "singular head noun", sk=NP),
       F("A lot ___ parents drive their children to school.", "of", "", "quantifier", sk=NP), F("The plan ___ we wrote was accepted.", "that|which", "", "relative clause", sk=NP),
       F("Buses that run on electricity ___ no emissions.", "produce", "", "plural head noun", sk=NP),
       F("Type the word: gases sent into the air.", "emissions", "e…", "emissions", sk="Vocabulary"),
       F("The solar panels on our school roof ___ electricity.", "produce|make", "", "plural head noun", sk=NP), F("Contact with nature ___ good for our health.", "is", "", "singular head noun", sk=NP),
       F("A city ___ many trees is cooler in summer.", "with", "", "prepositional phrase", sk=NP),
       F("Find the mistake. Type the whole sentence correctly: “The trees in our street helps to clean the air.”", "The trees in our street help to clean the air", "", "plural head noun", sk=NP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Pollution from cars are a big problem.”", "Pollution from cars is a big problem", "", "singular head noun", sk=NP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Streets which cars aren't allowed are quieter.”", "Streets where cars aren't allowed are quieter|Streets where cars are not allowed are quieter", "", "where for places", sk=NP, d="H"),
       F("Type the words: how clean the air is. (two words)", "air quality", "a… q…", "air quality", sk="Vocabulary"),
       F("Type the words: energy from the sun, wind or water. (two words)", "renewable energy", "r… e…", "renewable energy", sk="Vocabulary"),
       C("Complete the text.", "A city {0} people want to live needs clean air. The electric buses in our city {1} quiet. Bicycle lanes {2} are separated from cars make cycling safer. The park near my house {3} full of trees.",
         ["where", "are", "that|which", "is"], "complex noun phrases", "where / are / that / is", sk=NP, d="H"),
       F("Practice: The children in my class ___ to school by bike. (go – present simple)", "go", "", "plural head noun", sk=NP),
       F("Write one sentence that begins with a complex noun phrase with where, for example 'A city where …'.", "/^(a|the|any)? ?\\w+ (where|that|which) [\\s\\S]{5,}\\b(is|are|has|have|needs?|makes?|helps?)\\b/i", "A city where … is …", "A city where everyone can cycle safely is a healthier city.", sk=NP, d="H",
         ans="A city where everyone can cycle safely is a healthier city."),
       F("Write one sentence with a noun phrase that has a prepositional phrase, for example 'The trees along …'.", "/^the \\w+ (in|on|along|near|outside|from|with|of) [\\s\\S]{3,}\\b(is|are|was|were|help|helps|make|makes|give|gives)\\b/i", "The trees along … help …", "The trees along our street help to keep it cool.", sk=NP, d="H",
         ans="The trees along our street help to keep it cool."),
       W("Describe your idea for a greener street or neighbourhood (3–4 sentences). Use at least two complex noun phrases (with where / that / which, or with a preposition).",
         [("uses a relative clause in a noun phrase", "\\b\\w+ (where|that|which) \\w+"), ("uses a prepositional phrase", "\\b(along|outside|near|in front of|on the|around) \\w+")],
         "I would like a street where children can play safely. The cars that use it now could park outside the town centre. A row of trees along the pavement would give us shade. Small gardens in front of every house would make the street beautiful.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: The trees along the river ___ the city cool. (keep)", "keep", "", "plural head noun", sk=NP),
       F("Review: Clean air in cities ___ important.", "is", "", "singular head noun", sk=NP),
       MC("Review: which sentence is correct?", "Streets where cars aren't allowed are safer.", ["Streets where cars aren't allowed is safer.", "Streets which cars aren't allowed are safer."], o="O6", skill=NP, reason="where + plural verb."),
       ]
BANK_86 = {"r": L86[:2] + P86[0:5], "p": L86[2:] + P86[5:16], "a": P86[16:19], "m": P86[19:]}

# ================================================================== 8.7 report (light)
P87 = [F("The title of a news report is the ___.", "headline", "", "headline", sk=RP), F("Words under a photo are a ___.", "caption", "", "caption", sk=RP),
       F("Thousands of trees ___ blown down.", "were", "", "passive", sk=RP), F("Type the word: earth and rocks falling down a hill.", "landslide|a landslide", "l…", "landslide", sk="Vocabulary"),
       MC("What style should a report have?", "formal and factual", ["chatty and funny", "like a poem"], o="O7", skill=RP, reason="formal, factual style"),
       MC("Why does a report include a quotation?", "to show what real people experienced", ["to make it longer", "to show the writer's opinion"], o="O7", skill=RP, reason="real voices"),
       F("Find the mistake. Type the whole sentence correctly: “Many homes was destroyed by the storm.”", "Many homes were destroyed by the storm", "", "plural passive", sk=RP, d="H"),
       F("Write a headline for a report about a flood in your area.", "/\\b(flood|floods|flooding|rain|storm|water|river)\\b/i", "Floods …", "Floods hit the Mekong Delta after record rain", sk=RP, d="H",
         ans="Floods hit the Mekong Delta after record rain")]
BANK_87 = {"r": P87[:7], "p": P87[7:]}

# ================================================================== 8.9 poetry (Track 50, light)
T50 = L("Track 50 · Poetry: a poem to the Earth", "You will hear a poem in which a writer speaks directly to the Earth.", "cup:ge9/track50",
        [{"e": "🌍", "t": "Earth"}, {"e": "🌧️", "t": "Rain"}, {"e": "🏡", "t": "Stay home"}])
L89 = lis([MC("Listen to Track 50. Who does the poet speak to?", "the Earth", ["her children", "a doctor"], o="O9", skill=PO, reason="the poem is spoken to Papatuanuku, Mother Earth"),
           MC("Listen again. Which word is repeated many times in the middle of the poem?", "time", ["water", "money"], o="O9", skill=PO, reason="Time to return. Time to remember. Time to listen …"),
           MC("Listen again. What is falling at last, in the middle of the poem?", "rain", ["snow", "leaves"], o="O9", skill=LI, reason="Finally, it's raining!")], T50)
P89 = [F("River, ___ remember everything. (direct address)", "you", "", "direct address", sk=PO), F("Saying 'the river remembers' is an example of ___.", "personification", "", "personification", sk=PO),
       F("'We will listen. We will learn.' uses ___.", "repetition", "", "repetition", sk=PO), F("Type the word: a group of lines in a poem.", "verse|a verse", "v…", "verse", sk="Vocabulary"),
       W("Write a short poem (6–10 lines) to something in nature – a tree, the sea, a mountain or the sky. Speak to it directly as 'you', use repetition at least once and include one image.",
         [("speaks directly to it", "\\byou(r)?\\b"), ("uses repetition", "\\b(\\w+ \\w+)\\b[\\s\\S]+\\b\\1\\b")],
         "Old tree, you have watched our street for a hundred years.\nYou gave shade to my grandmother.\nYou gave shade to me.\nYour leaves are green hands that wave at the morning.\nWe cut your branches and forgot to say thank you.\nSo today we say it: thank you, old tree.\nPlease stay. Please stay.\nWe will look after you.",
         words=40, sent=(6, 12), sk="Writing", d="VH")]
BANK_89 = {"r": L89 + P89[:4], "p": P89[4:]}

BANK = {"8.1": BANK_81, "8.2": BANK_82, "8.3": BANK_83, "8.4": BANK_84, "8.5": BANK_85, "8.6": BANK_86, "8.7": BANK_87, "8.9": BANK_89}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 9, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "8.1": R("Student blog", "Read about the weather on the coast and notice adverbs of frequency.", "Lesson 8.1 (LB pp. 166–167)", "What is the weather like where you live?",
             [["coast", "the land next to the sea"], ["freezing", "very cold"], ["board", "a long, flat piece of wood"], ["clean up", "make a place clean and tidy again"]],
             "As you read, find how often each kind of weather happens.",
             MC("What is the blog about?", "the weather in Da Nang through the year", ["a holiday in the mountains", "how to forecast the weather"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("How cold does it get in January?", "about 18 °C", ["below zero", "30 °C"], o="O1", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about the grandmother's memories?", 4, 5, "Paragraph 4.", o="O1"),
              ev(MC("When does the rainy season start?", "in September", ["in January", "in May"], o="O1", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What did people do after the typhoon?", "cleaned up the street together", ["went on holiday", "bought new houses"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “The answer is: ___ ever.” Type one word.", "hardly", "", "hardly ever", sk=AF),
              F("Paragraph 3: “Typhoons happen most ___ in October.” Type one word.", "frequently", "", "most frequently", sk=AF)],
             W2("Read to write: write two sentences about the weather in your town. Use two adverbs of frequency.", [("uses adverbs of frequency", "(\\b(never|hardly ever|rarely|occasionally|sometimes|often|frequently|usually|always)\\b[\\s\\S]*){2}"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "In my town, it never snows. We often have heavy rain in August.")),
    "8.2": R("Science blog", "Read about extreme weather in the Mekong Delta and learn words for environmental science.", "Lesson 8.2 (LB pp. 168–169)", "Is the weather becoming more extreme?",
             [["delta", "flat land where a river divides before the sea"], ["inland", "away from the sea"], ["damage", "harm something"], ["adapt", "change to suit a new situation"]],
             "As you read, find two causes and two effects.",
             MC("What is the blog about?", "extreme weather in the Mekong Delta and its causes", ["a trip down the Mekong", "how to grow rice"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("What happens to the river during a drought?", "it carries less fresh water", ["it floods", "it becomes warmer"], o="O2", skill=ES, reason="Paragraph 2."), 2),
              EVQ("Which paragraph explains why this is happening?", 4, 5, "Paragraph 4.", o="O2"),
              ev(MC("What does warmer air hold?", "more moisture", ["less heat", "more salt"], o="O2", skill=ES, reason="Paragraph 3."), 3),
              ev(MC("What do some farmers raise instead of rice?", "shrimps", ["cows", "chickens"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “long ___ have become more common”. Type one word.", "droughts", "", "drought", sk=ES),
              F("Paragraph 4: “greenhouse gases … trap heat in the ___”. Type one word.", "atmosphere", "", "atmosphere", sk=ES)],
             W2("Read to write: write two sentences about a cause and an effect of extreme weather. Use so or as a result.", [("uses cause and effect", "\\b(so|as a result|because|this means)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "The sea is getting warmer. As a result, typhoons are becoming stronger.")),
    "8.3": R("News story", "Read about a repair café and notice multi-word verbs connected with the environment.", "Lesson 8.3 (LB pp. 170–171)", "Do you repair things or throw them away?",
             [["workshop", "a room where people make or fix things"], ["retired", "no longer working because of age"], ["tailor", "a person who makes and repairs clothes"], ["landfill", "a place where rubbish is buried"]],
             "As you read, find what the Repair Café wants people to do.",
             MC("What is the story about?", "a café where volunteers help people fix broken things", ["a new restaurant", "a shop that sells radios"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("How much does a repair cost?", "nothing", ["a lot", "half the price of a new item"], o="O3", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the volunteers?", 3, 5, "Paragraph 3.", o="O3"),
              ev(MC("How old is Mai Anh?", "24", ["15", "40"], o="O3", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("What did Duy mend?", "his grandmother's radio", ["his bicycle", "a fan"], o="O3", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “People ___ away so many things”. Type one word.", "throw", "", "throw away", sk=MV),
              F("Paragraph 4: “encourage people to cut ___ on buying new things”. Type one word.", "down", "", "cut down on", sk=MV)],
             W2("Read to write: write two sentences about how your family could reduce waste. Use two multi-word verbs.", [("uses multi-word verbs", "\\b(cut down on|throw away|throw (it|them) away|run out of|use up|look after|give away|fix up)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "We could cut down on buying new clothes. We should also look after our old things and repair them.")),
    "8.4": R("Student diary", "Read a diary about a plastic-free month and notice verbs followed by the -ing form.", "Lesson 8.4 (LB pp. 172–173)", "Could you live without plastic for a month?",
             [["challenge", "invite someone to try something difficult"], ["mind", "be unhappy about something"], ["messy", "dirty and untidy"], ["habit", "something you do regularly"]],
             "As you read, find three changes the family made.",
             MC("What is the diary about?", "a family that tried to live without single-use plastic", ["a school trip to a market", "how to make soap"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("Who decided to join the writer in the challenge?", "Mum", ["the fish seller", "Grandma only"], o="O4", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about composting?", 4, 5, "Paragraph 4.", o="O4"),
              ev(MC("What has the little brother given up?", "asking for crisps", ["eating fruit", "going to school"], o="O4", skill=VI, reason="Paragraph 3."), 3),
              ev(MC("How often do they empty the bin now?", "once a week", ["every day", "every two days"], o="O4", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “We avoided ___ anything in plastic packaging”. Type one word.", "buying", "", "avoid + -ing", sk=VI),
              F("Paragraph 3: “Dad suggested ___ our own soap”. Type one word.", "making", "", "suggest + -ing", sk=VI)],
             W2("Read to write: give two tips for a plastic-free month. Use verbs + -ing.", [("uses verbs + -ing", "\\b(avoid|consider|keep|give up|stop|start|suggest|try)\\w* \\w+ing\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Avoid buying drinks in plastic bottles. Try taking your own box to the market.")),
    "8.5": R("School magazine", "Read about a rooftop garden and learn words about urban farming.", "Lesson 8.5 (LB pp. 174–175)", "Could your school grow its own food?",
             [["lettuce", "a green vegetable used in salads"], ["morning glory", "a green leafy vegetable, rau muong"], ["canteen", "a place where students eat at school"], ["worth it", "good enough to justify the effort"]],
             "As you read, find two advantages and two disadvantages.",
             MC("What is the article about?", "a garden on a school roof", ["a farm in the countryside", "a cooking club"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("What do students grow?", "lettuce, morning glory, herbs and tomatoes", ["rice and coffee", "apples and oranges"], o="O5", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the disadvantages?", 5, 5, "Paragraph 5.", o="O5"),
              ev(MC("Who enjoys removing insects?", "the youngest students", ["Mr Tam", "the canteen staff"], o="O5", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("How long does it take food to get from the roof to the kitchen?", "two minutes", ["two hours", "two days"], o="O5", skill=UF, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “Others grow using ___”. Type one word.", "hydroponics", "", "hydroponics", sk=UF),
              F("Paragraph 4: “The supply ___ could not be shorter”. Type one word.", "chain", "", "supply chain", sk=UF)],
             W2("Read to write: write one advantage and one disadvantage of a rooftop garden.", [("gives an advantage", "\\b(advantage|good|benefit|helps?)\\b"), ("gives a disadvantage", "\\b(disadvantage|problem|expensive|difficult|but|however)\\b")],
                "One advantage is that students eat fresh vegetables. However, the garden needs a lot of work.")),
    "8.6": R("Class proposal", "Read a class proposal for a school street and notice complex noun phrases.", "Lesson 8.6 (LB pp. 176–177)", "How could the street outside your school be safer?",
             [["petrol", "fuel for cars and motorbikes"], ["sensor", "a device that measures something"], ["limit", "the highest amount allowed"], ["council", "the group that runs a town or district"]],
             "As you read, find the evidence the class collected.",
             MC("What is the proposal about?", "closing the street outside a school to traffic at certain times", ["building a new car park", "moving the school"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("When does the street fill with traffic?", "at seven o'clock in the morning", ["at midnight", "at lunchtime"], o="O6", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes how the class measured the air quality?", 3, 5, "Paragraph 3.", o="O6"),
              ev(MC("Who would be allowed in the school street?", "bicycles and people on foot", ["only buses", "everyone"], o="O6", skill=NP, reason="Paragraph 2."), 2),
              ev(MC("How long will the council try the school street?", "three months", ["one week", "one year"], o="O6", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “would become a pedestrianised ___”. Type one word.", "zone", "", "pedestrianised zone", sk=NP),
              F("Paragraph 4: “Cities ___ have tried school streets report cleaner air”. Type one word.", "that", "", "relative clause", sk=NP)],
             W2("Read to write: describe your ideal street in two sentences. Use a noun phrase with where or that.", [("uses where / that / which", "\\b\\w+ (where|that|which) \\w+"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "My ideal street is a street where children can play. The trees that grow along it give everyone shade.")),
    "8.7": R("Report (model)", "Read a report about a typhoon and notice how it is organised.", "Lesson 8.7 (LB pp. 178–179)", "Have you ever experienced a big storm?",
             [["decade", "ten years"], ["torn off", "pulled off violently"], ["collapse", "fall down suddenly"], ["resident", "a person who lives in a place"]],
             "As you read, notice the sub-heading for each paragraph.",
             MC("What is the report about?", "a typhoon in northern Viet Nam", ["a heatwave in the south", "an earthquake"], o="O7", skill=RD, reason="The whole text."),
             [ev(MC("Where did the typhoon reach the coast?", "Quang Ninh and Hai Phong", ["Da Nang", "Ho Chi Minh City"], o="O7", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes how people helped?", 4, 5, "Paragraph 4.", o="O7"),
              ev(MC("What happened to roofs?", "they were torn off", ["they were painted", "they were repaired"], o="O7", skill=RP, reason="Paragraph 2."), 2),
              ev(MC("What happened to rivers in the north?", "they rose to dangerous levels", ["they dried up", "they froze"], o="O7", skill=RP, reason="Paragraph 3.") , 3)],
             [F("Paragraph 2: “thousands of trees were ___ down”. Type one word.", "blown", "", "passive", sk=RP),
              F("Paragraph 5: “It took weeks to ___ electricity”. Type one word.", "restore", "", "restore", sk=RP)],
             W2("Read to write: write a headline and the first sentence of a report about a storm.", [("mentions the weather", "\\b(storm|typhoon|rain|wind|flood)\\b"), ("writes two sentences", "[.!?\\n][\\s\\S]*[.!?]")],
                "Storm hits the coast.\nOn Monday night, a strong storm hit the coast of Quang Ngai.")),
    "8.9": R("Poem", "Read a poem written to a river and notice how poets use repetition, personification and direct address.", "Lesson 8.9 (LB pp. 182–185)", "Can we speak to nature?",
             [["banks", "the land along the sides of a river"], ["progress", "development towards something better"], ["brown", "the colour of mud"], ["kindly", "in a kind way"]],
             "As you read, find lines where the river is described like a person.",
             MC("Who is the poem spoken to?", "a river", ["the moon", "a grandmother"], o="O9", skill=PO, reason="The whole text."),
             [ev(MC("What did people fill the river's banks with?", "plastic bags and broken things", ["flowers", "boats"], o="O9", skill=RD, reason="Verse 2."), 2),
              EVQ("Which verse contains the promises 'We will …'?", 4, 5, "Verse 4.", o="O9"),
              ev(MC("What colour is the river's water now?", "brown", ["blue", "green"], o="O9", skill=RD, reason="Verse 3."), 3),
              ev(MC("What do the speakers hope children will do?", "swim in the river again", ["leave the town", "forget the river"], o="O9", skill=PO, reason="Verse 5."), 5)],
             [F("Verse 1: “River, you ___ everything.” Type one word.", "remember", "", "personification", sk=PO),
              F("Verse 4: “So we will ___. We will learn.” Type one word.", "listen", "", "repetition", sk=PO)],
             W2("Read to write: write two lines of a poem to the sea. Speak to it as 'you'.", [("speaks to the sea as you", "\\byou(r)?\\b"), ("writes two lines", "[.!?\\n][\\s\\S]*[.!?]")],
                "Sea, you are older than our grandparents' stories.\nYou wash the sand clean every morning.")),
}

STOPS = {
    "8.1": [K("O1", "In the blog, when do typhoons happen most frequently?", "in October", "in January", "in May", "October."),
            K("O1", "Which words mean “short times when the sun shines between clouds”?", "sunny intervals", "clear skies", "light showers", "sunny intervals."),
            K("O1", "Adverbs of frequency go …", "before the main verb and after be", "at the end of every sentence", "before be", "position."),
            K("O1", "It ___ ever snows in Da Nang.", "hardly", "hard", "hardy", "hardly ever."),
            K("O1", "Typhoons happen most ___ in October.", "frequently", "frequent", "frequence", "adverb."),
            K("O1", "It rains more ___ now than in the past.", "often", "oftenly", "offen", "more often."),
            K("O1", "Which sentence is correct?", "It is often windy in October.", "It often is windy in October.", "It is windy often in October.", "after be.")],
    "8.2": [K("O2", "In the blog, what do some farmers raise instead of rice?", "shrimps", "cows", "chickens", "shrimps."),
            K("O2", "Which word means “a long time with no rain”?", "drought", "flood", "heatwave", "drought."),
            K("O2", "Greenhouse gases …", "trap heat in the atmosphere", "cool the Earth", "stop rain", "trap heat."),
            K("O2", "In hot weather, water ___ from lakes.", "evaporates", "evaporate", "evaporating", "evaporates."),
            K("O2", "Warm air holds more ___.", "moisture", "sunlight", "wind", "moisture."),
            K("O2", "A strong tropical storm in Asia is a ___.", "typhoon", "drought", "heatwave", "typhoon."),
            K("O2", "What happens when the river carries less fresh water?", "salty water moves inland", "the rice grows faster", "there are more floods", "salt water.")],
    "8.3": [K("O3", "In the story, who set up the Repair Café?", "Mai Anh, an engineer", "Duy, a student", "a tailor", "Mai Anh."),
            K("O3", "Which words mean “reduce the amount of something”?", "cut down on", "run out of", "throw away", "cut down on."),
            K("O3", "A multi-word verb is …", "a verb plus one or two small words", "two verbs together", "a noun and a verb", "verb + particle."),
            K("O3", "We need to cut ___ on plastic.", "down", "off", "out", "cut down on."),
            K("O3", "We're running ___ of time.", "out", "off", "away", "run out of."),
            K("O3", "Students called ___ action.", "for", "on", "at", "call for."),
            K("O3", "Which sentence is correct?", "Don't throw it away.", "Don't throw away it.", "Don't throw it out away.", "pronoun in the middle.")],
    "8.4": [K("O4", "In the diary, what did Dad suggest?", "making their own soap", "buying crisps", "giving up", "soap."),
            K("O4", "Which word means “can be used again”?", "reusable", "single-use", "biodegradable", "reusable."),
            K("O4", "Avoid, consider and suggest are followed by …", "the -ing form", "to + infinitive", "the past participle", "-ing."),
            K("O4", "Avoid ___ single-use plastic.", "buying", "to buy", "buy", "-ing."),
            K("O4", "Have you considered ___ a shampoo bar?", "trying", "to try", "try", "-ing."),
            K("O4", "We gave up ___ plastic bags.", "using", "to use", "use", "-ing."),
            K("O4", "How often do they empty the bin now?", "once a week", "every day", "every two days", "once a week.")],
    "8.5": [K("O5", "In the article, where are the vegetables used?", "in the school canteen", "at a market", "at home", "canteen."),
            K("O5", "Which word means “growing plants in water, without soil”?", "hydroponics", "pesticide", "plot", "hydroponics."),
            K("O5", "Urban farming means farming …", "in a city", "in the mountains", "at sea", "city."),
            K("O5", "Plants need light, water and ___.", "nutrients", "pesticides", "plastic", "nutrients."),
            K("O5", "A person who buys food is a ___.", "consumer", "farmer", "producer", "consumer."),
            K("O5", "A small piece of land for vegetables is a ___.", "plot", "plate", "plan", "plot."),
            K("O5", "Why are no pesticides used?", "the garden is carefully looked after", "pesticides are too cheap", "there are no insects", "looked after.")],
    "8.6": [K("O6", "In the proposal, how did the class measure the air quality?", "with a sensor", "by asking parents", "by counting cars", "sensor."),
            K("O6", "Which words mean “how clean the air is”?", "air quality", "emissions", "renewable energy", "air quality."),
            K("O6", "In a noun phrase, the verb agrees with …", "the head noun", "the last word", "the first adjective", "head noun."),
            K("O6", "Streets ___ cars aren't allowed are safer.", "where", "which", "what", "where."),
            K("O6", "The trees along the river ___ to cool the city.", "help", "helps", "helping", "plural."),
            K("O6", "Clean air outside schools ___ important.", "is", "are", "be", "singular."),
            K("O6", "Which sentence is correct?", "Pollution from cars is a big problem.", "Pollution from cars are a big problem.", "Pollution from cars be a big problem.", "head noun: pollution.")],
    "8.7": [K("O7", "In the report, what collapsed in Phu Tho?", "a bridge", "a school", "a dam", "bridge."),
            K("O7", "Which word means “words under a photo”?", "caption", "headline", "sub-heading", "caption."),
            K("O7", "A report about the weather is usually …", "formal and factual", "funny", "written as a poem", "formal."),
            K("O7", "Thousands of trees ___ blown down.", "were", "was", "are", "passive."),
            K("O7", "Earth and rocks falling down a hill is a ___.", "landslide", "flood", "drought", "landslide."),
            K("O7", "It took weeks to ___ electricity.", "restore", "destroy", "remove", "restore."),
            K("O7", "Which is a good report headline?", "Typhoon Yagi hits the north", "My weekend", "Hello readers!", "headline.")],
    "8.9": [K("O9", "In the poem, what does the river hold at night?", "the moon", "the boats", "the sun", "the moon."),
            K("O9", "Which word means “describing a thing as if it were a person”?", "personification", "repetition", "imagery", "personification."),
            K("O9", "Speaking to something as 'you' is called …", "direct address", "imagery", "rhyme", "direct address."),
            K("O9", "'We will listen. We will learn.' uses ___.", "repetition", "rhyme", "a question", "repetition."),
            K("O9", "Words that create pictures in your mind are ___.", "imagery", "verses", "promises", "imagery."),
            K("O9", "A group of lines in a poem is a ___.", "verse", "chapter", "paragraph", "verse."),
            K("O9", "What do the speakers promise?", "that children will swim in the river again", "to build a dam", "to move away", "promise.")],
}

# ------------------------------------------------------------------ Unit Test
T46t = L("Track 46 · Let's talk about the weather", "Anya talks about the weather where she lives.", "cup:ge9/track46", [{"e": "❄️", "t": "Winter"}, {"e": "🔥", "t": "Fires"}])
T48t = L("Track 48 · Zero waste", "Two young people share tips for reducing waste.", "cup:ge9/track48", [{"e": "🧼", "t": "Shampoo bar"}, {"e": "♻️", "t": "Tips"}])
T47t = L("Track 47 · I'm very concerned about ...", "Four teenagers talk about environmental issues.", "cup:ge9/track47", [{"e": "🗑️", "t": "Waste"}, {"e": "⚡", "t": "Energy"}])
T49t = L("Track 49 · The air we breathe", "Sania helps Nieran prepare for a class discussion.", "cup:ge9/track49", [{"e": "🚌", "t": "Transport"}, {"e": "🌳", "t": "Trees"}])
LA1 = [MC("How cold does it get during the day in winter?", "minus 5", ["minus 15", "plus 5"], reason="as low as minus 5 during the day"),
       MC("When are there icy conditions on the roads in the valleys?", "from November to March", ["in July and August", "all year"], reason="from November through to March"),
       MC("What were March and April like this year?", "very wet", ["very dry", "very cold"], reason="March and April were very wet months."),
       C("Complete the summary. (2 marks)", "After the wet spring, it was hot and {0}. There was a risk of {1}.", ["dry", "wildfires|fires|wildfire"], "", "dry / wildfires", sk=LI)]
LA2 = [MC("Why does the young woman like shampoo bars?", "they are easy to take on holiday", ["they are cheaper", "they smell of flowers"], reason="if you're going on holiday, they're so easy to take with you"),
       MC("What kind of toothbrush does she suggest?", "a bamboo toothbrush", ["an electric toothbrush", "a metal toothbrush"], reason="a toothbrush made from bamboo"),
       MC("What should you always take when you go shopping, according to the young man?", "a reusable shopping bag", ["a plastic box", "a list"], reason="always take a reusable shopping bag with you"),
       C("Complete the summary. (2 marks)", "Tip four is to use reusable {0} for lunches and picnics. Tip five is to put kitchen waste in a green {1}.", ["containers", "bin"], "", "containers / bin", sk=LI)]
LB1 = [MC("Why did the presenter ask teenagers for their views?", "for World Environment Day", ["for a school test", "for a science competition"], reason="To coincide with World Environment Day"),
       MC("Which item does Aisha say is particularly important?", "clothes", ["phones", "cars"], reason="this is particularly important for clothes"),
       MC("What does Raashid say people think they must have?", "the newest laptop or the latest phone", ["a bigger house", "a new car"], reason="the newest laptop or the latest phone"),
       C("Complete the summary. (2 marks)", "Sana says extreme weather is happening much more {0}. Vinesh says we need to generate much more {1} energy.", ["frequently|often", "renewable|clean"], "", "frequently / renewable", sk=LI)]
LB2 = [MC("Who is Nieran preparing ideas for?", "a class discussion", ["a newspaper", "a radio show"], reason="some ideas for a class discussion"),
       MC("What kind of buildings does Nieran suggest?", "carbon neutral buildings", ["very tall buildings", "glass buildings"], reason="they should be built to be carbon neutral"),
       MC("How do trees help to reduce flooding?", "they soak up water through their roots", ["they stop the rain", "they block rivers"], reason="they soak up water through their roots"),
       C("Complete the summary. (2 marks)", "Some cities are planning to have urban {0}. Nature deficit disorder can cause stress, bad behaviour and poor {1} in children.", ["forests", "health"], "", "forests / health", sk=LI)]
TXA = """The Island That Said No to Plastic
A small island off the coast of central Viet Nam was once famous for its beautiful beaches – and for the plastic bags that floated around them.
Fifteen years ago, the islanders decided to act. Plastic bags were banned, and visitors were asked to leave theirs on the mainland. Shops started wrapping food in banana leaves and paper instead.
At first, some tourists complained. But the islanders kept explaining why it mattered, and slowly attitudes changed. Today, visitors often bring their own bags without being asked.
The results have been remarkable. The beaches are much cleaner, and divers say they see more fish and turtles than before. 'Our grandparents never used plastic,' says one shopkeeper. 'We just remembered how they lived.'"""
TXB = """The Classroom Made of Bottles
When a storm damaged the only classroom in a village school in Ha Giang, the community had no money to rebuild it. Then a group of university students came up with an idea.
They asked local families to collect plastic bottles instead of throwing them away. In three months, people had collected more than 9,000 bottles.
The bottles were filled with sand and used like bricks. They were joined together with mud and cement. The walls that they built were strong, and they kept the classroom cool in summer and warm in winter.
The new classroom opened last spring. 'Our children learn in a building made from rubbish,' says the head teacher. 'It teaches them that nothing is useless if you use your imagination.'"""
RA = [MC("What was the island once famous for?", "its beaches and the plastic bags around them", ["its mountains", "its fishing boats"], reason="famous for its beautiful beaches – and for the plastic bags"),
      MC("When did the islanders decide to act?", "fifteen years ago", ["last year", "fifty years ago"], reason="Fifteen years ago, the islanders decided to act."),
      MC("What do shops use instead of plastic bags?", "banana leaves and paper", ["glass jars", "metal boxes"], reason="wrapping food in banana leaves and paper instead"),
      MC("What do visitors often do today?", "bring their own bags", ["complain about the rules", "buy plastic bags"], reason="visitors often bring their own bags without being asked"),
      MC("What do divers say?", "they see more fish and turtles", ["the water is colder", "there are fewer fish"], reason="they see more fish and turtles than before"),
      F("In paragraph 4, which word means 'very surprising and impressive'? Type it.", "remarkable", "", "remarkable", sk=RD),
      C("Evidence (2 marks): did all tourists like the rule at first? Type yes or no, then copy the words that show it.", EV, ["no", "/at first, some tourists complained/i || At first, some tourists complained"], "", "no – “At first, some tourists complained”.", sk=RD),
      C("Evidence (2 marks): are the beaches cleaner now? Type yes or no, then copy the words that show it.", EV, ["yes", "/the beaches are much cleaner/i || The beaches are much cleaner"], "", "yes – “The beaches are much cleaner”.", sk=RD)]
RB = [MC("What damaged the classroom?", "a storm", ["a fire", "a flood"], reason="When a storm damaged the only classroom"),
      MC("Who came up with the idea?", "a group of university students", ["the head teacher", "the children"], reason="a group of university students came up with an idea"),
      MC("How many bottles did people collect?", "more than 9,000", ["900", "90"], reason="more than 9,000 bottles"),
      MC("What were the bottles filled with?", "sand", ["water", "rice"], reason="The bottles were filled with sand"),
      MC("When did the new classroom open?", "last spring", ["last winter", "ten years ago"], reason="The new classroom opened last spring."),
      F("In paragraph 1, which word means 'build again'? Type it.", "rebuild", "", "rebuild", sk=RD),
      C("Evidence (2 marks): did the village have money to rebuild the classroom? Type yes or no, then copy the words that show it.", EV, ["no", "/had no money to rebuild it/i || the community had no money to rebuild it"], "", "no – “the community had no money to rebuild it”.", sk=RD),
      C("Evidence (2 marks): is the classroom comfortable in hot weather? Type yes or no, then copy the words that show it.", EV, ["yes", "/kept the classroom cool in summer/i || they kept the classroom cool in summer"], "", "yes – “they kept the classroom cool in summer”.", sk=RD)]
GA = [F("Use of English: It ___ ever snows in Da Nang.", "hardly", "", "hardly", sk=AF), F("Use of English: We need to cut ___ on plastic.", "down", "", "down", sk=MV),
      F("Use of English: Avoid ___ single-use plastic. (buy)", "buying", "", "buying", sk=VI), F("Use of English: Streets ___ cars aren't allowed are safer.", "where", "", "where", sk=NP),
      F("Use of English: A long time with no rain is a ___.", "drought", "", "drought", sk=ES), F("Use of English: Growing plants in water without soil is ___.", "hydroponics", "", "hydroponics", sk=UF),
      F("Use of English: Thousands of trees ___ blown down.", "were", "", "were", sk=RP), F("Use of English: Saying 'the river remembers' is an example of ___.", "personification", "", "personification", sk=PO),
      F("Use of English: Typhoons happen most ___ in October.", "frequently|often", "", "frequently", sk=AF),
      MC("Use of English: Choose the correct sentence.", "Don't throw it away.", ["Don't throw away it.", "Don't throw it out away."], reason="pronoun in the middle")]
GB = [F("Use of English: It rains more ___ now than in the past.", "often|frequently", "", "often", sk=AF), F("Use of English: We're running ___ of time.", "out", "", "out", sk=MV),
      F("Use of English: Have you considered ___ a shampoo bar? (try)", "trying", "", "trying", sk=VI), F("Use of English: The trees along the river ___ to cool the city.", "help", "", "help", sk=NP),
      F("Use of English: Greenhouse gases trap heat in the ___.", "atmosphere", "", "atmosphere", sk=ES), F("Use of English: Plants need light, water and ___.", "nutrients", "", "nutrients", sk=UF),
      F("Use of English: The title of a news report is the ___.", "headline", "", "headline", sk=RP), F("Use of English: 'We will listen. We will learn.' uses ___.", "repetition", "", "repetition", sk=PO),
      F("Use of English: We gave up ___ plastic bags. (use)", "using", "", "using", sk=VI),
      MC("Use of English: Choose the correct sentence.", "Pollution from cars is a big problem.", ["Pollution from cars are a big problem.", "Pollution from cars be a big problem."], reason="head noun")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about the weather where you live. Use an adverb of frequency.",
            [("uses an adverb of frequency", "\\b(never|hardly ever|rarely|occasionally|sometimes|often|frequently|usually|always)\\b"), ("adds detail", "\\b\\w+\\b[\\s\\S]{15,}")],
            "It hardly ever snows in my city, but it is often foggy in winter.", words=6, sent=(1, 1), o="O1", hint="It hardly ever … / We often …")
    q28 = W("Q28 (2 marks). Write TWO sentences giving advice about the environment: one with a multi-word verb and one with a verb + -ing.",
            [("multi-word verb", "\\b(cut down on|throw away|throw (it|them) away|run out of|use up|look after|turn off|call for)\\b"), ("verb + -ing", "\\b(avoid|consider|keep|give up|stop|start|suggest|try)\\w* \\w+ing\\b")],
            "We should cut down on plastic bags. Avoid buying bottled water when you go out.", words=12, sent=(2, 2), o="O4", hint="We should cut down on … · Avoid …ing …")
    q29 = W("Q29 (6 marks). Write a report (100–120 words) for a school website about an environmental problem in your area (for example rubbish, air pollution or flooding). Give a headline, describe the problem with facts, include a quotation and suggest what people should do.",
            [("Content: the problem", "\\b(rubbish|pollution|plastic|flood|flooding|air|traffic|waste|smoke)\\b"), ("Content: what people should do", "\\b(should|need to|must|suggest|avoid|cut down on)\\b"),
             ("Organisation: headline and paragraphs", "^\\s*\\S[^\\n.!?]{3,80}[\\n.!?]"), ("Organisation: quotation", "['‘\"“][\\s\\S]{3,}['’\"”]"),
             ("Language: frequency or multi-word verbs", "\\b(often|hardly ever|frequently|sometimes|throw away|cut down on|run out of|use up)\\b"), ("Language: noun phrases or -ing", "\\b(\\w+ (where|that|which) \\w+|avoid \\w+ing|keep \\w+ing)\\b")],
            "Rubbish on our river bank. The river that runs past our school is often full of rubbish. Last month, our class counted more than 300 plastic bottles on a 100-metre stretch of the bank. Most of it comes from people who throw away their bags and bottles after picnics. 'The fish are disappearing,' said one fisherman. We suggest putting more bins along the path and organising a clean-up every month. People should also avoid buying drinks in plastic bottles. If we cut down on plastic now, the river will be clean again for the next generation.",
            words=90, sent=(6, 16), o="O7", hint="Headline · The problem … · 'Quotation,' said … · We suggest …ing …")
    return [q27, q28, q29]


TESTS = {8: (paper((T46t, LA1), (T48t, LA2), TXA, RA, GA, writing_set()), paper((T47t, LB1), (T49t, LB2), TXB, RB, GB, writing_set()))}
