# -*- coding: utf-8 -*-
"""Camday ESL Stage 8 · Unit 7 Figures from the past: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE8 recordings (Tracks 47–52); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

PC, TH, VP, PP, RC, RS = "Past simple and past continuous", "Talking about history", "Verbs followed by prepositions", "The past perfect", "Relative clauses in information texts", "Reported speech with the past perfect"
BI, DI = "Writing a biography", "Writing dialogue"

# ================================================================== 7.1 past simple / past continuous (Track 47)
T47 = L("Track 47 · Interesting people from history", "A radio presenter asks people which figures from history they find most interesting.", "cup:ge8/track47",
        [{"e": "🕊️", "t": "Leaders"}, {"e": "🧭", "t": "Explorers"}, {"e": "👑", "t": "Rulers"}])
L71 = lis([MC("Listen to Track 47. Why does the young woman choose Gandhi?", "he helped to bring independence to India", ["he was a famous explorer", "he was a king"], o="O1", skill=LI, reason="He helped to bring about independence for India."),
           MC("Listen again. When did India become independent?", "in 1947", ["in 1917", "in 1974"], o="O1", skill=LI, reason="India became independent in 1947."),
           MC("Listen again. When did the boy come across the story of Ibn Battuta?", "while he was doing a project about explorers", ["while he was on holiday", "when he was watching TV"], o="O1", skill=PC, reason="We were doing a project at school about great explorers when I came across a story about Ibn Battuta."),
           MC("Listen again. What did Ibn Battuta do while he was staying in India, China and the Maldives?", "he worked as a judge", ["he built ships", "he taught languages"], o="O1", skill=PC, reason="While he was staying in India, China and in the Maldives … he worked as a judge."),
           MC("Listen again. What did Queen Elizabeth I bring to England?", "40 years of peace", ["a new language", "a great empire in Asia"], o="O1", skill=LI, reason="she brought 40 years of peace to England")], T47)
P71 = [F("Example: We were doing a project when I found his story.\nNow you: While he was ___ in India, he worked as a judge. (stay)", "staying", "", "was + -ing", sk=PC),
       F("She was reading when the lights ___ out. (go)", "went", "", "interruption: past simple", sk=PC), F("What ___ you doing when I called?", "were", "", "were you doing", sk=PC),
       F("I ___ across the story while I was reading. (come)", "came", "", "past simple", sk=PC), F("They were sailing ___ the storm started.", "when", "", "when + past simple", sk=PC),
       F("___ she was travelling, she wrote a diary.", "While", "", "while + past continuous", sk=PC),
       F("Type the word: a person who travels to places nobody knows well.", "explorer|an explorer", "e…", "explorer", sk="Vocabulary"),
       # Practice
       F("He ___ not listening when the teacher explained. (be)", "was", "", "was not + -ing", sk=PC), F("While we ___ waiting for the bus, it started to rain. (be)", "were", "", "were waiting", sk=PC),
       F("I ___ my leg while I was playing football. (break)", "broke", "", "broke", sk=PC),
       F("Find the mistake. Type the whole sentence correctly: “While I walked home, I was seeing an accident.”", "While I was walking home, I saw an accident", "", "long action: past continuous; short: past simple", sk=PC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “They was playing when it started to rain.”", "They were playing when it started to rain", "", "they were", sk=PC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “What did you do when I was calling?”", "What were you doing when I called?|What were you doing when I called", "", "were you doing … called", sk=PC, d="H"),
       F("Type the word: freedom from control by another country.", "independence", "i…", "independence", sk="Vocabulary"),
       F("Type the word: being brave.", "courage|bravery", "c…", "courage", sk="Vocabulary"),
       C("Complete the story.", "Ibn Battuta {0} (sail) along the coast when a storm {1} (start). While the sailors {2} (try) to save the ship, he {3} (lose) everything.",
         ["was sailing", "started", "were trying", "lost"], "past simple / continuous", "was sailing / started / were trying / lost", sk=PC, d="H"),
       F("Practice: The phone rang while I ___ a shower. (have)", "was having", "", "was having", sk=PC),
       # Advanced
       F("Finish the sentence: I was walking to school when …", "/^i was walking to school when\\s+\\w+/i", "… when I saw …", "I was walking to school when I saw an old friend.", sk=PC, d="H",
         ans="I was walking to school when I saw an old friend."),
       F("Write one sentence starting with While … about something that happened to you.", "/^while (i|we|my|he|she|they) (was|were) \\w+ing\\b[\\s\\S]*,/i", "While I was …, …", "While we were visiting Hue, it started to rain.", sk=PC, d="H",
         ans="While we were visiting Hue, it started to rain."),
       W("Write 3–4 sentences about an interesting thing that happened to you. Use the past continuous for the background and the past simple for what happened, with when or while.",
         [("uses the past continuous", "\\b(was|were) \\w+ing\\b"), ("uses the past simple", "\\b(\\w+ed|saw|went|came|found|met|heard|took|fell|broke|lost)\\b"), ("uses when or while", "\\b(when|while)\\b")],
         "Last summer, my family was travelling to Da Lat. While we were driving through the mountains, we saw a group of monkeys by the road. My dad stopped the car and we took some photos.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I ___ reading when you called. (be)", "was", "", "was reading", sk=PC),
       F("Review: While she was cooking, she ___ her finger. (cut)", "cut", "", "cut", sk=PC),
       MC("Review: which sentence is correct?", "We were having dinner when the lights went out.", ["We had dinner when the lights were going out.", "We were having dinner when the lights were go out."], o="O1", skill=PC, reason="long action + short interruption."),
       ]
BANK_71 = {"r": L71[:2] + P71[0:5], "p": L71[2:] + P71[5:16], "a": P71[16:19], "m": P71[19:]}

# ================================================================== 7.2 born to lead (light, reading)
P72 = [F("In AD 40, the sisters ___ a rebellion. (lead)", "led", "", "led", sk=TH), F("___ that time, the region was ruled by the Han dynasty.", "At", "", "at that time", sk=TH),
       F("Three years ___, the rebellion was defeated.", "later", "", "three years later", sk=TH), F("Type the word: a fight against the people in power.", "rebellion|a rebellion", "r…", "rebellion", sk="Vocabulary"),
       MC("Why were many people angry two thousand years ago?", "they paid heavy taxes", ["there was no rain", "the sisters were cruel"], o="O2", skill=RD, reason="the people paid heavy taxes, and many were angry"),
       MC("Which sentence uses the passive?", "The region was ruled by the Han dynasty.", ["The sisters led a rebellion.", "They took control of sixty towns."], o="O2", skill=TH, reason="was ruled = passive"),
       F("Find the mistake. Type the whole sentence correctly: “In AD 40, the sisters leaded a rebellion.”", "In AD 40, the sisters led a rebellion", "", "led", sk=TH, d="H"),
       F("Write one sentence about what makes a great leader.", "/\\b(brave|courage|listen|honest|kind|fair|inspire|example|strong|clever|determined)\\b/i", "A great leader is someone who …", "A great leader is someone who listens to people and is brave in difficult times.", sk=TH, d="H",
         ans="A great leader is someone who listens to people and is brave in difficult times.")]
BANK_72 = {"r": P72[:7], "p": P72[7:]}

# ================================================================== 7.3 verbs + prepositions (Track 48)
T48 = L("Track 48 · Who will be remembered?", "Students explain on a podcast why they think a modern leader will be remembered.", "cup:ge8/track48",
        [{"e": "🗳️", "t": "Election"}, {"e": "😷", "t": "Pandemic"}, {"e": "🌊", "t": "Climate change"}])
L73 = lis([MC("Listen to Track 48. What did the leader succeed in doing at the age of 37?", "winning an election to become prime minister", ["writing a book", "climbing a mountain"], o="O3", skill=VP, reason="she succeeded in winning the election to become prime minister of her country at the age of 37"),
           MC("Listen again. Why did people vote for her?", "she believed in making things better for ordinary people", ["she was very rich", "she was famous on TV"], o="O3", skill=VP, reason="she believed in making things better for ordinary people"),
           MC("Listen again. What kind of health service did she want?", "one you can rely on", ["a very cheap one", "one only for children"], o="O3", skill=VP, reason="there should be a health service you can rely on"),
           MC("Listen again. How did she deal with the pandemic?", "she acted quickly and closed the borders", ["she did nothing", "she left the country"], o="O3", skill=VP, reason="She acted quickly to prevent the virus from spreading, closing the country's borders"),
           MC("Listen again. How much money did her government give to help people in Fiji?", "150 million dollars", ["15 million dollars", "1.5 million dollars"], o="O3", skill=LI, reason="her government has given 150 million dollars to help people in Fiji")], T48)
P73 = [F("Example: She succeeded in becoming president.\nNow you: She believed ___ helping everyone.", "in", "", "believe in", sk=VP),
       F("You can always rely ___ her.", "on", "", "rely on", sk=VP), F("She dealt ___ the problem quickly.", "with", "", "deal with", sk=VP),
       F("Students voted ___ her because she listened.", "for", "", "vote for", sk=VP), F("She insisted ___ cleaning the playground every week.", "on", "", "insist on", sk=VP),
       F("The new rule prevented litter ___ blowing into the river.", "from", "", "prevent … from", sk=VP),
       F("Type the word: choose someone by voting.", "elect", "e…", "elect", sk="Vocabulary"),
       # Practice
       F("People respected her ___ working so hard.", "for", "", "respect … for", sk=VP), F("The farmers depend ___ the rain.", "on", "", "depend on", sk=VP),
       F("I don't agree ___ you.", "with", "", "agree with", sk=VP),
       F("Find the mistake. Type the whole sentence correctly: “She succeeded to win the election.”", "She succeeded in winning the election", "", "succeed in + -ing", sk=VP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “You can rely in me.”", "You can rely on me", "", "rely on", sk=VP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She insisted on to help.”", "She insisted on helping", "", "insist on + -ing", sk=VP, d="H"),
       F("Type the word: something good that you have done with effort.", "achievement|an achievement", "a…", "achievement", sk="Vocabulary"),
       F("Type the words: do what you ask others to do. (three words)", "lead by example", "l… b… e…", "lead by example", sk="Vocabulary"),
       C("Complete the speech.", "I believe {0} fairness. If you vote {1} me, I will deal {2} your problems quickly, and you can always rely {3} me.",
         ["in", "for", "with", "on"], "verbs + prepositions", "in / for / with / on", sk=VP, d="H"),
       F("Practice: He apologised ___ being late.", "for", "", "apologise for", sk=VP),
       # Advanced
       F("Write one sentence about a person you can rely on.", "/\\b(rely|relies|relied) on\\b/i", "I can always rely on my …", "I can always rely on my older brother.", sk=VP, d="H",
         ans="I can always rely on my older brother."),
       F("Write one sentence with 'succeed in' + -ing.", "/\\bsucceed(s|ed)? in \\w+ing\\b/i", "She succeeded in …ing …", "Our class succeeded in raising money for the library.", sk=VP, d="H",
         ans="Our class succeeded in raising money for the library."),
       W("Describe a leader you admire (a real person or someone at your school) in 3–4 sentences. Use at least three verbs followed by prepositions.",
         [("uses a verb + preposition", "\\b(believe(s|d)? in|rel(y|ies|ied) on|deal(s|t)? with|succeed(s|ed)? in|insist(s|ed)? on|prevent(s|ed)? \\w+ from|respect(s|ed)? \\w+ for|vote(s|d)? for|depend(s|ed)? on)\\b"),
          ("uses three", "(\\b(believe(s|d)? in|rel(y|ies|ied) on|deal(s|t)? with|succeed(s|ed)? in|insist(s|ed)? on|from|respect(s|ed)? \\w+ for|vote(s|d)? for|depend(s|ed)? on)\\b[\\s\\S]*){3}")],
         "Our head teacher is a great leader. She believes in giving every student a chance. When there is a problem, she deals with it calmly, and all the teachers rely on her.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: Who did you vote ___?", "for", "", "vote for", sk=VP),
       F("Review: I believe ___ you!", "in", "", "believe in", sk=VP),
       MC("Review: which sentence is correct?", "She succeeded in becoming captain.", ["She succeeded to become captain.", "She succeeded on becoming captain."], o="O3", skill=VP, reason="succeed in + -ing."),
       ]
BANK_73 = {"r": L73[:2] + P73[0:5], "p": L73[2:] + P73[5:16], "a": P73[16:19], "m": P73[19:]}

# ================================================================== 7.4 past perfect (Track 49)
T49 = L("Track 49 · Who do we remember?", "A teacher asks the class about famous artists, musicians and writers.", "cup:ge8/track49",
        [{"e": "🎨", "t": "Painters"}, {"e": "🎼", "t": "Composers"}, {"e": "📜", "t": "Poets"}])
L74 = lis([MC("Listen to Track 49. Who painted the Mona Lisa?", "Leonardo da Vinci", ["Michelangelo", "Monet"], o="O4", skill=LI, reason="That was Leonardo da Vinci, wasn't it?"),
           MC("Listen again. What was Michelangelo?", "both a sculptor and a painter", ["only a painter", "a composer"], o="O4", skill=LI, reason="he was both a sculptor and a painter"),
           MC("Listen again. How did Monet paint?", "outside and quickly, to give an impression", ["slowly in a studio", "only at night"], o="O4", skill=LI, reason="He painted outside, not in a studio, and he painted quickly to give an impression."),
           MC("Listen again. Where was Mozart from?", "Austria", ["Germany", "Italy"], o="O4", skill=LI, reason="I think Mozart was from Austria."),
           MC("Listen again. Which Bashō poem had the boy read?", "the one about a frog jumping into water", ["one about the moon", "one about a cherry tree"], o="O4", skill=LI, reason="The one about the frog jumping into the water.")], T49)
P74 = [F("Example: By the age of five, Mozart had written his first pieces.\nNow you: He had ___ his sister play before he started lessons. (watch)", "watched", "", "had watched", sk=PP),
       F("When he arrived in London, he had already ___ for kings. (perform)", "performed", "", "had performed", sk=PP),
       F("She ___ seen the painting before. (not)", "hadn't|had not", "", "hadn't seen", sk=PP), F("They ___ already left when we arrived.", "had", "", "had left", sk=PP),
       F("He had ___ three symphonies by the age of twelve. (write)", "written", "", "had written", sk=PP),
       F("When I got to the concert, it ___ already started.", "had", "", "had started", sk=PP),
       F("Type the word: a person who writes music.", "composer|a composer", "c…", "composer", sk="Vocabulary"),
       # Practice
       F("By 1791, he had ___ more than 600 works. (compose)", "composed", "", "had composed", sk=PP), F("I ___ never seen an opera before last week.", "had", "", "had never seen", sk=PP),
       F("When we arrived, the film had already ___. (begin)", "begun", "", "had begun", sk=PP),
       F("Find the mistake. Type the whole sentence correctly: “When I arrived, the concert has already started.”", "When I arrived, the concert had already started", "", "had started", sk=PP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He had wrote his first song by the age of six.”", "He had written his first song by the age of six", "", "had written", sk=PP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She didn't had seen it before.”", "She hadn't seen it before|She had not seen it before", "", "hadn't seen", sk=PP, d="H"),
       F("Type the word: a natural ability to do something well.", "talent|a talent", "t…", "talent", sk="Vocabulary"),
       F("Type the word: a very great work of art.", "masterpiece|a masterpiece", "m…", "masterpiece", sk="Vocabulary"),
       C("Complete the story.", "When Lan arrived at the theatre, the show {0} (already start). She {1} (never see) water puppets before. By the end, she {2} (decide) to learn more, and her brother {3} (fall) asleep!",
         ["had already started", "had never seen", "had decided", "had fallen"], "past perfect", "had already started / had never seen / had decided / had fallen", sk=PP, d="H"),
       F("Practice: By the time I finished, everyone ___ gone home.", "had", "", "had gone", sk=PP),
       # Advanced
       F("Finish the sentence: When I got to school, …", "/^when i got to school,?\\s+[\\s\\S]*\\bhad\\s+(already\\s+|just\\s+)?\\w+(ed|en|n|t|ne)\\b/i", "… the lesson had already …", "When I got to school, the lesson had already started.", sk=PP, d="H",
         ans="When I got to school, the lesson had already started."),
       F("Write one sentence about something you had never done before last year.", "/\\bhad never \\w+(ed|en|n|t|ne)\\b/i", "Before last year, I had never …", "Before last year, I had never been on a plane.", sk=PP, d="H",
         ans="Before last year, I had never been on a plane."),
       W("Write 3–4 sentences about a famous artist, musician or writer. Use the past perfect at least twice to talk about earlier events.",
         [("uses the past perfect", "\\bhad (already |never |just )?\\w+(ed|en|n|t|ne)\\b"), ("uses it twice", "(\\bhad (already |never |just )?\\w+(ed|en|n|t|ne)\\b[\\s\\S]*){2}")],
         "Van Gogh had painted more than 800 pictures by the time he died. He had sold only one or two of them. After his death, people realised he had been a great artist.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: The bus ___ left when I arrived.", "had", "", "had left", sk=PP),
       F("Review: I had ___ heard of him before. (never)", "never", "", "had never heard", sk=PP),
       MC("Review: which sentence is correct?", "When we arrived, the film had started.", ["When we arrived, the film has started.", "When we had arrived, the film started already had."], o="O4", skill=PP, reason="earlier past → had + past participle."),
       ]
BANK_74 = {"r": L74[:2] + P74[0:5], "p": L74[2:] + P74[5:16], "a": P74[16:19], "m": P74[19:]}

# ================================================================== 7.5 golden age (light, reading)
P75 = [F("Al-Khwarizmi was a scholar ___ wrote about algebra.", "who", "", "who = people", sk=RC), F("Baghdad was a city ___ scholars met.", "where", "", "where = places", sk=RC),
       F("They built observatories, ___ helped them study the stars.", "which", "", "which = things", sk=RC), F("Type the word: a kind of mathematics that uses letters.", "algebra", "a…", "algebra", sk="Vocabulary"),
       MC("Why did scholars translate books into Arabic?", "so that knowledge was not lost", ["to sell them", "to hide them"], o="O5", skill=RD, reason="so that knowledge was not lost"),
       MC("Which word comes from the title of Al-Khwarizmi's book?", "algebra", ["algorithm", "alphabet"], o="O5", skill=RD, reason="The word 'algebra' comes from its title"),
       F("Find the mistake. Type the whole sentence correctly: “Ibn al-Haytham was a scientist which studied light.”", "Ibn al-Haytham was a scientist who studied light", "", "who = people", sk=RC, d="H"),
       F("Write one sentence about a city or person in history with who, which or where.", "/\\b(who|which|where)\\b/i", "… was a city where …", "Hue was a city where the Nguyen emperors lived.", sk=RC, d="H",
         ans="Hue was a city where the Nguyen emperors lived.")]
BANK_75 = {"r": P75[:7], "p": P75[7:]}

# ================================================================== 7.6 reported speech (Track 50)
T50 = L("Track 50 · A 3D exhibition", "Claudia tells her friend Lauren about an unusual art exhibition.", "cup:ge8/track50",
        [{"e": "🖼️", "t": "Paintings"}, {"e": "🌈", "t": "Holograms"}, {"e": "🦁", "t": "Moving lion"}])
L76 = lis([MC("Listen to Track 50. What did Claudia say when Lauren asked where she had been?", "she had been busy", ["she had been ill", "she had been on holiday"], o="O6", skill=RS, reason="Oh sorry, I've been busy."),
           MC("Listen again. Where was the exhibition?", "in Milan", ["in Rome", "in Paris"], o="O6", skill=LI, reason="the most fantastic exhibition in Milan"),
           MC("Listen again. Where had Lauren seen Leonardo's paintings before?", "only in books", ["in a museum", "on a school trip"], o="O6", skill=RS, reason="I've only seen his paintings in books."),
           MC("Listen again. Which of Leonardo's inventions were shown as holograms?", "a lion that moves and a flying machine", ["a car and a boat", "a clock and a telescope"], o="O6", skill=LI, reason="like a lion that moves and a flying machine"),
           MC("Listen again. What did Lauren ask about the exhibition?", "if it had finished or was still on", ["how much it cost", "who had made it"], o="O6", skill=RS, reason="Has the exhibition finished or is it still on?")], T50)
P76 = [F("Example: 'I've been busy.' → She said she had been busy.\nNow you: 'I saw the painting.' → He said he had ___ the painting. (see)", "seen", "", "had seen", sk=RS),
       F("'Have you seen it?' → She asked ___ I had seen it.", "if|whether", "", "if", sk=RS), F("'Where have you been?' → She asked where I ___ been.", "had", "", "had been", sk=RS),
       F("'I haven't been there.' → He said he ___ been there.", "hadn't|had not", "", "hadn't", sk=RS), F("'We went to Hue.' → They said they ___ gone to Hue.", "had", "", "had gone", sk=RS),
       F("'Have you finished?' → He asked if I ___ finished.", "had", "", "had finished", sk=RS),
       F("Type the word: a show of art or objects for people to see.", "exhibition|an exhibition", "e…", "exhibition", sk="Vocabulary"),
       # Practice
       F("'I've lost my key.' → She said she ___ lost her key.", "had", "", "had lost", sk=RS), F("'Did you enjoy it?' → He asked if I ___ enjoyed it.", "had", "", "had enjoyed", sk=RS),
       F("'I've never seen anything like it.' → She said she had ___ seen anything like it.", "never", "", "had never seen", sk=RS),
       F("Find the mistake. Type the whole sentence correctly: “She asked where had I been.”", "She asked where I had been", "", "statement word order", sk=RS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He said he has seen the film.”", "He said he had seen the film", "", "had seen", sk=RS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She asked me that I had finished.”", "She asked me if I had finished|She asked if I had finished", "", "asked if", sk=RS, d="H"),
       F("Type the word: a 3D picture made with light.", "hologram|a hologram", "h…", "hologram", sk="Vocabulary"),
       F("Type the word: very surprising and hard to believe.", "incredible", "i…", "incredible", sk="Vocabulary"),
       C("Report the conversation.", "Mai: 'I've been to Hoi An.' → Mai said she {0} been to Hoi An. Tuan: 'Have you seen the lanterns?' → Tuan asked {1} she had seen the lanterns. Mai: 'I took lots of photos.' → Mai said she {2} taken lots of photos. Tuan: 'Where did you stay?' → Tuan asked where she {3} stayed.",
         ["had", "if|whether", "had", "had"], "reported speech", "had / if / had / had", sk=RS, d="H"),
       F("Practice: 'I've finished.' → He said he ___ finished.", "had", "", "had finished", sk=RS),
       # Advanced
       F("Report this: 'I've visited the museum twice.' Start: She said …", "/^she said (that )?she had visited the museum twice\\.?$/i", "She said she had …", "She said she had visited the museum twice.", sk=RS, d="H",
         ans="She said she had visited the museum twice."),
       F("Report this question: 'Have you ever seen a hologram?' Start: He asked me …", "/^he asked (me )?(if|whether) i had ever seen a hologram\\.?$/i", "He asked me if I had …", "He asked me if I had ever seen a hologram.", sk=RS, d="H",
         ans="He asked me if I had ever seen a hologram."),
       W("Report a short conversation you had with a friend about something they had done (3–4 sentences). Use said and asked with the past perfect.",
         [("uses said + past perfect", "\\bsaid\\b[\\s\\S]*\\bhad\\b"), ("uses asked + if or a question word", "\\basked\\b[\\s\\S]*\\b(if|whether|where|what|when|why|how|who)\\b")],
         "Yesterday I met my friend Bao. He said he had been to Da Nang with his family. I asked him if he had seen the Dragon Bridge, and he said he had watched it breathe fire.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: 'I've seen it.' → She said she ___ seen it.", "had", "", "had seen", sk=RS),
       F("Review: 'Have you eaten?' → He asked ___ I had eaten.", "if|whether", "", "if", sk=RS),
       MC("Review: which sentence is correct?", "She asked where I had been.", ["She asked where had I been.", "She asked where I have been?"], o="O6", skill=RS, reason="statement word order + past perfect."),
       ]
BANK_76 = {"r": L76[:2] + P76[0:5], "p": L76[2:] + P76[5:16], "a": P76[16:19], "m": P76[19:]}

# ================================================================== 7.7 biography (light)
P77 = [F("Marie Curie was born ___ 1867.", "in", "", "in + year", sk=BI), F("___ that time, women could not study at university.", "At", "", "at that time", sk=BI),
       F("By the end of her life, she ___ won two Nobel Prizes.", "had", "", "past perfect", sk=BI), F("Type the word: the story of a person's life written by someone else.", "biography|a biography", "b…", "biography", sk="Vocabulary"),
       MC("What is the best order for a biography?", "chronological: early life, background, key events, legacy", ["the most exciting part first", "alphabetical"], o="O7", skill=BI, reason="chronological"),
       MC("Why does a writer include a quote?", "to bring the person to life", ["to make it longer", "to show the date"], o="O7", skill=BI, reason="the person's own words"),
       F("Find the mistake. Type the whole sentence correctly: “She was born on 1867.”", "She was born in 1867", "", "in + year", sk=BI, d="H"),
       F("Write the first sentence of a biography of someone from history.", "/\\bwas born (in|on)\\b/i", "… was born in … in …", "Chu Van An was born in Thanh Tri in 1292.", sk=BI, d="H",
         ans="Chu Van An was born in Thanh Tri in 1292.")]
BANK_77 = {"r": P77[:7], "p": P77[7:]}

# ================================================================== 7.9 fiction (Track 51, light)
T51 = L("Track 51 · A boy and his horse", "You will hear part of a famous British novel about a boy and a young horse.", "cup:ge8/track51",
        [{"e": "🐴", "t": "Horse"}, {"e": "🪣", "t": "Bucket"}, {"e": "🌙", "t": "Stable"}])
L79 = lis([MC("Listen to Track 51. What name does Albert give the horse?", "Joey", ["Zoey", "Albert"], o="O9", skill=LI, reason="I shall call you Joey, only because it rhymes with Zoey"),
           MC("Listen again. What does Albert's mother say about talking to horses?", "you should never do it", ["it is a good idea", "only fathers should do it"], o="O9", skill=DI, reason="You should never talk to horses, Albert"),
           MC("Listen again. What does Albert think about his father?", "he's frightened of horses", ["he loves horses", "he talks to horses"], o="O9", skill=DI, reason="I think he's frightened of them.")], T51)
P79 = [F("'Can I help?' ___ Tuan nervously.", "asked", "", "asked", sk=DI), F("'You're too young,' ___ the old man.", "replied|said", "", "replied", sk=DI),
       F("Tuan smiled ___. (proud)", "proudly", "", "adverb", sk=DI), F("Type the word: a young person who learns a job from an expert.", "apprentice|an apprentice", "a…", "apprentice", sk="Vocabulary"),
       W("Write a short scene (5–8 lines) between Tuan and Mr Khiem the morning after the festival. Use speech marks, a new line for each speaker, and reporting verbs with adverbs.",
         [("uses speech marks", "['\"“‘]"), ("uses reporting verbs", "\\b(said|asked|replied|whispered|shouted|answered|laughed)\\b"), ("uses an adverb", "\\b\\w+ly\\b")],
         "'You were very good last night,' said Mr Khiem quietly.\n'Thank you,' replied Tuan proudly.\n'Tomorrow I will teach you to carve a person,' the old man said.\n'But people are difficult!' Tuan laughed.\n'Exactly,' replied Mr Khiem, smiling.\n'Then we will start with your own face,' he added, and both of them laughed loudly.",
         words=40, sent=(5, 10), sk="Writing", d="VH")]
BANK_79 = {"r": L79 + P79[:4], "p": P79[4:]}

BANK = {"7.1": BANK_71, "7.2": BANK_72, "7.3": BANK_73, "7.4": BANK_74, "7.5": BANK_75, "7.6": BANK_76, "7.7": BANK_77, "7.9": BANK_79}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 8, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "7.1": R("Magazine article", "Read about a famous traveller and notice the past simple and past continuous.", "Lesson 7.1 (LB pp. 154–155)", "A student discovers the story of a great traveller.",
             [["Mecca", "a holy city in Saudi Arabia"], ["decade", "ten years"], ["judge", "a person who decides in a court of law"], ["historian", "a person who studies history"]],
             "As you read, find what happened while Ibn Battuta was doing other things.",
             MC("What is the article about?", "the travels of Ibn Battuta", ["how to sail a ship", "the history of Morocco"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("How old was he when he left home?", "twenty-one", ["twelve", "thirty"], o="O1", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes a storm?", 4, 5, "Paragraph 4.", o="O1"),
              ev(MC("Where did he work as a judge?", "in India and the Maldives", ["in Morocco", "in China only"], o="O1", skill=PC, reason="Paragraph 3."), 3),
              ev(MC("How did his book get written?", "he told his story to a writer", ["he wrote it on the ship", "a king wrote it"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “While Minh was ___ a school project …” Type one word.", "doing", "", "was doing", sk=PC),
              F("Paragraph 4: “while he was ___ along the coast of India”. Type one word.", "sailing", "", "was sailing", sk=PC)],
             W2("Read to write: write two sentences about a journey you remember. Use while and the past continuous.", [("uses while/when", "\\b(while|when)\\b"), ("uses the past continuous", "\\b(was|were) \\w+ing\\b")],
                "While we were driving to Sa Pa, it started to snow. We were singing when the car stopped.")),
    "7.2": R("History text", "Read about the Trung Sisters and notice how history is told.", "Lesson 7.2 (LB pp. 156–157)", "Two sisters led a famous rebellion.",
             [["tax", "money people must pay to the rulers"], ["lord", "a man with power over an area"], ["surrender", "stop fighting and accept defeat"], ["named after", "given the same name as"]],
             "As you read, put the events in order.",
             MC("What is the text about?", "two sisters who led a rebellion", ["a famous emperor", "a war between villages"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("Whose daughters were the sisters?", "a local lord's", ["a fisherman's", "the emperor's"], o="O2", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph tells how the rebellion ended?", 4, 5, "Paragraph 4.", o="O2"),
              ev(MC("What did their bravery do?", "it inspired thousands of people", ["it scared everyone", "it ended the war at once"], o="O2", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("How are they honoured today?", "streets, schools and temples are named after them", ["with a statue in China", "they are not remembered"], o="O2", skill=TH, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “the land … was ___ by the Han dynasty”. Type one word.", "ruled", "", "was ruled", sk=TH),
              F("Paragraph 2: “In AD 40, they ___ a rebellion”. Type one word.", "led", "", "led", sk=TH)],
             W2("Read to write: write two sentences about a famous person from your country's history.", [("uses the past simple", "\\b(\\w+ed|was|were|led|became|won|wrote|built|fought)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Ly Thai To was a king of Dai Viet. In 1010, he moved the capital to Thang Long.")),
    "7.3": R("School radio interview", "Read why students think a student leader will be remembered and notice verbs with prepositions.", "Lesson 7.3 (LB pp. 158–159)", "Two students talk about their student council president.",
             [["council", "a group that makes decisions"], ["cover", "a lid that closes something"], ["spade", "a tool for digging"], ["remember", "keep in your mind"]],
             "As you read, find three things Mai did.",
             MC("What is the interview about?", "why a student leader will be remembered", ["how to vote", "a new school building"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("When did Mai become president?", "in Year 8", ["in Year 12", "last month"], o="O3", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about the river problem?", 3, 5, "Paragraph 3.", o="O3"),
              ev(MC("What did Mai do when they planted trees?", "she was the first one with a spade", ["she watched", "she took photos"], o="O3", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What do teachers say?", "they can always rely on her", ["she is too young", "she is often late"], o="O3", skill=VP, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “she succeeded ___ becoming president”. Type one word.", "in", "", "succeed in", sk=VP),
              F("Paragraph 3: “she insisted ___ putting covers on all the bins”. Type one word.", "on", "", "insist on", sk=VP)],
             W2("Read to write: write two sentences about someone you admire. Use verbs with prepositions.", [("uses a verb + preposition", "\\b(believe(s|d)? in|rel(y|ies|ied) on|deal(s|t)? with|succeed(s|ed)? in|insist(s|ed)? on|depend(s|ed)? on|respect(s|ed)? \\w+ for)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I admire my grandmother. She believes in hard work, and the whole family relies on her.")),
    "7.4": R("Biography extract", "Read about Mozart's childhood and notice the past perfect.", "Lesson 7.4 (LB pp. 160–161)", "Mozart showed his talent at a very young age.",
             [["keyboard", "an instrument with black and white keys"], ["tune", "a simple piece of music"], ["amazed", "very surprised"], ["compose", "write music"]],
             "As you read, find what Mozart had done by each age.",
             MC("What is the extract about?", "Mozart's early life and talent", ["how to play the piano", "a modern singer"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("What could he do by the age of three?", "pick out simple tunes", ["write symphonies", "travel alone"], o="O4", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about London?", 4, 5, "Paragraph 4.", o="O4"),
              ev(MC("What had he written by the age of five?", "his first short pieces", ["an opera", "600 works"], o="O4", skill=PP, reason="Paragraph 3."), 3),
              ev(MC("How old was he when he died?", "thirty-five", ["fifty-three", "seventy"], o="O4", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “By the age of five, he ___ written his first short pieces”. Type one word.", "had", "", "had written", sk=PP),
              F("Paragraph 4: “he had already ___ for kings and queens”. Type one word.", "played", "", "had played", sk=PP)],
             W2("Read to write: write two sentences about something you had learned to do by the age of ten.", [("uses the past perfect", "\\bhad (already |just )?\\w+(ed|en|n|t|ne)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "By the age of ten, I had learned to swim. I had also read all the books in our class library.")),
    "7.5": R("History text", "Read about the Islamic Golden Age and notice relative clauses.", "Lesson 7.5 (LB pp. 162–163)", "A golden age of science and learning.",
             [["equation", "a maths statement with an equals sign"], ["experiment", "a scientific test"], ["method", "a way of doing something"], ["spread", "move to more places"]],
             "As you read, find two scholars and what they did.",
             MC("What is the text about?", "a time of great learning and science", ["a war", "a famous king"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("Which languages were books translated from?", "Greek, Persian and Indian", ["English and French", "Chinese only"], o="O5", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about Ibn al-Haytham?", 4, 5, "Paragraph 4.", o="O5"),
              ev(MC("What did Al-Khwarizmi write about?", "solving equations", ["the stars", "medicine"], o="O5", skill=RC, reason="Paragraph 3."), 3),
              ev(MC("What made knowledge spread faster?", "paper from China", ["the internet", "new roads"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “the House of Wisdom, ___ scholars from many countries worked together”. Type one word.", "where", "", "where", sk=RC),
              F("Paragraph 3: “Al-Khwarizmi, ___ wrote a book about solving equations”. Type one word.", "who", "", "who", sk=RC)],
             W2("Read to write: write two facts about a famous place in your country with who, which or where.", [("uses a relative pronoun", "\\b(who|which|where)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "The Temple of Literature is a place where students studied 1,000 years ago. Chu Van An was a teacher who worked there.")),
    "7.6": R("Conversation", "Read a conversation about an exhibition and notice how it is reported.", "Lesson 7.6 (LB pp. 164–165)", "Nam tells Vy about an exhibition he visited.",
             [["water wheel", "a wheel turned by water to do work"], ["bronze drum", "an ancient metal drum"], ["float", "stay in the air or on water"], ["work", "operate"]],
             "As you read, compare the conversation with the reported version.",
             MC("What are Nam and Vy talking about?", "an exhibition of old inventions", ["a film", "a school test"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("Where was the exhibition?", "in Ho Chi Minh City", ["in Ha Noi", "in Milan"], o="O6", skill=RD, reason="Line 2."), 2),
              EVQ("In which line does Nam show a photo?", 4, 5, "Line 4.", o="O6"),
              ev(MC("What did visitors see floating in the air?", "holograms", ["balloons", "birds"], o="O6", skill=RD, reason="Line 3."), 3),
              ev(MC("How did Vy report 'I've been busy'?", "Nam said he had been busy", ["Nam says he is busy", "Nam said he has been busy"], o="O6", skill=RS, reason="Line 5."), 5)],
             [F("Line 5: “Nam said he ___ been busy”. Type one word.", "had", "", "had been", sk=RS),
              F("Line 5: “I asked ___ he had taken any photos”. Type one word.", "if", "", "asked if", sk=RS)],
             W2("Read to write: report two things a friend told you yesterday.", [("uses said/told + past perfect", "\\b(said|told)\\b[\\s\\S]*\\bhad\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Lan said she had finished her project. She told me she had found a great website.")),
    "7.7": R("Biography (model)", "Read a model biography and notice its structure.", "Lesson 7.7 (LB pp. 166–167)", "The life of a famous scientist.",
             [["physics", "the science of energy and forces"], ["radioactivity", "energy given out by some substances"], ["element", "a basic chemical substance"], ["fear", "be afraid of"]],
             "As you read, find the four parts: early life, background, key events, legacy.",
             MC("What is the purpose of the text?", "to tell the story of Marie Curie's life", ["to sell a book", "to explain radioactivity"], o="O7", skill=BI, reason="The whole text."),
             [ev(MC("What were her parents' jobs?", "teachers", ["doctors", "farmers"], o="O7", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph gives the historical background?", 2, 4, "Paragraph 2.", o="O7"),
              ev(MC("Who did she work with in Paris?", "Pierre Curie", ["her sister", "her teacher"], o="O7", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("Why does the writer include a quote?", "to bring her to life", ["to fill space", "to give a date"], o="O7", skill=BI, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “___ that time, women were not allowed to go to university”. Type one word.", "At", "", "at that time", sk=BI),
              F("Paragraph 4: “she ___ discovered two new elements”. Type one word.", "had", "", "had discovered", sk=BI)],
             W2("Read to write: write two sentences about the early life of someone you admire.", [("uses was born", "\\bwas born\\b"), ("uses a time phrase", "\\b(in \\d{3,4}|at that time|later|as a child|when (he|she) was)\\b")],
                "Nguyen Du was born in 1765. As a child, he loved poetry and stories.")),
    "7.9": R("Historical story", "Read a story about a puppet maker's apprentice and notice how dialogue is written.", "Lesson 7.9 (LB pp. 168–171)", "A boy wants to learn an old craft.",
             [["pond", "a small area of water"], ["handed", "gave with your hand"], ["scales", "small hard plates on a fish or dragon"], ["screen", "a flat wall you can hide behind"]],
             "As you read, notice who is speaking and how.",
             MC("What is the story about?", "a boy who learns to make water puppets", ["a fisherman", "a dragon festival in China"], o="O9", skill=RD, reason="The whole story."),
             [ev(MC("When is the story set?", "in 1932", ["today", "in 2032"], o="O9", skill=RD, reason="Paragraph 1."), 1),
              EVQ("In which paragraph does Tuan make his first carving?", 3, 5, "Paragraph 3.", o="O9"),
              ev(MC("How did Tuan ask the first question?", "nervously", ["angrily", "loudly"], o="O9", skill=DI, reason="Paragraph 2."), 2),
              ev(MC("How did Mr Khiem speak at the end?", "he whispered", ["he shouted", "he sang"], o="O9", skill=DI, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “'Can I help you?' Tuan ___ nervously”. Type one word.", "asked", "", "asked", sk=DI),
              F("Paragraph 2: “'You're too young,' ___ Mr Khiem”. Type one word.", "replied", "", "replied", sk=DI)],
             W2("Read to write: write two lines of dialogue between a teacher and a student.", [("uses speech marks", "['\"“‘]"), ("uses reporting verbs", "\\b(said|asked|replied|whispered|shouted|answered)\\b")],
                "'Have you finished?' asked the teacher.\n'Almost,' replied Lan quietly.", words=8, sent=(1, 4))),
}

STOPS = {
    "7.1": [K("O1", "In the opening text, where was Ibn Battuta born?", "Morocco", "India", "China", "Morocco."),
            K("O1", "Which word means “freedom from control by another country”?", "independence", "empire", "courage", "independence."),
            K("O1", "The past continuous is for …", "a longer action in progress", "a short finished action", "the future", "was doing."),
            K("O1", "We ___ doing a project when I found his story.", "were", "was", "did", "were doing."),
            K("O1", "She was reading when the lights ___ out.", "went", "were going", "go", "went."),
            K("O1", "___ she was travelling, she wrote a diary.", "While", "Despite", "During", "while + continuous."),
            K("O1", "Which sentence is correct?", "While I was walking home, I saw an accident.", "While I walked home, I was seeing an accident.", "While I was walk home, I saw an accident.", "long + short.")],
    "7.2": [K("O2", "In the opening text, when did the sisters lead the rebellion?", "AD 40", "AD 400", "1040", "AD 40."),
            K("O2", "Which word means “a fight against the people in power”?", "rebellion", "legend", "troops", "rebellion."),
            K("O2", "History texts use … for events.", "the past simple", "the future", "the present continuous", "led, defeated."),
            K("O2", "In AD 40, the sisters ___ a rebellion.", "led", "leaded", "lead", "led."),
            K("O2", "___ that time, the region was ruled by the Han.", "At", "In", "On", "at that time."),
            K("O2", "Three years ___, the rebellion was defeated.", "later", "after", "ago", "later."),
            K("O2", "How many towns did the sisters control?", "more than sixty", "six", "a hundred", "more than sixty.")],
    "7.3": [K("O3", "In the opening text, what did Mai insist on?", "covers on all the bins", "longer holidays", "a new canteen", "covers on all the bins."),
            K("O3", "Which word means “choose someone by voting”?", "elect", "respect", "insist", "elect."),
            K("O3", "After a preposition we use …", "a noun or the -ing form", "to + verb", "the past simple", "succeed in becoming."),
            K("O3", "She succeeded ___ becoming president.", "in", "at", "on", "succeed in."),
            K("O3", "You can rely ___ her.", "on", "in", "to", "rely on."),
            K("O3", "She dealt ___ the problem.", "with", "about", "on", "deal with."),
            K("O3", "Which sentence is correct?", "She insisted on helping.", "She insisted to help.", "She insisted on help.", "insist on + -ing.")],
    "7.4": [K("O4", "In the opening text, where was Mozart born?", "Salzburg", "Vienna", "London", "Salzburg."),
            K("O4", "Which word means “a person who writes music”?", "composer", "orchestra", "talent", "composer."),
            K("O4", "The past perfect is …", "had + past participle", "has + past participle", "was + -ing", "had written."),
            K("O4", "By the age of five, he ___ written his first pieces.", "had", "has", "was", "had written."),
            K("O4", "He had ___ his sister play.", "watched", "watch", "watching", "had watched."),
            K("O4", "When I arrived, the concert ___ started.", "had", "has", "was", "had started."),
            K("O4", "Which sentence is correct?", "She hadn't seen it before.", "She didn't had seen it before.", "She hasn't saw it before.", "hadn't seen.")],
    "7.5": [K("O5", "In the opening text, what was the House of Wisdom?", "a library", "a palace", "a ship", "a library."),
            K("O5", "Which word means “a person who studies a subject very deeply”?", "scholar", "manuscript", "observatory", "scholar."),
            K("O5", "We use who for …", "people", "things", "places", "who = people."),
            K("O5", "Al-Khwarizmi was a scholar ___ wrote about algebra.", "who", "which", "where", "who."),
            K("O5", "Baghdad was a city ___ scholars met.", "where", "which", "who", "where."),
            K("O5", "They built observatories, ___ helped them study the stars.", "which", "who", "where", "which."),
            K("O5", "Where did paper come from?", "China", "Greece", "India", "China.")],
    "7.6": [K("O6", "In the opening text, how were the inventions shown?", "as holograms", "in books", "on posters", "holograms."),
            K("O6", "Which word means “a show of art or objects”?", "exhibition", "hologram", "anniversary", "exhibition."),
            K("O6", "In reported speech, 'I've been busy' becomes …", "she had been busy", "she has been busy", "she is busy", "past perfect."),
            K("O6", "He said he had ___ the painting.", "seen", "saw", "see", "had seen."),
            K("O6", "'Have you seen it?' → She asked ___ I had seen it.", "if", "that", "did", "if."),
            K("O6", "She asked where I ___ been.", "had", "have", "was", "had been."),
            K("O6", "Which sentence is correct?", "She asked where I had been.", "She asked where had I been.", "She asked where I have been?", "statement order.")],
    "7.7": [K("O7", "In the model biography, where was Marie Curie born?", "Warsaw", "Paris", "London", "Warsaw."),
            K("O7", "Which word means “in the order that things happened”?", "chronological", "biography", "legacy", "chronological."),
            K("O7", "A biography usually ends with …", "the person's legacy", "their birth", "a joke", "legacy."),
            K("O7", "She was born ___ 1867.", "in", "on", "at", "in + year."),
            K("O7", "___ that time, women could not study at university.", "At", "In", "On", "at that time."),
            K("O7", "By the end of her life, she ___ won two Nobel Prizes.", "had", "has", "was", "had won."),
            K("O7", "Why include a quote?", "to bring the person to life", "to make it longer", "to give a date", "the person's words.")],
    "7.9": [K("O9", "In the opening story, what did Tuan carve first?", "a duck", "a dragon", "a person", "a duck."),
            K("O9", "Which word means “a young person who learns a job from an expert”?", "apprentice", "audience", "puppet", "apprentice."),
            K("O9", "In dialogue, we start a new line for …", "each new speaker", "each sentence", "each word", "a new speaker."),
            K("O9", "'Can I help?' ___ Tuan.", "asked", "said", "answered", "asked."),
            K("O9", "'You're too young,' ___ the old man.", "replied", "asked", "questioned", "replied."),
            K("O9", "Tuan smiled ___.", "proudly", "proud", "prouder", "adverb."),
            K("O9", "What did the audience do?", "burst into applause", "left early", "laughed at Tuan", "applause.")],
}

# ------------------------------------------------------------------ Unit Test
T47t = L("Track 47 · Interesting people from history", "People explain which historical figures they find most interesting.", "cup:ge8/track47", [{"e": "🕊️", "t": "Leaders"}, {"e": "🧭", "t": "Explorers"}])
T50t = L("Track 50 · A 3D exhibition", "Two friends talk about an art exhibition.", "cup:ge8/track50", [{"e": "🖼️", "t": "Art"}, {"e": "🌈", "t": "Holograms"}])
T49t = L("Track 49 · Who do we remember?", "A class talks about famous artists, musicians and writers.", "cup:ge8/track49", [{"e": "🎨", "t": "Art"}, {"e": "🎼", "t": "Music"}])
T52t = L("Track 52 · A soldier and his horse", "You will hear more of the novel about a boy and his horse.", "cup:ge8/track52", [{"e": "🐴", "t": "Horse"}, {"e": "⚒️", "t": "Blacksmith"}])
LA1 = [MC("What is Gandhi considered to be?", "the father of the nation", ["a great explorer", "a famous king"], reason="Gandhi is considered to be the father of the nation"),
       MC("What did Nelson Mandela's leadership end?", "apartheid in South Africa", ["a war in India", "slavery in Europe"], reason="His leadership brought an end to apartheid in South Africa"),
       MC("Where was Ibn Battuta from?", "Morocco", ["Egypt", "India"], reason="He was from Morocco."),
       C("Complete the summary. (2 marks)", "Napoleon made himself {0} of France in 1804. His war against {1} was the beginning of his downfall.", ["Emperor", "Russia"], "", "Emperor / Russia", sk=LI)]
LA2 = [MC("What was the exhibition called?", "Leonardo da Vinci 3D", ["The Mona Lisa", "Art of Milan"], reason="It was called Leonardo da Vinci 3D."),
       MC("What could visitors see Leonardo himself doing?", "talking about his life", ["painting a picture", "flying a machine"], reason="You could even see da Vinci himself, talking about his life."),
       MC("Is the exhibition still on?", "yes", ["no, it has finished", "it hasn't started yet"], reason="It's still on."),
       C("Complete the summary. (2 marks)", "Leonardo died five {0} years ago, so the visitors saw a {1}.", ["hundred", "hologram"], "", "hundred / hologram", sk=LI)]
LB1 = [MC("Who did Mary Shelley write about?", "Frankenstein", ["Romeo and Juliet", "the Mona Lisa"], reason="Because she wrote Frankenstein."),
       MC("When did Shen Zhou live?", "in the Ming Dynasty, in the 15th century", ["in the 20th century", "2,000 years ago"], reason="He was a painter in the Ming Dynasty in the 15th century."),
       MC("Why does the girl think artists like Van Gogh are special?", "they make you see things differently", ["they were very rich", "they painted quickly"], reason="they make you see things differently"),
       C("Complete the summary. (2 marks)", "A haiku is a very short {0} poem. The idea is to say it in one {1}.", ["Japanese", "breath"], "", "Japanese / breath", sk=LI)]
LB2 = [MC("What had Albert been before the war?", "an apprentice blacksmith", ["a farmer", "a teacher"], reason="he had been an apprentice blacksmith with his father"),
       MC("Did Albert want to join the army?", "no", ["yes, very much", "he doesn't say"], reason="He did not want to join up"),
       MC("How did Albert feel about riding after the first battle?", "terrified", ["excited", "bored"], reason="it was just the idea of riding a horse again that terrified the life out of me"),
       C("Complete the summary. (2 marks)", "Joey had given Albert back his {0}. Albert feels like a {1} in armour.", ["confidence", "knight"], "", "confidence / knight", sk=LI)]
TXA = """The Girl Who Mapped the Coast
In 1880, a young woman called Ha lived in a fishing village on the coast of central Viet Nam. While her brothers were fishing, she was secretly learning to read and draw.
One day, while she was walking along the beach, she found an old foreign map. It was full of mistakes: islands were in the wrong places and rivers were missing.
Ha decided to make a better one. For three years, she walked the coast with a notebook, and she asked fishermen about every bay and rock. By the time she was twenty, she had drawn the most detailed map of the region.
Sailors who used her map said they had never seen anything so accurate. Today, a copy is kept in a museum, where visitors still admire her patient work."""
TXB = """The Library That Travelled
In the 1950s, few villages in the mountains of northern Viet Nam had books. A teacher called Mr Thang believed in changing that.
He had saved money for years, and in 1956 he bought two hundred books. He loaded them onto a horse and began to travel from village to village. While the children were reading, he taught their parents to read too.
Mr Thang insisted on lending books for free. 'Knowledge belongs to everyone,' he said. People respected him for his kindness, and many villages built small reading rooms.
By the time he retired, he had visited more than a hundred villages. When a journalist asked him if he had ever wanted to stop, he replied that he had never been happier."""
RA = [MC("When does the story take place?", "in 1880", ["in 1980", "today"], reason="In 1880"),
      MC("What was Ha doing while her brothers were fishing?", "secretly learning to read and draw", ["selling fish", "sleeping"], reason="she was secretly learning to read and draw"),
      MC("What was wrong with the old map?", "it was full of mistakes", ["it was too small", "it was in a museum"], reason="It was full of mistakes"),
      MC("How did Ha make her map?", "she walked the coast and asked fishermen", ["she copied another map", "she sailed around the world"], reason="she walked the coast with a notebook, and she asked fishermen"),
      MC("Where is a copy of the map today?", "in a museum", ["in a school", "on a ship"], reason="a copy is kept in a museum"),
      F("In paragraph 4, which word means 'exact and correct'? Type it.", "accurate", "", "anything so accurate", sk=RD),
      C("Evidence (2 marks): had Ha finished her map by the age of twenty? Type yes or no, then copy the words that show it.", EV, ["yes", "/by the time she was twenty,? she had drawn/i || By the time she was twenty, she had drawn the most detailed map"], "", "yes – “By the time she was twenty, she had drawn …”.", sk=RD),
      C("Evidence (2 marks): did sailors like her map? Type yes or no, then copy the words that show it.", EV, ["yes", "/they had never seen anything so accurate/i || they had never seen anything so accurate"], "", "yes – “they had never seen anything so accurate”.", sk=RD)]
RB = [MC("What did Mr Thang believe in?", "changing the lack of books in villages", ["selling books", "building roads"], reason="A teacher called Mr Thang believed in changing that."),
      MC("How did he carry the books?", "on a horse", ["by boat", "by car"], reason="He loaded them onto a horse"),
      MC("What did he do while the children were reading?", "taught their parents to read", ["slept", "cooked for them"], reason="he taught their parents to read too"),
      MC("Why did people respect him?", "for his kindness", ["for his money", "for his songs"], reason="People respected him for his kindness"),
      MC("How many villages had he visited by the time he retired?", "more than a hundred", ["about ten", "two hundred exactly"], reason="more than a hundred villages"),
      F("In paragraph 3, what did Mr Thang insist on doing? Type two words: ___ books for free.", "lending", "", "insisted on lending books", sk=RD),
      C("Evidence (2 marks): did Mr Thang charge money for the books? Type yes or no, then copy the words that show it.", EV, ["no", "/insisted on lending books for free/i || Mr Thang insisted on lending books for free"], "", "no – “insisted on lending books for free”.", sk=RD),
      C("Evidence (2 marks): was Mr Thang happy with his life? Type yes or no, then copy the words that show it.", EV, ["yes", "/he had never been happier/i || he replied that he had never been happier"], "", "yes – “he had never been happier”.", sk=RD)]
GA = [F("Use of English: While he was ___ in India, he worked as a judge. (stay)", "staying", "", "staying", sk=PC), F("Use of English: In AD 40, the sisters ___ a rebellion. (lead)", "led", "", "led", sk=TH),
      F("Use of English: She succeeded ___ becoming president.", "in", "", "in", sk=VP), F("Use of English: You can rely ___ her.", "on", "", "on", sk=VP),
      F("Use of English: By the age of five, he ___ written music.", "had", "", "had", sk=PP), F("Use of English: Al-Khwarizmi was a scholar ___ wrote about algebra.", "who", "", "who", sk=RC),
      F("Use of English: 'I've been busy.' → She said she ___ been busy.", "had", "", "had", sk=RS), F("Use of English: She was born ___ 1867.", "in", "", "in", sk=BI),
      F("Use of English: 'You're too young,' ___ the old man. (answered)", "replied|said", "", "replied", sk=DI),
      MC("Use of English: Choose the correct sentence.", "We were having dinner when the lights went out.", ["We had dinner when the lights were going out.", "We were have dinner when the lights went out."], reason="long + short")]
GB = [F("Use of English: She was reading when the phone ___. (ring)", "rang", "", "rang", sk=PC), F("Use of English: ___ that time, the region was ruled by the Han.", "At", "", "At", sk=TH),
      F("Use of English: She dealt ___ the problem.", "with", "", "with", sk=VP), F("Use of English: When I arrived, the film ___ started.", "had", "", "had", sk=PP),
      F("Use of English: Baghdad was a city ___ scholars met.", "where", "", "where", sk=RC), F("Use of English: 'Have you seen it?' → She asked ___ I had seen it.", "if|whether", "", "if", sk=RS),
      F("Use of English: By the end of her life, she ___ won two prizes.", "had", "", "had", sk=BI), F("Use of English: Tuan smiled ___. (proud)", "proudly", "", "proudly", sk=DI),
      F("Use of English: Students voted ___ her.", "for", "", "for", sk=VP),
      MC("Use of English: Choose the correct sentence.", "She asked where I had been.", ["She asked where had I been.", "She asked where I have been?"], reason="statement order")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about something that happened while you were doing something else. Use when or while.",
            [("uses the past continuous", "\\b(was|were) \\w+ing\\b"), ("uses when or while", "\\b(when|while)\\b")],
            "While I was walking to school, I found a wallet.", words=6, sent=(1, 1), o="O1", hint="While I was …ing, I …")
    q28 = W("Q28 (2 marks). Write TWO sentences: one with the past perfect and one with a verb followed by a preposition (rely on, believe in, deal with …).",
            [("past perfect", "\\bhad (already |never |just )?\\w+(ed|en|n|t|ne)\\b"), ("verb + preposition", "\\b(rel(y|ies|ied) on|believe(s|d)? in|deal(s|t)? with|succeed(s|ed)? in|insist(s|ed)? on|depend(s|ed)? on|vote(s|d)? for)\\b")],
            "When I arrived, the lesson had already started. I can always rely on my best friend.", words=14, sent=(2, 2), o="O4", hint="… had already … · … rely on …")
    q29 = W("Q29 (6 marks). Write a short biography (80–100 words) of a person from history. Include early life, background, key events and legacy.",
            [("Content: early life", "\\b(was born|grew up|as a child)\\b"), ("Content: key events", "\\b(in \\d{3,4}|later|years later|then|after)\\b"),
             ("Organisation: background", "\\b(at that time|in those days|was ruled|were not allowed|during)\\b"), ("Organisation: legacy", "\\b(today|still|is remembered|legacy|named after)\\b"),
             ("Language: past simple", "\\b(\\w+ed|was|were|became|wrote|built|won|led)\\b"), ("Language: past perfect", "\\bhad \\w+(ed|en|n|t|ne)\\b")],
            "Chu Van An was born in 1292 near what is now Ha Noi. As a child, he loved books.\nAt that time, Dai Viet was ruled by the Tran kings, and education was very important.\nLater, he taught the king's sons at the Imperial Academy. When some officials became dishonest, he asked the king to punish them. The king refused, so he left the capital.\nBy the end of his life, he had taught hundreds of students. Today, he is still honoured at the Temple of Literature.",
            words=70, sent=(5, 12), o="O7", hint="… was born in … · At that time … · Later … · By the end of his/her life, … had … · Today …")
    return [q27, q28, q29]


TESTS = {7: (paper((T47t, LA1), (T50t, LA2), TXA, RA, GA, writing_set()), paper((T49t, LB1), (T52t, LB2), TXB, RB, GB, writing_set()))}
