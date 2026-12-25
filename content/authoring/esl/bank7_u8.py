# -*- coding: utf-8 -*-
"""Camday ESL Stage 7 · Unit 8 In the news: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE7 recordings (Tracks 58–65); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

PP, CO, DE, QU, NP = "Present perfect for recent events", "Connectives", "Must, might and can't for deduction", "Both, either, neither, each other", "Complex noun phrases"
PC, NR, SF = "Past continuous and past simple", "Writing a newspaper report", "Describing strong feelings"

# ================================================================== 8.1 present perfect (Track 58 + repeat Track 59)
T58 = L("Track 58 · A school magazine", "A radio presenter talks to two students about their school magazine.", "cup:ge7/track58",
        [{"e": "📻", "t": "Radio"}, {"e": "📰", "t": "The magazine"}, {"e": "✍️", "t": "The editor"}])
L81 = lis([MC("Listen to Track 58. What are the students talking about?", "their school magazine", ["a school trip", "a sports match"], o="O1", skill=LI, reason="the school magazine that they produce"),
           F("Listen again. How many issues are there a year? Type a number.", "3|three", "", "there are three issues a year", sk=LI),
           MC("Listen again. Who writes the magazine?", "students in Year 7", ["the teachers", "the parents"], o="O1", skill=LI, reason="Students in Year 7 like us."),
           MC("Listen again. What does Mrs Gifford do?", "she helps plan it and checks the spelling", ["she writes all the stories", "she prints the magazine"], o="O1", skill=LI, reason="our editor, Mrs Gifford, helps us to plan it. And she checks it for spelling mistakes"),
           MC("Listen again. Why is there no print version now?", "it was expensive and people prefer reading online", ["the printer broke", "the school said no"], o="O1", skill=LI, reason="it was expensive to produce and … people prefer to read it online")], T58)
LR81 = REP("Track 59: the students talk about the summer issue. Listen, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge7/track59-1", "For the sports section, I've just written a report of the inter-school basketball tournament.", "Type the two words that show it happened a very short time ago: I've ___ ___.", "just written", "j… w…", "I've just written", ("🏀", "Basketball")),
            seg("cup:ge7/track59-2", "It's just one page and I've just finished a crossword for it.", "What has she just finished? A ___. Type one word.", "crossword", "c…", "a crossword", ("🧩", "Crossword")),
            seg("cup:ge7/track59-3", "I wrote something for that section.", "Type the past simple verb you hear.", "wrote", "w…", "I wrote …", ("✍️", "Writing")),
            seg("cup:ge7/track59-4", "Well, in this summer issue, we've got a special feature on holiday destinations.", "What is the special feature about? Holiday ___. Type one word.", "destinations", "d…", "holiday destinations", ("🏖️", "Holidays")),
            seg("cup:ge7/track59-5", "We interviewed all our teachers to find out their favourite places for holidays.", "Who did they interview? All their ___. Type one word.", "teachers", "t…", "all our teachers", ("🧑‍🏫", "Teachers"))], o="O1")
P81 = [F("Example: I've just written a report.\nNow you: She ___ just finished the crossword. (has / have)", "has", "", "she has", (("have", "he / she / it + has."),), sk=PP),
       F("I've ___ finished my article. (a very short time ago)", "just", "", "just", sk=PP),
       F("We ___ three tests this week. (have)", "'ve had|have had", "", "we've had", sk=PP),
       F("They have ___ the crossword. (make)", "made", "", "past participle: made", sk=PP),
       F("I ___ my story yesterday. (finish)", "finished", "", "yesterday → past simple", (("have finished", "With yesterday, use the past simple."),), sk=PP),
       F("___ you read the new issue yet?", "Have", "", "Have you … yet?", sk=PP),
       F("Type the word: the person in charge of a magazine.", "editor|an editor", "e…", "editor", sk="Vocabulary"),
       # Practice
       F("The editor has just ___ my article. (check)", "checked", "", "checked", sk=PP),
       F("Minh ___ two articles this term. (write)", "has written|'s written", "", "has written", sk=PP),
       F("We ___ the magazine last Friday. (publish)", "published", "", "last Friday → past simple", sk=PP),
       F("Find the mistake. Type the whole sentence correctly: “I have finished it yesterday.”", "I finished it yesterday", "", "yesterday → past simple", sk=PP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She have just arrived.”", "She has just arrived|She's just arrived", "", "she has", sk=PP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I've just wrote the headline.”", "I've just written the headline|I have just written the headline", "", "past participle: written", sk=PP, d="H"),
       F("Type the word: one part of a magazine, like sports or puzzles.", "section|a section", "s…", "section", sk="Vocabulary"),
       F("Type the word: the title of a news story.", "headline|a headline", "h…", "headline", sk="Vocabulary"),
       C("Complete the editor's note.", "This term, we {0} (have) a busy time. Lan {1} (just / finish) her sports report, and Duc {2} (make) a crossword. Last week, we {3} (interview) ten teachers.",
         ["'ve had|have had", "has just finished|'s just finished", "has made|'s made", "interviewed"], "present perfect / past simple", "'ve had / has just finished / has made / interviewed", sk=PP, d="H"),
       F("Practice: Have you ___ your homework yet? (do)", "done", "", "done", sk=PP),
       # Advanced
       F("Write one sentence about something you have just done. Use just.", "/\\b(have|has|'ve|'s) just \\w+/i", "I've just …", "I've just finished my maths homework.", sk=PP, d="H", ans="I've just finished my maths homework"),
       F("Write one sentence about what your class has done this week.", "/\\b(have|has|'ve)\\s+(\\w+ed|had|done|made|written|seen|been|read|learnt|learned|won)\\b/i", "This week, we've …", "This week, we've had a test in geography.", sk=PP, d="H",
         ans="This week, we've had a test in geography"),
       W("Write a short 'News in brief' (3–4 sentences) about things that have happened at your school this term. Use the present perfect, and just for something very recent.",
         [("uses the present perfect", "\\b(have|has|'ve|'s)\\s+(just\\s+)?(\\w+ed|had|done|made|written|seen|been|won|started|opened|built|begun|visited)\\b"), ("uses just", "\\bjust\\b")],
         "It has been a busy term at our school. We've had a visit from a famous writer, and the Year 8 band has given two concerts. The new library has just opened, and it's already full every lunchtime!",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I've just ___ the news. (hear)", "heard", "", "heard", sk=PP),
       F("Review: They ___ to the museum last week. (go)", "went", "", "last week → past simple", sk=PP),
       MC("Review: which sentence is correct?", "I've just written a report.", ["I've just wrote a report.", "I just have written a report yesterday."], o="O1", skill=PP, reason="have + just + past participle."),
       ]
BANK_81 = {"r": L81[:2] + P81[0:5], "p": L81[2:] + [LR81] + P81[5:15], "a": P81[15:18], "m": P81[18:]}

# ================================================================== 8.2 connectives
P82 = [F("Example: I read news online because it's free.\nNow you: It was carved in stone ___ everyone could read it. (purpose: two words)", "so that", "", "so that", sk=CO),
       F("___ they were handwritten, there were few copies. (reason; starts with A)", "As", "", "As = because", sk=CO),
       F("The government controlled the news. ___, there was no home news. (result)", "Therefore", "", "Therefore", sk=CO),
       F("I enjoy writing. ___, I don't want to be a journalist. (contrast)", "However", "", "However", sk=CO),
       F("We publish online, ___ some people still want a printed copy. (contrast; one word)", "although", "", "although", sk=CO),
       F("I read news online ___ it's free. (reason)", "because", "", "because", sk=CO),
       F("Check the facts ___ you don't share fake news. (purpose: two words)", "so that", "", "so that", sk=CO),
       # Practice
       F("___ it was raining, the match continued. (contrast; one word)", "Although", "", "Although", sk=CO),
       F("Paper was expensive. ___, newspapers were short. (result)", "Therefore", "", "Therefore", sk=CO),
       F("She saved money ___ she could buy a camera. (purpose: two words)", "so that", "", "so that", sk=CO),
       F("Find the mistake. Type the whole sentence correctly: “I like news. Although, I don't read newspapers.”", "I like news. However, I don't read newspapers", "", "However starts a new sentence.", sk=CO, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I study hard so that I get good marks because.”", "I study hard so that I get good marks", "", "one connective", sk=CO, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “It was late. Therefore we went home.” (add the missing punctuation)", "It was late. Therefore, we went home", "", "Therefore, + comma", sk=CO, d="H"),
       F("Type the word: happening every day.", "daily", "d…", "daily", sk="Vocabulary"),
       F("Type the word: controlled so that some information is not allowed.", "censored", "c…", "censored", sk="Vocabulary"),
       C("Complete the paragraph.", "Today, most people read the news online {0} it is quick and free. {1}, not everything online is true. {2}, you should always check the source {3} you don't share fake news.",
         ["because|as", "However", "Therefore", "so that"], "connectives", "because / However / Therefore / so that", sk=CO, d="H"),
       F("Practice: ___ he was tired, he finished the article. (contrast; one word)", "Although", "", "Although", sk=CO),
       F("Practice: I took a photo ___ I could remember the moment. (purpose: two words)", "so that", "", "so that", sk=CO),
       # Advanced
       F("Write one sentence with 'although' about how you get the news.", "/\\balthough\\b/i", "Although …", "Although I like newspapers, I usually read the news on my phone.", sk=CO, d="H",
         ans="Although I like newspapers, I usually read the news on my phone"),
       F("Write two sentences. Start the second one with 'However,'.", "/[.!?]\\s*however,/i", "… . However, …", "I love reading. However, I don't have much free time.", sk=CO, d="H", ans="I love reading. However, I don't have much free time"),
       W("How do you and your family get the news? Write 3–4 sentences using four different connectives (because, so that, although, however, therefore …).",
         [("uses four connectives", "(\\b(because|so that|although|however|therefore|as|so)\\b[\\s\\S]*){4}"), ("talks about news", "news|newspaper|online|tv|phone|radio|website")],
         "My parents watch the news on TV because they like the pictures. I read news on my phone so that I can read it on the bus. Although my grandpa still buys a newspaper, he often can't find his glasses. However, he never misses the sports page!",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I stayed at home ___ I was ill. (reason)", "because|as", "", "because", sk=CO),
       F("Review: It was cold. ___, we went swimming. (contrast)", "However", "", "However", sk=CO),
       MC("Review: which sentence is correct?", "News was carved in stone so that everyone could read it.", ["News was carved in stone so everyone that could read it.", "News was carved in stone however everyone could read it."], o="O2", skill=CO, reason="so that = purpose."),
       ]
P82 += [F("Practice: The shop was closed. ___, we went home. (result)", "Therefore", "", "Therefore", sk=CO), F("Practice: I like the radio ___ I can listen while I cook. (reason)", "because|as", "", "because", sk=CO)]
BANK_82 = {"r": P82[0:7], "p": P82[7:18] + P82[24:], "a": P82[18:21], "m": P82[21:24]}

# ================================================================== 8.3 real or fake (Track 60, light)
T60 = L("Track 60 · A cat curfew?", "Two people discuss a news story about keeping cats indoors in Australia.", "cup:ge7/track60",
        [{"e": "🐈", "t": "Cats"}, {"e": "🇦🇺", "t": "Australia"}, {"e": "🗞️", "t": "The story"}])
L83 = lis([MC("Listen to Track 60. What is the story about?", "keeping cats indoors in Australia", ["cats on a ship", "a cat that can talk"], o="O3", skill=LI, reason="this story about a cat curfew in Australia"),
           MC("Listen again. What does the first person think?", "it can't be true", ["it must be true", "it's a great idea"], o="O3", skill=LI, reason="I don't think it's real. It can't be true."),
           MC("Listen again. Why does the second person think it might be true?", "cats attack birds and small animals", ["cats are dangerous to people", "cats are too noisy"], o="O3", skill=LI, reason="If they've got a problem with cats attacking birds and small animals."),
           MC("Listen again. Where did the story appear?", "in the Sydney Morning Herald", ["on TV", "on a social media post"], o="O3", skill=LI, reason="it's a story that appeared in the Sydney Morning Herald"),
           MC("Listen again. Do the two people agree?", "no", ["yes, completely", "yes, in the end"], o="O3", skill=LI, reason="It sounds strange to me. You can't believe everything you read.")], T60)
P83 = [F("It's on many reliable websites, so it ___ be true. (sure: yes)", "must", "", "must", sk=DE), F("Slides instead of stairs? That ___ be true! (sure: no)", "can't|cannot", "", "can't", sk=DE),
       F("I'm not sure. It ___ be a joke. (possible)", "might|could|may", "", "might", sk=DE), F("Type the word: not real; made to trick people.", "fake", "f…", "fake", sk="Vocabulary"),
       F("Find the mistake. Type the whole sentence correctly: “It mustn't be true – there's no evidence.” (you are sure it's not true)", "It can't be true – there's no evidence|It can't be true - there's no evidence|It can't be true. There's no evidence", "", "can't = sure it's not true", sk=DE, d="H"),
       F("React to this headline in one sentence: 'Dog learns to drive a bus.'", "/\\b(must|might|could|can'?t|cannot|sounds|believe|unlikely|true|fake)\\b/i", "That can't be true! …", "That can't be true – dogs can't drive!", sk=DE, d="H", ans="That can't be true – dogs can't drive!"),
       W("Write two short news headlines, one real and one fake. Then write 2 sentences reacting to them with must, might or can't.",
         [("uses must, might or can't", "\\b(must|might|could|can'?t|cannot)\\b"), ("explains why", "because|there's|it's|so|evidence|source")],
         "Real: Student plants 1,000 trees. Fake: Fish found living in a tree. The first story must be true because it's on the school website. The second one can't be true because fish need water!",
         words=24, sent=(3, 6), sk="Writing", d="VH")]
BANK_83 = {"r": L83[:3] + P83[:4], "p": L83[3:] + P83[4:]}

# ================================================================== 8.4 both / either / neither (Track 63)
T63 = L("Track 63 · Twins on social media", "A news programme tells the story of two girls who found each other online.", "cup:ge7/track63",
        [{"e": "👯", "t": "Two girls"}, {"e": "📱", "t": "Social media"}, {"e": "🎥", "t": "Video call"}])
L84 = lis([MC("Listen to Track 63. Where did Anaïs grow up?", "in Paris", ["in London", "in New Jersey"], o="O4", skill=LI, reason="Anaïs grew up in Paris"),
           MC("Listen again. Why did Anaïs go to London?", "to study fashion design", ["to visit her family", "to make a film"], o="O4", skill=LI, reason="Anaïs went to London to study fashion design."),
           MC("Listen again. What did a friend send Anaïs?", "a video link to a film", ["a photo of Samantha", "a newspaper article"], o="O4", skill=LI, reason="a friend sent her a video link to a film"),
           MC("Listen again. Where were both girls born?", "in Busan, South Korea", ["in Paris", "in New York"], o="O4", skill=LI, reason="in the same city, Busan, South Korea"),
           F("Listen again. How long did their first video conversation last? Type a number of hours.", "3|three", "", "The conversation lasted three hours.", sk=LI)], T63)
P84 = [F("Example: Both girls love science.\nNow you: ___ of them likes getting up early. (not one, not the other)", "Neither", "", "Neither", sk=QU),
       F("Has ___ of them been on TV? (one or the other)", "either", "", "either", sk=QU),
       F("They sent ___ messages every day. (two words: A to B, B to A)", "each other", "", "each other", sk=QU),
       F("Neither of them ___ cooked carrots. (like)", "likes", "", "neither + singular verb", (("like", "Neither of them takes a singular verb."),), sk=QU),
       F("___ of them are interested in science. (the two together)", "Both", "", "Both", sk=QU),
       F("They both ___ in Ha Noi. (live)", "live", "", "they both live", sk=QU),
       F("I don't know ___ of them. (not one, not the other – with not)", "either", "", "not + either", sk=QU),
       # Practice
       F("___ my parents are teachers. (the two together)", "Both", "", "Both", sk=QU),
       F("___ of my brothers can swim. (not one, not the other)", "Neither", "", "Neither", sk=QU),
       F("We help ___ with homework. (two words)", "each other", "", "each other", sk=QU),
       F("One word is too informal for a school essay. Type the whole sentence in formal English: “Neither of them like football.”", "Neither of them likes football", "", "In formal English: neither + singular verb.", sk=QU, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Both of they are twins.”", "Both of them are twins", "", "both of + them", sk=QU, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “They looked at each others.”", "They looked at each other", "", "each other (no s)", sk=QU, d="H"),
       F("Type the words: a message asking someone to be your friend online. (two words)", "friend request|a friend request", "f… r…", "friend request", sk="Vocabulary"),
       F("Type the word: exactly the same.", "identical", "i…", "identical", sk="Vocabulary"),
       C("Complete the story.", "{0} girls were born on the same day. {1} of them knew about the other. Then they found {2} on social media. Has {3} of them visited the other's town? Not yet!",
         ["Both", "Neither", "each other", "either"], "both / neither / each other / either", "Both / Neither / each other / either", sk=QU, d="H"),
       F("Practice: ___ of us were late. (the two together)", "Both", "", "Both", sk=QU),
       # Advanced
       F("Write one sentence about you and a friend with 'Both of us'.", "/\\bboth of us\\b/i", "Both of us …", "Both of us love drawing comics.", sk=QU, d="H", ans="Both of us love drawing comics"),
       F("Write one sentence with 'Neither of us'.", "/\\bneither of us \\w+s?\\b/i", "Neither of us …", "Neither of us likes spicy food.", sk=QU, d="H", ans="Neither of us likes spicy food"),
       W("Compare yourself with a friend or family member (3–4 sentences). Use both, neither and each other.",
         [("uses both", "\\bboth\\b"), ("uses neither", "\\bneither\\b"), ("uses each other", "\\beach other\\b")],
         "My cousin Tam and I are very similar. Both of us love football and comics. Neither of us likes getting up early. We help each other with homework every weekend.",
         words=26, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: ___ of them can come – they're both busy. (not one, not the other)", "Neither", "", "Neither", sk=QU),
       F("Review: The two teams played ___ last week. (two words)", "each other", "", "each other", sk=QU),
       MC("Review: which sentence is correct?", "Neither of them likes getting up early.", ["Neither of them like getting up early.", "Neither of them don't like getting up early."], o="O4", skill=QU, reason="neither + singular verb, no not."),
       ]
BANK_84 = {"r": L84[:2] + P84[0:5], "p": L84[2:] + P84[5:16], "a": P84[16:19], "m": P84[19:]}

# ================================================================== 8.5 complex noun phrases
P85 = [F("Example: A report was published recently. → A recently published report.\nNow you: A survey was published last week. → A survey ___ last week.", "published", "", "A survey published last week", sk=NP),
       F("Students ___ 20 schools took part. (preposition)", "from", "", "students from 20 schools", sk=NP),
       F("Teenagers ___ sleep less get lower marks.", "who", "", "who for people", sk=NP),
       F("More than half ___ the students use phones at night.", "of", "", "half of", sk=NP),
       F("64% is sixty-four ___ ___. (two words)", "per cent", "", "per cent", sk=NP),
       F("A ___ survey of 2,000 students (it lasted two years; write it with a hyphen)", "two-year", "", "a two-year survey", (("two-years", "No s in a compound adjective."),), sk=NP),
       F("Type the word: the usual or middle amount.", "average|an average", "a…", "average", sk="Vocabulary"),
       # Practice
       F("6.4% = six ___ four per cent. (type the word for '.')", "point", "", "six point four", sk=NP),
       F("A shop ___ sells phones is next to the bank.", "that|which", "", "a shop that sells phones", sk=NP),
       F("A ___-powered charger (it uses the sun)", "solar", "", "solar-powered", sk=NP),
       F("Find the mistake. Type the whole sentence correctly: “Researchers of Ha Noi University did the survey.”", "Researchers from Ha Noi University did the survey", "", "from", sk=NP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Students which sleep more do better.”", "Students who sleep more do better", "", "who for people", sk=NP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “a ten-years study”", "a ten-year study", "", "no s", sk=NP, d="H"),
       F("Type the word: a set of questions you ask many people.", "survey|a survey", "s…", "survey", sk="Vocabulary"),
       F("Type the word: say that something is not allowed.", "ban", "b…", "ban", sk="Vocabulary"),
       C("Complete the news report.", "A recently {0} survey by researchers {1} Hue University found that 70 per cent {2} students {3} live in cities walk less than 3,000 steps a day.",
         ["published", "from", "of", "who"], "complex noun phrases", "published / from / of / who", sk=NP, d="H"),
       F("Practice: The instructions ___ the back of the box are clear. (preposition)", "on", "", "the instructions on the back", sk=NP),
       F("Practice: 25% = twenty-five ___ ___. (two words)", "per cent", "", "per cent", sk=NP),
       # Advanced
       F("Join into one sentence with a complex noun phrase: 'There's an app. It helps students plan their homework.'", "/\\bapp (that|which) helps\\b|\\bhomework[- ]planning app\\b/i", "There's an app that …", "There's an app that helps students plan their homework.", sk=NP, d="H",
         ans="There's an app that helps students plan their homework"),
       F("Write one sentence with a percentage about your class (real or invented).", "/\\d+(\\.\\d+)?\\s*(%|per cent)/i", "… per cent of …", "About 80 per cent of my class walk to school.", sk=NP, d="H", ans="About 80 per cent of my class walk to school"),
       W("Write a short news report (3–4 sentences) about a survey in your school. Use two complex noun phrases and a percentage.",
         [("uses complex noun phrases", "\\b(recently \\w+ed|\\w+ (from|of|in) [A-Z]?\\w+|\\w+s? who \\w+|\\w+s? that \\w+)\\b"), ("uses a percentage", "\\d+\\s*(%|per cent)")],
         "A recently published survey of 300 students at our school asked about breakfast. Researchers from the Year 9 science club found that 35 per cent of students skip breakfast. Students who eat breakfast said they feel more awake in lessons.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: Students ___ live near school walk there. ", "who", "", "who", sk=NP),
       F("Review: 50% = fifty ___ ___.", "per cent", "", "per cent", sk=NP),
       MC("Review: which is a complex noun phrase?", "a recently published report", ["a report", "report recently publish"], o="O5", skill=NP, reason="adverb + past participle + noun."),
       ]
P85 += [F("Practice: Researchers ___ three countries worked together. (preposition)", "from", "", "from", sk=NP), F("Practice: Children ___ read every day write better. ", "who", "", "who", sk=NP)]
BANK_85 = {"r": P85[0:7], "p": P85[7:18] + P85[24:], "a": P85[18:21], "m": P85[21:24]}

# ================================================================== 8.6 past continuous / past simple
P86 = [F("Example: She was walking when the fog came.\nNow you: She was walking down the mountain when the fog ___. (come)", "came", "", "short action → past simple", sk=PC),
       F("While the rescuers ___, they heard a whistle. (search)", "were searching", "", "while + past continuous", sk=PC),
       F("It ___ dark, and she was cold. (get)", "was getting", "", "setting the scene", sk=PC),
       F("They ___ her at 8 p.m. (find)", "found", "", "a short finished action", sk=PC),
       F("She slipped while she ___ a photo. (take)", "was taking", "", "while + past continuous", sk=PC),
       F("What ___ you doing when the phone rang?", "were", "", "were you doing", sk=PC),
       F("Type the word: save someone from danger.", "rescue", "r…", "rescue", sk="Vocabulary"),
       # Practice
       F("I ___ TV when the lights went out. (watch)", "was watching", "", "was watching", sk=PC),
       F("We were playing football when it ___ to rain. (start)", "started", "", "started", sk=PC),
       F("The sun ___ and the birds were singing. (shine)", "was shining", "", "setting the scene", sk=PC),
       F("Find the mistake. Type the whole sentence correctly: “I was walk home when I saw the accident.”", "I was walking home when I saw the accident", "", "was + -ing", sk=PC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “While I cooked, the phone was ringing.”", "While I was cooking, the phone rang", "", "longer action: past continuous; interruption: past simple", sk=PC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “They was waiting for the bus.”", "They were waiting for the bus", "", "they were", sk=PC, d="H"),
       F("Type the word: thick cloud close to the ground.", "fog", "f…", "fog", sk="Vocabulary"),
       F("Type the word: happy because something bad didn't happen.", "relieved", "r…", "relieved", sk="Vocabulary"),
       C("Complete the report.", "Nam {0} (swim) in the sea when a big wave {1} (hit) him. A lifeguard {2} (watch) from the beach, and she {3} (run) into the water.",
         ["was swimming", "hit", "was watching", "ran"], "past continuous / past simple", "was swimming / hit / was watching / ran", sk=PC, d="H"),
       F("Practice: While we ___ dinner, the doorbell rang. (eat)", "were eating", "", "were eating", sk=PC),
       F("Practice: He ___ his arm when he fell off his bike. (break)", "broke", "", "broke", sk=PC),
       # Advanced
       F("Write one sentence about what you were doing at 8 o'clock last night.", "/\\b(was|were)\\s+\\w+ing\\b/i", "At 8 o'clock last night, I was …", "At 8 o'clock last night, I was doing my homework.", sk=PC, d="H",
         ans="At 8 o'clock last night, I was doing my homework"),
       F("Write one sentence with 'when': a longer action interrupted by a shorter one.", "/\\b(was|were)\\s+\\w+ing\\b.*\\bwhen\\b|\\bwhen\\b.*\\b(was|were)\\s+\\w+ing\\b/i", "I was … when …", "I was walking to school when I found a wallet.", sk=PC, d="H",
         ans="I was walking to school when I found a wallet"),
       W("Write 3–4 sentences about something surprising that happened to you. Set the scene with the past continuous and tell the events with the past simple.",
         [("uses the past continuous", "\\b(was|were)\\s+\\w+ing\\b"), ("uses the past simple for events", "\\b(\\w+ed|saw|heard|fell|found|ran|came|went|took|got|broke|began|started)\\b")],
         "Last summer, I was swimming in the lake with my cousins. The sun was shining and everyone was laughing. Suddenly, a big fish jumped out of the water right in front of me. I screamed and swam back to the shore!",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I ___ when you called. (sleep)", "was sleeping", "", "was sleeping", sk=PC),
       F("Review: The rescue team ___ her quickly. (find)", "found", "", "found", sk=PC),
       MC("Review: which sentence is correct?", "She was walking home when it started to rain.", ["She walked home when it was starting rain.", "She was walk home when it started to rain."], o="O6", skill=PC, reason="past continuous + when + past simple."),
       ]
P86 += [F("Practice: It ___ heavily when we left. (snow)", "was snowing", "", "was snowing", sk=PC), F("Practice: While she was reading, she ___ asleep. (fall)", "fell", "", "fell", sk=PC)]
BANK_86 = {"r": P86[0:7], "p": P86[7:18] + P86[24:], "a": P86[18:21], "m": P86[21:24]}

# ================================================================== 8.7 newspaper report (light)
P87 = [F("A girl had a lucky ___ yesterday.", "escape", "", "a lucky escape", sk=NR), F("She ___ along the river when she fell in. (walk)", "was walking", "", "past continuous sets the scene", sk=NR),
       F("'I was terrified,' she ___.", "said", "", "said", sk=NR), F("Type the word: a person who saw an event happen.", "eyewitness|an eyewitness", "e…", "eyewitness", sk="Vocabulary"),
       MC("What should the first sentence of a news report do?", "give a short summary of the story", ["ask the reader a question", "describe the weather"], o="O7", skill=NR, reason="The first sentence summarises the story."),
       MC("Which is the best headline?", "Boy rescued from river", ["A day in Hue", "Something happened on Tuesday afternoon near some water"], o="O7", skill=NR, reason="short and clear"),
       F("Find the mistake. Type the whole sentence correctly: “He was ride his bike when a dog ran out.”", "He was riding his bike when a dog ran out", "", "was + -ing", sk=NR, d="H"),
       F("Write a summary sentence for a news report about a rescue.", "/\\b(rescued|saved|lucky escape|helped)\\b/i", "A … had a lucky escape …", "A ten-year-old girl was rescued from a flooded street in Can Tho on Monday.", sk=NR, d="H",
         ans="A ten-year-old girl was rescued from a flooded street in Can Tho on Monday")]
BANK_87 = {"r": P87[:7], "p": P87[7:]}

# ================================================================== 8.9 autobiography (Track 65, light)
T65 = L("Track 65 · The first video call", "You will hear part of an autobiography. Two sisters see each other on a screen for the first time.", "cup:ge7/track65",
        [{"e": "📖", "t": "Autobiography"}, {"e": "💻", "t": "A screen"}, {"e": "😃", "t": "Feelings"}])
L89 = lis([MC("Listen to Track 65. What does the writer see on the screen?", "a girl who looks exactly like her", ["her mother", "a famous actor"], o="O9", skill=LI, reason="It was me … we look so identical."),
           MC("Listen again. How did the first minutes of the call feel?", "like floating on a cloud", ["boring", "very scary"], o="O9", skill=LI, reason="I felt like I was floating on a cloud"),
           MC("Listen again. In which language did she answer the first question?", "French", ["English", "Korean"], o="O9", skill=LI, reason="I answered in French!")], T65)
P89 = [F("My hands ___ as I opened the envelope. (tremble)", "were trembling", "", "were trembling", sk=SF), F("I felt ___ I was flying.", "like", "", "felt like", sk=SF),
       F("I couldn't ___ it! (believe)", "believe", "", "couldn't believe", sk=SF), F("Type the word: very excited and happy.", "thrilled", "t…", "thrilled", sk="Vocabulary"),
       W("Write 3–4 sentences about a big moment in your life. Describe your feelings with a body reaction, a comparison with 'like' and a short exclamation.",
         [("describes a body reaction or feeling", "trembling|shaking|heart was|thrilled|nervous|excited|couldn't believe|tears|smiled|jumped"), ("uses a comparison with like", "\\blike\\b"), ("uses an exclamation", "!")],
         "When I heard my name at the prize-giving, my heart was beating fast. I walked to the stage, and I felt like everyone was looking at me. My hands were shaking when I took the medal. I couldn't believe it!",
         words=28, sent=(3, 6), sk="Writing", d="VH")]
BANK_89 = {"r": L89 + P89[:4], "p": P89[4:]}

BANK = {"8.1": BANK_81, "8.2": BANK_82, "8.3": BANK_83, "8.4": BANK_84, "8.5": BANK_85, "8.6": BANK_86, "8.7": BANK_87, "8.9": BANK_89}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 7, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "8.1": R("Editor's letter", "Read about a school magazine and notice the present perfect.", "Lesson 8.1 (LB pp. 174–175)", "The editor tells readers what's in the new issue.",
             [["latest", "newest"], ["tournament", "a competition with many games"], ["interview", "ask someone questions"], ["solve", "find the answer"]],
             "As you read, find what each student has done.",
             MC("What is the letter about?", "what is in the new issue of the school magazine", ["how to become an editor", "a school trip"], o="O1", skill=RD, reason="Paragraph 1."),
             [ev(MC("What happened at the school party?", "music, games and a big cake", ["a football match", "a science fair"], o="O1", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about sport?", 3, 5, "Paragraph 3."),
              ev(MC("How many teachers were interviewed?", "ten", ["two", "thirty"], o="O1", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What are the crossword clues about?", "the teachers", ["animals", "history"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “Lan has just ___ her report”. Type the past participle.", "finished", "", "has just finished", sk=PP),
              F("Paragraph 4: “We've ___ ten teachers”. Type the past participle.", "interviewed", "", "have interviewed", sk=PP)],
             W2("Read to write: write two sentences for the next issue about something that has just happened at your school.", [("uses the present perfect", "\\b(have|has|'ve|'s)\\s+(just\\s+)?\\w+"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Our class has just planted ten trees in the school garden. We've also started a recycling club.")),
    "8.2": R("Information text", "Learn about the history of news and notice connectives.", "Lesson 8.2 (LB pp. 176–177)", "News has a very long history.",
             [["public", "for everyone"], ["court", "a place where judges decide if someone is guilty"], ["control", "decide what happens"], ["exist", "be real; be there"]],
             "As you read, put the kinds of news in order from oldest to newest.",
             MC("What is the main idea?", "the way people get news has changed over time", ["newspapers are expensive", "Rome had the best news"], o="O2", skill=RD, reason="From stone to phones."),
             [ev(MC("What kind of news was carved into stone?", "births, deaths and court results", ["sports results", "the weather"], o="O2", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about the 1500s?", 2, 5, "Paragraph 2."),
              ev(MC("How did news spread in Venice?", "people told each other", ["on the radio", "in printed books"], o="O2", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("When was the first daily newspaper in English printed?", "1702", ["1609", "1500"], o="O2", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 1: “put up in public places ___ ___ everyone could read it”. Type the two-word connective.", "so that", "", "so that", sk=CO),
              F("Paragraph 3: “___, they mostly contained news from other countries.” Type the connective.", "Therefore", "", "Therefore", sk=CO)],
             W2("Read to write: how do you get the news? Answer in 2–3 sentences with two connectives.", [("uses connectives", "(\\b(because|so that|although|however|therefore|as)\\b[\\s\\S]*){2}"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I watch the news on TV because I like the pictures. However, I sometimes read news on my phone.")),
    "8.3": R("Two news stories", "Decide which story is real and notice must, might and can't.", "Lesson 8.3 (LB pp. 178–179)", "One of these stories is true. One is fake.",
             [["railway", "a system of trains and tracks"], ["passenger", "a person travelling on a train or bus"], ["bounce", "jump up and down"], ["reliable", "you can trust it"]],
             "As you read, decide which story you believe.",
             MC("What is the purpose of the text?", "to test whether readers can spot fake news", ["to sell train tickets", "to advertise trampolines"], o="O3", skill=RD, reason="Real or fake?"),
             [ev(MC("Who was the station kept open for?", "one schoolgirl", ["a teacher", "tourists"], o="O3", skill=RD, reason="Story 1."), 1),
              EVQ("Which paragraph gives readers' reactions?", 3, 4, "Paragraph 3."),
              ev(MC("What does one reader think Story 2 might be?", "an April Fool's joke", ["a real report", "an advert"], o="O3", skill=DE, reason="Paragraph 3."), 3),
              ev(MC("What should you do before you share a story?", "check the source and look for evidence", ["share it quickly", "ask a teacher"], o="O3", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 3: “Story 1 ___ be true”. Type the modal (sure: yes).", "must", "", "must", sk=DE),
              F("Paragraph 3: “Story 2 ___ be true!” Type the modal (sure: no).", "can't", "", "can't", sk=DE)],
             W2("Read to write: give your opinion about Story 2 in 2–3 sentences with must, might or can't.", [("uses must, might or can't", "\\b(must|might|could|can'?t)\\b"), ("gives a reason", "because|so|how|there's")],
                "Story 2 can't be true because nobody could carry a bag on a trampoline. It might be a joke.")),
    "8.4": R("Online newspaper", "Read a human interest story and notice both, neither and each other.", "Lesson 8.4 (LB pp. 180–181)", "Two girls with the same name became friends.",
             [["opposite", "at the other end"], ["final", "the last part of a competition"], ["astronomy", "the study of stars and planets"], ["team", "a group working together"]],
             "As you read, find three things the girls have in common.",
             MC("Why did this story make the news?", "two strangers with the same name found they had a lot in common", ["a girl won a big prize", "a school closed"], o="O4", skill=RD, reason="Paragraph 1."),
             [ev(MC("What competition did they enter?", "an online science competition", ["a singing contest", "a football tournament"], o="O4", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph lists what they have in common?", 3, 4, "Paragraph 3."),
              ev(MC("How often do they video-call?", "every week", ["every day", "once a month"], o="O4", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What do neither of them like?", "spicy food", ["astronomy", "science"], o="O4", skill=QU, reason="Paragraph 3."), 3)],
             [F("Paragraph 3: “___ of them were born on 4th March”. Type the word.", "Both", "", "Both", sk=QU),
              F("Paragraph 4: “they have video-called ___ ___ every week”. Type the two words.", "each other", "", "each other", sk=QU)],
             W2("Read to write: write two sentences about something you and a friend both like or neither of you likes.", [("uses both or neither", "\\b(both|neither)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "My friend Nam and I both love comics. Neither of us likes horror films.")),
    "8.5": R("Newspaper article", "Understand facts and figures and notice complex noun phrases.", "Lesson 8.5 (LB pp. 182–183)", "A survey looked at teenagers' sleep and phones.",
             [["recommend", "say that something is a good idea"], ["bedtime", "the time you go to bed"], ["marks", "scores in a test"], ["planning", "preparing to do something"]],
             "As you read, find three numbers and what they mean.",
             MC("What is the article about?", "a survey about phones and sleep", ["a new phone", "a sleep competition"], o="O5", skill=RD, reason="Paragraph 1."),
             [ev(MC("How many schools did the students come from?", "20", ["2,000", "64"], o="O5", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph says what happened when students stopped using phones?", 3, 4, "Paragraph 3."),
              ev(MC("What are some schools planning?", "a 'phone-free evening' week", ["a ban on homework", "a sleep test"], o="O5", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("How much less than doctors recommend does the average student sleep?", "almost two hours", ["40 minutes", "7.2 hours"], o="O5", skill=RD, reason="Paragraph 2."), 2)],
             [F("Paragraph 1: “A recently ___ survey”. Type the past participle.", "published", "", "a recently published survey", sk=NP),
              F("Paragraph 3: “Students ___ stopped using phones”. Type the missing word.", "who", "", "students who …", sk=NP)],
             W2("Read to write: do you agree with a phone-free evening week? Answer in 2–3 sentences.", [("gives an opinion", "i think|i agree|i don't|in my opinion|good idea|bad idea"), ("gives a reason", "because|so|as")],
                "I think it's a good idea because I sleep badly after using my phone. But I would miss my friends.")),
    "8.6": R("Newspaper report", "Read about a rescue and notice the past continuous and past simple.", "Lesson 8.6 (LB pp. 184–185)", "A girl got lost in fog in the mountains.",
             [["disappear", "go out of sight"], ["signal", "the connection that lets a phone work"], ["area", "a part of a place"], ["torch", "a small light you carry"]],
             "As you read, find what Mai Anh did to help herself.",
             MC("Why is the title 'Saved by a whistle'?", "the rescuers heard her whistle and found her", ["she won a whistle", "a dog had a whistle"], o="O6", skill=RD, reason="Paragraph 4."),
             [ev(MC("What happened while she was taking a photo?", "her group disappeared", ["she dropped her phone", "it started to snow"], o="O6", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph tells you how she got hurt?", 3, 5, "Paragraph 3."),
              ev(MC("How long was she blowing the whistle?", "for two hours", ["for ten minutes", "all night"], o="O6", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What is implied about Mai Anh's mistake?", "she shouldn't have left her group", ["she should have taken more food", "she should have run"], o="O6", skill=RD, reason="Paragraph 5: never leave your group."), 5)],
             [F("Paragraph 2: “Mai Anh was ___ down from a mountain”. Type the -ing form.", "walking", "", "was walking", sk=PC),
              F("Paragraph 4: “While the rescue team ___ searching”. Type the missing word.", "were", "", "were searching", sk=PC)],
             W2("Read to write: write what Mai Anh says to a reporter, using the past continuous and past simple.", [("uses the past continuous", "\\b(was|were)\\s+\\w+ing\\b"), ("uses quotation marks or the past simple", "['‘\"“]|\\b\\w+ed\\b|saw|heard|fell")],
                "'I was taking a photo when the fog came down. I was really scared,' Mai Anh said.")),
    "8.7": R("Newspaper report (model)", "See how a news report is organised.", "Lesson 8.7 (LB pp. 186–187)", "A fisherman saves a boy from a river.",
             [["swerve", "change direction suddenly"], ["mend", "repair"], ["row", "move a boat with oars"], ["hero", "a brave person who helps others"]],
             "As you read, answer the 5 Ws: Who? What? When? Where? Why?",
             MC("What is the purpose of the report?", "to tell readers clearly what happened", ["to sell boats", "to give advice about bikes"], o="O7", skill=RD, reason="It's a news report."),
             [ev(MC("What does the first paragraph do?", "summarises the whole story", ["describes the weather", "gives a quote"], o="O7", skill=NR, reason="Paragraph 1."), 1),
              EVQ("Which paragraph tells us what Mr Son was doing?", 3, 5, "Paragraph 3."),
              ev(MC("Where did the ambulance take Bao?", "to hospital", ["home", "to school"], o="O7", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Who is quoted at the end?", "Bao's mother", ["Bao", "the ambulance driver"], o="O7", skill=NR, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Bao was ___ his bike”. Type the -ing form.", "riding", "", "was riding", sk=NR),
              F("Paragraph 1: “had a lucky ___”. Type the noun.", "escape", "", "a lucky escape", sk=NR)],
             W2("Read to write: write a different headline and a one-sentence summary for this story.", [("a headline", "rescued|saved|hero|fisherman|boy"), ("a summary with when or where", "tuesday|hue|river|yesterday")],
                "Fisherman saves boy from river. A fisherman rescued a twelve-year-old boy from the Perfume River on Tuesday.", words=12, sent=(2, 3))),
    "8.9": R("Autobiography (Camday)", "Read about a big moment and notice how feelings are described.", "Lesson 8.9 Autobiography (LB pp. 190–192)", "A child's story is printed in a newspaper.",
             [["stall", "a table where things are sold in a market"], ["copy", "one example of a newspaper"], ["underneath", "under"], ["aloud", "in a voice others can hear"]],
             "As you read, notice how the writer feels at each moment.",
             MC("What is the main event in the text?", "the writer's story is printed in a newspaper", ["the writer gets a new job", "Grandma opens a shop"], o="O9", skill=RD, reason="Paragraph 3."),
             [ev(MC("How did the writer feel while waiting?", "tried to forget about it", ["very excited every day", "angry"], o="O9", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes opening the envelope?", 3, 5, "Paragraph 3."),
              ev(MC("What did Mum do?", "phoned Grandma", ["read it aloud", "bought ten copies"], o="O9", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Why was it the best day of the writer's life?", "the story was published and the family was proud", ["it was a holiday", "they got money"], o="O9", skill=RD, reason="Paragraphs 3–5."), 5)],
             [F("Paragraph 3: “My hands were ___”. Type the -ing form.", "trembling", "", "were trembling", sk=SF),
              F("Paragraph 4: “I felt ___ I was floating”. Type the missing word.", "like", "", "felt like", sk=SF)],
             W2("Read to write: write what Grandma says to a customer, in direct speech.", [("uses quotation marks", "['‘\"“]"), ("uses a reporting verb", "said|told|laughed|smiled|asked|cried")],
                "'Look! My granddaughter wrote this!' Grandma said proudly.", words=7, sent=(1, 3))),
}

STOPS = {
    "8.1": [K("O1", "In the opening text, what has Lan just finished?", "her report on the badminton tournament", "a crossword", "a party", "Lan … has just finished her report."),
            K("O1", "Which word means “the person in charge of a magazine”?", "editor", "issue", "feature", "editor."),
            K("O1", "We use just with the present perfect for …", "something that happened a very short time ago", "a finished time like yesterday", "the future", "I've just written a report."),
            K("O1", "I've ___ finished my article.", "just", "yet", "ago", "just."),
            K("O1", "She ___ written a report.", "has", "have", "is", "she has."),
            K("O1", "I ___ my story yesterday.", "finished", "have finished", "finish", "yesterday → past simple."),
            K("O1", "Which sentence is correct?", "I've just written a report.", "I've just wrote a report.", "I just have written it yesterday.", "have + past participle.")],
    "8.2": [K("O2", "In the opening text, where was news carved into stone?", "in Ancient Rome", "in Germany", "in London", "in Ancient Rome."),
            K("O2", "Which word means “happening every day”?", "daily", "censored", "handwritten", "daily."),
            K("O2", "Which connective shows a purpose?", "so that", "however", "although", "so that."),
            K("O2", "News was carved in stone ___ everyone could read it.", "so that", "because", "however", "purpose."),
            K("O2", "The government controlled the news. ___, there was no home news.", "Therefore", "However", "Although", "result."),
            K("O2", "I enjoy writing. ___, I don't want to be a journalist.", "However", "Therefore", "So that", "contrast."),
            K("O2", "Which sentence is correct?", "Although I like news, I don't buy newspapers.", "Although I like news. I don't buy newspapers.", "However I like news, I don't buy newspapers.", "Although + clause, clause.")],
    "8.3": [K("O3", "In the opening text, who used the station in Japan?", "one schoolgirl", "many tourists", "a train driver", "just for one passenger – a schoolgirl."),
            K("O3", "Which word means “not real; made to trick people”?", "fake", "source", "evidence", "fake."),
            K("O3", "We use can't when …", "we are sure something is not true", "something is possible", "we are sure it is true", "It can't be true!"),
            K("O3", "It's on many reliable websites, so it ___ be true.", "must", "can't", "might not", "must = sure."),
            K("O3", "Slides instead of stairs? That ___ be true!", "can't", "must", "might", "can't = sure not."),
            K("O3", "I'm not sure. It ___ be a joke.", "might", "must", "can't", "might = possible."),
            K("O3", "Which is a good reaction to a strange story?", "It sounds a bit unlikely to me.", "It must be true because it's strange.", "It can't be false.", "It sounds a bit unlikely.")],
    "8.4": [K("O4", "In the opening text, what do both girls love?", "astronomy", "spicy food", "football", "both love astronomy."),
            K("O4", "Which word means “exactly the same”?", "identical", "coincidence", "contact", "identical."),
            K("O4", "Neither of them means …", "not one and not the other", "the two together", "one or the other", "Neither of them likes …"),
            K("O4", "___ girls love science.", "Both", "Either", "Neither", "the two together."),
            K("O4", "___ of them likes getting up early.", "Neither", "Both", "Either", "not one, not the other."),
            K("O4", "They sent ___ messages every day.", "each other", "both", "either", "each other."),
            K("O4", "Which sentence is correct?", "Neither of them likes spicy food.", "Neither of they likes spicy food.", "Neither of them doesn't like spicy food.", "neither + singular verb.")],
    "8.5": [K("O5", "In the opening text, how many teenagers took part in the survey?", "2,000", "20", "64", "a survey of 2,000 teenagers."),
            K("O5", "Which word means “the usual or middle amount”?", "average", "survey", "policy", "average."),
            K("O5", "A complex noun phrase …", "gives a lot of information in a few words", "is always a question", "has no noun", "a recently published survey"),
            K("O5", "A ___ published survey has surprised parents.", "recently", "recent", "recentness", "adverb + past participle."),
            K("O5", "Students ___ 20 schools took part.", "from", "of", "at", "from."),
            K("O5", "Teenagers ___ sleep less get lower marks.", "who", "which", "where", "who for people."),
            K("O5", "How do we say 64%?", "sixty-four per cent", "sixty-four percents", "sixty-four percentage", "per cent.")],
    "8.6": [K("O6", "In the opening text, how did the rescuers find Mai Anh?", "they heard her whistle", "they saw her torch", "a dog found her", "one of them heard the whistle."),
            K("O6", "Which word means “save someone from danger”?", "rescue", "search", "slip", "rescue."),
            K("O6", "We use the past continuous …", "to set the scene and for longer actions", "for very short actions only", "for the future", "She was walking when …"),
            K("O6", "She ___ down the mountain when the fog came.", "was walking", "walked", "is walking", "longer action."),
            K("O6", "While the rescuers ___, they heard a whistle.", "were searching", "searched", "was searching", "while + past continuous."),
            K("O6", "They ___ her at 8 p.m.", "found", "were finding", "find", "short action."),
            K("O6", "Which sentence is correct?", "I was watching TV when the lights went out.", "I watched TV when the lights were going out.", "I was watch TV when the lights went out.", "past continuous + when + past simple.")],
    "8.7": [K("O7", "In the model report, where did Bao fall into the water?", "the Perfume River in Hue", "the sea", "a lake", "the Perfume River in Hue."),
            K("O7", "Which word means “a person who saw an event happen”?", "eyewitness", "reporter", "editor", "eyewitness."),
            K("O7", "The first sentence of a news report should …", "summarise the story", "ask a question", "give a quote", "a short summary."),
            K("O7", "A girl had a lucky ___ yesterday.", "escape", "escaping", "escapes", "a lucky escape."),
            K("O7", "She ___ along the river when she fell in.", "was walking", "walked", "walks", "past continuous."),
            K("O7", "'I was terrified,' she ___.", "said", "told", "say", "said."),
            K("O7", "Which is the best headline?", "Boy rescued from river", "A day near some water", "Tuesday afternoon", "short and clear.")],
    "8.9": [K("O9", "In the opening text, how old was the writer?", "twelve", "eight", "sixteen", "I was twelve."),
            K("O9", "Which word means “very excited and happy”?", "thrilled", "nervous", "trembling", "thrilled."),
            K("O9", "Writers describe strong feelings with …", "body reactions and comparisons", "only numbers", "long lists of facts", "My hands were trembling. I felt like …"),
            K("O9", "My hands ___ as I opened the envelope.", "were trembling", "trembled were", "trembles", "past continuous."),
            K("O9", "I felt ___ I was flying.", "like", "as", "so", "felt like."),
            K("O9", "I couldn't ___ it!", "believe", "belief", "believing", "couldn't believe."),
            K("O9", "Which line shows a strong feeling?", "I felt like I was floating above the table.", "I was twelve.", "Dad came into the kitchen.", "a comparison with like.")],
}

T59t = L("Track 59 · The summer issue", "Two students talk about what's in the summer issue of their magazine.", "cup:ge7/track59", [{"e": "📰", "t": "The magazine"}, {"e": "🏀", "t": "Sport"}])
T61t = L("Track 61 · Slides instead of stairs?", "Two people discuss a strange news story.", "cup:ge7/track61", [{"e": "🛝", "t": "Slides"}, {"e": "🏫", "t": "A school"}])
T62t = L("Track 62 · Real or fake?", "Two presenters give the answers about two news stories.", "cup:ge7/track62", [{"e": "🐈", "t": "Cats"}, {"e": "🛝", "t": "Slides"}])
T64t = L("Track 64 · Messages before the call", "Part of an autobiography: a girl writes about her first messages to a sister she has never met.", "cup:ge7/track64", [{"e": "💬", "t": "Messages"}, {"e": "⌨️", "t": "Typing"}])
LA1 = [MC("How old is the school this year?", "50 years old", ["10 years old", "100 years old"], reason="Our school is 50 years old this year"),
       MC("What is the school having built?", "a new science block", ["a new swimming pool", "a new library"], reason="We're having a new science block built"),
       MC("How did the school do in the basketball tournament?", "they came second", ["they won", "they came last"], reason="We didn't win but we came second."),
       C("Complete the summary. (2 marks)", "The girl has just finished a {0} for the puzzles page. The special feature is about holiday {1}.", ["crossword", "destinations"], "", "crossword / destinations", sk=LI)]
LA2 = [MC("Where is the school in the story?", "in Toronto", ["in Sydney", "in London"], reason="a school in Toronto has got slides instead of stairs"),
       MC("What does the man think of the idea?", "it's a good idea", ["it's dangerous", "it's boring"], reason="What a good idea!"),
       MC("What does the woman think?", "it sounds unlikely and isn't practical", ["it's a great idea", "it must be true"], reason="It sounds a bit unlikely to me. It's not very practical."),
       C("Complete the summary. (2 marks)", "The man says narrow, crowded {0} are more dangerous. The woman says, 'No, I don't {1} it.'", ["stairs", "believe"], "", "stairs / believe", sk=LI)]
LB1 = [MC("Which story is true?", "the cat story", ["the slides story", "neither story"], reason="This is a true story."),
       MC("Why should cat owners keep cats inside?", "to protect small mammals and birds", ["to keep cats warm", "because cats are noisy"], reason="to protect small mammals and birds"),
       MC("What problem would slides cause?", "students couldn't get to upper floors", ["slides are too slow", "slides are too expensive"], reason="how would students get to classrooms on upper floors if they only had slides?"),
       C("Complete the summary. (2 marks)", "The slides story is {0} news. However, a university in {1} has slides for students to go down.", ["fake", "Germany"], "", "fake / Germany", sk=LI)]
LB2 = [MC("Why was messaging the best first way to communicate?", "she felt protected and had time to think", ["it was cheaper", "she didn't have a camera"], reason="I wasn't self-conscious … I could think longer"),
       MC("What made messaging even more stressful for her?", "English was her second language", ["her phone was old", "she was very busy"], reason="English was my second language"),
       MC("What did she tell Samantha about her family?", "she was an only child", ["she had two brothers", "she lived with her grandmother"], reason="I told her I was an only child"),
       C("Complete the summary. (2 marks)", "She was in her final year of {0} school. She liked to go to bed {1}, so the time difference was not a problem.", ["design", "late"], "", "design / late", sk=LI)]
TXA = """The School That Grows Its Lunch
A primary school in Da Lat has turned its old car park into a vegetable garden – and now the students grow most of the vegetables for their own lunches.
The idea came from a Year 5 student, Phuong, who wrote a letter to the head teacher last year. 'We were throwing away so much food,' she said. 'I thought that if we grew it ourselves, we would care more.'
Although some parents were worried that the garden would take time away from lessons, the teachers use it for science and maths. Students measure how fast the plants grow and calculate how much they harvest.
Since the garden opened, food waste at the school has fallen by 60%. 'Both my children love working in the garden,' said one father. 'They've even started growing tomatoes at home!'"""
TXB = """Lost Dog Finds Its Way Home
A dog that went missing during a family holiday has walked more than 70 kilometres back to its home in Quang Ngai.
Vang, a four-year-old yellow dog, disappeared while the Tran family were visiting relatives in a nearby province. They searched for three days, but they couldn't find him. 'We were heartbroken,' said ten-year-old Hieu. 'We thought we would never see him again.'
Two weeks later, Hieu was having breakfast when he heard a scratching at the door. It was Vang – thin, dirty and very tired, but alive.
Nobody knows exactly how Vang found his way home. 'Dogs have an amazing sense of smell,' said a local vet. 'He might have followed familiar smells, or he might have remembered the road.'"""
RA = [MC("Where is the school?", "in Da Lat", ["in Ha Noi", "in Hue"], reason="A primary school in Da Lat"),
      MC("What was there before the garden?", "a car park", ["a playground", "a library"], reason="turned its old car park into a vegetable garden"),
      MC("Whose idea was the garden?", "a Year 5 student called Phuong", ["the head teacher", "a parent"], reason="The idea came from a Year 5 student, Phuong"),
      MC("Why were some parents worried?", "the garden might take time away from lessons", ["vegetables are expensive", "the children might get dirty"], reason="the garden would take time away from lessons"),
      F("By how much has food waste fallen? Type a percentage.", "60%|60 per cent|60|sixty per cent", "", "food waste … has fallen by 60%", sk=RD),
      F("In paragraph 3, 'it' in 'use it for science' refers to the ___. Type one word.", "garden", "", "the teachers use it (the garden)", sk=RD),
      C("Evidence (2 marks): did the school waste a lot of food before? Type yes or no, then copy the words that show it.", EV, ["yes", "/we were throwing away so much food/i || We were throwing away so much food"], "", "yes – “We were throwing away so much food”.", sk=RD),
      C("Evidence (2 marks): has the garden changed what happens at home? Type yes or no, then copy the words that show it.", EV, ["yes", "/they'?ve even started growing tomatoes at home/i || They've even started growing tomatoes at home"], "", "yes – “They've even started growing tomatoes at home”.", sk=RD)]
RB = [F("How far did the dog walk? More than ___ kilometres. Type a number.", "70|seventy", "", "more than 70 kilometres", sk=RD),
      MC("When did Vang disappear?", "while the family were visiting relatives", ["while the family were sleeping", "on the way to the vet"], reason="disappeared while the Tran family were visiting relatives"),
      F("How many days did the family search? Type a number.", "3|three", "", "They searched for three days", sk=RD),
      MC("What was Hieu doing when Vang came back?", "having breakfast", ["walking to school", "sleeping"], reason="Hieu was having breakfast when he heard a scratching at the door"),
      MC("What did Vang look like when he came home?", "thin, dirty and very tired", ["fat and happy", "clean and calm"], reason="thin, dirty and very tired, but alive"),
      MC("According to the vet, how might Vang have found his way?", "by following smells or remembering the road", ["by taking a bus", "by following other dogs"], reason="He might have followed familiar smells, or he might have remembered the road."),
      C("Evidence (2 marks): did the family expect to see Vang again? Type yes or no, then copy the words that show it.", EV, ["no", "/we thought we would never see him again/i || We thought we would never see him again"], "", "no – “We thought we would never see him again”.", sk=RD),
      C("Evidence (2 marks): does anyone know for sure how Vang got home? Type yes or no, then copy the words that show it.", EV, ["no", "/nobody knows exactly how vang found his way home/i || Nobody knows exactly how Vang found his way home"], "", "no – “Nobody knows exactly how Vang found his way home”.", sk=RD)]
GA = [F("Use of English: I've ___ finished my article. (a very short time ago)", "just", "", "just", sk=PP), F("Use of English: She ___ written two reports this term.", "has", "", "has", sk=PP),
      F("Use of English: It was carved in stone ___ ___ everyone could read it.", "so that", "", "so that", sk=CO), F("Use of English: I like writing. ___, I don't want to be a journalist.", "However", "", "However", sk=CO),
      F("Use of English: Slides instead of stairs? That ___ be true! (sure: no)", "can't|cannot", "", "can't", sk=DE), F("Use of English: ___ of them likes spicy food. (not one, not the other)", "Neither", "", "Neither", sk=QU),
      F("Use of English: Students ___ sleep more do better.", "who", "", "who", sk=NP), F("Use of English: She ___ down the hill when the fog came. (walk)", "was walking", "", "was walking", sk=PC),
      F("Use of English: My hands ___ trembling.", "were", "", "were", sk=SF),
      MC("Use of English: Choose the correct sentence.", "I finished it yesterday.", ["I have finished it yesterday.", "I've finish it yesterday."], reason="yesterday → past simple")]
GB = [F("Use of English: We ___ three tests this week. (have)", "'ve had|have had", "", "'ve had", sk=PP), F("Use of English: ___ you finished yet?", "Have", "", "Have", sk=PP),
      F("Use of English: ___ they were handwritten, there were few copies. (reason; starts with A)", "As", "", "As", sk=CO), F("Use of English: It was late. ___, we went home. (result)", "Therefore", "", "Therefore", sk=CO),
      F("Use of English: It's on many reliable websites, so it ___ be true.", "must", "", "must", sk=DE), F("Use of English: They sent ___ ___ messages. (A to B, B to A)", "each other", "", "each other", sk=QU),
      F("Use of English: A recently ___ survey surprised parents. (publish)", "published", "", "published", sk=NP), F("Use of English: While they ___, they heard a whistle. (search)", "were searching", "", "were searching", sk=PC),
      F("Use of English: I felt ___ I was flying.", "like", "", "like", sk=SF),
      MC("Use of English: Choose the correct sentence.", "Both of them are interested in science.", ["Both of they are interested in science.", "Both them is interested in science."], reason="both of them + plural verb")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about something that has just happened at your school. Use the present perfect with just.",
            [("the present perfect with just", "\\b(have|has|'ve|'s) just \\w+"), ("says what happened", "\\w+ed\\b|\\b(won|made|opened|built|started|finished|had|written|begun)\\b")],
            "Our class has just won the school quiz.", words=6, sent=(1, 1), o="O1", hint="Our class has just …")
    q28 = W("Q28 (2 marks). Write TWO sentences about a surprising event: one with the past continuous and one with the past simple.",
            [("the past continuous", "\\b(was|were)\\s+\\w+ing\\b"), ("the past simple", "\\b(\\w+ed|saw|heard|fell|found|ran|came|went|took|broke|began)\\b")],
            "I was walking home in the rain. Suddenly, a puppy ran out and followed me.", words=12, sent=(2, 2), o="O6", hint="I was …ing … · Suddenly, …")
    q29 = W("Q29 (6 marks). Write a newspaper report (80–100 words) about a dramatic rescue (real or invented). Include a headline, a summary sentence, the past continuous and past simple, and a quote.",
            [("Content: says who, what, where and when", "[A-Z][a-z]+[\\s\\S]*(yesterday|on \\w+day|morning|afternoon|evening|last)"), ("Content: describes the rescue", "rescued|saved|pulled|carried|found|helped"),
             ("Organisation: headline and summary sentence", "^[^\\n]{3,60}\\n|^[^.!?\\n]{3,60}[.!]\\s"), ("Organisation: includes a quote", "['‘\"“][^'’\"”]{6,}['’\"”]"),
             ("Language: past continuous to set the scene", "\\b(was|were)\\s+\\w+ing\\b"), ("Language: past simple for events", "\\b(\\w+ed|saw|heard|fell|found|ran|came|went|took|jumped)\\b")],
            "Girl saved from flooded street\nA ten-year-old girl had a lucky escape on Monday evening after heavy rain flooded her street in Can Tho.\nHoa was walking home from school when the water started rising quickly. She was trying to cross the road when the water knocked her over.\nA taxi driver, Mr Tuan, was waiting at the traffic lights when he saw her. 'I jumped out of my car and grabbed her arm,' he said. He carried her to a nearby shop.\n'We are so thankful,' said her mother.",
            words=70, sent=(5, 12), o="O7", hint="Headline · Summary · was …ing when … · '…,' he said.")
    return [q27, q28, q29]


TESTS = {8: (paper((T59t, LA1), (T61t, LA2), TXA, RA, GA, writing_set()), paper((T62t, LB1), (T64t, LB2), TXB, RB, GB, writing_set()))}
