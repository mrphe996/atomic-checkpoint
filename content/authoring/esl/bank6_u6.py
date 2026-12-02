# -*- coding: utf-8 -*-
"""Stage 6 Unit 6 (Jobs): adjectives + prepositions + nouns (6.1), reported speech (6.3).
Listening: Global English 6 Tracks 41 and 43 in practice, Tracks 42 and 44 in the Unit Test (licensed, cup:). Texts are Camday originals."""
from bank6 import F, C, W, paper, WR
from ekit import MC

AP, REP, LIS = "Adjectives + prepositions", "Reported speech", "Listening"
T41 = {"title": "Track 41 · How I got my job", "set": "Four people explain how they got their jobs.", "audio": "cup:ge6/track41", "lines": [],
       "pics": [{"e": "👩‍⚕️🐶", "t": "Speaker 1"}, {"e": "👨‍💻", "t": "Speaker 2"}, {"e": "👩🦵", "t": "Speaker 3"}, {"e": "👨🌊", "t": "Speaker 4"}]}
T43 = {"title": "Track 43 · Interview with an astronaut", "set": "An interviewer talks to Karina, an astronaut.", "audio": "cup:ge6/track43", "lines": [], "pics": [{"e": "👩‍🚀🛰️", "t": "Karina"}, {"e": "🌍", "t": "the view"}]}
T42 = {"title": "Track 42 · Seb's uniform design", "set": "Seb describes the uniform he designed for post office workers.", "audio": "cup:ge6/track42", "lines": [], "pics": [{"e": "🧥🧢", "t": "jacket and cap"}, {"e": "👖👟", "t": "trousers and shoes"}, {"e": "📮", "t": "post office"}]}
T44 = {"title": "Track 44 · What does it take?", "set": "The interview continues: the qualities and skills an astronaut needs.", "audio": "cup:ge6/track44", "lines": [], "pics": [{"e": "👩‍🚀", "t": "Karina"}]}

L61 = [F("Listen to Track 41. What is speaker 1's job? A ___.", "vet", "She works with animals.", "it's no surprise that I'm a vet", sk=LIS, listen=T41),
       F("Listen again. Speaker 2 writes instructions for computers. This is called ___.", "coding", "the word he explains", "coding, which is when you write instructions", sk=LIS, listen=T41),
       MC("Listen again. Why did speaker 3 become a sports physiotherapist?", "She broke her leg and learned how exercises help.", ["Her father was a doctor.", "She wanted to play for her country."], skill=LIS, listen=T41, reason="I broke my leg … I became interested in how the exercises helped"),
       F("Listen again. Speaker 4 studied marine ___ at university.", "biology", "the science of living things", "a university degree in marine biology", sk=LIS, listen=T41),
       F("“I've always been good ___ maths.”", "at", "good + ?", "good at", (("in", "We say good at."),), sk=AP),
       F("“He was fascinated ___ the ocean.”", "by", "fascinated + ?", "fascinated by", (("with|of", "We say fascinated by."),), sk=AP),
       F("“She is keen ___ sport.”", "on", "keen + ?", "keen on", sk=AP)]
P61 = [F("“I'm interested ___ space.”", "in", "interested + ?", "interested in", (("on|about", "We say interested in."),), sk=AP),
       F("“Our coach is proud ___ the team.”", "of", "proud + ?", "proud of", sk=AP),
       F("“Some people are afraid ___ the dark.”", "of", "afraid + ?", "afraid of", sk=AP),
       F("Find the mistake. Type the whole sentence correctly: “She is good in drawing.”", "She is good at drawing", "good at + -ing", "She is good at drawing.", sk=AP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I'm interested in become a vet.”", "I'm interested in becoming a vet|I am interested in becoming a vet", "After a preposition use -ing.", "interested in becoming", sk=AP, d="H"),
       C("Complete the job profile.", "Ana is crazy {0} animals. She is good {1} science and she isn't afraid {2} hard work.", ["about", "at", "of"], "crazy about, good at, afraid of", "about / at / of", sk=AP, d="VH"),
       W("Write about a job you would like (3 sentences). Use three adjective + preposition pairs (good at, interested in, keen on, afraid of …).",
         [("good at / bad at", "\\b(good|bad|great)\\s+at\\b"), ("interested in / keen on / fascinated by", "\\binterested in\\b|\\bkeen on\\b|\\bfascinated by\\b|\\bcrazy about\\b"), ("names a job", "\\b(a|an)\\s+(\\w+(er|or|ist|ian)|vet|chef|pilot|nurse|doctor)\\b|\\bjob\\b")],
         "I would like to be a pilot. I'm fascinated by planes and I'm good at maths. I'm not afraid of heights!", words=16, sent=(3, 4), sk=WR, hint="adjective + fixed preposition; after the preposition use a noun or -ing.")]

R1 = F("Reported speech. Karina: “I am an astronaut.” → She said that she ___ an astronaut.", "was", "am → was", "She said that she was an astronaut.", (("is|am", "In reported speech the verb moves back: am → was."),), sk=REP, o="O3")
R2 = F("Karina: “I love spacewalks.” → She said that she ___ spacewalks.", "loved", "present simple → past simple", "She said that she loved spacewalks.", (("loves|love", "love → loved in reported speech."),), sk=REP, o="O3")
R3 = F("Karina: “I can see the Earth.” → She said that she ___ see the Earth.", "could", "can → could", "She said that she could see the Earth.", (("can", "can → could."),), sk=REP, o="O3")
R4 = F("Karina: “We will go further.” → She said that they ___ go further.", "would", "will → would", "She said that they would go further.", (("will", "will → would."),), sk=REP, o="O3")
R5 = F("Karina: “I have done three spacewalks.” → She said that she ___ three spacewalks.", "had done", "have done → had done", "She said that she had done three spacewalks.", (("has done|have done", "have done → had done."),), sk=REP, o="O3")
R6 = F("Find the mistake. Type the whole sentence correctly: “She said me that she was tired.”", "She told me that she was tired|She said that she was tired", "said that … / told me that …", "She told me that she was tired.", sk=REP, o="O3", d="H")
R7 = F("Report it. Leo: “I am nervous.” → Leo said that ___.", "he was nervous", "I → he; am → was", "Leo said that he was nervous.", (("I was nervous", "Change the pronoun too: I → he."), ("he is nervous", "am → was.")), sk=REP, o="O3", d="H")
R8 = F("Noor: “My job is fun.” → Noor said that ___ job was fun.", "her", "my → her", "her job", (("my", "my → her."),), sk=REP, o="O3")
R9 = F("Report it. The pilot: “I fly every day.” → The pilot said that he ___ every day.", "flew", "fly → flew", "he flew every day", sk=REP, o="O3")
R10 = F("Report it. The chef: “We are cooking.” → The chef said that they ___ cooking.", "were", "are → were", "they were cooking", sk=REP, o="O3")
R11 = F("Report it. Mia: “I can't swim.” → Mia said that ___.", "she couldn't swim|she could not swim", "I → she; can't → couldn't", "Mia said that she couldn't swim.", sk=REP, o="O3", d="H")
R12 = C("Report the interview.", "Karina said that she {0} (is) interested in science. She told us that astronauts {1} (do) experiments and that she {2} (will) go back to space.", ["was", "did", "would"],
        "is → was; do → did; will → would.", "was / did / would", sk=REP, o="O3", d="VH")
R13 = W("Report three things a friend told you about their dream job. Use said that / told me that.",
        [("said that / told me that", "\\b(said|told \\w+)\\s+(that\\s+)?(he|she|they)\\b"), ("verbs moved back (was / were / could / would / -ed)", "\\b(was|were|could|would|had|\\w+ed)\\b")],
        "Sam told me that he wanted to be a chef. He said that he cooked dinner every Friday. He said that he would open a restaurant one day.", words=18, sent=(3, 4), sk=WR, o="O3", hint="I → he / she; am → was; can → could; will → would.")
L63 = [F("Listen to Track 43. What did Karina have on her bedroom wall? Posters of ___.", "space", "", "posters of space on my bedroom wall", sk=LIS, o="O3", listen=T43),
       F("Listen again. In space there is no ___, so everything floats.", "gravity", "", "in space there is no gravity", sk=LIS, o="O3", listen=T43),
       F("Listen again. How many spacewalks has Karina done? Type a number.", "three|3", "", "I have done three spacewalks", sk=LIS, o="O3", listen=T43)]

BANK = {"6.1": {"r": L61, "p": P61}, "6.3": {"r": L63 + [R1, R2, R3, R4], "p": [R5, R6, R7, R8, R9, R10, R11, R12, R13]}}

# ------------------------------------------------------------------ Unit Test
LA1 = [F("What colour is Seb's uniform? Dark ___.", "blue", "", "dark blue"),
       F("Why is the white stripe reflective? To show up when there isn't much ___.", "light", "", "when there isn't much light outside"),
       MC("Why are the trousers waterproof from the ankle to the knee?", "so the bottom stays dry on wet ground", ["so they are warmer", "so they look smart"], reason="if the ground is wet, the bottom of the trousers stays dry"),
       C("Complete. (2 marks)", "The cap has a {0} on the front. The belt holds an {1} that makes a loud sound.", ["light", "alarm"], "", "light / alarm")]
LB1 = [F("What does the jacket have inside? ___ for money and small things.", "pockets", "", "inside pockets, to keep money"),
       F("What is on the front of the jacket? The post office ___.", "logo", "", "the post office logo"),
       MC("Why are there comfortable trainers?", "because you walk a lot in this job", ["because they are cheap", "because they are waterproof"], reason="you have to walk a lot in this job"),
       C("Complete. (2 marks)", "The design is loose-fitting and the fabric is {0}, so it suits people of all {1} and sizes.", ["stretchy", "shapes"], "", "stretchy / shapes")]
LA2 = [F("Which two subjects do you need to study hard? Science and ___.", "maths|math", "", "study hard at science and maths"),
       F("You need to work well in a ___.", "team", "", "work well in a team"),
       MC("Why do you need to be confident?", "There are risks and you must believe you can do it.", ["You have to speak on TV.", "You have to teach children."], reason="there are risks in the job and you have to believe that you can do it"),
       C("Complete. (2 marks)", "You need to be very physically {0}, because conditions in space are hard on the {1}.", ["fit", "body"], "", "fit / body")]
LB2 = [F("You need to be adventurous and enthusiastic about exploring and ___ new things.", "discovering", "", "exploring and discovering new things"),
       F("Find out which science you find most ___ and focus on that.", "exciting", "", "what you find most exciting"),
       MC("When is it especially hard on the body?", "when you come back down to Earth", ["when you eat in space", "when you sleep in space"], reason="especially when you come back down to Earth"),
       C("Complete. (2 marks)", "You need to be {0} and work well in a team, because everyone works {1} to get the job done.", ["hardworking|hard-working", "together"], "", "hardworking / together")]

TXA = """The Night Baker
Most people in the Future City are asleep when Tomas starts work. At two o'clock every morning he unlocks the bakery on Work Street and turns on the ovens.
Tomas was never good at school subjects, but he was always interested in food. When he was fifteen, he asked the old baker, Mrs Lund, if he could help on Saturdays. She told him that he would have to get up very early. 'I didn't believe her,' he laughs.
Now he makes four hundred loaves a night. The hardest part is staying awake. The best part, he says, is at six o'clock, when the first customers open the door and smell the bread.
'I'm proud of every loaf,' he says. 'Even the ugly ones.'"""
TXB = """The Bridge Painter
Asha paints bridges. Not pictures of bridges – the bridges themselves. She and her team climb up to sixty metres above the river with ropes, brushes and huge tins of paint.
When she was at school, Asha was afraid of heights. Her teacher told her that fear was just information, not a stop sign. Asha joined a climbing club and slowly got used to being high up.
The job is hard. In winter her hands go numb, and one bridge takes the team two years to paint. When they finish at one end, the other end needs painting again.
'People think it's a boring job,' Asha says, 'but I see the sunrise from the best seat in the city.'"""
RA = [MC("When does Tomas start work?", "at two o'clock in the morning", ["at six o'clock in the evening", "at midday"], reason="At two o'clock every morning"),
      F("Which street is the bakery on? ___ Street.", "Work", "", "the bakery on Work Street", sk="Reading"),
      F("How old was Tomas when he asked to help? Type a number.", "fifteen|15", "", "When he was fifteen", sk="Reading"),
      MC("What did Mrs Lund tell him?", "that he would have to get up very early", ["that he was too young", "that he couldn't bake"], reason="She told him that he would have to get up very early."),
      F("How many loaves does he make a night? Type a number.", "400|four hundred", "", "four hundred loaves", sk="Reading"),
      MC("What is the hardest part of the job?", "staying awake", ["carrying the bread", "talking to customers"], reason="The hardest part is staying awake."),
      C("Inference with evidence (2 marks): Did Tomas enjoy school subjects? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["no", "/(was never good at school subjects|never good at school) || Tomas was never good at school subjects"], "", "no – “never good at school subjects”", sk="Reading"),
      C("Inference with evidence (2 marks): How does Tomas feel about his work? Type one feeling, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["/^\\s*(proud|happy|pleased)\\s*$/i || proud", "/(i'm proud of every loaf|proud of every loaf|even the ugly ones) || I'm proud of every loaf"], "", "proud – “I'm proud of every loaf”", sk="Reading")]
RB = [MC("What does Asha paint?", "real bridges", ["pictures of bridges", "houses"], reason="the bridges themselves"),
      F("How high do they climb? Up to ___ metres.", "sixty|60", "", "up to sixty metres", sk="Reading"),
      F("What was Asha afraid of at school? ___.", "heights", "", "afraid of heights", sk="Reading"),
      MC("What did her teacher tell her?", "that fear was just information, not a stop sign", ["that she should stop climbing", "that she would be a painter"], reason="Her teacher told her that fear was just information"),
      F("Which club did Asha join? A ___ club.", "climbing", "", "joined a climbing club", sk="Reading"),
      MC("How long does one bridge take to paint?", "two years", ["two weeks", "two months"], reason="one bridge takes the team two years"),
      C("Inference with evidence (2 marks): Is the job easy? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["no", "/(the job is hard|her hands go numb) || The job is hard"], "", "no – “The job is hard”", sk="Reading"),
      C("Inference with evidence (2 marks): Does Asha like her job? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(the best seat in the city|i see the sunrise) || I see the sunrise from the best seat in the city"], "", "yes – “the best seat in the city”", sk="Reading")]
GA = [F("“She is very good ___ languages.”", "at", "", "good at", sk=AP),
      F("“I'm interested ___ animals.”", "in", "", "interested in", sk=AP),
      F("“He was proud ___ his work.”", "of", "", "proud of", sk=AP),
      F("Type the whole sentence correctly: “She is afraid from spiders.”", "She is afraid of spiders", "", "afraid of", sk=AP),
      F("Tom: “I am tired.” → Tom said that he ___ tired.", "was", "", "am → was", sk=REP, o="O3"),
      F("Ana: “I can drive.” → Ana said that she ___ drive.", "could", "", "can → could", sk=REP, o="O3"),
      F("The doctor: “I will help you.” → The doctor said that she ___ help me.", "would", "", "will → would", sk=REP, o="O3"),
      F("Type the whole sentence correctly: “He said me that he was busy.”", "He told me that he was busy|He said that he was busy", "", "told me / said that", sk=REP, o="O3"),
      MC("Choose the job advert sentence.", "We are looking for a friendly waiter.", ["We look for a friendly waiter now.", "We are look for a friendly waiter."], o="O4", reason="present continuous"),
      MC("Choose the possibility sentence.", "You could be a famous chef one day.", ["You could to be a famous chef one day.", "You could being a famous chef one day."], o="O5", reason="could + be")]
GB = [F("“He is keen ___ football.”", "on", "", "keen on", sk=AP),
      F("“They were fascinated ___ the robots.”", "by", "", "fascinated by", sk=AP),
      F("“I'm crazy ___ music.”", "about", "", "crazy about", sk=AP),
      F("Type the whole sentence correctly: “He is good in singing.”", "He is good at singing", "", "good at", sk=AP),
      F("Mia: “I like my job.” → Mia said that she ___ her job.", "liked", "", "like → liked", sk=REP, o="O3"),
      F("Ben: “We are busy.” → Ben said that they ___ busy.", "were", "", "are → were", sk=REP, o="O3"),
      F("The pilot: “I have flown to Japan.” → The pilot said that he ___ to Japan.", "had flown", "", "have flown → had flown", sk=REP, o="O3"),
      F("Type the whole sentence correctly: “She said that she can swim.”", "She said that she could swim", "", "can → could", sk=REP, o="O3"),
      MC("Choose the job advert sentence.", "You must be able to work at weekends.", ["You must able to work at weekends.", "You must be able work at weekends."], o="O4", reason="must be able to + verb"),
      MC("Choose the possibility sentence.", "You could work with animals.", ["You could works with animals.", "You could to work with animals."], o="O5", reason="could + verb")]


def WS():
    return [W("Q27 (2 marks). Write ONE sentence about something you are good at or interested in. Use an adjective + preposition.",
              [("good at / interested in / keen on / afraid of …", "\\b(good at|bad at|interested in|keen on|fascinated by|crazy about|afraid of|proud of)\\b"), ("a noun or -ing after the preposition", "\\b(at|in|on|by|about|of)\\s+(\\w+ing|the|my|\\w+)\\b")],
              "I'm really interested in learning languages.", words=5, sent=(1, 1), o="O1"),
            W("Q28 (2 marks). Your friend said: “I will be a pilot.” Report it in ONE sentence.",
              [("said / told me that", "\\b(said|told \\w+)\\s+(that\\s+)?(he|she|they)\\b"), ("will → would", "\\bwould\\b")],
              "My friend said that she would be a pilot.", words=5, sent=(1, 1), o="O3"),
            W("Q29 (6 marks). Write a short letter applying for a job at the Future City zoo (70–90 words). Start with Dear … . Say which job, why you are suitable, and end politely.",
              [("Content: says which job and where you saw it", "\\b(job|position|advert|applying)\\b"), ("Content: says why you are suitable", "\\b(good at|interested in|keen on|experience|i can|i have)\\b"),
               ("Organisation: Dear … and a polite ending", "\\bdear\\b"), ("Organisation: clear paragraphs / order (opening, reasons, ending)", "\\b(yours|best wishes|thank you|i look forward)\\b"),
               ("Language: adjectives + prepositions", "\\b(good at|interested in|keen on|fascinated by|crazy about|proud of|afraid of)\\b"), ("Language: present perfect or past simple for experience", "\\b(have|has)\\s+\\w+(ed|en|wn)\\b|\\b(was|were|helped|worked|looked|fed)\\b")],
              "Dear Ms Rossi,\nI am writing to apply for the job of junior zoo helper, which I saw on the Work Street notice board. I am crazy about animals and I am good at looking after them. Last summer I helped at my uncle's farm every day and I fed the goats. I am not afraid of hard work and I am never late.\nThank you for reading my letter. I look forward to hearing from you.\nYours sincerely,\nNoor",
              words=60, sent=(5, 10), o="O6")]


TESTS = {6: (paper((T42, LA1), (T44, LA2), TXA, RA, GA, WS()), paper((T42, LB1), (T44, LB2), TXB, RB, GB, WS()))}
