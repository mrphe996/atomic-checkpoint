# -*- coding: utf-8 -*-
"""Camday ESL Stage 9 · Unit 5 Technology: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE9 recordings (Tracks 27–31); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

RW, FU, DP, HD = "Relative clauses with which", "Ways of talking about the future", "Phrases for discussion", "have something done"
CX, FC, RP, WD = "Using context to understand new words", "Future continuous", "Writing a report", "Working out difficult words"

# ================================================================== 5.1 which (Track 27)
T27 = L("Track 27 · Three generations online", "A radio host asks a girl, her father and her grandmother how they use social media.", "cup:ge9/track27",
        [{"e": "👧", "t": "Ameena"}, {"e": "👨", "t": "Yusuf"}, {"e": "👵", "t": "Nabila"}])
L51 = lis([MC("Listen to Track 27. Why does Ameena use several platforms?", "each one is good for something different", ["her friends make her", "one is too slow"], o="O1", skill=LI, reason="one that is good for sharing photos, there's another that's good for quick messages"),
           MC("Listen again. Which hashtag is one of Ameena's favourites?", "handmade", ["holiday", "football"], o="O1", skill=LI, reason="hashtag 'handmade' is one of my favourites"),
           MC("Listen again. What surprises a lot of Nabila's friends?", "that she loves social media", ["that she can cook", "that she travels"], o="O1", skill=RW, reason="I wouldn't be without it, which surprises a lot of my friends"),
           MC("Listen again. What does Nabila use vlogging for?", "keeping in touch with family around the world", ["selling things", "teaching cooking"], o="O1", skill=LI, reason="keep in touch with members of the family all around the world"),
           MC("Listen again. What does Yusuf use at work?", "just email", ["video calls", "vlogs"], o="O1", skill=LI, reason="in my work, I just use email")], T27)
P51 = [F("Example: My gran vlogs every day, which surprises her friends.\nNow you: He still types all his emails, ___ is very slow.", "which", "", "comma + which", sk=RW),
       F("I can video-call my cousins, which ___ great.", "is", "", "which + singular verb", sk=RW), F("We use the same app, which ___ it easy to keep in touch. (make)", "makes", "", "which + singular verb", sk=RW),
       F("My uncle doesn't use social media, which ___ me. (surprise)", "surprises|surprised", "", "which + singular verb", sk=RW), F("I use my phone to keep in ___ with friends.", "touch", "", "keep in touch", sk=RW),
       F("She posted a funny video, ___ got a thousand likes.", "which", "", "which", sk=RW),
       F("Type the word: a photo that you take of yourself.", "selfie|a selfie", "s…", "selfie", sk="Vocabulary"),
       F("My computer is five years old, ___ is very old for a computer.", "which", "", "which", sk=RW), F("Gran started a vlog, which surprised ___. (all of us)", "everyone|everybody|us|all of us", "", "which clause", sk=RW),
       F("The phone fell in the water, ___ was a disaster.", "which", "", "which", sk=RW),
       F("Find the mistake. Type the whole sentence correctly: “My gran vlogs every day, what surprises her friends.”", "My gran vlogs every day, which surprises her friends", "", "which, not what", sk=RW, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He still types his emails, that is very slow.”", "He still types his emails, which is very slow", "", "which after a comma", sk=RW, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I share recipes online which are great for my family.”", "I share recipes online, which is great for my family", "", "comma + which + is", sk=RW, d="H"),
       F("Type the word: a joke or image that spreads quickly online.", "meme|a meme", "m…", "meme", sk="Vocabulary"),
       F("Type the word: a video blog.", "vlog|a vlog", "v…", "vlog", sk="Vocabulary"),
       C("Complete the text.", "My grandfather joined a social media platform last year, {0} surprised everyone. Now he posts photos of his garden every day, {1} makes my grandmother laugh. He even uses emojis, {2} is very funny. He says it helps him keep in {3} with old friends.",
         ["which", "which", "which", "touch"], "relative clauses with which", "which / which / which / touch", sk=RW, d="H"),
       F("Practice: My brother never answers his phone, ___ annoys my mum.", "which", "", "which", sk=RW),
       F("Write one sentence about your use of technology with , which is … or , which makes …", "/,\\s*which (is|was|makes|made|means|surprises|annoys|helps)\\b/i", "…, which is …", "I can download books on my phone, which is really useful.", sk=RW, d="H",
         ans="I can download books on my phone, which is really useful."),
       F("Write one sentence about someone in your family and technology, using which to comment on a whole idea.", "/,\\s*which\\b[\\s\\S]{4,}/i", "My dad …, which …", "My dad still uses a very old phone, which makes us laugh.", sk=RW, d="H",
         ans="My dad still uses a very old phone, which makes us laugh."),
       W("How do people in your family use social media? Write 3–4 sentences. Use which to comment on a whole idea at least twice.",
         [("uses , which", ",\\s*which\\b"), ("uses it twice", "(,\\s*which\\b[\\s\\S]*){2}")],
         "My mum uses a messaging app to talk to her sisters, which keeps the family close. My little brother watches cartoons online, which annoys my dad. I post photos of my drawings, which gives me confidence. My grandfather doesn't use social media at all.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: He lost his phone, ___ was a problem.", "which", "", "which", sk=RW),
       F("Review: I keep in ___ with my cousins online.", "touch", "", "keep in touch", sk=RW),
       MC("Review: which sentence is correct?", "Gran started a vlog, which surprised us.", ["Gran started a vlog, what surprised us.", "Gran started a vlog, that surprised us."], o="O1", skill=RW, reason="comma + which."),
       ]
BANK_51 = {"r": L51[:2] + P51[0:5], "p": L51[2:] + P51[5:16], "a": P51[16:19], "m": P51[19:]}

# ================================================================== 5.2 future forms (light)
P52 = [F("In twenty years, most homes ___ be smart homes.", "will", "", "will for predictions", sk=FU), F("Look at those clouds! It's ___ to rain.", "going", "", "going to + evidence", sk=FU),
       F("The floors will be ___ by a robot. (clean)", "cleaned", "", "future passive", sk=FU), F("Type the word: a device that notices heat, light or movement.", "sensor|a sensor", "s…", "sensor", sk="Vocabulary"),
       MC("Which sentence is about a fixed timetable?", "The film starts at 8.", ["I'm going to watch a film.", "I think I'll watch a film."], o="O2", skill=FU, reason="present simple for timetables"),
       MC("Which sentence is an arrangement?", "We're meeting the engineer on Monday.", ["We meet the engineer usually.", "We will meet the engineer probably."], o="O2", skill=FU, reason="present continuous"),
       F("Find the mistake. Type the whole sentence correctly: “The shopping will order by the fridge.”", "The shopping will be ordered by the fridge", "", "future passive", sk=FU, d="H"),
       F("Write one prediction about homes in the future with will or will be + past participle.", "/\\bwill (be \\w+(ed|en|n|t)|\\w+)\\b/i", "Homes will …", "In the future, windows will be cleaned by small robots.", sk=FU, d="H",
         ans="In the future, windows will be cleaned by small robots.")]
BANK_52 = {"r": P52[:7], "p": P52[7:]}

# ================================================================== 5.3 discussion phrases (Track 28)
T28 = L("Track 28 · Digital media: good or bad?", "A radio programme with two interviews: a politician and a journalist.", "cup:ge9/track28",
        [{"e": "🏛️", "t": "Laura Wilson"}, {"e": "📰", "t": "Dev Sharma"}, {"e": "📱", "t": "Screens"}])
L53 = lis([MC("Listen to Track 28. What is Laura Wilson worried about?", "young people won't learn to socialise face to face", ["phones are too expensive", "schools are too strict"], o="O3", skill=LI, reason="young people will not be able to socialise face to face"),
           MC("Listen again. What limit on screen time does she suggest?", "no more than an hour a day", ["no more than three hours a day", "no screens at all"], o="O3", skill=LI, reason="No more than an hour a day."),
           MC("Listen again. How many parents did the researchers interview?", "more than 2000", ["about 200", "20"], o="O3", skill=LI, reason="interviewed more than 2000 parents"),
           MC("Listen again. Which teenagers spend the most time with their friends?", "the ones who text the most", ["the ones who never text", "the ones who play sport"], o="O3", skill=DP, reason="the teenagers who text the most are the ones who spend the most time actually with their friends"),
           MC("Listen again. How did a 3D program change one student's life?", "he decided he could be an architect", ["he started a business", "he left school"], o="O3", skill=LI, reason="I could be an architect!")], T28)
P53 = [F("Example: In my view, screen time should be limited.\nNow you: What do you ___, Nam?", "think", "", "asking others", sk=DP),
       F("That's a good ___, but texting isn't all bad.", "point", "", "That's a good point", sk=DP), F("___ on what Hoa said, I think apps can help.", "Building", "", "Building on", sk=DP),
       F("Let's sum ___ what we've said.", "up", "", "sum up", sk=DP), F("In my ___, phones should be banned at night.", "view|opinion", "", "In my view", sk=DP),
       F("I see your point, ___ I don't agree.", "but", "", "contrast", sk=DP),
       F("Type the word: understanding how other people feel.", "empathy", "e…", "empathy", sk="Vocabulary"),
       F("Could I just ___ something here? (interrupt politely)", "add|say", "", "interrupting", sk=DP), F("Does anyone ___ have an opinion? (another person)", "else", "", "asking others", sk=DP),
       F("To be ___, I think screens can be useful. (honest)", "honest", "", "To be honest", sk=DP),
       F("Find the mistake. Type the whole sentence correctly: “In my view of, screens are a problem.”", "In my view, screens are a problem", "", "In my view", sk=DP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Let's sum on what we have said.”", "Let's sum up what we have said|Let us sum up what we have said", "", "sum up", sk=DP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “That's a good point, and I disagree.”", "That's a good point, but I disagree|That is a good point, but I disagree", "", "but for contrast", sk=DP, d="H"),
       F("Type the word: unable to stop doing something.", "addicted", "a…", "addicted", sk="Vocabulary"),
       F("Type the word: facts that show something is true.", "evidence", "e…", "evidence", sk="Vocabulary"),
       C("Complete the discussion.", "Chair: What do you {0}, Linh? Linh: In my {1}, phones help us learn. Minh: That's a good {2}, but they also distract us. Chair: OK, let's sum {3}.",
         ["think", "view|opinion", "point", "up"], "phrases for discussion", "think / view / point / up", sk=DP, d="H"),
       F("Practice: ___ on what Minh said, I'd like to add something.", "Building", "", "Building on", sk=DP),
       F("Give your opinion on screen time. Start with In my view or In my opinion.", "/^in my (view|opinion)\\b[\\s\\S]{8,}/i", "In my view, …", "In my view, teenagers should have screen-free evenings.", sk=DP, d="H",
         ans="In my view, teenagers should have screen-free evenings."),
       F("Partly agree with someone. Use That's a good point, but …", "/\\bthat'?s a good point,? but\\b[\\s\\S]{5,}/i", "That's a good point, but …", "That's a good point, but many apps help us with homework.", sk=DP, d="H",
         ans="That's a good point, but many apps help us with homework."),
       W("Write a short discussion (4–6 lines) between three students about whether phones should be allowed at school. Use at least three phrases for discussion.",
         [("uses a discussion phrase", "\\b(in my view|in my opinion|what do you think|that's a good point|building on|let's sum up|to be honest)\\b"),
          ("uses three", "(\\b(in my view|in my opinion|what do you think|that's a good point|building on|let's sum up|to be honest|i agree|i disagree)\\b[\\s\\S]*){3}")],
         "Mai: What do you think, Tuan? Should phones be allowed at school? Tuan: In my view, they should be allowed for research. Lan: That's a good point, but some students play games in class. Tuan: Building on what Lan said, we could keep phones in a box until we need them. Mai: OK, let's sum up: phones can help, but we need rules.",
         words=40, sent=(4, 10), sk="Writing", d="VH"),
       F("Review: In my ___, apps can help.", "view|opinion", "", "In my view", sk=DP),
       F("Review: Let's sum ___.", "up", "", "sum up", sk=DP),
       MC("Review: which is a polite way to disagree?", "That's a good point, but …", ["You're wrong.", "No way!"], o="O3", skill=DP, reason="polite."),
       ]
BANK_53 = {"r": L53[:2] + P53[0:5], "p": L53[2:] + P53[5:16], "a": P53[16:19], "m": P53[19:]}

# ================================================================== 5.4 have something done (Track 29)
T29 = L("Track 29 · A present for a little brother", "Maya and her friends try to think of a present for her younger brother.", "cup:ge9/track29",
        [{"e": "🎁", "t": "Present"}, {"e": "🧩", "t": "Jigsaw"}, {"e": "📖", "t": "Book"}])
L54 = lis([MC("Listen to Track 29. What is Maya's younger brother into?", "computer games and technology", ["football", "music"], o="O4", skill=LI, reason="He likes computer games, anything to do with technology."),
           MC("Listen again. Why doesn't Maya want to buy a tablet?", "it is too expensive", ["he already has one", "it is too small"], o="O4", skill=LI, reason="They're too expensive."),
           MC("Listen again. What did one friend's gran have made into a jigsaw?", "a photo of her cat", ["a family photo", "a painting"], o="O4", skill=HD, reason="She had a photo of my cat made into a jigsaw."),
           MC("Listen again. What can you have done to a story?", "have it personalised", ["have it read aloud", "have it translated"], o="O4", skill=HD, reason="You can have a story personalised."),
           MC("Listen again. How old will Maya's brother be next Thursday?", "six", ["seven", "five"], o="O4", skill=LI, reason="He'll be six next Thursday.")], T29)
P54 = [F("Example: I had my bike repaired.\nNow you: She's having her name ___ on the cup. (engrave)", "engraved", "", "past participle", sk=HD),
       F("You can have a photo ___ into a jigsaw. (make)", "made", "", "irregular participle", sk=HD), F("We'll have the present ___ to his house. (deliver)", "delivered", "", "past participle", sk=HD),
       F("I need to have my eyes ___. (test)", "tested", "", "past participle", sk=HD), F("I ___ my hair cut last Saturday.", "had", "", "had + object + participle", sk=HD),
       F("Are you going to ___ your phone screen fixed?", "have|get", "", "have + object", sk=HD),
       F("Type the word: made specially for one person.", "personalised|personalized", "p…", "personalised", sk="Vocabulary"),
       F("We're having our kitchen ___ next week. (paint)", "painted", "", "past participle", sk=HD), F("He had his watch ___. (repair)", "repaired", "", "past participle", sk=HD),
       F("They ___ their photos printed every year.", "have|get", "", "present simple", sk=HD),
       F("Find the mistake. Type the whole sentence correctly: “I had cut my hair at the hairdresser's.”", "I had my hair cut at the hairdresser's", "", "have + object + participle", sk=HD, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She's having engraved her name on the cup.”", "She's having her name engraved on the cup|She is having her name engraved on the cup", "", "object before participle", sk=HD, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “We had the present deliver.”", "We had the present delivered", "", "past participle", sk=HD, d="H"),
       F("Type the word: send a file from your device to the internet.", "upload", "u…", "upload", sk="Vocabulary"),
       F("Type the word: cut words into metal, wood or glass.", "engrave", "e…", "engrave", sk="Vocabulary"),
       C("Complete the text.", "For my sister's birthday, I {0} (have / a photo / print) on a T-shirt. I also {1} (have / her name / engrave) on a bracelet. Tomorrow we're {2} (have / the cake / deliver). Next year I want to {3} (have / a story / personalise) for her.",
         ["had a photo printed", "had her name engraved", "having the cake delivered", "have a story personalised"], "have something done", "had a photo printed / had her name engraved / having the cake delivered / have a story personalised", sk=HD, d="H"),
       F("Practice: Have you ever ___ your photo taken by a professional?", "had", "", "present perfect", sk=HD),
       F("Write one sentence about something you had done recently.", "/\\b(had|have|has|having) (my|our|his|her|their|the|a) \\w+ \\w+(ed|en|n|t|de)\\b/i", "I had my … …ed", "Last month I had my bike repaired at the shop near school.", sk=HD, d="H",
         ans="Last month I had my bike repaired at the shop near school."),
       F("Write one sentence about a personalised present you could have made.", "/\\bhave (a|an|the|my|his|her) \\w+ (personalised|printed|engraved|made|painted|designed)\\b/i", "You could have a … printed …", "You could have a mug printed with your family photo.", sk=HD, d="H",
         ans="You could have a mug printed with your family photo."),
       W("Plan a special present for someone in your family (3–4 sentences). Use have something done at least twice.",
         [("uses have + object + participle", "\\b(have|had|having) (a|an|the|my|his|her|their) \\w+ \\w+(ed|en|n|t|de)\\b"),
          ("uses it twice", "(\\b(have|had|having) (a|an|the|my|his|her|their) \\w+ \\w+(ed|en|n|t|de)\\b[\\s\\S]*){2}")],
         "My grandmother's birthday is next month. I'm going to have an old family photo printed on a cushion. Then I'll have her name engraved on a small wooden box. Finally, we'll have the presents delivered to her house as a surprise.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I had my bike ___. (repair)", "repaired", "", "past participle", sk=HD),
       F("Review: You can have a story ___. (personalise)", "personalised|personalized", "", "past participle", sk=HD),
       MC("Review: which sentence is correct?", "I had my hair cut.", ["I had cut my hair at the hairdresser's.", "I had my hair cutted."], o="O4", skill=HD, reason="have + object + participle."),
       ]
BANK_54 = {"r": L54[:2] + P54[0:5], "p": L54[2:] + P54[5:16], "a": P54[16:19], "m": P54[19:]}

# ================================================================== 5.5 context (light)
P55 = [F("Bowls, plates and jars are ___.", "ceramics", "", "ceramics", sk=CX), F("The goods a ship carries are its ___.", "cargo", "", "cargo", sk=CX),
       F("Divers used ___, a system that uses sound waves.", "sonar", "", "sonar", sk=CX), F("Type the word: an object made by people long ago.", "artefact|an artefact|artifact", "a…", "artefact", sk="Vocabulary"),
       MC("In 'Ceramics – bowls, plates and jars – were found', what helps you understand 'ceramics'?", "the examples between the dashes", ["the word 'were'", "the full stop"], o="O5", skill=CX, reason="examples"),
       MC("'Ship' + 'wreck' means …", "the remains of a ship that sank", ["a new ship", "a ship's captain"], o="O5", skill=CX, reason="word parts"),
       F("Find the mistake. Type the whole sentence correctly: “The archeologists excavated the site.”", "The archaeologists excavated the site", "", "British spelling", sk=CX, d="H"),
       F("Write one sentence that explains a difficult word with a dash or a comma.", "/\\w+\\s*(–|-|,)\\s*(a|an|the|which|that|people|things)\\b[\\s\\S]{5,}/i", "… – a …", "The team used drones – small flying machines – to photograph the site.", sk=CX, d="H",
         ans="The team used drones – small flying machines – to photograph the site.")]
BANK_55 = {"r": P55[:7], "p": P55[7:]}

# ================================================================== 5.6 future continuous (Track 30)
T30 = L("Track 30 · In ten years' time", "Jen and her dad talk about a magazine article on life in ten years' time.", "cup:ge9/track30",
        [{"e": "🚁", "t": "Drones"}, {"e": "👕", "t": "Smart fabrics"}, {"e": "🌱", "t": "Plant-based food"}])
L56 = lis([MC("Listen to Track 30. Why does Jen's dad want to borrow her laptop?", "to make a video call to Gran", ["to watch a film", "to do some work"], o="O6", skill=FC, reason="I want to do a video call to Gran."),
           MC("Listen again. What is the magazine article called?", "What will you be doing in ten years' time?", ["The future of cars", "Life on Mars"], o="O6", skill=FC, reason="'What will you be doing in ten years' time?'"),
           MC("Listen again. How does Jen think people will be travelling?", "in personal flying machines", ["by train", "on bicycles"], o="O6", skill=FC, reason="We'll be travelling around in personal flying machines."),
           MC("Listen again. What can smart fabrics do?", "change according to the environment", ["last for ever", "clean themselves"], o="O6", skill=LI, reason="Smart fabrics can change according to the environment."),
           MC("Listen again. What does Jen say about voice recognition?", "it will be old-fashioned", ["everyone will be using it", "it will be free"], o="O6", skill=LI, reason="Voice recognition will be so old-fashioned.")], T30)
P56 = [F("Example: In ten years, we'll be travelling in self-driving cars.\nNow you: This time next year, I ___ be studying in Hanoi.", "will|'ll", "", "will be + -ing", sk=FC),
       F("We won't ___ wearing cotton.", "be", "", "won't be + -ing", sk=FC), F("___ you be using the laptop tonight?", "Will", "", "question", sk=FC),
       F("People will be ___ from home. (work)", "working", "", "-ing", sk=FC), F("At 8 tomorrow, I'll be ___ an exam. (take)", "taking", "", "-e → -ing", sk=FC),
       F("Doctors will be ___ patients remotely. (treat)", "treating", "", "-ing", sk=FC),
       F("Type the word: a small flying machine without a pilot.", "drone|a drone", "d…", "drone", sk="Vocabulary"),
       F("We'll be ___ plant-based food. (eat)", "eating", "", "-ing", sk=FC), F("In 2040, robots will be ___ our houses. (clean)", "cleaning", "", "-ing", sk=FC),
       F("Don't call at 7 – we'll be ___ dinner. (have)", "having", "", "-e → -ing", sk=FC),
       F("Find the mistake. Type the whole sentence correctly: “In ten years, I will working as a doctor.”", "In ten years, I will be working as a doctor|In ten years, I'll be working as a doctor", "", "will be + -ing", sk=FC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Will you using the car tomorrow?”", "Will you be using the car tomorrow", "", "Will you be + -ing", sk=FC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “People won't be drive cars.”", "People won't be driving cars|People will not be driving cars", "", "-ing", sk=FC, d="H"),
       F("Type the word: say what will happen in the future.", "predict", "p…", "predict", sk="Vocabulary"),
       F("Type the words: technology that understands speech. (two words)", "voice recognition", "v… r…", "voice recognition", sk="Vocabulary"),
       C("Complete the text.", "In ten years' time, I think I {0} (live) in a big city. I {1} (work) as a games designer, but I {2} (not go) to an office. My friends and I {3} (travel) in self-driving cars.",
         ["will be living|'ll be living", "will be working|'ll be working", "won't be going|will not be going", "will be travelling|'ll be travelling"], "future continuous", "will be living / will be working / won't be going / will be travelling", sk=FC, d="H"),
       F("Practice: What ___ you be doing at this time tomorrow?", "will", "", "question", sk=FC),
       F("Write one sentence about what you will be doing at a time next week.", "/\\b(will|'ll|won't) be \\w+ing\\b/i", "This time next week, I'll be …", "This time next week, I'll be swimming at the beach in Nha Trang.", sk=FC, d="H",
         ans="This time next week, I'll be swimming at the beach in Nha Trang."),
       F("Write one question with Will you be …ing …?", "/^will you be \\w+ing\\b[\\s\\S]*\\?$/i", "Will you be …ing …?", "Will you be using your bike on Saturday?", sk=FC, d="H",
         ans="Will you be using your bike on Saturday?"),
       W("What will you be doing in ten years' time? Write 3–4 sentences. Use the future continuous at least three times, including one negative.",
         [("uses will be + -ing", "\\b(will|'ll) be \\w+ing\\b"), ("uses a negative", "\\b(won't|will not) be \\w+ing\\b")],
         "In ten years' time, I'll be working as a nurse in Da Nang. I'll be living near the sea with my best friend. I won't be driving a car, because I'll be travelling by electric bike. At weekends I'll be learning to cook.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: We'll be ___ from home. (work)", "working", "", "-ing", sk=FC),
       F("Review: ___ you be using the laptop?", "Will", "", "question", sk=FC),
       MC("Review: which sentence is correct?", "This time tomorrow, I'll be flying to Hanoi.", ["This time tomorrow, I'll flying to Hanoi.", "This time tomorrow, I'll be fly to Hanoi."], o="O6", skill=FC, reason="will be + -ing."),
       ]
BANK_56 = {"r": L56[:2] + P56[0:5], "p": L56[2:] + P56[5:16], "a": P56[16:19], "m": P56[19:]}

# ================================================================== 5.7 report (light)
P57 = [F("The ___ of this report is to describe how we use technology.", "purpose|aim", "", "purpose", sk=RP), F("The ___ of students – more than half – use tablets.", "majority", "", "majority", sk=RP),
       F("We ___ that the school buys new laptops.", "recommend|suggest", "", "recommend", sk=RP), F("Type the word: asking many people the same questions.", "survey|a survey", "s…", "survey", sk="Vocabulary"),
       MC("Which is the best heading for a section about problems?", "Problems", ["My day", "Hello!"], o="O7", skill=RP, reason="clear heading"),
       MC("Which sentence suits a formal report?", "A third of the computers are out of date.", ["The computers are sooo old lol.", "Computers! Old! Bad!"], o="O7", skill=RP, reason="formal style"),
       F("Find the mistake. Type the whole sentence correctly: “We recommend that the school buy more computer.”", "We recommend that the school buys more computers|We recommend that the school buy more computers", "", "plural computers", sk=RP, d="H"),
       F("Write one recommendation for your school library. Start with We recommend that or It would be a good idea to.", "/^(we recommend that|it would be a good idea to)\\b[\\s\\S]{8,}/i", "We recommend that …", "We recommend that the library opens until six o'clock.", sk=RP, d="H",
         ans="We recommend that the library opens until six o'clock.")]
BANK_57 = {"r": P57[:7], "p": P57[7:]}

# ================================================================== 5.9 non-fiction (Track 31, light)
T31 = L("Track 31 · Non-fiction: a history of science", "You will hear the beginning of a book about the history of science.", "cup:ge9/track31",
        [{"e": "🔬", "t": "Science"}, {"e": "🌾", "t": "Farming"}, {"e": "❓", "t": "Curiosity"}])
L59 = lis([MC("Listen to Track 31. What was more important in the beginning, according to the writer?", "technology", ["science", "art"], o="O9", skill=LI, reason="technology … was more important than science"),
           MC("Listen again. Technology is about 'doing'. What is science about?", "knowing", ["making", "playing"], o="O9", skill=WD, reason="science, which is about knowing"),
           MC("Listen again. What lies at the heart of science?", "curiosity", ["money", "fear"], o="O9", skill=LI, reason="that curiosity lies at the heart of science")], T31)
P59 = [F("Plants you can eat safely are ___.", "edible", "", "edible", sk=WD), F("The study of stars and planets is ___.", "astronomy", "", "astronomy", sk=WD),
       F("A group of stars that makes a pattern is a ___.", "constellation", "", "constellation", sk=WD), F("Type the word: wanting to know or learn about something.", "curious", "c…", "curious", sk="Vocabulary"),
       W("Write a short non-fiction paragraph (6–8 sentences) explaining how people in the past found out about one thing (for example, time, weather, medicine or the stars). Explain at least two difficult words in brackets or after a dash.",
         [("explains a word", "(\\(|–|—| - )[\\s\\S]{3,}"), ("talks about the past", "\\b(long ago|in the past|ancient|early|thousands of years|before)\\b")],
         "Long ago, people had no clocks, but they still needed to know the time. They watched the shadow of a stick in the ground – a simple sundial – and saw how it moved across the day. In ancient Egypt, people used water clocks (bowls with a small hole in the bottom). As the water ran out, they could measure the hours. At night, they used the stars. Over thousands of years, these simple ideas led to the clocks and watches we use today.",
         words=50, sent=(6, 10), sk="Writing", d="VH")]
BANK_59 = {"r": L59 + P59[:4], "p": P59[4:]}

BANK = {"5.1": BANK_51, "5.2": BANK_52, "5.3": BANK_53, "5.4": BANK_54, "5.5": BANK_55, "5.6": BANK_56, "5.7": BANK_57, "5.9": BANK_59}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 9, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "5.1": R("Family magazine", "Read about how three generations use social media and notice which clauses.", "Lesson 5.1 (LB pp. 100–101)", "Do grandparents use social media?",
             [["generation", "people of about the same age in a family"], ["drive someone mad", "make someone very annoyed"], ["follower", "a person who watches your posts"], ["embarrassing", "making you feel silly"]],
             "As you read, find how each person uses social media.",
             MC("What is the article about?", "how three family members use social media", ["a new phone", "a cooking competition"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("What does Linh post almost every day?", "a selfie", ["a vlog", "a meme"], o="O1", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about the grandmother?", 4, 5, "Paragraph 4.", o="O1"),
              ev(MC("What does Hung use?", "email and one messaging app", ["three platforms", "a vlog"], o="O1", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("Why is it embarrassing for Hung?", "his mother knows more about hashtags than he does", ["he posted a bad photo", "he lost his phone"], o="O1", skill=RW, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “I post a selfie almost every day, ___ drives my mum mad!” Type one word.", "which", "", "which", sk=RW),
              F("Paragraph 4: “I started a cooking vlog last year, which ___ everyone”. Type one word.", "surprised", "", "which + verb", sk=RW)],
             W2("Read to write: write two sentences about how someone in your family uses technology. Use , which …", [("uses , which", ",\\s*which\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "My grandfather reads the news on a tablet, which helps his eyes. He also video-calls my aunt every Sunday.")),
    "5.2": R("Technology website", "Read about a smart home and notice ways of talking about the future.", "Lesson 5.2 (LB pp. 102–103)", "What will homes be like in 2045?",
             [["curtain", "a piece of cloth that covers a window"], ["heart rate", "how fast your heart beats"], ["vacuum", "a machine that cleans floors"], ["data", "information stored by computers"]],
             "As you read, find three things the house does without Mai.",
             MC("What is the article about?", "a day in a smart home in the future", ["a robot school", "a trip to space"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("What time does the story begin?", "6.30 on Monday morning", ["midnight", "lunchtime"], o="O2", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about energy?", 4, 5, "Paragraph 4.", o="O2"),
              ev(MC("Why will the fridge order milk?", "the bottle is nearly empty", ["Mai asks it to", "it is Monday"], o="O2", skill=FU, reason="Paragraph 3."), 3),
              ev(MC("What does the engineer ask?", "Who will control the data?", ["How much does it cost?", "When will robots cook?"], o="O2", skill=FU, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “I'm ___ to play some relaxing music”. Type one word.", "going", "", "going to", sk=FU),
              F("Paragraph 3: “the floors will be ___ by a robotic vacuum”. Type one word.", "cleaned", "", "future passive", sk=FU)],
             W2("Read to write: write two predictions about your home in the future.", [("uses will", "\\bwill\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "In the future, my home will turn off the lights by itself. Our plants will be watered by a small robot.")),
    "5.3": R("Class discussion notes", "Read a class discussion about digital media and notice phrases for discussion.", "Lesson 5.3 (LB pp. 104–105)", "Are screens good or bad for teenagers?",
             [["chair", "the person who leads a meeting"], ["replace", "take the place of"], ["discover", "find for the first time"], ["limit", "the most that is allowed"]],
             "As you read, find each speaker's opinion.",
             MC("What is the discussion about?", "whether digital media is good or bad for teenagers", ["which phone to buy", "a school trip"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("What does Nam say about screen time?", "too much is a problem", ["it is always good", "it is too short"], o="O3", skill=DP, reason="Paragraph 2."), 2),
              EVQ("Which paragraph sums up the discussion?", 5, 5, "Paragraph 5.", o="O3"),
              ev(MC("What does Hoa say about messaging?", "it doesn't replace real life", ["it is dangerous", "it is boring"], o="O3", skill=DP, reason="Paragraph 3."), 3),
              ev(MC("What does Khoa's cousin want to be?", "an architect", ["a teacher", "a doctor"], o="O3", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 3: “That's a good ___, but there's evidence”. Type one word.", "point", "", "That's a good point", sk=DP),
              F("Paragraph 4: “___ on what Hoa said”. Type one word.", "Building", "", "Building on", sk=DP)],
             W2("Read to write: add your opinion to the discussion in two sentences.", [("uses a discussion phrase", "\\b(in my view|in my opinion|that's a good point|building on|i agree|i disagree|to be honest)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "In my view, phones are useful for homework. However, we should switch them off at dinner time.")),
    "5.4": R("Online shop page", "Read an online shop page and notice have something done.", "Lesson 5.4 (LB pp. 106–107)", "What makes a present special?",
             [["mug", "a large cup"], ["bracelet", "jewellery you wear round your wrist"], ["express", "very fast"], ["charge", "the money you pay for a service"]],
             "As you read, find four things you can have personalised.",
             MC("What is the page about?", "personalised presents", ["a toy factory", "a bookshop"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("What do you do first for a photo gift?", "upload the photo", ["phone the shop", "pay extra"], o="O4", skill=HD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about delivery?", 5, 5, "Paragraph 5.", o="O4"),
              ev(MC("Who becomes the hero of the storybook?", "the child", ["a superhero", "the parents"], o="O4", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What can have names engraved on them?", "wooden boxes, pens and bracelets", ["T-shirts", "jigsaws"], o="O4", skill=HD, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “Have your favourite photo ___ on a mug”. Type one word.", "printed", "", "past participle", sk=HD),
              F("Paragraph 5: “Have it ___ by express”. Type one word.", "delivered", "", "past participle", sk=HD)],
             W2("Read to write: write two sentences about a personalised present you would like.", [("uses have + object + participle", "\\bhave (a|an|the|my) \\w+ \\w+(ed|en|n|t)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I would love to have a storybook personalised. I would have my dog drawn in it too!")),
    "5.5": R("Science news", "Read about an ancient shipwreck and work out new words from context.", "Lesson 5.5 (LB pp. 108–109)", "What can an old ship tell us?",
             [["net", "material with holes used for catching fish"], ["surface", "the top of water"], ["map", "draw a plan of a place"], ["trading", "buying and selling"]],
             "As you read, underline each new word and the clue that explains it.",
             MC("What is the article about?", "how technology helped study an old shipwreck", ["a fishing competition", "a new ship"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("Who found the first bowls?", "a fisherman", ["a scientist", "a tourist"], o="O5", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about modern technology?", 4, 5, "Paragraph 4.", o="O5"),
              ev(MC("What did sonar help the divers do?", "map the shape of the ship", ["breathe underwater", "lift the ship"], o="O5", skill=CX, reason="Paragraph 2."), 2),
              ev(MC("What were the ceramics?", "bowls, plates and jars", ["coins", "swords"], o="O5", skill=CX, reason="Paragraph 3."), 3)],
             [F("Paragraph 2: “Divers used ___ – a system that sends sound waves”. Type one word.", "sonar", "", "sonar", sk=CX),
              F("Paragraph 3: “Most of the cargo was ___ – bowls, plates and jars”. Type one word.", "ceramics", "", "ceramics", sk=CX)],
             W2("Read to write: explain one word from the article in your own sentence, using a dash.", [("uses a dash or brackets", "(–|-|\\()"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "An artefact – an object made by people long ago – can teach us about history. The ship was full of them.")),
    "5.6": R("Student survey", "Read students' predictions and notice the future continuous.", "Lesson 5.6 (LB pp. 110–111)", "What will you be doing in ten years?",
             [["team", "a group of people who work together"], ["parcel", "a package sent by post"], ["planet", "here, the Earth"], ["still", "continuing as before"]],
             "As you read, decide who is the most optimistic about technology.",
             MC("What is the survey about?", "what students will be doing in ten years", ["their favourite subjects", "their holidays"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("What job will Bao have?", "engineer", ["designer", "teacher"], o="O6", skill=FC, reason="Paragraph 2."), 2),
              EVQ("Which paragraph says people won't change much?", 5, 5, "Paragraph 5.", o="O6"),
              ev(MC("What will Vy's jacket do?", "keep you cool in summer and warm in winter", ["fly", "change size"], o="O6", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("Why will Tuan eat plant-based food?", "it's better for the planet", ["it's cheaper", "his doctor says so"], o="O6", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “I'll be ___ as an engineer”. Type one word.", "working", "", "will be + -ing", sk=FC),
              F("Paragraph 4: “parcels will be ___ by drone”. Type one word.", "arriving", "", "will be + -ing", sk=FC)],
             W2("Read to write: write two sentences about what you will be doing in ten years.", [("uses will be + -ing", "\\b(will|'ll|won't) be \\w+ing\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "In ten years, I'll be studying medicine in Ho Chi Minh City. I won't be living with my parents.")),
    "5.7": R("Report (model)", "Read a model report and notice how it is organised.", "Lesson 5.7 (LB pp. 112–113)", "How do you write a clear report?",
             [["equipment", "the tools and machines you need"], ["borrow", "take something and give it back later"], ["hand in", "give work to a teacher"], ["improvement", "a change that makes something better"]],
             "As you read, find the heading of each section.",
             MC("What is the report about?", "technology at Riverside School", ["a school trip", "a sports day"], o="O7", skill=RP, reason="The whole text."),
             [ev(MC("Who took part in the survey?", "200 students and 15 teachers", ["only teachers", "parents"], o="O7", skill=RP, reason="Paragraph 1."), 1),
              EVQ("Which section gives recommendations?", 5, 5, "Paragraph 5.", o="O7"),
              ev(MC("How many laptops can students borrow?", "60", ["15", "200"], o="O7", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("What makes it hard for some students to concentrate?", "classmates playing games", ["noise from the street", "old desks"], o="O7", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 3: “The ___ of students (78%) use the school's online platform”. Type one word.", "majority", "", "majority", sk=RP),
              F("Paragraph 5: “We ___ that the school replaces the old laptops”. Type one word.", "recommend", "", "recommend", sk=RP)],
             W2("Read to write: write the introduction to a report about sports facilities at your school.", [("gives the purpose", "\\b(purpose|aim)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "The purpose of this report is to describe the sports facilities at our school. We asked 100 students for their opinions.")),
    "5.9": R("Non-fiction extract", "Read an extract about the beginning of science and work out difficult words.", "Lesson 5.9 (LB pp. 116–119)", "How did science begin?",
             [["berry", "a small round fruit"], ["scratch", "make a thin mark with something sharp"], ["full moon", "when the moon looks like a complete circle"], ["develop", "make or grow over time"]],
             "As you read, find how the writer explains each difficult word.",
             MC("What is the extract about?", "how science began", ["modern laboratories", "how to grow berries"], o="O9", skill=RD, reason="The whole text."),
             [ev(MC("What does 'edible' mean?", "safe to eat", ["poisonous", "very sweet"], o="O9", skill=WD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about calendars?", 4, 5, "Paragraph 4.", o="O9"),
              ev(MC("Where did people scratch tally marks?", "on bones and cave walls", ["on paper", "on trees"], o="O9", skill=WD, reason="Paragraph 2."), 2),
              ev(MC("What began when people noticed constellations appearing each year?", "astronomy", ["medicine", "writing"], o="O9", skill=WD, reason="Paragraph 3.") , 3)],
             [F("Paragraph 2: “people scratched tally marks (___ lines)”. Type one word.", "simple", "", "explanation in brackets", sk=WD),
              F("Paragraph 5: “It began with ___ people who looked carefully at the world”. Type one word.", "curious", "", "curious", sk=WD)],
             W2("Read to write: explain the word 'astronomy' in your own words in two sentences.", [("explains the word", "\\b(stars|planets|sky|study)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Astronomy is the study of the stars and planets. Early farmers used it to know when to plant their crops.")),
}

STOPS = {
    "5.1": [K("O1", "In the article, how many followers does Grandma Lien have?", "three thousand", "three hundred", "thirty", "three thousand."),
            K("O1", "Which word means “a video blog”?", "vlog", "meme", "post", "vlog."),
            K("O1", "In 'He types his emails, which is slow', which refers to …", "the whole idea", "the emails only", "him", "whole idea."),
            K("O1", "Gran vlogs, ___ surprises her friends.", "which", "what", "who", "which."),
            K("O1", "We use the same app, which ___ it easy.", "makes", "make", "making", "singular verb."),
            K("O1", "I use my phone to keep in ___ with friends.", "touch", "contact", "hand", "keep in touch."),
            K("O1", "Which sentence is correct?", "He lost his phone, which was a problem.", "He lost his phone, what was a problem.", "He lost his phone which were a problem.", "comma + which.")],
    "5.2": [K("O2", "In the article, what will the fridge do?", "order milk", "cook dinner", "clean the floor", "order milk."),
            K("O2", "Which word means “a machine used at home, such as a fridge”?", "appliance", "sensor", "data", "appliance."),
            K("O2", "We use going to for …", "plans and evidence", "timetables", "the past", "plans."),
            K("O2", "Look at those clouds! It's ___ to rain.", "going", "will", "go", "going to."),
            K("O2", "The film ___ at 8. (timetable)", "starts", "will starting", "is start", "present simple."),
            K("O2", "The floors will be ___ by a robot.", "cleaned", "clean", "cleaning", "future passive."),
            K("O2", "Which sentence is an arrangement?", "We're meeting the engineer on Monday.", "We meet the engineer usually.", "We met the engineer.", "present continuous.")],
    "5.3": [K("O3", "In the notes, who is the chair?", "Thu", "Nam", "Hoa", "Thu."),
            K("O3", "Which word means “understanding how other people feel”?", "empathy", "evidence", "screen time", "empathy."),
            K("O3", "To ask someone's opinion, say …", "What do you think?", "Let's sum up.", "In my view …", "asking."),
            K("O3", "That's a good ___, but …", "point", "idea of", "view", "point."),
            K("O3", "___ on what Hoa said, …", "Building", "Built", "Build", "Building on."),
            K("O3", "Let's sum ___.", "up", "on", "out", "sum up."),
            K("O3", "Which is a polite way to disagree?", "I see your point, but …", "You're wrong.", "Rubbish!", "polite.")],
    "5.4": [K("O4", "On the shop page, how long does engraving take?", "two days", "two hours", "two weeks", "two days."),
            K("O4", "Which word means “made specially for one person”?", "personalised", "delivered", "uploaded", "personalised."),
            K("O4", "have something done means …", "someone else does it for you", "you do it yourself", "it happened in the past", "someone else."),
            K("O4", "I had my bike ___.", "repaired", "repair", "repairing", "participle."),
            K("O4", "You can have a photo ___ into a jigsaw.", "made", "make", "making", "participle."),
            K("O4", "She's having her name ___.", "engraved", "engrave", "engraving", "participle."),
            K("O4", "Which sentence is correct?", "I had my hair cut.", "I had cut my hair at the hairdresser's.", "I had my hair cutted.", "have + object + participle.")],
    "5.5": [K("O5", "In the article, who found the first bowls?", "a fisherman", "a diver", "a scientist", "a fisherman."),
            K("O5", "Which word means “the goods carried by a ship”?", "cargo", "sonar", "wreck", "cargo."),
            K("O5", "To guess a new word, look at …", "examples and explanations nearby", "only the first letter", "the page number", "context."),
            K("O5", "Bowls, plates and jars are ___.", "ceramics", "artefact", "cargo ship", "ceramics."),
            K("O5", "A system that uses sound waves under water is ___.", "sonar", "radar", "drone", "sonar."),
            K("O5", "An object made long ago is an ___.", "artefact", "archaeologist", "excavate", "artefact."),
            K("O5", "What does the discovery show?", "ancient Vietnam traded with other places", "ships were slow", "fish like bowls", "trade.")],
    "5.6": [K("O6", "In the survey, how will parcels arrive, according to Tuan?", "by drone", "by train", "by bicycle", "by drone."),
            K("O6", "Which word means “made from plants, not animals”?", "plant-based", "smart", "virtual", "plant-based."),
            K("O6", "The future continuous is …", "will be + -ing", "will + past participle", "be going to + verb", "form."),
            K("O6", "We'll be ___ from home. (work)", "working", "work", "worked", "-ing."),
            K("O6", "We won't ___ wearing cotton.", "be", "being", "been", "won't be."),
            K("O6", "___ you be using the laptop tonight?", "Will", "Are", "Do", "question."),
            K("O6", "Which sentence is correct?", "This time tomorrow, I'll be flying.", "This time tomorrow, I'll flying.", "This time tomorrow, I'll be fly.", "will be + -ing.")],
    "5.7": [K("O7", "In the model report, what percentage use the online platform?", "78%", "6%", "15%", "78%."),
            K("O7", "Which word means “more than half”?", "majority", "minority", "survey", "majority."),
            K("O7", "A report ends with …", "recommendations", "a joke", "a story", "recommendations."),
            K("O7", "The ___ of this report is to …", "purpose", "propose", "porpose", "purpose."),
            K("O7", "We ___ that the school improves the Wi-Fi.", "recommend", "recomend", "recommending", "recommend."),
            K("O7", "A ___ of the laptops – one in three – are old.", "third", "three", "thirds", "a third."),
            K("O7", "Which sentence suits a report?", "The majority of students use laptops.", "Loads of kids use laptops lol.", "Laptops!!", "formal.")],
    "5.9": [K("O9", "In the extract, what did people scratch on bones?", "tally marks", "maps", "names", "tally marks."),
            K("O9", "Which word means “safe to eat”?", "edible", "curious", "ancient", "edible."),
            K("O9", "Writers often explain difficult words …", "in brackets or after a dash", "in another language", "at the end of the book only", "explanation."),
            K("O9", "The study of stars and planets is ___.", "astronomy", "astrology", "archaeology", "astronomy."),
            K("O9", "A group of stars that makes a shape is a ___.", "constellation", "calendar", "civilisation", "constellation."),
            K("O9", "Why did farmers watch the sky?", "to know when the rains would come", "to tell stories", "to find gold", "rains."),
            K("O9", "How did science begin, according to the writer?", "with curious people asking 'Why?'", "with computers", "with laboratories", "curiosity.")],
}

# ------------------------------------------------------------------ Unit Test
T27t = L("Track 27 · Three generations online", "A girl, her father and her grandmother talk about social media.", "cup:ge9/track27", [{"e": "👧", "t": "Ameena"}, {"e": "👵", "t": "Nabila"}])
T30t = L("Track 30 · In ten years' time", "Jen and her dad talk about the future.", "cup:ge9/track30", [{"e": "🚁", "t": "Drones"}, {"e": "👕", "t": "Fabrics"}])
T28t = L("Track 28 · Digital media: good or bad?", "Two interviews about digital media.", "cup:ge9/track28", [{"e": "🏛️", "t": "Politician"}, {"e": "📰", "t": "Journalist"}])
T29t = L("Track 29 · A present for a little brother", "Friends help Maya choose a present.", "cup:ge9/track29", [{"e": "🧩", "t": "Jigsaw"}, {"e": "📖", "t": "Book"}])
LA1 = [MC("What does Ameena do if she reads a really good post?", "clicks on 'like'", ["shares it with her teacher", "prints it"], reason="I click on 'like'"),
       MC("What does Nabila say her friends think about social media?", "that it's only for young people", ["that it's dangerous", "that it's expensive"], reason="they think that social media is just for teenagers and young people"),
       MC("What does Nabila think Yusuf should use instead of typing?", "voice recognition", ["a pen", "a tablet"], reason="You should use voice recognition"),
       C("Complete the summary. (2 marks)", "Ameena says nobody uses {0} any more. Nabila's computer is at least five years {1}, but it has voice recognition.", ["email", "old"], "", "email / old", sk=LI)]
LA2 = [MC("Who does Jen's dad want to call?", "Gran", ["his boss", "a friend"], reason="a video call to Gran"),
       MC("What do the personal flying machines look like?", "small helicopters with four propellers", ["planes with wings", "big balloons"], reason="like a small helicopter with four propellers"),
       MC("How can a smart sweatshirt help you?", "keep you cool on hot days and warm on cold days", ["change your size", "play music"], reason="keeps you cool when it's a hot day and warm when it's a cold day"),
       C("Complete the summary. (2 marks)", "One person in the article wants to be a clothes {0}. Another says we'll all be eating {1}-based food.", ["designer", "plant"], "", "designer / plant", sk=LI)]
LB1 = [MC("What job does Laura Wilson do?", "politician", ["journalist", "teacher"], reason="the politician Laura Wilson"),
       MC("What does Laura Wilson say about homework in the past?", "students sat quietly and concentrated", ["students used computers", "students never did homework"], reason="we just sat quietly and got on with it"),
       MC("What percentage of teenagers send fewer than 20 texts a day?", "more than 80 per cent", ["about 20 per cent", "half"], reason="More than 80 per cent of them send fewer than 20 texts a day"),
       C("Complete the summary. (2 marks)", "Laura Wilson worries that young people won't develop {0}. She also worries about students getting {1} to social media.", ["empathy", "addicted"], "", "empathy / addicted", sk=LI)]
LB2 = [MC("Why does Maya think a jigsaw is wrong at first?", "it's too babyish", ["it's too expensive", "he has one already"], reason="Too babyish."),
       MC("What do you send to the jigsaw company?", "a favourite photo", ["a drawing", "a letter"], reason="you send a favourite photo to a jigsaw company"),
       MC("What is on the final page of the personalised book?", "a photo", ["a map", "a song"], reason="There's a photo on the final page"),
       C("Complete the summary. (2 marks)", "Maya's mum says her brother already spends too much time looking at {0}. Maya thinks her brother would love to be the {1} in his own story.", ["screens", "hero"], "", "screens / hero", sk=LI)]
TXA = """The Library That Never Closes
Ten years ago, the public library in a small town near Hue had only a few hundred old books, and it was usually empty. Today, it is one of the busiest places in town.
The change began when volunteers set up a digital library. Members can now borrow e-books on their phones at any time of day, which means the library never really closes.
Inside the building, there are tablets for children, a 3D printer and free Wi-Fi. Older residents come every Saturday to have their questions about smartphones answered by teenage volunteers.
'At first I didn't know how to send a photo,' says one grandmother. 'Now I'm sending videos to my grandson in Japan, which makes him very happy!'"""
TXB = """Robot Farmers
In the Mekong Delta, some rice farmers are getting help from an unusual source: flying robots.
Drones now spray fields with fertiliser in a fraction of the time that it takes a person. Sensors in the soil measure water levels and send the information to the farmer's phone.
'I used to walk around my fields every morning,' says one farmer. 'Now I check them on my phone while I'm having breakfast.'
Not everyone is convinced. Some older farmers worry about the cost of the machines, and others say that young people will be losing important skills. But most agree that, in ten years' time, technology will be doing much of the hard work."""
RA = [MC("What was the library like ten years ago?", "small and usually empty", ["big and busy", "closed"], reason="only a few hundred old books, and it was usually empty"),
      MC("Who set up the digital library?", "volunteers", ["the government", "a bookshop"], reason="volunteers set up a digital library"),
      MC("When can members borrow e-books?", "at any time of day", ["only on Saturdays", "only in the morning"], reason="at any time of day"),
      MC("What happens every Saturday?", "teenagers answer older people's questions about smartphones", ["the library closes", "children read stories"], reason="have their questions about smartphones answered by teenage volunteers"),
      MC("What can the grandmother do now?", "send videos to her grandson", ["fix phones", "write e-books"], reason="I'm sending videos to my grandson in Japan"),
      F("In paragraph 3, which word means 'people who live in a place'? Type it.", "residents", "", "residents", sk=RD),
      C("Evidence (2 marks): is the library busy now? Type yes or no, then copy the words that show it.", EV, ["yes", "/one of the busiest places in town/i || one of the busiest places in town"], "", "yes – “one of the busiest places in town”.", sk=RD),
      C("Evidence (2 marks): could the grandmother send a photo at first? Type yes or no, then copy the words that show it.", EV, ["no", "/i didn't know how to send a photo/i || I didn't know how to send a photo"], "", "no – “I didn't know how to send a photo”.", sk=RD)]
RB = [MC("Where are the farmers?", "in the Mekong Delta", ["in the mountains", "in Hanoi"], reason="In the Mekong Delta"),
      MC("What do the drones do?", "spray fields with fertiliser", ["plant rice", "carry farmers"], reason="spray fields with fertiliser"),
      MC("What do the soil sensors measure?", "water levels", ["temperature", "the number of plants"], reason="measure water levels"),
      MC("How does the farmer check his fields now?", "on his phone at breakfast", ["by walking every morning", "from a plane"], reason="I check them on my phone while I'm having breakfast"),
      MC("What do some older farmers worry about?", "the cost of the machines", ["the weather", "the noise"], reason="worry about the cost of the machines"),
      F("In paragraph 2, which phrase means 'a very small part'? Type it (3 words).", "a fraction of", "", "a fraction of", sk=RD),
      C("Evidence (2 marks): is everyone happy about the robots? Type yes or no, then copy the words that show it.", EV, ["no", "/not everyone is convinced/i || Not everyone is convinced"], "", "no – “Not everyone is convinced”.", sk=RD),
      C("Evidence (2 marks): do most people think technology will do more work in future? Type yes or no, then copy the words that show it.", EV, ["yes", "/technology will be doing much of the hard work/i || technology will be doing much of the hard work"], "", "yes – “technology will be doing much of the hard work”.", sk=RD)]
GA = [F("Use of English: Gran vlogs every day, ___ surprises her friends.", "which", "", "which", sk=RW), F("Use of English: The floors will be ___ by a robot. (clean)", "cleaned", "", "cleaned", sk=FU),
      F("Use of English: That's a good ___, but I disagree.", "point", "", "point", sk=DP), F("Use of English: I had my bike ___. (repair)", "repaired", "", "repaired", sk=HD),
      F("Use of English: Most of the ___ was ceramics. (goods on a ship)", "cargo", "", "cargo", sk=CX), F("Use of English: We'll be ___ from home. (work)", "working", "", "working", sk=FC),
      F("Use of English: We ___ that the school improves the Wi-Fi.", "recommend|suggest", "", "recommend", sk=RP), F("Use of English: The study of stars is ___.", "astronomy", "", "astronomy", sk=WD),
      F("Use of English: Let's sum ___.", "up", "", "up", sk=DP),
      MC("Use of English: Choose the correct sentence.", "You can have a photo made into a jigsaw.", ["You can have made a photo into a jigsaw.", "You can have a photo make into a jigsaw."], reason="have + object + participle")]
GB = [F("Use of English: He types his emails, ___ is very slow.", "which", "", "which", sk=RW), F("Use of English: Look at those clouds! It's ___ to rain.", "going", "", "going", sk=FU),
      F("Use of English: In my ___, screens are useful.", "view|opinion", "", "view", sk=DP), F("Use of English: She's having her name ___. (engrave)", "engraved", "", "engraved", sk=HD),
      F("Use of English: Divers used ___ to map the ship.", "sonar", "", "sonar", sk=CX), F("Use of English: ___ you be using the laptop?", "Will", "", "Will", sk=FC),
      F("Use of English: The ___ of students use the platform. (more than half)", "majority", "", "majority", sk=RP), F("Use of English: Plants you can eat are ___.", "edible", "", "edible", sk=WD),
      F("Use of English: This time tomorrow I'll be ___. (fly)", "flying", "", "flying", sk=FC),
      MC("Use of English: Choose the correct sentence.", "My uncle started a vlog, which surprised us.", ["My uncle started a vlog, what surprised us.", "My uncle started a vlog, that surprised us."], reason="comma + which")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about what you will be doing at 8 o'clock tomorrow evening. Use the future continuous.",
            [("uses will be + -ing", "\\b(will|'ll|won't) be \\w+ing\\b"), ("adds detail", "\\b\\w+\\b[\\s\\S]{15,}")],
            "At 8 o'clock tomorrow evening, I'll be doing my maths homework.", words=6, sent=(1, 1), o="O6", hint="At 8 o'clock tomorrow, I'll be …ing …")
    q28 = W("Q28 (2 marks). Write TWO sentences about a present: one with have something done and one with , which …",
            [("have + object + participle", "\\b(have|had|having) (a|an|the|my|his|her) \\w+ \\w+(ed|en|n|t|de)\\b"), ("comma + which", ",\\s*which\\b")],
            "I had a photo of our family printed on a mug. My mum uses it every morning, which makes me happy.", words=14, sent=(2, 2), o="O4", hint="I had a … printed … · …, which …")
    q29 = W("Q29 (6 marks). Write a short report (100–120 words) about how students in your class use technology for learning. Include a title, the purpose, two sections with headings, facts or numbers, and recommendations.",
            [("Content: the purpose", "\\b(purpose|aim)\\b"), ("Content: facts or numbers", "\\b(majority|minority|half|third|per cent|%|most|\\d+)\\b"),
             ("Organisation: headings or sections", "\\b(introduction|equipment|problems|recommendations|how students|findings)\\b"), ("Organisation: a clear ending", "\\b(recommend|in conclusion|to sum up|would be a good idea)\\b"),
             ("Language: formal style", "\\b(students|this report|we found|according to)\\b"), ("Language: recommendation phrase", "\\b(we recommend|it would be a good idea|should)\\b")],
            "Technology for Learning in Class 9A. Introduction: The purpose of this report is to describe how students in our class use technology for learning. We asked all 35 students. Findings: The majority of students (30) use their phones to look up new words. About half watch online videos to revise for tests. Only a small minority use the school computers, because they are old. Problems: Many students said that they are distracted by messages while they study. Recommendations: We recommend that the school updates the computers in the library. It would also be a good idea to teach students how to switch off notifications when they are studying.",
            words=90, sent=(6, 16), o="O7", hint="The purpose of this report … · The majority … · We recommend that …")
    return [q27, q28, q29]


TESTS = {5: (paper((T27t, LA1), (T30t, LA2), TXA, RA, GA, writing_set()), paper((T28t, LB1), (T29t, LB2), TXB, RB, GB, writing_set()))}
