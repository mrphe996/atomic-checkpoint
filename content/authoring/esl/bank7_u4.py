# -*- coding: utf-8 -*-
"""Camday ESL Stage 7 · Unit 4 From A to B: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE7 recordings (Tracks 28–31); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

CN, PP, JQ, CO, CV = "Compound nouns", "Past simple passive", "Asking about journeys", "Comparative adjectives", "Comparative adverbs"
SA, GD, SL = "Sentence adverbs", "Writing a guide", "Language of songs"

# ================================================================== 4.1 transport words (Track 28)
T28 = L("Track 28 · Two cities on the move", "Two speakers describe getting around in Copenhagen and Singapore.", "cup:ge7/track28",
        [{"e": "🚲", "t": "Copenhagen"}, {"e": "🚤", "t": "Singapore"}])
L41 = lis([MC("Listen to Track 28. What was Copenhagen voted?", "the world's best cycle city", ["the world's cleanest city", "the world's biggest city"], o="O1", skill=LI, reason="Copenhagen was recently voted the world's best cycle city."),
           F("Listen again. How many kilometres of safe cycle paths does the city have? Type a number.", "375|three hundred and seventy-five", "", "375 kilometres of safe cycle paths", sk=LI),
           MC("Listen again. What do you need to use a city bike?", "a coin", ["a ticket", "a phone"], o="O1", skill=LI, reason="All you need is a coin to release it."),
           MC("Listen again. How can you travel along the river in Singapore?", "by river taxi", ["by gondola", "by cable car"], o="O1", skill=LI, reason="A great way to travel in Singapore is by river taxi."),
           F("Listen again. Each water taxi can carry up to ___ passengers. Type a number.", "60|sixty", "", "up to 60 passengers", sk=LI)], T28)
P41 = [F("Let's wait at the bus ___.", "stop", "", "bus stop", sk=CN), F("We were stuck in a traffic ___ for an hour.", "jam", "", "traffic jam", sk=CN),
       F("Buy your ticket at the ticket ___.", "office", "", "ticket office", sk=CN), F("Type the word: the money you pay for a journey.", "fare|the fare", "f…", "fare", sk="Vocabulary"),
       F("Type the word: travel to work or school every day.", "commute", "c…", "commute", sk="Vocabulary"),
       F("Write one sentence about how people get around in your town. Use two transport words.", "/(bus|tram|train|bike|cycle|metro|ferry|taxi|motorbike|car|walk)[\\s\\S]*(bus|tram|train|bike|cycle|metro|ferry|taxi|motorbike|car|walk|stop|station|path|fare)/i",
         "In my town, most people …", "In my town, most people go by motorbike, but there is a new bus station.", sk=CN, d="H", ans="In my town, most people go by motorbike, but there is a new bus station"),
       W("Write 3–4 sentences for a visitor about getting around your town. Use three transport words (bus stop, fare, traffic jam, public transport, cycle path …).",
         [("uses three transport words", "(\\b(bus stop|train station|fare|traffic jam|public transport|cycle path|tram|ferry|metro|taxi|commute|passenger|car park)[\\s\\S]*){3}"), ("gives advice to a visitor", "you can|you should|take|try|don't")],
         "In my city, you can take the metro or a bus. The fare is cheap. Don't travel in the rush hour because there are traffic jams. There are also cycle paths by the river.", words=26, sent=(3, 5), sk="Writing", d="VH")]
BANK_41 = {"r": L41[:3] + P41[:4], "p": L41[3:] + P41[4:]}

# ================================================================== 4.2 past simple passive
P42 = [F("Example: The railway was opened in 1825.\nNow you: Canals ___ built to carry goods.", "were", "plural → were", "were built", (("was", "Canals is plural: were."),), sk=PP),
       F("The first buses were ___ by horses. (pull)", "pulled", "", "pulled", sk=PP),
       F("The underground in London ___ opened in 1863.", "was", "", "was opened", sk=PP),
       F("The tram network was ___ in 2012. (open)", "opened", "", "opened", sk=PP),
       F("The bridge was built ___ engineers from three countries.", "by", "", "by + who did it", sk=PP),
       F("___ the first trains powered by steam?", "Were", "", "Were … powered?", (("Did", "A passive question: Were + subject + past participle."),), sk=PP),
       F("The bicycle ___ invented in the 1800s.", "was", "", "was invented", sk=PP),
       # Practice
       F("Rewrite in the passive: Engineers built the bridge in 1900. → The bridge ___ in 1900.", "was built", "", "The bridge was built in 1900.", sk=PP),
       F("Rewrite in the passive: They opened the new station last year. → The new station ___ last year.", "was opened", "", "was opened", sk=PP),
       F("Rewrite in the passive: People used horses to pull carts. → Horses ___ to pull carts.", "were used", "", "were used", sk=PP),
       F("Make it negative: The car was invented in 1700. → The car ___ invented in 1700.", "wasn't|was not", "", "wasn't invented", sk=PP),
       F("Find the mistake. Type the whole sentence correctly: “The first railway was open in 1825.”", "The first railway was opened in 1825", "", "was + past participle: opened.", sk=PP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The trams was introduced in 1880.”", "The trams were introduced in 1880", "", "Plural: were.", sk=PP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The canal was built from engineers.”", "The canal was built by engineers", "", "by + who did it.", sk=PP, d="H"),
       F("Type the word: make something for the first time.", "invent", "i…", "invent", sk="Vocabulary"),
       F("Type the word: a long, narrow waterway made by people.", "canal|a canal", "c…", "canal", sk="Vocabulary"),
       C("Complete the museum sign.", "This steam engine {0} (build) in 1830. It {1} (use) on the first railway in the north. In 1900 it {2} (replace) by a faster engine, and in 1950 it {3} (give) to the museum.",
         ["was built", "was used", "was replaced", "was given"], "was + past participle", "was built / was used / was replaced / was given", sk=PP, d="H"),
       # Advanced
       F("Answer in a full passive sentence: When was your school built? (guess if you don't know)", "/\\b(it|my school|the school)\\s+was\\s+(built|opened|founded)\\b/i", "It was built in …", "It was built in 1998.", sk=PP, d="H", ans="It was built in 1998"),
       F("Write one passive sentence about something that was invented or built in the past.", "/\\b(was|were)\\s+(invented|built|opened|made|designed|introduced|discovered|founded)\\b/i", "The … was invented …", "The telephone was invented in 1876.", sk=PP, d="H",
         ans="The telephone was invented in 1876"),
       W("Write a short history of transport in your country or town (3–4 sentences). Use the past simple passive at least twice.",
         [("uses the past simple passive twice", "(\\b(was|were)\\s+\\w+(ed|en|lt|wn|de|ght)\\b[\\s\\S]*){2}"), ("uses a date or time phrase", "\\d{4}|century|years ago|in the past|today|now")],
         "In the past, goods were carried by boats on the rivers. The first railway in Vietnam was built in the 1880s. Later, many roads were built. Today, a metro line has been opened in Ho Chi Minh City.",
         words=26, sent=(3, 5), sk="Writing", d="VH", hint="Past → was / were + past participle. Add dates."),
       F("Review: The first cars ___ made by hand.", "were", "", "were made", sk=PP),
       F("Review: The station was ___ by the mayor. (open)", "opened", "", "opened", sk=PP),
       MC("Review: which sentence is correct?", "The bridge was built in 1900.", ["The bridge built in 1900.", "The bridge was build in 1900."], o="O2", skill=PP, reason="was + past participle."),
       F("Review: Electric trams ___ introduced in many cities.", "were", "", "were introduced", sk=PP),
       F("Review: The Channel Tunnel was ___ in 1994. (open)", "opened", "", "opened", sk=PP),
       ]
P42 += [F("Practice: Many roads ___ built in the 1990s.", "were", "", "were built", sk=PP)]
BANK_42 = {"r": P42[0:7], "p": P42[7:17] + P42[25:], "a": P42[17:20], "m": P42[20:25]}

# ================================================================== 4.3 journeys (Track 29)
T29 = L("Track 29 · Getting around Morocco", "A radio presenter talks to Malik, who lives in Casablanca.", "cup:ge7/track29",
        [{"e": "🇲🇦", "t": "Morocco"}, {"e": "🚄", "t": "A high-speed train"}, {"e": "🚋", "t": "A tram"}])
L43 = lis([MC("Listen to Track 29. How long has Malik lived in Casablanca?", "three years", ["three months", "all his life"], o="O3", skill=LI, reason="I've lived here for three years."),
           F("Listen again. How long did the train journey to Marrakesh take? It took 3 hours ___ minutes. Type a number.", "20|twenty", "", "It took 3 hours, 20 minutes.", sk=LI),
           MC("Listen again. How fast does the high-speed train travel?", "300 kilometres per hour", ["100 kilometres per hour", "30 kilometres per hour"], o="O3", skill=LI, reason="It travels at 300 kilometres per hour."),
           MC("Listen again. How does Malik get to school?", "by tram", ["on foot", "by car"], o="O3", skill=LI, reason="I use the tram."),
           F("Listen again. In which year was the tram network opened? Type a number.", "2012", "", "the tram network was opened in 2012", sk=LI)], T29)
P43 = [F("How ___ does the journey take? – Three hours.", "long", "", "How long?", sk=JQ), F("How ___ is it? – About 200 kilometres.", "far", "", "How far?", sk=JQ),
       F("It ___ twenty minutes to get to school.", "takes", "", "It takes …", sk=JQ), F("We went ___ foot.", "on", "", "on foot", sk=JQ),
       F("Find the mistake. Type the whole sentence correctly: “I go to school by foot.”", "I go to school on foot", "", "on foot", sk=JQ, d="H"),
       F("Answer with a full sentence: How long does it take you to get to school?", "/\\bit\\s+takes\\s+(me\\s+)?(about\\s+)?\\w+\\s+(minutes?|hours?)\\b/i", "It takes me …", "It takes me about fifteen minutes.", sk=JQ, d="H", ans="It takes me about fifteen minutes"),
       W("Write 3–4 sentences about a journey you made. Say how you travelled, how long it took and what it was like.",
         [("says how you travelled", "\\bby (bus|train|car|plane|boat|bike|motorbike|tram|taxi|coach|ferry)\\b|on foot"), ("says how long it took", "took|takes|hours?|minutes?"), ("gives an opinion", "worth|amazing|boring|comfortable|tiring|great|fun|beautiful|long")],
         "Last summer we went to Da Nang by train. The journey took sixteen hours! It was long and tiring, but the views of the sea were amazing. It was worth it.", words=24, sent=(3, 5), sk="Writing", d="VH")]
BANK_43 = {"r": L43[:3] + P43[:4], "p": L43[3:] + P43[4:]}

# ================================================================== 4.4 comparative adjectives (Track 30 + repeat)
T30 = L("Track 30 · Two Russian cities", "Lara tells Ana about her trip to Moscow and St Petersburg.", "cup:ge7/track30",
        [{"e": "🏙️", "t": "Moscow"}, {"e": "🏛️", "t": "St Petersburg"}, {"e": "🚇", "t": "The metro"}])
L44 = lis([MC("Listen to Track 30. How did Lara travel from Moscow to St Petersburg?", "by train", ["by plane", "by boat"], o="O4", skill=LI, reason="I took a train to St Petersburg."),
           MC("Listen again. Which city is more polluted?", "Moscow", ["St Petersburg", "neither"], o="O4", skill=LI, reason="much more polluted than St Petersburg"),
           F("Listen again. How many metro lines does Moscow have? Type a number.", "16|sixteen", "", "There are 16 metro lines.", sk=LI),
           MC("Listen again. What do people call St Petersburg?", "the Venice of the North", ["the Paris of the East", "the City of Lights"], o="O4", skill=LI, reason="they call it 'The Venice of the North'"),
           MC("Listen again. Why is it easier to find your way in St Petersburg?", "many signs are in English", ["it is very small", "there are no cars"], o="O4", skill=LI, reason="quite a lot of the signs are in English")], T30)
LR44 = REP("Track 30: comparing cities. Listen, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge7/track30-1", "So it's very congested and much more polluted than St Petersburg.", "Type the word that makes the comparison stronger: ___ more polluted.", "much", "m…", "much more polluted", ("🏭", "Polluted")),
            seg("cup:ge7/track30-2", "I think it's a more attractive city than Moscow.", "Type the comparative you hear: a ___ attractive city.", "more", "", "more attractive", ("😍", "Attractive")),
            seg("cup:ge7/track30-3", "There's also a metro, but it's much smaller than the metro in Moscow.", "Type the comparative adjective you hear.", "smaller|much smaller", "small → …", "much smaller", ("🚇", "The metro")),
            seg("cup:ge7/track30-4", "It's not as busy as Moscow.", "Type the missing words: It's not ___ busy ___ Moscow. (Type: as as)", "as as|as, as|as ... as|as…as", "not … busy … Moscow", "not as busy as", ("👥", "Busy")),
            seg("cup:ge7/track30-5", "To me, it seemed quieter and calmer than Moscow.", "Type the two comparatives you hear.", "/quieter\\s*(and|,)?\\s*calmer/i || quieter and calmer", "quiet → … calm → …", "quieter and calmer", ("🧘", "Calm"))], o="O4")
P44 = [F("Example: St Petersburg is quieter than Moscow.\nNow you: Hue is ___ than Ho Chi Minh City. (calm)", "calmer", "short adjective + -er", "calmer", (("more calm", "Short adjective: calmer."),), sk=CO),
       F("The city centre is ___ than the suburbs. (polluted)", "more polluted", "long adjective → more", "more polluted", sk=CO),
       F("The new metro is ___ bigger than the old one. (a big difference)", "much|far", "", "much bigger", sk=CO),
       F("It's not ___ busy as the capital.", "as", "", "not as … as", (("so", "Use as … as."),), sk=CO),
       F("It's ___ to find your way with signs in English. (easy)", "easier", "", "easy → easier", sk=CO),
       F("The palace is more impressive ___ anything else.", "than", "", "more … than", sk=CO),
       F("Some people say St Petersburg is ___ beautiful as Venice.", "as", "", "as beautiful as", sk=CO),
       # Practice
       F("Hanoi is ___ than Hue. (big)", "bigger", "", "big → bigger", sk=CO),
       F("The streets are ___ than ten years ago. (crowded)", "more crowded", "", "more crowded", sk=CO),
       F("The weather in Da Lat is ___ than in Ho Chi Minh City. (cool)", "cooler", "", "cooler", sk=CO),
       F("Find the mistake. Type the whole sentence correctly: “Moscow is more bigger than St Petersburg.”", "Moscow is bigger than St Petersburg", "", "bigger, not more bigger.", sk=CO, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Hue is not as busy than Hanoi.”", "Hue is not as busy as Hanoi", "", "not as … as.", sk=CO, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The metro is very bigger than the bus.”", "The metro is much bigger than the bus", "", "much + comparative.", sk=CO, d="H"),
       F("Type the word: full of traffic.", "congested", "c…", "congested", sk="Vocabulary"),
       C("Compare the two towns.", "Riverside is {0} (small) than Hilltown, and it's {1} (attractive). Hilltown is much {2} (crowded), and it's not {3} quiet as Riverside.",
         ["smaller", "more attractive", "more crowded", "as"], "-er / more / more / as", "smaller / more attractive / more crowded / as", sk=CO, d="H"),
       # Advanced
       F("Rewrite with not as … as: Hanoi is busier than Hue. → Hue is not ___.", "/^\\s*(hue is not\\s+)?as busy as hanoi\\s*\\.?\\s*$/i", "as … as", "Hue is not as busy as Hanoi.", sk=CO, d="H", ans="as busy as Hanoi"),
       F("Write one sentence comparing your town with a big city. Use much + a comparative.", "/\\bmuch\\s+(more\\s+\\w+|\\w+er)\\b/i", "My town is much … than …", "My town is much quieter than Hanoi.", sk=CO, d="H", ans="My town is much quieter than Hanoi"),
       W("Compare two cities or towns you know (3–4 sentences). Use a comparative with -er, one with more, much, and not as … as.",
         [("uses -er + than", "\\b\\w+er than\\b"), ("uses more + adjective", "more \\w+"), ("uses not as … as", "not as \\w+ as"), ("uses much", "\\bmuch\\b")],
         "Hanoi is bigger than Hue, and it's much more crowded. Hue is calmer and greener. The traffic in Hue is not as bad as in Hanoi.", words=22, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: The countryside is ___ than the city. (quiet)", "quieter", "", "quieter", sk=CO),
       F("Review: This museum is ___ interesting than that one.", "more", "", "more interesting", sk=CO),
       MC("Review: which sentence is correct?", "It's not as expensive as Moscow.", ["It's not as expensive than Moscow.", "It's not so expensive like Moscow."], o="O4", skill=CO, reason="not as … as."),
       ]
BANK_44 = {"r": L44[:2] + P44[0:5], "p": L44[2:] + [LR44] + P44[5:15], "a": P44[15:18], "m": P44[18:]}

# ================================================================== 4.5 comparative adverbs with much / far / not as … as
P45 = [F("Example: Buses run much more frequently than before.\nNow you: The new trains run ___ more efficiently than the old ones. (a big difference)", "much|far", "", "much more efficiently", sk=CV),
       F("You don't travel ___ quickly by bike as by car.", "as", "", "not as … as", sk=CV),
       F("We use our cars far ___ often than we did. (the opposite of more)", "less", "", "far less often", (("fewer", "fewer is for nouns. With adverbs: less."),), sk=CV),
       F("The metro gets you there much ___ than the bus. (fast)", "faster", "", "faster", (("more faster", "Never more + -er."),), sk=CV),
       F("In the rush hour, cars move ___ slowly than bikes.", "more", "", "more slowly", sk=CV),
       F("The city plans its parks ___ carefully than in the past.", "more", "", "more carefully", sk=CV),
       F("Walking is far ___ expensive than driving. (the opposite of more)", "less", "", "far less expensive", sk=CV),
       # Practice
       F("Trains run ___ (frequently) now than ten years ago.", "more frequently", "", "more frequently", sk=CV),
       F("Electric buses run ___ (quietly) than old buses.", "more quietly", "", "more quietly", sk=CV),
       F("You can get there ___ (cheap) by bus than by train.", "more cheaply", "adjective cheap → adverb cheaply", "more cheaply", sk=CV, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The trains run much more frequent now.”", "The trains run much more frequently now", "", "adverb: frequently.", sk=CV, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “We drive far fewer often than before.”", "We drive far less often than before", "", "less often.", sk=CV, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The bus doesn't go as fast than the train.”", "The bus doesn't go as fast as the train", "", "as … as.", sk=CV, d="H"),
       F("Type the word: take in liquid or gas.", "absorb", "a…", "absorb", sk="Vocabulary"),
       F("Type the phrase: the busy time when people go to and from work.", "rush hour|the rush hour", "r… h…", "rush hour", sk="Vocabulary"),
       C("Complete the city report.", "Our buses now run {0} more frequently, so people drive far {1} often. Bikes don't go {2} fast {3} cars, but they are cleaner.",
         ["much", "less", "as", "as"], "much / less / as … as", "much / less / as / as", sk=CV, d="H"),
       F("Make an adverb and compare: The bus is cheap. The train is expensive. → You can travel ___ by bus.", "more cheaply", "", "more cheaply", sk=CV, d="H"),
       # Advanced
       F("Write one sentence comparing how you travel now and two years ago. Use far less or much more + adverb.", "/\\b(far less|much more|far more|much less)\\s+\\w+ly\\b|\\b(far less|much less) often\\b/i", "I travel by car far less often …",
         "I travel by car far less often than I did two years ago.", sk=CV, d="H", ans="I travel by car far less often than I did two years ago"),
       F("Write one sentence with not as … as comparing two ways of travelling.", "/\\bnot\\s+(\\w+\\s+)?as\\s+\\w+\\s+as\\b/i", "You don't travel as … by … as by …", "You don't travel as quickly by bus as by metro.", sk=CV, d="H",
         ans="You don't travel as quickly by bus as by metro"),
       W("How could your town become a better place to live? Write 3–4 sentences. Use much / far + a comparative adverb and not as … as.",
         [("uses much / far + comparative", "\\b(much|far)\\s+(more|less|\\w+er)\\b"), ("uses not as … as", "not \\w*\\s*as \\w+ as|n't \\w+ as \\w+ as"), ("gives an idea for the town", "bus|park|tree|bike|cycle|metro|solar|green|car")],
         "If buses ran much more frequently, people would use their cars far less often. More trees would make the air much cleaner. Bikes don't travel as quickly as cars, but they are much quieter.",
         words=26, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: The new metro runs ___ efficiently than the old buses.", "more", "", "more efficiently", sk=CV),
       F("Review: I walk to school far ___ often than my brother. (the opposite of more)", "less", "", "less often", sk=CV),
       MC("Review: which sentence is correct?", "Bikes don't travel as quickly as cars.", ["Bikes don't travel as quick as cars.", "Bikes don't travel as quickly than cars."], o="O5", skill=CV, reason="as + adverb + as."),
       ]
P45 += [F("Practice: Trams move ___ (smoothly) than buses.", "more smoothly", "", "more smoothly", sk=CV),
        F("Practice: People walk much ___ in the new park. (often)", "more often", "", "more often", sk=CV),
        F("Practice: The old bus didn't run ___ often as the new one.", "as", "", "as … as", sk=CV)]
BANK_45 = {"r": P45[0:7], "p": P45[7:17] + P45[23:], "a": P45[17:20], "m": P45[20:23]}

# ================================================================== 4.6 sentence adverbs (Track 31)
T31 = L("Track 31 · Venice", "A speaker talks about Venice and the problems it faces.", "cup:ge7/track31", [{"e": "🚣", "t": "Gondolas"}, {"e": "🏝️", "t": "Islands"}, {"e": "🌊", "t": "Floods"}])
L46 = lis([F("Listen to Track 31. How many visitors does Venice attract a year? More than ___ million. Type a number.", "25|twenty-five", "", "more than 25 million visitors a year", sk=LI),
           MC("Listen again. How many people actually live in Venice?", "about 50,000", ["about 5,000", "about 5 million"], o="O6", skill=LI, reason="there are only 50 000 people who actually live there"),
           F("Listen again. How much do you have to pay for each day you stay? Type a number of euros.", "10|ten", "", "you have to pay 10 euros for each day", sk=LI),
           MC("Listen again. Venice is made up of how many islands?", "118", ["18", "1,018"], o="O6", skill=LI, reason="It is made up of 118 islands."),
           MC("Listen again. What happens to wood in salt water over time?", "it becomes harder", ["it rots quickly", "it floats away"], o="O6", skill=LI, reason="wood becomes harder over time when it is in saltwater")], T31)
P46 = [F("___, the city is sinking. (bad news)", "Unfortunately", "", "Unfortunately", sk=SA), F("___, there are plans to save it. (good news)", "Fortunately|Luckily", "", "Fortunately", sk=SA),
       F("___, wood gets harder under water. (a surprise)", "Surprisingly", "", "Surprisingly", sk=SA),
       F("Type the word: a long, narrow boat used in Venice.", "gondola|a gondola", "g…", "gondola", sk="Vocabulary"),
       F("Find the mistake. Type the whole sentence correctly: “Unfortunate, the city is sinking.”", "Unfortunately, the city is sinking", "", "Sentence adverb: Unfortunately.", sk=SA, d="H"),
       F("Write one sentence about your town that starts with Fortunately or Unfortunately.", "/^\\s*(fortunately|unfortunately|luckily|sadly),/i", "Unfortunately, …", "Unfortunately, the river in my town is polluted.", sk=SA, d="H",
         ans="Unfortunately, the river in my town is polluted"),
       W("Venice has problems and solutions. Write 3–4 sentences about a place you know that has a problem. Use three sentence adverbs (fortunately, unfortunately, surprisingly, certainly).",
         [("uses three sentence adverbs", "(\\b(fortunately|unfortunately|surprisingly|certainly|luckily|sadly)\\b[\\s\\S]*){3}"), ("describes a problem", "problem|traffic|pollut|flood|crowded|rubbish|noise|danger")],
         "My town is beautiful. Unfortunately, the traffic is terrible in the rush hour. Surprisingly, it is quicker to walk than to drive. Fortunately, a new bus line is opening next year.", words=26, sent=(3, 5), sk="Writing", d="VH")]
BANK_46 = {"r": L46[:3] + P46[:4], "p": L46[3:] + P46[4:]}

# ================================================================== 4.7 writing a guide (light)
P47 = [F("Complete: The town ___ founded in the 15th century.", "was", "", "was founded", sk=GD), F("Complete: The old town ___ visited by thousands of people every year.", "is", "", "is visited", sk=GD),
       F("Complete: The bridge, ___ was built in the 1590s, is very famous.", "which", "", "which", sk=GD), F("Complete: ___, the old town is quiet. (good news)", "Fortunately|Luckily", "", "Fortunately", sk=GD),
       F("Complete: I recommend ___ the market early. (visit)", "visiting", "", "recommend + -ing", sk=GD),
       MC("Which is a good heading for a guide?", "Getting around", ["Once upon a time", "Dear Sir or Madam"], o="O7", skill=GD, reason="Guides use short headings."),
       F("Find the mistake. Type the whole sentence correctly: “The museum was build in 1920.”", "The museum was built in 1920", "", "built", sk=GD, d="H"),
       F("Write one sentence for a guide to your town with a which-clause.", "/,\\s*which\\b/i", "The …, which …, is …", "The night market, which opens at six, is the best place for food.", sk=GD, d="H",
         ans="The night market, which opens at six, is the best place for food")]
BANK_47 = {"r": P47[:7], "p": P47[7:]}

# ================================================================== 4.9 song lyrics (light, no recording)
P49 = [F("Type the word: the part of a song that is repeated.", "chorus|the chorus", "", "chorus", sk=SL), F("Type a word that rhymes with 'street'.", "/^\\s*(feet|beat|meet|seat|sweet|heat|neat|treat|eat|greet|repeat|complete)\\s*$/i", "-eet / -eat", "feet", sk=SL, ans="feet"),
       F("Change to the passive: They paved the fields. → The fields ___ paved.", "were", "", "were paved", sk=SL),
       F("Type a word that rhymes with 'rain'.", "/^\\s*(again|train|lane|plain|main|chain|brain|pain|lain|remain|gain|stain)\\s*$/i", "", "again", sk=SL, ans="again"),
       MC("What is the main message of 'Take the Slow Road'?", "protect green places and travel slowly", ["drive faster", "build more roads"], o="O9", skill=SL, reason="Don't let the green go away."),
       MC("Which line is from the chorus?", "Take the slow road, every single day", ["There was a lane behind my school", "The fields were paved for one more street"], o="O9", skill=SL, reason="The chorus repeats 'take the slow road'."),
       F("Type the word: saying the same thing again.", "repetition", "r…", "repetition", sk="Vocabulary"),
       W("Write a short chorus (2–4 lines) for a song about your town or about protecting nature. Use repetition and one rhyme.",
         [("repeats words", "\\b(\\w{3,})\\b[\\s\\S]*\\b\\1\\b"), ("writes several lines", "\\n|/|,")],
         "Keep the river clean, keep the river blue,\nKeep the river singing, the whole day through.", words=10, sent=(1, 6), sk="Writing", d="VH")]
BANK_49 = {"r": P49[:7], "p": P49[7:]}

BANK = {"4.1": BANK_41, "4.2": BANK_42, "4.3": BANK_43, "4.4": BANK_44, "4.5": BANK_45, "4.6": BANK_46, "4.7": BANK_47, "4.9": BANK_49}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 7, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=18, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "4.1": R("Information text", "Compare how three cities move people.", "Lesson 4.1 (LB pp. 86–87)", "Cities around the world move people in very different ways.",
             [["capital", "the most important city of a country"], ["harbour", "an area of water where boats are safe"], ["skyscraper", "a very tall building"], ["steep", "going up or down sharply"]],
             "As you read, match each city with its transport.",
             MC("What is the text mainly about?", "different ways of moving people in cities", ["the history of bikes", "how to build a ferry"], o="O1", skill=RD, reason="Paragraph 1."),
             [ev(MC("How do many people in Copenhagen commute?", "by bike", ["by ferry", "by cable car"], o="O1", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about Hong Kong?", 3, 5, "Paragraph 3: the Star Ferry."),
              ev(MC("How long did the journey up the hill take on foot in Medellín?", "over an hour", ["a few minutes", "a whole day"], o="O1", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What do all three cities have?", "good public transport", ["the same weather", "no cars"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “hundreds of kilometres of safe cycle ___”. Type the word.", "paths", "", "cycle paths", sk=CN), F("Paragraph 5: “fewer traffic ___”. Type the word.", "jams", "", "traffic jams", sk=CN)],
             W2("Read to write: which city in the text would you most like to visit? Explain in 2–3 sentences with two transport words.",
                [("names a city", "copenhagen|hong kong|medell"), ("uses transport words", "(\\b(bike|cycle|ferry|cable car|fare|passenger|commute|public transport)\\b[\\s\\S]*){2}")],
                "I'd like to visit Hong Kong. I want to take the Star Ferry because the fare is cheap and the view is amazing.")),
    "4.2": R("History text", "Learn how public transport developed and notice the past passive.", "Lesson 4.2 (LB pp. 88–89)", "Travel has changed enormously in two hundred years.",
             [["goods", "things that are made to be sold"], ["cart", "a vehicle with wheels pulled by an animal"], ["develop", "grow or change into something better"], ["electricity", "power used for lights and machines"]],
             "As you read, make a timeline of the main changes.",
             MC("What is the main idea?", "transport has changed a lot over two hundred years", ["trains are dangerous", "canals are the best transport"], o="O2", skill=RD, reason="The text follows changes from 200 years ago to today."),
             [ev(MC("What changed everything?", "the steam engine", ["the car", "the plane"], o="O2", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph tells you about the first underground railway?", 3, 5, "Paragraph 3: London, 1863."),
              ev(F("In which century were cars and planes developed? The ___ century. Type the number with th.", "20th|twentieth", "", "Paragraph 4.", sk=RD), 4),
              ev(MC("What powers high-speed trains today?", "electricity", ["steam", "horses"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “The world's first public railway ___ opened in England in 1825.” Type the verb.", "was", "", "was opened", sk=PP),
              F("Paragraph 3: “the first buses were ___ by horses.” Type the past participle.", "pulled", "", "were pulled", sk=PP)],
             W2("Read to write: write three passive sentences for a transport timeline.", [("uses the past passive", "(\\b(was|were)\\s+\\w+(ed|en|lt|wn)\\b[\\s\\S]*){2}"), ("uses dates", "\\d{4}|century")],
                "1825: The first public railway was opened. 1863: The first underground was opened in London. 20th century: Cars and planes were developed.")),
    "4.3": R("Personal account", "Read about one boy's journeys in Morocco.", "Lesson 4.3 (LB pp. 90–91)", "A boy in Casablanca describes how he gets around.",
             [["flat", "an apartment"], ["upper", "higher, on top"], ["shared", "used by more than one person"], ["definitely", "certainly, without doubt"]],
             "As you read, note every way of travelling the writer uses.",
             MC("What is the text about?", "the different ways the writer travels", ["how trains are built", "a holiday in Spain"], o="O3", skill=RD, reason="Each paragraph is about a journey."),
             [ev(MC("How far is the tram stop from the writer's flat?", "two minutes", ["twenty minutes", "two hours"], o="O3", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about the high-speed train?", 3, 5, "Paragraph 3."),
              ev(MC("Why does the family like the shared taxi journey?", "the views of the countryside are amazing", ["it is fast", "it is free"], o="O3", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Why does the writer prefer the train to the bus?", "it is worth the extra money", ["it is cheaper", "it is faster than a plane"], o="O3", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “the journey ___ about twenty minutes.” Type the verb.", "takes", "", "takes", sk=JQ), F("Paragraph 1: “I go to school ___ tram.” Type the preposition.", "by", "", "by tram", sk=JQ)],
             W2("Read to write: write two questions you would ask the writer about the trip to Tangier, with How long and How far.", [("asks How long", "how long"), ("asks How far", "how far")],
                "How long did the journey to Tangier take? How far is Tangier from Casablanca?", words=12)),
    "4.4": R("Travel blog", "Compare two Vietnamese cities and notice comparatives.", "Lesson 4.4 (LB pp. 92–93)", "A blogger compares Ho Chi Minh City and Hue.",
             [["rush hour", "the busiest time of day"], ["citadel", "a strong old fortress in a city"], ["tomb", "a building where an important person is buried"], ["pagoda", "a Buddhist temple tower"]],
             "As you read, list two words for each city.",
             MC("What does the blog compare?", "two cities in Vietnam", ["two beaches", "two restaurants"], o="O4", skill=RD, reason="Paragraph 1."),
             [ev(MC("When is the traffic most congested in Ho Chi Minh City?", "in the rush hour", ["at night", "on Sundays"], o="O4", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes the Citadel?", 3, 5, "Paragraph 3."),
              ev(MC("How can you travel along the Perfume River?", "by bike or by boat", ["by metro", "by plane"], o="O4", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Which city is more fun for a weekend, according to the writer?", "Ho Chi Minh City", ["Hue", "neither"], o="O4", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Ho Chi Minh City is much ___ and busier than Hue.” Type the comparative.", "bigger", "", "bigger", sk=CO),
              F("Paragraph 3: “It's not as crowded ___ Ho Chi Minh City.” Type the word.", "as", "", "not as … as", sk=CO)],
             W2("Read to write: which city would you prefer? Explain in 2–3 sentences with two comparatives.", [("names a city", "hue|ho chi minh|saigon"), ("uses comparatives", "(\\b(\\w+er|more \\w+|less \\w+|as \\w+ as)\\b[\\s\\S]*){2}")],
                "I would prefer Hue because it is calmer and greener. It is also much less crowded than Ho Chi Minh City.")),
    "4.5": R("Science and geography article", "Find out how a city can improve quality of life.", "Lesson 4.5 (LB pp. 94–95)", "An imaginary city shows what real cities are trying to do.",
             [["imaginary", "not real, invented"], ["shade", "an area out of the sun"], ["heating", "making a building warm"], ["step by step", "slowly, one stage at a time"]],
             "As you read, find three changes the city has made.",
             MC("What is the purpose of the article?", "to show how cities can become better places to live", ["to sell solar panels", "to describe a holiday"], o="O5", skill=RD, reason="Paragraph 1: improve the quality of life."),
             [ev(MC("What has happened to car use?", "people use their cars far less often", ["it has gone up", "cars are banned"], o="O5", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about trees and parks?", 3, 5, "Paragraph 3."),
              ev(MC("Why are the parks useful in summer?", "they keep the city cooler", ["they are open late", "they have swimming pools"], o="O5", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("How does the writer feel about the future of Greenbridge?", "hopeful – it is slowly getting better", ["angry", "bored"], o="O5", skill=RD, reason="One step of inference: step by step, it is becoming cleaner and healthier."), 5)],
             [F("Paragraph 2: “Electric buses run much more ___ than before.” Type the adverb.", "frequently", "", "frequently", sk=CV),
              F("Paragraph 2: “people use their cars far ___ often”. Type the word.", "less", "", "far less often", sk=CV)],
             W2("Read to write: suggest two changes for your own town with comparative adverbs.", [("uses comparative adverbs", "(\\b(more|less) \\w+ly\\b|\\b\\w+er\\b)"), ("names a change", "bus|tree|park|bike|solar|cycle")],
                "Buses should run much more frequently. If we planted more trees, the air would be cleaner and people would walk more often.")),
    "4.6": R("Information text", "Learn why Venice is in danger and notice sentence adverbs.", "Lesson 4.6 (LB pp. 96–97)", "Venice is a beautiful city with serious problems.",
             [["mud", "soft, wet earth"], ["rot", "go bad and break down"], ["tide", "the rise and fall of the sea"], ["control", "make something stay within limits"]],
             "As you read, find one problem and one solution.",
             MC("What is the text mainly about?", "how Venice was built and why it is in danger", ["the best restaurants in Venice", "the history of Italy"], o="O6", skill=RD, reason="Paragraphs 1–5."),
             [ev(MC("How do people get around in Venice?", "by boat or on foot", ["by car", "by tram"], o="O6", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph explains the wooden platforms?", 2, 5, "Paragraph 2."),
              ev(MC("How often are parts of the city flooded?", "several times a year", ["every day", "once in a hundred years"], o="O6", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What do flood barriers do?", "stop high tides", ["bring tourists", "clean the canals"], o="O6", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “___, Venice is in danger.” Type the sentence adverb.", "Unfortunately", "", "Unfortunately", sk=SA),
              F("Paragraph 5: “___, there are plans to help.” Type the sentence adverb.", "Fortunately", "", "Fortunately", sk=SA)],
             W2("Read to write: tell a friend about Venice in 2–3 sentences with two sentence adverbs.", [("uses two sentence adverbs", "(\\b(fortunately|unfortunately|surprisingly|certainly)\\b[\\s\\S]*){2}"), ("mentions Venice", "venice|city|canal|gondola|island")],
                "Venice is amazing. Surprisingly, it is built on wooden platforms. Unfortunately, it is sinking.", words=12)),
    "4.7": R("Guide (model)", "See how a visitor's guide is organised.", "Lesson 4.7 (LB pp. 98–99)", "A student writes a guide to Hoi An for young visitors.",
             [["port", "a town by the sea where ships stop"], ["merchant", "a person who buys and sells goods"], ["explore", "travel around a place to learn about it"], ["sunrise", "the time when the sun comes up"]],
             "As you read, notice the headings.",
             MC("How is the guide organised?", "in short sections with headings", ["as a story", "as a letter"], o="O7", skill=RD, reason="What to see / Getting around / Food / Top tip."),
             [EVQ("Which section tells you how to move around the town?", 3, 5, "Paragraph 3: Getting around."),
              ev(MC("Which sight is the most famous?", "the Japanese Covered Bridge", ["the market", "the beach"], o="O7", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which section gives advice about the crowds?", 5, 5, "Paragraph 5: Top tip."),
              ev(F("What local noodle dish does the writer recommend? Type its name.", "cao lau", "", "Paragraph 4.", sk=RD), 4)],
             [F("Paragraph 1: “the ancient town is ___ by thousands of people every year.” Type the past participle.", "visited", "", "is visited", sk=GD),
              F("Paragraph 2: “The Japanese Covered Bridge, ___ was built in the 1590s, …” Type the missing word.", "which", "", "which", sk=GD)],
             W2("Read to write: plan your own guide – write a title and three headings with one note each.", [("a title or welcome", "welcome|guide"), ("headings", "(what to see|getting around|food|top tip|where to)[\\s\\S]*(what to see|getting around|food|top tip|where to)")],
                "A guide to Hue\nWhat to see: the Citadel\nGetting around: bike\nFood: bun bo Hue", words=10, sent=(1, 6))),
    "4.9": R("Song (Camday)", "Read a song about a changing place and find its message.", "Lesson 4.9 Song lyrics (LB pp. 102–104)", "This song is about green places that disappear.",
             [["lane", "a narrow country road"], ["digger", "a big machine that digs the ground"], ["roam", "walk around freely"], ["seed", "a small thing that a plant grows from"]],
             "As you read, find the lines that are repeated.",
             MC("What is the song about?", "green places that are lost to roads and buildings", ["a holiday by the sea", "a football match"], o="O9", skill=RD, reason="The lane and the fields disappear."),
             [ev(MC("What lived by the pool?", "frogs", ["fish", "birds"], o="O9", skill=RD, reason="Verse 1: frogs that sang beside the pool."), 1),
              EVQ("Which part asks people to walk?", 2, 3, "The chorus (paragraph 2)."),
              ev(MC("What gives hope at the end of verse 2?", "kids still plant and grow seeds", ["more cars", "a new car park"], o="O9", skill=RD, reason="Verse 2: kids still plant and kids still grow."), 3),
              ev(F("Which word rhymes with 'came' in verse 1? Type it.", "name", "", "came / name", sk=SL), 1)],
             [F("Verse 2: “The fields ___ paved for one more street.” Type the verb.", "were", "", "were paved (passive)", sk=SL),
              F("Chorus: type the word that is repeated most: take the slow ___.", "road", "", "road", sk=SL)],
             W2("Read to write: add one more line to the chorus that rhymes with 'day'.", [("rhymes with day", "\\b(away|play|stay|way|say|today|grey|may|okay|bay)\\b"), ("writes a line", "\\w+\\s+\\w+\\s+\\w+")],
                "Walk with me and find a better way.", words=5, sent=(1, 3))),
}

STOPS = {
    "4.1": [K("O1", "In the opening text, what is everywhere in Copenhagen?", "bikes", "trams", "ferries", "bikes are everywhere."),
            K("O1", "Which word means “the money you pay for a journey”?", "fare", "passenger", "tram", "fare."),
            K("O1", "In a compound noun like 'bus stop', the first noun tells us …", "what kind or what for", "the colour", "the time", "bus stop = a stop for buses."),
            K("O1", "We were stuck in a traffic ___.", "jam", "stop", "path", "traffic jam."),
            K("O1", "Leave the car in the car ___.", "park", "stop", "jam", "car park."),
            K("O1", "Many people ___ to work by train.", "commute", "fare", "passenger", "commute."),
            K("O1", "Which is a compound noun?", "ticket office", "very fast", "go quickly", "ticket + office.")],
    "4.2": [K("O2", "In the opening text, what pulled the first buses?", "horses", "steam engines", "electricity", "the first buses were pulled by horses."),
            K("O2", "Which word means “make something for the first time”?", "invent", "introduce", "power", "invent."),
            K("O2", "We use the passive when …", "the action is more important than who did it", "we give advice", "we talk about the future", "The railway was opened in 1825."),
            K("O2", "The first public railway ___ opened in 1825.", "was", "were", "is", "One railway: was."),
            K("O2", "Canals ___ built to carry goods.", "were", "was", "are", "Plural: were."),
            K("O2", "The bridge was built ___ engineers.", "by", "from", "with", "by + who did it."),
            K("O2", "Which sentence is correct?", "The trams were introduced in 1880.", "The trams was introduced in 1880.", "The trams were introduce in 1880.", "were + past participle.")],
    "4.3": [K("O3", "In the opening text, how does the writer go to school?", "by tram", "by bus", "on foot", "I go to school by tram."),
            K("O3", "Which word means “with two floors”?", "double-decker", "high-speed", "network", "double-decker."),
            K("O3", "Which question asks about time?", "How long does it take?", "How far is it?", "How do you go?", "How long → time."),
            K("O3", "How ___ is it? – About 200 kilometres.", "far", "long", "much", "Distance → How far?"),
            K("O3", "It ___ three hours to get there.", "takes", "spends", "does", "It takes + time."),
            K("O3", "We went ___ foot.", "on", "by", "with", "on foot."),
            K("O3", "Which sentence is correct?", "I go to school on foot.", "I go to school by foot.", "I go to school with foot.", "on foot.")],
    "4.4": [K("O4", "In the opening text, which city is calmer and greener?", "Hue", "Ho Chi Minh City", "both", "Hue is calmer and greener."),
            K("O4", "Which word means “full of traffic”?", "congested", "elegant", "calm", "congested."),
            K("O4", "not as … as means …", "less than", "more than", "exactly the same", "It's not as busy = it's less busy."),
            K("O4", "Hue is ___ than Ho Chi Minh City.", "calmer", "more calm", "calmest", "Short adjective: calmer."),
            K("O4", "The new metro is ___ bigger than the old one.", "much", "very", "more", "much + comparative."),
            K("O4", "It's not as busy ___ the capital.", "as", "than", "like", "as … as."),
            K("O4", "Which sentence is correct?", "Moscow is bigger than St Petersburg.", "Moscow is more bigger than St Petersburg.", "Moscow is bigger as St Petersburg.", "bigger than.")],
    "4.5": [K("O5", "In the opening text, is Greenbridge a real city?", "no, it is imaginary", "yes, in Asia", "yes, in Europe", "Greenbridge is an imaginary city."),
            K("O5", "Which word means “take in liquid or gas”?", "absorb", "reduce", "frequently", "absorb."),
            K("O5", "Much and far before a comparative …", "make the difference bigger", "make it negative", "make it a question", "much more frequently."),
            K("O5", "The buses now run much ___ frequently.", "more", "most", "very", "much more frequently."),
            K("O5", "You don't travel ___ quickly by bike as by car.", "as", "so much", "more", "not as … as."),
            K("O5", "We use our cars far ___ often than we did.", "less", "fewer", "least", "far less often."),
            K("O5", "Which sentence is correct?", "The trains run much more frequently.", "The trains run much more frequent.", "The trains run very more frequently.", "adverb: frequently.")],
    "4.6": [K("O6", "In the opening text, what is Venice built on?", "more than a hundred small islands", "one big island", "a mountain", "built on more than a hundred small islands."),
            K("O6", "Which word means “a long, narrow boat used in Venice”?", "gondola", "barrier", "platform", "gondola."),
            K("O6", "Sentence adverbs like 'unfortunately' show …", "what the speaker thinks about the information", "the time", "the place", "good news, bad news, a surprise …"),
            K("O6", "___, the city is sinking. (bad news)", "Unfortunately", "Fortunately", "Luckily", "Bad news → Unfortunately."),
            K("O6", "___, there are plans to save it. (good news)", "Fortunately", "Unfortunately", "Sadly", "Good news → Fortunately."),
            K("O6", "___, the palaces stand on wooden platforms. (a surprise)", "Surprisingly", "Unfortunately", "Certainly", "A surprise → Surprisingly."),
            K("O6", "Which sentence is correct?", "Unfortunately, the city is sinking.", "Unfortunate, the city is sinking.", "Unfortunately the city sinking.", "Unfortunately + comma.")],
    "4.7": [K("O7", "In the opening guide, what was Hoi An once?", "a busy port", "a capital city", "a small farm", "one of the busiest ports in South-East Asia."),
            K("O7", "Which word means “a famous place that visitors want to see”?", "sight", "guide", "local", "sight."),
            K("O7", "A good guide has …", "short sections with headings", "one long paragraph", "a formal letter opening", "headings help visitors."),
            K("O7", "The town ___ founded hundreds of years ago.", "was", "is", "were", "past passive."),
            K("O7", "The bridge, ___ was built in the 1590s, is famous.", "which", "who", "where", "which = a thing."),
            K("O7", "I recommend ___ the market early.", "visiting", "to visit", "visit", "recommend + -ing."),
            K("O7", "Which sentence is correct?", "The old town is visited by thousands of people.", "The old town visited by thousands of people.", "The old town is visit by thousands of people.", "is + past participle.")],
    "4.9": [K("O9", "In the opening song, what lived beside the pool?", "frogs", "fish", "ducks", "frogs that sang beside the pool."),
            K("O9", "Which word means “the part of a song that is repeated”?", "chorus", "verse", "lyrics", "chorus."),
            K("O9", "The message of a song is …", "its main idea", "its title", "its last word", "message = main idea."),
            K("O9", "Which word rhymes with 'street'?", "beat", "road", "town", "street / beat."),
            K("O9", "The fields ___ paved for one more street.", "were", "was", "did", "Plural, past passive: were."),
            K("O9", "Saying the same words again and again is …", "repetition", "rhyme", "a verse", "repetition."),
            K("O9", "Which line has a rhyme?", "There was a lane behind my school, / With frogs that sang beside the pool", "Take the slow road home / Leave the car behind", "Don't let the green go / The fields were paved", "school / pool.")],
}

T28t = L("Track 28 · Two cities on the move", "Speakers describe Copenhagen and Singapore.", "cup:ge7/track28", [{"e": "🚲", "t": "Copenhagen"}, {"e": "🚤", "t": "Singapore"}])
T30t = L("Track 30 · Two Russian cities", "Lara tells Ana about her trip.", "cup:ge7/track30", [{"e": "🏙️", "t": "Moscow"}, {"e": "🏛️", "t": "St Petersburg"}])
T29t = L("Track 29 · Getting around Morocco", "Malik talks about travelling in Morocco.", "cup:ge7/track29", [{"e": "🇲🇦", "t": "Morocco"}, {"e": "🚄", "t": "Trains"}])
T31t = L("Track 31 · Venice", "A speaker talks about Venice.", "cup:ge7/track31", [{"e": "🚣", "t": "Venice"}, {"e": "🌊", "t": "Floods"}])
LA1 = [MC("Why do you get your money back when you return a city bike?", "you put in a coin to release it", ["you pay online", "it is a prize"], reason="All you need is a coin to release it. When you return it, you get your money back."),
       MC("What percentage of people commute by bike?", "41%", ["14%", "91%"], reason="Forty-one percent of the people who live in Copenhagen commute … by bike."),
       MC("What is the fare for a river taxi in Singapore?", "about $3", ["about $30", "it's free"], reason="The fare is about $3."),
       C("Complete the summary. (2 marks)", "In Copenhagen there are more bikes than {0}. Some cycle paths are raised above the level of the {1}.", ["people", "road"], "", "people / road", sk=LI)]
LA2 = [MC("What was Lara's first stop?", "Moscow", ["St Petersburg", "Venice"], reason="I flew to Moscow first."),
       MC("How many metro lines does St Petersburg have?", "five", ["sixteen", "two"], reason="There are only five lines."),
       MC("Who built the Winter Palace?", "Peter the Great", ["Catherine the Great", "Lara's family"], reason="built by Peter the Great and then extended by Catherine the Great"),
       C("Complete the summary. (2 marks)", "St Petersburg seemed quieter and {0} than Moscow, and it's not as {1} as Moscow.", ["calmer", "expensive"], "", "calmer / expensive", sk=LI)]
LB1 = [MC("Why has Malik lived in several countries?", "his parents are engineers", ["he is a student abroad", "his parents are teachers"], reason="My parents are both engineers."),
       MC("Who gets a cheaper train ticket?", "children under 12", ["people over 60", "students at university"], reason="if you're under 12, you get a cheaper ticket"),
       MC("How did the family get to the Atlas Mountains?", "by train and then a shared taxi", ["by plane", "by tram"], reason="We went to Marrakesh by train and then we went in a taxi, which we shared."),
       C("Complete the summary. (2 marks)", "The high-speed train is called Al-{0}. Malik is doing a school project on {1}.", ["Boraq", "transport"], "", "Boraq / transport", sk=LI)]
LB2 = [MC("Why does Venice have problems with tourists?", "there are too many of them", ["there are none", "they don't pay"], reason="There are just too many tourists."),
       F("By how many millimetres a year is Venice sinking? 1 to ___. Type a number.", "2|two", "", "1 to 2 millimetres per year", sk=LI),
       MC("What are vaporetti?", "public transport boats", ["gondolas for tourists", "bridges"], reason="public transport boats called vaporetti"),
       C("Complete the summary. (2 marks)", "There are 150 {0} in the city. To save Venice, people are building flood {1}.", ["canals", "barriers"], "", "canals / barriers", sk=LI)]
TXA = """The Sky Train
For years, Bangkok was famous for its traffic jams. A journey across the city in the rush hour could take two hours or more.
Then, in 1999, the first Skytrain line was opened. The trains run on rails high above the busy streets, so they never get stuck in traffic. Since then, many new lines have been built, and millions of passengers use them every week.
'Before the Skytrain, I left home at six to get to school on time,' says Ploy, aged 14. 'Now the journey takes thirty minutes, and I can sleep much later!'
Not everyone is happy, though. Some people think the fares are more expensive than the bus. But most people agree that the city moves far more quickly than it did twenty years ago."""
TXB = """The Floating Market Boats
In parts of the Mekong Delta in Vietnam, roads are less important than rivers. For hundreds of years, farmers have carried their fruit and vegetables to market by boat.
At the floating market of Cai Rang, near Can Tho, the boats arrive before sunrise. Each boat hangs a sample of what it sells on a tall pole, so buyers can see the pineapples or watermelons from far away.
Today, new bridges and roads have been built, and many people travel by motorbike. Surprisingly, the market is still busy. 'Boats are slower than motorbikes, but they can carry much more,' explains Mr Tuan, who has sold mangoes here for thirty years.
Unfortunately, the market is smaller than it was. 'Young people don't want to work on boats,' he says. 'I hope the market doesn't disappear.'"""
RA = [MC("What was Bangkok famous for?", "its traffic jams", ["its beaches", "its trams"], reason="Bangkok was famous for its traffic jams."),
      F("When was the first Skytrain line opened? Type the year.", "1999", "", "in 1999", sk=RD),
      MC("Why doesn't the Skytrain get stuck in traffic?", "it runs high above the streets", ["it runs at night", "it is very small"], reason="The trains run on rails high above the busy streets."),
      F("How long does Ploy's journey take now? Thirty ___. Type one word.", "minutes", "", "thirty minutes", sk=RD),
      MC("What do some people complain about?", "the fares", ["the noise", "the colour of the trains"], reason="Some people think the fares are more expensive than the bus."),
      F("In paragraph 2, 'them' refers to the ___. Type one word.", "lines|trains", "", "millions of passengers use them (the lines)", sk=RD),
      C("Evidence (2 marks): did Ploy leave home early before the Skytrain? Type yes or no, then copy the words that show it.", EV, ["yes", "/i left home at six/i || I left home at six"], "", "yes – “I left home at six”.", sk=RD),
      C("Evidence (2 marks): does the city move faster now? Type yes or no, then copy the words that show it.", EV, ["yes", "/far more quickly than it did twenty years ago/i || the city moves far more quickly than it did twenty years ago"], "", "yes – “the city moves far more quickly”.", sk=RD)]
RB = [MC("In parts of the Mekong Delta, what is more important than roads?", "rivers", ["railways", "motorbikes"], reason="roads are less important than rivers"),
      MC("When do the boats arrive at Cai Rang?", "before sunrise", ["at midday", "at night"], reason="the boats arrive before sunrise"),
      F("What does each boat hang on a tall pole? A ___ of what it sells. Type one word.", "sample", "", "a sample", sk=RD),
      MC("What has been built in the area?", "new bridges and roads", ["a metro", "an airport"], reason="new bridges and roads have been built"),
      F("What does Mr Tuan sell? Type one word.", "mangoes", "", "has sold mangoes", sk=RD),
      F("How long has Mr Tuan sold fruit at the market? ___ years. Type a number.", "30|thirty", "", "for thirty years", sk=RD),
      C("Evidence (2 marks): are boats faster than motorbikes? Type yes or no, then copy the words that show it.", EV, ["no", "/boats are slower than motorbikes/i || Boats are slower than motorbikes"], "", "no – “Boats are slower than motorbikes”.", sk=RD),
      C("Evidence (2 marks): is the market bigger now than in the past? Type yes or no, then copy the words that show it.", EV, ["no", "/the market is smaller than it was/i || the market is smaller than it was"], "", "no – “the market is smaller than it was”.", sk=RD)]
GA = [F("Use of English: We were stuck in a traffic ___.", "jam", "", "jam", sk=CN), F("Use of English: The first railway ___ opened in 1825.", "was", "", "was", sk=PP),
      F("Use of English: The first buses were ___ by horses. (pull)", "pulled", "", "pulled", sk=PP), F("Use of English: How ___ does the journey take?", "long", "", "long", sk=JQ),
      F("Use of English: Hue is ___ than Hanoi. (calm)", "calmer", "", "calmer", sk=CO), F("Use of English: It's not ___ busy as the capital.", "as", "", "as", sk=CO),
      F("Use of English: Buses run much ___ frequently than before.", "more", "", "more", sk=CV), F("Use of English: We drive far ___ often than we did.", "less", "", "less", sk=CV),
      F("Use of English: ___, the city is sinking. (bad news)", "Unfortunately", "", "Unfortunately", sk=SA),
      MC("Use of English: Choose the correct sentence.", "The canals were built by hand.", ["The canals was built by hand.", "The canals built by hand."], reason="were + past participle")]
GB = [F("Use of English: Buy your ticket at the ticket ___.", "office", "", "office", sk=CN), F("Use of English: Canals ___ built to carry goods.", "were", "", "were", sk=PP),
      F("Use of English: The tram network was ___ in 2012. (open)", "opened", "", "opened", sk=PP), F("Use of English: How ___ is it? – About 200 km.", "far", "", "far", sk=JQ),
      F("Use of English: The streets are ___ than before. (crowded)", "more crowded", "", "more crowded", sk=CO), F("Use of English: The metro is ___ bigger than the old one.", "much|far", "", "much", sk=CO),
      F("Use of English: You don't travel ___ quickly by bike as by car.", "as", "", "as", sk=CV), F("Use of English: The metro gets you there much ___. (fast)", "faster", "", "faster", sk=CV),
      F("Use of English: ___, there are plans to help. (good news)", "Fortunately|Luckily", "", "Fortunately", sk=SA),
      MC("Use of English: Choose the correct sentence.", "I go to school on foot.", ["I go to school by foot.", "I go to school with foot."], reason="on foot")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about something in your town that was built or opened in the past. Use the past simple passive.",
            [("past simple passive", "\\b(was|were)\\s+(built|opened|founded|made|designed|introduced)\\b"), ("names a place", "bridge|school|station|market|museum|park|road|temple|pagoda|church|library|hospital|airport|town|city")],
            "The new bridge was opened in 2015.", words=6, sent=(1, 1), o="O2", hint="was / were + past participle")
    q28 = W("Q28 (2 marks). Write TWO sentences comparing two ways of travelling: one with a comparative adjective and one with not as … as.",
            [("a comparative adjective", "\\b\\w+er than\\b|more \\w+ than"), ("not as … as", "not \\w*\\s*as \\w+ as|n't \\w+ as \\w+ as")],
            "The train is more comfortable than the bus. The bus is not as fast as the train.", words=12, sent=(2, 2), o="O4", hint="-er / more … than; not as … as")
    q29 = W("Q29 (6 marks). Write a short guide to your town or city for young visitors (80–100 words). Use headings, give facts and advice, and say how to get around.",
            [("Content: what to see", "see|visit|museum|market|park|temple|pagoda|beach|bridge|lake"), ("Content: getting around", "bus|bike|walk|foot|taxi|metro|tram|motorbike|boat"),
             ("Organisation: headings or sections", "what to see|getting around|food|top tip|welcome"), ("Organisation: advice for visitors", "recommend|you should|don't miss|try|avoid"),
             ("Language: a passive", "\\b(is|are|was|were)\\s+\\w+(ed|en|lt|wn)\\b"), ("Language: a comparative or sentence adverb", "fortunately|unfortunately|surprisingly|certainly|\\w+er than|more \\w+ than")],
            "Welcome to Hue!\nWhat to see: The Citadel, which was built in the 19th century, is the most famous sight. The royal tombs are also very impressive.\nGetting around: Fortunately, Hue is much calmer than Hanoi, so you can cycle almost everywhere. Boats on the Perfume River are slower than bikes, but they are great fun.\nFood: Try bun bo Hue, a spicy noodle soup.\nTop tip: I recommend visiting the Citadel early in the morning, when it is cooler.",
            words=70, sent=(5, 12), o="O7", hint="Headings: What to see / Getting around / Food / Top tip")
    return [q27, q28, q29]


TESTS = {4: (paper((T28t, LA1), (T30t, LA2), TXA, RA, GA, writing_set()), paper((T29t, LB1), (T31t, LB2), TXB, RB, GB, writing_set()))}
