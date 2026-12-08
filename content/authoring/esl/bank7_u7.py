# -*- coding: utf-8 -*-
"""Camday ESL Stage 7 · Unit 7 Success: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE7 recordings (Tracks 48–56); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

DJ, AP, AI, VI, VT = "Describing jobs", "Adjective + preposition", "Adjective + infinitive", "Verb + -ing", "Verb + infinitive"
QZ, PP, TS = "Answering quiz questions", "Writing a personal profile", "Telling a true story"

# ================================================================== 7.1 jobs (Track 48, light)
T48 = L("Track 48 · The comedy quiz", "A radio quiz: listen to five people at work and guess their jobs.", "cup:ge7/track48",
        [{"e": "📻", "t": "A radio quiz"}, {"e": "🦷", "t": "Job 1"}, {"e": "🍰", "t": "Job 4"}])
L71 = lis([MC("Listen to Track 48. What kind of programme is it?", "a comedy quiz show", ["the news", "a music programme"], o="O1", skill=LI, reason="our next round in The Comedy Quiz Show is about jobs"),
           MC("Listen again. What is the first person's job?", "dentist", ["doctor", "hairdresser"], o="O1", skill=LI, reason="Now open wide, this won't hurt."),
           MC("Listen again. Why is the customer in number 2 unhappy?", "she has hardly any hair left", ["the coffee is cold", "her car is broken"], o="O1", skill=LI, reason="But I've got hardly any hair left!"),
           F("Listen again. What is the dog's name in number 3? Type it.", "Brutus", "B…", "Brutus. He's a bit shy.", sk=LI),
           MC("Listen again. What mistake does the chef make?", "he uses salt instead of sugar", ["he burns the cake", "he forgets the eggs"], o="O1", skill=LI, reason="That was salt, not sugar!")], T48)
P71 = [F("A plumber is someone ___ repairs water pipes.", "who", "", "who for people", sk=DJ), F("My dad works ___ a bank. (a company)", "for", "", "works for", sk=DJ),
       F("My aunt works ___ a pharmacist. (a job)", "as", "", "works as", sk=DJ), F("Type the job: a person who designs buildings.", "architect|an architect", "a…", "architect", sk="Vocabulary"),
       F("Find the mistake. Type the whole sentence correctly: “A architect designs buildings.”", "An architect designs buildings", "", "an before a vowel sound", sk=DJ, d="H"),
       F("Describe a job in one sentence: A … is someone who …", "/\\bis (someone|a person) who\\b/i", "A vet is someone who …", "A vet is someone who looks after sick animals.", sk=DJ, d="H",
         ans="A vet is someone who looks after sick animals"),
       W("Which job would you like to do? Write 3–4 sentences: say what the person does, where they work and why you'd like it.",
         [("says what the person does", "\\bwho\\b|\\b(designs|repairs|helps|looks after|teaches|prepares|makes|cuts|flies)\\b"), ("says where they work", "\\bworks? (in|for|as)\\b|\\bin an? \\w+"), ("gives a reason", "because|so|as")],
         "I'd like to be an architect. An architect is someone who designs buildings. Architects usually work for a big company or in their own office. I'd like this job because I love drawing and maths.",
         words=26, sent=(3, 5), sk="Writing", d="VH")]
BANK_71 = {"r": L71[:3] + P71[:4], "p": L71[3:] + P71[4:]}

# ================================================================== 7.2 adjective + preposition
P72 = [F("Example: She's good at science.\nNow you: She's proud ___ her invention.", "of", "", "proud of", (("for", "proud of."),), sk=AP),
       F("Her parents were worried ___ the water shortage.", "about", "", "worried about", sk=AP),
       F("I'm interested ___ solar energy.", "in", "", "interested in", (("on", "interested in."),), sk=AP),
       F("He's keen ___ building robots.", "on", "", "keen on", sk=AP),
       F("She was responsible ___ the school garden.", "for", "", "responsible for", sk=AP),
       F("Mai is involved ___ the science club.", "in", "", "involved in", sk=AP),
       F("I'm nervous ___ speaking in front of the class.", "about", "", "nervous about", sk=AP),
       # Practice
       F("My brother is bad ___ maths.", "at", "", "bad at", sk=AP),
       F("Be kind ___ animals.", "to", "", "kind to", sk=AP),
       F("I'm tired ___ waiting.", "of", "", "tired of", sk=AP),
       F("Find the mistake. Type the whole sentence correctly: “I'm interested on science.”", "I'm interested in science|I am interested in science", "", "interested in", sk=AP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She's good in drawing.”", "She's good at drawing|She is good at drawing", "", "good at", sk=AP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “We were excited about go to the museum.”", "We were excited about going to the museum", "", "preposition + -ing", sk=AP, d="H"),
       F("Type the word: the first model of a new invention.", "prototype|a prototype", "p…", "prototype", sk="Vocabulary"),
       F("Type the word: a person who makes something new for the first time.", "inventor|an inventor", "i…", "inventor", sk="Vocabulary"),
       C("Complete what Mai says.", "I've always been good {0} science, and I'm interested {1} solving problems. I was worried {2} my first prototype, but now I'm proud {3} my filter.",
         ["at", "in", "about", "of"], "adjective + preposition", "at / in / about / of", sk=AP, d="H"),
       F("Practice: She's afraid ___ spiders.", "of", "", "afraid of", sk=AP),
       F("Practice: He's similar ___ his brother.", "to", "", "similar to", sk=AP),
       # Advanced
       F("Write one true sentence about yourself with 'good at'.", "/\\bgood at\\s+\\w+/i", "I'm quite good at …", "I'm quite good at drawing.", sk=AP, d="H", ans="I'm quite good at drawing"),
       F("Write one sentence about something you are proud of.", "/\\bproud of\\b/i", "I'm proud of …", "I'm proud of my swimming certificate.", sk=AP, d="H", ans="I'm proud of my swimming certificate"),
       W("Write 3–4 true sentences about yourself. Use four different adjective + preposition pairs (good at, proud of, interested in, worried about …).",
         [("uses four adjective + preposition pairs", "(\\b(good|bad|proud|tired|full|afraid|interested|involved|worried|excited|nervous|keen|kind|responsible|similar)\\s+(at|of|in|about|on|to|for)\\b[\\s\\S]*){4}"), ("writes about yourself", "\\bI\\b|\\bI'm\\b")],
         "I'm good at science and interested in robots. I'm quite nervous about my exams next week. My family are proud of my swimming, and I'm keen on learning to dive.",
         words=26, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I'm excited ___ the school trip.", "about", "", "excited about", sk=AP),
       F("Review: The box was full ___ old books.", "of", "", "full of", sk=AP),
       MC("Review: which sentence is correct?", "She's interested in solving problems.", ["She's interested in solve problems.", "She's interested on solving problems."], o="O2", skill=AP, reason="interested in + -ing."),
       ]
P72 += [F("Practice: Who is responsible ___ the plants?", "for", "", "responsible for", sk=AP), F("Practice: I'm worried ___ my grandma.", "about", "", "worried about", sk=AP)]
BANK_72 = {"r": P72[0:7], "p": P72[7:18] + P72[24:], "a": P72[18:21], "m": P72[21:24]}

# ================================================================== 7.3 adjective + infinitive (Track 49)
T49 = L("Track 49 · An app that helps", "Four people with disabilities talk about a new app.", "cup:ge7/track49",
        [{"e": "♿", "t": "Speaker 1"}, {"e": "👓", "t": "Speaker 2"}, {"e": "🦮", "t": "Speaker 4"}])
L73 = lis([MC("Listen to Track 49. Why can't the first speaker get into some places?", "there are steps or the doors are too narrow", ["the places are too far", "they are always closed"], o="O3", skill=LI, reason="because there are steps, or because the doors are not wide enough"),
           MC("Listen again. What is embarrassing for the second speaker?", "asking someone to read the menu", ["eating in public", "asking for directions"], o="O3", skill=LI, reason="I have to ask somebody else to read it to me. And it's embarrassing to do that."),
           MC("Listen again. How can the second speaker read menus now?", "in Braille, with his fingers", ["with a big screen", "with his phone camera"], o="O3", skill=LI, reason="menus in Braille, so I can read them with my fingers"),
           MC("Listen again. Where does the third speaker like to go?", "to the theatre", ["to the cinema", "to football matches"], o="O3", skill=LI, reason="I love going to the theatre"),
           MC("Listen again. Why does the fourth speaker have a guide dog?", "he is blind", ["he lives alone", "he can't walk"], o="O3", skill=LI, reason="I have a guide dog because I'm blind.")], T49)
P73 = [F("Example: I was pleased to hear about the app.\nNow you: It's hard ___ read small print.", "to", "", "It's hard to …", sk=AI),
       F("Grandma was happy ___ learn something new.", "to", "", "happy to", sk=AI),
       F("It's embarrassing ___ ask for help every time.", "to", "", "It's embarrassing to …", sk=AI),
       F("I was surprised ___ see so many customers. (see → to + infinitive)", "to", "", "surprised to", sk=AI),
       F("Khoa was clever ___ come up with the idea.", "to", "", "clever to", sk=AI),
       F("It's useful ___ know which cafés have Wi-Fi.", "to", "", "It's useful to …", sk=AI),
       F("I'm sorry ___ hear that.", "to", "", "sorry to", sk=AI),
       # Practice
       F("It's easy ___ forget how hard new technology is.", "to", "", "It's easy to …", sk=AI),
       F("I'm ready ___ help. (help → to + infinitive)", "to", "", "ready to", sk=AI),
       F("We were sad ___ leave the party. (leave)", "to", "", "sad to", sk=AI),
       F("Find the mistake. Type the whole sentence correctly: “It's hard reading the menu.”", "It's hard to read the menu|It is hard to read the menu", "", "It's hard to + infinitive", sk=AI, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I was pleased for hear the news.”", "I was pleased to hear the news", "", "pleased to", sk=AI, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She was happy to helping me.”", "She was happy to help me", "", "to + base verb", sk=AI, d="H"),
       F("Type the word: a person who starts their own business.", "entrepreneur|an entrepreneur", "e…", "entrepreneur", sk="Vocabulary"),
       F("Type the words: think of an idea. (three words)", "come up with", "c… u… w…", "come up with", sk="Vocabulary"),
       C("Complete the review of the app.", "I was really pleased {0} find this app. It's often hard {1} know which places have steps, and it's embarrassing {2} ask. Now I'm happy {3} go out on my own.",
         ["to", "to", "to", "to"], "adjective + to", "to / to / to / to", sk=AI, d="H"),
       F("Practice: It's important ___ drink water. (drink)", "to", "", "It's important to …", sk=AI),
       # Advanced
       F("Write one sentence that starts It's hard to … about learning English.", "/^\\s*it'?s (hard|difficult) to \\w+/i", "It's hard to …", "It's hard to remember irregular verbs.", sk=AI, d="H", ans="It's hard to remember irregular verbs"),
       F("Write one sentence with 'I was surprised to …'.", "/\\bsurprised to \\w+/i", "I was surprised to …", "I was surprised to see my teacher at the cinema.", sk=AI, d="H", ans="I was surprised to see my teacher at the cinema"),
       W("Write 3–4 sentences about an app or invention that would help people in your town. Use three adjective + infinitive phrases (It's hard to …, I'd be happy to …).",
         [("uses three adjective + infinitive phrases", "(\\b(hard|easy|difficult|useful|important|embarrassing|pleased|happy|sorry|surprised|ready|clever|good|great|nice|sad)\\s+to\\s+\\w+[\\s\\S]*){3}"), ("explains who it helps", "help|people|students|old|elderly|everyone")],
         "In my town, it's hard to find a quiet place to study, and students need one. An app could show which libraries and cafés are quiet. It would be useful to see the opening times too. I'd be happy to test it!",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: It's nice ___ meet you.", "to", "", "nice to", sk=AI),
       F("Review: I was pleased ___ win. (win)", "to", "", "pleased to", sk=AI),
       MC("Review: which sentence is correct?", "It's hard to read the menu.", ["It's hard read the menu.", "It's hard for reading the menu."], o="O3", skill=AI, reason="It's + adjective + to + infinitive."),
       ]
BANK_73 = {"r": L73[:2] + P73[0:5], "p": L73[2:] + P73[5:16], "a": P73[16:19], "m": P73[19:]}

# ================================================================== 7.4 personality + verb + -ing (Track 52 + repeat)
T52 = L("Track 52 · What job would suit me?", "Five young people talk about their personalities and the jobs they might do.", "cup:ge7/track52",
        [{"e": "👩‍🏫", "t": "Speaker A"}, {"e": "🧑‍⚕️", "t": "Speaker B"}, {"e": "🚒", "t": "Speaker C"}])
L74 = lis([MC("Listen to Track 52. What kind of job does speaker A want?", "a job that involves working with young people", ["a job in an office", "a job outdoors with animals"], o="O4", skill=LI, reason="I'd like a job that involves working with young people."),
           MC("Listen again. What did speaker B's parents suggest?", "studying medicine", ["becoming a teacher", "starting a business"], o="O4", skill=LI, reason="My parents suggested going to university to study medicine."),
           MC("Listen again. Which job has speaker C considered?", "the emergency services", ["a hospital nurse", "a pilot"], o="O4", skill=LI, reason="I've considered joining the emergency services"),
           MC("Listen again. What can't speaker D stand?", "getting up early", ["working alone", "drawing"], o="O4", skill=LI, reason="I can't stand getting up early."),
           MC("Listen again. How does speaker E describe herself?", "determined and optimistic", ["shy and modest", "easy-going and lazy"], o="O4", skill=LI, reason="I'm quite determined and optimistic")], T52)
LR74 = REP("Track 52: talking about jobs and personality. Listen, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge7/track52-1", "I'd like a job that involves working with young people.", "Type the -ing form after involves.", "working", "w…", "involves working", ("👧", "Young people")),
            seg("cup:ge7/track52-2", "I'm quite patient and I don't mind explaining things to people.", "Type the -ing form after don't mind.", "explaining", "e…", "don't mind explaining", ("🗣️", "Explaining")),
            seg("cup:ge7/track52-3", "I'm not a morning person. I can't stand getting up early.", "Type the -ing form after can't stand.", "getting", "g…", "can't stand getting up", ("⏰", "Early mornings")),
            seg("cup:ge7/track52-4", "So I think I can keep on trying to get all my qualifications.", "Type the -ing form after keep on.", "trying", "t…", "keep on trying", ("📜", "Qualifications")),
            seg("cup:ge7/track52-5", "My parents suggested going to university to study medicine.", "Type the -ing form after suggested.", "going", "g…", "suggested going", ("🎓", "University"))], o="O4")
P74 = [F("Example: I enjoy helping people.\nNow you: I don't mind ___ things to people. (explain)", "explaining", "", "don't mind + -ing", (("to explain", "don't mind + -ing."),), sk=VI),
       F("I can't stand ___ up early. (get)", "getting", "", "can't stand + -ing", sk=VI),
       F("My parents suggested ___ medicine. (study)", "studying", "", "suggest + -ing", sk=VI),
       F("He keeps on ___ even when it's hard. (try)", "trying", "", "keep on + -ing", sk=VI),
       F("I can't imagine ___ in a hospital. (work)", "working", "", "imagine + -ing", sk=VI),
       F("She spends a lot of time ___. (draw)", "drawing", "", "spend time + -ing", sk=VI),
       F("Type the adjective: able to wait calmly.", "patient", "p…", "patient", sk="Vocabulary"),
       # Practice
       F("Do you fancy ___ to the cinema? (go)", "going", "", "fancy + -ing", sk=VI),
       F("He gave up ___ the piano last year. (play)", "playing", "", "give up + -ing", sk=VI),
       F("Have you finished ___ your homework? (do)", "doing", "", "finish + -ing", sk=VI),
       F("Find the mistake. Type the whole sentence correctly: “I enjoy to swim.”", "I enjoy swimming", "", "enjoy + -ing", sk=VI, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She doesn't mind help me.”", "She doesn't mind helping me|She does not mind helping me", "", "don't mind + -ing", sk=VI, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I can't stand wait in queues.”", "I can't stand waiting in queues|I cannot stand waiting in queues", "", "can't stand + -ing", sk=VI, d="H"),
       F("Type the adjective: happy to try new and exciting things.", "adventurous", "a…", "adventurous", sk="Vocabulary"),
       F("Type the adjective: enjoying being with other people.", "sociable", "s…", "sociable", sk="Vocabulary"),
       C("Complete the description.", "My sister is very organised. She enjoys {0} (plan) everything, and she doesn't mind {1} (get) up early. But she can't stand {2} (wait), and she avoids {3} (go) to crowded places.",
         ["planning", "getting", "waiting", "going"], "verb + -ing", "planning / getting / waiting / going", sk=VI, d="H"),
       F("Practice: I avoid ___ junk food. (eat)", "eating", "", "avoid + -ing", sk=VI),
       # Advanced
       F("Write one sentence about something you can't stand doing.", "/\\bcan'?t stand \\w+ing\\b/i", "I can't stand …", "I can't stand waiting for the bus in the rain.", sk=VI, d="H", ans="I can't stand waiting for the bus in the rain"),
       F("Write one sentence about a job you'd like and what it involves. Use involves + -ing.", "/\\binvolves? \\w+ing\\b/i", "I'd like a job that involves …", "I'd like a job that involves travelling to new places.", sk=VI, d="H",
         ans="I'd like a job that involves travelling to new places"),
       W("Describe your personality (3–4 sentences). Use two personality adjectives and three verbs + -ing (enjoy, don't mind, can't stand …).",
         [("uses personality adjectives", "patient|easy-going|adventurous|organised|hard-working|determined|sociable|decisive|independent|shy|modest|logical|calm|friendly|optimistic"), ("uses three verbs + -ing", "(\\b(enjoy|enjoys|mind|stand|fancy|imagine|suggest|consider|keep on|give up|finish|avoid|spend \\w+ \\w+|love|like|hate)\\s+\\w+ing\\b[\\s\\S]*){3}")],
         "I think I'm sociable and quite adventurous. I enjoy meeting new people, and I don't mind trying strange food. But I can't stand sitting still for a long time, so I'd like a job that involves travelling.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I enjoy ___ to music. (listen)", "listening", "", "enjoy + -ing", sk=VI),
       F("Review: Would you consider ___ abroad? (study)", "studying", "", "consider + -ing", sk=VI),
       MC("Review: which sentence is correct?", "I don't mind explaining it again.", ["I don't mind to explain it again.", "I don't mind explain it again."], o="O4", skill=VI, reason="don't mind + -ing."),
       ]
BANK_74 = {"r": L74[:2] + P74[0:5], "p": L74[2:] + [LR74] + P74[5:15], "a": P74[15:18], "m": P74[18:]}

# ================================================================== 7.5 verb + infinitive
P75 = [F("Example: I want to win.\nNow you: Vy decided ___ the championship. (enter)", "to enter", "", "decide + to", (("entering", "decide + to + infinitive."),), sk=VT),
       F("Her parents encouraged ___ chess. (her / play)", "her to play", "", "encourage + object + to", sk=VT),
       F("She never expected ___. (win)", "to win", "", "expect + to", sk=VT),
       F("Her teacher invited ___ the team. (her / join)", "her to join", "", "invite + object + to", sk=VT),
       F("I hope ___ a doctor one day. (become)", "to become", "", "hope + to", sk=VT),
       F("The coach advised ___ calm. (her / stay)", "her to stay", "", "advise + object + to", sk=VT),
       F("My parents allow ___ late at weekends. (me / stay up)", "me to stay up", "", "allow + object + to", sk=VT),
       # Practice
       F("We agreed ___ at the station. (meet)", "to meet", "", "agree + to", sk=VT),
       F("She is learning ___. (drive)", "to drive", "", "learn + to", sk=VT),
       F("My teacher asked ___ the window. (me / open)", "me to open", "", "ask + object + to", sk=VT),
       F("Find the mistake. Type the whole sentence correctly: “I want win the race.”", "I want to win the race", "", "want + to", sk=VT, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “My mum encouraged me playing chess.”", "My mum encouraged me to play chess", "", "encourage + object + to", sk=VT, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “They allowed to me go.”", "They allowed me to go", "", "allow + object + to", sk=VT, d="H"),
       F("Type the word: a person that others want to be like. (two words)", "role model|a role model", "r… m…", "role model", sk="Vocabulary"),
       F("Type the word: wanting very much to win.", "competitive", "c…", "competitive", sk="Vocabulary"),
       C("Complete Vy's story.", "My grandfather taught me {0} (play). My parents encouraged me {1} (join) the club. I didn't expect {2} (win), but now I plan {3} (teach) younger girls.",
         ["to play", "to join", "to win", "to teach"], "verb + to + infinitive", "to play / to join / to win / to teach", sk=VT, d="H"),
       F("Practice: He promised ___ me. (help)", "to help", "", "promise + to", sk=VT),
       F("Practice: The doctor told ___ more water. (me / drink)", "me to drink", "", "tell + object + to", sk=VT),
       # Advanced
       F("Write one sentence about something you hope to do in the future.", "/\\b(hope|plan|want|would like|'d like) to \\w+/i", "I hope to …", "I hope to visit Japan one day.", sk=VT, d="H", ans="I hope to visit Japan one day"),
       F("Write one sentence about what your family encourages you to do.", "/\\bencourages? (me|us) to \\w+/i", "My family encourages me to …", "My family encourages me to read every day.", sk=VT, d="H",
         ans="My family encourages me to read every day"),
       W("Who is your role model? Write 3–4 sentences. Say what they decided or managed to do, and how they inspire or encourage you to do something.",
         [("uses verb + to + infinitive", "\\b(decided|managed|wanted|hoped|planned|learned|learnt|agreed|expected) to \\w+"), ("uses verb + object + to", "\\b(inspires?|encourages?|helps?|invites?|allows?|asks?|advises?|teaches?|taught|told|tells) (me|us|him|her|them|people|girls|boys|students) to \\w+")],
         "My role model is my aunt. She decided to become a doctor when she was twelve, and she never gave up. She works in a small village hospital. She inspires me to study hard and help other people.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I'd like ___ Spanish. (learn)", "to learn", "", "would like + to", sk=VT),
       F("Review: Please remind ___ my book. (me / bring)", "me to bring", "", "remind + object + to", sk=VT),
       MC("Review: which sentence is correct?", "Her parents encouraged her to play.", ["Her parents encouraged her play.", "Her parents encouraged to her play."], o="O5", skill=VT, reason="encourage + object + to."),
       ]
P75 += [F("Practice: We plan ___ a party. (have)", "to have", "", "plan + to", sk=VT), F("Practice: My coach wants ___ harder. (me / train)", "me to train", "", "want + object + to", sk=VT)]
BANK_75 = {"r": P75[0:7], "p": P75[7:18] + P75[24:], "a": P75[18:21], "m": P75[21:24]}

# ================================================================== 7.6 personality quiz (Track 53, light)
T53 = L("Track 53 · It's all about you", "Maya asks Amir the first questions of a personality quiz.", "cup:ge7/track53",
        [{"e": "📝", "t": "The quiz"}, {"e": "⚽", "t": "Free time"}, {"e": "🍳", "t": "Cooking"}])
L76 = lis([MC("Listen to Track 53. What does Amir prefer?", "team sports", ["swimming alone", "running alone"], o="O6", skill=LI, reason="Oh, definitely team sports."),
           MC("Listen again. How much time does Amir spend on computer games?", "not much", ["three hours a day", "all weekend"], o="O6", skill=LI, reason="Not much really. It depends."),
           MC("Listen again. Why isn't Amir keen on making model cars?", "it takes too long", ["it's too expensive", "he's not good at it"], o="O6", skill=LI, reason="It takes too long."),
           F("Listen again. What has Amir's mum taught him to make? An ___. Type one word.", "omelette|omelet", "o…", "My mum has taught me to make an omelette.", sk=LI),
           MC("Listen again. Does Amir ever get bored?", "no, never", ["yes, often", "only at school"], o="O6", skill=LI, reason="I never get bored.")], T53)
P76 = [F("___ you enjoy playing team sports?", "Do", "", "Do you enjoy …?", sk=QZ), F("Are you good ___ explaining things?", "at", "", "good at", sk=QZ),
       F("___ you like to live in another country?", "Would", "", "Would you like to …?", sk=QZ), F("– Do you prefer working alone? – It ___. (sometimes yes, sometimes no)", "depends", "", "It depends.", sk=QZ),
       F("Find the mistake. Type the whole sentence correctly: “Do you mind to make decisions quickly?”", "Do you mind making decisions quickly", "", "mind + -ing", sk=QZ, d="H"),
       F("Answer the quiz question with a full sentence: Are you good at explaining things to other people?", "/\\b(yes|no|i suppose|it depends|not really|definitely|i think|i'?m)\\b/i", "Yes, I think so. I …", "Yes, I think so. I often help my friends with maths.", sk=QZ, d="H",
         ans="Yes, I think so. I often help my friends with maths"),
       W("Write three quiz questions for your classmates (Do you enjoy …? Are you good at …? Would you like to …?) and answer one of them yourself.",
         [("writes three questions", "(\\?[\\s\\S]*){3}"), ("uses quiz question forms", "do you|are you|would you|can you"), ("answers one", "yes|no|it depends|i suppose|definitely|not really")],
         "Do you enjoy reading comics? Are you good at remembering names? Would you like to travel to space? My answer: Yes, definitely! I'd love to see the Earth from space.",
         words=24, sent=(4, 6), sk="Writing", d="VH")]
BANK_76 = {"r": L76[:3] + P76[:4], "p": L76[3:] + P76[4:]}

# ================================================================== 7.7 personal profile (light)
P77 = [F("I'm ___ good at English. (to sound modest)", "quite", "", "quite", (("quiet", "quiet means not noisy; quite means fairly."),), sk=PP), F("I'm particularly interested ___ science.", "in", "", "interested in", sk=PP),
       F("I've studied English ___ I was six.", "since", "", "since", sk=PP), F("I'd like ___ medicine. (study)", "to study", "", "I'd like to", sk=PP),
       F("Type the word: something good you have done with effort.", "achievement|an achievement", "a…", "achievement", sk="Vocabulary"),
       MC("Which sentence sounds modest?", "I'm quite good at maths.", ["I'm the best at maths in the world.", "Maths is easy for me, everyone else is slow."], o="O7", skill=PP, reason="quite makes it modest."),
       F("Find the mistake. Type the whole sentence correctly: “I'm quiet good at drawing.”", "I'm quite good at drawing|I am quite good at drawing", "", "quite, not quiet", sk=PP, d="H"),
       F("Write one sentence about an ambition. Start with I'd like to …", "/^\\s*i'?d like to \\w+/i", "I'd like to …", "I'd like to study architecture.", sk=PP, d="H", ans="I'd like to study architecture")]
BANK_77 = {"r": P77[:7], "p": P77[7:]}

# ================================================================== 7.9 autobiography (Track 56, light)
T56 = L("Track 56 · A book that changed a life", "You will hear part of an autobiography. A boy finds a book in a school library.", "cup:ge7/track56",
        [{"e": "📖", "t": "Autobiography"}, {"e": "📚", "t": "A library book"}, {"e": "🌬️", "t": "Wind"}])
L79 = lis([MC("Listen to Track 56. What kind of book does the boy find?", "a science textbook about energy", ["a novel", "a dictionary"], o="O9", skill=LI, reason="a textbook from America called Using Energy"),
           MC("Listen again. What is on the cover of the book?", "a row of windmills", ["a ship", "a map of Africa"], o="O9", skill=LI, reason="The cover featured a long row of windmills"),
           MC("Listen again. What did the boys use to make as children?", "pinwheels from plastic bottles", ["kites from paper", "boats from wood"], o="O9", skill=LI, reason="We'd cut the sides into blades like a fan … A kids' toy.")], T56)
P79 = [F("Type the word: a book that someone writes about their own life.", "autobiography|an autobiography", "a…", "autobiography", sk="Vocabulary"), F("Every evening, Grandpa ___ me to the river. (take)", "took", "", "past simple", sk=TS),
       F("'Kick your legs,' Grandpa ___. (say)", "said", "", "said", sk=TS), F("I took a deep ___ and pushed off.", "breath", "", "breath (noun)", sk=TS),
       W("Write 3–4 sentences about a time you learned to do something difficult. Write in the first person and use direct speech.",
         [("uses the first person and the past", "\\b(I|my|me)\\b[\\s\\S]*\\b\\w+ed\\b|\\b(was|took|felt|said|went|tried|learned|learnt)\\b"), ("uses direct speech in quotation marks", "['‘\"“][^'’\"”]+['’\"”]")],
         "When I was nine, I couldn't ride a bike. My mum held the back of the seat. 'Don't look down,' she said. Suddenly I realised she had let go, and I was riding on my own!",
         words=28, sent=(3, 6), sk="Writing", d="VH")]
BANK_79 = {"r": L79 + P79[:4], "p": P79[4:]}

BANK = {"7.1": BANK_71, "7.2": BANK_72, "7.3": BANK_73, "7.4": BANK_74, "7.5": BANK_75, "7.6": BANK_76, "7.7": BANK_77, "7.9": BANK_79}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 7, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "7.1": R("School newsletter", "Read about parents' jobs and notice how jobs are described.", "Lesson 7.1 (LB pp. 152–153)", "Parents visited a school to talk about their jobs.",
             [["invite", "ask someone to come"], ["design", "draw plans for something"], ["patient", "a person a doctor or pharmacist looks after"], ["garage", "a place where cars are repaired"]],
             "As you read, find three jobs and what each person does.",
             MC("What is the newsletter about?", "parents talking about their jobs", ["a school trip", "a sports competition"], o="O1", skill=RD, reason="Paragraph 1."),
             [ev(MC("Who does Mr Binh work for?", "a big company", ["a hospital", "the school"], o="O1", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about a pharmacist?", 3, 5, "Paragraph 3."),
              ev(MC("Why did everyone get oil on their hands?", "Mr Tam showed them an engine", ["they painted a wall", "they cooked lunch"], o="O1", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Which was the second most popular job?", "vet", ["architect", "mechanic"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “Ms Thu works ___ a pharmacist”. Type the missing word.", "as", "", "works as", sk=DJ),
              F("Paragraph 2: “He works ___ a big company”. Type the missing word.", "for", "", "works for", sk=DJ)],
             W2("Read to write: which of the three jobs would you choose? Explain in 2–3 sentences.", [("names a job", "architect|pharmacist|mechanic"), ("gives a reason", "because|so|as")],
                "I would choose the architect's job because I love drawing. I'd like to design a new school.")),
    "7.2": R("Science magazine", "Read about a young inventor and notice adjectives with prepositions.", "Lesson 7.2 (LB pp. 154–155)", "A girl found a way to give her school clean water.",
             [["province", "a large area of a country"], ["litre", "a measure of liquid"], ["solution", "a way to solve a problem"], ["fail", "not succeed"]],
             "As you read, find out why Mai's first prototype didn't stop her.",
             MC("What is the main idea of the article?", "a girl invented a filter to give her school clean water", ["a school built a new roof", "a teacher won a science prize"], o="O2", skill=RD, reason="Paragraphs 2–4."),
             [ev(MC("When is there a water shortage?", "every summer", ["every winter", "once in ten years"], o="O2", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the second device?", 3, 5, "Paragraph 3."),
              ev(MC("What did Mai's teacher tell her?", "not to give up", ["to buy a new filter", "to stop the project"], o="O2", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What is Mai more excited about now?", "making filters for every school in her province", ["winning a prize", "going on holiday"], o="O2", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “Mai has always been good ___ science”. Type the preposition.", "at", "", "good at", sk=AP),
              F("Paragraph 4: “I'm proud ___ it”. Type the preposition.", "of", "", "proud of", sk=AP)],
             W2("Read to write: what problem in your town would you like to solve? Answer in 2–3 sentences with an adjective + preposition.", [("uses an adjective + preposition", "\\b(interested in|worried about|good at|keen on|proud of|excited about)\\b"), ("names a problem", "problem|traffic|rubbish|water|noise|pollution|flood|heat")],
                "I'm worried about the traffic in my town. I'm interested in designing safer bike lanes.")),
    "7.3": R("News report", "Read about a teenage business and notice adjective + infinitive.", "Lesson 7.3 (LB pp. 156–157)", "A teenager teaches older people to use smartphones.",
             [["video-call", "talk to someone on a screen"], ["charge", "ask for money for something"], ["fee", "money you pay for a service"], ["discover", "find out"]],
             "As you read, find out how Khoa's business started.",
             MC("What is the report about?", "a teenager who started a business helping grandparents", ["a new smartphone", "a school competition"], o="O3", skill=RD, reason="Paragraph 1."),
             [ev(MC("What gave Khoa the idea?", "watching his grandmother try to video-call", ["a TV programme", "a school project"], o="O3", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph says how the business grew?", 3, 5, "Paragraph 3."),
              ev(MC("What is Khoa always ready to do?", "explain things again", ["sell new phones", "work at night"], o="O3", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What does his grandmother do every day now?", "send photos to her grandchildren", ["teach other people", "call Australia"], o="O3", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “she was embarrassed ___ ask for help”. Type the missing word.", "to", "", "embarrassed to", sk=AI),
              F("Paragraph 4: “It's easy ___ forget”. Type the missing word.", "to", "", "It's easy to", sk=AI)],
             W2("Read to write: what could you teach someone older? Answer in 2–3 sentences with an adjective + infinitive.", [("uses an adjective + infinitive", "\\b(happy|easy|hard|useful|pleased|ready|important|fun) to \\w+"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I could teach my grandpa to send messages. I'd be happy to help him every week.")),
    "7.4": R("School blog", "Read about three friends' personalities and notice verbs + -ing.", "Lesson 7.4 (LB pp. 158–159)", "Three best friends are very different.",
             [["rock climbing", "climbing up rocks as a sport"], ["forget", "not remember"], ["choose", "decide which one you want"], ["team", "a group that works together"]],
             "As you read, find two adjectives for each friend.",
             MC("What is the main point of the blog?", "different personalities can make a great team", ["Huy is the best friend", "homework is important"], o="O4", skill=RD, reason="Paragraph 4."),
             [ev(MC("Which friend is adventurous?", "Huy", ["Lan", "the writer"], o="O4", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the writer?", 3, 4, "Paragraph 3."),
              ev(MC("What does Lan never do?", "forget anything", ["help her friends", "finish her homework"], o="O4", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("What does Lan do in the team?", "makes the plans", ["has the ideas", "keeps everyone happy"], o="O4", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 1: “He enjoys ___ new things”. Type the -ing form.", "trying", "", "enjoys trying", sk=VI),
              F("Paragraph 2: “she doesn't mind ___ maths problems”. Type the -ing form.", "explaining", "", "doesn't mind explaining", sk=VI)],
             W2("Read to write: which friend are you most like? Explain in 2–3 sentences with a verb + -ing.", [("names a friend", "huy|lan|writer"), ("uses a verb + -ing", "\\b(enjoy|mind|stand|love|like|hate|avoid)\\s+\\w+ing\\b")],
                "I'm most like Lan because I'm organised. I enjoy making lists and I don't mind getting up early.")),
    "7.5": R("News report", "Read about a young chess champion and notice verbs + infinitive.", "Lesson 7.5 (LB pp. 160–161)", "A girl from a small district wins a big chess championship.",
             [["district", "an area of a city or province"], ["talent", "a natural ability"], ["final", "the last game of a competition"], ["clap", "hit your hands together to show you liked something"]],
             "As you read, find who helped Vy and how.",
             MC("What is the report about?", "a girl who became a chess champion", ["a new chess club", "a famous chess teacher"], o="O5", skill=RD, reason="Paragraph 1."),
             [ev(MC("Where was the chess set?", "in her grandfather's cupboard", ["in the school library", "in a shop"], o="O5", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes the final?", 4, 5, "Paragraph 4."),
              ev(MC("What advice did her teacher give her?", "stay calm and think slowly", ["play fast", "watch the other players"], o="O5", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("Why does Vy want to teach girls?", "to show them that anyone can play", ["to earn money", "because she is bored"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “encouraged her ___ join the chess club”. Type the missing word.", "to", "", "encourage + object + to", sk=VT),
              F("Paragraph 3: “I didn't expect ___ win”. Type the missing word.", "to", "", "expect + to", sk=VT)],
             W2("Read to write: who encourages you to do something? Answer in 2–3 sentences.", [("uses verb + object + to", "\\b(encourages?|helps?|inspires?|teaches?|tells?|asks?) (me|us) to \\w+"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "My grandmother encourages me to read. She always asks me to tell her about my books.")),
    "7.6": R("Magazine quiz", "Read a personality quiz and notice question forms.", "Lesson 7.6 (LB pp. 162–163)", "Try this quiz to find out about yourself.",
             [["thoughtful", "thinking carefully"], ["challenge", "something difficult that tests you"], ["confident", "sure of yourself"], ["mostly", "nearly all"]],
             "As you read, answer each question in your head.",
             MC("What is the purpose of the quiz?", "to help you learn about yourself", ["to test your maths", "to sell a product"], o="O6", skill=RD, reason="It's all about you!"),
             [ev(MC("Which section asks about getting bored?", "Free time", ["Personal strengths", "Communication"], o="O6", skill=RD, reason="Section 1."), 1),
              EVQ("Which section asks about making decisions?", 3, 5, "Personal strengths."),
              ev(MC("Which question is about meeting new people?", "Do you find it embarrassing to talk to people you don't know?", ["Would you like to live abroad?", "Do you ever get bored?"], o="O6", skill=RD, reason="Communication."), 4),
              ev(MC("What does the quiz say if you answer mostly 'no'?", "you're thoughtful and independent", ["you're lazy", "you should try again"], o="O6", skill=RD, reason="Results."), 5)],
             [F("Section 4: “Are you good ___ explaining things?” Type the preposition.", "at", "", "good at", sk=QZ),
              F("Section 2: “___ you like to live abroad one day?” Type the missing word.", "Would", "", "Would you like to …?", sk=QZ)],
             W2("Read to write: answer two questions from the quiz in full sentences.", [("gives answers", "yes|no|it depends|i suppose|definitely|not really|i think"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Yes, definitely, I'd like to live abroad. I'm not very good at explaining things, but I'm getting better.")),
    "7.7": R("Personal profile (model)", "See how a student describes herself for a school interview.", "Lesson 7.7 (LB pp. 164–165)", "A student writes a profile for a new school.",
             [["novel", "a long story in a book"], ["violin", "a musical instrument with strings"], ["monitor", "a student with a special job in class"], ["welcome", "happy to see someone"]],
             "As you read, find where the writer uses quite.",
             MC("What is the purpose of the profile?", "to introduce the writer for a school interview", ["to sell a violin", "to describe a holiday"], o="O7", skill=RD, reason="It's a personal profile."),
             [ev(MC("How does the writer practice English?", "by reading short novels", ["by watching cartoons", "with a private teacher"], o="O7", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about a responsibility?", 3, 5, "Paragraph 3."),
              ev(MC("Why is the writer proud of being class monitor?", "they help new students feel welcome", ["they can leave early", "they get a prize"], o="O7", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What job might the writer do?", "doctor", ["architect", "musician"], o="O7", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “I think I'm ___ good at English.” Type the modest word.", "quite", "", "quite", sk=PP),
              F("Paragraph 1: “I've studied it ___ I was six.” Type the missing word.", "since", "", "since", sk=PP)],
             W2("Read to write: write two modest sentences about what you are good at, with quite.", [("uses quite", "\\bquite\\b"), ("says what you are good at", "good at|interested in|enjoy")],
                "I'm quite good at drawing. I'm also quite good at remembering new words.")),
    "7.9": R("Autobiography (Camday)", "Read a true-style story told in the first person.", "Lesson 7.9 Autobiography (LB pp. 168–170)", "A child learns to swim with help from Grandpa.",
             [["pretend", "act as if something is true when it isn't"], ["except", "but not"], ["hold", "keep something up or in your hands"], ["wave", "move your hand to say hello or goodbye"]],
             "As you read, notice how the writer's feelings change.",
             MC("What is the story mainly about?", "a child who overcomes a fear and learns to swim", ["a dangerous flood", "a swimming race"], o="O9", skill=RD, reason="Paragraphs 1–5."),
             [ev(MC("Why did the writer sit on the bank?", "they couldn't swim", ["they were tired", "the water was cold"], o="O9", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph shows the writer floating for the first time?", 4, 5, "Paragraph 4."),
              ev(MC("What did Grandpa say about the water?", "it will hold you", ["it is dangerous", "it is too cold"], o="O9", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Where was Grandpa at the end?", "on the other bank", ["in the water", "at home"], o="O9", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “'You're afraid of the water,' he ___.” Type the verb.", "said", "", "said", sk=TS),
              F("Paragraph 5: “I took a deep ___”. Type the noun.", "breath", "", "breath", sk=TS)],
             W2("Read to write: write what the writer says to Grandpa after swimming across, in direct speech.", [("uses quotation marks", "['‘\"“]"), ("uses a reporting verb", "said|shouted|asked|laughed|cried|called")],
                "'I did it, Grandpa! I swam all the way!' I shouted.", words=8, sent=(1, 3))),
}

STOPS = {
    "7.1": [K("O1", "In the opening text, what does Mr Binh design?", "schools and hospitals", "cars", "clothes", "designs schools and hospitals."),
            K("O1", "Which word means “a person who repairs water pipes”?", "plumber", "pharmacist", "architect", "plumber."),
            K("O1", "To describe a job, we say A … is someone …", "who …", "which …", "where …", "A plumber is someone who repairs pipes."),
            K("O1", "A plumber is someone ___ repairs water pipes.", "who", "which", "where", "who for people."),
            K("O1", "My dad works ___ a bank.", "for", "on", "as", "works for a company."),
            K("O1", "My aunt works ___ a pharmacist.", "as", "for", "like", "works as + job."),
            K("O1", "Which sentence is correct?", "An architect designs buildings.", "A architect designs buildings.", "An architect design buildings.", "an + vowel sound; designs.")],
    "7.2": [K("O2", "In the opening text, what did Mai invent?", "a water filter", "a solar car", "a robot", "a cheap filter that collects rainwater."),
            K("O2", "Which word means “the first model of a new invention”?", "prototype", "device", "filter", "prototype."),
            K("O2", "After adjectives like good, proud and interested we use …", "a fixed preposition", "to + infinitive", "nothing", "good at · proud of · interested in"),
            K("O2", "Mai is very good ___ science.", "at", "in", "on", "good at."),
            K("O2", "She is proud ___ her invention.", "of", "for", "about", "proud of."),
            K("O2", "I'm interested ___ solar energy.", "in", "on", "about", "interested in."),
            K("O2", "Which sentence is correct?", "I'm worried about the test.", "I'm worried for the test.", "I'm worried of the test.", "worried about.")],
    "7.3": [K("O3", "In the opening text, what does Khoa teach?", "how to use smartphones", "maths", "cooking", "He teaches grandparents how to use smartphones."),
            K("O3", "Which word means “a person who starts their own business”?", "entrepreneur", "customer", "inventor", "entrepreneur."),
            K("O3", "After adjectives like happy, pleased and hard we often use …", "to + infinitive", "-ing", "a preposition", "happy to try · hard to read"),
            K("O3", "I was really pleased ___ hear about the app.", "to", "for", "at", "pleased to."),
            K("O3", "It's hard ___ read small print.", "to", "for", "of", "It's hard to …"),
            K("O3", "It's embarrassing ___ ask for help.", "to", "for", "of", "It's embarrassing to …"),
            K("O3", "Which sentence is correct?", "It's hard to read the menu.", "It's hard read the menu.", "It's hard reading to the menu.", "It's + adjective + to.")],
    "7.4": [K("O4", "In the opening text, what does Huy enjoy?", "trying new things", "staying at home", "doing homework", "He enjoys trying new things."),
            K("O4", "Which word means “able to wait calmly”?", "patient", "decisive", "sociable", "patient."),
            K("O4", "After enjoy, don't mind and can't stand we use …", "the -ing form", "to + infinitive", "the past simple", "enjoy helping · don't mind explaining"),
            K("O4", "I'd like a job that involves ___ with young people.", "working", "work", "to work", "involve + -ing."),
            K("O4", "I can't stand ___ up early.", "getting", "get", "to get", "can't stand + -ing."),
            K("O4", "She enjoys ___ people.", "helping", "to help", "help", "enjoy + -ing."),
            K("O4", "Which sentence is correct?", "I don't mind explaining things.", "I don't mind to explain things.", "I don't mind explain things.", "don't mind + -ing.")],
    "7.5": [K("O5", "In the opening text, what did Vy win?", "the regional chess championship", "a maths competition", "a football match", "the regional chess championship."),
            K("O5", "Which word means “a person that others want to be like”?", "role model", "champion", "competitor", "role model."),
            K("O5", "After encourage, allow and advise we use …", "an object + to + infinitive", "-ing", "a preposition", "encouraged her to play"),
            K("O5", "Vy decided ___ the championship.", "to enter", "entering", "enter", "decide + to."),
            K("O5", "Her parents encouraged ___ chess.", "her to play", "her playing", "to her play", "encourage + object + to."),
            K("O5", "She never expected ___.", "to win", "winning", "win", "expect + to."),
            K("O5", "Which sentence is correct?", "The coach advised her to stay calm.", "The coach advised her staying calm.", "The coach advised to her stay calm.", "advise + object + to.")],
    "7.6": [K("O6", "In the opening quiz, which section asks about living abroad?", "Aims and ambitions", "Free time", "Communication", "Aims and ambitions."),
            K("O6", "Which word means “in or to another country”?", "abroad", "ambition", "status", "abroad."),
            K("O6", "When the answer is sometimes yes and sometimes no, we say …", "It depends.", "Yes, definitely.", "No, never.", "It depends."),
            K("O6", "___ you enjoy playing team sports?", "Do", "Are", "Would", "Do you enjoy …?"),
            K("O6", "___ you like to live in another country?", "Would", "Do", "Are", "Would you like to …?"),
            K("O6", "– Are you good at explaining things? – I ___ so.", "suppose", "support", "suppost", "I suppose so."),
            K("O6", "Which is a correct question?", "Do you mind making decisions quickly?", "Do you mind to make decisions quickly?", "Are you mind making decisions?", "mind + -ing.")],
    "7.7": [K("O7", "In the model profile, which instrument does the writer play?", "the violin", "the piano", "the flute", "I play the violin."),
            K("O7", "Which word means “something good you have done with effort”?", "achievement", "ambition", "orchestra", "achievement."),
            K("O7", "We use quite in a profile to …", "sound modest", "sound angry", "ask a question", "I'm quite good at English."),
            K("O7", "I'm ___ good at English.", "quite", "quiet", "quit", "quite = fairly."),
            K("O7", "I've studied English ___ I was six.", "since", "for", "from", "since + a point in time."),
            K("O7", "I'd like ___ medicine.", "to study", "studying", "study", "I'd like to."),
            K("O7", "Which sentence sounds modest?", "I'm quite good at maths.", "I'm the best at maths.", "Maths is too easy for me.", "quite.")],
    "7.9": [K("O9", "In the opening story, how old was the writer?", "eleven", "eight", "fifteen", "I was eleven."),
            K("O9", "Which word means “stay on top of water”?", "float", "kick", "breath", "float."),
            K("O9", "An autobiography is written in …", "the first person", "the third person only", "the future", "I, me, my."),
            K("O9", "Every evening, Grandpa ___ me to the river.", "took", "taked", "takes", "take → took."),
            K("O9", "'I can't!' I ___.", "shouted", "whispered", "smiled", "shouted."),
            K("O9", "I took a deep ___ and pushed off.", "breath", "breathe", "breathed", "breath (noun)."),
            K("O9", "Which line is punctuated correctly?", "'Kick your legs,' Grandpa said.", "'Kick your legs' Grandpa said,", "Kick your legs, 'Grandpa said.'", "comma inside the quotation marks.")],
}

T48t = L("Track 48 · The comedy quiz", "Listen to five people at work.", "cup:ge7/track48", [{"e": "📻", "t": "Radio quiz"}, {"e": "🔧", "t": "Jobs"}])
T50t = L("Track 50 · Families and personalities", "Two friends talk about people in their families.", "cup:ge7/track50", [{"e": "👨‍👩‍👧", "t": "Families"}, {"e": "🙂", "t": "Personalities"}])
T54t = L("Track 54 · Aims and ambitions", "Amir asks Maya questions from a personality quiz.", "cup:ge7/track54", [{"e": "✈️", "t": "Abroad"}, {"e": "🔬", "t": "Science"}])
T55t = L("Track 55 · Strengths and interests", "Maya and Amir finish the personality quiz.", "cup:ge7/track55", [{"e": "🤞", "t": "Promises"}, {"e": "🎭", "t": "Drama"}])
LA1 = [MC("What is the job of the person in number 3?", "a vet", ["a doctor", "a dentist"], reason="Vet: What's wrong with him? … Come on Brutus."),
       MC("What is the job of the person in number 5?", "a mechanic", ["a pilot", "a chef"], reason="It was just a little problem with the engine."),
       MC("What does the dog do in number 3?", "it gets hold of the vet's leg", ["it runs away", "it falls asleep"], reason="He's got hold of my leg!"),
       C("Complete the summary. (2 marks)", "In number 4, the chef put {0} into the cake instead of {1}.", ["salt", "sugar"], "", "salt / sugar", sk=LI)]
LA2 = [MC("How does Charlotte describe her older brother?", "easy-going and patient", ["serious and logical", "shy and modest"], reason="He's very easy-going … He's very patient."),
       MC("What does Sophie like doing?", "trying new things like surfing", ["staying at home", "studying all day"], reason="I like trying new things like surfing and snowboarding."),
       MC("How does Sophie describe her older sister?", "organised and hard-working", ["adventurous and independent", "calm and decisive"], reason="She's very organised … She's very hard-working."),
       C("Complete the summary. (2 marks)", "Sophie says Charlotte is determined and {0}. She doesn't change her {1} once she has decided.", ["decisive", "mind"], "", "decisive / mind", sk=LI)]
LB1 = [MC("Would Maya like to live in another country?", "she wouldn't mind living there for a time", ["no, never", "yes, for ever"], reason="I wouldn't mind living in another country for a time."),
       MC("Would Maya consider studying abroad?", "yes, definitely", ["no, not really", "it depends"], reason="Yes, definitely."),
       MC("What subjects does Maya hope to study?", "science and technology", ["art and music", "languages"], reason="science and technology"),
       C("Complete the summary. (2 marks)", "Money and status are not {0} to Maya. She wants to do something {1}.", ["important", "interesting"], "", "important / interesting", sk=LI)]
LB2 = [MC("Does Amir get nervous about trying something new?", "not really – he finds it exciting", ["yes, very", "only at school"], reason="Not really, no. I like trying new things. It's exciting …"),
       MC("What does Amir say about promises?", "it's important to keep them", ["he often forgets them", "he never makes them"], reason="It's important to keep your promises."),
       MC("What was Maya like when she was younger?", "really shy", ["very noisy", "very sporty"], reason="I used to be really shy when I was much younger"),
       C("Complete the summary. (2 marks)", "Amir is in the drama {0}. He is more interested in working with {1} than numbers.", ["club", "words"], "", "club / words", sk=LI)]
TXA = """The Young Baker
When Hien was fourteen, her family's small shop was in trouble. Fewer customers came every month, and her parents were worried about paying the rent.
Hien had always been good at baking. She decided to make coconut cakes and sell them in the shop on Saturdays. On the first day, she sold every cake in two hours.
Soon she was baking every evening after school. 'It was hard to find time for homework,' she says, 'but my parents encouraged me to keep going.' She now sells cakes to three cafés in her town as well.
Her mother is proud of her. 'Hien saved our shop,' she says. 'I was surprised to see how organised she is.' Hien plans to study business at university."""
TXB = """From Shy to Speaker
At the start of Year 7, Long was so shy that he couldn't speak in front of the class. His face went red, and he forgot everything he wanted to say.
His English teacher suggested joining the school debating club. Long didn't want to go, but his best friend promised to go with him.
In the first few weeks, Long only listened. Then the club leader asked him to give a one-minute talk about his favourite animal. 'I was terrified,' Long says, 'but everyone was kind to me.'
By the end of the year, Long was part of the team that won the city debating competition. 'I'm still a bit nervous before I speak,' he says, 'but now I enjoy it. It's amazing what you can learn to do.'"""
RA = [MC("Why were Hien's parents worried?", "they couldn't pay the rent easily", ["Hien was ill", "the shop was too busy"], reason="her parents were worried about paying the rent"),
      MC("What did Hien decide to make?", "coconut cakes", ["bread", "ice cream"], reason="She decided to make coconut cakes"),
      F("How long did it take to sell every cake on the first day? Type a number of hours.", "2|two", "", "she sold every cake in two hours", sk=RD),
      MC("When does Hien bake now?", "every evening after school", ["only on Sundays", "early every morning"], reason="she was baking every evening after school"),
      F("How many cafés buy her cakes? Type a number.", "3|three", "", "She now sells cakes to three cafés", sk=RD),
      MC("What does Hien plan to study?", "business", ["cooking", "medicine"], reason="Hien plans to study business at university."),
      C("Evidence (2 marks): was it easy for Hien to do her homework? Type yes or no, then copy the words that show it.", EV, ["no", "/it was hard to find time for homework/i || It was hard to find time for homework"], "", "no – “It was hard to find time for homework”.", sk=RD),
      C("Evidence (2 marks): is Hien's mother proud of her? Type yes or no, then copy the words that show it.", EV, ["yes", "/hien saved our shop/i || Hien saved our shop"], "", "yes – “Hien saved our shop”.", sk=RD)]
RB = [MC("What happened when Long spoke in front of the class?", "his face went red and he forgot things", ["he laughed a lot", "he spoke too fast"], reason="His face went red, and he forgot everything"),
      MC("Who suggested joining the debating club?", "his English teacher", ["his best friend", "his mother"], reason="His English teacher suggested joining the school debating club."),
      MC("Who promised to go with him?", "his best friend", ["his teacher", "his brother"], reason="his best friend promised to go with him"),
      MC("What was Long's first talk about?", "his favourite animal", ["his school", "his family"], reason="a one-minute talk about his favourite animal"),
      F("How long was his first talk? One ___. Type one word.", "minute", "", "a one-minute talk", sk=RD),
      MC("What did Long's team win?", "the city debating competition", ["a football cup", "a science prize"], reason="the team that won the city debating competition"),
      C("Evidence (2 marks): was Long relaxed before his first talk? Type yes or no, then copy the words that show it.", EV, ["no", "/i was terrified/i || I was terrified"], "", "no – “I was terrified”.", sk=RD),
      C("Evidence (2 marks): does Long like speaking now? Type yes or no, then copy the words that show it.", EV, ["yes", "/now i enjoy it/i || now I enjoy it"], "", "yes – “now I enjoy it”.", sk=RD)]
GA = [F("Use of English: A plumber is someone ___ repairs pipes.", "who", "", "who", sk=DJ), F("Use of English: She's proud ___ her invention.", "of", "", "proud of", sk=AP),
      F("Use of English: I'm interested ___ science.", "in", "", "interested in", sk=AP), F("Use of English: It's hard ___ read the menu.", "to", "", "hard to", sk=AI),
      F("Use of English: I don't mind ___ things. (explain)", "explaining", "", "explaining", sk=VI), F("Use of English: I can't stand ___ up early. (get)", "getting", "", "getting", sk=VI),
      F("Use of English: Vy decided ___ the competition. (enter)", "to enter", "", "to enter", sk=VT), F("Use of English: Her parents encouraged ___. (her / play)", "her to play", "", "her to play", sk=VT),
      F("Use of English: I'm ___ good at English. (modest)", "quite", "", "quite", sk=PP),
      MC("Use of English: Choose the correct sentence.", "I enjoy helping people.", ["I enjoy to help people.", "I enjoy help people."], reason="enjoy + -ing")]
GB = [F("Use of English: My aunt works ___ a pharmacist.", "as", "", "works as", sk=DJ), F("Use of English: He's keen ___ robots.", "on", "", "keen on", sk=AP),
      F("Use of English: I'm worried ___ the test.", "about", "", "worried about", sk=AP), F("Use of English: I was pleased ___ hear the news.", "to", "", "pleased to", sk=AI),
      F("Use of English: She suggested ___ the club. (join)", "joining", "", "joining", sk=VI), F("Use of English: He keeps on ___. (try)", "trying", "", "trying", sk=VI),
      F("Use of English: I hope ___ abroad. (study)", "to study", "", "to study", sk=VT), F("Use of English: The coach advised ___ calm. (him / stay)", "him to stay", "", "him to stay", sk=VT),
      F("Use of English: – Do you prefer working alone? – It ___.", "depends", "", "It depends.", sk=QZ),
      MC("Use of English: Choose the correct sentence.", "My teacher asked me to help.", ["My teacher asked me helping.", "My teacher asked to me help."], reason="ask + object + to")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about what you are good at or interested in. Use an adjective + preposition.",
            [("an adjective + preposition", "\\b(good at|interested in|keen on|proud of|involved in|excited about)\\b"), ("an -ing form or a noun after it", "\\b(at|in|on|of|about)\\s+\\w+")],
            "I'm quite good at drawing animals.", words=5, sent=(1, 1), o="O2", hint="I'm good at … / interested in …")
    q28 = W("Q28 (2 marks). Write TWO sentences about the job you'd like: one with a verb + -ing (enjoy, don't mind …) and one with a verb + to (hope, want …).",
            [("a verb + -ing", "\\b(enjoy|mind|stand|fancy|imagine|involves?|love|like)\\s+\\w+ing\\b"), ("a verb + to + infinitive", "\\b(hope|want|plan|would like|'d like|decided) to \\w+")],
            "I enjoy working with animals. I hope to become a vet.", words=10, sent=(2, 2), o="O4", hint="I enjoy …ing. · I hope to …")
    q29 = W("Q29 (6 marks). Write a personal profile (80–100 words) for an interview at a new school. Include your subjects and skills, activities, personality and ambitions.",
            [("Content: subjects and skills", "subject|good at|interested in|maths|english|science|art|music"), ("Content: activities or responsibilities", "club|team|involved|responsib|monitor|orchestra|play"),
             ("Organisation: describes personality", "sociable|independent|hard-working|organised|patient|friendly|determined|easy-going|adventurous|modest"), ("Organisation: ends with an ambition", "(i'd like|i would like|i hope|in the future|ambition)[\\s\\S]{0,160}$"),
             ("Language: quite to sound modest", "\\bquite\\b"), ("Language: verb + -ing or verb + to", "\\b(enjoy|mind)\\s+\\w+ing\\b|\\b(like|hope|want|plan) to \\w+")],
            "I enjoy most of my subjects, but I'm particularly interested in maths and art. I think I'm quite good at drawing, and I've been involved in the art club since Year 6.\nThis year, my teacher asked me to look after the class library, and I'm proud of that. In my free time, I enjoy playing badminton.\nI'm quite a sociable person, but I'm also organised and hard-working. In the future, I'd like to study architecture because I love designing buildings.",
            words=70, sent=(5, 12), o="O7", hint="I'm quite good at … · I enjoy … · I'd like to …")
    return [q27, q28, q29]


TESTS = {7: (paper((T48t, LA1), (T50t, LA2), TXA, RA, GA, writing_set()), paper((T54t, LB1), (T55t, LB2), TXB, RB, GB, writing_set()))}
