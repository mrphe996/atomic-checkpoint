# -*- coding: utf-8 -*-
"""Camday ESL Stage 9 · Unit 7 Competition: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE9 recordings (Tracks 38–45); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

PP, PE, CS, PA = "Past perfect simple and past perfect continuous", "Words for physical education", "Comparatives and superlatives", "Past perfect simple, active and passive"
PH, CN, FA, BI = "Words for photography", "Connectives", "Writing a 'for and against' essay", "Time phrases and character words in a biography"

# ================================================================== 7.1 past perfect simple / continuous (Track 38)
T38 = L("Track 38 · Team sports or individual sports?", "Three students, Emir, Maya and Linh, talk about the sports they enjoy.", "cup:ge9/track38",
        [{"e": "🥋", "t": "Taekwondo"}, {"e": "🏊", "t": "Swimming"}, {"e": "🏉", "t": "Rugby"}])
L71 = lis([MC("Listen to Track 38. Which sport does Emir do?", "taekwondo", ["football", "swimming"], o="O1", skill=LI, reason="I joined a taekwondo club when I was 12"),
           MC("Listen again. Why did Emir take up taekwondo again?", "he had moved to a new school and was having a difficult time", ["he wanted to win medals", "his brother was a coach"], o="O1", skill=PP, reason="I'd just moved to a new school and I'd been having a difficult time"),
           MC("Listen again. What had Maya been doing when she saw the advert?", "thinking about having lessons", ["swimming in a race", "looking for a new school"], o="O1", skill=PP, reason="I'd been thinking about having lessons for some time"),
           MC("Listen again. What had most of Linh's friends never seen?", "a rugby ball", ["a swimming pool", "a coach"], o="O1", skill=PP, reason="Most of my friends had never seen a rugby ball"),
           MC("Listen again. What happened after the girls had been playing for an hour?", "the coach blew the whistle", ["it started to rain", "Linh scored"], o="O1", skill=LI, reason="We'd only been playing for an hour when the coach blew the whistle")], T38)
P71 = [F("Example: Before that day, she had never climbed a wall.\nNow you: Before he joined the club, he had never ___ a ball. (kick)", "kicked", "", "had + past participle", sk=PP),
       F("She ___ been feeling tired for months.", "had|'d", "", "had been + -ing", sk=PP), F("She had been ___ for ten minutes when her arms hurt. (climb)", "climbing", "", "had been + -ing", sk=PP),
       F("By June, she ___ made lots of new friends.", "had|'d", "", "past perfect simple", sk=PP), F("He gave up football because he ___ hurt his knee.", "had|'d", "", "the earlier action", sk=PP),
       F("I'd been ___ about lessons for weeks before I joined. (think)", "thinking", "", "had been + -ing", sk=PP),
       F("Type the word: how much you like and respect yourself.", "self-esteem", "s…-e…", "self-esteem", sk="Vocabulary"),
       F("They ___ been playing for an hour when it started to rain.", "had|'d", "", "had been + -ing", sk=PP), F("Before the lesson, she ___ never thought about technique.", "had|'d", "", "past perfect simple", sk=PP),
       F("We had been ___ all morning, so we were tired. (train)", "training", "", "had been + -ing", sk=PP),
       F("Find the mistake. Type the whole sentence correctly: “She had been climbed for ten minutes.”", "She had been climbing for ten minutes", "", "had been + -ing", sk=PP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Before that day, I have never seen a rugby ball.”", "Before that day, I had never seen a rugby ball", "", "past perfect", sk=PP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He had been gave up before he was ten.”", "He had given up before he was ten|He'd given up before he was ten", "", "had + past participle", sk=PP, d="H"),
       F("Type the words: start doing a new sport or hobby. (two words)", "take up", "t… u…", "take up", sk="Vocabulary"),
       F("Type the word: being able to wait calmly.", "patience", "p…", "patience", sk="Vocabulary"),
       C("Complete the text.", "When I joined the swimming club, I {0} (never / have) a lesson. I {1} (swim) in the river with my cousins for years, but I {2} (not think) about technique. After three months, my coach said I {3} (improve) a lot.",
         ["had never had|'d never had", "had been swimming|'d been swimming", "hadn't thought|had not thought", "had improved|'d improved"], "past perfect simple and continuous", "had never had / had been swimming / hadn't thought / had improved", sk=PP, d="H"),
       F("Practice: She was out of breath because she ___ been running.", "had|'d", "", "had been + -ing", sk=PP),
       F("Write one sentence with the past perfect simple and before or when.", "/\\b(had|'d|hadn't) (never |already |just )?\\w+(ed|en|wn|ne|ht|ung|um|ook|ade|ept|ost|ound|ad|aid|eft|ent|et|it|ut|un)\\b[\\s\\S]*\\b(before|when|by the time)\\b|\\b(before|when|by the time)\\b[\\s\\S]*\\b(had|'d|hadn't) (never |already |just )?\\w+/i",
         "When I arrived, …", "When I arrived at the station, the train had already left.", sk=PP, d="H", ans="When I arrived at the station, the train had already left."),
       F("Write one sentence with the past perfect continuous (had been + -ing).", "/\\b(had|'d) been \\w+ing\\b/i", "I had been … when …", "I had been waiting for an hour when the bus finally came.", sk=PP, d="H",
         ans="I had been waiting for an hour when the bus finally came."),
       W("Describe how you started a sport or hobby (3–4 sentences). Use the past perfect simple and the past perfect continuous at least once each.",
         [("uses the past perfect simple", "\\b(had|'d|hadn't) (never |already |just )?(\\w+ed|been|done|seen|made|taken|given|tried|played|heard|thought|had|gone|known)\\b"), ("uses the past perfect continuous", "\\b(had|'d) been \\w+ing\\b")],
         "Two years ago I took up badminton. I had never played a racket sport before. I had been feeling bored at weekends, so my dad took me to a club. Now I play every Saturday and I have made lots of new friends.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I ___ never seen a rugby ball before that day.", "had|'d", "", "past perfect simple", sk=PP),
       F("Review: We had been ___ for an hour when the coach blew the whistle. (play)", "playing", "", "had been + -ing", sk=PP),
       MC("Review: which sentence is correct?", "She had been swimming for years before she had a lesson.", ["She had been swam for years before she had a lesson.", "She has been swimming for years before she had a lesson."], o="O1", skill=PP, reason="had been + -ing."),
       ]
BANK_71 = {"r": L71[:2] + P71[0:5], "p": L71[2:] + P71[5:16], "a": P71[16:19], "m": P71[19:]}

# ================================================================== 7.2 physical education (light)
P72 = [F("A sport where players don't touch each other is a non-___ sport.", "contact", "", "non-contact", sk=PE), F("The team you play against is the ___ team.", "opposing", "", "opposing team", sk=PE),
       F("A person who takes part is a ___.", "participant", "", "participant", sk=PE), F("Type the word: working well together in a group.", "teamwork", "t…", "teamwork", sk="Vocabulary"),
       MC("Which sport is a contact sport?", "wrestling", ["shuttlecock kicking", "tennis"], o="O2", skill=PE, reason="wrestlers touch each other"),
       MC("Which sentence describes a non-competitive game?", "Nobody keeps score; the aim is to have fun.", ["The first team to 21 points wins.", "The winner gets a gold medal."], o="O2", skill=PE, reason="no winner"),
       F("Find the mistake. Type the whole sentence correctly: “The first team to score 21 point wins.”", "The first team to score 21 points wins", "", "plural", sk=PE, d="H"),
       F("Write one sentence that describes a sport you know. Say if it is a contact or non-contact sport.", "/\\b(non-contact|contact)\\b[\\s\\S]{5,}/i", "Badminton is a non-contact sport …", "Badminton is a non-contact sport for one or two players on each side.", sk=PE, d="H",
         ans="Badminton is a non-contact sport for one or two players on each side.")]
BANK_72 = {"r": P72[:7], "p": P72[7:]}

# ================================================================== 7.3 comparatives and superlatives (Track 39)
T39 = L("Track 39 · To compete or not to compete?", "A radio presenter interviews a PE teacher and a bank manager about competitive sport.", "cup:ge9/track39",
        [{"e": "🎙️", "t": "Interview"}, {"e": "🧘", "t": "Yoga"}, {"e": "🏃", "t": "Racing"}])
L73 = lis([MC("Listen to Track 39. What is Matthew's job?", "a PE and games teacher", ["a bank manager", "a radio presenter"], o="O3", skill=LI, reason="you're a PE and games teacher at a secondary school"),
           MC("Listen again. Which activities does Matthew's school encourage?", "yoga, gym, dance and taekwondo", ["football and rugby only", "chess and music"], o="O3", skill=LI, reason="we encourage students to do yoga, gym, dance, taekwondo"),
           MC("Listen again. What does Judy think is the most important thing to teach children?", "resilience", ["how to win every time", "how to relax"], o="O3", skill=CS, reason="the most important thing we can teach children in today's world is resilience"),
           MC("Listen again. What did over 85 per cent of the PE teachers at the conference say?", "non-competitive sports were just as important as competitive ones", ["competitive sports were better", "schools should stop sport"], o="O3", skill=CS, reason="non-competitive sports were just as important as competitive sports"),
           MC("Listen again. What did the report say about children in the UK?", "they are the least happy in Europe", ["they are the fittest in Europe", "they do no sport"], o="O3", skill=CS, reason="children in the UK – our children – are the least happy in Europe")], T39)
P73 = [F("Example: I'm the slowest runner in my class.\nNow you: She's the ___ swimmer in the school. (fast)", "fastest", "", "superlative", sk=CS),
       F("It was much ___ relaxed than before.", "more", "", "comparative", sk=CS), F("I trained ___ than anyone. (hard)", "harder", "", "comparative", sk=CS),
       F("Not everyone can run as fast ___ Tuan.", "as", "", "as … as", sk=CS), F("There was ___ pressure this year. (the opposite of more)", "less", "", "less", sk=CS),
       F("That was the ___ moment of my year. (disappointing)", "most disappointing", "", "superlative", sk=CS),
       F("Type the word: able to recover quickly after something bad.", "resilient", "r…", "resilient", sk="Vocabulary"),
       F("He can jump ___ than me. (high)", "higher", "", "comparative", sk=CS), F("This is the ___ race of the year. (bad)", "worst", "", "irregular superlative", sk=CS),
       F("She plays ___ than her sister. (well)", "better", "", "irregular comparative", sk=CS),
       F("Find the mistake. Type the whole sentence correctly: “She is more fast than me.”", "She is faster than me", "", "short adjective + -er", sk=CS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “It was the most good day of the year.”", "It was the best day of the year", "", "good → best", sk=CS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I can't run as fast than you.”", "I can't run as fast as you|I cannot run as fast as you", "", "as … as", sk=CS, d="H"),
       F("Type the words: make someone not want to do something. (two words)", "put off", "p… o…", "put off", sk="Vocabulary"),
       F("Type the word: making you feel happy and satisfied.", "rewarding", "r…", "rewarding", sk="Vocabulary"),
       C("Complete the text.", "Yoga is {0} (relaxing) than football. It's also {1} (good) for my concentration. But football is the {2} (exciting) sport I know, and I can run {3} (far) than anyone in my team.",
         ["more relaxing", "better", "most exciting", "further|farther"], "comparatives and superlatives", "more relaxing / better / most exciting / further", sk=CS, d="H"),
       F("Practice: This is the ___ stressful job I can think of. (the opposite of most)", "least", "", "least", sk=CS),
       F("Write one sentence that compares two sports with a comparative.", "/\\b(\\w+er|more \\w+|less \\w+|better|worse) than\\b/i", "… is more … than …", "Swimming is more relaxing than basketball.", sk=CS, d="H",
         ans="Swimming is more relaxing than basketball."),
       F("Write one sentence with as … as or not as … as.", "/\\bas \\w+ as\\b/i", "… is not as … as …", "Running is not as exciting as football.", sk=CS, d="H",
         ans="Running is not as exciting as football."),
       W("Should Sports Day have winners? Give your opinion (3–4 sentences). Use at least one comparative and one superlative.",
         [("uses a comparative", "\\b(\\w+er|more \\w+|less \\w+|better|worse) than\\b"), ("uses a superlative", "\\bthe (\\w+est|most \\w+|least \\w+|best|worst)\\b")],
         "I think Sports Day should have winners. Races are more exciting than fun activities. For the fastest runners, winning a medal is the best reward for their training. But there should also be games for students who are less sporty.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I'm the ___ runner in my class. (slow)", "slowest", "", "superlative", sk=CS),
       F("Review: Yoga is ___ relaxing than rugby.", "more", "", "comparative", sk=CS),
       MC("Review: which sentence is correct?", "She is better at long races than I am.", ["She is more good at long races than I am.", "She is gooder at long races than I am."], o="O3", skill=CS, reason="good → better."),
       ]
BANK_73 = {"r": L73[:2] + P73[0:5], "p": L73[2:] + P73[5:16], "a": P73[16:19], "m": P73[19:]}

# ================================================================== 7.4 past perfect active and passive (Track 41)
T41 = L("Track 41 · Two competitions", "Two news reports: a young baker on a TV show and a chess champion.", "cup:ge9/track41",
        [{"e": "🎂", "t": "Baking"}, {"e": "♟️", "t": "Chess"}, {"e": "🏆", "t": "Title"}])
L74 = lis([MC("Listen to Track 41. How old is Zak?", "13", ["9", "15"], o="O4", skill=LI, reason="13-year-old Zak Travess"),
           MC("Listen again. How many qualifying rounds are there?", "ten", ["three", "nineteen"], o="O4", skill=LI, reason="there are ten qualifying rounds"),
           MC("Listen again. What will Zak's showstopper be?", "a Rainforest Cake", ["a loaf of bread", "a chocolate pie"], o="O4", skill=LI, reason="His showstopper in the next round will be his Rainforest Cake"),
           MC("Listen again. How many times had Ju Wenjun won the title?", "three times", ["once", "six times"], o="O4", skill=PA, reason="for the third time"),
           MC("Listen again. Where had the first six games been played?", "in Shanghai", ["in Vladivostok", "in Moscow"], o="O4", skill=PA, reason="The first six games had been played in Shanghai")], T41)
P74 = [F("Example: Her kite had been chosen as the best.\nNow you: The winner ___ been given a gold cup.", "had", "", "had been + participle", sk=PA),
       F("More than 200 contestants ___ entered.", "had|'d", "", "past perfect active", sk=PA), F("It had been ___ from bamboo and silk. (make)", "made", "", "past participle", sk=PA),
       F("She said she had been ___ by her grandfather. (teach)", "taught", "", "passive in reported speech", sk=PA), F("Minh ___ won the title the year before.", "had", "", "past perfect active", sk=PA),
       F("The first round ___ been held in May.", "had", "", "past perfect passive", sk=PA),
       F("Type the word: a person who takes part in a contest.", "contestant", "c…", "contestant", sk="Vocabulary"),
       F("By the time we arrived, the prizes had been ___. (give)", "given", "", "past participle", sk=PA), F("Thousands of people ___ applied for the show.", "had|'d", "", "past perfect active", sk=PA),
       F("She told us that the cake ___ been baked that morning.", "had", "", "past perfect passive", sk=PA),
       F("Find the mistake. Type the whole sentence correctly: “Her kite had chosen as the best.”", "Her kite had been chosen as the best", "", "passive needs been", sk=PA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The games had been play in Shanghai.”", "The games had been played in Shanghai", "", "past participle", sk=PA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He said he has been helped by his coach.”", "He said he had been helped by his coach", "", "reported speech: had been", sk=PA, d="H"),
       F("Type the word: the winner of a competition.", "champion", "c…", "champion", sk="Vocabulary"),
       F("Type the words: the first stage of a competition. (two words)", "qualifying round|a qualifying round", "q… r…", "qualifying round", sk="Vocabulary"),
       C("Complete the report.", "Last year's champion {0} (win) the title three times. But this year, she {1} (beat) in the semi-final. Afterwards, she said that she {2} (not prepare) well, and that she {3} (give) bad advice.",
         ["had won|'d won", "was beaten|had been beaten", "hadn't prepared|had not prepared", "had been given|'d been given"], "past perfect active and passive", "had won / was beaten / hadn't prepared / had been given", sk=PA, d="H"),
       F("Practice: When I got home, dinner had already ___ cooked.", "been", "", "had been + participle", sk=PA),
       F("Write one sentence with the past perfect passive (had been + past participle).", "/\\bhad been \\w+(ed|en|wn|ne|ht|ung|ade|ept|ost|ound|ld|ld|ut|aid|eft|ent|ot)\\b/i", "… had been …", "When we arrived, the winner had already been announced.", sk=PA, d="H",
         ans="When we arrived, the winner had already been announced."),
       F("Report this: 'I have been chosen for the team.' Start with She said …", "/^she said (that )?she had been chosen for the team\\b/i", "She said she had been …", "She said she had been chosen for the team.", sk=PA, d="H",
         ans="She said she had been chosen for the team."),
       W("Write a short news report (3–4 sentences) about a competition at your school. Use the past perfect active and the past perfect passive at least once each.",
         [("uses the past perfect passive", "\\bhad been \\w+(ed|en|wn|ne|ht|ung|ade|ept|ost|ound)\\b"), ("uses the past perfect active", "\\b(had|'d) (never |already |just )?(\\w+ed|won|done|made|taken|given|written|practised|trained|entered)\\b")],
         "Last Friday, our school held a singing contest. Fifty students had entered, and ten had been chosen for the final. The winner, Lan, had practised every day for a month. She said she had been helped by her music teacher.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: The winner ___ been announced before we arrived.", "had", "", "past perfect passive", sk=PA),
       F("Review: He said he had been ___ by his coach. (help)", "helped", "", "past participle", sk=PA),
       MC("Review: which sentence is correct?", "The cake had been made by hand.", ["The cake had made by hand.", "The cake had been make by hand."], o="O4", skill=PA, reason="had been + past participle."),
       ]
BANK_74 = {"r": L74[:2] + P74[0:5], "p": L74[2:] + P74[5:16], "a": P74[16:19], "m": P74[19:]}

# ================================================================== 7.5 photography (light)
P75 = [F("Use a ___ to hold your camera steady.", "tripod", "", "tripod", sk=PH), F("A dark shape against the sunset is a ___.", "silhouette", "", "silhouette", sk=PH),
       F("The main thing in a photo is its ___.", "subject", "", "subject", sk=PH), F("Type the words: not clear or sharp. (three words)", "out of focus", "o… o… f…", "out of focus", sk="Vocabulary"),
       MC("Which tip helps you photograph a shy bird from far away?", "Use a zoom lens.", ["Use the flash.", "Stand very close."], o="O5", skill=PH, reason="a zoom lens makes far things look closer"),
       MC("Why should you avoid the flash with animals?", "It can frighten them.", ["It makes photos too dark.", "It is not allowed in any competition."], o="O5", skill=PH, reason="from the website"),
       F("Find the mistake. Type the whole sentence correctly: “A simple backround helps the viewer.”", "A simple background helps the viewer", "", "spelling", sk=PH, d="H"),
       F("Write one tip for taking photos of animals. Use the imperative.", "/^(use|try|avoid|don't|do not|choose|check|wait|stand|keep|turn)\\b[\\s\\S]{5,}/i", "Use a … so that …", "Use a zoom lens so that you don't frighten the animal.", sk=PH, d="H",
         ans="Use a zoom lens so that you don't frighten the animal.")]
BANK_75 = {"r": P75[:7], "p": P75[7:]}

# ================================================================== 7.6 connectives (Track 43)
T43 = L("Track 43 · A towering achievement", "A description of a human towers competition in Spain.", "cup:ge9/track43",
        [{"e": "🧍", "t": "Human towers"}, {"e": "🥁", "t": "Music"}, {"e": "🇪🇸", "t": "Spain"}])
L76 = lis([MC("Listen to Track 43. How often does the competition take place?", "every two years", ["every year", "every month"], o="O6", skill=LI, reason="It takes place every two years in the month of October"),
           MC("Listen again. Where is Tarragona?", "in Catalonia, in the north-east of Spain", ["in the south of France", "in Portugal"], o="O6", skill=LI, reason="Tarragona is a city in Catalonia"),
           MC("Listen again. Who forms the base of the tower?", "the heavier members of the team", ["four children", "the musicians"], o="O6", skill=CN, reason="the heavier members of a team form a circle, so that a strong base is formed"),
           MC("Listen again. Who climbs up to form the top level?", "four children", ["the oldest members", "the judges"], o="O6", skill=LI, reason="four children climb up to form the top level"),
           MC("Listen again. When is a tower a success?", "provided that everyone comes down safely", ["as soon as it is ten levels high", "when the music stops"], o="O6", skill=CN, reason="The tower is only a success provided that everyone comes down safely")], T43)
P76 = [F("Example: The drummer beats a rhythm so that everyone paddles together.\nNow you: We left early so ___ we could get a good seat.", "that", "", "so that", sk=CN),
       F("___ soon as the gun is fired, the boats shoot forward.", "As", "", "as soon as", sk=CN), F("Teams train for months in ___ to build their strength.", "order", "", "in order to", sk=CN),
       F("The race is short. ___, it is exhausting.", "However", "", "However,", sk=CN), F("They keep paddling ___ they cross the finish line.", "until", "", "until", sk=CN),
       F("They need not only strength ___ also perfect timing.", "but", "", "not only … but also", sk=CN),
       F("Type the word: a regular pattern of sounds.", "rhythm", "r…", "rhythm", sk="Vocabulary"),
       F("___ only one team wins, everyone celebrates.", "Although|Though", "", "although", sk=CN), F("You can watch, ___ that you stay behind the barrier.", "provided", "", "provided that", sk=CN),
       F("___, the winners lift the cup. (the last step)", "Finally", "", "Finally,", sk=CN),
       F("Find the mistake. Type the whole sentence correctly: “Teams train in order build their strength.”", "Teams train in order to build their strength", "", "in order to", sk=CN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Although the race is short but it is hard.”", "Although the race is short, it is hard", "", "although without but", sk=CN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “As soon as the gun will fire, they start.”", "As soon as the gun fires, they start|As soon as the gun is fired, they start", "", "present after as soon as", sk=CN, d="H"),
       F("Type the word: making you very tired.", "exhausting", "e…", "exhausting", sk="Vocabulary"),
       F("Type the words: the line at the end of a race. (two words)", "finish line", "f… l…", "finish line", sk="Vocabulary"),
       C("Complete the description.", "{0}, the runners stand on the line. {1} soon as the whistle blows, they start. They must run {2} they reach the river. {3}, the first runner to touch the flag wins.",
         ["First|Firstly", "As", "until", "Finally|In the end"], "connectives", "First / As / until / Finally", sk=CN, d="H"),
       F("Practice: The judges watch carefully in order ___ check the rules.", "to", "", "in order to", sk=CN),
       F("Write one sentence with so that or in order to.", "/\\b(so that|in order to)\\b/i", "… so that …", "The team trains every morning so that they can win the cup.", sk=CN, d="H",
         ans="The team trains every morning so that they can win the cup."),
       F("Write one sentence with although or however.", "/\\b(although|however)\\b/i", "Although …, …", "Although the race is short, it is very hard.", sk=CN, d="H",
         ans="Although the race is short, it is very hard."),
       W("Describe an unusual competition (3–4 sentences). Use at least three connectives, for example First, as soon as, so that, However, Finally.",
         [("uses a signpost", "\\b(first|then|finally|however|in addition)\\b"), ("uses three connectives", "(\\b(first|then|finally|however|as soon as|so that|in order to|until|although|provided that|not only|but also)\\b[\\s\\S]*){3}")],
         "In my village there is a rice-planting race every spring. First, each team stands at the edge of a wet field. As soon as the drum sounds, they start planting so that they can finish their row first. However, the rows must be straight, or the judges take away points.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: The drummer beats a rhythm ___ that everyone paddles together.", "so", "", "so that", sk=CN),
       F("Review: ___ soon as the race ended, everyone cheered.", "As", "", "as soon as", sk=CN),
       MC("Review: which sentence is correct?", "Although it was raining, the race continued.", ["Although it was raining, but the race continued.", "However it was raining, the race continued."], o="O6", skill=CN, reason="although + clause, no but."),
       ]
BANK_76 = {"r": L76[:2] + P76[0:5], "p": L76[2:] + P76[5:16], "a": P76[16:19], "m": P76[19:]}

# ================================================================== 7.7 'for and against' essay (light)
P77 = [F("___, e-sports need skill and quick reactions. (the first argument)", "First|Firstly", "", "First,", sk=FA), F("In ___, millions of young people watch them.", "addition", "", "In addition", sk=FA),
       F("On the one hand, … On the ___ hand, …", "other", "", "On the other hand", sk=FA), F("Type the word: facts that show something is true.", "evidence", "e…", "evidence", sk="Vocabulary"),
       MC("What goes in the introduction of a 'for and against' essay?", "the issue and why people disagree", ["only your opinion", "a list of jokes"], o="O7", skill=FA, reason="introduce the issue"),
       MC("Where does the writer give their own opinion?", "in the conclusion", ["in the title", "in the first sentence only"], o="O7", skill=FA, reason="the conclusion weighs both sides"),
       F("Find the mistake. Type the whole sentence correctly: “In the other hand, players sit still for hours.”", "On the other hand, players sit still for hours", "", "On the other hand", sk=FA, d="H"),
       F("Write one argument against competitive sport at school. Start with However, …", "/^however,\\s\\w+[\\s\\S]{10,}/i", "However, …", "However, some students feel stressed when they always lose.", sk=FA, d="H",
         ans="However, some students feel stressed when they always lose.")]
BANK_77 = {"r": P77[:7], "p": P77[7:]}

# ================================================================== 7.9 non-fiction (Track 45, light)
T45 = L("Track 45 · Non-fiction: a book report that changed a life", "You will hear an extract from a non-fiction book in which a writer remembers reading about an Olympic champion.", "cup:ge9/track45",
        [{"e": "📖", "t": "Book report"}, {"e": "🏃‍♀️", "t": "Olympics"}, {"e": "💪", "t": "Grit"}])
L79 = lis([MC("Listen to Track 45. Why did the writer read the book about Wilma Rudolph?", "he had to do a book report", ["his coach gave it to him", "he wanted to be a runner"], o="O9", skill=LI, reason="In eighth grade, I had to do a book report"),
           MC("Listen again. Which illness left Wilma with only one working leg?", "polio", ["a broken leg", "a car accident"], o="O9", skill=BI, reason="get this, polio"),
           MC("Listen again. What did the writer learn from her story?", "if you work hard, you can bounce back from defeats", ["winning is the only thing that matters", "sport is dangerous"], o="O9", skill=BI, reason="you can bounce back like Wilma Rudolph did")], T45)
P79 = [F("___ she was ten, her teacher took her class on a trip.", "When", "", "time phrase", sk=BI), F("Just twelve days ___, she reached the summit.", "later", "", "time phrase", sk=BI),
       F("By 1992, she ___ climbed the highest mountain on every continent.", "had", "", "past perfect", sk=BI), F("Type the word: wanting to do something very much, even when it is hard.", "determined", "d…", "determined", sk="Vocabulary"),
       W("Write a short biography (6–8 sentences) of a person who inspires you (a sportsperson, a scientist or someone you know). Use at least three time phrases and two words that show their character.",
         [("uses time phrases", "(\\b(in \\d{4}|when (he|she|they) was|years later|later|by \\d{4}|after|at the age of|today)\\b[\\s\\S]*){3}"),
          ("uses character words", "\\b(determined|brave|kind|patient|hard-working|confident|clever|generous|strong|resilient|curious)\\b")],
         "My grandmother was born in 1950 in a small village near Hue. When she was twelve, she had to leave school to help on the family farm. She was very determined, so she taught herself to read at night by an oil lamp. Years later, she became the first teacher in her village. By 1990, she had taught more than a thousand children. She was strict but kind, and her students still visit her today. She inspires me to work hard and never give up.",
         words=50, sent=(6, 10), sk="Writing", d="VH")]
BANK_79 = {"r": L79 + P79[:4], "p": P79[4:]}

BANK = {"7.1": BANK_71, "7.2": BANK_72, "7.3": BANK_73, "7.4": BANK_74, "7.5": BANK_75, "7.6": BANK_76, "7.7": BANK_77, "7.9": BANK_79}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 9, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "7.1": R("Teen magazine", "Read about a girl who took up climbing and notice the past perfect simple and continuous.", "Lesson 7.1 (LB pp. 144–145)", "How did you find your favourite sport?",
             [["instructor", "a person who teaches a sport or skill"], ["route", "the way you go from one place to another"], ["give up", "stop trying"], ["trust", "believe that someone is good and honest"]],
             "As you read, find what had happened before Phuong started climbing.",
             MC("What is the article about?", "how a teenager found a sport she loves", ["a climbing competition", "a new sports centre"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("Why did Phuong start climbing?", "her doctor had suggested more exercise", ["she had won a prize", "her friends were climbers"], o="O1", skill=PP, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about her instructor?", 3, 5, "Paragraph 3.", o="O1"),
              ev(MC("How long had she been climbing when her arms started to hurt?", "ten minutes", ["three months", "an hour"], o="O1", skill=PP, reason="Paragraph 2."), 2),
              ev(MC("What does a climbing partner do?", "holds your rope", ["climbs first", "takes photos"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “she had never ___ anything taller than a tree”. Type one word.", "climbed", "", "past perfect simple", sk=PP),
              F("Paragraph 4: “She had been ___ three times a week”. Type one word.", "training", "", "past perfect continuous", sk=PP)],
             W2("Read to write: write two sentences about something you had never done before you started secondary school.", [("uses the past perfect", "\\b(had|'d|hadn't) (never )?\\w+"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Before I started secondary school, I had never used a computer in class. I had never studied science in a real laboratory either.")),
    "7.2": R("School blog", "Read about two traditional games and learn words for physical education.", "Lesson 7.2 (LB pp. 146–147)", "Have you ever played a traditional game?",
             [["complain", "say that you are not happy about something"], ["feather", "one of the soft parts that cover a bird"], ["grip", "the way you hold something tightly"], ["matter", "be important"]],
             "As you read, decide which game you would like to try.",
             MC("What is the blog about?", "two traditional games in PE lessons", ["a football match", "a new sports hall"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("What is a shuttlecock?", "a small weight with feathers", ["a kind of net", "a type of shoe"], o="O2", skill=PE, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes tug of war?", 4, 5, "Paragraph 4.", o="O2"),
              ev(MC("Who plays shuttlecock in the park?", "older people", ["professional players", "Ms Hanh's class"], o="O2", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("Who has Bao's class challenged?", "Year 9", ["Ms Hanh", "another school"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Shuttlecock kicking (da cau) is a non-___ sport”. Type one word.", "contact", "", "non-contact", sk=PE),
              F("Paragraph 4: “You never touch the ___ team”. Type one word.", "opposing", "", "opposing team", sk=PE)],
             W2("Read to write: describe a sport you play in two sentences. Say if it is competitive and how you score.", [("describes the sport", "\\b(competitive|contact|non-contact|team|players)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Basketball is a competitive team sport with five players on each side. You score points by throwing the ball through the hoop.")),
    "7.3": R("School newspaper", "Read students' opinions about Sports Day and notice comparatives and superlatives.", "Lesson 7.3 (LB pp. 148–149)", "Should everyone get a medal on Sports Day?",
             [["bronze", "the medal for third place"], ["disagree", "have a different opinion"], ["have a point", "say something that is partly true"], ["prefer", "like one thing more than another"]],
             "As you read, decide who you agree with.",
             MC("What is the article about?", "a change to Sports Day and students' opinions", ["a new running track", "the fastest girl in school"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("What did classes do instead of races?", "team challenges", ["nothing", "a maths test"], o="O3", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph gives the survey results?", 5, 5, "Paragraph 5.", o="O3"),
              ev(MC("Who is the slowest runner in her class?", "Ngoc", ["Kim", "Tuan"], o="O3", skill=CS, reason="Paragraph 2."), 2),
              ev(MC("What does Kim think?", "both sides have a point", ["races should stop", "only medals matter"], o="O3", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “I'm the ___ runner in my class”. Type one word.", "slowest", "", "superlative", sk=CS),
              F("Paragraph 3: “I trained ___ than anyone for the 100 metres”. Type one word.", "harder", "", "comparative", sk=CS)],
             W2("Read to write: who do you agree with, Ngoc or Tuan? Write two sentences with a comparative or a superlative.", [("uses a comparative or superlative", "\\b(\\w+er than|more \\w+|most \\w+|less \\w+|\\w+est|better|best|worse|worst)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I agree with Ngoc. Team challenges are more fun than races for slower runners like me.")),
    "7.4": R("News report", "Read about a kite contest and notice the past perfect active and passive.", "Lesson 7.4 (LB pp. 150–151)", "What makes a competition exciting?",
             [["announce", "tell people something officially"], ["phoenix", "a magical bird in old stories"], ["silk", "a soft, shiny material"], ["impress", "make people admire you"]],
             "As you read, find the three stages of the contest.",
             MC("What is the report about?", "a girl who won a kite contest", ["how to fly a kite", "a storm in Hue"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("How many kites go through to the semi-final?", "twenty", ["two hundred", "three"], o="O4", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes An's kite?", 3, 5, "Paragraph 3.", o="O4"),
              ev(MC("What shape was Minh's kite?", "a dragon", ["a phoenix", "a fish"], o="O4", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Who does An say the title is for?", "her grandfather too", ["her teacher", "Minh"], o="O4", skill=PA, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “her kite had been ___ as the best”. Type one word.", "chosen", "", "past perfect passive", sk=PA),
              F("Paragraph 3: “it had been ___ by hand”. Type one word.", "painted", "", "past perfect passive", sk=PA)],
             W2("Read to write: write two sentences about a prize that someone in your family had won. Use had been + past participle once.", [("uses the past perfect passive", "\\bhad been \\w+"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "My cousin won a drawing competition last year. Her picture had been chosen from more than a hundred entries.")),
    "7.5": R("Competition website", "Read the rules and tips for a photography competition and learn words for photography.", "Lesson 7.5 (LB pp. 152–153)", "Can a photo be a work of art?",
             [["natural world", "plants, animals and places not made by people"], ["shy", "nervous and afraid of being near others"], ["dramatic", "exciting and impressive"], ["kingfisher", "a small, brightly coloured bird that catches fish"]],
             "As you read, find three pieces of equipment the judges mention.",
             MC("What is the website about?", "a photography competition for young people", ["how to buy a camera", "a wildlife park"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("How many categories are there?", "four", ["three", "eleven"], o="O5", skill=PH, reason="Paragraph 2."), 2),
              EVQ("Which paragraph gives tips about sunrise and sunset?", 4, 5, "Paragraph 4.", o="O5"),
              ev(MC("When should you use a tripod?", "in low light", ["at midday", "underwater"], o="O5", skill=PH, reason="Paragraph 3."), 3),
              ev(MC("What did Thu photograph?", "a kingfisher", ["a butterfly", "a tree"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “A zoom ___ lets you photograph shy animals”. Type one word.", "lens", "", "zoom lens", sk=PH),
              F("Paragraph 4: “you can make a dramatic ___”. Type one word.", "silhouette", "", "silhouette", sk=PH)],
             W2("Read to write: give a title and a one-sentence description for a nature photo you would like to take.", [("gives a title", "\\b(title|called)\\b|^['‘\"“]?[A-Z]"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Title: Morning Guest. A small bird sits on my balcony at sunrise, with the city out of focus in the background.")),
    "7.6": R("Description", "Read a description of a dragon boat race and notice connectives.", "Lesson 7.6 (LB pp. 154–155)", "Would you like to take part in a boat race?",
             [["gather", "come together in one place"], ["narrow", "not wide"], ["steady", "regular and not changing"], ["complaint", "a statement that something is wrong"]],
             "As you read, underline the connectives.",
             MC("What does the text describe?", "a dragon boat race", ["a swimming competition", "a fishing trip"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("What is at the front of each boat?", "a dragon's head", ["a drum", "a flag"], o="O6", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph explains how the race starts?", 3, 5, "Paragraph 3.", o="O6"),
              ev(MC("How long is the race?", "500 metres", ["5 kilometres", "100 metres"], o="O6", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("When does the winning team lift the cup?", "provided that no other team has complained", ["before the race", "as soon as the gun is fired"], o="O6", skill=CN, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “beats a steady rhythm so ___ everyone paddles at the same time”. Type one word.", "that", "", "so that", sk=CN),
              F("Paragraph 4: “Teams train for months in ___ to build their strength”. Type one word.", "order", "", "in order to", sk=CN)],
             W2("Read to write: describe the start of a race in two sentences. Use First and As soon as.", [("uses First", "\\bfirst\\b"), ("uses as soon as", "\\bas soon as\\b")],
                "First, the runners line up at the start. As soon as the whistle blows, they sprint towards the finish line.")),
    "7.7": R("Essay (model)", "Read a model 'for and against' essay and notice how it is organised.", "Lesson 7.7 (LB pp. 156–157)", "Are video games a sport?",
             [["reaction", "how quickly you respond"], ["audience", "the people who watch something"], ["warn", "tell someone about a danger"], ["deserve", "should have because of what you have done"]],
             "As you read, find two arguments for and two arguments against.",
             MC("What is the essay about?", "whether e-sports should be in the Olympics", ["how to win at video games", "the history of the Olympics"], o="O7", skill=FA, reason="The whole text."),
             [ev(MC("Who watches e-sports?", "millions of people", ["only teenagers", "nobody"], o="O7", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph gives the arguments against?", 3, 5, "Paragraph 3.", o="O7"),
              ev(MC("What could e-sports bring to the Olympics?", "a new audience", ["more money for players", "new stadiums"], o="O7", skill=FA, reason="Paragraph 2."), 2),
              ev(MC("What have the Olympics always celebrated?", "the strength and fitness of the human body", ["video games", "money"], o="O7", skill=FA, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “There are several arguments in ___ of e-sports”. Type one word.", "favour", "", "in favour of", sk=FA),
              F("Paragraph 3: “In ___, doctors warn that too much screen time can be bad”. Type one word.", "addition", "", "In addition", sk=FA)],
             W2("Read to write: write one argument for and one argument against medals on Sports Day. Use On the one hand and On the other hand.", [("uses on the one hand", "\\bon the one hand\\b"), ("uses on the other hand", "\\bon the other hand\\b")],
                "On the one hand, medals make students try harder. On the other hand, students who never win may feel left out.")),
    "7.9": R("Biography", "Read the life story of a record-breaking climber and notice time phrases and character words.", "Lesson 7.9 (LB pp. 160–163)", "What makes someone a great athlete?",
             [["weak", "not physically strong"], ["amazed", "very surprised"], ["bury", "cover with earth or snow"], ["rubbish", "things that people throw away"]],
             "As you read, underline the time phrases.",
             MC("What is the text?", "the life story of a mountain climber", ["a story about a ski race", "a guide to Japan"], o="O9", skill=RD, reason="The whole text."),
             [ev(MC("When was Junko born?", "in 1939", ["in 1969", "in 1975"], o="O9", skill=BI, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the avalanche?", 4, 5, "Paragraph 4.", o="O9"),
              ev(MC("Why did she start a climbing club for women?", "many male climbers refused to climb with her", ["her teacher asked her to", "she wanted to sell equipment"], o="O9", skill=BI, reason="Paragraph 3."), 3),
              ev(MC("What did she do in her later years?", "took young people into the mountains and cleaned up rubbish", ["stopped climbing", "became a doctor"], o="O9", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “she had ___ something that she loved”. Type one word.", "found", "", "past perfect", sk=BI),
              F("Paragraph 5: “By 1992, she had ___ the highest mountain on every continent”. Type one word.", "climbed", "", "past perfect", sk=BI)],
             W2("Read to write: write two sentences about a person who inspires you. Use a time phrase and a character word.", [("uses a time phrase", "\\b(in \\d{4}|when|years later|later|by \\d{4}|after|today)\\b"), ("uses a character word", "\\b(determined|brave|kind|patient|hard-working|confident|clever|strong|resilient)\\b")],
                "My uncle lost his job in 2019. He was very determined, and two years later he opened his own café.")),
}

STOPS = {
    "7.1": [K("O1", "In the article, why did Phuong start climbing?", "her doctor had suggested more exercise", "she had won a prize", "her friends climbed", "doctor."),
            K("O1", "Which word means “how much you like and respect yourself”?", "self-esteem", "stress", "patience", "self-esteem."),
            K("O1", "The past perfect continuous is …", "had been + -ing", "had + past participle", "have been + -ing", "had been + -ing."),
            K("O1", "Before that day, she had never ___ a wall.", "climbed", "climb", "climbing", "past participle."),
            K("O1", "She had been ___ for ten minutes when her arms hurt.", "climbing", "climbed", "climb", "-ing."),
            K("O1", "By June, she ___ made lots of new friends.", "had", "has", "have", "had."),
            K("O1", "Which sentence is correct?", "I had been waiting for an hour when he came.", "I had been waited for an hour when he came.", "I have been waiting for an hour when he came.", "had been + -ing.")],
    "7.2": [K("O2", "In the blog, who plays shuttlecock in the park?", "older people", "Ms Hanh", "Year 9", "older people."),
            K("O2", "Which word means “a person who takes part”?", "participant", "opposing", "teamwork", "participant."),
            K("O2", "In a non-contact sport, players …", "don't touch each other", "always fight", "use their hands", "no touching."),
            K("O2", "The team you play against is the ___ team.", "opposing", "opposite", "opposed", "opposing."),
            K("O2", "The first team to ___ 21 points wins.", "score", "scores", "scoring", "score."),
            K("O2", "Tug of war needs strength and good ___.", "teamwork", "homework", "network", "teamwork."),
            K("O2", "How many players are in a tug of war team?", "eight", "two", "twenty-one", "eight.")],
    "7.3": [K("O3", "In the article, who trained harder than anyone?", "Tuan", "Ngoc", "Kim", "Tuan."),
            K("O3", "Which word means “able to recover quickly after something bad”?", "resilient", "rewarding", "relaxed", "resilient."),
            K("O3", "Short adjectives make the comparative with …", "-er", "more", "most", "-er."),
            K("O3", "I'm the ___ runner in my class.", "slowest", "slower", "most slow", "superlative."),
            K("O3", "It was much ___ relaxed than before.", "more", "most", "very", "comparative."),
            K("O3", "Not everyone can run as fast ___ Tuan.", "as", "than", "like", "as … as."),
            K("O3", "Which sentence is correct?", "This is the best day of my life.", "This is the most good day of my life.", "This is the goodest day of my life.", "good → best.")],
    "7.4": [K("O4", "In the report, what was An's kite shaped like?", "a phoenix", "a dragon", "a fish", "phoenix."),
            K("O4", "Which word means “the winner of a competition”?", "champion", "contestant", "challenger", "champion."),
            K("O4", "The past perfect passive is …", "had been + past participle", "had + -ing", "has been + past participle", "had been + participle."),
            K("O4", "Her kite had ___ chosen as the best.", "been", "be", "being", "been."),
            K("O4", "It had been ___ from bamboo and silk.", "made", "make", "making", "participle."),
            K("O4", "More than 200 contestants ___ entered.", "had", "has", "was", "had."),
            K("O4", "Which sentence is correct?", "She said she had been helped by her coach.", "She said she has been helped by her coach.", "She said she had helped by her coach.", "reported passive.")],
    "7.5": [K("O5", "On the website, what did last year's winner photograph?", "a kingfisher", "a tiger", "a flower", "kingfisher."),
            K("O5", "Which word means “a stand with three legs that holds a camera”?", "tripod", "flash", "lens", "tripod."),
            K("O5", "A dark shape against a bright sky is a …", "silhouette", "background", "subject", "silhouette."),
            K("O5", "A ___ lens makes far things look closer.", "zoom", "flash", "focus", "zoom."),
            K("O5", "A blurred photo is out of ___.", "focus", "flash", "frame", "focus."),
            K("O5", "Avoid using the ___ with animals.", "flash", "tripod", "background", "flash."),
            K("O5", "What does Thu say is most important?", "patience", "an expensive camera", "luck", "patience.")],
    "7.6": [K("O6", "In the text, how long is the dragon boat race?", "500 metres", "5 kilometres", "100 metres", "500 metres."),
            K("O6", "Which word means “a regular pattern of sounds”?", "rhythm", "timing", "crowd", "rhythm."),
            K("O6", "After signposts like However and Finally, we use …", "a comma", "a question mark", "nothing", "comma."),
            K("O6", "The drummer beats a rhythm ___ that everyone paddles together.", "so", "such", "as", "so that."),
            K("O6", "___ soon as the gun is fired, the boats shoot forward.", "As", "So", "When", "as soon as."),
            K("O6", "Teams train in ___ to build their strength.", "order", "case", "other", "in order to."),
            K("O6", "Which sentence is correct?", "Although only one team wins, everyone celebrates.", "Although only one team wins, but everyone celebrates.", "However only one team wins, everyone celebrates.", "although.")],
    "7.7": [K("O7", "In the model essay, what is the main argument against e-sports?", "they are not physical", "they are too expensive", "nobody watches them", "not physical."),
            K("O7", "Which word means “facts that show something is true”?", "evidence", "issue", "conclusion", "evidence."),
            K("O7", "A 'for and against' essay ends with …", "a conclusion that weighs both sides", "a new argument", "a joke", "conclusion."),
            K("O7", "___, e-sports need skill and quick reactions.", "First", "Finally", "However", "First."),
            K("O7", "On the one hand, … On the ___ hand, …", "other", "another", "second", "other."),
            K("O7", "In ___, many young people watch them.", "addition", "conclusion", "favour", "In addition."),
            K("O7", "Which is a good conclusion phrase?", "In conclusion, I believe …", "Firstly, …", "For example, …", "In conclusion.")],
    "7.9": [K("O9", "In the text, what happened twelve days after the avalanche?", "she reached the summit of Everest", "she went home", "she broke her leg", "summit."),
            K("O9", "Which word means “the top of a mountain”?", "summit", "avalanche", "continent", "summit."),
            K("O9", "Time phrases in a biography help the reader …", "follow the person's life in order", "learn new grammar", "find the author's name", "follow the life."),
            K("O9", "___ she was ten, she went on a climbing trip.", "When", "While", "During", "When."),
            K("O9", "Just twelve days ___, she reached the top.", "later", "ago", "after", "later."),
            K("O9", "By 1992, she ___ climbed the highest mountain on every continent.", "had", "has", "was", "past perfect."),
            K("O9", "Which word best describes Junko?", "determined", "lazy", "careless", "determined.")],
}

# ------------------------------------------------------------------ Unit Test
T38t = L("Track 38 · Team sports or individual sports?", "Three students talk about the sports they enjoy.", "cup:ge9/track38", [{"e": "🥋", "t": "Taekwondo"}, {"e": "🏉", "t": "Rugby"}])
T44t = L("Track 44 · The buffalo race", "A description of a buffalo race in Thailand.", "cup:ge9/track44", [{"e": "🐃", "t": "Buffalo"}, {"e": "🏁", "t": "Race"}])
T39t = L("Track 39 · To compete or not to compete?", "A radio interview about competitive and non-competitive sport.", "cup:ge9/track39", [{"e": "🎙️", "t": "Interview"}, {"e": "🧘", "t": "Yoga"}])
T41t = L("Track 41 · Two competitions", "News reports about a baking show and a chess championship.", "cup:ge9/track41", [{"e": "🎂", "t": "Baking"}, {"e": "♟️", "t": "Chess"}])
LA1 = [MC("Where is Emir from?", "Bursa, in Turkey", ["Kerala, in India", "Hoa Binh, in Vietnam"], reason="I'm from Bursa, in Turkey"),
       MC("What does Maya say is good about swimming?", "it's both an individual sport and a team sport", ["it's the cheapest sport", "you can do it at night"], reason="It's both an individual sport and a team sport."),
       MC("Which match did Linh see on TV?", "Malaysia playing South Korea", ["Vietnam playing Japan", "a women's final"], reason="Malaysia playing South Korea"),
       C("Complete the summary. (2 marks)", "Maya says that physical exercise reduces {0}. Linh's school organised a rugby training {1}.", ["stress", "session"], "", "stress / session", sk=LI)]
LA2 = [MC("Where is Chonburi?", "about 80 kilometres south-east of Bangkok", ["in the north of Thailand", "next to the sea in Vietnam"], reason="about 80 kilometres south-east of the capital, Bangkok"),
       MC("What does the race mark?", "the end of the rainy season and the start of the rice harvest", ["the New Year", "the king's birthday"], reason="marks the end of the rainy season and the beginning of the rice harvest"),
       MC("How long is the track?", "100 metres", ["1 kilometre", "30 metres"], reason="The track is just 100 metres long"),
       C("Complete the summary. (2 marks)", "The race is part of a {0}-day festival. Some buffaloes reach speeds of {1} kilometres an hour.", ["three|3", "30|thirty"], "", "three / 30", sk=LI)]
LB1 = [MC("What is Judy's job?", "she works for a large city bank", ["she is a PE teacher", "she is a coach"], reason="you work for a large city bank"),
       MC("According to Judy, what should you do if you lose?", "pick yourself up and try again", ["stop doing sport", "change to a non-competitive sport"], reason="you've got to pick yourself up and try again"),
       MC("What did the report say children mentioned?", "fear of failure", ["too much homework", "boring lessons"], reason="Fear of failure was something that they mentioned."),
       C("Complete the summary. (2 marks)", "One of Matthew's students was less {0} during exams because she did yoga. Matthew thinks children today are less {1} with their lives than ten years ago.", ["stressed", "satisfied"], "", "stressed / satisfied", sk=LI)]
LB2 = [MC("How old are the Junior Bake Off contestants?", "between 9 and 15", ["between 13 and 18", "all 13"], reason="aged between 9 and 15"),
       MC("Where were the last six games of the chess championship played?", "in Vladivostok", ["in Shanghai", "in Beijing"], reason="before the players flew to Vladivostok for the remaining six"),
       MC("How was the chess result decided?", "by a tie-break", ["by the judges", "by a vote"], reason="the result was decided by a tie-break"),
       C("Complete the summary. (2 marks)", "For the showstopper, each contestant has to bake something very {0}. Ju Wenjun has played chess since she was {1} years old.", ["impressive", "seven|7"], "", "impressive / seven", sk=LI)]
TXA = """The Team Nobody Wanted
Two years ago, a small school in Lao Cai had never had a girls' football team. When a new PE teacher, Mr Dung, arrived, he asked who wanted to play. Fourteen girls put up their hands.
They had no proper pitch, so they trained on a dry rice field. At first, they lost every match. In their first season, they had been beaten eleven times before they scored a single goal.
But the girls did not give up. They had been training every morning at six o'clock, before school, and slowly they became faster and stronger.
Last month, they reached the final of the provincial championship. Nobody had expected them to get that far. They lost 2–1, but the crowd cheered louder for them than for the winners. 'We are not the best team,' said their captain, Mai, 14, 'but we are the most determined.'"""
TXB = """The Spelling Champion
Every year, the English Club at Tran Phu School holds a spelling competition. This year, 120 students had entered, and after three qualifying rounds only eight were left for the final.
The final was held in the school hall in front of 500 students and parents. Each contestant had to spell words such as 'rhythm', 'necessary' and 'exaggerate'. One mistake, and you were out.
The winner was Khoa, 12, the youngest finalist. He had been practising for two months with his older sister, who had won the title three years before. 'She tested me every night at dinner,' he laughed.
When he was asked how he felt, Khoa said he had been helped by everyone in his family. 'My grandmother even made me a cake shaped like a dictionary,' he said."""
RA = [MC("Where is the school?", "in Lao Cai", ["in Hanoi", "in Can Tho"], reason="a small school in Lao Cai"),
      MC("How many girls wanted to play?", "fourteen", ["eleven", "six"], reason="Fourteen girls put up their hands."),
      MC("Where did the team train?", "on a dry rice field", ["in a sports hall", "on a beach"], reason="they trained on a dry rice field"),
      MC("When had the girls been training?", "every morning at six o'clock", ["every evening", "only at weekends"], reason="every morning at six o'clock, before school"),
      MC("What happened in the final?", "they lost 2–1", ["they won 2–1", "it was cancelled"], reason="They lost 2–1"),
      F("In paragraph 4, which word means 'thought that something would happen'? Type it.", "expected", "", "expected", sk=RD),
      C("Evidence (2 marks): did the team win matches at first? Type yes or no, then copy the words that show it.", EV, ["no", "/at first, they lost every match/i || At first, they lost every match"], "", "no – “At first, they lost every match”.", sk=RD),
      C("Evidence (2 marks): did the crowd support the team in the final? Type yes or no, then copy the words that show it.", EV, ["yes", "/the crowd cheered louder for them than for the winners/i || the crowd cheered louder for them than for the winners"], "", "yes – “the crowd cheered louder for them than for the winners”.", sk=RD)]
RB = [MC("Who organises the competition?", "the English Club", ["the head teacher", "a TV company"], reason="the English Club at Tran Phu School holds a spelling competition"),
      MC("How many students had entered this year?", "120", ["eight", "500"], reason="This year, 120 students had entered"),
      MC("How many students were in the final?", "eight", ["three", "twelve"], reason="only eight were left for the final"),
      MC("Who helped Khoa practise?", "his older sister", ["his teacher", "his grandmother"], reason="He had been practising for two months with his older sister"),
      MC("What did his grandmother make?", "a cake shaped like a dictionary", ["a trophy", "a new school bag"], reason="made me a cake shaped like a dictionary"),
      F("In paragraph 2, which word means 'a person who takes part in a competition'? Type it.", "contestant", "", "contestant", sk=RD),
      C("Evidence (2 marks): was Khoa the oldest finalist? Type yes or no, then copy the words that show it.", EV, ["no", "/the youngest finalist/i || the youngest finalist"], "", "no – “the youngest finalist”.", sk=RD),
      C("Evidence (2 marks): had Khoa's sister won the competition before? Type yes or no, then copy the words that show it.", EV, ["yes", "/who had won the title three years before/i || who had won the title three years before"], "", "yes – “who had won the title three years before”.", sk=RD)]
GA = [F("Use of English: She ___ been feeling tired for months.", "had", "", "had", sk=PP), F("Use of English: I'm the ___ runner in my class. (slow)", "slowest", "", "slowest", sk=CS),
      F("Use of English: Her kite had ___ chosen as the best.", "been", "", "been", sk=PA), F("Use of English: The drummer beats a rhythm so ___ everyone paddles together.", "that", "", "that", sk=CN),
      F("Use of English: The team you play against is the ___ team.", "opposing", "", "opposing", sk=PE), F("Use of English: Use a ___ to hold your camera steady.", "tripod", "", "tripod", sk=PH),
      F("Use of English: On the one hand, … On the ___ hand, …", "other", "", "other", sk=FA), F("Use of English: Just twelve days ___, she reached the summit.", "later", "", "later", sk=BI),
      F("Use of English: Not everyone can run as fast ___ Tuan.", "as", "", "as", sk=CS),
      MC("Use of English: Choose the correct sentence.", "She had been climbing for ten minutes when her arms hurt.", ["She had been climbed for ten minutes when her arms hurt.", "She has been climbing for ten minutes when her arms hurt."], reason="had been + -ing")]
GB = [F("Use of English: Before that day, I had never ___ a rugby ball. (see)", "seen", "", "seen", sk=PP), F("Use of English: It was much ___ relaxed than before.", "more", "", "more", sk=CS),
      F("Use of English: She said she had been ___ by her grandfather. (teach)", "taught", "", "taught", sk=PA), F("Use of English: ___ soon as the gun is fired, the boats shoot forward.", "As", "", "As", sk=CN),
      F("Use of English: A person who takes part is a ___.", "participant", "", "participant", sk=PE), F("Use of English: A blurred photo is out of ___.", "focus", "", "focus", sk=PH),
      F("Use of English: In ___, I believe e-sports deserve their own competitions.", "conclusion", "", "conclusion", sk=FA), F("Use of English: By 1992, she ___ climbed the highest mountain on every continent.", "had", "", "had", sk=BI),
      F("Use of English: This is the ___ race of the year. (bad)", "worst", "", "worst", sk=CS),
      MC("Use of English: Choose the correct sentence.", "Although the race is short, it is exhausting.", ["Although the race is short, but it is exhausting.", "However the race is short, it is exhausting."], reason="although without but")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about a time you were tired after doing something for a long time. Use the past perfect continuous.",
            [("uses had been + -ing", "\\b(had|'d) been \\w+ing\\b"), ("adds detail", "\\b\\w+\\b[\\s\\S]{15,}")],
            "I was exhausted because I had been playing football all afternoon.", words=6, sent=(1, 1), o="O1", hint="I was tired because I had been …")
    q28 = W("Q28 (2 marks). Write TWO sentences about two sports: one with a comparative or superlative, and one with a connective such as although, however or so that.",
            [("comparative or superlative", "\\b(\\w+er than|more \\w+ than|less \\w+ than|the \\w+est|the most \\w+|better|worse|best|worst)\\b"), ("connective", "\\b(although|however|so that|in order to|as soon as|not only)\\b")],
            "Badminton is faster than table tennis. Although it is tiring, I play it every weekend.", words=12, sent=(2, 2), o="O3", hint="… is more … than … · Although …, …")
    q29 = W("Q29 (6 marks). Write a description (100–120 words) of a competition in your country. Say what it is, where and when it happens, what the stages or rules are, and why people enjoy it. Use paragraphs and connectives.",
            [("Content: what and where", "\\b(competition|race|contest|festival|championship|tournament)\\b"), ("Content: stages or rules", "\\b(round|final|first|team|teams|rules|points|winner|wins)\\b"),
             ("Organisation: signposts", "\\b(first|then|finally|in the end)\\b"), ("Organisation: why people enjoy it", "\\b(enjoy|exciting|love|fun|popular|celebrate)\\b"),
             ("Language: connectives", "\\b(so that|as soon as|although|however|in order to|until)\\b"), ("Language: comparatives or past perfect", "\\b(\\w+er than|more \\w+|the most \\w+|the \\w+est|had been|had \\w+ed)\\b")],
            "Every spring, my town holds a bamboo raft race on the river. It is one of the most popular events of the year. First, teams of four build their own rafts from bamboo and rope. Then, on the day of the race, they carry them to the riverbank. As soon as the drum sounds, the teams jump on and paddle as fast as they can. However, many rafts break before the finish line! The first team to reach the bridge wins a pig and a big cup. Although the race is hard, people love it because the whole town comes to watch. Everyone celebrates together with food and music until late at night.",
            words=90, sent=(6, 16), o="O6", hint="Every year … · First, … · As soon as … · However, … · People enjoy it because …")
    return [q27, q28, q29]


TESTS = {7: (paper((T38t, LA1), (T44t, LA2), TXA, RA, GA, writing_set()), paper((T39t, LB1), (T41t, LB2), TXB, RB, GB, writing_set()))}
