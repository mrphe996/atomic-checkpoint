# -*- coding: utf-8 -*-
"""Camday ESL Stage 7 · Unit 5 The great outdoors: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE7 recordings (Tracks 32–38); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

IG, PS, DI, EX, SU, FU = "-ing forms", "Present simple and continuous", "Giving directions", "Explaining activities", "Superlative adjectives", "Talking about the future"
AD, CH = "Writing an advert", "Showing character"

# ================================================================== 5.1 -ing forms (Track 32 + repeat Track 34)
T32 = L("Track 32 · Getting ready for a school trip", "A teacher tells her class what to bring on a trip.", "cup:ge7/track32",
        [{"e": "🚌", "t": "The trip"}, {"e": "🛌", "t": "Sleeping bag"}, {"e": "🔦", "t": "Torch"}])
L51 = lis([MC("Listen to Track 32. Where is the class going?", "to Lakeside Activity Centre", ["to a museum", "to the beach"], o="O1", skill=LI, reason="we're going on a trip to Lakeside Activity Centre"),
           F("Listen again. What time do they need to be at school? Type the time.", "7.30|7:30|half past seven", "", "You need to be at school at 7.30.", sk=LI),
           MC("Listen again. Why do they need a waterproof jacket?", "in case it rains", ["it is very cold", "for swimming"], o="O1", skill=LI, reason="in case it rains"),
           MC("Listen again. What will the school provide?", "maps and a first-aid kit", ["sleeping bags", "food"], o="O1", skill=LI, reason="The school will provide maps and we'll bring a first-aid kit."),
           MC("Listen again. What does the teacher say is a good idea to eat?", "energy bars", ["sweets", "fruit juice"], o="O1", skill=LI, reason="Energy bars are a good idea.")], T32)
LR51 = REP("Track 34: talking about outdoor skills. Listen, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge7/track34-1", "Are you good at reading a map?", "Type the -ing form you hear.", "reading", "good at + …", "good at reading", ("🗺️", "Reading a map")),
            seg("cup:ge7/track34-2", "Yes, putting up a tent is easy.", "What is easy? Type three words: ___ up a tent.", "putting", "-ing as the subject", "Putting up a tent is easy.", ("⛺", "A tent")),
            seg("cup:ge7/track34-3", "Do you like sleeping in a tent? Yes, I do.", "Type the -ing form after like.", "sleeping", "like + …", "like sleeping", ("🛌", "Sleeping")),
            seg("cup:ge7/track34-4", "Are you interested in identifying plants and animals?", "Type the word after 'interested'.", "in", "interested …", "interested in", ("🌿", "Plants")),
            seg("cup:ge7/track34-5", "But I'm not keen on getting too close to spiders and snakes.", "Type the -ing form you hear.", "getting", "keen on + …", "keen on getting", ("🕷️", "Spiders"))], o="O1")
P51 = [F("Example: Putting up a tent is easy.\nNow you: ___ a compass isn't easy. (use)", "Using", "-ing form as the subject", "Using", (("Use", "As the subject, use the -ing form."),), sk=IG),
       F("Are you good at ___ a map? (read)", "reading", "", "good at reading", (("read", "After a preposition: -ing."),), sk=IG),
       F("I'm interested in ___ plants. (identify)", "identifying", "", "interested in + -ing", sk=IG),
       F("We enjoy ___ over a campfire. (cook)", "cooking", "", "enjoy + -ing", (("to cook", "enjoy + -ing."),), sk=IG),
       F("I'm not keen on ___ in a tent. (sleep)", "sleeping", "", "keen on + -ing", sk=IG),
       F("Thank you for ___ us. (help)", "helping", "", "for + -ing", sk=IG),
       F("___ in the forest is fun. (walk)", "Walking", "", "-ing as the subject", sk=IG),
       # Practice
       F("I don't mind ___ up early. (get)", "getting", "", "don't mind + -ing", sk=IG),
       F("She's afraid of ___ lost. (get)", "getting", "", "afraid of + -ing", sk=IG),
       F("He's bad at ___ fires. (make)", "making", "make → making (drop e)", "making", sk=IG),
       F("Find the mistake. Type the whole sentence correctly: “Put up a tent is easy.”", "Putting up a tent is easy", "", "-ing as the subject.", sk=IG, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I'm good at swim.”", "I'm good at swimming|I am good at swimming", "", "good at + -ing (swimming).", sk=IG, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “We enjoyed to sing round the fire.”", "We enjoyed singing round the fire|We enjoyed singing around the fire", "", "enjoy + -ing.", sk=IG, d="H"),
       F("Type the word: a small light that you carry.", "torch|a torch", "t…", "torch", sk="Vocabulary"),
       F("Type the word: a tool that shows north, south, east and west.", "compass|a compass", "c…", "compass", sk="Vocabulary"),
       C("Complete the postcard.", "Camp is great! {0} (sleep) in a tent is fun. I'm getting better at {1} (read) maps, but I'm not keen on {2} (wash) in cold water! We all enjoy {3} (sing) round the fire.",
         ["Sleeping", "reading", "washing", "singing"], "-ing form", "Sleeping / reading / washing / singing", sk=IG, d="H"),
       # Advanced
       F("Answer with a full sentence: What are you good at? Use good at + -ing.", "/\\bgood at\\s+\\w+ing\\b/i", "I'm good at …", "I'm good at swimming.", sk=IG, d="H", ans="I'm good at swimming"),
       F("Write one sentence that starts with an -ing form, about an outdoor activity.", "/^\\s*[A-Z]?[a-z]+ing\\b/", "Hiking is …", "Hiking in the mountains is my favourite weekend activity.", sk=IG, d="H",
         ans="Hiking in the mountains is my favourite weekend activity"),
       W("Would you enjoy a camping trip? Write 3–4 sentences. Use an -ing form as a subject and after good at, interested in or keen on.",
         [("-ing form as a subject", "(^|[.!?]\\s+)[A-Z][a-z]+ing\\b"), ("-ing after a preposition", "\\b(at|in|on|of|for|about)\\s+\\w+ing\\b")],
         "I think I would enjoy it. Sleeping in a tent sounds exciting. I'm quite good at reading maps, but I'm not keen on getting wet. I'm interested in learning how to make a fire.",
         words=24, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: Do you like ___ in the rain? (walk)", "walking", "", "walking", sk=IG),
       F("Review: ___ a fire needs practice. (make)", "Making", "", "Making", sk=IG),
       MC("Review: which sentence is correct?", "I'm interested in learning to cook.", ["I'm interested in learn to cook.", "I'm interested to learning cook."], o="O1", skill=IG, reason="interested in + -ing."),
       ]
BANK_51 = {"r": L51[:2] + P51[0:5], "p": L51[2:] + [LR51] + P51[5:15], "a": P51[15:18], "m": P51[18:22]}

# ================================================================== 5.2 present simple / continuous
P52 = [F("Example: Trees produce oxygen. (a fact)\nNow you: Look! A squirrel ___ up the tree. (climb)", "is climbing", "happening now", "is climbing", (("climbs", "Happening now → present continuous."),), sk=PS),
       F("I ___ in the park every weekend. (walk)", "walk", "a habit", "walk", (("am walking", "A habit → present simple."),), sk=PS),
       F("More people ___ time in nature these days. (spend)", "are spending", "a change in progress", "are spending", sk=PS),
       F("Right now, we ___ to the river. (listen)", "are listening", "", "are listening", sk=PS),
       F("Being outdoors usually ___ people feel calmer. (make)", "makes", "", "makes", sk=PS),
       F("She ___ a book about forests this month. (read)", "is reading", "", "is reading", sk=PS),
       F("___ you often go hiking?", "Do", "", "Do you …?", sk=PS),
       # Practice
       F("Water ___ at 100°C. (boil)", "boils", "", "a fact", sk=PS),
       F("Shh! The baby ___. (sleep)", "is sleeping", "", "now", sk=PS),
       F("My dad ___ to work by bike every day. (cycle)", "cycles", "", "a habit", sk=PS),
       F("Find the mistake. Type the whole sentence correctly: “Look! It rains.”", "Look! It's raining|Look! It is raining|Look, it's raining", "", "Now → present continuous.", sk=PS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I am going to school by bus every day.”", "I go to school by bus every day", "", "A habit → present simple.", sk=PS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Trees are producing oxygen.” (a general fact)", "Trees produce oxygen", "", "A fact → present simple.", sk=PS, d="H"),
       F("Type the word: take air into your body and let it out.", "breathe", "b…", "breathe", sk="Vocabulary"),
       F("Type the word: a feeling of worry because of problems.", "stress", "s…", "stress", sk="Vocabulary"),
       C("Complete the diary.", "I usually {0} (walk) to the park after school. Today I {1} (sit) under a big tree. The birds {2} (sing) and the wind {3} (blow) gently.",
         ["walk", "'m sitting", "are singing", "is blowing"], "usually → simple; today, now → continuous", "walk / 'm sitting / are singing / is blowing", sk=PS, d="H"),
       F("Practice: How often ___ you go to the park?", "do", "", "do", sk=PS),
       F("Practice: At the moment, I ___ for my exams. (study)", "'m studying|am studying", "", "am studying", sk=PS),
       # Advanced
       F("Write one sentence about what you are doing right now. Use the present continuous.", "/\\b(am|'m|is|are)\\s+\\w+ing\\b/i", "I'm …", "I'm sitting at my desk and practising English.", sk=PS, d="H",
         ans="I'm sitting at my desk and practising English"),
       F("Write one sentence about something you do every weekend. Use the present simple.", "/\\b(every|usually|always|often|on)\\b/i", "Every weekend, I …", "Every weekend, I play football with my cousins.", sk=PS, d="H",
         ans="Every weekend, I play football with my cousins"),
       W("Describe a place in nature you like (3–4 sentences). Say what usually happens there (present simple) and imagine what is happening right now (present continuous).",
         [("uses the present simple for habits or facts", "\\b(usually|always|often|every|go|goes|visit|visits|is|are)\\b"), ("uses the present continuous", "\\b(am|'m|is|are|'s|'re)\\s+\\w+ing\\b")],
         "I often go to the lake near my grandparents' house. Ducks usually swim there in the morning. Right now, the sun is going down and fishermen are packing up their boats.",
         words=24, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: Plants ___ light to grow. (need)", "need", "", "need", sk=PS),
       F("Review: Listen! Someone ___ the guitar. (play)", "is playing", "", "is playing", sk=PS),
       MC("Review: which sentence is correct?", "More people are trying forest bathing these days.", ["More people try forest bathing right now.", "More people are try forest bathing."], o="O2", skill=PS, reason="A change in progress → present continuous."),
       ]
P52 += [F("Practice: The sun ___ in the east. (rise)", "rises", "", "a fact", sk=PS), F("Practice: We ___ a new park in our town this year. (build)", "are building|'re building", "", "in progress", sk=PS)]
BANK_52 = {"r": P52[0:7], "p": P52[7:18] + P52[24:], "a": P52[18:21], "m": P52[21:24]}

# ================================================================== 5.3 directions (Track 35)
T35 = L("Track 35 · Lost on a hike", "Lee phones the Outdoor Centre because his friend is hurt.", "cup:ge7/track35", [{"e": "📞", "t": "A phone call"}, {"e": "🤕", "t": "Marco"}, {"e": "🗺️", "t": "The map"}])
L53 = lis([MC("Listen to Track 35. What is the problem?", "Marco has hurt his leg", ["they have lost their map", "it is raining"], o="O3", skill=LI, reason="Marco has hurt his leg."),
           F("Listen again. How far from the centre do they think they are? About ___ kilometres. Type a number.", "2|two", "", "about two kilometres away", sk=LI),
           MC("Listen again. What can Lee hear in the distance?", "something like a road", ["a waterfall", "a train"], o="O3", skill=LI, reason="I can hear something in the distance. It could be a road."),
           MC("Listen again. What have they just crossed?", "a small river", ["a bridge", "a field"], o="O3", skill=LI, reason="we've just crossed a small river"),
           MC("Listen again. What should they do when they reach the road?", "call again", ["walk home", "wait for a bus"], o="O3", skill=LI, reason="When you get there, call again.")], T35)
P53 = [F("___ the path along the river. (instruction)", "Follow", "", "Follow", sk=DI), F("Cross the bridge and turn ___. (⬅)", "left", "", "turn left", sk=DI),
       F("Walk ___ the forest. (in the direction of)", "towards", "", "towards", sk=DI), F("Type the word: something easy to see that helps you know where you are.", "landmark|a landmark", "l…", "landmark", sk="Vocabulary"),
       F("Find the mistake. Type the whole sentence correctly: “Turn to left at the farm.”", "Turn left at the farm", "", "turn left", sk=DI, d="H"),
       F("Write one direction from your home to a shop near you. Use an imperative.", "/^\\s*(go|turn|walk|follow|cross|take|keep)\\b/i", "Turn left …", "Turn right at the end of my street and walk past the school.", sk=DI, d="H",
         ans="Turn right at the end of my street and walk past the school"),
       W("A friend is lost near your school. Write 3–4 sentences of directions to the school gate. Use imperatives, two prepositions of movement and you'll.",
         [("uses imperatives", "\\b(go|turn|walk|follow|cross|take|keep)\\b"), ("uses prepositions of movement", "(\\b(along|past|over|through|towards|across|into|up|down)\\b[\\s\\S]*){2}"), ("uses you'll", "you'll|you will")],
         "Walk along the main road towards the park. Go past the post office and turn left. Cross the bridge and you'll see the school gate on your right.", words=22, sent=(3, 5), sk="Writing", d="VH")]
BANK_53 = {"r": L53[:3] + P53[:4], "p": L53[3:] + P53[4:]}

# ================================================================== 5.4 explaining activities (Track 36)
T36 = L("Track 36 · The land of adventure", "Alana reads her mum an advert about New Zealand.", "cup:ge7/track36", [{"e": "🇳🇿", "t": "New Zealand"}, {"e": "🪢", "t": "Bungee jumping"}, {"e": "🪂", "t": "Skydiving"}])
L54 = lis([F("Listen to Track 36. What percentage of New Zealanders live in the North Island? Type a number.", "70|seventy", "", "Seventy percent of New Zealanders live in the North Island.", sk=LI),
           MC("Listen again. Which town is called 'the Adventure Capital of the World'?", "Queenstown", ["Auckland", "Wellington"], o="O4", skill=LI, reason="Start in Queenstown, known as 'The Adventure Capital of the World'."),
           MC("Listen again. Who could Alana stay with?", "Aunt Paula", ["her grandmother", "a friend from school"], o="O4", skill=LI, reason="I could stay with Aunt Paula."),
           MC("Listen again. What is zorbing?", "rolling downhill in a big plastic ball", ["jumping off a bridge", "flying with a parachute"], o="O4", skill=LI, reason="It's when you roll downhill in a big plastic ball."),
           MC("Listen again. How does Mum feel about most of the activities?", "worried – she doesn't like them", ["excited", "bored"], o="O4", skill=LI, reason="Mum: I don't like the sound of that … Oh, it gets worse!")], T36)
P54 = [F("Skydiving is ___ you jump out of a plane.", "when", "", "It's when you …", sk=EX), F("___ you ever been kayaking?", "Have", "", "Have you ever …?", sk=EX),
       F("No, I ___. But I'd love to!", "haven't", "", "No, I haven't.", sk=EX), F("You must wear a ___ to protect your head.", "helmet", "", "helmet", sk="Vocabulary"),
       F("Find the mistake. Type the whole sentence correctly: “Have you ever went rafting?”", "Have you ever been rafting|Have you ever gone rafting", "", "Have you ever + past participle.", sk=EX, d="H"),
       F("Explain an activity in one sentence: Snorkelling is when you …", "/\\b(when you|a kind of)\\b/i", "… is when you …", "Snorkelling is when you swim with a mask and a tube to look at fish.", sk=EX, d="H",
         ans="Snorkelling is when you swim with a mask and a tube to look at fish"),
       W("Write 3–4 sentences about an adventure activity you would like to try (or would never try). Explain what it is with 'It's when you …' and say why.",
         [("explains the activity", "when you|a kind of"), ("gives a reason", "because|so|as|scared|exciting|dangerous|fun")],
         "I'd love to try white-water rafting. It's when you go down a fast river in an inflatable boat. I think it would be exciting because you work as a team. But I would never try skydiving!",
         words=26, sent=(3, 5), sk="Writing", d="VH")]
BANK_54 = {"r": L54[:3] + P54[:4], "p": L54[3:] + P54[4:]}

# ================================================================== 5.5 superlatives
P55 = [F("Example: Aoraki is the highest mountain in New Zealand.\nNow you: Auckland is the ___ city. (big)", "biggest", "big → biggest", "biggest", (("bigest", "Double the g: biggest."),), sk=SU),
       F("It's one of the ___ beautiful countries in the world.", "most", "", "the most beautiful", sk=SU),
       F("Summer is the ___ time to visit. (good)", "best", "", "good → best", sk=SU),
       F("This is the ___ part of the country. (dry)", "driest", "", "dry → driest", sk=SU),
       F("It was the ___ storm of the year. (bad)", "worst", "", "bad → worst", sk=SU),
       F("Wellington is one of the ___ capitals in the world. (windy)", "windiest", "", "windy → windiest", sk=SU),
       F("Kiwis are the ___ unusual birds I've seen.", "most", "", "the most unusual", sk=SU),
       # Practice
       F("The Mekong is one of the ___ rivers in Asia. (long)", "longest", "", "longest", sk=SU),
       F("That was the ___ exciting day of my holiday.", "most", "", "most exciting", sk=SU),
       F("Fansipan is the ___ mountain in Vietnam. (high)", "highest", "", "highest", sk=SU),
       F("Find the mistake. Type the whole sentence correctly: “It's the most biggest lake.”", "It's the biggest lake|It is the biggest lake", "", "biggest, not most biggest.", sk=SU, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “This is the goodest beach.”", "This is the best beach", "", "good → best.", sk=SU, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Ha Long Bay is one of the most beautiful place in Vietnam.”", "Ha Long Bay is one of the most beautiful places in Vietnam", "", "one of the … + plural noun.", sk=SU, d="H"),
       F("Type the word: a large mass of ice that moves slowly.", "glacier|a glacier", "g…", "glacier", sk="Vocabulary"),
       F("Type the word: a mountain that can send out hot rock and gas.", "volcano|a volcano", "v…", "volcano", sk="Vocabulary"),
       C("Complete the fact file.", "New Zealand: Aoraki is the {0} (high) mountain. Auckland is the {1} (big) city. Wellington is one of the {2} (windy) capitals. Summer is the {3} (good) time to visit.",
         ["highest", "biggest", "windiest", "best"], "-est / irregular", "highest / biggest / windiest / best", sk=SU, d="H"),
       F("Practice: It's the ___ restaurant in town. (cheap)", "cheapest", "", "cheapest", sk=SU),
       F("Practice: This is the ___ interesting museum in the city.", "most", "", "most interesting", sk=SU),
       # Advanced
       F("Write one sentence about the most beautiful place you have visited.", "/\\bthe most beautiful\\b|\\bthe \\w+est\\b/i", "The most beautiful place …", "The most beautiful place I've visited is Ha Giang.", sk=SU, d="H",
         ans="The most beautiful place I've visited is Ha Giang"),
       F("Write one sentence with 'one of the … -est / most …' about your country.", "/\\bone of the\\s+(\\w+est|most \\w+)\\s+\\w+s\\b/i", "… is one of the …", "Hanoi is one of the busiest cities in Vietnam.", sk=SU, d="H",
         ans="Hanoi is one of the busiest cities in Vietnam"),
       W("Write a short fact file about your country (3–4 sentences). Use three superlatives.",
         [("uses three superlatives", "(\\bthe (\\w+est|most \\w+|best|worst)\\b[\\s\\S]*){3}"), ("names places", "[A-Z][a-z]+")],
         "Fansipan is the highest mountain in Vietnam. Ho Chi Minh City is the biggest city. Ha Long Bay is one of the most famous places, and spring is the best time to visit the north.",
         words=26, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: It's the ___ day of the year. (hot)", "hottest", "", "hottest", sk=SU),
       F("Review: She's the ___ person in our class. (funny)", "funniest", "", "funniest", sk=SU),
       MC("Review: which sentence is correct?", "Summer is the best time to visit.", ["Summer is the goodest time to visit.", "Summer is the most good time to visit."], o="O5", skill=SU, reason="good → best."),
       ]
P55 += [F("Practice: Russia is the ___ country in the world. (large)", "largest", "", "largest", sk=SU), F("Practice: That was the ___ film I've ever seen. (boring)", "most boring", "", "most boring", sk=SU)]
BANK_55 = {"r": P55[0:7], "p": P55[7:18] + P55[24:], "a": P55[18:21], "m": P55[21:24]}

# ================================================================== 5.6 future forms (Track 37 + repeat)
T37 = L("Track 37 · Messages to New Zealand", "Alana and Aunt Paula send messages before and during the trip.", "cup:ge7/track37",
        [{"e": "📱", "t": "Messages"}, {"e": "✈️", "t": "The flight"}, {"e": "🏄", "t": "Surfing"}])
L56 = lis([MC("Listen to Track 37. When is Alana going to see Aunt Paula?", "in December", ["in July", "next week"], o="O6", skill=LI, reason="I'm coming to see you in December."),
           F("Listen again. On which day does Alana arrive? The ___. Type the date (e.g. 23rd).", "23rd|23|twenty-third", "", "I arrive on the 23rd.", sk=LI),
           MC("Listen again. Why doesn't Alana need special equipment?", "it's all provided at the Activity Centre", ["she has her own", "they aren't doing any activities"], o="O6", skill=LI, reason="It's all provided at the Activity Centre."),
           MC("Listen again. Where will Paula wait at the airport?", "in the coffee bar near the exit", ["at the gate", "in the car park"], o="O6", skill=LI, reason="I'll wait for you in the coffee bar near the exit."),
           MC("Listen again. What is Alana doing in the last message?", "waiting for her bag", ["checking in", "buying a wetsuit"], o="O6", skill=LI, reason="I'm just waiting for my bag to come through.")], T37)
LR56 = REP("Track 37: talking about the future. Listen, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge7/track37-1", "Hi, Auntie Paula. I'm coming to see you in December. Mum's just booked the ticket.", "Which tense does Alana use for her fixed plan? Type: present ___.", "continuous", "I'm coming …", "present continuous for an arrangement", ("📅", "An arrangement")),
            seg("cup:ge7/track37-2", "Hi Alana, I'm really pleased that you're coming. We'll have a great time.", "Type the short form of will that you hear: We___ have a great time.", "'ll", "We…", "We'll = we will (a prediction)", ("😃", "A great time")),
            seg("cup:ge7/track37-3", "What's the weather going to be like?", "Type the two missing words: What's the weather ___ ___ be like?", "going to", "g… t…", "going to", ("🌤️", "The weather")),
            seg("cup:ge7/track37-4", "You won't need any special equipment. It's all provided at the Activity Centre.", "Type the negative of will you hear.", "won't", "w…", "won't = will not", ("⛑️", "Equipment")),
            seg("cup:ge7/track37-5", "I'm leaving for the airport now and I'll wait for you in the coffee bar near the exit.", "Where will Paula wait? In the coffee ___. Type one word.", "bar", "", "in the coffee bar", ("☕", "Coffee bar"))], o="O6")
P56 = [F("Example: I'm flying on the 21st. (a fixed arrangement)\nNow you: We ___ get a wetsuit tomorrow. (plan → going to)", "'re going to|are going to", "", "We're going to", sk=FU),
       F("Don't worry – it ___ be warm and dry.", "'ll|will", "", "It'll be", sk=FU),
       F("___ I bring a helmet?", "Shall", "", "Shall I …?", sk=FU),
       F("Look at those clouds! It ___ rain. (prediction from what you see)", "'s going to|is going to", "", "It's going to rain.", sk=FU),
       F("I ___ to Auckland on the 21st. The ticket is booked. (fly)", "'m flying|am flying", "", "a fixed arrangement", sk=FU),
       F("The phone's ringing. I ___ answer it! (quick decision)", "'ll|will", "", "I'll answer it.", sk=FU),
       F("I think we ___ have a great time!", "'ll|will", "", "We'll have a great time.", sk=FU),
       # Practice
       F("What ___ we do this weekend? (asking for a suggestion)", "shall", "", "What shall we do?", sk=FU),
       F("My cousins ___ us on Sunday. It's all arranged. (visit)", "are visiting|'re visiting", "", "are visiting", sk=FU),
       F("I'm sure you ___ love the beach.", "'ll|will", "", "you'll love", sk=FU),
       F("Find the mistake. Type the whole sentence correctly: “I will to buy a wetsuit tomorrow.”", "I will buy a wetsuit tomorrow|I'm going to buy a wetsuit tomorrow|I am going to buy a wetsuit tomorrow", "", "will + base verb (no to).", sk=FU, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Will I bring a jacket?”", "Shall I bring a jacket", "", "Asking for advice → Shall I …?", sk=FU, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “It's going rain.”", "It's going to rain|It is going to rain", "", "going to + verb.", sk=FU, d="H"),
       F("Type the word: a card that lets you get on a plane. (two words)", "boarding pass|a boarding pass", "b… p…", "boarding pass", sk="Vocabulary"),
       F("Type the word: a rubber suit that keeps you warm in water.", "wetsuit|a wetsuit|wet suit", "w…", "wetsuit", sk="Vocabulary"),
       C("Complete Alana's message.", "Hi! I {0} (fly) to Auckland on Friday – it's booked! I {1} (plan) try surfing. Mum thinks it {2} be cold, but Paula says I {3} need a coat.",
         ["'m flying", "'m going to", "'ll", "won't"], "arrangement / plan / prediction / negative", "'m flying / 'm going to / 'll / won't", sk=FU, d="H"),
       F("Practice: Next summer, I ___ learn to swim. (intention)", "'m going to|am going to", "", "going to", sk=FU),
       F("Practice: You ___ need sun cream. It'll be very hot.", "'ll|will", "", "you'll need", sk=FU),
       # Advanced
       F("Write one sentence about a fixed plan for this weekend. Use the present continuous.", "/\\b(am|'m|is|are|'re)\\s+\\w+ing\\b.*\\b(on|this|at|tomorrow|next|saturday|sunday)\\b/i", "On Saturday, I'm …", "On Saturday, I'm visiting my grandparents.", sk=FU, d="H",
         ans="On Saturday, I'm visiting my grandparents"),
       F("Write one prediction about your next holiday. Use will.", "/\\b(will|'ll|won't)\\s+\\w+/i", "I think I'll …", "I think I'll have a great time at the beach.", sk=FU, d="H", ans="I think I'll have a great time at the beach"),
       W("Write a message (3–4 sentences) to a friend you are going to visit. Include a fixed arrangement, a plan with going to, a prediction with will and a question with Shall I …?",
         [("a fixed arrangement (present continuous)", "\\b(am|'m|is|are|'re)\\s+\\w+ing\\b"), ("a plan with going to", "going to"), ("a prediction with will", "\\bwill\\b|'ll|won't"), ("a question with Shall", "shall")],
         "Hi Lan! I'm arriving at the station at 6 p.m. on Friday. We're going to visit the night market on Saturday. I'm sure we'll have a great time! Shall I bring my camera?",
         words=26, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I think it ___ be sunny tomorrow.", "'ll|will", "", "'ll", sk=FU),
       F("Review: We ___ at 8 a.m. It's arranged. (leave)", "'re leaving|are leaving", "", "'re leaving", sk=FU),
       MC("Review: which sentence asks for advice?", "Shall I bring a jacket?", ["Will I bring a jacket?", "Am I bring a jacket?"], o="O6", skill=FU, reason="Shall I …? asks for advice."),
       ]
BANK_56 = {"r": L56[:2] + P56[0:5], "p": L56[2:] + [LR56] + P56[5:18], "a": P56[18:21], "m": P56[21:]}

# ================================================================== 5.7 advert (light)
P57 = [F("Complete the heading: ___ for adventure this summer?", "Looking", "", "Looking for …?", sk=AD), F("Complete with an imperative: ___ to Sa Pa!", "Come", "", "Come to …!", sk=AD),
       F("Complete: You ___ never forget it.", "'ll|will", "", "You'll never forget it.", sk=AD), F("Complete: ___ now – places are limited!", "Book", "", "Book now!", sk=AD),
       F("Type the word: words under a photo that explain it.", "caption|a caption", "c…", "caption", sk="Vocabulary"),
       MC("Which is the best heading for an advert?", "Discover Ha Long Bay!", ["Information about a bay", "My holiday last year"], o="O7", skill=AD, reason="A catchy heading grabs attention."),
       F("Find the mistake. Type the whole sentence correctly: “Our trips is suitable for families.”", "Our trips are suitable for families", "", "trips are", sk=AD, d="H"),
       F("Write a catchy question to start an advert for a holiday in your country.", "/\\?\\s*$/", "Looking for …? / Want to …?", "Want to see the most beautiful beaches in Vietnam?", sk=AD, d="H", ans="Want to see the most beautiful beaches in Vietnam?")]
BANK_57 = {"r": P57[:7], "p": P57[7:]}

# ================================================================== 5.9 fiction (Track 38)
T38 = L("Track 38 · A family argument", "You will hear part of a novel. A family is worried about a young man who daydreams.", "cup:ge7/track38",
        [{"e": "📖", "t": "A novel"}, {"e": "👨", "t": "The father"}, {"e": "👵", "t": "The grandmother"}])
L59 = lis([MC("Listen to Track 38. What does the father think about his son?", "that he is going in the wrong direction", ["that he is very clever", "that he works too hard"], o="O9", skill=LI, reason="He says the boy has been progressing in the wrong direction."),
           MC("Listen again. How is the grandmother different?", "she thinks he will be fine in the end", ["she is angrier than the father", "she doesn't speak"], o="O9", skill=LI, reason="She says the world is round – he will come up on the other side."),
           MC("Listen again. What does the father want his son to do?", "get ready for work", ["go to school", "go to sleep"], o="O9", skill=LI, reason="'Get ready for work,' his father urges.")], T38)
P59 = [F("Type the reporting verb: 'Hurry up!' his mother ___. (said strongly)", "urged", "", "urged", sk=CH), F("Type the word: the words characters say to each other.", "dialogue", "d…", "dialogue", sk="Vocabulary"),
       F("Minh ___ and looked out of the window. (breathed out sadly)", "sighed", "", "sighed", sk=CH), F("His mother tapped her foot ___. (not able to wait)", "impatiently", "", "impatiently", sk=CH),
       W("Write 3–4 sentences about a character who would rather be outdoors than at school or work. Show what the character is like with dialogue and an action.",
         [("uses dialogue in quotation marks", "['‘\"“][^'’\"”]+['’\"”]"), ("uses a reporting verb", "said|urged|sighed|shouted|whispered|asked|laughed|cried"), ("describes an action", "looked|climbed|ran|walked|stared|smiled|jumped|sat")],
         "Lan stared at the board and sighed. 'Can we have the lesson outside?' she asked. The teacher shook her head. When the bell rang, Lan ran to the garden and climbed her favourite tree.",
         words=26, sent=(3, 6), sk="Writing", d="VH")]
BANK_59 = {"r": L59 + P59[:4], "p": P59[4:]}

BANK = {"5.1": BANK_51, "5.2": BANK_52, "5.3": BANK_53, "5.4": BANK_54, "5.5": BANK_55, "5.6": BANK_56, "5.7": BANK_57, "5.9": BANK_59}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 7, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "5.1": R("School newsletter", "Read about a school camping trip and notice -ing forms.", "Lesson 5.1 (LB pp. 108–109)", "Year 7 students spent two days at an activity centre.",
             [["challenge", "something difficult that tests your skills"], ["field", "an area of grass"], ["sausage", "meat in a long thin skin"], ["agree", "have the same opinion"]],
             "As you read, find three new skills the students learned.",
             MC("What is the newsletter about?", "a school camping trip", ["a sports competition", "a cooking class"], o="O1", skill=RD, reason="Paragraph 1."),
             [ev(MC("Who helped with the tents?", "the instructors", ["the parents", "the cooks"], o="O1", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes the forest walk?", 3, 5, "Paragraph 3."),
              ev(MC("Why was finding the way back difficult?", "they had no phone", ["it was dark", "the map was wrong"], o="O1", skill=RD, reason="Paragraph 3: without a phone."), 3),
              ev(MC("What did everyone agree?", "spending time outdoors was a great way to learn", ["the food was bad", "tents are comfortable"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “___ up the tents was the first challenge.” Type the -ing form.", "Putting", "", "Putting", sk=IG),
              F("Paragraph 2: “not very good at ___ the instructions”. Type the -ing form.", "following", "", "good at following", sk=IG)],
             W2("Read to write: which part of the trip would you enjoy most? Answer in 2–3 sentences with two -ing forms.", [("uses -ing forms", "(\\b\\w+ing\\b[\\s\\S]*){2}"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I would enjoy sitting round the campfire most. Singing songs and telling stories sounds fun.")),
    "5.2": R("Magazine article", "Learn about forest bathing and notice the present simple and continuous.", "Lesson 5.2 (LB pp. 110–111)", "Spending time among trees can help you feel better.",
             [["heart rate", "how fast your heart beats"], ["chemical", "a substance made by nature or people"], ["patient", "a person a doctor looks after"], ["notice", "see or hear something"]],
             "As you read, find two benefits of forest bathing.",
             MC("What is the main idea?", "spending slow time in nature is good for us", ["Japan has the biggest forests", "running is better than walking"], o="O2", skill=RD, reason="Paragraph 3."),
             [ev(MC("How do you do forest bathing?", "walk slowly and notice things with your senses", ["swim in a lake", "run fast"], o="O2", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph tells you what research shows?", 3, 5, "Paragraph 3."),
              ev(MC("What are some schools doing?", "taking classes outdoors", ["closing earlier", "planting forests"], o="O2", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("How does the writer end the article?", "with a question to the reader", ["with a joke", "with a list"], o="O2", skill=RD, reason="Paragraph 5: What can you hear right now?"), 5)],
             [F("Paragraph 3: “Trees also ___ chemicals.” Type the verb (a fact).", "produce", "", "present simple", sk=PS),
              F("Paragraph 4: “more and more people are ___ forest bathing”. Type the -ing form.", "trying", "", "are trying", sk=PS)],
             W2("Read to write: describe what you can hear and see right now in 2–3 sentences (present continuous).", [("uses the present continuous", "\\b(am|'m|is|are|'s|'re)\\s+\\w+ing\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Right now, a dog is barking outside. My brother is watching TV and the rain is falling.")),
    "5.3": R("Story", "Read how two hikers get help and notice directions.", "Lesson 5.3 (LB pp. 112–113)", "Two friends have a problem on a hike.",
             [["slip", "slide and fall"], ["ankle", "the joint between your foot and leg"], ["calm", "not worried"], ["gate", "a door in a fence or wall"]],
             "As you read, find the landmarks Ben uses.",
             MC("What is the story about?", "two hikers who get help after an accident", ["a race in the mountains", "a lost dog"], o="O3", skill=RD, reason="Paragraph 1."),
             [ev(MC("How did Asha hurt her ankle?", "she slipped on a wet rock", ["she fell off a bike", "she jumped off a wall"], o="O3", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph gives the instructor's directions?", 4, 5, "Paragraph 4."),
              ev(MC("What could Ben hear?", "traffic in the distance", ["a river", "music"], o="O3", skill=RD, reason="Paragraph 3."), 3),
              ev(F("How long did they wait for the car? ___ minutes. Type a number.", "20|twenty", "", "Paragraph 5.", sk=RD), 5)],
             [F("Paragraph 4: “___ the path along the wall”. Type the imperative.", "Follow", "", "Follow", sk=DI), F("Paragraph 4: “walk ___ the traffic noise”. Type the preposition.", "towards", "", "towards", sk=DI)],
             W2("Read to write: write the instructor's directions in your own words (2–3 sentences).", [("uses imperatives", "\\b(follow|walk|go|wait|turn|cross)\\b"), ("uses a preposition of movement", "along|towards|past|over|through")],
                "Follow the path along the stone wall. Walk towards the traffic and wait at the gate.")),
    "5.4": R("Travel website", "Read about adventure activities and how they are explained.", "Lesson 5.4 (LB pp. 114–115)", "Queenstown in New Zealand is famous for adventure sports.",
             [["courage", "the ability to do something frightening"], ["bounce", "move up again after hitting something"], ["inflatable", "filled with air"], ["nearby", "not far away"]],
             "As you read, find which activity you would choose.",
             MC("What is the purpose of the text?", "to make readers want to try adventure activities", ["to warn people about danger", "to describe the history of New Zealand"], o="O4", skill=RD, reason="It's a travel website advert."),
             [ev(MC("What is bungee jumping?", "jumping off a high bridge on an elastic rope", ["jumping from a plane", "rolling in a ball"], o="O4", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about rafting?", 3, 5, "Paragraph 3."),
              ev(MC("What do you fly over when paragliding?", "the lake and mountains", ["the city", "the sea"], o="O4", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What can people who don't like danger do?", "walk, cycle or kayak", ["skydive", "nothing"], o="O4", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “It's ___ you go down a fast river”. Type the missing word.", "when", "", "It's when you …", sk=EX)],
             W2("Read to write: which activity would you choose? Explain it and give a reason in 2–3 sentences.", [("names an activity", "bungee|raft|paraglid|kayak|walk|bik"), ("gives a reason", "because|so|as")],
                "I would choose kayaking because I love being on the water. It's when you paddle a small, narrow boat.")),
    "5.5": R("Information text", "Learn about New Zealand and notice superlatives.", "Lesson 5.5 (LB pp. 116–117)", "New Zealand has some amazing landscapes.",
             [["translate", "change words into another language"], ["varied", "of many different kinds"], ["symbol", "a sign or picture that represents something"], ["hemisphere", "half of the Earth"]],
             "As you read, find three superlatives.",
             MC("What is the text about?", "facts about New Zealand", ["a holiday diary", "how to climb a mountain"], o="O5", skill=RD, reason="It gives facts about the country."),
             [ev(MC("What are the two main islands called?", "the North Island and the South Island", ["Auckland and Wellington", "Aotearoa and Aoraki"], o="O5", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph tells you about the capital?", 3, 5, "Paragraph 3."),
              ev(MC("What is the country's most famous symbol?", "the kiwi", ["the silver fern", "a volcano"], o="O5", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Which months are the warmest?", "December, January and February", ["June, July and August", "March and April"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Aoraki … is the ___ mountain in the country.” Type the superlative.", "highest", "", "highest", sk=SU),
              F("Paragraph 3: “Auckland is the ___ city.” Type the superlative.", "biggest", "", "biggest", sk=SU)],
             W2("Read to write: write three superlative facts about your town or country.", [("uses superlatives", "(\\bthe (\\w+est|most \\w+|best)\\b[\\s\\S]*){2}"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "The biggest market in my town is open on Sundays. The most famous dish is pho. The best time to visit is autumn.")),
    "5.6": R("Text messages", "Read messages about a trip and notice future forms.", "Lesson 5.6 (LB pp. 118–119)", "Alana is going to visit her aunt in New Zealand.",
             [["booked", "arranged and paid for"], ["brilliant", "very good"], ["surfing", "riding on waves on a board"], ["gear", "equipment"]],
             "As you read, find one arrangement, one plan and one prediction.",
             MC("What are the messages about?", "Alana's trip to New Zealand", ["a school exam", "a birthday party"], o="O6", skill=RD, reason="Message 1."),
             [ev(MC("What time does Alana arrive?", "at 6 a.m. on the 23rd", ["at midnight on the 21st", "at 6 p.m. on the 22nd"], o="O6", skill=RD, reason="Message 1."), 1),
              EVQ("Which message predicts the weather?", 2, 5, "Message 2: It'll be summer here."),
              ev(MC("What does Paula tell Alana to bring?", "a wetsuit", ["a helmet", "a life jacket"], o="O6", skill=RD, reason="Message 4."), 4),
              ev(MC("When are Alana and her mum going to buy a wetsuit?", "tomorrow", ["in Auckland", "next month"], o="O6", skill=RD, reason="Message 5."), 5)],
             [F("Message 1: “I'm ___ to Auckland on 21st December”. Type the -ing form.", "flying", "", "'m flying (arrangement)", sk=FU),
              F("Message 3: “What ___ I bring?” Type the missing word.", "shall", "", "Shall I …?", sk=FU)],
             W2("Read to write: write Paula's reply to message 5 (2–3 sentences) with will and going to.", [("uses will", "will|'ll|won't"), ("uses going to", "going to")],
                "Great idea! You're going to love surfing. I'll meet you at the airport.")),
    "5.7": R("Advert (model)", "See how an advert persuades the reader.", "Lesson 5.7 (LB pp. 120–121)", "An advert invites people to visit Ha Long Bay.",
             [["limestone", "a type of white or grey rock"], ["cave", "a large hole in the side of a hill or rock"], ["deck", "the floor of a boat"], ["limited", "not many"]],
             "As you read, find the questions, imperatives and promises.",
             MC("What is the purpose of the text?", "to persuade people to book a trip", ["to tell a story", "to give news"], o="O7", skill=RD, reason="Book now – places are limited."),
             [ev(MC("How does the advert start?", "with questions to the reader", ["with a date", "with a price"], o="O7", skill=AD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the evening?", 3, 5, "Paragraph 3."),
              ev(MC("Who keeps visitors safe?", "friendly guides", ["the police", "the parents"], o="O7", skill=RD, reason="Paragraph 4."), 4),
              EVQ("Which paragraph includes a photo caption?", 5, 5, "Paragraph 5.")],
             [F("Paragraph 3: “You___ eat fresh seafood under the stars.” Type the short form of will.", "'ll", "", "You'll", sk=AD),
              F("Paragraph 2: “for ___ views”. Type the strong adjective.", "breathtaking", "", "breathtaking", sk=AD)],
             W2("Read to write: write a catchy heading and two sentences for an advert for a place you know.", [("uses a question or imperative", "\\?|^\\s*(come|discover|visit|try|explore)\\b"), ("uses will", "will|'ll")],
                "Discover Phong Nha! Explore the biggest caves in the world. You'll never forget it.")),
    "5.9": R("Story (Camday)", "Read a story and see how the writer shows character.", "Lesson 5.9 Fiction (LB pp. 124–127)", "Minh's family thinks he is a dreamer – but they are wrong.",
             [["concentrate", "think carefully about one thing"], ["lean", "bend to one side"], ["dive", "go head first into water"], ["naturalist", "a person who studies plants and animals"]],
             "As you read, notice what Minh says and does.",
             MC("What is the story mainly about?", "a boy who is happiest in nature", ["a boy who wants to be a baker", "a lost bird"], o="O9", skill=RD, reason="He escapes to the river and his mother sees his talent."),
             [ev(MC("What did Minh forget every week?", "his keys", ["his lunch", "his bike"], o="O9", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the bakery?", 2, 5, "Paragraph 2."),
              ev(MC("What colours was the kingfisher?", "blue and orange", ["black and white", "green and red"], o="O9", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Why does his mother change her mind?", "Minh shows how much he knows about birds", ["he says sorry", "he counts the rolls"], o="O9", skill=RD, reason="One step of inference from paragraph 5."), 5)],
             [F("Paragraph 2: “'Count the bread rolls, Minh,' she ___.” Type the reporting verb.", "urged", "", "urged", sk=CH),
              F("Paragraph 1: “his mother ___.” (breathed out sadly) Type the verb.", "sighed", "", "sighed", sk=CH)],
             W2("Read to write: write what Minh's mother says next, with a reporting verb.", [("uses quotation marks", "['‘\"“]"), ("uses a reporting verb", "said|asked|laughed|smiled|whispered|urged")],
                "'Next Saturday, you can show me the river,' she said with a smile.", words=10, sent=(1, 3))),
}

STOPS = {
    "5.1": [K("O1", "In the opening text, what was the first challenge?", "putting up the tents", "cooking supper", "reading a map", "Putting up the tents was the first challenge."),
            K("O1", "Which word means “a small light that you carry”?", "torch", "compass", "tent", "torch."),
            K("O1", "We use an -ing form …", "as a subject and after prepositions", "only in the past", "only in questions", "Putting up a tent is easy. · good at reading."),
            K("O1", "___ up a tent is easy with two people.", "Putting", "Put", "To putting", "-ing as the subject."),
            K("O1", "Are you good at ___ a map?", "reading", "read", "to read", "after a preposition: -ing."),
            K("O1", "We enjoy ___ over a campfire.", "cooking", "to cook", "cook", "enjoy + -ing."),
            K("O1", "Which sentence is correct?", "I'm good at swimming.", "I'm good at swim.", "I'm good to swimming.", "good at + -ing.")],
    "5.2": [K("O2", "In the opening text, what is shinrin-yoku?", "forest bathing", "a kind of swimming", "a Japanese sport", "'forest bathing'."),
            K("O2", "Which word means “become calm and less worried”?", "relax", "breathe", "stress", "relax."),
            K("O2", "We use the present continuous for …", "things happening now or around now", "facts that are always true", "habits", "Right now, I'm listening."),
            K("O2", "Trees ___ oxygen.", "produce", "are producing", "produces", "A fact → present simple."),
            K("O2", "Look! A squirrel ___ up the tree.", "is climbing", "climbs", "climb", "Now → present continuous."),
            K("O2", "More people ___ time in nature these days.", "are spending", "spend always", "spends", "A change in progress."),
            K("O2", "Which sentence is correct?", "I go to school by bus every day.", "I am going to school by bus every day.", "I going to school by bus every day.", "A habit → present simple.")],
    "5.3": [K("O3", "In the opening story, what happened to Asha?", "she hurt her ankle", "she lost the map", "she fell in the river", "Asha … hurt her ankle."),
            K("O3", "Which word means “something easy to see that helps you know where you are”?", "landmark", "shelter", "route", "landmark."),
            K("O3", "We give directions with …", "imperatives like Follow and Turn", "questions", "the past simple", "Follow the path. Turn left."),
            K("O3", "___ the path along the river.", "Follow", "Following", "To follow", "imperative."),
            K("O3", "Cross the bridge and turn ___.", "left", "on left", "to left", "turn left."),
            K("O3", "Walk ___ the forest. (in the direction of)", "towards", "over", "along", "towards."),
            K("O3", "Which sentence is correct?", "Turn left at the farm.", "Turn to left at the farm.", "Turning left at the farm.", "turn left.")],
    "5.4": [K("O4", "In the opening text, what is Queenstown known as?", "the adventure capital of the world", "the capital of New Zealand", "the city of lakes", "the adventure capital of the world."),
            K("O4", "Which word means “jumping from a plane with a parachute”?", "skydiving", "kayaking", "rafting", "skydiving."),
            K("O4", "To explain an activity, we can say …", "It's when you …", "It was …", "I have …", "Bungee jumping is when you …"),
            K("O4", "Skydiving is ___ you jump out of a plane.", "when", "where", "what", "It's when you …"),
            K("O4", "___ you ever been rafting?", "Have", "Did", "Are", "Have you ever …?"),
            K("O4", "You must wear a ___ to protect your head.", "helmet", "life jacket", "wetsuit", "helmet."),
            K("O4", "Which sentence is correct?", "Have you ever been kayaking?", "Have you ever went kayaking?", "Did you ever been kayaking?", "Have you ever + past participle.")],
    "5.5": [K("O5", "In the opening text, which is the highest mountain in New Zealand?", "Aoraki", "Wellington", "the Southern Alps", "Aoraki is the highest mountain."),
            K("O5", "Which word means “a large mass of ice that moves slowly”?", "glacier", "geyser", "volcano", "glacier."),
            K("O5", "Superlatives compare …", "one thing with all the others in a group", "two things only", "the past and the present", "the highest mountain in the country."),
            K("O5", "Aoraki is the ___ mountain.", "highest", "most high", "higher", "the highest."),
            K("O5", "It's one of the ___ beautiful countries.", "most", "more", "much", "the most beautiful."),
            K("O5", "Summer is the ___ time to visit.", "best", "goodest", "most good", "good → best."),
            K("O5", "Which sentence is correct?", "It's the biggest lake.", "It's the most biggest lake.", "It's the bigest lake.", "biggest.")],
    "5.6": [K("O6", "In the opening messages, when is Alana flying to Auckland?", "on 21st December", "on 23rd December", "in January", "I'm flying to Auckland on 21st December."),
            K("O6", "Which word means “a card that lets you get on a plane”?", "boarding pass", "wetsuit", "gear", "boarding pass."),
            K("O6", "We use the present continuous for the future when …", "it is a fixed arrangement", "we make a quick decision", "we guess", "I'm flying on the 21st."),
            K("O6", "We ___ get a wetsuit tomorrow. (plan)", "'re going to", "will", "are", "a plan → going to."),
            K("O6", "Don't worry – it ___ be warm and dry.", "'ll", "is going", "shall", "information → will."),
            K("O6", "___ I bring a helmet?", "Shall", "Will", "Am", "Shall I …?"),
            K("O6", "Which sentence is correct?", "Look at the clouds! It's going to rain.", "Look at the clouds! It's going rain.", "Look at the clouds! It will to rain.", "going to + verb.")],
    "5.7": [K("O7", "In the opening advert, which place does it invite you to?", "Ha Long Bay", "Sa Pa", "Hoi An", "Come to Ha Long Bay!"),
            K("O7", "Which word means “words under a photo that explain it”?", "caption", "heading", "advert", "caption."),
            K("O7", "A good advert …", "speaks directly to the reader", "uses only the past tense", "has no heading", "questions, imperatives, will."),
            K("O7", "___ for adventure this summer?", "Looking", "Look", "Looked", "Looking for …?"),
            K("O7", "You ___ never forget it.", "'ll", "are", "did", "will for promises."),
            K("O7", "___ now – places are limited!", "Book", "Booking", "Booked", "imperative."),
            K("O7", "Which is a good advert heading?", "Discover Ha Long Bay!", "Information about a bay", "A text about Vietnam", "catchy and short.")],
    "5.9": [K("O9", "In the opening story, what did Minh's family think he was?", "a dreamer", "a baker", "a naturalist", "his family agreed he was a dreamer."),
            K("O9", "Which word means “the words that characters say to each other”?", "dialogue", "character", "branch", "dialogue."),
            K("O9", "Writers show character through …", "what people say and do", "only the title", "the page numbers", "dialogue and actions."),
            K("O9", "'Count the rolls!' his mother ___. (said strongly)", "urged", "whispered", "laughed", "urged."),
            K("O9", "Minh ___ and looked out of the window. (breathed out sadly)", "sighed", "shouted", "ran", "sighed."),
            K("O9", "His mother tapped her foot ___.", "impatiently", "patiently", "impatient", "adverb."),
            K("O9", "Which line shows Minh is happy?", "'This is my place!' Minh shouted happily.", "Minh sighed.", "The numbers kept slipping away.", "shouted happily.")],
}

T33t = L("Track 33 · The plan for the trip", "The teacher explains what will happen at the activity centre.", "cup:ge7/track33", [{"e": "⛺", "t": "Tents"}, {"e": "🔥", "t": "Campfire"}])
T36t = L("Track 36 · The land of adventure", "Alana reads her mum an advert about New Zealand.", "cup:ge7/track36", [{"e": "🇳🇿", "t": "New Zealand"}, {"e": "🪂", "t": "Activities"}])
T35t = L("Track 35 · Lost on a hike", "Lee phones the Outdoor Centre.", "cup:ge7/track35", [{"e": "📞", "t": "A phone call"}, {"e": "🗺️", "t": "The map"}])
T37t = L("Track 37 · Messages to New Zealand", "Alana and Aunt Paula send messages.", "cup:ge7/track37", [{"e": "📱", "t": "Messages"}, {"e": "✈️", "t": "The flight"}])
LA1 = [MC("What is the first thing they will do at the centre?", "put up their tents", ["have lunch", "go for a walk"], reason="the first thing we'll do is put up our tents"),
       MC("What will they use to find their way?", "a compass and a map", ["a phone", "a guide book"], reason="You're going to use a compass … and learn to read a map."),
       MC("What will they identify on the worksheet?", "trees, plants and wildlife", ["rocks", "stars"], reason="identify trees and plants and wildlife"),
       C("Complete the summary. (2 marks)", "Lunch is at {0}. After supper, they are going to listen to stories and sing {1}.", ["12.30", "songs"], "", "12.30 / songs", sk=LI)]
LA2 = [MC("What does Mum think bungee jumping is?", "jumping off a bridge with elastic tied to your feet", ["jumping from a plane", "a kind of boat"], reason="Is that when you jump off a bridge with a long piece of elastic …"),
       MC("What is white-water rafting?", "going down a fast river in an inflatable boat", ["sailing on a lake", "surfing"], reason="when you go down a very fast river in an inflatable boat"),
       MC("What happens in skydiving?", "you open the parachute at the last minute", ["you never use a parachute", "you jump off a hill"], reason="you only open the parachute at the last minute"),
       C("Complete the summary. (2 marks)", "Lake {0} is north-east of the city. You can go walking, fishing and {1} there.", ["Wanaka", "sailing|kayaking|hiking|mountain biking|water skiing"], "", "Wanaka / sailing", sk=LI)]
LB1 = [MC("Who is hurt?", "Marco", ["Lee", "the woman"], reason="Marco has hurt his leg."),
       MC("Can Marco walk?", "yes, but only with help", ["no, not at all", "yes, very fast"], reason="he can walk but we're helping him"),
       MC("What are they walking towards?", "a forest", ["a lake", "a town"], reason="we're walking towards a forest"),
       C("Complete the summary. (2 marks)", "The path turns {0} just before the forest. The centre will send someone to {1} them up.", ["left", "pick"], "", "left / pick", sk=LI)]
LB2 = [F("In which month is Alana going to see Paula? Type it.", "December", "", "in December", sk=LI),
       MC("What activities does Alana want to do?", "kayaking and white-water rafting", ["skiing and skating", "skydiving and zorbing"], reason="I want to go kayaking and white-water rafting."),
       MC("Where will Alana enjoy surfing?", "at Whale Bay", ["at Lake Wanaka", "in Queenstown"], reason="You'll enjoy surfing at Whale Bay!"),
       C("Complete the summary. (2 marks)", "Alana has checked in {0} and has got her boarding {1}.", ["online", "pass"], "", "online / pass", sk=LI)]
TXA = """The Night Walk
Every summer, the rangers at Cuc Phuong National Park lead night walks through the forest. Most visitors have never been in a forest after dark, and for many it is the most exciting part of their trip.
Before the walk, the ranger explains the rules. 'You mustn't use bright torches, and you need to walk quietly,' she says. 'The animals are listening to you.'
During the walk, visitors use red lights, which do not disturb the animals. They often see flying squirrels gliding between the trees, and sometimes a slow loris watching them from a branch. Fireflies light up the path like tiny stars.
'I was nervous at first,' says Thao, aged 12. 'But walking in the dark was amazing. I'm going to come back next year with my cousins.'"""
TXB = """The Island Challenge
On a small island off the coast of Scotland, teenagers spend a week learning outdoor skills. There are no shops, no cars and very little phone signal.
Each group of six has to build a shelter, cook their own food and find their way around the island with a map and compass. The instructors are always nearby, but they let the students make their own decisions.
'The hardest part was lighting a fire in the wind,' says Callum, aged 14. 'It took us an hour! But it was the best meal I've ever eaten.'
At the end of the week, every group plans and leads a walk for the others. 'I'm not as shy as I was,' says Priya, aged 13. 'I'm sure I'll use these skills for the rest of my life.'"""
RA = [MC("When do the night walks take place?", "every summer", ["every winter", "every night of the year"], reason="Every summer, the rangers … lead night walks."),
      MC("What must visitors not use?", "bright torches", ["red lights", "maps"], reason="You mustn't use bright torches."),
      F("Why do visitors use red lights? They do not ___ the animals. Type one word.", "disturb", "", "which do not disturb the animals", sk=RD),
      MC("What do visitors often see gliding between the trees?", "flying squirrels", ["bats", "owls"], reason="flying squirrels gliding between the trees"),
      F("What lights up the path like tiny stars? Type one word.", "fireflies", "", "Fireflies light up the path.", sk=RD),
      F("In paragraph 3, 'which' refers to the red ___. Type one word.", "lights", "", "red lights, which do not disturb …", sk=RD),
      C("Evidence (2 marks): was Thao relaxed at the start? Type yes or no, then copy the words that show it.", EV, ["no", "/i was nervous at first/i || I was nervous at first"], "", "no – “I was nervous at first”.", sk=RD),
      C("Evidence (2 marks): does Thao want to do the walk again? Type yes or no, then copy the words that show it.", EV, ["yes", "/i'?m going to come back next year/i || I'm going to come back next year"], "", "yes – “I'm going to come back next year”.", sk=RD)]
RB = [MC("Where does the Island Challenge take place?", "on a small island off the coast of Scotland", ["in a forest in Wales", "on a mountain in Norway"], reason="On a small island off the coast of Scotland"),
      MC("How long does the course last?", "a week", ["a weekend", "a month"], reason="teenagers spend a week"),
      F("How many students are in each group? Type a number.", "6|six", "", "Each group of six", sk=RD),
      MC("What do the instructors let students do?", "make their own decisions", ["use their phones", "go home early"], reason="they let the students make their own decisions"),
      F("How long did it take Callum's group to light a fire? An ___. Type one word.", "hour", "", "It took us an hour!", sk=RD),
      MC("What does every group do at the end of the week?", "plan and lead a walk", ["take an exam", "cook a meal for parents"], reason="every group plans and leads a walk for the others"),
      C("Evidence (2 marks): did Callum enjoy the meal? Type yes or no, then copy the words that show it.", EV, ["yes", "/it was the best meal i'?ve ever eaten/i || it was the best meal I've ever eaten"], "", "yes – “it was the best meal I've ever eaten”.", sk=RD),
      C("Evidence (2 marks): has Priya changed? Type yes or no, then copy the words that show it.", EV, ["yes", "/i'?m not as shy as i was/i || I'm not as shy as I was"], "", "yes – “I'm not as shy as I was”.", sk=RD)]
GA = [F("Use of English: ___ up a tent is easy. (put)", "Putting", "", "Putting", sk=IG), F("Use of English: Are you good at ___ maps? (read)", "reading", "", "reading", sk=IG),
      F("Use of English: Trees ___ oxygen. (produce)", "produce", "", "produce", sk=PS), F("Use of English: Look! It ___. (snow)", "'s snowing|is snowing", "", "is snowing", sk=PS),
      F("Use of English: Cross the bridge and turn ___.", "left|right", "", "left", sk=DI), F("Use of English: Aoraki is the ___ mountain. (high)", "highest", "", "highest", sk=SU),
      F("Use of English: Summer is the ___ time to visit. (good)", "best", "", "best", sk=SU), F("Use of English: I ___ to Hanoi on Friday. It's booked. (fly)", "'m flying|am flying", "", "'m flying", sk=FU),
      F("Use of English: ___ I bring a jacket?", "Shall", "", "Shall", sk=FU),
      MC("Use of English: Choose the correct sentence.", "We enjoyed cooking over the fire.", ["We enjoyed to cook over the fire.", "We enjoyed cook over the fire."], reason="enjoy + -ing")]
GB = [F("Use of English: I'm not keen on ___ in a tent. (sleep)", "sleeping", "", "sleeping", sk=IG), F("Use of English: ___ a compass is difficult. (use)", "Using", "", "Using", sk=IG),
      F("Use of English: I usually ___ to school. (walk)", "walk", "", "walk", sk=PS), F("Use of English: Shh! The baby ___. (sleep)", "'s sleeping|is sleeping", "", "is sleeping", sk=PS),
      F("Use of English: Walk ___ the forest. (in the direction of)", "towards", "", "towards", sk=DI), F("Use of English: Auckland is the ___ city. (big)", "biggest", "", "biggest", sk=SU),
      F("Use of English: It was the ___ storm of the year. (bad)", "worst", "", "worst", sk=SU), F("Use of English: Look at those clouds! It ___ rain.", "'s going to|is going to", "", "'s going to", sk=FU),
      F("Use of English: I'm sure you ___ love it.", "'ll|will", "", "'ll", sk=FU),
      MC("Use of English: Choose the correct sentence.", "Have you ever been rafting?", ["Have you ever went rafting?", "Did you ever been rafting?"], reason="Have you ever + past participle")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about an outdoor activity you enjoy or don't enjoy. Use an -ing form.",
            [("an -ing form after enjoy / like / good at / keen on, or as a subject", "\\b(enjoy|like|love|hate|good at|keen on|interested in|mind)\\s+\\w+ing\\b|^\\s*[A-Z][a-z]+ing\\b"), ("names an activity", "\\w+ing")],
            "I really enjoy cycling in the countryside.", words=6, sent=(1, 1), o="O1", hint="enjoy + -ing / -ing as the subject")
    q28 = W("Q28 (2 marks). Write TWO sentences about your next holiday: one fixed arrangement (present continuous) and one prediction (will).",
            [("a fixed arrangement", "\\b(am|'m|is|are|'re)\\s+\\w+ing\\b"), ("a prediction with will", "\\bwill\\b|'ll|won't")],
            "We're visiting Da Lat in July. I think it'll be cool and sunny.", words=12, sent=(2, 2), o="O6", hint="I'm …ing on … · It'll …")
    q29 = W("Q29 (6 marks). Write an advert (80–100 words) for an outdoor adventure trip in your country. Use a heading, questions to the reader, imperatives, superlatives and will.",
            [("Content: names the place and activities", "[A-Z][a-z]+[\\s\\S]*(hik|kayak|climb|swim|camp|cycl|raft|walk|explor)"), ("Content: gives practical information", "provided|suitable|guides|book|price|equipment|safe"),
             ("Organisation: catchy heading or opening question", "^[^\\n]*(!|\\?)"), ("Organisation: ends with a call to action", "book now|call|sign up|join us|don't miss"),
             ("Language: imperatives and will", "\\b(come|discover|try|explore|book|join)\\b[\\s\\S]*\\b(will|'ll)\\b|\\b(will|'ll)\\b[\\s\\S]*\\b(come|discover|try|explore|book|join)\\b"), ("Language: a superlative", "\\bthe (\\w+est|most \\w+|best)\\b")],
            "Discover Phong Nha!\nLooking for the adventure of your life? Want to explore some of the biggest caves in the world? Come to Phong Nha!\nSwim in underground rivers, kayak through dark caves and hike through the jungle. In the evening, you'll relax by the river and eat delicious local food.\nOur trips are suitable for teenagers and families. All equipment is provided, and our experienced guides will keep you safe.\nYou'll never forget it. Book now – places are limited!",
            words=70, sent=(5, 12), o="O7", hint="Heading! Question? Imperatives. You'll … the most … Book now!")
    return [q27, q28, q29]


TESTS = {5: (paper((T33t, LA1), (T36t, LA2), TXA, RA, GA, writing_set()), paper((T35t, LB1), (T37t, LB2), TXB, RB, GB, writing_set()))}
