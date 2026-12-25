# -*- coding: utf-8 -*-
"""Camday ESL Stage 7 (Lower Secondary): typed practice in rounds, Read lessons and four-section Unit Tests.
Built on Cambridge Global English 7 (2nd edition); listening uses the licensed GE7 recordings (cup:ge7/trackNN);
every reading text and question is a Camday original. Same helpers as bank6.py.
Rounds per grammar lesson: r = Core (8), p = Practice, a = Advanced, m = More / review (24–30 tasks in all, 2/3 typed)."""
from ekit import MC, Q
from bank6 import A, F, C, W, paper

LI, RD = "Listening", "Reading"
CU = "Present simple for customs"
PSR, PSI, PSQ = "Past simple: regular verbs", "Past simple: irregular verbs", "Past simple: questions and negatives"
SH, SHQ = "should / shouldn't for advice", "should: asking for advice"
AP = "Apostrophes 's and s'"
RC, RW = "Relative clauses: who, which / that", "Relative clauses: whose and where"
PP, PPS = "Present perfect simple", "Present perfect or past simple"
WO, ST = "Organising an account", "Story language"
EV = "{0}. The words that show it: “{1}”"


def L(title, set_, audio, pics):
    return {"title": title, "set": set_, "audio": audio, "lines": [], "pics": pics}


def lis(qs, pay):
    for q in qs: q["listen"] = pay
    return qs


def REP(prompt, segs, o="O1"):
    """listen and repeat: hear the model, say it, record and compare, try again – then a short check question"""
    return Q.base("repeat", prompt, "M", o, "Speaking", segs=segs)


def seg(audio, text, ask, acc, hint, why, pic=("🗣️", "Listen and repeat")):
    return {"audio": audio, "pics": [{"e": pic[0], "t": pic[1]}], "text": text, "ask": ask, "accept": A(acc), "hint": hint, "why": why}


def EVQ(prompt, n, total, why, sk=RD, o="O1"):
    """evidence: which paragraph shows it? (Stage 7 learns to choose one detail as evidence)"""
    q = MC(prompt, f"Paragraph {n}", [f"Paragraph {i}" for i in range(1, total + 1) if i != n], o=o, skill=sk, reason=why); q["ev"] = n
    return q


def ev(q, n):
    q["ev"] = n; return q


# ================================================================== 1.1 Meeting and greeting (Track 02, Track 03 parts)
T02 = L("Track 02 · Greetings in four countries", "Two speakers describe how people greet each other in Colombia, India, China and Thailand.", "cup:ge7/track02",
        [{"e": "🇨🇴", "t": "Colombia"}, {"e": "🇮🇳", "t": "India"}, {"e": "🇨🇳", "t": "China"}, {"e": "🇹🇭", "t": "Thailand"}])
L11 = lis([MC("Listen to Track 02. In formal situations in Colombia, what do men do when they meet?", "They shake hands.", ["They kiss on the cheek.", "They bow."], o="O1", skill=LI,
              reason="women kiss each other on the cheek when they meet; men shake hands"),
           F("Listen again. In India, who do people kiss? Type one word: only ___ and very young children.", "babies", "Listen to the part about India.", "You only kiss babies and very young children.", sk=LI),
           MC("Listen again. In China, what must you not do when you meet someone?", "kiss or hug", ["nod or bow", "shake hands"], o="O1", skill=LI, reason="However, you must not kiss or hug."),
           F("Listen again. What is the Thai greeting called? Type one word.", "wai", "It starts with w.", "You greet friends and colleagues with ‘wai’.", sk=LI),
           MC("Listen again. For a wai, where should your thumbs touch for someone older than you?", "your nose", ["your chin", "your forehead"], o="O1", skill=LI,
              reason="your chin for a friend and your nose for someone older than you")], T02)
LR11 = REP("Track 03: young people answer questions about greetings. For each part: listen, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge7/track03-1", "We don't shake hands. We just say hi.", "Do the speakers shake hands with friends at school?", "no|no they don't|they don't|no, they don't", "Listen for don't.", "We don't shake hands. We just say hi.", ("🧑‍🤝‍🧑", "Friends at school")),
            seg("cup:ge7/track03-2", "Hello, nice to meet you.", "Type what they say to someone their age the first time.", "hello, nice to meet you|hello nice to meet you|nice to meet you", "Hello, … to meet you.", "Hello, nice to meet you.", ("🤝", "First meeting")),
            seg("cup:ge7/track03-3", "We shake hands to be polite.", "Why do they shake hands with an adult? Type: to be ___.", "polite|to be polite", "to be …", "We shake hands to be polite.", ("🧑‍💼", "Meeting an adult")),
            seg("cup:ge7/track03-4", "Hello, how are you?", "Type the question they might ask an adult.", "hello, how are you|how are you|hello how are you", "Hello, how … ?", "Hello, how are you?", ("👋", "A greeting")),
            seg("cup:ge7/track03-5", "And sometimes a kiss on the cheek.", "Family and close friends get a hug and sometimes a kiss on the ___.", "cheek|the cheek", "Where on the face?", "a kiss on the cheek", ("🤗", "Family"))])
C11 = [F("Example: In Japan, people usually bow. (they)\nNow you: My grandmother always ___ (give) me a hug.", "gives", "My grandmother = she → add -s.", "she gives: present simple for a habit.",
         (("give", "My grandmother = she → gives."), ("is giving", "A habit, not now → present simple: gives.")), sk=CU),
       F("Teenagers in my class ___ (not shake) hands – they just say 'Hi'.", "don't shake|do not shake", "Teenagers = they → don't + verb.", "they don't shake: present simple negative.", (("doesn't shake", "Teenagers = they → don't."), ("not shake", "Use don't + verb.")), sk=CU),
       F("___ your brother bow when he meets his teacher?", "Does", "Your brother = he → Does … ?", "Does he bow …? (he → does).", (("Do", "Your brother = he → Does."),), sk=CU),
       F("Find the mistake. Type the whole sentence correctly: “In Thailand, people puts their hands together.”", "In Thailand, people put their hands together|In Thailand people put their hands together", "people = they", "people put (no -s).", sk=CU, d="H"),
       F("Type the word for a movement of the hand, arm or head that shows what you mean.", "gesture|a gesture", "g…", "gesture", sk="Vocabulary"),
       F("Type the word: move your head down and up to say yes or hello.", "nod", "three letters", "nod", sk="Vocabulary"),
       C("Complete with words from the lesson: wave, hug, cheek.", "When I see my friends across the street, I {0}. My grandparents always give me a big {1}, and my aunt gives me a kiss on the {2}.", ["wave", "hug", "cheek"],
         "a hand movement / arms round someone / part of your face", "wave / hug / cheek", sk="Vocabulary", d="H"),
       F("Write one sentence about how you greet a teacher. Use the present simple.", "/\\b(i|we)\\s+(usually\\s+|always\\s+|often\\s+)?(say|bow|nod|smile|shake|greet|wave|stand)\\w*\\b/i", "I usually … / We …", "We usually stand up and say 'Good morning'.", sk=CU, d="H",
         ans="We usually stand up and say 'Good morning'"),
       W("A new student from Brazil asks: “How do people greet each other here?” Write a reply of 3–4 sentences: friends, adults, family. Use the present simple.",
         [("greeting friends", "friend|classmate|hi|wave|hello"), ("greeting adults or teachers", "adult|teacher|shake|bow|nod"), ("greeting family", "family|grand|hug|kiss|cheek"), ("present simple (people usually … / we …)", "\\b(usually|often|always|we|people)\\b")],
         "Here, we usually say 'Hi' and wave to our friends. When we meet an adult, we nod and shake hands. With our grandparents, we give them a hug. Don't worry – a smile always helps!", words=30, sent=(3, 5), sk="Writing", d="VH",
         hint="Plan: friends → adults → family. Then check the present simple: people / we + verb, he / she + -s.")]
BANK_11 = {"r": L11[:4] + C11[:3], "p": L11[4:] + [LR11] + C11[3:]}   # a / m keep the lesson pools

# ================================================================== 1.2 Past simple (Track 04)
T04 = L("Track 04 · Three famous gifts", "You will hear three short histories of famous gifts.", "cup:ge7/track04",
        [{"e": "🐴", "t": "Gift 1"}, {"e": "🗽", "t": "Gift 2"}, {"e": "🥚⏰", "t": "Gift 3"}])
L12 = lis([MC("Listen to Track 04, part 1. What did the Greeks build?", "a huge wooden horse", ["a ship", "a city wall"], o="O2", skill=LI, reason="They built a huge wooden horse."),
           F("Listen again. Part 2: in which year did France give the statue to the USA?", "1886", "Listen for a year in the 1800s.", "It was given to them in 1886.", sk=LI),
           F("Listen again. Part 2: what is the woman holding? Type one word.", "torch|a torch", "It gives light.", "a woman holding a torch", sk=LI),
           F("Listen again. Part 3: in which year did the family sell the egg?", "2007", "Listen near the end.", "In 2007, the family sold it for 18.5 million US dollars.", sk=LI)], T04)
P12 = [
    # Core: regular / irregular with hints, questions
    F("Example: The workers plant the trees. → The workers planted the trees.\nNow you: Ships ___ (carry) the trees across the ocean.", "carried", "carry ends in consonant + y → change y to i, add -ed.",
      "carry → carried (y → ied).", (("carryed", "After a consonant, y → i: carried."), ("carry", "This is the past: carried.")), sk=PSR),
    F("The pandas ___ (arrive) in Washington in 1972.", "arrived", "arrive ends in e → add -d.", "arrive → arrived.", (("arriveed", "arrive already ends in e: just add -d."), ("arrive", "In 1972 → past simple: arrived.")), sk=PSR),
    F("The people of Oslo ___ (send) a tree to London.", "sent", "send is irregular.", "send → sent.", (("sended", "send is irregular: sent."),), sk=PSI),
    F("In 1912, the mayor of Tokyo ___ (give) 3,020 cherry trees.", "gave", "give is irregular.", "give → gave.", (("gived", "give is irregular: gave."), ("given", "given needs have / has. Past simple: gave.")), sk=PSI),
    F("___ the first cherry trees survive? (question)", "Did", "Questions in the past: Did + subject + base verb.", "Did the trees survive?", (("Do", "This is the past → Did."), ("Were", "survive is a verb → Did … survive?")), sk=PSQ),
    F("The first trees ___ (not survive) – they were ill.", "didn't survive|did not survive", "Negative past: didn't + base verb.", "didn't survive (base verb after didn't).",
      (("didn't survived", "After didn't use the base verb: survive."), ("not survived", "Use didn't + base verb.")), sk=PSQ),
    MC("Which verb is irregular?", "build → built", ["plant → planted", "stop → stopped"], o="O2", skill=PSI, reason="build → built is irregular; the others add -ed."),
    # Practice: independent gaps, spelling rules, questions
    F("He ___ (stop) the car and got out.", "stopped", "", "stop → stopped (double p after a short vowel).", (("stoped", "Short vowel + one consonant: double it → stopped."),), sk=PSR),
    F("She ___ (cry) when she heard the news.", "cried", "", "cry → cried.", (("cryed", "consonant + y → ied: cried."),), sk=PSR),
    F("We ___ (fly) to France last summer.", "flew", "", "fly → flew (irregular).", (("flyed", "fly is irregular: flew."), ("flied", "fly is irregular: flew.")), sk=PSI),
    F("The Greeks ___ (leave) the horse at the gates of Troy.", "left", "", "leave → left.", (("leaved", "leave is irregular: left."),), sk=PSI),
    F("Make a question: (Raz / write) this poem? → ___ Raz ___ this poem? Type the two missing words with a space.", "did write", "Did + subject + base verb.", "Did Raz write this poem?", (("did wrote", "After did use the base verb: write."),), sk=PSQ),
    F("Find the mistake. Type the whole sentence correctly: “I studyed English before.”", "I studied English before", "study: consonant + y", "studied.", sk=PSR, d="H"),
    F("Find the mistake. Type the whole sentence correctly: “You writed about the gift in your essay.”", "You wrote about the gift in your essay", "write is irregular.", "write → wrote.", sk=PSI, d="H"),
    F("Find the mistake. Type the whole sentence correctly: “Did the pandas arrived in 1972?”", "Did the pandas arrive in 1972", "After Did: base verb.", "Did … arrive?", sk=PSQ, d="H"),
    C("Complete the text message with the past simple.", "Last night I {0} (go) to the cinema with my parents. We {1} (see) a great film about pandas. Afterwards we {2} (have) ice creams, and I {3} (take) a photo of them!",
      ["went", "saw", "had", "took"], "All four verbs are irregular.", "go → went, see → saw, have → had, take → took.", (("goed", "go is irregular: went."), ("seed", "see is irregular: saw.")), sk=PSI, d="H"),
    # Advanced: dialogue, transformation, own sentences
    C("Complete the dialogue.", "Mai: Where {0} you {1} (get) your chess set?\nTariq: My uncle {2} (bring) it back from India. He {3} (not want) it any more!",
      ["did", "get", "brought", "didn't want|did not want"], "Question: did + base verb. bring is irregular. Negative: didn't + base verb.", "did … get / brought / didn't want", (("brang", "bring → brought."),), sk=PSQ, d="VH"),
    F("Write the question for this answer: “No, I didn't. I wrote it for my sister's wedding.” (Did you … this poem?)", "Did you write this poem|Did you write the poem", "Did + you + base verb …?", "Did you write this poem?", sk=PSQ, d="H"),
    F("Rewrite in the past: “The king gives gold to the poor every day.” → Yesterday, the king …", "/^\\s*(yesterday,?\\s*the king\\s+)?gave gold to the poor\\s*\\.?\\s*$/i", "give → gave", "Yesterday, the king gave gold to the poor.", sk=PSI, d="H", ans="gave gold to the poor"),
    F("Rewrite as a negative: “We celebrated the centenary.”", "We didn't celebrate the centenary|We did not celebrate the centenary", "didn't + base verb", "We didn't celebrate …", sk=PSQ, d="H"),
    C("Fix the paragraph: type the correct past simple of each verb in brackets.", "In 1947, a ship {0} (carry) the first tree from Oslo. Workers {1} (put) it in Trafalgar Square, and thousands of people {2} (come) to see it. The tree {3} (stand) there until January.",
      ["carried", "put", "came", "stood"], "carry: y → ied; put, come and stand are irregular.", "carried / put / came / stood", (("standed", "stand → stood."), ("comed", "come → came.")), sk=PSI, d="VH"),
    W("Write 3–4 sentences about a gift you once gave or received. Say what it was, who gave it, when, and how you felt. Use at least three past simple verbs (one irregular).",
      [("says what the gift was and who gave it", "gave|got|received|bought|made|sent"), ("says when", "last|ago|in 20|on my|when i|yesterday"),
       ("uses past simple verbs (regular -ed and irregular)", "\\b\\w+ed\\b[\\s\\S]*\\b(gave|got|bought|made|sent|was|were|felt|took|went|saw|had)\\b|\\b(gave|got|bought|made|sent|was|were|felt|took|went|saw|had)\\b[\\s\\S]*\\b\\w+ed\\b")],
      "Last year my grandfather gave me a wooden chess set. He made it himself. I was so surprised, and I played with it every evening. I still use it now.", words=30, sent=(3, 5), sk="Writing", d="VH",
      hint="Plan: what, who, when, feelings. Then check every verb: regular -ed, or the irregular form?"),
    # More: review in later round
    F("Review: they ___ (build) a huge wooden horse.", "built", "", "build → built.", (("builded", "build is irregular: built."),), sk=PSI),
    F("Review: the trees ___ (not grow) well at first.", "didn't grow|did not grow", "", "didn't + base verb.", sk=PSQ),
    F("Review: we ___ (plan) the ceremony carefully.", "planned", "", "plan → planned (double n).", (("planed", "Short vowel + one consonant: double it → planned."),), sk=PSR),
    MC("Review: which sentence is correct?", "Who taught you to play chess?", ["Who did taught you to play chess?", "Who teached you to play chess?"], o="O2", skill=PSQ,
       reason="When who is the subject, no did: Who taught you …? teach → taught."),
]
BANK_12 = {"r": L12[:2] + P12[0:5], "p": L12[2:] + P12[5:16], "a": P12[16:22], "m": P12[22:]}

# ================================================================== 1.3 should / shouldn't (Track 05)
T05 = L("Track 05 · Be My Guest: giving gifts", "On a radio programme, Razia and Sandeep answer questions about gifts.", "cup:ge7/track05",
        [{"e": "📻", "t": "The radio programme"}, {"e": "💐🍬", "t": "Gifts"}, {"e": "🎁", "t": "Wrapping"}])
L13 = lis([MC("Listen to Track 05. Which country do Razia and Sandeep talk about?", "India", ["China", "Thailand"], o="O3", skill=LI, reason="in India white flowers are for funerals"),
           F("Listen again. Razia says it's a good idea to take a box of sweets or dried ___.", "fruits|fruit", "Something sweet that is dried.", "a box of sweets or dried fruits", sk=LI),
           MC("Listen again. Why shouldn't you give white flowers?", "They are for funerals.", ["They are too expensive.", "They are unlucky at weddings only."], o="O3", skill=LI, reason="Because in India white flowers are for funerals."),
           F("Listen again. Money should be in odd units like 11, 51 or ___. Type the next number they say.", "101|one hundred and one", "Listen to the list of numbers.", "11, 51, 101, 501", sk=LI),
           MC("Listen again. When do people usually open gifts?", "after all the guests have gone home", ["immediately, in front of everyone", "on the next birthday"], o="O3", skill=LI,
              reason="We keep them and only open them after all the guests have gone home.")], T05)
LR13 = REP("Track 05: questions and advice with should. Listen, copy the stress and intonation (questions go up or down at the end), record yourself and compare, then answer.",
           [seg("cup:ge7/track05-1", "Should you be careful when giving flowers?", "Type the first word of the question.", "should", "A yes / no question about advice.", "Should you be careful …?", ("💐", "A question")),
            seg("cup:ge7/track05-2", "You should never give white flowers.", "Which word makes the advice stronger? Type it.", "never", "should … give", "You should never give white flowers.", ("🚫", "Strong advice")),
            seg("cup:ge7/track05-3", "Why is that? Why shouldn't you give white flowers?", "Type the negative form you hear.", "shouldn't|should not", "Why … you give …?", "Why shouldn't you give white flowers?", ("❓", "Asking why")),
            seg("cup:ge7/track05-4", "How should you wrap your gifts?", "Type the question word.", "how", "It asks about the way.", "How should you wrap your gifts?", ("🎁", "Asking how"))], o="O3")
P13 = [
    F("Example: It's a good idea to wrap it. → You should wrap it.\nNow you: It's a bad idea to give a clock. → You ___ give a clock.", "shouldn't|should not", "A bad idea → should + not.", "You shouldn't give a clock.",
      (("don't should", "The negative of should is shouldn't."), ("should", "A bad idea → shouldn't.")), sk=SH),
    F("It's Nina's birthday tomorrow. We ___ send her a card.", "should", "A good idea.", "should + base verb.", (("shouldn't", "Sending a card is a good idea → should."),), sk=SH),
    F("You should ___ (take) some fruit when you visit.", "take", "should + base verb (no to, no -s).", "should take.", (("to take", "No to after should."), ("takes", "No -s after should.")), sk=SH),
    F("___ I bring flowers? (asking for advice)", "Should", "Should + I + base verb?", "Should I bring flowers?", (("Do", "Ask for advice with Should."),), sk=SHQ),
    F("What ___ we bring to the party?", "should", "What + should + we + verb?", "What should we bring?", (("should to", "No to after should."), ("do should", "What should we …?")), sk=SHQ),
    F("He ___ eat so many sweets. It's bad for his teeth.", "shouldn't|should not", "A bad idea.", "shouldn't eat.", (("doesn't should", "The negative is shouldn't."),), sk=SH),
    F("Short answer: “Should we open the gifts now?” “No, we ___.”", "shouldn't|should not", "No, we + negative of should.", "No, we shouldn't.", (("don't", "Answer with the same verb: shouldn't."),), sk=SHQ),
    # Practice
    F("You ___ look carefully before you cross the road.", "should", "", "should look.", sk=SH),
    F("People ___ waste water.", "shouldn't|should not", "", "shouldn't waste.", sk=SH),
    F("Find the mistake. Type the whole sentence correctly: “You should to wrap your gift.”", "You should wrap your gift", "", "should + base verb (no to).", sk=SH, d="H"),
    F("Find the mistake. Type the whole sentence correctly: “She shoulds give it with both hands.”", "She should give it with both hands", "", "should never takes -s.", sk=SH, d="H"),
    F("Find the mistake. Type the whole sentence correctly: “Do I should take a present?”", "Should I take a present", "", "Questions: Should I …? (no do).", sk=SHQ, d="H"),
    F("Order the words to make a question: party / tell / Should / I / Wang / about / the", "Should I tell Wang about the party|Should I tell Wang about the party?", "Should + I + verb …?", "Should I tell Wang about the party?", sk=SHQ, d="H"),
    C("A doctor is speaking. Complete with should or shouldn't.", "You {0} do exercise four times a week. You {1} go to bed late – we all need eight hours' sleep. Young children {2} drink coffee. Everyone {3} spend some time outside every day.",
      ["should", "shouldn't|should not", "shouldn't|should not", "should"], "Good idea → should; bad idea → shouldn't.", "should / shouldn't / shouldn't / should", sk=SH, d="H"),
    F("Rewrite with should: “It's a good idea for you to ask your host first.” → You …", "/^\\s*(you\\s+)?should ask your host first\\s*\\.?\\s*$/i", "should + base verb", "You should ask your host first.", sk=SH, d="H", ans="You should ask your host first"),
    # Advanced
    C("Complete the radio interview.", "Interviewer: {0} you open a gift in front of the guests?\nGuest: No, you {1}. You {2} keep it and open it later.\nInterviewer: How {3} you wrap it?\nGuest: You should {4} it in colourful paper.",
      ["Should", "shouldn't|should not", "should", "should", "wrap"], "Question: Should …? Short answer: No, you shouldn't. should + base verb.", "Should / shouldn't / should / should / wrap", sk=SHQ, d="VH"),
    F("Your friend says: “I've got a bad headache.” Give advice with should (one sentence).", "/\\b(you\\s+)?should(n't| not)?\\s+\\w+/i", "You should … / You shouldn't …", "You should drink some water and rest.", sk=SH, d="H",
      ans="You should drink some water and rest"),
    F("Ask for advice with What should …? about a present for your teacher.", "/^\\s*what\\s+should\\s+(i|we)\\s+\\w+/i", "What should I / we …?", "What should I give my teacher?", sk=SHQ, d="H", ans="What should I give my teacher?"),
    F("Make it softer: “Don't give money.” → I don't think you ___ give money.", "should", "I don't think you + should + verb.", "I don't think you should give money.", (("shouldn't", "With I don't think, use should (the negative is already in don't)."),), sk=SH, d="VH"),
    W("A visitor asks: “What should I do when I visit a family in your country?” Write 3–4 pieces of advice with should and shouldn't, and give a reason for one of them.",
      [("at least two pieces of advice with should", "should\\s+\\w+[\\s\\S]*should\\s+\\w+"), ("one piece of advice with shouldn't", "shouldn['’]?t|should not"), ("a reason (because / so / that's because)", "because|so|that['’]s why|that is why")],
      "You should take off your shoes at the door. You should bring a small gift, like fruit. You shouldn't start eating before the oldest person. That's because we show respect to older people.",
      words=30, sent=(3, 5), sk="Writing", d="VH", hint="Plan: two things to do, one thing not to do, one reason. Then check: should + base verb, no to."),
    # More
    F("Review: You ___ open presents in public in some countries. (a bad idea)", "shouldn't|should not", "", "shouldn't open.", sk=SH),
    F("Review: ___ we take our shoes off? (asking for advice)", "Should", "", "Should we …?", sk=SHQ),
    MC("Review: which piece of advice is correct?", "You should give it with both hands.", ["You should to give it with both hands.", "You should gives it with both hands."], o="O3", skill=SH, reason="should + base verb."),
]
BANK_13 = {"r": L13[:1] + P13[0:6], "p": L13[1:] + [LR13] + P13[6:15], "a": P13[15:20], "m": P13[20:]}

# ================================================================== 1.4 Apostrophes (Track 06)
T06 = L("Track 06 · Alicia's family", "An interviewer asks Alicia about her family.", "cup:ge7/track06", [{"e": "👧", "t": "Alicia"}, {"e": "👵👴", "t": "Grandparents"}, {"e": "🌴", "t": "California"}])
L14 = lis([F("Listen to Track 06. Who is Alicia named after? Her ___ mother. Type one word.", "father's|fathers|fathers'", "Whose mother? Listen for my … mother.", "She's my father's mother.", sk=LI),
           MC("Listen again. Who was born first, Alicia or Carlos?", "Carlos", ["Alicia", "They are twins."], o="O4", skill=LI, reason="I've got an older brother. He's called Carlos."),
           MC("Listen again. Why hasn't Alicia got any cousins on her mother's side?", "Her mother is an only child.", ["They live in California.", "They emigrated."], o="O4", skill=LI, reason="My mother is an only child."),
           F("Listen again. Where do Rosa and Natalia live? Type the place.", "California", "A part of the USA.", "some of my relatives live in California", sk=LI)], T06)
P14 = [F("Example: the car of my father → my father's car.\nNow you: the name of my sister → my ___ name.", "sister's", "one sister → 's", "my sister's name.", (("sisters'", "One sister → sister's."), ("sisters", "Add an apostrophe: sister's.")), sk=AP),
       F("the house of my grandparents → my ___ house.", "grandparents'", "plural ending in -s → s'", "my grandparents' house.", (("grandparent's", "Two grandparents → grandparents'."),), sk=AP),
       F("the room of the children → the ___ room.", "children's", "children is an irregular plural → 's", "the children's room.", (("childrens'", "children has no -s: children's."),), sk=AP),
       F("Put the apostrophe in the right place. Type the whole sentence: “My cousins name is Su-Wei.” (one cousin)", "My cousin's name is Su-Wei", "One cousin → cousin's.", "My cousin's name is Su-Wei.", sk=AP, d="H"),
       F("Put the apostrophe in the right place. Type the whole sentence: “My fathers brothers live in Jakarta.” (one father)", "My father's brothers live in Jakarta", "Whose brothers? One father's.", "My father's brothers live in Jakarta.", sk=AP, d="H"),
       F("Put the apostrophe in the right place. Type the whole sentence: “Our science teachers names are Mr Hassan and Mrs Vidal.” (two teachers)", "Our science teachers' names are Mr Hassan and Mrs Vidal", "Two teachers → teachers'.", "teachers' names", sk=AP, d="H"),
       F("Type the word: your brother's or your sister's daughter.", "niece|a niece", "n…", "niece", sk="Vocabulary"),
       F("Type the word: people in your family who lived a long time ago.", "ancestors", "a…", "ancestors", sk="Vocabulary"),
       C("Complete the email to a distant relative.", "My {0} (grandmother) name is Lan. I'm named after my {1} (mother) father. My {2} (parents) house is near the river, and my {3} (aunt) children live in Canada.",
         ["grandmother's", "mother's", "parents'", "aunt's"], "One person → 's; plural ending in -s → s'.", "grandmother's / mother's / parents' / aunt's", sk=AP, d="H"),
       W("Reply to a relative who is researching your family history (3–4 sentences): give your grandparents' names, say who you are named after (or not), and mention relatives in other places. Use 's or s' twice.",
         [("names grandparents", "grand"), ("says who you are (or are not) named after", "named after|my name"), ("uses 's or s' at least twice", "\\w['’]s?\\b[\\s\\S]*\\w['’]s?\\b")],
         "My grandparents on my father's side are called Hung and Mai. I'm named after my mother's father. My parents' house is in Hue, and my uncle's family lives in Australia.", words=25, sent=(3, 5), sk="Writing", d="VH",
         hint="Plan: names, named after, relatives abroad. Then check every apostrophe: one person 's, plural s'.")]
BANK_14 = {"r": L14[:2] + P14[:5], "p": L14[2:] + P14[5:]}

# ================================================================== 1.5 Relative clauses
P15 = [
    F("Example: I share ancestry with people. They live far away. → I share ancestry with people who live far away.\nNow you: I've got an aunt ___ lives in Lima.", "who|that", "a person → who", "an aunt who lives in Lima.",
      (("which", "which is for things. An aunt is a person → who."), ("whose", "whose is for possession (his, her). Here: who.")), sk=RC),
    F("This is the map ___ shows the family's journey.", "which|that", "a thing → which / that", "the map which shows …", (("who", "A map is a thing → which / that."),), sk=RC),
    F("He's the boy ___ grandfather was a sailor.", "whose", "his grandfather → whose", "the boy whose grandfather …", (("who's", "who's = who is. Possession → whose."), ("who", "Possession (his grandfather) → whose.")), sk=RW),
    F("We did a DNA test ___ told us about our ancestors.", "which|that", "a thing", "a test which / that told us …", sk=RC),
    F("The people ___ settled here came from the north.", "who|that", "people", "the people who settled here …", sk=RC),
    F("She's the woman ___ family emigrated to Peru.", "whose", "her family → whose", "the woman whose family …", (("who's", "who's = who is. Possession → whose."),), sk=RW),
    F("The village ___ my parents were born is in the mountains.", "where", "a place + they were born there → where", "the village where …", (("which", "Look after the gap: my parents were born (there). A place + subject → where."),), sk=RW),
    # Practice
    F("Join with which / that: “You can do a DNA test. The test tells you where your ancestors came from.” → You can do a DNA test …", "/^\\s*(you can do a dna test\\s+)?(which|that) tells you where your ancestors came from\\s*\\.?\\s*$/i",
      "which / that replaces the test", "You can do a DNA test that tells you where your ancestors came from.", sk=RC, d="H", ans="that tells you where your ancestors came from"),
    F("Join with who: “I've got some cousins. They live in Italy.”", "I've got some cousins who live in Italy|I have got some cousins who live in Italy|I've got some cousins that live in Italy",
      "who replaces they", "I've got some cousins who live in Italy.", (("I've got some cousins who they live in Italy", "who already means they – take they out."),), sk=RC, d="H"),
    F("Join with whose: “I'm one of three students in my class. Our ancestors came from Limerick.” → I'm one of three students …", "/^\\s*(i'?m one of three students\\s+)?whose ancestors came from limerick\\s*\\.?\\s*$/i",
      "whose replaces our", "… whose ancestors came from Limerick.", sk=RW, d="H", ans="whose ancestors came from Limerick"),
    F("Find the mistake. Type the whole sentence correctly: “I found a record who was 200 years old.”", "I found a record which was 200 years old|I found a record that was 200 years old", "", "a record = a thing → which / that.", sk=RC, d="H"),
    F("Find the mistake. Type the whole sentence correctly: “That's the man who's family knew mine.”", "That's the man whose family knew mine|That is the man whose family knew mine", "", "who's = who is; possession → whose.", sk=RW, d="H"),
    F("Find the mistake. Type the whole sentence correctly: “There are apps which they help you find relatives.”", "There are apps which help you find relatives|There are apps that help you find relatives", "", "which replaces they – don't repeat it.", sk=RC, d="H"),
    MC("Which sentence is correct?", "There was once a land bridge that linked the two continents.", ["There was once a land bridge who linked the two continents.", "There was once a land bridge that it linked the two continents."], o="O5", skill=RC,
       reason="a bridge = a thing → that / which; don't repeat it."),
    C("Complete the article.", "Lan has a grandmother {0} kept old letters. One letter mentioned the village {1} the family lived. There, Lan met a man {2} father had known her great-grandparents, and he showed her a photo {3} was a hundred years old.",
      ["who|that", "where", "whose", "which|that"], "person → who; place + subject → where; possession → whose; thing → which / that.", "who / where / whose / which", sk=RW, d="VH"),
    # Advanced
    F("Write a definition with who: What is a cousin?", "/\\bcousin\\b.*\\b(who|that)\\b/i", "A cousin is someone who …", "A cousin is someone who is the child of your aunt or uncle.", sk=RC, d="H", ans="A cousin is someone who is the child of your aunt or uncle"),
    F("Write a definition with which / that: What is a family tree?", "/\\bfamily tree\\b.*\\b(which|that)\\b/i", "A family tree is a diagram which …", "A family tree is a diagram which shows the people in a family.", sk=RC, d="H",
      ans="A family tree is a diagram which shows the people in a family"),
    F("Write one sentence about someone in your family with whose.", "/\\bwhose\\s+\\w+/i", "I have an uncle whose …", "I have an aunt whose children live in Canada.", sk=RW, d="H", ans="I have an aunt whose children live in Canada"),
    C("Improve the paragraph: join the short sentences with who, which or whose.", "My uncle did a test. {0} test compared his DNA with people all over the world. → My uncle did a test {1} compared his DNA with people all over the world. He met a cousin. {2} parents live in Cairo. → He met a cousin {3} parents live in Cairo.",
      ["The", "which|that", "Her|His", "whose"], "Write the missing word in each short sentence, then the relative pronoun that replaces it.", "The → which / that; Her (or His) → whose", sk=RW, d="VH"),
    W("Write 3–4 sentences about a person in your family history. Use who, which / that and whose at least once each.",
      [("uses who", "\\bwho\\b"), ("uses which or that for a thing", "\\b(which|that)\\b"), ("uses whose", "\\bwhose\\b")],
      "My great-grandfather was a fisherman who lived in Hoi An. He had a boat which he built himself. He married a woman whose family made silk, and they opened a small shop.",
      words=30, sent=(3, 5), sk="Writing", d="VH", hint="Plan: a person, a thing they had, someone connected to them. Then check: who for people, which / that for things, whose for 'his / her'."),
    # More
    F("Review: I met a girl ___ brother plays for the national team.", "whose", "", "whose brother.", sk=RW),
    F("Review: These are the letters ___ my grandmother kept.", "which|that", "", "letters = things → which / that.", sk=RC),
    F("Review: The man ___ helped us was very kind.", "who|that", "", "a man → who.", sk=RC),
    F("Review: Type the whole sentence correctly: “She's the girl who's mother is a pilot.”", "She's the girl whose mother is a pilot|She is the girl whose mother is a pilot", "", "who's = who is; possession → whose.", sk=RW, d="H"),
    F("Review: Join with where: “This is the town. My grandfather grew up there.” → This is the town …", "/^\\s*(this is the town\\s+)?where my grandfather grew up\\s*\\.?\\s*$/i", "where replaces there", "This is the town where my grandfather grew up.", sk=RW, d="H", ans="where my grandfather grew up"),
    F("Review: Join with which: “We found an old photo. It showed my great-grandparents.” → We found an old photo …", "/^\\s*(we found an old photo\\s+)?(which|that) showed my great-grandparents\\s*\\.?\\s*$/i", "which replaces it", "We found an old photo which showed my great-grandparents.", sk=RC, d="H", ans="which showed my great-grandparents"),
]
BANK_15 = {"r": P15[0:7], "p": P15[7:15], "a": P15[15:20], "m": P15[20:]}

# ================================================================== 1.6 Present perfect (Track 07, survey questions 1–5)
T07 = L("Track 07 · The class survey", "Anisha and Felipe answer a class survey about their first term at secondary school.", "cup:ge7/track07",
        [{"e": "👧", "t": "Anisha"}, {"e": "👦", "t": "Felipe"}, {"e": "📋", "t": "The survey"}])
L16 = lis([MC("Listen to Track 07, question 1. Which subject has Anisha enjoyed?", "science", ["history", "geography"], o="O6", skill=LI, reason="I've enjoyed science. I like doing experiments in the lab."),
           F("Listen again. Why has Felipe enjoyed English? Because they've read some good stories and done some creative ___.", "writing", "Something you do with a pen.", "we've done some creative writing", sk=LI),
           MC("Listen again, question 2. Which subject has Felipe enjoyed least?", "geography", ["history", "maths"], o="O6", skill=LI, reason="I don't like geography. I just don't find it interesting."),
           F("Listen again, question 4. What have they done in history? The Ancient ___.", "Greeks", "A people from long ago.", "We've done the Ancient Greeks.", sk=LI),
           MC("Listen again, question 5. Which mark did Anisha get for science?", "an A", ["a B", "a C"], o="O6", skill=LI, reason="I got an A for science.")], T07)
P16 = [
    F("Example: I / make / a lot of friends this term → I've made a lot of friends this term.\nNow you: We ___ (have) too much homework this term.", "have had|'ve had", "this term = up to now → have + past participle (have → had).",
      "We have had …", (("had", "this term is not finished → present perfect: have had."), ("have have", "Past participle of have is had.")), sk=PP),
    F("I ___ (enjoy) new subjects like design.", "have enjoyed|'ve enjoyed", "have + past participle (regular -ed).", "I have enjoyed.", (("enjoyed", "No finished time → present perfect: have enjoyed."),), sk=PP),
    F("My friend ___ (be) in trouble with the headteacher.", "has been|'s been", "My friend = he / she → has; be → been.", "has been.", (("have been", "My friend = he / she → has."), ("was", "No time given → present perfect: has been.")), sk=PP),
    F("We ___ (not play) any matches yet.", "haven't played|have not played", "yet → present perfect negative.", "haven't played.", (("didn't play", "yet → present perfect: haven't played."),), sk=PP),
    F("___ you ___ (see) the science labs? Type both missing words with a space.", "have seen", "Have + you + past participle (see → seen)?", "Have you seen the science labs?", (("did see", "No finished time → Have you seen …?"), ("have saw", "saw is the past simple. Use seen.")), sk=PP),
    F("I ___ (give) a presentation in history last week.", "gave", "last week = a finished time → past simple.", "I gave …", (("have given", "last week → past simple: gave."),), sk=PPS),
    F("In September I ___ (be) nervous.", "was", "In September = a finished time.", "I was nervous.", (("have been", "In September → past simple: was."),), sk=PPS),
    # Practice
    F("Anisha ___ (join) the school jazz band this term.", "has joined|'s joined", "", "has joined.", sk=PP),
    F("They ___ (do) three experiments so far.", "have done|'ve done", "", "have done (do → done).", (("have did", "did is the past simple. Use done."),), sk=PP),
    F("Felipe ___ (get) into trouble on his first day.", "got", "", "on his first day = finished → got.", (("has got", "on his first day → past simple: got."),), sk=PPS),
    F("Find the mistake. Type the whole sentence correctly: “I have joined the choir last week.”", "I joined the choir last week", "", "last week → past simple.", sk=PPS, d="H"),
    F("Find the mistake. Type the whole sentence correctly: “She has went to the lab twice this term.”", "She has been to the lab twice this term|She has gone to the lab twice this term", "", "After has we use been or gone, never went. Twice this term: she came back each time, so been.", sk=PP, d="H"),
    F("Find the mistake. Type the whole sentence correctly: “Did you ever play volleyball?” (any time up to now)", "Have you ever played volleyball", "", "ever (up to now) → Have you ever played …?", sk=PP, d="H"),
    MC("Which question asks about this term so far?", "Which subjects have you enjoyed this term?", ["Which subjects did you enjoy last term?", "Which subjects do you enjoy?"], o="O6", skill=PPS, reason="this term (not finished) → present perfect."),
    C("Complete the survey answers.", "Q: Have you done any after-school activities?\nA: Yes, I {0} (join) the chess club.\nQ: Which sports have you played?\nA: I {1} (play) basketball. Last Friday we {2} (win) our first match!",
      ["have joined|'ve joined", "have played|'ve played", "won"], "this term → present perfect; last Friday → past simple (win → won).", "have joined / have played / won", sk=PPS, d="H"),
    # Advanced
    C("Complete Daniel's blog with the present perfect or the past simple.", "My first term {0} (go) well. I {1} (enjoy) science more than any other subject. On my first day I {2} (lose) my timetable, but my teacher {3} (help) me find it. So far I {4} (not have) any bad marks.",
      ["has gone|'s gone", "have enjoyed|'ve enjoyed", "lost", "helped", "haven't had|have not had"], "this term / so far → present perfect; on my first day → past simple.", "has gone / have enjoyed / lost / helped / haven't had", sk=PPS, d="VH"),
    F("Answer the survey question with a full sentence: “What have you done in science this term?”", "/\\b(we|i)\\s*(have|['’]ve)\\s+(done|studied|made|learned|learnt|tested|grown|built|looked|used)\\b/i", "We've done … / I've …", "We've done some experiments with magnets.", sk=PP, d="H",
      ans="We've done some experiments with magnets"),
    F("Write a question for the class survey with Have you ever …?", "/^\\s*have you ever\\s+\\w+/i", "Have you ever + past participle …?", "Have you ever forgotten your homework?", sk=PP, d="H", ans="Have you ever forgotten your homework?"),
    F("Rewrite with so far: “I've made three friends.” (put so far at the end)", "I've made three friends so far|I have made three friends so far", "… so far.", "I've made three friends so far.", sk=PP, d="H"),
    W("Answer three of the survey questions about your own term (3–4 sentences). Use the present perfect for this term and the past simple for one finished moment (last week, on my first day …).",
      [("uses the present perfect (have / has + past participle)", "\\b(have|has|['’]ve|['’]s)\\s+(not\\s+)?\\w+(ed|en|ne|wn|un|ght|de|ot|een|ad|ld)\\b"), ("uses the past simple with a finished time", "last|on my first|yesterday|in september|ago|on monday"),
       ("talks about school (subjects, clubs, marks, friends)", "subject|science|maths|english|history|club|team|marks|friends|homework")],
      "I've enjoyed English and science this term. I've joined the art club and I've made lots of friends. On my first day I got lost, but now I know my way around.",
      words=28, sent=(3, 5), sk="Writing", d="VH", hint="Plan: two things up to now, one finished moment. Then check: have / has + past participle, or past simple with a finished time?"),
    # More
    F("Review: The headteacher ___ (speak) to me twice this term.", "has spoken|'s spoken", "", "speak → spoken.", (("has spoke", "spoke is the past simple. Use spoken."),), sk=PP),
    F("Review: I ___ (lose) my pencil case yesterday.", "lost", "", "yesterday → lost.", sk=PPS),
    MC("Review: choose the correct sentence.", "We've had two tests so far.", ["We had two tests so far.", "We've have two tests so far."], o="O6", skill=PPS, reason="so far → present perfect: have had."),
]
BANK_16 = {"r": L16[:1] + P16[0:6], "p": L16[1:] + P16[6:14], "a": P16[14:19], "m": P16[19:]}

# ================================================================== 1.7 Improve your writing
P17 = [MC("You are writing for the school website. Which style is best?", "friendly and clear, with correct grammar", ["very formal, like a business letter", "like a text message, with no full stops"], o="O7", skill=WO,
          reason="Readers are students and parents: friendly but correct."),
       MC("Which order of paragraphs follows the plan?", "impressions → subjects → progress → activities → conclusion", ["conclusion → subjects → impressions → activities → progress", "activities → impressions → conclusion → subjects → progress"], o="O7", skill=WO,
          reason="Plan: general impressions, subjects and homework, progress, after-school activities, conclusion."),
       F("Which phrase starts a conclusion? Type it: ___ in all, …", "All", "Two words: All in all.", "All in all = to sum up.", sk=WO),
       F("Complete: At ___, everything felt new. (at the beginning)", "first", "At first = at the beginning.", "At first …", sk=WO),
       F("Find the mistake. Type the whole sentence correctly: “Our teachers names are Mr Hill and Ms Rao.” (two teachers)", "Our teachers' names are Mr Hill and Ms Rao", "", "Two teachers → teachers'.", sk=AP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I have joined the drama club in October.”", "I joined the drama club in October", "", "in October → past simple.", sk=PPS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Its fun learning in a lab.”", "It's fun learning in a lab", "", "It's = it is.", sk=AP, d="H"),
       C("Complete the paragraph about progress.", "I've had good {0} in English and science. I {1} done so well in history, so I'm going to read more at home.", ["marks", "haven't|have not"], "a word for results / a negative of have", "marks / haven't", sk=WO, d="H"),
       F("Write the first sentence of your account (general impressions). Use the present perfect.", "/\\b(have|has|['’]ve)\\s+(gone|been|felt|enjoyed|liked|started|loved)\\b/i", "My first few weeks at … have gone …", "My first few weeks at Oak Park School have gone well.", sk=WO, d="H",
         ans="My first few weeks at Oak Park School have gone well"),
       MC("Peer check: which question is about tenses?", "Are the verb tenses correct (present perfect and past simple)?", ["Will it include photos?", "How long should it be?"], o="O7", skill=WO, reason="That checklist question is about the tenses you used.")]
BANK_17 = {"r": P17[:7], "p": P17[7:]}
BANK_KEEP_WRITING = {"1.1": "a", "1.7": "p"}

# ================================================================== 1.9 Fiction (Tracks 08–09)
T0809 = L("Tracks 08–09 · To Give (a traditional story)", "Listen to a traditional story about a generous king and a poor peasant.", "cup:ge7/track08",
          [{"e": "👑", "t": "The king"}, {"e": "👨‍🌾", "t": "The peasant"}, {"e": "🪙", "t": "Gold pieces"}])
T09 = dict(T0809, title="Track 09 · To Give (the ending)", audio="cup:ge7/track09")
L19 = lis([MC("Listen to Track 08. Why did the peasant camp by the palace gates?", "to be the first in line for gold in the morning", ["to steal the king's gold", "to sell his cattle"], o="O9", skill=LI,
              reason="so that he would be the first in line to receive some gold pieces"),
           MC("Listen again. What did the guard think the peasant was?", "a thief", ["a farmer", "a soldier"], o="O9", skill=LI, reason="he thought that the man must be a thief"),
           F("Listen again. How many gold pieces did the king give the peasant? Type a number.", "10|ten", "Listen after the king releases him.", "he gave the peasant ten gold pieces", sk=LI)], T0809)
L19b = lis([F("Listen to Track 09. The king gave the peasant ___ of his kingdom. Type one word.", "half", "Listen to the king's offer.", "half of my kingdom and half of my riches", sk=LI),
            MC("Listen again. How did the story end?", "There was no more poverty or hunger in the land.", ["The peasant became a thief.", "The king lost his kingdom."], o="O9", skill=LI,
               reason="there was no more poverty or hunger in the whole of the land")], T09)
P19 = [F("Complete with a time expression from the story: ___ upon a time, a merchant lived in a busy port.", "Once", "The traditional start.", "Once upon a time …", sk=ST),
       F("Complete: The ___ day, the girl came back with an empty basket.", "next", "the day after", "The next day …", sk=ST),
       F("Complete: Many years ___, a storm destroyed the merchant's ships.", "later", "after many years", "Many years later …", sk=ST),
       C("Complete the summary with past simple verbs.", "A peasant girl {0} (knock) on the merchant's door. He {1} (give) her a small basket of rice, and she {2} (share) it with eleven families.",
         ["knocked", "gave", "shared"], "knock and share are regular; give is irregular.", "knocked / gave / shared", sk=PSI, d="H"),
       F("Type the word: the lesson that a story teaches.", "moral|the moral", "m…", "moral", sk=ST),
       W("Write a short dialogue (4–6 lines) between the merchant and the girl at the end of “The Two Baskets”. Show how the merchant has changed.",
         [("written as a dialogue (names or quotation marks)", "[:‘'\"“]"), ("the merchant thanks or apologises", "thank|sorry|forgive|grateful"), ("shows the lesson about giving", "give|share|kind|generous")],
         "Merchant: I came here with nothing.\nGirl: Then take this basket. It's for you.\nMerchant: Thank you. I'm sorry I was so proud.\nGirl: Will you share the other one?\nMerchant: Yes. Now I understand – giving is the only wealth we keep.",
         words=30, sent=(1, 8), sk="Writing", d="VH", hint="Plan: what does each person say? Show the change. Then check punctuation and past / present tenses.")]
BANK_19 = {"r": L19 + P19[:4], "p": L19b + P19[4:]}

BANK = {"1.1": BANK_11, "1.2": BANK_12, "1.3": BANK_13, "1.4": BANK_14, "1.5": BANK_15, "1.6": BANK_16, "1.7": BANK_17, "1.9": BANK_19}

# ================================================================== Read lessons (Learner's Book texts rewritten by Camday; paragraphs = the lesson text)
READ = {
    "1.2": {"genre": "Information text (history)", "purpose": "Find out why some gifts between countries became famous, then write about a gift.",
            "source": "Topic and genre of Global English 7, Lesson 1.2 (LB p. 22). New Camday text.",
            "before": {"intro": "Countries sometimes give each other gifts. You are going to read about three of them: a tree, cherry trees and two pandas.",
                       "words": [["gift", "a present"], ["thank", "say or show that you are grateful"], ["friendship", "a good relationship between people or countries"], ["huge", "very, very big"]],
                       "question": "As you read, ask yourself: why did each country give its gift?"},
            "first": MC("You have read the whole text. What is the main idea?", "Some gifts help countries to show thanks and friendship.", ["Pandas are the most popular gift.", "Trees grow quickly in London."], o="O2", skill=RD,
                        reason="Paragraph 1 and paragraph 5 say it: gifts are a way to say 'thank you' or 'let's be friends'."),
            "close": [ev(F("Why did the people of Oslo first send a tree to London? Complete: to thank Britain for its help during the ___ World War.", "Second", "Look at paragraph 2.", "Paragraph 2: to thank Britain for its help during the Second World War.", sk=RD), 2),
                      EVQ("Which paragraph tells you how many cherry trees Tokyo gave?", 3, 5, "Paragraph 3: the mayor of Tokyo gave 3,020 cherry trees."),
                      ev(MC("In paragraph 3, what does “they” refer to in “because they were ill”?", "the earlier group of trees", ["the workers", "the visitors"], o="O2", skill=RD, reason="An earlier group of trees didn't survive because they (the trees) were ill."), 3),
                      ev(F("Find a word in paragraph 3 that means “stay alive”. Type it.", "survive", "It is in the sentence about the earlier trees.", "didn't survive = didn't stay alive.", sk=RD), 3),
                      ev(MC("Paragraph 4: about 20,000 people came on the first day. What does this tell you?", "The pandas were very popular.", ["The zoo was too small.", "People didn't like the gift."], o="O2", skill=RD,
                            reason="One step of inference: so many visitors on day one shows the pandas were very popular."), 4),
                      EVQ("Which paragraph explains why Japan sent new trees?", 3, 5, "Paragraph 3: the earlier trees didn't survive because they were ill.")],
            "lang": [F("Find the irregular past simple verb in this sentence from paragraph 2: “The people of Oslo sent it to thank Britain …”. Type it.", "sent", "", "send → sent (irregular).", sk=PSI),
                     F("Paragraph 3 says: “Workers planted them beside the river.” Type the past simple verb. Is it regular?", "planted", "", "plant → planted (regular, -ed).", sk=PSR),
                     F("Make a question about paragraph 4 with did: “China gave two pandas to the United States.” → What … ?", "What did China give to the United States|What did China give to the United States?",
                       "What + did + China + base verb …?", "What did China give to the United States?", sk=PSQ, d="H")],
            "write": W("Read to write: write a short paragraph (3–4 sentences) about another gift you know about (between countries, people or in your family). Say who gave it, when and why. Use the past simple.",
                       [("says who gave the gift and who received it", "gave|sent|got|received|bought|made"), ("says when", "in \\d{4}|last|ago|when|year"), ("says why", "because|to thank|to celebrate|so that|for")],
                       "In 2019, my class gave our teacher a photo album. We made it to thank her because she was leaving our school. She cried when she opened it!", words=25, sent=(3, 5), sk="Writing", d="VH",
                       hint="Who? When? Why? Then check every verb: past simple.")},
    "1.5": {"genre": "Personal accounts (magazine article)", "purpose": "Find out how three students traced their families, then compare their methods.",
            "source": "Topic and genre of Global English 7, Lesson 1.5 (LB p. 28). New Camday text.",
            "before": {"intro": "Some people want to know where their family came from. They use old letters, records or a DNA test.",
                       "words": [["trace", "find out where someone came from"], ["DNA", "the material in our cells we get from our parents"], ["record", "a written document that keeps information"], ["descended from", "related to someone who lived long ago"]],
                       "question": "As you read, note how each student found out about their family."},
            "first": MC("You have read the article. Which title fits it best?", "Three ways to trace your family", ["How to do a DNA test", "A holiday in the mountains"], o="O5", skill=RD,
                        reason="Each student used a different way: letters (Lan), DNA (Omar), ship records (Sofía)."),
            "close": [ev(MC("How did Lan find the village?", "A letter in her grandmother's box mentioned it.", ["A DNA test showed it.", "Her teacher told her."], o="O5", skill=RD, reason="Paragraph 2: one letter mentioned a village in the mountains."), 2),
                      ev(F("In paragraph 2, who does “mine” refer to in “whose family knew mine”? Lan's ___. Type one word.", "family", "mine = my …", "mine = my family (Lan's family).", sk=RD), 2),
                      EVQ("Which paragraph shows that a result was a surprise?", 3, 5, "Paragraph 3: Omar says 'I hadn't expected that at all.'"),
                      ev(F("Find a word in paragraph 4 that means “travelled by boat”. Type it.", "sailed", "Sofía's ancestors …", "sailed from Japan to Peru.", sk=RD), 4),
                      ev(MC("What does Sofía want to do one day?", "visit Japan", ["live in Peru", "do a DNA test"], o="O5", skill=RD, reason="Paragraph 4: I want to visit Japan one day."), 4),
                      EVQ("Which paragraph tells you what all three students agreed?", 5, 5, "Paragraph 5: every family has a journey, and every journey has a story.")],
            "lang": [F("Paragraph 3: “a DNA test that compares your DNA with people all over the world”. Type the relative pronoun.", "that", "", "that = which (a thing).", sk=RC),
                     F("Paragraph 2: “an old man whose family knew mine”. Which word shows possession? Type it.", "whose", "", "whose = his.", sk=RW),
                     F("Rewrite as two sentences: “I'm descended from people who sailed from Japan.” → I'm descended from people. ___ sailed from Japan. Type the missing word.", "They", "who replaces …", "They sailed from Japan.", sk=RC, d="H")],
            "write": W("Read to write: compare two of the students in 3–4 sentences. How did each one trace their family, and which method would you choose? Use who / which / whose once.",
                       [("names two students and their methods", "lan|omar|sof[ií]a"), ("says which method you would choose and why", "i would|i'd|i think|because"), ("uses who, which, that or whose", "\\b(who|which|that|whose)\\b")],
                       "Lan found letters which her great-great-grandmother wrote. Omar's uncle did a DNA test that compared his DNA with people all over the world. I would choose letters because they tell you real stories about people who lived long ago.",
                       words=28, sent=(3, 5), sk="Writing", d="VH", hint="Two students, two methods, your choice and a reason. Then check your relative pronouns.")},
    "1.9": {"genre": "A traditional-style story (fable)", "purpose": "Follow the events, notice the repeated action and explain the moral.",
            "source": "Genre and features of Global English 7, Lesson 1.9 Fiction (LB pp. 36–38). New Camday story; the book's story is heard in Tracks 08–09.",
            "before": {"intro": "Traditional stories often start with 'Once upon a time', repeat an action and end with a lesson (a moral).",
                       "words": [["merchant", "a person who buys and sells things"], ["proud", "thinking you are better than others"], ["wealth", "a lot of money and things"], ["moral", "the lesson that a story teaches"]],
                       "question": "As you read, look for the action that happens again and again."},
            "first": MC("You have read the story. What kind of story is it?", "a fable that teaches a lesson", ["a news report", "a science article"], o="O9", skill=RD, reason="It starts with 'Once upon a time', repeats an action and ends with a moral."),
            "close": [ev(MC("What was the merchant like at the start?", "rich and proud", ["poor and kind", "generous"], o="O9", skill=RD, reason="Paragraph 1: he was proud and he never shared anything."), 1),
                      ev(F("Paragraph 3: how many families did the girl share the rice with? Type a number.", "11|eleven", "", "I shared your rice with eleven families.", sk=RD), 3),
                      EVQ("Which paragraph shows the action that is repeated?", 4, 6, "Paragraph 4: Each morning she returned … each morning the merchant filled her basket."),
                      ev(MC("Paragraph 4: why did the merchant fill the basket “a little more willingly” each morning?", "He saw that the rice was helping the village.", ["He wanted to sell more rice.", "He was afraid of the girl."], o="O9", skill=RD,
                            reason="One step of inference: each morning she brought good news (a field planted, a well dug), so he began to want to help."), 4),
                      ev(F("Find the time expression that starts paragraph 5. Type it.", "Many years later", "", "Many years later shows a big jump in time.", sk=ST), 5),
                      EVQ("Which paragraph tells you the moral?", 6, 6, "Paragraph 6: what we give away is the only wealth we can never lose.")],
            "lang": [F("Paragraph 2: “The merchant laughed and gave her one small basket.” Type the irregular past simple verb.", "gave", "", "give → gave.", sk=PSI),
                     MC("Why does the writer repeat “each morning” in paragraph 4?", "to show the action happens again and again", ["to make the story shorter", "because it is a mistake"], o="O9", skill=ST, reason="Repetition is a feature of traditional stories."),
                     F("Paragraph 6: “what we give away is the only wealth we can never lose”. Type the word that means “money and things”.", "wealth", "", "wealth", sk=RD)],
            "write": W("Read to write: explain the moral of “The Two Baskets” in 3–4 sentences. Give one piece of evidence from the story and say whether you agree.",
                       [("states the moral", "give|share|wealth|lose"), ("gives evidence from the story (an event or a quotation)", "basket|storm|village|merchant|girl|paragraph"), ("says whether you agree and why", "agree|i think|because")],
                       "The moral is that what we give away can never be lost. When the merchant lost his ships, the girl helped him with two full baskets. I agree, because kindness comes back to us.",
                       words=28, sent=(3, 5), sk="Writing", d="VH", hint="Moral → evidence (what happens in the story) → your opinion. Then check your past simple verbs.")},
    "1.1": {"genre": "Information text", "purpose": "Compare greeting customs and write advice for a visitor.",
            "source": "Topic of Global English 7, Lesson 1.1 (LB pp. 20–21). New Camday text.",
            "before": {"intro": "People greet each other in different ways around the world.", "words": [["bow", "bend your head or body forward"], ["cheek", "the side of your face"], ["formal", "following polite, accepted ways"], ["respect", "a feeling that someone is important"]],
                       "question": "As you read, note one custom from each country."},
            "first": MC("You have read the text. What is it mainly about?", "different ways of greeting people around the world", ["how to travel cheaply", "the history of Japan"], o="O1", skill=RD, reason="Each paragraph describes greetings in one country."),
            "close": [ev(MC("What does a deeper bow show in Japan?", "more respect", ["that you are tired", "that you are happy"], o="O1", skill=RD, reason="Paragraph 2: a deeper bow shows more respect."), 2),
                      EVQ("Which paragraph describes a greeting with noses and foreheads?", 4, 6, "Paragraph 4: the hongi."),
                      ev(F("Paragraph 5: who greets first in Vietnam? Type two words: ___ people.", "younger people|younger", "", "Younger people greet older people first.", sk=RD), 5),
                      ev(MC("Why does the writer end with a smile?", "A smile is friendly in almost every culture.", ["Smiling is the only correct greeting.", "People in France don't smile."], o="O1", skill=RD, reason="Paragraph 6: a friendly smile works almost everywhere."), 6)],
            "lang": [F("Paragraph 3: “friends and family often greet each other with ‘la bise’”. Type the adverb of frequency.", "often", "", "often = many times (a habit).", sk=CU)],
            "write": W("Read to write: tell a visitor what to do in two of the countries in the text (2–3 sentences). Use should or the present simple.",
                       [("mentions two countries from the text", "(japan|france|new zealand|vietnam)[\\s\\S]*(japan|france|new zealand|vietnam)"), ("gives advice or describes a custom", "should|usually|often|people")],
                       "In Japan, you should bow a little when you meet someone. In Vietnam, younger people greet older people first, so you should say hello to the grandparents first.", words=22, sent=(2, 4), sk="Writing", d="VH",
                       hint="Choose two countries. Then check: should + base verb, or people + present simple.")},
}

# ================================================================== Unit Test (Unit 1)
T03 = L("Track 03 · How do you greet people?", "An interviewer asks two young people how they greet friends, adults and family.", "cup:ge7/track03",
        [{"e": "🧑‍🤝‍🧑", "t": "Friends"}, {"e": "🧑‍💼", "t": "Adults"}, {"e": "👨‍👩‍👧", "t": "Family"}])
T07t = L("Track 07 · The class survey", "Anisha and Felipe answer a class survey about their first term.", "cup:ge7/track07",
         [{"e": "👧", "t": "Anisha"}, {"e": "👦", "t": "Felipe"}, {"e": "📋", "t": "Questions 6–10"}])
LA1 = [MC("Do the speakers shake hands with their friends at school?", "No, they just say 'Hi'.", ["Yes, every morning.", "Only with their teachers."], reason="Oh no, we don't shake hands. We just say ‘Hi’."),
       F("What do they say to someone of their own age the first time? Type: Hello, nice to ___ you.", "meet", "", "Hello, nice to meet you.", sk=LI),
       MC("Why do they shake hands when they meet an adult?", "to be polite", ["because adults ask them to", "to say goodbye"], reason="We shake hands to be polite."),
       C("Complete the summary. (2 marks)", "With family members and close friends, they give them a {0}, and sometimes a kiss on the {1}.", ["hug", "cheek"], "", "hug / cheek", sk=LI)]
LB1 = [MC("What question does the interviewer ask first?", "Do you shake hands with your friends at school?", ["Do you bow to your teachers?", "Do you kiss your grandparents?"], reason="For example, do you shake hands with your friends at school?"),
       F("Type the question they might ask an adult: Hello, how ___ you?", "are", "", "Hello, how are you?", sk=LI),
       MC("Is it the same for both young people?", "Yes, they agree.", ["No, one of them shakes hands.", "No, one of them bows."], reason="Yes, it's the same for us."),
       C("Complete the summary. (2 marks)", "When they meet an adult for the first time they shake {0}, and they might say, 'Hello, how are {1}?'", ["hands", "you"], "", "hands / you", sk=LI)]
LA2 = [MC("Survey question 6: what has Anisha joined?", "the school jazz band", ["the football team", "the chess club"], reason="I've joined the school jazz band. I play the trumpet."),
       F("Which instrument does Anisha play? Type one word.", "trumpet|the trumpet", "", "I play the trumpet.", sk=LI),
       MC("Question 8: why did Felipe get into trouble?", "He was ten minutes late for a lesson.", ["He forgot his homework.", "He talked in class."], reason="I got into trouble for being ten minutes late for a lesson."),
       C("Complete the summary. (2 marks)", "Anisha has played {0}. At the end, Felipe says he has made a lot of new {1} and has enjoyed the term.", ["volleyball", "friends"], "", "volleyball / friends", sk=LI)]
LB2 = [MC("Question 6: what has Felipe done after school?", "He has played football.", ["He has joined the band.", "He hasn't done anything."], reason="I haven't had a lot of time but I've played football."),
       MC("Question 9: what did the headteacher speak to Felipe about?", "being late", ["his marks", "football"], reason="Yes, it was about being late."),
       F("What did the headteacher say to Anisha? Type: Good ___, Anisha.", "morning", "", "She said: ‘Good morning, Anisha.’", sk=LI),
       C("Complete the summary. (2 marks)", "Anisha {0} been in trouble. Both of them {1} enjoyed the term so far.", ["hasn't|has not", "have"], "", "hasn't / have", sk=LI)]

TXA = """The Lantern Exchange
Every autumn, the students of Hoa Binh Secondary School and Westfield School in Bristol exchange lanterns. The tradition started in 2015, when a Vietnamese teacher who was working in Bristol taught her class to make paper lanterns for the Mid-Autumn Festival.
The Bristol students sent their first lanterns to Vietnam by post. Many arrived crushed, so the next year the two schools changed the plan. Now each class sends instructions, not lanterns. The students who receive them make the lanterns themselves.
Last year, the Hoa Binh class chose a lantern shaped like a star. Westfield chose a fish, which is a symbol of good luck in Bristol's harbour area. On the night of the festival, both schools held a video call and showed their lanterns at the same time.
'It was amazing,' said Ruby, aged 12, from Westfield. 'We've never met the students in Hoa Binh, but I feel I know them now.' Her teacher agrees: 'The gift isn't the lantern. It's the friendship.'"""
TXB = """My Grandmother's Suitcase
When my grandmother emigrated from Lebanon to Brazil in 1968, she carried one small suitcase. Inside, there were two dresses, a photo of her parents and a bag of seeds from her father's garden.
For fifty years the suitcase stayed under her bed. Last summer, she finally opened it for me. The seeds were too old to grow, but the photo was still clear. She showed me the village where she was born and the brother who stayed behind.
We decided to find her brother's family. My cousin, whose father works with computers, found a website that helps people trace relatives. In October we had our first video call with Lebanon. My great-uncle had died, but his grandchildren were there, and they recognised the photo!
My grandmother cried, but she was happy. 'I left with one suitcase,' she said, 'and now I have a whole new family.'"""
RA = [MC("When did the lantern exchange start?", "in 2015", ["last year", "in 2005"], reason="The tradition started in 2015."),
      F("Who first taught the Bristol class to make lanterns? A Vietnamese ___. Type one word.", "teacher", "", "a Vietnamese teacher who was working in Bristol", sk=RD),
      MC("Why did the schools change the plan?", "Many lanterns arrived crushed.", ["The post was too expensive.", "The students got bored."], reason="Many arrived crushed, so the next year the two schools changed the plan."),
      F("What do the classes send now? Type one word.", "instructions", "", "Now each class sends instructions, not lanterns.", sk=RD),
      MC("What shape did Westfield choose last year?", "a fish", ["a star", "a moon"], reason="Westfield chose a fish."),
      F("In paragraph 2, who does “them” refer to in “make the lanterns themselves” – the students who receive the ___?", "instructions", "", "The students who receive them (the instructions) make the lanterns.", sk=RD),
      C("Evidence (2 marks): have the students met each other? Type yes or no, then copy the words that show it.", EV, ["no", "/we['’]ve never met the students/i || We've never met the students in Hoa Binh"], "", "no – “We've never met the students in Hoa Binh”.", sk=RD),
      C("Evidence (2 marks): what is the real gift, according to the teacher? Type one word, then copy the words that show it.", EV, ["/^\\s*(friendship|the friendship)\\s*$/i || friendship", "/(it['’]s the friendship|the gift isn['’]t the lantern)/i || It's the friendship."], "", "friendship – “The gift isn't the lantern. It's the friendship.”", sk=RD)]
RB = [MC("Where did the grandmother emigrate to?", "Brazil", ["Lebanon", "Portugal"], reason="she emigrated from Lebanon to Brazil in 1968"),
      F("In which year did she emigrate?", "1968", "", "in 1968", sk=RD),
      MC("What was inside the suitcase?", "two dresses, a photo and a bag of seeds", ["money and a map", "books and a clock"], reason="two dresses, a photo of her parents and a bag of seeds"),
      F("Why couldn't they plant the seeds? They were too ___. Type one word.", "old", "", "The seeds were too old to grow.", sk=RD),
      MC("Who found the website?", "the writer's cousin", ["the grandmother", "the great-uncle"], reason="My cousin, whose father works with computers, found a website."),
      F("When did they have their first video call with Lebanon? Type the month.", "October", "", "In October we had our first video call with Lebanon.", sk=RD),
      C("Evidence (2 marks): was the great-uncle alive at the time of the call? Type yes or no, then copy the words that show it.", EV, ["no", "/my great-uncle had died/i || My great-uncle had died"], "", "no – “My great-uncle had died”.", sk=RD),
      C("Evidence (2 marks): how did the grandmother feel at the end? Type one feeling, then copy the words that show it.", EV,
        ["/^\\s*(happy|glad|joyful|delighted|emotional|moved)\\s*$/i || happy", "/(she was happy|now i have a whole new family|my grandmother cried)/i || she was happy"], "", "happy – “she was happy”.", sk=RD)]

GA = [F("Use of English: In 1912 Tokyo ___ (give) 3,020 cherry trees to Washington.", "gave", "", "give → gave", sk=PSI),
      F("Use of English: The workers ___ (carry) the boxes to the ship.", "carried", "", "carry → carried", sk=PSR),
      F("Use of English: ___ the pandas arrive safely?", "Did", "", "Did + base verb", sk=PSQ),
      F("Use of English: You ___ give white flowers in India. (a bad idea)", "shouldn't|should not", "", "shouldn't", sk=SH),
      F("Use of English: Type the whole sentence correctly: “You should to wrap the gift.”", "You should wrap the gift", "", "should + base verb", sk=SH),
      F("Use of English: My ___ house is near the beach. (two grandparents)", "grandparents'", "", "grandparents'", sk=AP),
      F("Use of English: I've got a cousin ___ lives in Canada.", "who|that", "", "who", sk=RC),
      F("Use of English: He's the boy ___ sister is a famous singer.", "whose", "", "whose", sk=RW),
      F("Use of English: We ___ (do) three experiments so far this term.", "have done|'ve done", "", "have done", sk=PP),
      MC("Use of English: Choose the correct sentence.", "I gave a presentation last week.", ["I have given a presentation last week.", "I give a presentation last week."], reason="last week → past simple")]
GB = [F("Use of English: The people of Oslo ___ (send) a tree to London in 1947.", "sent", "", "send → sent", sk=PSI),
      F("Use of English: He ___ (stop) the car and got out.", "stopped", "", "stop → stopped", sk=PSR),
      F("Use of English: The first trees ___ (not survive).", "didn't survive|did not survive", "", "didn't + base verb", sk=PSQ),
      F("Use of English: ___ I take a present when I visit? (asking for advice)", "Should", "", "Should I …?", sk=SHQ),
      F("Use of English: Type the whole sentence correctly: “She shoulds give it with both hands.”", "She should give it with both hands", "", "should, no -s", sk=SH),
      F("Use of English: The ___ room is upstairs. (more than one child)", "children's", "", "children's", sk=AP),
      F("Use of English: This is the app ___ helps you find relatives.", "which|that", "", "which / that", sk=RC),
      F("Use of English: I met a woman ___ grandparents came from Ghana.", "whose", "", "whose", sk=RW),
      F("Use of English: ___ you joined any clubs yet?", "Have", "", "Have you joined …?", sk=PP),
      MC("Use of English: Choose the correct sentence.", "We've had two tests so far.", ["We had two tests so far.", "We've have two tests so far."], reason="so far → present perfect")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about a gift you received in the past. Say who gave it and when. Use the past simple.",
            [("past simple verb (gave, got, received, bought …)", "\\b(gave|got|received|bought|sent|made)\\b"), ("says when", "last|ago|in \\d{4}|on my|when i|yesterday")],
            "My aunt gave me a watch on my twelfth birthday.", words=8, sent=(1, 1), hint="Who? What? When? Past simple.")
    q28 = W("Q28 (2 marks). A new student asks how to greet teachers at your school. Write TWO pieces of advice: one with should and one with shouldn't.",
            [("advice with should + base verb", "\\bshould\\s+(?!n)\\w+"), ("advice with shouldn't + base verb", "shouldn['’]?t\\s+\\w+|should not\\s+\\w+")],
            "You should say 'Good morning' and smile. You shouldn't call teachers by their first name.", words=12, sent=(2, 2), o="O3", hint="One should, one shouldn't, each with a base verb.")
    q29 = W("Q29 (6 marks). Write an account of your first term at secondary school for the school website (80–100 words). Use paragraphs: impressions, subjects, activities, conclusion.",
            [("Content: general impressions and the first days", "first|at first|weeks|new"), ("Content: subjects, homework or marks", "subject|science|maths|english|history|homework|marks"),
             ("Organisation: clear paragraphs that follow the plan", "\\n[\\s\\S]*\\n"), ("Organisation: linking phrases (at first, also, but, all in all)", "\\b(at first|also|but|all in all|to sum up|so)\\b"),
             ("Language: present perfect for this term (I've joined / we've done)", "\\b(have|has|['’]ve)\\s+(not\\s+)?\\w+(ed|en|ne|wn|un|ght|de|ot|een|ad)\\b"), ("Language: past simple for finished moments and correct apostrophes", "\\b(was|were|got|went|gave|had|lost)\\b")],
            "My first term at Lake View School has gone really well.\nAt first, I was nervous and I got lost on my first day. Now I know everyone in my class.\nMy favourite subject is science because we've done lots of experiments. We've had a lot of maths homework, but my marks have been good.\nI've joined the football team and I've played in two matches.\nAll in all, I've enjoyed my first term and I've made some great friends.",
            words=70, sent=(5, 12), o="O7", hint="Plan four paragraphs. Present perfect for this term, past simple for a finished moment. Check apostrophes.")
    return [q27, q28, q29]


TESTS = {1: (paper((T03, LA1), (T07t, LA2), TXA, RA, GA, writing_set()), paper((T03, LB1), (T07t, LB2), TXB, RB, GB, writing_set()))}

# ================================================================== 7 pause questions in each lesson video (k1–k7, in the order the video asks them):
# k1 the opening text · k2 new words · k3 meaning · k4 form · k5 after example 4 · k6 after example 8 · k7 after the mistake
def K(o, prompt, right, w1, w2, why): return MC(prompt, right, [w1, w2], o=o, reason=why)


STOPS = {
    "1.1": [K("O1", "In the opening text, how do people in Japan usually greet each other?", "They bow.", "They kiss on the cheek.", "They press noses.", "In Japan, people usually bow."),
            K("O1", "Which word means “move your head down and up to say yes or hello”?", "nod", "wave", "hug", "To nod is to move your head down and up."),
            K("O1", "We use the present simple for customs because they …", "happen again and again", "are happening right now", "finished long ago", "Customs are habits: things people usually do."),
            K("O1", "Which form is correct? My grandmother ___ me a hug.", "gives", "give", "giving", "she → add -s: gives."),
            K("O1", "Which question is correct?", "Does your brother bow to his teacher?", "Do your brother bow to his teacher?", "Does your brother bows to his teacher?", "he → Does + base verb."),
            K("O1", "Which sentence is a negative in the present simple?", "Teenagers don't shake hands.", "Teenagers not shake hands.", "Teenagers doesn't shake hands.", "they → don't + base verb."),
            K("O1", "Which sentence is correct?", "In Thailand, people put their hands together.", "In Thailand, people puts their hands together.", "In Thailand, people putting their hands together.", "people = they → put, no -s.")],
    "1.2": [K("O2", "In the opening text, when did the first tree arrive in London?", "in 1947", "in 1912", "in 1972", "The people of Oslo sent the first tree in 1947."),
            K("O2", "Which word means “a formal event to celebrate something”?", "ceremony", "centenary", "friendship", "A ceremony is a formal event."),
            K("O2", "We use the past simple for …", "finished actions in the past", "habits now", "things happening now", "Finished actions, often with a time word."),
            K("O2", "What is the past simple of carry?", "carried", "carryed", "carred", "consonant + y → ied."),
            K("O2", "What is the past simple of plan?", "planned", "planed", "planted", "Short vowel + one consonant: double it."),
            K("O2", "Which question is correct?", "Who gave you the chess set?", "Who did gave you the chess set?", "Who give you the chess set?", "who is the subject: no did, past form gave."),
            K("O2", "Which sentence is correct?", "Did the trees survive?", "Did the trees survived?", "Were the trees survive?", "Did + base verb.")],
    "1.3": [K("O3", "In the phone-in, why shouldn't you give white flowers in India?", "They are for funerals.", "They are too expensive.", "They are unlucky at birthdays.", "White flowers are for funerals."),
            K("O3", "Which word means “the person who invites you to their home”?", "host", "guest", "occasion", "The host invites you."),
            K("O3", "Should is used to …", "give advice", "talk about the past", "make a rule with no choice", "should = a good idea."),
            K("O3", "Which is correct after should?", "should take", "should to take", "should takes", "should + base verb."),
            K("O3", "Which question asks for advice?", "Should I take my shoes off?", "Do I should take my shoes off?", "I should take my shoes off?", "Put should first."),
            K("O3", "“I don't think you ___ give money.”", "should", "shouldn't", "must", "The negative is already in don't."),
            K("O3", "Which sentence is correct?", "You should bring something small.", "You should to bring something small.", "You should brings something small.", "No to after should.")],
    "1.4": [K("O4", "In the opening text, who is Minh named after?", "his mother's father", "his father's mother", "his uncle", "I'm named after my mother's father."),
            K("O4", "Which word means “your brother's or sister's daughter”?", "niece", "nephew", "cousin", "A niece is your brother's or sister's daughter."),
            K("O4", "An apostrophe + s shows that something …", "belongs to someone", "is plural", "happened in the past", "my father's car = the car of my father."),
            K("O4", "Two parents, one house: which is correct?", "my parents' house", "my parent's house", "my parents's house", "A plural ending in s: the apostrophe goes after the s."),
            K("O4", "The room of the children is …", "the children's room", "the childrens' room", "the childrens room", "children has no -s: children's."),
            K("O4", "One cousin: which is correct?", "My cousin's name is Su-Wei.", "My cousins' name is Su-Wei.", "My cousins name is Su-Wei.", "One cousin → cousin's."),
            K("O4", "Which sentence is correct?", "My aunts live in Hue.", "My aunt's live in Hue.", "My aunts' live in Hue.", "A plain plural (more than one aunt) has no apostrophe.")],
    "1.5": [K("O5", "In the opening text, what did Lan's grandmother keep?", "old letters", "old photos", "a DNA test", "Lan has a grandmother who kept old letters."),
            K("O5", "Which word means “find out where something or someone came from”?", "trace", "settle", "record", "To trace your family."),
            K("O5", "A relative clause tells us …", "which person or thing we mean", "when something happened", "how often something happens", "It identifies or adds information about a noun."),
            K("O5", "I've got an aunt. She lives in Lima. → I've got an aunt ___ lives in Lima.", "who", "which", "whose", "A person → who."),
            K("O5", "He's the boy ___ grandfather was a sailor.", "whose", "who's", "who", "his grandfather → whose."),
            K("O5", "The village ___ my parents were born is in the mountains.", "where", "which", "who", "A place + a new subject → where."),
            K("O5", "Which sentence is correct?", "There are websites which help you trace relatives.", "There are websites which they help you trace relatives.", "There are websites who help you trace relatives.", "which already means they; websites are things.")],
    "1.6": [K("O6", "In the opening text, what happened on Anh's first day?", "She got lost.", "She joined the drama club.", "She had a bad mark.", "On my first day I got lost."),
            K("O6", "Which word means “until now”?", "so far", "term", "headteacher", "so far = until now."),
            K("O6", "We use the present perfect for …", "a time that isn't finished, like this term", "a finished time, like last week", "the future", "Up to now: this term, so far, ever, yet."),
            K("O6", "What is the past participle of do?", "done", "did", "doed", "Do, did, done."),
            K("O6", "I ___ a presentation last week.", "gave", "have given", "have give", "last week = a finished time."),
            K("O6", "She ___ to the lab twice so far – she isn't there now.", "has been", "has gone", "went", "has been = went and came back."),
            K("O6", "Which sentence is correct?", "I lost my timetable on my first day.", "I have lost my timetable on my first day.", "I have lose my timetable on my first day.", "on my first day = finished → past simple.")],
    "1.7": [K("O7", "In the opening account, what is the writer's favourite subject?", "science", "maths", "history", "My favourite subject is science."),
            K("O7", "Which word means “the last part, which sums up”?", "conclusion", "draft", "impression", "A conclusion sums up."),
            K("O7", "Each paragraph of an account should have …", "one main idea", "one sentence", "every idea", "One paragraph = one main idea."),
            K("O7", "Which paragraph comes first in the plan?", "general impressions", "after-school activities", "conclusion", "The plan starts with general impressions."),
            K("O7", "Which phrase starts a conclusion?", "All in all,", "At first,", "On Thursdays,", "All in all = to sum up."),
            K("O7", "Which tense fits “this term”?", "I've joined the choir this term.", "I joined the choir this term yesterday.", "I join the choir this term last week.", "this term → present perfect."),
            K("O7", "Which sentence is correct?", "I joined the drama club in October.", "I have joined the drama club in October.", "I have join the drama club in October.", "in October = a finished time.")],
    "1.9": [K("O9", "In the opening story, what was the merchant like at the start?", "rich and proud", "poor and kind", "generous", "He was proud and never shared anything."),
            K("O9", "Which word means “happy to give money, time or help to others”?", "generous", "proud", "peasant", "generous = happy to give."),
            K("O9", "Time expressions in a story show …", "the order of events and how much time passes", "who the characters are", "where the story happens", "Once upon a time, The next day, Many years later …"),
            K("O9", "Which expression starts a traditional story?", "Once upon a time", "In the end", "The next day", "The traditional opening."),
            K("O9", "Which expression shows a long time has passed?", "Many years later", "The next day", "One morning", "Many years later = a big jump in time."),
            K("O9", "Which expression shows an action happens again and again?", "Each morning", "In the end", "Once upon a time", "Each morning = every morning."),
            K("O9", "Which sentence is correct?", "The next day, the girl came back.", "The next day, the girl come back.", "Next day the girl comes back yesterday.", "A story in the past: came.")],
}


READ.update({
    "1.3": {"genre": "Advice text (guide)", "purpose": "Find the advice about gifts and the reasons for it, then write advice for a visitor.",
            "source": "Topic and genre of Global English 7, Lesson 1.3 (LB p. 24). New Camday text.",
            "before": {"intro": "When you visit a family in another country, a gift is a good idea. But the rules are not the same everywhere.",
                       "words": [["host", "the person who invites you to their home"], ["polite", "showing good manners and respect"], ["tradition", "a custom that people have followed for a long time"], ["suitable", "right for a person, a time or a situation"]],
                       "question": "As you read, find one thing you should do and one thing you shouldn't do."},
            "first": MC("You have read the text. What is it mainly about?", "how to choose and give a gift when you visit a family", ["the history of red envelopes", "why people don't open presents"], o="O3", skill=RD,
                        reason="Paragraph 1 asks: what should you give, and how should you give it?"),
            "close": [ev(MC("What do children in Vietnam receive at Tet?", "lucky money in red envelopes", ["clocks", "white flowers"], o="O3", skill=RD, reason="Paragraph 2: lucky money in red envelopes."), 2),
                      ev(MC("Why shouldn't you give a clock in China?", "Some people think it brings bad luck.", ["It is too expensive.", "It is not polite to wrap it."], o="O3", skill=RD, reason="Paragraph 2: some people think it brings bad luck."), 2),
                      EVQ("Which paragraph tells you which gifts are suitable for most visits?", 3, 5, "Paragraph 3: sweets, fruit or flowers."),
                      ev(F("Paragraph 4: why do many people give presents with both hands? To show ___. Type one word.", "respect", "", "to show respect", sk=RD), 4),
                      ev(MC("Paragraph 5: your host doesn't open your present. What should you think?", "It's normal in some cultures – don't worry.", ["The host doesn't like it.", "You gave the wrong gift."], o="O3", skill=RD,
                            reason="One step of inference: paragraph 5 says don't worry; people open gifts later."), 5),
                      EVQ("Which paragraph says you should always wrap your gift?", 4, 5, "Paragraph 4: You should always wrap your gift.")],
            "lang": [F("Paragraph 2: “In China, you ___ give a clock.” Type the missing word from the text.", "shouldn't", "", "shouldn't = a bad idea.", sk=SH),
                     F("Paragraph 1 asks a question for advice. Complete it: “But what ___ you give?”", "should", "", "What should you give?", sk=SHQ),
                     MC("In paragraph 3, what does “the occasion” mean?", "the special event, such as a wedding", ["the gift", "the host's home"], o="O3", skill=RD, reason="occasion = a special event.")],
            "write": W("Read to write: write advice (3–4 sentences) for a visitor to a family in your country. Use should and shouldn't and give one reason.",
                       [("advice with should", "should\\s+(?!n)\\w+"), ("advice with shouldn't", "shouldn['’]?t|should not"), ("a reason", "because|so|that['’]s why")],
                       "You should bring some fruit or cakes. You should take off your shoes at the door. You shouldn't open the gift in front of your host because it isn't polite here.",
                       words=25, sent=(3, 5), sk="Writing", d="VH", hint="Two shoulds, one shouldn't, one because. Then check: should + base verb.")},
    "1.4": {"genre": "Personal profile", "purpose": "Learn about Minh's family, then write about your own family with apostrophes.",
            "source": "Topic and genre of Global English 7, Lesson 1.4 (LB p. 26). New Camday text.",
            "before": {"intro": "Minh writes about his family for a class project on family trees.",
                       "words": [["relative", "a member of your family"], ["only child", "a child with no brothers or sisters"], ["ancestors", "people in your family who lived a long time ago"], ["emigrate", "leave your country to live in another country"]],
                       "question": "As you read, count Minh's cousins and find where some relatives live."},
            "first": MC("You have read the profile. What is it about?", "Minh's family, near and far", ["Minh's school in Canada", "a farm in Da Nang"], o="O4", skill=RD, reason="Every paragraph describes a part of Minh's family."),
            "close": [ev(MC("Who was a teacher in Da Nang?", "Minh's mother's father", ["Minh's father", "Minh's great-grandmother"], o="O4", skill=RD, reason="Paragraph 1: my mother's father, who was a teacher in Da Nang."), 1),
                      ev(MC("Why hasn't Minh got any aunts or uncles on his mother's side?", "His mother is an only child.", ["They emigrated.", "They died long ago."], o="O4", skill=RD, reason="Paragraph 2: my mother is an only child."), 2),
                      ev(F("How many cousins has Minh got? Type a number.", "4|four", "", "Paragraph 2: I've got four cousins.", sk=RD), 2),
                      ev(F("How old is Minh's great-grandmother? Type the number.", "94|ninety-four", "", "Paragraph 3: she's ninety-four!", sk=RD), 3),
                      ev(MC("Why do Minh's cousins in Canada speak English and French?", "They were born in Canada.", ["They study in France.", "Their parents are teachers."], o="O4", skill=RD,
                            reason="One step of inference: paragraph 4 – they were born there, and Canada uses English and French."), 4),
                      EVQ("Which paragraph tells you about a new baby?", 5, 5, "Paragraph 5: my sister is having a baby.")],
            "lang": [F("Paragraph 1: “I'm named after my mother's father.” Whose father? Type two words: my ___ father.", "mother's", "", "mother's = of my mother (one person, 's).", sk=AP),
                     F("Paragraph 4: “My aunt's children were born there.” How many aunts are in this sentence? Type a number.", "1|one", "", "aunt's = one aunt.", sk=AP),
                     MC("Paragraph 5: what will Minh be next year?", "an uncle", ["a nephew", "a cousin"], o="O4", skill=RD, reason="Next year I'm going to be an uncle!")],
            "write": W("Read to write: write 3–4 sentences about your own family like Minh. Use 's or s' twice.",
                       [("talks about family members", "mother|father|sister|brother|grand|aunt|uncle|cousin"), ("uses 's or s' at least twice", "\\w['’]s?\\b[\\s\\S]*\\w['’]s?\\b")],
                       "My name is Lan. I'm named after my father's mother. My parents' house is in Hue, and my uncle's children live in Australia.", words=22, sent=(3, 5), sk="Writing", d="VH",
                       hint="Who are you named after? Where do relatives live? Then check each apostrophe.")},
    "1.6": {"genre": "Students' accounts (school website)", "purpose": "Compare three students' first terms and the tenses they use.",
            "source": "Topic and genre of Global English 7, Lesson 1.6 (LB p. 30). New Camday text.",
            "before": {"intro": "Three new students write about their first term at secondary school.",
                       "words": [["term", "one of the parts of the school year"], ["lab", "a room for science experiments"], ["mark", "a number or letter a teacher gives for your work"], ["so far", "until now"]],
                       "question": "As you read, decide who has had the best start, and why."},
            "first": MC("You have read the text. What do all three students write about?", "their first term at Riverside Secondary School", ["their summer holidays", "a robotics competition"], o="O6", skill=RD, reason="Paragraph 1: they wrote about their first term."),
            "close": [ev(MC("What can the robot that Anh's club built do?", "follow a line", ["talk", "fly"], o="O6", skill=RD, reason="Paragraph 2: a small robot that can follow a line."), 2),
                      ev(MC("Why did Anh get lost on her first day?", "The building is so big.", ["She arrived late.", "She lost her timetable."], o="O6", skill=RD, reason="Paragraph 2: because the building is so big."), 2),
                      ev(F("How many experiments has Daniel done in the lab so far? Type a number.", "3|three", "", "Paragraph 3: three experiments.", sk=RD), 3),
                      ev(MC("Paragraph 3: how does Daniel feel about maths?", "It is harder than at primary school, but his teacher helps.", ["It is his favourite subject.", "It is very easy."], o="O6", skill=RD,
                            reason="Maths has been harder … my teacher has helped me a lot."), 3),
                      EVQ("Which paragraph tells you that someone was nervous at first?", 4, 4, "Paragraph 4: In September I was nervous."),
                      ev(MC("Priya says “not yet, anyway!”. What does she mean?", "She is joking that she may get into trouble later.", ["She is in trouble now.", "She never wants to come to school."], o="O6", skill=RD,
                            reason="One step of inference: yet means up to now, so she jokes it might still happen."), 4)],
            "lang": [F("Paragraph 4: “I ___ a talk in English last week.” Type the verb from the text.", "gave", "", "last week → past simple gave.", sk=PPS),
                     F("Paragraph 3: “We've done three experiments in the lab ___ ___.” Type the two words that mean until now.", "so far", "", "so far → present perfect.", sk=PP),
                     MC("Why does Anh write “I got lost on my first day” and not “I've got lost”?", "on my first day is a finished time", ["got is irregular", "it happened many times"], o="O6", skill=PPS, reason="A finished time → past simple.")],
            "write": W("Read to write: write a short paragraph (3–4 sentences) for the school website about your term so far. Use the present perfect twice and the past simple once with a finished time.",
                       [("present perfect", "\\b(have|has|['’]ve|['’]s)\\s+(not\\s+)?\\w+(ed|en|ne|wn|un|ght|de|ot|een|ad|ld)\\b"), ("past simple with a finished time", "last|on my first|yesterday|in september|ago")],
                       "I've made three new friends this term. I've joined the art club and I've painted a mural with them. Last week I gave a talk in science, and I wasn't nervous!",
                       words=25, sent=(3, 5), sk="Writing", d="VH", hint="Up to now → have / has + past participle. Finished time → past simple.")},
    "1.7": {"genre": "Account (model for the school website)", "purpose": "See how a good account is organised, then plan your own.",
            "source": "Genre and plan of Global English 7, Lesson 1.7 (LB p. 32). New Camday model text.",
            "before": {"intro": "This is a model account of a student's first weeks at secondary school. Look at how each paragraph has one main idea.",
                       "words": [["account", "a written description of what happened"], ["paragraph", "a group of sentences about one main idea"], ["impression", "what you think or feel about something"], ["conclusion", "the last part, which sums up"]],
                       "question": "As you read, give each paragraph a short title."},
            "first": MC("You have read the account. How is it organised?", "one main idea in each paragraph, ending with a conclusion", ["one long paragraph", "in the order the subjects appear on the timetable"], o="O7", skill=RD,
                        reason="Impressions → subjects → progress → activities → conclusion."),
            "close": [EVQ("Which paragraph gives the writer's general impressions?", 1, 5, "Paragraph 1: everything felt big and new, but now I feel at home."),
                      EVQ("Which paragraph is about homework?", 2, 5, "Paragraph 2: a lot of homework in maths but not much in art."),
                      ev(MC("Which subject does the writer need to work harder at?", "history", ["science", "English"], o="O7", skill=RD, reason="Paragraph 3: I haven't done so well in history yet."), 3),
                      ev(F("What does the writer do on Thursdays? Type one word.", "basketball", "", "Paragraph 4: I've played basketball on Thursdays.", sk=RD), 4),
                      EVQ("Which paragraph sums up the term?", 5, 5, "Paragraph 5 starts with All in all.")],
            "lang": [F("Paragraph 5 starts with a phrase that sums up. Type it (three words).", "All in all", "", "All in all = to sum up.", sk=WO),
                     F("Paragraph 1: “At ___, everything felt big and new.” Type the missing word.", "first", "", "At first = at the beginning.", sk=WO),
                     MC("Why is the account written mostly in the present perfect?", "It is about the term up to now.", ["It is about the future.", "It tells a story from long ago."], o="O7", skill=PP, reason="this term → present perfect.")],
            "write": W("Read to write: write a plan for your own account – five short notes, one for each paragraph (impressions, subjects, progress, activities, conclusion).",
                       [("impressions", "first|impression|felt|new|big"), ("subjects or homework", "subject|science|maths|english|homework"), ("activities", "club|team|sport|choir|band"), ("conclusion", "all in all|enjoyed|sum")],
                       "1 At first it felt big and new.\n2 Subjects: science is my favourite, lots of maths homework.\n3 Progress: good marks in English.\n4 Activities: I've joined the football team.\n5 All in all, I've enjoyed it.",
                       words=25, sent=(1, 8), sk="Writing", d="VH", hint="One note per paragraph. Short notes are fine.")},
})


# ------------------------------------------------------------------ Units 2–9 (one module each, when written)
for _n in range(2, 10):
    try: _m = __import__(f"bank7_u{_n}")
    except ImportError: continue
    BANK.update(_m.BANK); TESTS.update(_m.TESTS); READ.update(getattr(_m, "READ", {})); BANK_KEEP_WRITING.update(getattr(_m, "BANK_KEEP_WRITING", {})); STOPS.update(getattr(_m, "STOPS", {}))
