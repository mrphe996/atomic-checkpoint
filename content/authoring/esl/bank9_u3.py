# -*- coding: utf-8 -*-
"""Camday ESL Stage 9 · Unit 3 Tourism: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE9 recordings (Tracks 14–18); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

CN, AR, PCP, CA = "Compound nouns and multi-word verbs", "Words for art and architecture", "Past continuous passive", "Compound adjectives"
ENV, PA, TB, SET = "Environment words", "Participle adjectives", "Writing a travel blog", "Describing a setting"

# ================================================================== 3.1 compound nouns + multi-word verbs (Track 14)
T14 = L("Track 14 · Holiday plans", "Four students talk about their holidays this year.", "cup:ge9/track14",
        [{"e": "🏖️", "t": "Beach"}, {"e": "⛺", "t": "Camping"}, {"e": "🎢", "t": "Theme park"}])
L31 = lis([MC("Listen to Track 14. Where is Bruno going this year?", "Vietnam", ["Japan", "Croatia"], o="O1", skill=LI, reason="This year, we're going to Vietnam."),
           MC("Listen again. What kind of hotel is Bruno staying at?", "an eco hotel near a beach", ["a big city hotel", "a hotel in the mountains"], o="O1", skill=CN, reason="We're staying at an eco hotel near a beach."),
           MC("Listen again. Why can the student who is going to Jeddah catch up with people there?", "her cousins live there", ["her school friends are on holiday there", "her teacher lives there"], o="O1", skill=CN, reason="My cousins live there, so I can catch up with them."),
           MC("Listen again. Why does the student going camping near Mount Fuji like going back to the same place?", "you know what to expect", ["it is cheap", "it is always sunny"], o="O1", skill=LI, reason="because you know what to expect"),
           MC("Listen again. What will Anya's family do every night in Dubrovnik?", "eat out", ["go swimming", "watch films"], o="O1", skill=CN, reason="we'll eat out every night")], T14)
P31 = [F("Example: You can go ice skating.\nNow you: We're staying at a ___ near the lake. (a place for tents)", "campsite", "", "compound noun", sk=CN),
       F("The hotel has a big swimming ___.", "pool", "", "-ing + noun", sk=CN), F("My cousins live there, so I can ___ up with them.", "catch", "", "catch up with", sk=CN),
       F("We'll ___ out every night. (eat in restaurants)", "eat", "", "eat out", sk=CN), F("I fell off and ___ up going to the doctor.", "ended", "", "end up + -ing", sk=CN),
       F("I'm looking ___ to hearing their news.", "forward", "", "look forward to", sk=CN),
       F("Type the words: a large park with rides and games. (two words)", "theme park|a theme park", "t… p…", "theme park", sk="Vocabulary"),
       F("My parents find it hard to ___ time off work.", "take", "", "take time off", sk=CN), F("You can look ___ the shops. (visit them one by one)", "round|around", "", "look round", sk=CN),
       F("There are hot ___ near the campsite. (where hot water comes out of the ground)", "springs", "", "adjective + noun", sk=CN),
       F("Find the mistake. Type the whole sentence correctly: “I'm looking forward to see my cousins.”", "I'm looking forward to seeing my cousins|I am looking forward to seeing my cousins", "", "look forward to + -ing", sk=CN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “We went on a sightseeings tour.”", "We went on a sightseeing tour", "", "noun + noun", sk=CN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I ended up to go to the doctor.”", "I ended up going to the doctor", "", "end up + -ing", sk=CN, d="H"),
       F("Type the words: a visit to a place and back on the same day. (two words)", "day trip|a day trip", "d… t…", "day trip", sk="Vocabulary"),
       F("Type the word: visiting famous or interesting places.", "sightseeing", "s…", "sightseeing", sk="Vocabulary"),
       C("Complete the text.", "This summer we're going camping. We'll stay at a {0} near a lake. I'm looking {1} to it! My cousins are coming too, so I can catch {2} with them. Last year we went water-skiing and I ended {3} with a cut lip!",
         ["campsite", "forward", "up", "up"], "compound nouns and multi-word verbs", "campsite / forward / up / up", sk=CN, d="H"),
       F("Practice: We're going ___ a boat trip. (go + preposition)", "on", "", "go on a boat trip", sk=CN),
       F("Write one sentence about a holiday plan with a compound noun (e.g. day trip, theme park, campsite).", "/\\b(day trip|theme park|campsite|swimming pool|water sports|hot springs|boat trip|sightseeing|beach umbrella|ice skating)\\b/i", "We're going on a …", "We're going on a day trip to a theme park near Ho Chi Minh City.", sk=CN, d="H",
         ans="We're going on a day trip to a theme park near Ho Chi Minh City."),
       F("Write one sentence with a multi-word verb (catch up with, look forward to, end up, eat out, look round).", "/\\b(catch(ing)? up with|look(ing)? forward to|end(ed)? up|eat(ing)? out|look(ing)? round)\\b/i", "I'm looking forward to …", "I'm looking forward to catching up with my old friends.", sk=CN, d="H",
         ans="I'm looking forward to catching up with my old friends."),
       W("Write 3–4 sentences about your plans for the next holiday. Use at least two compound nouns and two multi-word verbs.",
         [("uses a compound noun", "\\b(day trip|theme park|campsite|swimming pool|water sports|hot springs|boat trip|sightseeing|beach|ice skating|national park)\\b"), ("uses a multi-word verb", "\\b(catch up with|looking forward to|look forward to|end up|ended up|eat out|look round|take time off)\\b")],
         "In the summer holidays my family is going on a day trip to the hot springs. Then we're staying at a campsite in a national park. I'm really looking forward to it. My cousins are coming too, so I can catch up with them.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: My cousins live there, so I can ___ up with them.", "catch", "", "catch up with", sk=CN),
       F("Review: We're staying at a ___. (place for tents)", "campsite", "", "compound noun", sk=CN),
       MC("Review: which sentence is correct?", "I ended up going to the doctor.", ["I ended up go to the doctor.", "I ended to go to the doctor."], o="O1", skill=CN, reason="end up + -ing."),
       ]
BANK_31 = {"r": L31[:2] + P31[0:5], "p": L31[2:] + P31[5:16], "a": P31[16:19], "m": P31[19:]}

# ================================================================== 3.2 art and architecture (light)
P32 = [F("The emperor lived in a huge ___.", "palace", "", "palace", sk=AR), F("An emperor was buried in this ___.", "tomb", "", "tomb", sk=AR),
       F("Look up! The ___ is painted gold.", "ceiling", "", "ceiling", sk=AR), F("Type the word: a tall religious building with many roofs.", "pagoda|a pagoda", "p…", "pagoda", sk="Vocabulary"),
       MC("What does 'citadel' mean in 'The citadel has high walls and four gates'?", "a strong castle that protects a city", ["a garden", "a market"], o="O2", skill=AR, reason="walls and gates are clues."),
       MC("Which clue helps you guess 'carvings' in 'stone carvings of elephants and horses'?", "stone … of elephants and horses", ["the word 'and'", "the full stop"], o="O2", skill=AR, reason="the material and the shapes."),
       F("Find the mistake. Type the whole sentence correctly: “The cieling is covered in dragons.”", "The ceiling is covered in dragons", "", "spelling: ceiling", sk=AR, d="H"),
       F("Write one sentence about a historic building in your country. Use one of: palace, tomb, citadel, gate, pagoda, carving, ceiling.", "/\\b(palace|tomb|citadel|gate|pagoda|carvings?|ceiling)\\b[\\s\\S]{5,}/i", "The … has …", "The One Pillar Pagoda in Hanoi looks like a lotus flower.", sk=AR, d="H",
         ans="The One Pillar Pagoda in Hanoi looks like a lotus flower.")]
BANK_32 = {"r": P32[:7], "p": P32[7:]}

# ================================================================== 3.3 past continuous passive (Track 15)
T15 = L("Track 15 · How was your holiday?", "Three friends talk about holidays where not everything went well.", "cup:ge9/track15",
        [{"e": "✈️", "t": "Flight"}, {"e": "🔥", "t": "Wildfire"}, {"e": "🚗", "t": "Car"}])
L33 = lis([MC("Listen to Track 15. Why did Francisco's holiday get off to a bad start?", "his brother overslept and didn't pick them up", ["they lost their passports", "it was raining"], o="O3", skill=LI, reason="He overslept, so we had to get a taxi"),
           MC("Listen again. Why did the plane turn back?", "there was a problem with one of the engines", ["a passenger was ill", "the weather was bad"], o="O3", skill=LI, reason="there was a problem with one of the engines"),
           MC("Listen again. Why did they wait three hours for the second plane?", "it was being cleaned and refuelled", ["the pilot was late", "the airport was closed"], o="O3", skill=PCP, reason="while it was being cleaned and refuelled"),
           MC("Listen again. Why couldn't Li use the swimming pool?", "it was being repaired", ["it was too cold", "it was closed at night"], o="O3", skill=PCP, reason="it was being repaired, so we couldn't use it"),
           MC("Listen again. What happened while Sasha's car was being fixed?", "a family invited them into their house", ["they walked to the waterfall", "they went back to the hotel"], o="O3", skill=PCP, reason="we were invited into the house … while the car was being fixed")], T15)
P33 = [F("Example: The pool was being repaired.\nNow you: The cars ___ being stopped. (plural)", "were", "", "were being", sk=PCP),
       F("We waited while the plane was being ___. (clean)", "cleaned", "", "past participle", sk=PCP), F("While the car was being ___, we had tea. (fix)", "fixed", "", "past participle", sk=PCP),
       F("The road ___ being repaired, so we took another route.", "was", "", "was being", sk=PCP), F("The rooms were ___ cleaned when we arrived.", "being", "", "were being", sk=PCP),
       F("The plane was being ___ when we boarded. (refuel)", "refuelled", "", "British spelling", sk=PCP),
       F("Type the words: stop working (a car or machine). (two words)", "break down", "b… d…", "break down", sk="Vocabulary"),
       F("The tourists ___ being shown round the palace.", "were", "", "were being", sk=PCP), F("The bridge was being ___ so we couldn't cross. (build)", "built", "", "irregular participle", sk=PCP),
       F("Our bags were being ___ when the bus left. (load)", "loaded", "", "past participle", sk=PCP),
       F("Find the mistake. Type the whole sentence correctly: “The pool was repairing, so we couldn't swim.”", "The pool was being repaired, so we couldn't swim|The pool was being repaired, so we could not swim", "", "passive", sk=PCP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “All the cars was being stopped.”", "All the cars were being stopped", "", "were with plural", sk=PCP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The plane was been cleaned.”", "The plane was being cleaned", "", "being, not been", sk=PCP, d="H"),
       F("Type the word: sleep longer than you planned.", "oversleep", "o…", "oversleep", sk="Vocabulary"),
       F("Type the word: a fire that spreads quickly through forest or grass.", "wildfire|a wildfire", "w…", "wildfire", sk="Vocabulary"),
       C("Complete the text.", "Our holiday got off to a bad start. When we arrived, our room {0} (clean). The next day we couldn't visit the museum because it {1} (paint). On the way home, our car broke down. While it {2} (fix), the mechanic's family gave us lunch. All the other cars {3} (send) another way.",
         ["was being cleaned", "was being painted", "was being fixed", "were being sent"], "past continuous passive", "was being cleaned / was being painted / was being fixed / were being sent", sk=PCP, d="H"),
       F("Practice: Lunch was being ___ when we arrived. (serve)", "served", "", "past participle", sk=PCP),
       F("Write one sentence about a problem on a trip. Use was being or were being.", "/\\b(was|were) being \\w+(ed|en|n|t)\\b/i", "… was being …", "We couldn't use the lift because it was being repaired.", sk=PCP, d="H",
         ans="We couldn't use the lift because it was being repaired."),
       F("Write one sentence with While … was being … .", "/\\bwhile\\b[\\s\\S]*\\b(was|were) being \\w+/i", "While the … was being …, we …", "While the bus was being fixed, we played cards.", sk=PCP, d="H",
         ans="While the bus was being fixed, we played cards."),
       W("Describe a holiday or school trip where something went wrong (3–4 sentences). Use the past continuous passive at least twice.",
         [("uses was / were being", "\\b(was|were) being \\w+"), ("uses it twice", "(\\b(was|were) being \\w+[\\s\\S]*){2}")],
         "On our school trip to Hue, things went wrong at the start. The bus was being repaired, so we left two hours late. When we finally arrived, the palace gates were being painted and we couldn't go in. In the end we visited a pagoda instead.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: The pool was being ___. (repair)", "repaired", "", "past participle", sk=PCP),
       F("Review: The cars ___ being stopped.", "were", "", "were being", sk=PCP),
       MC("Review: which sentence is correct?", "The plane was being cleaned.", ["The plane was been cleaned.", "The plane was cleaning."], o="O3", skill=PCP, reason="was being + past participle."),
       ]
BANK_33 = {"r": L33[:2] + P33[0:5], "p": L33[2:] + P33[5:16], "a": P33[16:19], "m": P33[19:]}

# ================================================================== 3.4 compound adjectives (Track 16)
T16 = L("Track 16 · Responsible tourism", "A radio presenter interviews an expert on responsible tourism.", "cup:ge9/track16",
        [{"e": "🏨", "t": "Where to stay"}, {"e": "🍜", "t": "Local food"}, {"e": "🎁", "t": "Souvenirs"}])
L34 = lis([MC("Listen to Track 16. Is Dr Benavides against tourism?", "no", ["yes", "only in cities"], o="O4", skill=LI, reason="we're not against tourism"),
           MC("Listen again. What is a simple example of irresponsible tourism?", "leaving litter", ["taking photos", "staying in a hotel"], o="O4", skill=LI, reason="you leave litter … instead of taking it home"),
           MC("Listen again. Where does she suggest staying?", "family-run hotels owned by local people", ["big international hotels", "campsites only"], o="O4", skill=CA, reason="family-run hotels, that sort of thing"),
           MC("Listen again. What should you avoid buying as a souvenir?", "wildlife products such as coral and shells", ["handmade objects", "local spices"], o="O4", skill=LI, reason="Avoid wildlife products."),
           MC("Listen again. What souvenir did she buy in South Africa?", "a scorpion made from wire and beads", ["a glass necklace", "a dried starfish"], o="O4", skill=CA, reason="a scorpion made from wire and beautiful dark blue beads")], T16)
P34 = [F("Example: We stayed in a family-run hotel.\nNow you: Be ___ and try new food. (happy to try new ideas)", "open-minded", "", "compound adjective", sk=CA),
       F("I bought a ___ bag. (made by hand)", "handmade|hand-made", "", "compound adjective", sk=CA), F("We went on a ___ holiday. (two weeks)", "two-week", "", "number + singular noun", sk=CA),
       F("Hoi An is a ___ town. (known by many people)", "well-known", "", "compound adjective", sk=CA), F("Choose ___ hotels. (good for the environment)", "eco-friendly", "", "compound adjective", sk=CA),
       F("It was a ___ journey. (three hours)", "three-hour", "", "number + singular noun", sk=CA),
       F("Type the word: something you buy to remember a place.", "souvenir|a souvenir", "s…", "souvenir", sk="Vocabulary"),
       F("She's a ___ girl. (fifteen years old)", "fifteen-year-old", "", "number + singular noun", sk=CA), F("We ate ___ food at the market. (cooked at home)", "home-cooked|homemade|home-made", "", "compound adjective", sk=CA),
       F("Some species of seahorse are ___.", "endangered", "", "endangered", sk=CA),
       F("Find the mistake. Type the whole sentence correctly: “We went on a two-weeks holiday.”", "We went on a two-week holiday", "", "singular noun", sk=CA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Be open-mind about local food.”", "Be open-minded about local food", "", "-ed", sk=CA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “We stayed in a family-running hotel.”", "We stayed in a family-run hotel", "", "past participle", sk=CA, d="H"),
       F("Type the words: the money and jobs in one area. (two words)", "local economy|the local economy", "l… e…", "local economy", sk="Vocabulary"),
       F("Type the word: something useful, such as water or energy.", "resource|a resource", "r…", "resource", sk="Vocabulary"),
       C("Complete the text.", "Last year we went on a {0} (ten days) trip. We stayed in a {1} (run by a family) guesthouse and ate {2} (made at home) food every night. I bought a {3} (made by hand) basket.",
         ["ten-day", "family-run", "homemade|home-made|home-cooked", "handmade|hand-made"], "compound adjectives", "ten-day / family-run / homemade / handmade", sk=CA, d="H"),
       F("Practice: It's a ___ walk to the beach. (five minutes)", "five-minute", "", "number + singular noun", sk=CA),
       F("Write one sentence with a compound adjective with a number (e.g. two-week, three-hour).", "/\\b\\w+-(day|week|hour|minute|year|month|kilometre|metre)(-old)?\\b/i", "We went on a …", "We went on a three-day trip to Ha Long Bay.", sk=CA, d="H",
         ans="We went on a three-day trip to Ha Long Bay."),
       F("Write one piece of advice for tourists with a compound adjective.", "/\\b(family-run|open-minded|handmade|hand-made|eco-friendly|locally[- ]made|well-known|home-cooked|homemade)\\b/i", "Stay in …", "Stay in family-run guesthouses so the money goes to local people.", sk=CA, d="H",
         ans="Stay in family-run guesthouses so the money goes to local people."),
       W("Give a visitor to your country 3–4 tips for being a responsible tourist. Use at least three compound adjectives.",
         [("uses a compound adjective", "\\b\\w+-\\w+\\b|\\bhandmade\\b"), ("uses three", "((\\b\\w+-\\w+\\b|\\bhandmade\\b)[\\s\\S]*){3}")],
         "Stay in a family-run homestay, not a big hotel. Be open-minded and try home-cooked food at local markets. Buy handmade souvenirs from the people who made them. Remember that a two-minute shower saves a lot of water.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: We stayed in a ___ guesthouse. (run by a family)", "family-run", "", "compound adjective", sk=CA),
       F("Review: It was a ___ flight. (two hours)", "two-hour", "", "number + singular noun", sk=CA),
       MC("Review: which sentence is correct?", "We went on a ten-day trip.", ["We went on a ten-days trip.", "We went on a ten day's trip."], o="O4", skill=CA, reason="number + singular noun."),
       ]
BANK_34 = {"r": L34[:2] + P34[0:5], "p": L34[2:] + P34[5:16], "a": P34[16:19], "m": P34[19:]}

# ================================================================== 3.5 environment words (light)
P35 = [F("People who work without pay are ___.", "volunteers", "", "volunteer", sk=ENV), F("Protecting nature is called ___.", "conservation", "", "conservation", sk=ENV),
       F("The forest is the natural ___ of the gibbon.", "habitat", "", "habitat", sk=ENV), F("Type the word: a baby animal that has just come out of its egg.", "hatchling|a hatchling", "h…", "hatchling", sk="Vocabulary"),
       MC("Which word means 'the variety of living things in a place'?", "biodiversity", ["habitat", "species"], o="O5", skill=ENV, reason="biodiversity."),
       MC("Which sentence is correct?", "There are many species of birds here.", ["There are many specie of birds here.", "There are many spices of birds here."], o="O5", skill=ENV, reason="species is singular and plural."),
       F("Find the mistake. Type the whole sentence correctly: “The work was hard but very rewarded.”", "The work was hard but very rewarding", "", "-ing for the cause", sk=ENV, d="H"),
       F("Write one sentence about a conservation project. Use one of: volunteer, habitat, species, conservation, endangered.", "/\\b(volunteers?|habitat|species|conservation|endangered|biodiversity)\\b[\\s\\S]{5,}/i", "Volunteers …", "Volunteers plant trees to protect the habitat of endangered monkeys.", sk=ENV, d="H",
         ans="Volunteers plant trees to protect the habitat of endangered monkeys.")]
BANK_35 = {"r": P35[:7], "p": P35[7:]}

# ================================================================== 3.6 participle adjectives (Track 17)
T17 = L("Track 17 · A debate on tourism", "Students debate the motion 'Tourism is a good thing'.", "cup:ge9/track17",
        [{"e": "👍", "t": "For"}, {"e": "👎", "t": "Against"}, {"e": "🗣️", "t": "Debate"}])
L36 = lis([MC("Listen to Track 17. What is the motion?", "Tourism is a good thing.", ["Tourists should stay at home.", "Hotels are too expensive."], o="O6", skill=LI, reason="The motion is: 'Tourism is a good thing'."),
           MC("Listen again. How can local people earn money from tourism, according to the first team?", "by renting out rooms in their houses", ["by selling their cars", "by teaching tourists"], o="O6", skill=LI, reason="earn money by renting out rooms in their houses"),
           MC("Listen again. How does tourism affect people's minds, according to the first team?", "it opens your mind to other cultures", ["it makes people tired", "it makes people forget their own culture"], o="O6", skill=PA, reason="Tourism opens your mind and your eyes to other cultures"),
           MC("Listen again. Which places sometimes have more tourists than residents?", "the Greek islands, the Maldives and Venice", ["Paris, London and Rome", "Hanoi, Bangkok and Tokyo"], o="O6", skill=LI, reason="the Greek islands, the Maldives or Venice"),
           MC("Listen again. Why are tourism jobs not so good, according to the second team?", "they are part-time and only for part of the year", ["they are too well paid", "they are only for older people"], o="O6", skill=LI, reason="jobs are only part-time and for part of the year")], T17)
P36 = [F("Example: The trip was exciting. I was excited.\nNow you: Residents are ___ by the noise. (annoy)", "annoyed", "", "-ed for feelings", sk=PA),
       F("Rising prices are ___ for local families. (worry)", "worrying", "", "-ing for the cause", sk=PA), F("I was ___ by the old town. (amaze)", "amazed", "", "-ed for feelings", sk=PA),
       F("The litter on the beach is ___. (disgust)", "disgusting", "", "-ing for the cause", sk=PA), F("We were ___ when the tour was cancelled. (disappoint)", "disappointed", "", "-ed for feelings", sk=PA),
       F("The guide's talk was ___. (interest)", "interesting", "", "-ing for the cause", sk=PA),
       F("Type the word: the idea that people argue for or against in a debate.", "motion|the motion", "m…", "motion", sk="Vocabulary"),
       F("Volunteers find the work ___. (reward)", "rewarding", "", "-ing for the cause", sk=PA), F("I'm ___ in other cultures. (interest)", "interested", "", "-ed for feelings", sk=PA),
       F("The long queue was really ___. (annoy)", "annoying", "", "-ing for the cause", sk=PA),
       F("Find the mistake. Type the whole sentence correctly: “I was very interesting in the museum.”", "I was very interested in the museum", "", "-ed for feelings", sk=PA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The noise is annoyed for residents.”", "The noise is annoying for residents", "", "-ing for the cause", sk=PA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “We were exciting about the trip.”", "We were excited about the trip", "", "-ed for feelings", sk=PA, d="H"),
       F("Type the word: roads, water and power that a place needs.", "infrastructure", "i…", "infrastructure", sk="Vocabulary"),
       F("Type the word: a person who lives in a place.", "resident|a resident", "r…", "resident", sk="Vocabulary"),
       C("Complete the text.", "Tourism can be {0} (excite) for visitors, but residents are often {1} (annoy) by crowds. The rise in house prices is {2} (worry), and many people are {3} (disappoint) that old traditions are disappearing.",
         ["exciting", "annoyed", "worrying", "disappointed"], "participle adjectives", "exciting / annoyed / worrying / disappointed", sk=PA, d="H"),
       F("Practice: The view from the top was ___. (amaze)", "amazing", "", "-ing for the cause", sk=PA),
       F("Write one sentence about how tourists make residents feel. Use an -ed adjective.", "/\\b(annoyed|worried|frustrated|disappointed|tired|excited|pleased|interested|amazed|surprised|bored)\\b/i", "Residents are …", "Residents are annoyed when tourists leave litter.", sk=PA, d="H",
         ans="Residents are annoyed when tourists leave litter."),
       F("Write one sentence about travel with an -ing adjective.", "/\\b(exciting|interesting|amazing|rewarding|worrying|annoying|disappointing|tiring|surprising|fascinating|boring|relaxing)\\b/i", "Travelling is …", "Travelling to new places is exciting and rewarding.", sk=PA, d="H",
         ans="Travelling to new places is exciting and rewarding."),
       W("Is tourism a good thing for your town or city? Write 3–4 sentences giving both sides. Use at least two -ing adjectives and two -ed adjectives.",
         [("uses -ing adjectives", "(\\b(exciting|interesting|amazing|rewarding|worrying|annoying|disappointing|tiring|surprising|fascinating|relaxing|boring)\\b[\\s\\S]*){2}"),
          ("uses -ed adjectives", "(\\b(annoyed|worried|frustrated|disappointed|tired|excited|pleased|interested|amazed|surprised|bored)\\b[\\s\\S]*){2}")],
         "Tourism in my city is exciting, and many visitors are amazed by our old temples. Shop owners are pleased because they earn more money. On the other hand, the traffic is annoying, and some residents are worried about rising prices. The increase in litter is also worrying.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I was ___ by the view. (amaze)", "amazed", "", "-ed for feelings", sk=PA),
       F("Review: The trip was ___. (excite)", "exciting", "", "-ing for the cause", sk=PA),
       MC("Review: which sentence is correct?", "Residents are annoyed by the noise.", ["Residents are annoying by the noise.", "Residents are annoy by the noise."], o="O6", skill=PA, reason="-ed for feelings."),
       ]
BANK_36 = {"r": L36[:2] + P36[0:5], "p": L36[2:] + P36[5:16], "a": P36[16:19], "m": P36[19:]}

# ================================================================== 3.7 travel blog (light)
P37 = [F("We ___ off at six in the morning.", "set", "", "set off", sk=TB), F("After breakfast we headed ___ the mountains.", "for", "", "head for", sk=TB),
       F("While we ___ cycling, it started to rain.", "were", "", "past continuous", sk=TB), F("Type the word: the best part of something.", "highlight|the highlight", "h…", "highlight", sk="Vocabulary"),
       MC("Which is the best title for a travel blog entry?", "Day 3: Lakes and lanterns", ["My blog", "Text"], o="O7", skill=TB, reason="short and specific"),
       MC("Which sentence gives background in a blog?", "The mist was still lying on the fields.", ["We set off at six.", "We reached the lake."], o="O7", skill=TB, reason="past continuous for background"),
       F("Find the mistake. Type the whole sentence correctly: “While we cycled, it was starting to rain.”", "While we were cycling, it started to rain", "", "past continuous + past simple", sk=TB, d="H"),
       F("Write one blog sentence about the highlight of a trip.", "/\\b(highlight|best (part|moment|thing))\\b[\\s\\S]{5,}/i", "The highlight was …", "The highlight of the day was swimming under a waterfall.", sk=TB, d="H",
         ans="The highlight of the day was swimming under a waterfall.")]
BANK_37 = {"r": P37[:7], "p": P37[7:]}

# ================================================================== 3.9 fiction (Track 18, light)
T18 = L("Track 18 · Fiction: the beginning of a summer story", "You will hear the beginning of a novel about a grandmother and a child on a small island.", "cup:ge9/track18",
        [{"e": "🏝️", "t": "Island"}, {"e": "👵", "t": "Grandmother"}, {"e": "🌧️", "t": "Rain"}])
L39 = lis([MC("Listen to Track 18. In which month does the story begin?", "July", ["June", "August"], o="O9", skill=LI, reason="an early, very warm morning in July"),
           MC("Listen again. What had happened during the night?", "it had rained", ["it had snowed", "there had been a storm at sea"], o="O9", skill=SET, reason="it had rained during the night"),
           MC("Listen again. What does the writer compare the plants below the veranda to?", "a rain forest", ["a desert", "a garden in a city"], o="O9", skill=SET, reason="was like a rain forest")], T18)
P39 = [F("The river ___ shining in the early sun.", "was", "", "past continuous background", sk=SET), F("Birds were ___ from the trees. (call)", "calling", "", "past continuous", sk=SET),
       F("The air smelt ___ smoke and mud.", "of", "", "smell of", sk=SET), F("Type the word: not deep.", "shallow", "s…", "shallow", sk="Vocabulary"),
       W("Write the opening of a story (6–8 sentences) set in a place you know well. Use the senses and the past continuous for background, and end with a short sentence that shows a character's feelings.",
         [("uses the past continuous", "(\\b(was|were) \\w+ing\\b[\\s\\S]*){2}"), ("uses the senses", "\\b(smell|smelt|sound|heard|hear|saw|see|felt|feel|taste|cold|warm|bright|noisy|quiet)\\w*\\b")],
         "It was a hot afternoon in the old market. Vendors were shouting prices, and motorbikes were weaving between the stalls. The air smelt of grilled pork and ripe mangoes. Minh was standing beside his mother's fruit stall, counting coins in a tin. A girl in a school uniform was watching him from across the street. She was holding a lost puppy. Minh stopped counting. He knew that puppy.",
         words=50, sent=(6, 10), sk="Writing", d="VH")]
BANK_39 = {"r": L39 + P39[:4], "p": P39[4:]}

BANK = {"3.1": BANK_31, "3.2": BANK_32, "3.3": BANK_33, "3.4": BANK_34, "3.5": BANK_35, "3.6": BANK_36, "3.7": BANK_37, "3.9": BANK_39}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 9, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "3.1": R("Class survey", "Read a class survey about holidays and notice compound nouns and multi-word verbs.", "Lesson 3.1 (LB pp. 56–57)", "Where are you going this summer?",
             [["survey", "a set of questions asked to many people"], ["grandparents", "the parents of your mother or father"], ["board", "a flat piece of wood or plastic"], ["prefer", "like one thing more than another"]],
             "As you read, find where each student is going.",
             MC("What is the survey about?", "students' summer holiday plans", ["school rules", "a sports day"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("Where is Linh going?", "on a day trip to the hot springs", ["to Singapore", "to a campsite"], o="O1", skill=CN, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about a student who is staying at home?", 4, 5, "Paragraph 4.", o="O1"),
              ev(MC("Why is Quan looking forward to the trip?", "he didn't want to come home last year", ["he has never been camping", "his friends are going"], o="O1", skill=CN, reason="Paragraph 2."), 2),
              ev(MC("Who will Mai catch up with?", "her cousins", ["her grandparents", "her teacher"], o="O1", skill=CN, reason="Paragraph 3."), 3)],
             [F("Paragraph 2: “I'm really looking ___ to going back”. Type one word.", "forward", "", "look forward to", sk=CN),
              F("Paragraph 4: “I fell off a board and ___ up with a cut lip”. Type one word.", "ended", "", "end up", sk=CN)],
             W2("Read to write: write two sentences about your summer plans. Use a compound noun and a multi-word verb.", [("uses a multi-word verb", "\\b(catch up with|looking forward to|look forward to|end up|eat out|look round)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I'm going on a day trip to a theme park with my class. I'm really looking forward to it.")),
    "3.2": R("Travel blog", "Read a teenager's blog about a cycling trip and learn words for art and architecture.", "Lesson 3.2 (LB pp. 58–59)", "Can old buildings be exciting?",
             [["groan", "make a low sound because you are unhappy"], ["enormous", "very big"], ["mountain pass", "a road over a mountain"], ["lantern", "a light with a cover, often made of paper"]],
             "As you read, find how the writer's feelings change.",
             MC("What is the blog about?", "a five-day cycling trip in central Vietnam", ["a school sports day", "a cooking class"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("What did the writer think of the trip at first?", "it sounded boring", ["it sounded exciting", "it sounded dangerous"], o="O2", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about the hardest part of the trip?", 4, 5, "Paragraph 4.", o="O2"),
              ev(MC("What is covered in painted dragons?", "a ceiling in the palace", ["the citadel walls", "the pagoda"], o="O2", skill=AR, reason="Paragraph 2."), 2),
              ev(MC("What did the tomb look like?", "a park with lakes and carvings", ["a small house", "a tall tower"], o="O2", skill=AR, reason="Paragraph 3."), 3)],
             [F("Paragraph 2: “you go in through enormous ___”. Type one word.", "gates", "", "gate", sk=AR),
              F("Paragraph 3: “stone ___ of elephants and horses”. Type one word.", "carvings", "", "carving", sk=AR)],
             W2("Read to write: describe a historic place you know in two sentences.", [("uses an architecture word", "\\b(palace|tomb|citadel|gate|pagoda|carvings?|ceiling|temple|walls?)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "The Temple of Literature in Hanoi has five courtyards and a beautiful gate. Inside, there are old stone carvings of turtles.")),
    "3.3": R("School magazine", "Read about a holiday that went wrong and notice the past continuous passive.", "Lesson 3.3 (LB pp. 60–61)", "Can a bad holiday be a good holiday?",
             [["lobby", "the area just inside the entrance of a hotel"], ["garage", "a place where cars are repaired"], ["greenhouse", "a glass building for growing plants"], ["instead", "in place of something"]],
             "As you read, find three things that went wrong.",
             MC("What is the article about?", "a family holiday where things went wrong", ["a perfect holiday", "how to fix cars"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("Why did they wait in the lobby?", "their rooms were still being cleaned", ["the hotel was closed", "they were early"], o="O3", skill=PCP, reason="Paragraph 1."), 1),
              EVQ("Which paragraph says what the writer thinks of the holiday now?", 5, 5, "Paragraph 5.", o="O3"),
              ev(MC("Why couldn't they see the waterfall?", "the road was being repaired", ["it was raining", "they got lost"], o="O3", skill=PCP, reason="Paragraph 2."), 2),
              ev(MC("What did they learn about from the family?", "growing vegetables in greenhouses", ["making tea", "fixing cars"], o="O3", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “the road was being ___”. Type one word.", "repaired", "", "past participle", sk=PCP),
              F("Paragraph 3: “While it was ___ fixed at a small garage”. Type one word.", "being", "", "was being", sk=PCP)],
             W2("Read to write: write two sentences about a time something was being done when you arrived somewhere.", [("uses was / were being", "\\b(was|were) being \\w+"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "When we arrived at the museum, the main hall was being painted. We visited the garden instead and had a picnic.")),
    "3.4": R("Travel website", "Read advice about responsible tourism and notice compound adjectives.", "Lesson 3.4 (LB pp. 62–63)", "How can you be a better tourist?",
             [["guesthouse", "a small, simple hotel"], ["stall", "a table where things are sold in a market"], ["imported", "brought in from another country"], ["woven", "made by crossing threads"]],
             "As you read, find one piece of advice in each paragraph.",
             MC("What is the website about?", "how to travel responsibly", ["the cheapest flights", "how to cook noodles"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("What does responsible tourism mean?", "travelling in a way that is good for places and people", ["not travelling at all", "only travelling in your country"], o="O4", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about souvenirs?", 4, 5, "Paragraph 4.", o="O4"),
              ev(MC("Where does the money from family-run guesthouses go?", "into the local economy", ["to big hotel chains", "to the government"], o="O4", skill=CA, reason="Paragraph 2."), 2),
              ev(MC("Why should tourists take short showers?", "water is precious in many places", ["showers are cold", "hotels ask them to"], o="O4", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “___ guesthouses and homestays”. Type the compound adjective.", "Family-run|family-run", "", "compound adjective", sk=CA),
              F("Paragraph 4: “Choose ___ things, such as woven bags”. Type one word.", "handmade", "", "compound adjective", sk=CA)],
             W2("Read to write: write two tips for tourists in your area. Use a compound adjective.", [("uses a compound adjective", "\\b\\w+-\\w+\\b|\\bhandmade\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Stay in a family-run homestay near the river. Buy handmade souvenirs from the local market.")),
    "3.5": R("Travel magazine", "Read about volunteer holidays and learn words about the environment.", "Lesson 3.5 (LB pp. 64–65)", "Would you spend your holiday working?",
             [["ranger", "a person whose job is to look after a park or forest"], ["gibbon", "a small ape with long arms"], ["muddy", "covered in wet earth"], ["tiny", "very small"]],
             "As you read, find the two volunteer projects.",
             MC("What is the article about?", "volunteer holidays that help nature", ["beach hotels", "a school trip abroad"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("Who do volunteers help on Con Dao?", "rangers who protect sea turtles", ["fishermen", "hotel owners"], o="O5", skill=ENV, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about planting trees?", 3, 5, "Paragraph 3.", o="O5"),
              ev(MC("What is a problem with volunteer holidays?", "they are not always cheap and the rooms are simple", ["they are too short", "they are boring"], o="O5", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What does Khoa's mother feel they did?", "left the place better than they found it", ["wasted their time", "saw too little"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “they help to carry tiny ___ safely to the sea”. Type one word.", "hatchlings", "", "hatchling", sk=ENV),
              F("Paragraph 3: “a forest with rich ___”. Type one word.", "biodiversity", "", "biodiversity", sk=ENV)],
             W2("Read to write: would you like a volunteer holiday? Answer in two sentences.", [("uses an environment word", "\\b(volunteer|conservation|habitat|species|endangered|biodiversity|nature|turtles?|trees?)\\w*\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I would love to help protect sea turtles as a volunteer. It sounds hard work, but very rewarding.")),
    "3.6": R("Debate notes", "Read debate notes on tourism and notice -ing and -ed adjectives.", "Lesson 3.6 (LB pp. 66–67)", "Does tourism do more good than harm?",
             [["split", "divide into parts"], ["crowded", "full of people"], ["harm", "damage"], ["carefully", "with a lot of attention"]],
             "As you read, decide which points are for and which are against.",
             MC("What are the notes about?", "a debate on whether tourism is good", ["a trip to the beach", "a new hotel"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("What can tourism money improve?", "roads and the water supply", ["school uniforms", "the weather"], o="O6", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph says what both teams agreed?", 5, 5, "Paragraph 5.", o="O6"),
              ev(MC("Why are residents annoyed?", "by noise and litter", ["by new jobs", "by cheap prices"], o="O6", skill=PA, reason="Paragraph 3."), 3),
              ev(MC("What happens to some places, according to the second 'against' paragraph?", "they lose their identity", ["they get bigger", "they become quieter"], o="O6", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “Visiting other places is ___”. Type one word.", "exciting", "", "-ing for the cause", sk=PA),
              F("Paragraph 3: “the rise in house prices is ___”. Type one word.", "worrying", "", "-ing for the cause", sk=PA)],
             W2("Read to write: give one argument for and one against tourism. Use a participle adjective.", [("uses a participle adjective", "\\b\\w+(ing|ed)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Tourism is exciting because it brings new ideas and jobs. However, residents are annoyed by the crowds and the noise.")),
    "3.7": R("Travel blog (model)", "Read a model travel blog and notice how it is organised.", "Lesson 3.7 (LB pp. 68–69)", "What makes a travel blog fun to read?",
             [["homestay", "staying in a local family's home"], ["boiling", "very hot"], ["soaked", "very wet"], ["pour", "rain very heavily"]],
             "As you read, find the time phrases that move the story on.",
             MC("What is the blog about?", "one day of a cycling trip", ["a city break", "a school exam"], o="O7", skill=TB, reason="The whole text."),
             [ev(MC("When did they set off?", "at six", ["at ten", "after lunch"], o="O7", skill=TB, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the highlight of the day?", 4, 5, "Paragraph 4.", o="O7"),
              ev(MC("What did they do in the village?", "drank iced lemon tea and watched an old man make lanterns", ["had lunch with a family", "fixed a bike"], o="O7", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("How did they feel about the rain?", "nobody complained", ["they were angry", "they went home"], o="O7", skill=RD, reason="Paragraph 3."), 3)],
             [F("Paragraph 3: “while we were climbing the last hill, it ___ to pour with rain”. Type one word.", "started", "", "past simple interrupts past continuous", sk=TB),
              F("Paragraph 5: “By the evening I was ___ but happy.” Type one word.", "exhausted", "", "strong adjective", sk=TB)],
             W2("Read to write: write the first two sentences of a blog entry about a day out.", [("says where you went", "\\b(set off|headed|went|cycled|walked|travelled|drove)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "We set off from home at seven and headed for the beach. The sun was already shining on the water.", words=12, sent=(2, 3))),
    "3.9": R("Short story", "Read the beginning of a summer story and notice how the writer describes the setting.", "Lesson 3.9 (LB pp. 72–75)", "What will Lan learn this summer?",
             [["blanket", "a thick cover for a bed"], ["rubber boots", "waterproof boots"], ["water hyacinth", "a floating river plant"], ["steer", "control the direction of a boat or car"]],
             "As you read, underline words for sight, sound and touch.",
             MC("What is the story about?", "a girl who helps her uncle on a river ferry", ["a boy who goes fishing", "a storm at sea"], o="O9", skill=RD, reason="The whole text."),
             [ev(MC("What was the river like at the start?", "covered in mist", ["stormy", "dry"], o="O9", skill=SET, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the first passengers?", 5, 5, "Paragraph 5.", o="O9"),
              ev(MC("What did the ferry carry every morning?", "bicycles, fruit and schoolchildren", ["cars and lorries", "only tourists"], o="O9", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("What was the water like in the middle of the river?", "moving fast", ["shallow and calm", "frozen"], o="O9", skill=SET, reason="Paragraph 4."), 4)],
             [F("Paragraph 3: “He was ___ the engine”. Type one word.", "checking", "", "past continuous", sk=SET),
              F("Paragraph 4: “The river is ___.” Type one word.", "stubborn", "", "adjective", sk=SET)],
             W2("Read to write: describe the riverbank in two sentences using two senses.", [("uses the senses", "\\b(smell|smelt|sound|heard|saw|felt|cold|warm|wet|bright|noisy|quiet|soft)\\w*\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "The riverbank was cold and muddy under Lan's boots. She could hear the engine coughing and the ducks quacking in their basket.")),
}

STOPS = {
    "3.1": [K("O1", "In the survey, where is Linh going?", "the hot springs", "Singapore", "a national park", "the hot springs."),
            K("O1", "Which words mean “talk to someone you haven't seen for a while”?", "catch up with", "end up", "eat out", "catch up with."),
            K("O1", "A compound noun is …", "two words used as one noun", "a verb + adverb", "a long adjective", "two words as one noun."),
            K("O1", "We're staying at a ___.", "campsite", "camp place", "tent site", "compound noun."),
            K("O1", "I ended up ___ to the doctor.", "going", "go", "to go", "end up + -ing."),
            K("O1", "I'm looking forward ___ them.", "to seeing", "to see", "seeing", "look forward to + -ing."),
            K("O1", "Which sentence is correct?", "We'll eat out every night.", "We'll eat outside every night of restaurant.", "We'll out eat every night.", "eat out.")],
    "3.2": [K("O2", "In the blog, where did the trip end?", "Hoi An", "Hue", "Da Nang", "Hoi An."),
            K("O2", "Which word means “a large stone building where an important person is buried”?", "tomb", "palace", "gate", "tomb."),
            K("O2", "To guess a new word, look at …", "the words around it", "only the first letter", "the page number", "context."),
            K("O2", "The emperor lived in a huge ___.", "palace", "pagoda", "tomb", "palace."),
            K("O2", "Look up! The ___ is painted gold.", "ceiling", "floor", "gate", "ceiling."),
            K("O2", "The ___ has seven roofs.", "pagoda", "tomb", "citadel", "pagoda."),
            K("O2", "How did the writer feel at the end?", "interested in old buildings", "bored", "angry", "interested.")],
    "3.3": [K("O3", "In the article, why couldn't they visit the waterfall?", "the road was being repaired", "it was raining", "it was closed for ever", "road repairs."),
            K("O3", "Which word means “stop working (a car or machine)”?", "break down", "turn up", "set off", "break down."),
            K("O3", "The past continuous passive is …", "was / were being + past participle", "was / were + -ing", "has been + past participle", "form."),
            K("O3", "The pool was being ___.", "repaired", "repair", "repairing", "past participle."),
            K("O3", "The cars ___ being stopped.", "were", "was", "are", "plural."),
            K("O3", "While the car was being ___, we had tea.", "fixed", "fix", "fixing", "past participle."),
            K("O3", "Which sentence is correct?", "The plane was being cleaned.", "The plane was been cleaned.", "The plane was cleaning.", "was being.")],
    "3.4": [K("O4", "On the website, which souvenirs should you never buy?", "coral and shells", "woven bags", "wooden toys", "wildlife products."),
            K("O4", "Which word means “something you buy to remember a place”?", "souvenir", "resource", "produce", "souvenir."),
            K("O4", "In a compound adjective with a number, the noun is …", "singular", "plural", "always -ed", "two-week."),
            K("O4", "We stayed in a ___ hotel.", "family-run", "family-running", "run-family", "compound adjective."),
            K("O4", "We went on a ___ holiday.", "two-week", "two-weeks", "two week's", "singular noun."),
            K("O4", "Be ___ about local food.", "open-minded", "open-mind", "opened-mind", "-ed."),
            K("O4", "Which sentence is correct?", "I bought a handmade bag.", "I bought a hand-making bag.", "I bought a hands-made bag.", "handmade.")],
    "3.5": [K("O5", "In the article, what do volunteers protect on Con Dao?", "sea turtles", "gibbons", "elephants", "turtles."),
            K("O5", "Which word means “the natural home of an animal”?", "habitat", "species", "nest", "habitat."),
            K("O5", "Biodiversity means …", "the variety of living things", "a kind of tree", "a hotel", "variety of life."),
            K("O5", "People who work without pay are ___.", "volunteers", "rangers", "tourists", "volunteers."),
            K("O5", "Baby turtles are called ___.", "hatchlings", "puppies", "kittens", "hatchlings."),
            K("O5", "There are many ___ of birds.", "species", "specie", "spices", "species."),
            K("O5", "The work was hard but ___.", "rewarding", "rewarded", "reward", "-ing.")],
    "3.6": [K("O6", "In the notes, what is the motion?", "Tourism does more good than harm.", "Tourists are noisy.", "Hotels are bad.", "the motion."),
            K("O6", "Which word means “a person who lives in a place”?", "resident", "tourist", "guest", "resident."),
            K("O6", "-ed adjectives describe …", "how people feel", "the thing that causes a feeling", "the weather", "feelings."),
            K("O6", "Residents are ___ by the noise.", "annoyed", "annoying", "annoy", "-ed."),
            K("O6", "Rising prices are ___.", "worrying", "worried", "worry", "-ing."),
            K("O6", "I was ___ by the view.", "amazed", "amazing", "amaze", "-ed."),
            K("O6", "Which sentence is correct?", "The trip was exciting.", "The trip was excited.", "I was exciting.", "-ing for the cause.")],
    "3.7": [K("O7", "In the blog, what was the highlight of the day?", "the view from the top", "the lemon tea", "the rain", "the view."),
            K("O7", "Which word means “the best part of something”?", "highlight", "route", "scenery", "highlight."),
            K("O7", "For background in a blog, use …", "the past continuous", "the future", "the imperative", "past continuous."),
            K("O7", "We ___ off at six.", "set", "got", "put", "set off."),
            K("O7", "We headed ___ the lake.", "for", "at", "on", "head for."),
            K("O7", "While we ___ climbing, it started to rain.", "were", "was", "are", "past continuous."),
            K("O7", "Which is the best blog title?", "Day 3: Lakes and lanterns", "My text", "Blog", "specific.")],
    "3.9": [K("O9", "In the story, who runs the ferry?", "Uncle Tu", "Lan", "an old teacher", "Uncle Tu."),
            K("O9", "Which word means “not deep”?", "shallow", "stubborn", "current", "shallow."),
            K("O9", "Writers describe a setting with …", "the senses", "only numbers", "a list of dates", "senses."),
            K("O9", "Birds were ___ from the trees.", "calling", "called", "call", "past continuous."),
            K("O9", "The air smelt ___ mud.", "of", "from", "like of", "smell of."),
            K("O9", "What did Lan want to do?", "steer the ferry", "go swimming", "go home", "steer."),
            K("O9", "What does the river do, according to Uncle Tu?", "goes its own way", "stays still", "talks", "stubborn.")],
}

# ------------------------------------------------------------------ Unit Test
T14t = L("Track 14 · Holiday plans", "Four students talk about their holidays.", "cup:ge9/track14", [{"e": "🏖️", "t": "Beach"}, {"e": "⛺", "t": "Camping"}])
T16t = L("Track 16 · Responsible tourism", "An expert explains how to be a responsible tourist.", "cup:ge9/track16", [{"e": "🏨", "t": "Stay"}, {"e": "🎁", "t": "Souvenirs"}])
T15t = L("Track 15 · How was your holiday?", "Three friends talk about holidays that went wrong.", "cup:ge9/track15", [{"e": "✈️", "t": "Flight"}, {"e": "🚗", "t": "Car"}])
T17t = L("Track 17 · A debate on tourism", "Students debate whether tourism is a good thing.", "cup:ge9/track17", [{"e": "👍", "t": "For"}, {"e": "👎", "t": "Against"}])
LA1 = [MC("What happened to Bruno when he tried waterskiing in Greece?", "he ended up going to the doctor", ["he won a prize", "he lost his phone"], reason="I ended up going to the doctor!"),
       MC("Where is the family that is going camping going to stay?", "in the Mount Fuji National Park", ["in Dubrovnik", "in Jeddah"], reason="camping in the Mount Fuji National Park"),
       MC("How long does the drive to the campsite take?", "two hours", ["two days", "five hours"], reason="It only takes two hours."),
       C("Complete the summary. (2 marks)", "In Dubrovnik, Anya's family is staying in an {0}. They are also going on a boat trip to explore some {1} near the coast.", ["apartment", "islands"], "", "apartment / islands", sk=LI)]
LA2 = [MC("Why should tourists be careful with water and electricity?", "they are precious resources in many places", ["they are expensive in hotels", "they are bad for your health"], reason="These are precious resources in a lot of places."),
       MC("What does Dr Benavides say about eating unfamiliar food?", "be open-minded and give it a try", ["avoid it", "only eat at the hotel"], reason="be open-minded! At least give it a try."),
       MC("Who got the money from her souvenir?", "the people who made it", ["the hotel", "a big shop"], reason="the people who made it get all the money"),
       C("Complete the summary. (2 marks)", "Tourists should eat local {0} instead of imported food. They should avoid buying things like seahorses, because some species are {1}.", ["produce", "endangered"], "", "produce / endangered", sk=LI)]
LB1 = [MC("How did Francisco's family get to the airport?", "by taxi", ["by bus", "in his brother's car"], reason="we had to get a taxi"),
       MC("What time did Francisco's flight finally arrive?", "11.30 at night", ["6.30 in the morning", "midday"], reason="we didn't get in till 11.30 at night"),
       MC("Why was Yosemite closed?", "because of wildfires", ["because of snow", "because of a festival"], reason="because of wildfires in the park"),
       C("Complete the summary. (2 marks)", "Sasha went to Agadir, on the west coast of {0}. A kind family gave her tea, and she spoke a little {1} to them.", ["Morocco", "French"], "", "Morocco / French", sk=LI)]
LB2 = [MC("Which jobs does tourism create, according to the first team?", "jobs in cafés, restaurants, shops and hotels", ["jobs in factories", "jobs in schools"], reason="Jobs are created in cafés, restaurants, shops and hotels"),
       MC("What can tourism money help to keep open?", "national parks", ["schools", "airports"], reason="It's also needed to keep national parks open."),
       MC("What is land used for, according to the second team?", "huge hotels and golf courses", ["farms", "schools"], reason="huge hotels and enormous golf courses"),
       C("Complete the summary. (2 marks)", "The second team says tourists leave {0}, and extra traffic causes {1}.", ["litter", "pollution"], "", "litter / pollution", sk=LI)]
TXA = """The Island That Said 'Enough'
For years, a small island off the coast of Thailand was famous for its white beach and clear water. Then the tourists came – up to five thousand a day.
By 2018 the coral was dying, the beach was covered in litter and the fish had gone. The government made a surprising decision: the island was closed to visitors for almost four years.
During that time, scientists planted new coral and the sharks returned. When the island reopened, there were new rules. Only a limited number of visitors are allowed each day, and swimming in the bay is not permitted.
Some tour companies were annoyed at first, but most residents are delighted. 'We need tourists,' says one boat driver, 'but we also need a beach to show them.'"""
TXB = """Homestay Village
Ten years ago, the young people of a mountain village in northern Vietnam were leaving to find work in the cities. Today, many of them are coming back.
The reason is a homestay project. Families open their homes to visitors, who sleep in traditional wooden houses, eat home-cooked food and help in the rice fields.
The money stays in the village. It has paid for a new road, a clinic and solar panels for the school. 'Before, we had nothing to offer,' says one villager. 'Now people travel for days to see how we live.'
Not everything is perfect: in the busy season, the paths are crowded and some older people find the noise tiring. But the village has made one rule – no big hotels."""
RA = [MC("What was the island famous for?", "its white beach and clear water", ["its mountains", "its hotels"], reason="famous for its white beach and clear water"),
      MC("How many tourists came each day?", "up to five thousand", ["about fifty", "fifty thousand"], reason="up to five thousand a day"),
      MC("What decision did the government make?", "it closed the island to visitors", ["it built a new hotel", "it banned fishing"], reason="the island was closed to visitors"),
      MC("What did scientists do while the island was closed?", "planted new coral", ["caught sharks", "built a pier"], reason="scientists planted new coral"),
      MC("How do most residents feel now?", "delighted", ["annoyed", "worried"], reason="most residents are delighted"),
      F("In paragraph 3, which word means 'allowed'? Type it.", "permitted", "", "permitted", sk=RD),
      C("Evidence (2 marks): can visitors swim in the bay now? Type yes or no, then copy the words that show it.", EV, ["no", "/swimming in the bay is not permitted/i || swimming in the bay is not permitted"], "", "no – “swimming in the bay is not permitted”.", sk=RD),
      C("Evidence (2 marks): were all tour companies happy at first? Type yes or no, then copy the words that show it.", EV, ["no", "/some tour companies were annoyed at first/i || Some tour companies were annoyed at first"], "", "no – “Some tour companies were annoyed at first”.", sk=RD)]
RB = [MC("What were young people doing ten years ago?", "leaving to find work in the cities", ["building hotels", "studying abroad"], reason="leaving to find work in the cities"),
      MC("Where do visitors sleep?", "in traditional wooden houses", ["in tents", "in a big hotel"], reason="sleep in traditional wooden houses"),
      MC("What do visitors help with?", "work in the rice fields", ["cooking for the school", "building the road"], reason="help in the rice fields"),
      MC("What has the money paid for?", "a road, a clinic and solar panels", ["a golf course", "a new airport"], reason="a new road, a clinic and solar panels"),
      MC("What rule has the village made?", "no big hotels", ["no visitors in summer", "no phones"], reason="no big hotels"),
      F("In paragraph 2, which compound adjective means 'made at home'? Type it.", "home-cooked", "", "home-cooked", sk=RD),
      C("Evidence (2 marks): is the village crowded all year? Type yes or no, then copy the words that show it.", EV, ["no", "/in the busy season, the paths are crowded/i || in the busy season, the paths are crowded"], "", "no – “in the busy season, the paths are crowded”.", sk=RD),
      C("Evidence (2 marks): do some people find the visitors a problem? Type yes or no, then copy the words that show it.", EV, ["yes", "/some older people find the noise tiring/i || some older people find the noise tiring"], "", "yes – “some older people find the noise tiring”.", sk=RD)]
GA = [F("Use of English: I'm looking forward to ___ my cousins. (see)", "seeing", "", "seeing", sk=CN), F("Use of English: The pool was being ___. (repair)", "repaired", "", "repaired", sk=PCP),
      F("Use of English: We stayed in a ___ hotel. (run by a family)", "family-run", "", "family-run", sk=CA), F("Use of English: Residents are ___ by the noise. (annoy)", "annoyed", "", "annoyed", sk=PA),
      F("Use of English: The emperor was buried in a huge ___.", "tomb", "", "tomb", sk=AR), F("Use of English: Baby turtles are called ___.", "hatchlings", "", "hatchlings", sk=ENV),
      F("Use of English: We set ___ at dawn.", "off", "", "off", sk=TB), F("Use of English: The river ___ shining in the sun.", "was", "", "was", sk=SET),
      F("Use of English: We went on a ___ trip. (three days)", "three-day", "", "three-day", sk=CA),
      MC("Use of English: Choose the correct sentence.", "All the cars were being stopped.", ["All the cars was being stopped.", "All the cars were been stopped."], reason="were being + past participle")]
GB = [F("Use of English: I ended up ___ to the doctor. (go)", "going", "", "going", sk=CN), F("Use of English: While the car was being ___, we had tea. (fix)", "fixed", "", "fixed", sk=PCP),
      F("Use of English: Be ___ and try new food. (happy to try new ideas)", "open-minded", "", "open-minded", sk=CA), F("Use of English: Rising prices are ___. (worry)", "worrying", "", "worrying", sk=PA),
      F("Use of English: Look up! The ___ is painted gold.", "ceiling", "", "ceiling", sk=AR), F("Use of English: The forest is the ___ of many animals.", "habitat", "", "habitat", sk=ENV),
      F("Use of English: After lunch we headed ___ the lake.", "for", "", "for", sk=TB), F("Use of English: Birds were ___ from the trees. (call)", "calling", "", "calling", sk=SET),
      F("Use of English: I was ___ by the old town. (amaze)", "amazed", "", "amazed", sk=PA),
      MC("Use of English: Choose the correct sentence.", "We went on a two-week holiday.", ["We went on a two-weeks holiday.", "We went on a two week's holiday."], reason="number + singular noun")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about a problem on a trip. Use was being or were being.",
            [("uses was / were being", "\\b(was|were) being\\b"), ("uses a past participle", "\\bbeing \\w+(ed|en|n|t)\\b")],
            "We couldn't swim because the pool was being cleaned.", words=6, sent=(1, 1), o="O3", hint="… was being repaired / cleaned …")
    q28 = W("Q28 (2 marks). Write TWO sentences giving advice to tourists in your area: use one compound adjective and one participle adjective (-ing or -ed).",
            [("compound adjective", "\\b\\w+-\\w+\\b|\\bhandmade\\b"), ("participle adjective", "\\b(exciting|interesting|amazing|rewarding|worrying|annoying|disappointing|annoyed|worried|disappointed|excited|amazed|interested|relaxing)\\b")],
            "Stay in a family-run homestay near the river. The night market is really exciting, so don't miss it.", words=14, sent=(2, 2), o="O4", hint="family-run … · … exciting / amazed …")
    q29 = W("Q29 (6 marks). Write a travel blog entry (80–100 words) about one day of a trip in your country. Say where you went, what happened, one thing that went wrong and the highlight of the day.",
            [("Content: where you went", "\\b(set off|headed|went|cycled|walked|travelled|drove|visited)\\b"), ("Content: a problem or surprise", "\\b(but|however|suddenly|unfortunately|while|broke|rain|lost|late)\\b"),
             ("Organisation: time phrases", "\\b(first|then|after|by the evening|later|in the morning|at the end|finally)\\b"), ("Organisation: a highlight or ending", "\\b(highlight|best|tomorrow|loved|amazing|exhausted|happy)\\b"),
             ("Language: past continuous", "\\b(was|were) \\w+ing\\b"), ("Language: vivid adjectives", "\\b(stunning|amazing|beautiful|boiling|freezing|exhausted|fascinating|enormous|delicious|soaked|absolutely)\\b")],
            "Day 2: Caves and boats. We set off from our hotel at eight and headed for Phong Nha. First we took a boat along a green river. The scenery was absolutely stunning. Then, while we were walking through the cave, the lights suddenly went out! For a minute everyone was silent, but the guide just laughed and switched on her torch. After lunch we swam in a cold, clear stream. The highlight was the huge cave roof, full of strange rock shapes. By the evening I was exhausted but happy.",
            words=70, sent=(5, 14), o="O7", hint="We set off … · While we were … · The highlight was … · By the evening …")
    return [q27, q28, q29]


TESTS = {3: (paper((T14t, LA1), (T16t, LA2), TXA, RA, GA, writing_set()), paper((T15t, LB1), (T17t, LB2), TXB, RB, GB, writing_set()))}
