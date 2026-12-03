# -*- coding: utf-8 -*-
"""Camday ESL Stage 9 · Unit 9 Achievements and ambitions: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE9 recordings (Tracks 52–58); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

RC, EC, PT, RS = "Relative clauses with who, which and that", "Words for money and idioms", "Participle clauses", "Reported speech: statements"
MP, DP, IL, FI = "Words for medical science and psychology", "Adjectives with dependent prepositions", "Writing an informal letter to your future self", "Showing feelings in fiction"

# ================================================================== 9.1 relative clauses (Track 52)
T52 = L("Track 52 · I'd like to be ...", "Esme and Abbas talk about a chart of the jobs that teenagers would like to do.", "cup:ge9/track52",
        [{"e": "📊", "t": "Chart"}, {"e": "🎬", "t": "Film-maker"}, {"e": "⚡", "t": "Energy"}])
L91 = lis([MC("Listen to Track 52. What does the chart show?", "the jobs teenagers would like to do", ["how much teenagers earn", "the best universities"], o="O1", skill=LI, reason="It shows what sort of jobs teenagers like us would like to do"),
           MC("Listen again. Which job would Abbas like at first?", "a famous actor or a film-maker", ["a lawyer", "a teacher"], o="O1", skill=LI, reason="I'd like to be a famous actor, or even a film-maker."),
           MC("Listen again. Why does Esme think jobs in entertainment are risky?", "they're not very secure", ["they're boring", "they're badly paid"], o="O1", skill=RC, reason="They're not very secure jobs."),
           MC("Listen again. Who are estate agents?", "people who help you to buy and sell a house", ["people who work in hotels", "people who look after forests"], o="O1", skill=RC, reason="estate agents, who help you to buy and sell a house or a flat"),
           MC("Listen again. What job does Abbas choose at the end?", "a manager in an energy company", ["a footballer", "a car mechanic"], o="O1", skill=RC, reason="I'd like to work for an energy company, as a manager.")], T52)
P91 = [F("Example: My aunt is a nurse who works at night.\nNow you: My uncle is a pilot ___ flies to Japan.", "who|that", "", "who for people", sk=RC),
       F("I'd like a job ___ lets me travel.", "which|that", "", "which for things", sk=RC), F("Engineers design machines ___ make life easier.", "that|which", "", "that for things", sk=RC),
       F("I'd earn a good salary, ___ would be nice.", "which", "", "which for the whole idea", sk=RC), F("Teachers are people ___ help others to learn.", "who|that", "", "who for people", sk=RC),
       F("A vet is a doctor ___ looks after animals.", "who|that", "", "who for people", sk=RC),
       F("Type the word: the money you are paid for a job.", "salary|a salary", "s…", "salary", sk="Vocabulary"),
       F("This is the app ___ helps you find jobs.", "which|that", "", "which / that for things", sk=RC), F("My sister got the job, ___ made everyone happy.", "which", "", "which for the whole idea", sk=RC),
       F("Accountants are people ___ help businesses with money.", "who|that", "", "who for people", sk=RC),
       F("Find the mistake. Type the whole sentence correctly: “She is a lawyer which works in Hanoi.”", "She is a lawyer who works in Hanoi|She is a lawyer that works in Hanoi", "", "who for people", sk=RC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I passed the exam, that made my parents proud.”", "I passed the exam, which made my parents proud", "", "which after a comma", sk=RC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I want a job who pays well.”", "I want a job which pays well|I want a job that pays well", "", "which / that for things", sk=RC, d="H"),
       F("Type the word: without a job.", "unemployed", "u…", "unemployed", sk="Vocabulary"),
       F("Type the word: working for yourself, not for a company.", "self-employed", "s…-e…", "self-employed", sk="Vocabulary"),
       C("Complete the text.", "My cousin Lan is a designer {0} works for a games company. She makes characters {1} appear in mobile games. She works from home, {2} means she never has to travel to work. The company {3} she works for is in Singapore.",
         ["who|that", "which|that", "which", "which|that"], "relative clauses", "who / which / which / which", sk=RC, d="H"),
       F("Practice: The person ___ interviewed me was very friendly.", "who|that", "", "who for people", sk=RC),
       F("Write one sentence about a job you would like, using which or that.", "/\\b(job|work|career)\\b[\\s\\S]*\\b(which|that)\\b/i", "I'd like a job which …", "I'd like a job which lets me work with animals.", sk=RC, d="H",
         ans="I'd like a job which lets me work with animals."),
       F("Write one sentence about a person you know, using who.", "/\\b\\w+ who \\w+/i", "My … is a … who …", "My mother is a nurse who works in a children's hospital.", sk=RC, d="H",
         ans="My mother is a nurse who works in a children's hospital."),
       W("What would you like to be in the future? Explain why (3–4 sentences). Use who, which or that at least twice, including which to comment on a whole idea.",
         [("uses who / which / that", "(\\b(who|which|that)\\b[\\s\\S]*){2}"), ("uses which after a comma", ",\\s*which\\b")],
         "I'd like to be an architect who designs green buildings. I want a job which is creative and useful. My uncle is an engineer, which means I can ask him for advice. I would like to design schools that keep students cool in summer.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: A pilot is a person ___ flies planes.", "who|that", "", "who for people", sk=RC),
       F("Review: I passed my test, ___ was a big surprise.", "which", "", "which for the whole idea", sk=RC),
       MC("Review: which sentence is correct?", "I want a job which lets me travel.", ["I want a job who lets me travel.", "I want a job what lets me travel."], o="O1", skill=RC, reason="which for things."),
       ]
BANK_91 = {"r": L91[:2] + P91[0:5], "p": L91[2:] + P91[5:16], "a": P91[16:19], "m": P91[19:]}

# ================================================================== 9.2 money words and idioms (light)
P92 = [F("The village couldn't ___ a library.", "afford", "", "afford", sk=EC), F("The students decided to ___ money.", "raise", "", "raise money", sk=EC),
       F("The email came completely out of the ___.", "blue", "", "out of the blue", sk=EC), F("Type the word: money or things given to help.", "donation|a donation", "d…", "donation", sk="Vocabulary"),
       MC("What does 'over the moon' mean?", "extremely happy", ["very tired", "a little surprised"], o="O2", skill=EC, reason="idiom"),
       MC("Which sentence is correct?", "Although it rained, people came.", ["Although it rained, but people came.", "However it rained, people came."], o="O2", skill=EC, reason="although + clause"),
       F("Find the mistake. Type the whole sentence correctly: “We couldn't afford buy new books.”", "We couldn't afford to buy new books|We could not afford to buy new books", "", "afford to", sk=EC, d="H"),
       F("Write one sentence with although or however about raising money.", "/\\b(although|however)\\b[\\s\\S]{5,}/i", "Although …, …", "Although we worked hard, we didn't raise enough money.", sk=EC, d="H",
         ans="Although we worked hard, we didn't raise enough money.")]
BANK_92 = {"r": P92[:7], "p": P92[7:]}

# ================================================================== 9.3 participle clauses (Track 54)
T54 = L("Track 54 · Would you be good at ...?", "Alexander and Karina discuss three candidates for a design job.", "cup:ge9/track54",
        [{"e": "🙋", "t": "Candidates"}, {"e": "🎨", "t": "Design"}, {"e": "⚖️", "t": "Bias"}])
L93 = lis([MC("Listen to Track 54. What job are the candidates applying for?", "a job in a design department", ["a teaching job", "a job in a bank"], o="O3", skill=LI, reason="he'd be popular in the design department"),
           MC("Listen again. Why does Karina like Candidate A?", "he has personal charm and is well-spoken", ["he has thirty years of experience", "he won a design award"], o="O3", skill=PT, reason="He's got great personal charm … He was well-spoken"),
           MC("Listen again. How long has Candidate B worked in publishing?", "30 years", ["two years", "ten years"], o="O3", skill=LI, reason="Candidate B has worked for 30 years for a publishing company"),
           MC("Listen again. What did Candidate C become in ten years?", "the senior designer at Utopia Press", ["a teacher", "a manager at a bank"], o="O3", skill=LI, reason="in ten years became the senior designer at Utopia Press"),
           MC("Listen again. Why does Karina criticise Candidate C?", "she was wearing jeans and a leather jacket", ["she was late", "she had no experience"], o="O3", skill=PT, reason="She was the one wearing jeans and a leather jacket.")], T54)
P93 = [F("Example: I saw a player running towards the goal.\nNow you: I noticed a girl ___ a red bag. (carry)", "carrying", "", "participle clause", sk=PT),
       F("Fans ___ red shirts sang loudly. (wear)", "wearing", "", "participle clause", sk=PT), F("The boy ___ by the door is the captain. (stand)", "standing", "", "participle clause", sk=PT),
       F("People ___ outside could hear the noise. (wait)", "waiting", "", "participle clause", sk=PT), F("The woman ___ the interview is the manager. (lead)", "leading", "", "participle clause", sk=PT),
       F("Students ___ for the exam should arrive early. (sit)", "sitting", "", "participle clause", sk=PT),
       F("Type the word: a person who applies for a job.", "candidate|a candidate", "c…", "candidate", sk="Vocabulary"),
       F("Anyone ___ to join the club should email Ms Hoa. (want)", "wanting", "", "participle clause", sk=PT), F("A man ___ an umbrella walked past. (hold)", "holding", "", "participle clause", sk=PT),
       F("Children ___ in the park were laughing. (play)", "playing", "", "participle clause", sk=PT),
       F("Find the mistake. Type the whole sentence correctly: “I saw a man walked towards the café.”", "I saw a man walking towards the café", "", "-ing participle", sk=PT, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The girl who wearing jeans is my sister.”", "The girl wearing jeans is my sister|The girl who is wearing jeans is my sister", "", "participle clause", sk=PT, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Students are waiting outside must be quiet.”", "Students waiting outside must be quiet|Students who are waiting outside must be quiet", "", "participle clause", sk=PT, d="H"),
       F("Type the word: able to be trusted.", "reliable", "r…", "reliable", sk="Vocabulary"),
       F("Type the word: letting personal opinions affect your judgement.", "bias", "b…", "bias", sk="Vocabulary"),
       C("Rewrite with participle clauses.", "The man {0} (who was standing) at the door was the referee. Players {1} (who were wearing) blue were from Tan Lap. The girl {2} (who is sitting) next to me is the captain. People {3} (who live) near the stadium complained about the noise.",
         ["standing", "wearing", "sitting", "living"], "participle clauses", "standing / wearing / sitting / living", sk=PT, d="H"),
       F("Practice: The students ___ in the hall are rehearsing a play. (sing)", "singing", "", "participle clause", sk=PT),
       F("Rewrite with a participle clause: 'I could see a boy who was running across the road.' Start with I could see a boy …", "/^i could see a boy running across the road\\b/i", "I could see a boy …ing …", "I could see a boy running across the road.", sk=PT, d="H",
         ans="I could see a boy running across the road."),
       F("Write one sentence with a participle clause describing a person in a photo.", "/\\b(a|the) \\w+ \\w+ing\\b[\\s\\S]{3,}/i", "The girl standing …", "The girl standing on the left is my cousin.", sk=PT, d="H",
         ans="The girl standing on the left is my cousin."),
       W("Describe a busy scene you saw recently, for example at a market or a match (3–4 sentences). Use at least three participle clauses.",
         [("uses participle clauses", "(\\b(a|an|the|some|many|two|three)? ?\\w+ \\w+ing\\b[\\s\\S]*){3}"), ("describes a scene", "\\b(market|match|park|street|station|school|beach|festival)\\b")],
         "Last Sunday I went to the market near my house. There were women selling fruit from big baskets. A man carrying a pig on his motorbike drove past. Children holding balloons were running between the stalls.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I saw a girl ___ a dog. (walk)", "walking", "", "participle clause", sk=PT),
       F("Review: The man ___ the bus is my uncle. (drive)", "driving", "", "participle clause", sk=PT),
       MC("Review: which sentence is correct?", "The boy standing by the door is the captain.", ["The boy stood by the door is the captain.", "The boy who standing by the door is the captain."], o="O3", skill=PT, reason="participle clause."),
       ]
BANK_93 = {"r": L93[:2] + P93[0:5], "p": L93[2:] + P93[5:16], "a": P93[16:19], "m": P93[19:]}

# ================================================================== 9.4 reported speech (Track 56)
T56 = L("Track 56 · Achieving your dreams", "Information about two members of the Refugee Olympic Team, Yusra Mardini and Aker Al Obaidi.", "cup:ge9/track56",
        [{"e": "🏊", "t": "Swimming"}, {"e": "🤼", "t": "Wrestling"}, {"e": "🏅", "t": "Olympics"}])
L94 = lis([MC("Listen to Track 56. Why were Yusra and her sister travelling in 2015?", "they were escaping from the conflict in Syria", ["they were going to a competition", "they were on holiday"], o="O4", skill=LI, reason="were escaping from the conflict in their country"),
           MC("Listen again. What did Yusra do when the boat's engine failed?", "jumped into the water and helped guide the boat", ["called for help on her phone", "swam away"], o="O4", skill=LI, reason="jumped into the water to stop the boat from sinking"),
           MC("Listen again. How many people did they save?", "20", ["two", "200"], o="O4", skill=LI, reason="They saved the lives of 20 people."),
           MC("Listen again. Which country did Aker reach?", "Austria", ["Germany", "Brazil"], o="O4", skill=RS, reason="He eventually arrived in Austria"),
           MC("Listen again. What did Aker say about his friends in Austria?", "he said they had helped him a lot", ["he said he had no friends", "he said they were wrestlers"], o="O4", skill=RS, reason="He said he made some good friends in Austria and that they helped him a lot.")], T56)
P94 = [F("Example: 'I train every day.' → She said she trained every day.\nNow you: 'I swim every morning.' → He said he ___ every morning.", "swam", "", "present → past", sk=RS),
       F("'I'm enjoying it.' → He said he ___ enjoying it.", "was", "", "present continuous → past continuous", sk=RS), F("'I've won three races.' → She said she ___ won three races.", "had", "", "present perfect → past perfect", sk=RS),
       F("'I lost my first race.' → He said he had ___ his first race.", "lost", "", "past → past perfect", sk=RS), F("'I was training in Hue.' → She said she had ___ training in Hue.", "been", "", "past continuous → past perfect continuous", sk=RS),
       F("'My family is proud of me.' → He said ___ family was proud of him.", "his", "", "pronoun change", sk=RS),
       F("Type the word: a person who has had to leave their country.", "refugee|a refugee", "r…", "refugee", sk="Vocabulary"),
       F("'We are very happy.' → They said they ___ very happy.", "were", "", "present → past", sk=RS), F("'I can't swim.' → She said she ___ swim.", "couldn't|could not", "", "can't → couldn't", sk=RS),
       F("'I will try again.' → He said he ___ try again.", "would", "", "will → would", sk=RS),
       F("Find the mistake. Type the whole sentence correctly: “She said she is training for the Olympics.”", "She said she was training for the Olympics", "", "backshift", sk=RS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He said me that he had won.”", "He told me that he had won|He told me he had won|He said that he had won", "", "say / tell", sk=RS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She said that she has lived in Germany.”", "She said that she had lived in Germany|She said she had lived in Germany", "", "present perfect → past perfect", sk=RS, d="H"),
       F("Type the word: money given to a student to help them study or train.", "scholarship|a scholarship", "s…", "scholarship", sk="Vocabulary"),
       F("Type the word: a person who gives help and advice over time.", "mentor|a mentor", "m…", "mentor", sk="Vocabulary"),
       C("Report what the athlete said.", "'I train six days a week. I'm preparing for the Asian Games. I've won two medals this year.' → She said she {0} six days a week. She said she {1} preparing for the Asian Games. She said she {2} won two medals {3} year.",
         ["trained", "was", "had", "that"], "reported speech", "trained / was / had / that", sk=RS, d="H"),
       F("Practice: 'I don't like losing.' → He said he ___ like losing.", "didn't|did not", "", "present → past", sk=RS),
       F("Report this: 'I am very nervous.' Start with She said …", "/^she said (that )?she was very nervous\\b/i", "She said she …", "She said she was very nervous.", sk=RS, d="H",
         ans="She said she was very nervous."),
       F("Report this: 'I have never won a race.' Start with He said …", "/^he said (that )?he had never won a race\\b/i", "He said he had …", "He said he had never won a race.", sk=RS, d="H",
         ans="He said he had never won a race."),
       W("Interview a friend or family member about an achievement they are proud of. Report what they said (3–4 sentences). Use at least three reported statements.",
         [("uses said / told", "(\\b(said|told)\\b[\\s\\S]*){3}"), ("uses backshift", "\\b(was|were|had|would|could)\\b")],
         "I interviewed my grandfather about his proudest achievement. He said he had built our family's house with his own hands. He told me that it had taken him two years. He said he was still proud of it every time he came home.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: 'I'm tired.' → She said she ___ tired.", "was", "", "present → past", sk=RS),
       F("Review: 'I've finished.' → He said he ___ finished.", "had", "", "present perfect → past perfect", sk=RS),
       MC("Review: which sentence is correct?", "He told me that he had won the race.", ["He said me that he had won the race.", "He told that he has won the race."], o="O4", skill=RS, reason="tell + person; backshift."),
       ]
BANK_94 = {"r": L94[:2] + P94[0:5], "p": L94[2:] + P94[5:16], "a": P94[16:19], "m": P94[19:]}

# ================================================================== 9.5 mind and body (light)
P95 = [F("Stress can ___ your blood pressure. (make higher)", "raise|increase", "", "raise", sk=MP), F("Laughing ___ chemicals that make you feel good.", "releases", "", "release", sk=MP),
       F("How fast your heart beats is your heart ___.", "rate", "", "heart rate", sk=MP), F("Type the word: form a picture of something in your mind.", "visualise|visualize", "v…", "visualise", sk="Vocabulary"),
       MC("What can long-term stress do to the immune system?", "weaken it", ["make it stronger", "nothing"], o="O5", skill=MP, reason="stress can weaken your immune system"),
       MC("Which sentence uses the future continuous?", "Ten years from now, I will be studying medicine.", ["I study medicine.", "I studied medicine."], o="O5", skill=MP, reason="will be + -ing"),
       F("Find the mistake. Type the whole sentence correctly: “Next year I will studying in Hanoi.”", "Next year I will be studying in Hanoi", "", "will be + -ing", sk=MP, d="H"),
       F("Write one sentence about what you will be doing ten years from now.", "/\\bwill be \\w+ing\\b/i", "Ten years from now, I will be …ing …", "Ten years from now, I will be working as a vet.", sk=MP, d="H",
         ans="Ten years from now, I will be working as a vet.")]
BANK_95 = {"r": P95[:7], "p": P95[7:]}

# ================================================================== 9.6 dependent prepositions (Track 57)
T57 = L("Track 57 · Young achievers", "Indah and Reza plan a presentation about young people who have achieved something special.", "cup:ge9/track57",
        [{"e": "⛵", "t": "Sailing"}, {"e": "🧮", "t": "Maths"}, {"e": "🔋", "t": "Inventor"}])
L96 = lis([MC("Listen to Track 57. What is the topic of the presentation?", "young achievers", ["famous scientists from history", "how to sail a boat"], o="O6", skill=LI, reason="What about young achievers, you know, teenage achievers?"),
           MC("Listen again. How did Indah find out about Laura Dekker?", "she read a book by her", ["she met her", "she saw her on the news"], o="O6", skill=LI, reason="I've just read a book by a girl who sailed around the world"),
           MC("Listen again. What did Kelvin Doe say you need to be?", "curious, creative and ambitious", ["rich and famous", "tall and strong"], o="O6", skill=DP, reason="you need to be curious, creative and ambitious"),
           MC("Listen again. What is Indah proud of?", "passing her maths exam", ["winning a race", "giving a presentation"], o="O6", skill=DP, reason="passing my maths exam at the end of the year was a big achievement for me. I'm very proud of that."),
           MC("Listen again. What is Reza scared of?", "standing up and talking in front of people", ["maths exams", "swimming"], o="O6", skill=DP, reason="I'm really scared of standing up and talking in front of people")], T57)
P96 = [F("Example: She is proud of her app.\nNow you: He is very proud ___ his little sister.", "of", "", "proud of", sk=DP),
       F("He is capable ___ swimming two kilometres.", "of", "", "capable of", sk=DP), F("I'm nervous ___ speaking in public.", "about", "", "nervous about", sk=DP),
       F("We're grateful ___ our teacher for her help.", "to", "", "grateful to someone", sk=DP), F("He was fed up ___ the rubbish in his street.", "with", "", "fed up with", sk=DP),
       F("She's interested ___ robots.", "in", "", "interested in", sk=DP),
       F("Type the word: wanting very much to be successful.", "ambitious", "a…", "ambitious", sk="Vocabulary"),
       F("My idea is different ___ yours.", "from", "", "different from", sk=DP), F("I'm worried ___ my exam.", "about", "", "worried about", sk=DP),
       F("Your bag is similar ___ mine.", "to", "", "similar to", sk=DP),
       F("Find the mistake. Type the whole sentence correctly: “She is very good in maths.”", "She is very good at maths", "", "good at", sk=DP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I'm proud for my brother.”", "I'm proud of my brother|I am proud of my brother", "", "proud of", sk=DP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He is interested on science.”", "He is interested in science", "", "interested in", sk=DP, d="H"),
       F("Type the word: wanting to thank someone.", "grateful", "g…", "grateful", sk="Vocabulary"),
       F("Type the word: good at thinking of new ideas.", "inventive", "i…", "inventive", sk="Vocabulary"),
       C("Complete the text.", "My brother is very good {0} football. He's interested {1} becoming a coach one day. He's a bit nervous {2} his first match for the city team, but we're all very proud {3} him.",
         ["at", "in", "about", "of"], "dependent prepositions", "at / in / about / of", sk=DP, d="H"),
       F("Practice: Thank you, that's very kind ___ you.", "of", "", "kind of you", sk=DP),
       F("Write one sentence about something you are proud of.", "/\\bproud of\\b[\\s\\S]{3,}/i", "I'm proud of …", "I'm proud of finishing my first 5 km run.", sk=DP, d="H",
         ans="I'm proud of finishing my first 5 km run."),
       F("Write one sentence with nervous about or worried about.", "/\\b(nervous|worried) about\\b[\\s\\S]{3,}/i", "I'm nervous about …", "I'm nervous about speaking in front of the whole school.", sk=DP, d="H",
         ans="I'm nervous about speaking in front of the whole school."),
       W("Describe a young person you admire (3–4 sentences). Say what they have achieved. Use at least three adjectives with dependent prepositions.",
         [("uses adjective + preposition", "(\\b(proud of|capable of|interested in|good at|nervous about|worried about|fed up with|different from|similar to|grateful to|famous for|kind to)\\b[\\s\\S]*){3}"), ("describes an achievement", "\\b(won|built|started|created|made|helped|achieved|became)\\b")],
         "My cousin Thao is very good at science. She was fed up with the dirty water in her village, so she built a simple filter. She became famous for it in our province. She says she is grateful to her teacher for helping her.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I'm interested ___ photography.", "in", "", "interested in", sk=DP),
       F("Review: She's capable ___ winning.", "of", "", "capable of", sk=DP),
       MC("Review: which sentence is correct?", "We're grateful to our teacher for her help.", ["We're grateful for our teacher to her help.", "We're grateful with our teacher for her help."], o="O6", skill=DP, reason="grateful to someone for something."),
       ]
BANK_96 = {"r": L96[:2] + P96[0:5], "p": L96[2:] + P96[5:16], "a": P96[16:19], "m": P96[19:]}

# ================================================================== 9.7 informal letter (light)
P97 = [F("I ___ what you will be doing.", "wonder", "", "I wonder", sk=IL), F("Are you still in ___ with Nam?", "touch", "", "in touch", sk=IL),
       F("When you ___ 14, you wanted to be a vet.", "were", "", "past simple", sk=IL), F("Type the word: a qualification from a university.", "degree|a degree", "d…", "degree", sk="Vocabulary"),
       MC("Which is a good way to end a letter to yourself?", "Best wishes, Me at 14", ["Yours faithfully, Sir", "End of report"], o="O7", skill=IL, reason="friendly closing"),
       MC("Which sentence imagines the future?", "I wonder where you will be living.", ["I lived in Hue.", "I am 14 now."], o="O7", skill=IL, reason="will be + -ing"),
       F("Find the mistake. Type the whole sentence correctly: “I wonder what will you be doing.”", "I wonder what you will be doing", "", "normal word order", sk=IL, d="H"),
       F("Write one question to your future self with Are you still … or Do you still …", "/^(are|do) you still\\b[\\s\\S]{3,}\\?$/i", "Do you still …?", "Do you still play the guitar?", sk=IL, d="H",
         ans="Do you still play the guitar?")]
BANK_97 = {"r": P97[:7], "p": P97[7:]}

# ================================================================== 9.9 fiction (Track 58, light)
T58 = L("Track 58 · Fiction: a story about a family's worries", "You will hear an extract from a novel about a girl in a village whose family is worried about money.", "cup:ge9/track58",
        [{"e": "🛺", "t": "Rickshaw"}, {"e": "🎨", "t": "Painting"}, {"e": "👨‍👩‍👧‍👧", "t": "Family"}])
L99 = lis([MC("Listen to Track 58. What is Naima's mother worried about?", "money – the family is not earning enough", ["Naima's health", "the weather"], o="O9", skill=LI, reason="“How much did you earn this morning?” … “Not enough.”"),
           MC("Listen again. What does Naima do with her painting on the doorstep?", "she scrubs it out", ["she shows it to her father", "she sells it"], o="O9", skill=FI, reason="she scrubbed out her alpana design"),
           MC("Listen again. What does Father say about his daughters?", "they are just as good as boys", ["they should stop school", "they are lazy"], o="O9", skill=FI, reason="They're just as good as boys.")], T58)
P99 = [F("Minh ___ at his plate and said nothing. (look for a long time)", "stared", "", "stare", sk=FI), F("Father ___ and put down his chopsticks. (breathe out loudly)", "sighed", "", "sigh", sk=FI),
       F("A professional cook is a ___.", "chef", "", "chef", sk=FI), F("Type the word: without other people knowing.", "secretly", "s…", "secretly", sk="Vocabulary"),
       W("Continue the story 'The taste of home' (6–8 sentences). What happens when Minh tells his family he wants to go to cooking school? Show feelings through actions and dialogue, and use inverted commas.",
         [("uses dialogue", "[“\"‘'][\\s\\S]{3,}[”\"’']"), ("shows feelings through actions", "\\b(stared|sighed|smiled|laughed|shouted|whispered|looked|frowned|hugged|cried|nodded|shook)\\b")],
         "A week later, Minh put a cooking school form on the table. Nobody spoke. Father picked it up and read it slowly. “Cooking school?” he said at last. Minh nodded, his hands shaking under the table. Grandma smiled and pushed a bowl of soup towards Father. Father tasted it and sighed. “Less salt this time,” he said, and signed the form.",
         words=50, sent=(6, 12), sk="Writing", d="VH")]
BANK_99 = {"r": L99 + P99[:4], "p": P99[4:]}

BANK = {"9.1": BANK_91, "9.2": BANK_92, "9.3": BANK_93, "9.4": BANK_94, "9.5": BANK_95, "9.6": BANK_96, "9.7": BANK_97, "9.9": BANK_99}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 9, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "9.1": R("Survey report", "Read a class survey about dream jobs and notice relative clauses.", "Lesson 9.1 (LB pp. 188–189)", "What job would you like to do?",
             [["software engineer", "a person who writes computer programs"], ["vet", "a doctor for animals"], ["matter", "be important"], ["grow up", "become an adult"]],
             "As you read, find the three most popular kinds of job.",
             MC("What is the report about?", "a survey of students' dream jobs", ["a careers fair", "a new school timetable"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("Which students answered the survey?", "students in Years 8 and 9", ["only Year 6", "teachers"], o="O1", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about what matters most in a job?", 5, 5, "Paragraph 5.", o="O1"),
              ev(MC("What does Hien want to be?", "a vet", ["a nurse", "a game designer"], o="O1", skill=RC, reason="Paragraph 3."), 3),
              ev(MC("What did students who chose the arts say?", "the job might not be secure, but they wanted to follow their dream", ["they wanted a big salary", "they were not sure"], o="O1", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 3: “I want a job ___ lets me look after animals”. Type one word.", "which", "", "which for things", sk=RC),
              F("Paragraph 4: “Some students ___ chose a job in the arts”. Type one word.", "who", "", "who for people", sk=RC)],
             W2("Read to write: write two sentences about your dream job. Use who, which or that.", [("uses who / which / that", "\\b(who|which|that)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I'd like to be a pilot who flies big planes. It's a job which lets you see the world.")),
    "9.2": R("School magazine", "Read about a school fundraising project and learn words about money and idioms.", "Lesson 9.2 (LB pp. 190–191)", "Have you ever raised money for a good cause?",
             [["shelf", "a flat board for books"], ["second-hand", "already used by someone else"], ["sponsored walk", "a walk where people pay you for every kilometre"], ["lamp", "a light"]],
             "As you read, find how the class raised money.",
             MC("What is the article about?", "a class that raised money for a village library", ["a trip to the mountains", "a new bookshop in Hanoi"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("How many books did the village school have?", "twenty old storybooks", ["five hundred", "none"], o="O2", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the surprise email?", 4, 5, "Paragraph 4.", o="O2"),
              ev(MC("How much had the class raised after three months?", "40 million dong", ["20 million dong", "500 books"], o="O2", skill=EC, reason="Paragraph 3."), 3),
              ev(MC("When did the library open?", "in March", ["in December", "last year"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “the school couldn't ___ to buy books”. Type one word.", "afford", "", "afford", sk=EC),
              F("Paragraph 4: “we were all over the ___”. Type one word.", "moon", "", "over the moon", sk=EC)],
             W2("Read to write: suggest two ways your class could raise money for a good cause.", [("uses raise money / fundraising words", "\\b(raise|raising|sell|donate|donation|fundraising|charity|sponsored)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "We could sell cakes at lunchtime to raise money. We could also organise a sponsored run around the school.")),
    "9.3": R("School newspaper", "Read two reports of the same football match, detect bias and notice participle clauses.", "Lesson 9.3 (LB pp. 192–193)", "Can you always trust what you read?",
             [["courage", "being brave"], ["foul", "an action that breaks the rules in sport"], ["save", "stopping the ball from going into the goal"], ["claim", "something someone says is true"]],
             "As you read, decide which report is more reliable.",
             MC("What is the article about?", "two biased and unbiased reports of a football match", ["how to play football", "a new referee"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("Which teams played in the final?", "Hoa Binh School and Tan Lap School", ["two city teams", "Year 8 and Year 9"], o="O3", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph explains why Report B is better?", 4, 5, "Paragraph 4.", o="O3"),
              ev(MC("What does Report A say about Tan Lap's goal?", "they were lucky", ["it was a great goal", "it was a penalty"], o="O3", skill=PT, reason="Paragraph 2."), 2),
              ev(MC("When was the goal scored?", "in the 70th minute", ["in the first minute", "in extra time"], o="O3", skill=RD, reason="Paragraph 3."), 3)],
             [F("Paragraph 2: “Our brilliant team, ___ with skill and courage”. Type one word.", "playing", "", "participle clause", sk=PT),
              F("Paragraph 3: “Long, ___ down the left wing, crossed the ball”. Type one word.", "running", "", "participle clause", sk=PT)],
             W2("Read to write: rewrite one sentence from Report A in a fair, unbiased way. Add a fact.", [("gives a fact", "\\b(\\d+|score|minute|goal|half|saves?|post)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Hoa Binh had more of the ball in the first half. However, Tan Lap scored the only goal in the 70th minute.")),
    "9.4": R("Sports feature", "Read about a young wheelchair racer and notice reported speech.", "Lesson 9.4 (LB pp. 194–195)", "What does it take to achieve a dream?",
             [["accident", "something bad that happens by chance"], ["former", "in the past, but not now"], ["Paralympics", "the Olympic Games for athletes with disabilities"], ["disability", "a condition that makes some things difficult to do"]],
             "As you read, find what Hoang and his coach said.",
             MC("What is the feature about?", "a young athlete who became a wheelchair racer", ["a farm in Thai Binh", "a new sports centre"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("How did Hoang feel for two years after the accident?", "he didn't want to leave the house", ["very happy", "he wanted to race"], o="O4", skill=RS, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about his coach?", 3, 5, "Paragraph 3.", o="O4"),
              ev(MC("Where did he train every morning?", "on the road beside the rice fields", ["in a gym in Hanoi", "at the beach"], o="O4", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("What does he do today?", "visits schools to talk to children with disabilities", ["works on a farm", "teaches maths"], o="O4", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Hoang said he ___ never felt so fast”. Type one word.", "had", "", "reported speech", sk=RS),
              F("Paragraph 4: “He said he ___ training for the Asian Para Games”. Type one word.", "was", "", "reported speech", sk=RS)],
             W2("Read to write: report two things Hoang said, using said or told.", [("uses said / told", "\\b(said|told)\\b"), ("uses backshift", "\\b(was|were|had|would|could)\\b")],
                "Hoang said he had never felt so free. He told the children that a wheelchair was not the end of a dream.")),
    "9.5": R("Health magazine", "Read about how the mind affects the body and learn words for medical science and psychology.", "Lesson 9.5 (LB pp. 196–197)", "How do you stay calm before exams?",
             [["shake", "move quickly from side to side"], ["concentrate", "think carefully about one thing"], ["technique", "a way of doing something"], ["realistic", "sensible and possible"]],
             "As you read, find four techniques for staying calm.",
             MC("What is the article about?", "ways to stay calm and focused before exams", ["a new exam timetable", "how the heart works"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("What can happen to your hands when you are stressed?", "they may shake", ["they get warmer", "they grow"], o="O5", skill=MP, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about visualising success?", 4, 5, "Paragraph 4.", o="O5"),
              ev(MC("How long should you hold your breath in slow breathing?", "four seconds", ["one minute", "six seconds"], o="O5", skill=MP, reason="Paragraph 2."), 2),
              ev(MC("What does the writer say about self-critical students?", "they often feel worse", ["they always do better", "they never make mistakes"], o="O5", skill=MP, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “stress can even ___ your immune system”. Type one word.", "weaken", "", "weaken", sk=MP),
              F("Paragraph 3: “releases ___ in the brain that make you feel happier”. Type one word.", "chemicals", "", "chemicals", sk=MP)],
             W2("Read to write: give two tips for staying calm before an exam.", [("gives a tip", "\\b(try|breathe|walk|visualise|imagine|sleep|be kind|don't)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Try slow breathing for a few minutes. Visualise yourself writing clear answers calmly.")),
    "9.6": R("School magazine", "Read about three young achievers and notice adjectives with dependent prepositions.", "Lesson 9.6 (LB pp. 198–199)", "Who is a young achiever you admire?",
             [["recycling point", "a place where you can leave things to be recycled"], ["safety", "being safe"], ["science fair", "an event where students show science projects"], ["genius", "a very clever person"]],
             "As you read, find the problem each person solved.",
             MC("What is the article about?", "three teenagers who solved problems", ["a school sports day", "a swimming competition"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("How many people use Mai's app?", "more than 5,000", ["60", "500"], o="O6", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about the robot?", 4, 5, "Paragraph 4.", o="O6"),
              ev(MC("When does Quan teach swimming?", "every Sunday", ["every evening", "in the holidays only"], o="O6", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("Who are the three achievers grateful to?", "their families and teachers", ["their friends only", "the school director"], o="O6", skill=DP, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Mai, 15, was fed up ___ seeing plastic bottles”. Type one word.", "with", "", "fed up with", sk=DP),
              F("Paragraph 4: “Linh, 13, has always been interested ___ robots”. Type one word.", "in", "", "interested in", sk=DP)],
             W2("Read to write: write two sentences about something you are good at and something you are worried about.", [("uses good at", "\\bgood at\\b"), ("uses worried / nervous about", "\\b(worried|nervous) about\\b")],
                "I'm good at drawing animals. I'm worried about my English speaking test next week.")),
    "9.7": R("Letter (model)", "Read a model letter to the writer's future self and notice how it asks questions and imagines the future.", "Lesson 9.7 (LB pp. 200–201)", "What will you be doing when you are 21?",
             [["strange", "unusual"], ["architecture", "designing buildings"], ["temple", "a building for worship"], ["I bet", "I'm sure"]],
             "As you read, find five topics the letter talks about.",
             MC("What is the letter?", "a letter from a 14-year-old to themself at 21", ["a letter to a teacher", "a job application"], o="O7", skill=IL, reason="The whole text."),
             [ev(MC("What is the weather like where the writer is?", "it's raining", ["it's sunny", "it's snowing"], o="O7", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about a friend?", 4, 5, "Paragraph 4.", o="O7"),
              ev(MC("What instrument was the writer learning?", "the guitar", ["the piano", "the drums"], o="O7", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("Which city does the writer want to visit?", "Kyoto", ["Tokyo", "Hue"], o="O7", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “I ___ where you are reading this”. Type one word.", "wonder", "", "I wonder", sk=IL),
              F("Paragraph 4: “Are you still in ___ with him?”. Type one word.", "touch", "", "in touch", sk=IL)],
             W2("Read to write: write two questions to your future self.", [("asks questions", "\\?[\\s\\S]*\\?"), ("asks about the future", "\\b(will you|are you|do you|have you)\\b")],
                "Are you still living in Hanoi? Will you be working as a doctor soon?")),
    "9.9": R("Story extract", "Read an extract from a story and notice how the writer shows feelings through actions and dialogue.", "Lesson 9.9 (LB pp. 204–207)", "What if your family wants a different future for you?",
             [["chopsticks", "two thin sticks for eating"], ["wink", "close one eye quickly as a friendly signal"], ["creep", "move quietly and slowly"], ["lemongrass", "a plant used to give flavour to food"]],
             "As you read, find how each person feels – without the writer telling you directly.",
             MC("What is the story about?", "a boy who wants to cook but whose father wants him to be an engineer", ["a cooking competition", "a family holiday"], o="O9", skill=FI, reason="The whole text."),
             [ev(MC("What does Minh say he can do?", "cook", ["build bridges", "swim"], o="O9", skill=RD, reason="Paragraph 2."), 2),
              EVQ("In which paragraph does Minh cook at night?", 4, 5, "Paragraph 4.", o="O9"),
              ev(MC("What does Father do when Minh says he can cook?", "sighs and puts down his chopsticks", ["laughs", "leaves the room"], o="O9", skill=FI, reason="Paragraph 3."), 3),
              ev(MC("What does Father say about the soup?", "too much salt, but not bad", ["it is perfect", "it is terrible"], o="O9", skill=FI, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “Minh ___ at his bowl of rice.” Type one word.", "stared", "", "showing feelings", sk=FI),
              F("Paragraph 4: “He ___ made Grandma's fish soup from memory”. Type one word.", "secretly", "", "secretly", sk=FI)],
             W2("Read to write: write two sentences that show a character is nervous without using the word 'nervous'.", [("shows an action", "\\b(shaking|shook|stared|bit|tapped|looked|whispered|swallowed|sweating)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Lan's hands were shaking as she opened the envelope. She bit her lip and stared at the first line.")),
}

STOPS = {
    "9.1": [K("O1", "In the survey, what was the most popular answer?", "something in technology", "farming", "teaching", "technology."),
            K("O1", "Which word means “the money you are paid for a job”?", "salary", "career", "ambition", "salary."),
            K("O1", "We use who for …", "people", "things", "places", "people."),
            K("O1", "My aunt is a nurse ___ works at night.", "who", "which", "what", "who."),
            K("O1", "I'd like a job ___ lets me travel.", "which", "who", "where", "which."),
            K("O1", "I'd earn a good salary, ___ would be nice.", "which", "that", "what", "which for the whole idea."),
            K("O1", "Which sentence is correct?", "She is a lawyer who works in Hanoi.", "She is a lawyer which works in Hanoi.", "She is a lawyer what works in Hanoi.", "who for people.")],
    "9.2": [K("O2", "In the article, how many books did the bookshop company offer?", "500", "40", "20", "500."),
            K("O2", "Which idiom means “suddenly and unexpectedly”?", "out of the blue", "over the moon", "raise money", "out of the blue."),
            K("O2", "Although joins two ideas …", "in one sentence", "in two sentences", "with but", "one sentence."),
            K("O2", "The village couldn't ___ a library.", "afford", "raise", "donate", "afford."),
            K("O2", "The students decided to ___ money.", "raise", "rise", "arise", "raise."),
            K("O2", "When she heard the news, she was over the ___.", "moon", "sun", "blue", "moon."),
            K("O2", "Which sentence is correct?", "They raised a lot. However, they needed more.", "They raised a lot. Although, they needed more.", "They raised a lot, however although they needed more.", "However.")],
    "9.3": [K("O3", "In the article, which report is more reliable?", "Report B", "Report A", "neither", "Report B."),
            K("O3", "Which word means “letting personal opinions affect your judgement”?", "bias", "evidence", "candidate", "bias."),
            K("O3", "A participle clause can replace …", "who / which + be + -ing", "a question", "a whole paragraph", "relative clause."),
            K("O3", "I saw a player ___ towards the goal.", "running", "ran", "runs", "-ing."),
            K("O3", "Fans ___ red shirts sang loudly.", "wearing", "wore", "wear", "-ing."),
            K("O3", "The boy ___ by the door is the captain.", "standing", "stood", "stands", "-ing."),
            K("O3", "Which sentence is correct?", "People waiting outside could hear the noise.", "People waited outside could hear the noise.", "People who waiting outside could hear the noise.", "participle clause.")],
    "9.4": [K("O4", "In the feature, what did Hoang win last year?", "two gold medals", "a car", "a scholarship", "gold medals."),
            K("O4", "Which word means “a person who gives help and advice over time”?", "mentor", "refugee", "ambassador", "mentor."),
            K("O4", "In reported speech, the present simple usually becomes …", "the past simple", "the future", "the present perfect", "past simple."),
            K("O4", "'I train every day.' → She said she ___ every day.", "trained", "trains", "has trained", "trained."),
            K("O4", "'I've won three races.' → She said she ___ won three races.", "had", "has", "have", "had."),
            K("O4", "'I'm enjoying it.' → He said he ___ enjoying it.", "was", "is", "has been", "was."),
            K("O4", "Which sentence is correct?", "He told me that he had won.", "He said me that he had won.", "He told that he has won.", "tell + person.")],
    "9.5": [K("O5", "In the article, who also uses visualisation?", "athletes", "doctors", "teachers", "athletes."),
            K("O5", "Which word means “form a picture of something in your mind”?", "visualise", "release", "weaken", "visualise."),
            K("O5", "The future continuous is …", "will be + -ing", "will + past participle", "be going to", "will be + -ing."),
            K("O5", "Stress can ___ your blood pressure.", "raise", "rise", "arise", "raise."),
            K("O5", "Laughing ___ chemicals that make you feel good.", "releases", "relieves", "realises", "releases."),
            K("O5", "Ten years from now, I will be ___ medicine.", "studying", "study", "studied", "-ing."),
            K("O5", "What does the writer say about mistakes?", "they are part of learning", "you must never make them", "they mean you will fail", "part of learning.")],
    "9.6": [K("O6", "In the article, who designed an app?", "Mai", "Quan", "Linh", "Mai."),
            K("O6", "Which word means “wanting very much to be successful”?", "ambitious", "curious", "grateful", "ambitious."),
            K("O6", "Adjectives with dependent prepositions should be …", "learned together", "guessed", "used with any preposition", "learned together."),
            K("O6", "She is very proud ___ her app.", "of", "for", "with", "of."),
            K("O6", "He is capable ___ swimming two kilometres.", "of", "to", "for", "of."),
            K("O6", "I'm nervous ___ speaking in public.", "about", "for", "of", "about."),
            K("O6", "Which sentence is correct?", "She is very good at maths.", "She is very good in maths.", "She is very good on maths.", "good at.")],
    "9.7": [K("O7", "In the model letter, what does the writer hope to study?", "architecture", "medicine", "music", "architecture."),
            K("O7", "Which word means “a qualification from a university”?", "degree", "ambition", "goal", "degree."),
            K("O7", "A letter to your future self is …", "informal and friendly", "very formal", "a report", "informal."),
            K("O7", "I ___ what you will be doing.", "wonder", "wander", "wondering", "wonder."),
            K("O7", "Are you still in ___ with Nam?", "touch", "contact of", "hand", "in touch."),
            K("O7", "When you ___ 14, you wanted to be a vet.", "were", "are", "will be", "were."),
            K("O7", "Which is the best closing?", "Best wishes, Me at 14", "Yours faithfully", "To whom it may concern", "friendly closing.")],
    "9.9": [K("O9", "In the story, what did Minh cook at night?", "Grandma's fish soup", "fried rice", "a cake", "fish soup."),
            K("O9", "Which word means “look at something for a long time”?", "stare", "sigh", "taste", "stare."),
            K("O9", "Writers often show feelings through …", "actions and dialogue", "long lists", "titles only", "actions and dialogue."),
            K("O9", "Father ___ and put down his chopsticks.", "sighed", "signed", "sight", "sighed."),
            K("O9", "A professional cook is a ___.", "chef", "chief", "chief cook's", "chef."),
            K("O9", "He made the soup ___, without his parents knowing.", "secretly", "loudly", "happily", "secretly."),
            K("O9", "How does Grandma show she supports Minh?", "she winks at him", "she shouts at Father", "she leaves the table", "winks.")],
}

# ------------------------------------------------------------------ Unit Test
T55t = L("Track 55 · Achieving your dreams", "A sports journalist talks about the runner Tegla Loroupe.", "cup:ge9/track55", [{"e": "🏃‍♀️", "t": "Runner"}, {"e": "🕊️", "t": "Peace"}])
T54t = L("Track 54 · Would you be good at ...?", "Two people discuss three candidates for a design job.", "cup:ge9/track54", [{"e": "🙋", "t": "Candidates"}, {"e": "🎨", "t": "Design"}])
T53t = L("Track 53 · Two witnesses", "Two students discuss two witness statements about the same incident.", "cup:ge9/track53", [{"e": "🔍", "t": "Evidence"}, {"e": "☂️", "t": "Umbrella"}])
T57t = L("Track 57 · Young achievers", "Indah and Reza plan a presentation.", "cup:ge9/track57", [{"e": "⛵", "t": "Sailing"}, {"e": "🔋", "t": "Inventor"}])
LA1 = [MC("Where is Tegla Loroupe from?", "a village in the Rift Valley in Kenya", ["Nairobi", "a town in Uganda"], reason="from a village in the Rift Valley, 600 kilometres north of Nairobi"),
       MC("How far did she run to school from the age of six?", "ten kilometres", ["one kilometre", "six kilometres"], reason="she ran ten kilometres, from the age of 6"),
       MC("Why did nobody think she would be good?", "she was so small", ["she was too old", "she was ill"], reason="nobody thought she would be good because she was so small"),
       C("Complete the summary. (2 marks)", "Tegla won the first {0} she entered, in New York. Later she organised Peace Marathons to help stop {1} between tribes.", ["marathon", "conflicts|fighting|conflict"], "", "marathon / conflicts", sk=LI)]
LA2 = [MC("How much experience does Candidate A have?", "just a couple of years", ["thirty years", "ten years"], reason="just a couple of years, I think"),
       MC("Why is Karina worried about Candidate B?", "she might not fit in because of her age", ["she has no experience", "she was rude"], reason="the difference in age. Would she fit in?"),
       MC("What did Candidate C get last year?", "a design award", ["a new car", "a degree"], reason="She got a design award from the Society of Art and Design only last year."),
       C("Complete the summary. (2 marks)", "Candidate C is a team {0}, but she can also supervise others. Karina says she didn't look the {1}.", ["player", "part"], "", "player / part", sk=LI)]
LB1 = [MC("Where did the incident happen?", "near Delancey Street and Lyle Street", ["in a park", "at a bus station"], reason="A man was walking along Delancey Street. Another man was coming from Lyle Street"),
       MC("What did the second man ask the first man?", "the time", ["the way", "for money"], reason="asked him the time"),
       MC("What did the first man raise, according to one witness?", "his umbrella", ["his hand", "his phone"], reason="saw him raise his umbrella"),
       C("Complete the summary. (2 marks)", "One witness was close enough to {0} exactly what was said. The students think this statement is more {1}.", ["hear", "reliable"], "", "hear / reliable", sk=LI)]
LB2 = [MC("Where is Laura Dekker from?", "the Netherlands", ["Indonesia", "the USA"], reason="she's from the Netherlands"),
       MC("How old was Jacob when he started university?", "10", ["15", "18"], reason="He started studying at university when he was 10!"),
       MC("What did Kelvin Doe use to make a generator?", "things that had been thrown away", ["new parts from a shop", "a kit from his school"], reason="using stuff that had been thrown away"),
       C("Complete the summary. (2 marks)", "Indah is very {0} of passing her maths exam. Reza is nervous about talking in {1}.", ["proud", "public"], "", "proud / public", sk=LI)]
TXA = """The Girl Who Wouldn't Stop Asking
When Tran Thi Ha was nine, she asked her teacher why the river near her village in Nghe An changed colour after it rained. The teacher didn't know, so Ha decided to find out herself.
She started collecting water samples in old jam jars, which she kept under her bed. Her mother, who was worried about the smell, often told her to throw them away. Ha refused.
At 15, Ha won a national science prize for her project showing that soil washed from a nearby hillside was making the river dirty. She said she had been working on it for six years.
Today she is studying environmental science at university. 'People think achievements happen suddenly,' she says. 'They don't. Mine started with one question and a lot of jam jars.'"""
TXB = """Coach at Sixteen
Every Saturday morning, sixteen-year-old Bao gets up at six o'clock to coach a football team of ten-year-olds in his neighbourhood in Da Nang.
Two years ago, the local club didn't have enough adult coaches, so the younger children had nowhere to play. Bao, who had played for the club since he was seven, offered to help.
At first, it wasn't easy. 'The kids didn't listen to me,' he said. 'They thought I was too young.' But Bao was patient. He planned every training session carefully and learned the name of every player.
Last month, his team won the city's under-11 cup. The club director said that Bao was one of the best coaches they had ever had. 'I'm proud of them,' says Bao, 'but I'm even prouder that they love football now.'"""
RA = [MC("What did Ha ask her teacher when she was nine?", "why the river changed colour after rain", ["how to swim", "where rain comes from"], reason="why the river near her village in Nghe An changed colour after it rained"),
      MC("Where did Ha keep her water samples?", "under her bed", ["at school", "in the kitchen"], reason="which she kept under her bed"),
      MC("Why did her mother tell her to throw them away?", "she was worried about the smell", ["they were dangerous", "they were too heavy"], reason="who was worried about the smell"),
      MC("What was making the river dirty?", "soil washed from a hillside", ["rubbish from a factory", "plastic bags"], reason="soil washed from a nearby hillside was making the river dirty"),
      MC("What is Ha doing today?", "studying environmental science at university", ["teaching at a primary school", "working on a farm"], reason="Today she is studying environmental science at university."),
      F("In paragraph 2, which word means 'said no; would not do something'? Type it.", "refused", "", "refused", sk=RD),
      C("Evidence (2 marks): did Ha's teacher know the answer to her question? Type yes or no, then copy the words that show it.", EV, ["no", "/the teacher didn't know/i || The teacher didn't know"], "", "no – “The teacher didn't know”.", sk=RD),
      C("Evidence (2 marks): does Ha think achievements happen suddenly? Type yes or no, then copy the words that show it.", EV, ["no", "/they don't/i || They don't"], "", "no – “They don't”.", sk=RD)]
RB = [MC("How old are the children Bao coaches?", "ten", ["sixteen", "seven"], reason="a football team of ten-year-olds"),
      MC("Why did Bao offer to help?", "the club didn't have enough adult coaches", ["he was paid a lot", "his teacher told him to"], reason="the local club didn't have enough adult coaches"),
      MC("How long had Bao played for the club?", "since he was seven", ["for one year", "since last month"], reason="who had played for the club since he was seven"),
      MC("What did the team win last month?", "the city's under-11 cup", ["a national prize", "a scholarship"], reason="his team won the city's under-11 cup"),
      MC("What is Bao even prouder of?", "that the children love football now", ["that he is famous", "that he won money"], reason="I'm even prouder that they love football now"),
      F("In paragraph 3, which word means 'able to wait calmly'? Type it.", "patient", "", "patient", sk=RD),
      C("Evidence (2 marks): did the children listen to Bao at first? Type yes or no, then copy the words that show it.", EV, ["no", "/the kids didn't listen to me/i || The kids didn't listen to me"], "", "no – “The kids didn't listen to me”.", sk=RD),
      C("Evidence (2 marks): does the club director think Bao is a good coach? Type yes or no, then copy the words that show it.", EV, ["yes", "/one of the best coaches they had ever had/i || one of the best coaches they had ever had"], "", "yes – “one of the best coaches they had ever had”.", sk=RD)]
GA = [F("Use of English: My aunt is a nurse ___ works at night.", "who|that", "", "who", sk=RC), F("Use of English: The village couldn't ___ a library.", "afford", "", "afford", sk=EC),
      F("Use of English: I saw a player ___ towards the goal. (run)", "running", "", "running", sk=PT), F("Use of English: 'I train every day.' → She said she ___ every day.", "trained", "", "trained", sk=RS),
      F("Use of English: Stress can ___ your blood pressure.", "raise|increase", "", "raise", sk=MP), F("Use of English: She is very proud ___ her app.", "of", "", "of", sk=DP),
      F("Use of English: I ___ what you will be doing.", "wonder", "", "wonder", sk=IL), F("Use of English: Father ___ and put down his chopsticks. (sigh)", "sighed", "", "sighed", sk=FI),
      F("Use of English: I'd earn a good salary, ___ would be nice.", "which", "", "which", sk=RC),
      MC("Use of English: Choose the correct sentence.", "He told me that he had won the race.", ["He said me that he had won the race.", "He told that he has won the race."], reason="tell + person")]
GB = [F("Use of English: I'd like a job ___ lets me travel.", "which|that", "", "which", sk=RC), F("Use of English: The email came completely out of the ___.", "blue", "", "blue", sk=EC),
      F("Use of English: Fans ___ red shirts sang loudly. (wear)", "wearing", "", "wearing", sk=PT), F("Use of English: 'I've won three races.' → She said she ___ won three races.", "had", "", "had", sk=RS),
      F("Use of English: Ten years from now, I will be ___ medicine. (study)", "studying", "", "studying", sk=MP), F("Use of English: I'm nervous ___ speaking in public.", "about", "", "about", sk=DP),
      F("Use of English: Are you still in ___ with Nam?", "touch", "", "touch", sk=IL), F("Use of English: Minh ___ at his plate and said nothing. (stare)", "stared", "", "stared", sk=FI),
      F("Use of English: He is capable ___ swimming two kilometres.", "of", "", "of", sk=DP),
      MC("Use of English: Choose the correct sentence.", "She is a lawyer who works in Hanoi.", ["She is a lawyer which works in Hanoi.", "She is a lawyer what works in Hanoi."], reason="who for people")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about a job you would like. Use who, which or that.",
            [("uses who / which / that", "\\b(who|which|that)\\b"), ("adds detail", "\\b\\w+\\b[\\s\\S]{15,}")],
            "I'd like to be a doctor who works with children in the countryside.", words=6, sent=(1, 1), o="O1", hint="I'd like to be a … who …")
    q28 = W("Q28 (2 marks). Write TWO sentences about an achievement: one reported statement and one with an adjective + preposition (proud of, good at, nervous about …).",
            [("reported statement", "\\b(said|told)\\b[\\s\\S]*\\b(was|were|had|would|could)\\b"), ("adjective + preposition", "\\b(proud of|good at|nervous about|worried about|interested in|capable of|grateful to|famous for)\\b")],
            "My sister said she had passed her driving test. We are all very proud of her.", words=12, sent=(2, 2), o="O4", hint="She said she had … · I'm proud of …")
    q29 = W("Q29 (6 marks). Write an informal letter (100–120 words) to yourself in ten years' time. Ask about your studies or work, your hobbies and your friends, remind yourself of your life now and say what you hope you will be doing.",
            [("Content: future questions", "\\b(will you|are you|do you|have you)\\b"), ("Content: life now", "\\b(now|at the moment|right now|when you were|this year)\\b"),
             ("Organisation: greeting", "^\\s*(dear|hi|hello)\\b"), ("Organisation: closing", "\\b(best wishes|love|take care|see you)\\b"),
             ("Language: future continuous", "\\bwill be \\w+ing\\b"), ("Language: relative clauses or adjective + preposition", "\\b(who|which|proud of|good at|interested in|nervous about)\\b")],
            "Dear Me in ten years, How are you? Right now I'm 14 and I'm sitting in my classroom in Can Tho. I wonder what you will be doing when you read this. Are you studying at university, or will you be working already? I hope you are still interested in photography. At the moment I take photos of birds every weekend. Do you remember Linh, who sat next to you in Year 9? Are you still in touch with her? I'm proud of you, whatever you are doing. Please don't forget your dream of travelling around Asia. Best wishes, Me at 14",
            words=90, sent=(6, 16), o="O7", hint="Dear Me … · Are you still …? · I wonder what you will be doing … · Best wishes")
    return [q27, q28, q29]


TESTS = {9: (paper((T55t, LA1), (T54t, LA2), TXA, RA, GA, writing_set()), paper((T53t, LB1), (T57t, LB2), TXB, RB, GB, writing_set()))}
