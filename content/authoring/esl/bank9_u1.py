# -*- coding: utf-8 -*-
"""Camday ESL Stage 9 · Unit 1 Views and voices: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE9 recordings (Tracks 02–07); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

IN, CX, PS, PP, RA, PC, PH, AB = "-ing forms", "Working out meaning from context", "Present simple and present continuous", "Present simple passive", "Noticing attitude in reports", "Present continuous passive", "Speculating about a photo", "Describing people in an autobiography"

# ================================================================== 1.1 -ing forms (Track 02)
T02 = L("Track 02 · Talking in class", "A journalist asks six students what they think about talking in class.", "cup:ge9/track02",
        [{"e": "🗣️", "t": "Talking"}, {"e": "🤫", "t": "Quiet"}, {"e": "🇪🇸", "t": "Spanish lesson"}])
L11 = lis([MC("Listen to Track 02. What does Eva often do instead of interrupting the teacher?", "she asks a classmate", ["she stays quiet", "she looks in a book"], o="O1", skill=LI, reason="I often ask a classmate instead of interrupting the teacher."),
           MC("Listen again. How does Tarak say you can learn?", "by comparing answers", ["by working alone", "by listening to music"], o="O1", skill=IN, reason="you can learn by comparing answers"),
           MC("Listen again. What does Anna think talking in class does?", "it distracts you from getting on with your work", ["it helps you to concentrate", "it makes lessons shorter"], o="O1", skill=IN, reason="Talking in class distracts you from getting on with your work."),
           MC("Listen again. Why does Han like Spanish lessons?", "you have to talk a lot to practice speaking", ["the teacher is funny", "there is no homework"], o="O1", skill=LI, reason="You have to talk a lot because you need to practice speaking Spanish!"),
           MC("Listen again. What does Milo say helps him to learn?", "sharing ideas with friends", ["doing maths problems", "working in silence"], o="O1", skill=IN, reason="Sharing ideas with friends helps me to learn.")], T02)
P11 = [F("Example: I enjoy working in pairs.\nNow you: ___ ideas helps me to learn. (share)", "Sharing", "", "-ing as subject", sk=IN),
       F("I don't mind ___ in groups. (work)", "working", "", "mind + -ing", sk=IN), F("You can learn by ___ answers. (compare)", "comparing", "", "by + -ing", sk=IN),
       F("I got into trouble for ___ in class. (chat)", "chatting", "", "for + -ing", sk=IN), F("She avoids ___ the teacher. (interrupt)", "interrupting", "", "avoid + -ing", sk=IN),
       F("Our teacher suggested ___ a quiz. (do)", "doing", "", "suggest + -ing", sk=IN),
       F("Type the word: take someone's attention away from what they are doing.", "distract", "d…", "distract", sk="Vocabulary"),
       F("Talking too much stops you from ___. (concentrate)", "concentrating", "", "from + -ing", sk=IN), F("I'm tired of ___ people to be quiet. (tell)", "telling", "", "of + -ing", sk=IN),
       F("___ a new language takes time. (learn)", "Learning", "", "-ing as subject", sk=IN),
       F("Find the mistake. Type the whole sentence correctly: “Share ideas helps me to learn.”", "Sharing ideas helps me to learn", "", "-ing as subject", sk=IN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I got into trouble for chat.”", "I got into trouble for chatting", "", "for + -ing", sk=IN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She avoids to interrupt the teacher.”", "She avoids interrupting the teacher", "", "avoid + -ing", sk=IN, d="H"),
       F("Type the word: a student in the same class as you.", "classmate|a classmate", "c…", "classmate", sk="Vocabulary"),
       F("Type the words: speak angrily to someone who did something wrong. (two words)", "tell off", "t… o…", "tell off", sk="Vocabulary"),
       C("Complete the message.", "Hi Bao! I'm worried about {0} (speak) in front of the class tomorrow. {1} (practice) helps, so I keep {2} (read) my notes. Do you mind {3} (listen) to me later?",
         ["speaking", "Practicing", "reading", "listening"], "-ing forms", "speaking / Practicing / reading / listening", sk=IN, d="H"),
       F("Practice: Thank you for ___ me. (help)", "helping", "", "for + -ing", sk=IN),
       F("Write one sentence that starts with an -ing form as the subject.", "/^[A-Z][a-z]+ing\\b[\\s\\S]*\\b(is|helps|makes|can|was|takes|gives)\\b/", "Reading … helps me …", "Reading before bed helps me to relax.", sk=IN, d="H",
         ans="Reading before bed helps me to relax."),
       F("Write one sentence about something you sometimes get into trouble for.", "/\\b(get|got) into trouble for \\w+ing\\b/i", "I sometimes get into trouble for …ing", "I sometimes get into trouble for forgetting my homework.", sk=IN, d="H",
         ans="I sometimes get into trouble for forgetting my homework."),
       W("Give your view on talking in class (3–4 sentences). Use at least three -ing forms.",
         [("uses an -ing form", "\\b\\w{3,}ing\\b"), ("uses three -ing forms", "(\\b\\w{3,}ing\\b[\\s\\S]*){3}")],
         "I think talking quietly in class is useful. Explaining a problem to a friend helps me to understand it. However, chatting about other things stops me from concentrating, so I try to avoid doing it.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I enjoy ___ new words. (learn)", "learning", "", "enjoy + -ing", sk=IN),
       F("Review: He left without ___ goodbye. (say)", "saying", "", "without + -ing", sk=IN),
       MC("Review: which sentence is correct?", "Comparing answers helps me to learn.", ["Compare answers helps me to learn.", "To comparing answers helps me to learn."], o="O1", skill=IN, reason="-ing as subject."),
       ]
BANK_11 = {"r": L11[:2] + P11[0:5], "p": L11[2:] + P11[5:16], "a": P11[16:19], "m": P11[19:]}

# ================================================================== 1.2 the teenage brain (light, reading)
P12 = [F("'Remarkable' describes skills, so it is an ___.", "adjective", "", "word class", sk=CX), F("The brain keeps ___ until our mid-twenties. (develop)", "developing", "", "keep + -ing", sk=CX),
       F("Scientists have found ___ that teenagers are sensible.", "evidence", "", "evidence", sk=CX), F("Type the word: using your imagination to make something new.", "creativity", "c…", "creativity", sk="Vocabulary"),
       MC("'Reckless' is followed by 'taking silly risks'. What does it mean?", "not careful", ["very clever", "very kind"], o="O2", skill=CX, reason="the explanation follows the word"),
       MC("Which is a context clue?", "an example after 'for example'", ["the page number", "the title of the magazine"], o="O2", skill=CX, reason="examples explain words"),
       F("Find the mistake. Type the whole sentence correctly: “Scientists have found evidences.”", "Scientists have found evidence", "", "evidence is uncountable", sk=CX, d="H"),
       F("Write one sentence about a skill teenagers are good at.", "/\\b(teenagers?|young people|we)\\b[\\s\\S]*\\b(good at|better at|skill|able to)\\b/i", "Teenagers are good at …", "Teenagers are good at learning new technology quickly.", sk=CX, d="H",
         ans="Teenagers are good at learning new technology quickly.")]
BANK_12 = {"r": P12[:7], "p": P12[7:]}

# ================================================================== 1.3 present simple and continuous (Track 03)
T03 = L("Track 03 · Role models", "Theo, Leila and Mai talk about their role models.", "cup:ge9/track03",
        [{"e": "🎾", "t": "Tennis coach"}, {"e": "📚", "t": "Books"}, {"e": "⚽", "t": "Uncle"}])
L13 = lis([MC("Listen to Track 03. What is Leila reading at the beginning?", "an article about role models", ["a book about tennis", "a magazine about football"], o="O3", skill=PS, reason="An article about role models."),
           MC("Listen again. Who is Mai's role model?", "her tennis coach", ["a famous singer", "her mother"], o="O3", skill=LI, reason="My tennis coach."),
           MC("Listen again. What does Mai's coach encourage her to do?", "believe in herself", ["give up tennis", "play more slowly"], o="O3", skill=PS, reason="he encourages me to believe in myself"),
           MC("Listen again. What is Mai saving up for?", "a trip to a tennis camp", ["a new racket", "a book"], o="O3", skill=PS, reason="She's going to a tennis camp this summer … I'm saving up for the trip."),
           MC("Listen again. Why is Theo's uncle a role model for him?", "he is kind and always helping other people", ["he is a famous footballer", "he is very rich"], o="O3", skill=PS, reason="He's kind, he's patient … He's always helping other people.")], T03)
P13 = [F("Example: I'm reading a book at the moment.\nNow you: My coach ___ me to believe in myself. (encourage, habit)", "encourages", "", "habit → present simple", sk=PS),
       F("I ___ a book about her at the moment. (read)", "'m reading|am reading", "", "now → present continuous", sk=PS),
       F("She ___ to a tennis camp next month. (go, arrangement)", "'s going|is going", "", "arrangement → present continuous", sk=PS),
       F("He's always ___ other people. (help)", "helping", "", "always + continuous", sk=PS), F("It ___ on what they're famous for. (depend)", "depends", "", "state verb", sk=PS),
       F("I ___ up for the trip this year. (save)", "'m saving|am saving", "", "temporary situation", sk=PS),
       F("Type the words: admire and respect someone. (three words)", "look up to", "l… u… t…", "look up to", sk="Vocabulary"),
       F("What ___ you doing right now?", "are", "", "present continuous question", sk=PS), F("She ___ tennis every Saturday. (play)", "plays", "", "habit", sk=PS),
       F("They ___ Japanese this term. (study, temporary)", "'re studying|are studying", "", "temporary situation", sk=PS),
       F("Find the mistake. Type the whole sentence correctly: “I am knowing the answer.”", "I know the answer", "", "know is a state verb", sk=PS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She go to a tennis camp next week.”", "She's going to a tennis camp next week|She is going to a tennis camp next week", "", "arrangement → present continuous", sk=PS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “At the moment I read a book about her.”", "At the moment I'm reading a book about her|At the moment I am reading a book about her", "", "now → present continuous", sk=PS, d="H"),
       F("Type the word: a famous person.", "celebrity|a celebrity", "c…", "celebrity", sk="Vocabulary"),
       F("Type the word: having a strong effect on people.", "influential", "i…", "influential", sk="Vocabulary"),
       C("Complete the text.", "My cousin {0} (work) in a bookshop. This month she {1} (help) at a summer camp. She {2} (love) children, and she {3} (always / make) people laugh!",
         ["works", "'s helping|is helping", "loves", "'s always making|is always making"], "present simple and continuous", "works / is helping / loves / is always making", sk=PS, d="H"),
       F("Practice: I ___ my grandparents this weekend. (visit, arrangement)", "'m visiting|am visiting", "", "arrangement", sk=PS),
       F("Write one sentence about what you are doing this month that is different from usual.", "/\\b(this (month|week|term|year)|at the moment|these days)\\b[\\s\\S]*\\b(am|'m|is|are|'re) \\w+ing\\b|\\b(am|'m|is|are|'re) \\w+ing\\b[\\s\\S]*\\b(this (month|week|term|year)|at the moment|these days)\\b/i", "This month I'm …ing …", "This month I'm learning to swim.", sk=PS, d="H",
         ans="This month I'm learning to swim."),
       F("Write one sentence about someone who is 'always' doing something.", "/\\b(is|are|'s|'re) always \\w+ing\\b/i", "My brother is always …ing …", "My little brother is always asking questions.", sk=PS, d="H",
         ans="My little brother is always asking questions."),
       W("Describe your role model (3–4 sentences). Say what they usually do, what they are doing at the moment and why you look up to them.",
         [("uses the present simple", "\\b(works|lives|helps|loves|says|listens|teaches|plays|gives|trains|believes|gets|makes|does|always|usually|every)\\b"), ("uses the present continuous", "\\b(am|is|are|'s|'re|'m) \\w+ing\\b")],
         "My role model is my football coach, Mr Hai. He trains young players every evening and never gets angry. At the moment he's organising a tournament for children in our area. I look up to him because he always believes in us.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: She ___ in a hospital. (work)", "works", "", "present simple", sk=PS),
       F("Review: Look! It ___. (rain)", "'s raining|is raining", "", "now", sk=PS),
       MC("Review: which sentence is correct?", "He's always helping other people.", ["He always is helping other people.", "He's always help other people."], o="O3", skill=PS, reason="always + continuous."),
       ]
BANK_13 = {"r": L13[:2] + P13[0:5], "p": L13[2:] + P13[5:16], "a": P13[16:19], "m": P13[19:]}

# ================================================================== 1.4 present simple passive (Track 04)
T04 = L("Track 04 · Word clouds", "Two boys talk about word clouds that describe teenagers.", "cup:ge9/track04",
        [{"e": "☁️", "t": "Word clouds"}, {"e": "😤", "t": "Rebellious"}, {"e": "💞", "t": "Caring"}])
L14 = lis([MC("Listen to Track 04. What does the first word cloud show?", "the stereotype of a teenager", ["the positive qualities of teenagers", "the results of an exam"], o="O4", skill=LI, reason="The first one shows the stereotype of a teenager"),
           MC("Listen again. What does 'rebellious' mean, according to Boy 1?", "you don't do what you're told to do", ["you are very polite", "you are always late"], o="O4", skill=LI, reason="when you don't do what you're told to do"),
           MC("Listen again. What does 'defiant' mean?", "you are asked to do something and you refuse", ["you are very tired", "you are good at sport"], o="O4", skill=PP, reason="when you are asked to do something and you refuse to do it"),
           MC("Listen again. What does the second word cloud show?", "the positive qualities teenagers can have", ["the stereotype of adults", "words for food"], o="O4", skill=LI, reason="That shows the positive qualities that teenagers can have."),
           MC("Listen again. Where was the study carried out?", "in middle schools in Shanghai", ["in a London college", "in a Ha Noi primary school"], o="O4", skill=LI, reason="there was a study of some middle schools in Shanghai")], T04)
P14 = [F("Example: Teenagers are often described as lazy.\nNow you: We ___ told that teenagers are rude.", "are", "", "are + past participle", sk=PP),
       F("I'm ___ to help at home. (expect)", "expected", "", "be expected to", sk=PP), F("___ this word used about adults too?", "Is", "", "passive question", sk=PP),
       F("Phones ___ allowed in our classroom. (not)", "aren't|are not", "", "negative passive", sk=PP), F("The survey ___ carried out every year.", "is", "", "singular passive", sk=PP),
       F("Teenagers are often ___ on TV as lazy. (show)", "shown", "", "irregular participle", sk=PP),
       F("Type the word: not willing to obey rules.", "rebellious", "r…", "rebellious", sk="Vocabulary"),
       F("English ___ spoken all over the world.", "is", "", "is + past participle", sk=PP), F("These words ___ often used about young people.", "are", "", "plural passive", sk=PP),
       F("We ___ given a lot of homework. (not)", "aren't|are not", "", "negative passive", sk=PP),
       F("Find the mistake. Type the whole sentence correctly: “We are tell that we are lazy.”", "We are told that we are lazy", "", "are + past participle", sk=PP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Teenagers is often described as rude.”", "Teenagers are often described as rude", "", "plural → are", sk=PP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Does this word used about adults?”", "Is this word used about adults?|Is this word used about adults", "", "passive question with is", sk=PP, d="H"),
       F("Type the word: thinking about other people's feelings.", "considerate", "c…", "considerate", sk="Vocabulary"),
       F("Type the word: refusing to obey.", "defiant", "d…", "defiant", sk="Vocabulary"),
       C("Complete the text.", "Young people {0} (often / describe) as lazy. We {1} (tell) that we only care about phones. But good behaviour {2} (rarely / report), and our ideas {3} (not / ask) for.",
         ["are often described", "are told", "is rarely reported", "aren't asked|are not asked"], "present simple passive", "are often described / are told / is rarely reported / aren't asked", sk=PP, d="H"),
       F("Practice: Rice ___ grown in the Mekong Delta.", "is", "", "is + past participle", sk=PP),
       F("Complete the sentence about yourself: I'm often told that I'm …", "/^i'?m often told that i'?m \\w+/i", "I'm often told that I'm …", "I'm often told that I'm too quiet.", sk=PP, d="H",
         ans="I'm often told that I'm too quiet."),
       F("Write one sentence about what teenagers are expected to do.", "/\\b(teenagers|we|young people|students)\\b[\\s\\S]*\\b(are|aren't|are not) expected to\\b/i", "Teenagers are expected to …", "Teenagers are expected to help with the housework.", sk=PP, d="H",
         ans="Teenagers are expected to help with the housework."),
       W("Write 3–4 sentences about a stereotype of teenagers and whether it is true. Use the present simple passive at least twice.",
         [("uses the passive", "\\b(am|is|are|'m|'re|isn't|aren't) (often |always |usually |sometimes |rarely |never )?\\w+(ed|en|n|t)\\b"), ("uses it twice", "(\\b(am|is|are|'m|'re|isn't|aren't) (often |always |usually |sometimes |rarely |never )?\\w+(ed|en|n|t)\\b[\\s\\S]*){2}")],
         "Teenagers are often described as lazy. We are told that we spend all day on our phones. But in my class, most students are involved in sports or clubs after school. I think good behaviour is rarely noticed.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: We ___ asked to wear a uniform.", "are", "", "are + past participle", sk=PP),
       F("Review: This book is ___ by many teenagers. (read)", "read", "", "irregular participle", sk=PP),
       MC("Review: which sentence is correct?", "Teenagers are often described as rude.", ["Teenagers often describe as rude.", "Teenagers are often describe as rude."], o="O4", skill=PP, reason="are + past participle."),
       ]
BANK_14 = {"r": L14[:2] + P14[0:5], "p": L14[2:] + P14[5:16], "a": P14[16:19], "m": P14[19:]}

# ================================================================== 1.5 two reports (light, reading)
P15 = [F("The title of a news article is the ___.", "headline", "", "headline", sk=RA), F("A document many people sign is a ___.", "petition", "", "petition", sk=RA),
       F("'Lively' is a more ___ word than 'noisy'.", "positive", "", "connotation", sk=RA), F("Type the word: unfairly supporting one side.", "bias", "b…", "bias", sk="Vocabulary"),
       MC("Which headline gives a negative impression?", "Students cause chaos in city centre", ["Young people speak up for their river", "Students hand in petition"], o="O5", skill=RA, reason="'chaos' is negative"),
       MC("Which word is more positive?", "peacefully", ["noisily", "angrily"], o="O5", skill=RA, reason="peaceful = calm"),
       F("Find the mistake. Type the whole sentence correctly: “The march was peacefull.”", "The march was peaceful", "", "peaceful", sk=RA, d="H"),
       F("Rewrite this sentence to make it sound positive: “Noisy teenagers filled the park.”", "/\\b(lively|happy|cheerful|excited|enthusiastic|young people|students|friendly)\\b[\\s\\S]*\\bpark\\b/i", "Lively …", "Lively young people filled the park.", sk=RA, d="H",
         ans="Lively young people filled the park.")]
BANK_15 = {"r": P15[:7], "p": P15[7:]}

# ================================================================== 1.6 present continuous passive (Track 05)
T05 = L("Track 05 · Planning a presentation", "Three students plan a presentation on teenage life.", "cup:ge9/track05",
        [{"e": "📽️", "t": "Projector"}, {"e": "🪧", "t": "Placards"}, {"e": "🎨", "t": "Art room"}])
L16 = lis([MC("Listen to Track 05. What is the presentation about?", "teenage life", ["climate change", "sport"], o="O6", skill=LI, reason="a presentation on teenage life for our social studies lesson"),
           MC("Listen again. How do they want to start, after the title slide?", "with a photo of a group of teenagers and a question", ["with a long text", "with a video of a teacher"], o="O6", skill=LI, reason="a photo of a group of teenagers, just a photo, no words"),
           MC("Listen again. Where do they want to put the questions?", "on placards", ["on the board", "on a worksheet"], o="O6", skill=LI, reason="Shall we put the questions on placards?"),
           MC("Listen again. Why can't they go into the art room?", "it's being used for an exhibition", ["it's being painted", "it's locked"], o="O6", skill=PC, reason="It's being used for an exhibition."),
           MC("Listen again. What do they need to do first?", "plan the presentation", ["find photos", "buy paint"], o="O6", skill=LI, reason="We need to plan the presentation first.")], T05)
P16 = [F("Example: The hall is being used for an exam.\nNow you: The slides are ___ checked right now.", "being", "", "are being + past participle", sk=PC),
       F("The projector is being ___. (repair)", "repaired", "", "past participle", sk=PC), F("___ the posters being printed?", "Are", "", "passive question", sk=PC),
       F("The computers ___ being used at the moment. (not)", "aren't|are not", "", "negative", sk=PC), F("The art room is being ___ for an exhibition. (use)", "used", "", "past participle", sk=PC),
       F("Lunch is being ___ in the canteen. (serve)", "served", "", "past participle", sk=PC),
       F("Type the word: one page of a computer presentation.", "slide|a slide", "s…", "slide", sk="Vocabulary"),
       F("Our presentation ___ being filmed by the class.", "is", "", "singular", sk=PC), F("New desks are ___ delivered today.", "being", "", "being", sk=PC),
       F("The road outside school is ___ repaired. (be)", "being", "", "is being", sk=PC),
       F("Find the mistake. Type the whole sentence correctly: “The hall is using for an exam.”", "The hall is being used for an exam", "", "is being + past participle", sk=PC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The slides are being check now.”", "The slides are being checked now", "", "past participle", sk=PC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Is the posters being printed?”", "Are the posters being printed?|Are the posters being printed", "", "plural → are", sk=PC, d="H"),
       F("Type the word: practice before a performance.", "rehearse", "r…", "rehearse", sk="Vocabulary"),
       F("Type the word: the people who watch or listen.", "audience|the audience", "a…", "audience", sk="Vocabulary"),
       C("Complete the message.", "We can't use the hall because it {0} (paint). The chairs {1} (move) to the gym, and the posters {2} (print) right now. {3} the projector being fixed?",
         ["'s being painted|is being painted", "are being moved", "are being printed", "Is"], "present continuous passive", "is being painted / are being moved / are being printed / Is", sk=PC, d="H"),
       F("Practice: The new library ___ being built.", "is", "", "is being", sk=PC),
       F("Write one sentence about something that is being done at your school this week.", "/\\b(is|are|'s|'re) being \\w+(ed|en|n|t)\\b/i", "The … is being …", "The school garden is being cleaned this week.", sk=PC, d="H",
         ans="The school garden is being cleaned this week."),
       F("Make this sentence passive: “Workers are repairing the roof.”", "/^the roof is being repaired( by workers)?\\.?$/i", "The roof …", "The roof is being repaired.", sk=PC, d="H", ans="The roof is being repaired."),
       W("Write 3–4 sentences about a busy place right now (a school, a market, a station). Use the present continuous passive at least twice.",
         [("uses the present continuous passive", "\\b(is|are|'s|'re) being \\w+(ed|en|n|t)\\b"), ("uses it twice", "(\\b(is|are|'s|'re) being \\w+(ed|en|n|t)\\b[\\s\\S]*){2}")],
         "Our school is very busy today because of the open day. The classrooms are being decorated with posters. Snacks are being prepared in the canteen, and the main hall is being set up for a concert.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: The bridge is being ___. (build)", "built", "", "irregular participle", sk=PC),
       F("Review: The windows ___ being cleaned.", "are", "", "plural", sk=PC),
       MC("Review: which sentence is correct?", "The art room is being used for an exhibition.", ["The art room is using for an exhibition.", "The art room being used for an exhibition."], o="O6", skill=PC, reason="is being + past participle."),
       ]
BANK_16 = {"r": L16[:2] + P16[0:5], "p": L16[2:] + P16[5:16], "a": P16[16:19], "m": P16[19:]}

# ================================================================== 1.7 photo account (light)
P17 = [F("The girls are ___ sisters. (very likely)", "probably", "", "probably", sk=PH), F("It looks as ___ it's early morning.", "if", "", "it looks as if", sk=PH),
       F("She ___ be very happy – she's smiling. (sure)", "must", "", "must", sk=PH), F("Type the word: the part of a picture behind the main things.", "background|the background", "b…", "background", sk="Vocabulary"),
       MC("Which sentence shows you are not sure?", "They might be waiting for a bus.", ["They are waiting for a bus.", "They waited for a bus."], o="O7", skill=PH, reason="might = possible"),
       MC("Which tense do we use for what is happening in a photo?", "the present continuous", ["the past simple", "the future"], o="O7", skill=PH, reason="is holding / are sitting"),
       F("Find the mistake. Type the whole sentence correctly: “It looks as it's early morning.”", "It looks as if it's early morning|It looks as if it is early morning", "", "as if", sk=PH, d="H"),
       F("Write one sentence that speculates about a person in a photo. Use might or must.", "/\\b(might|must|could)\\b\\s+(be|have)\\b/i", "He might be …", "He might be waiting for his sister.", sk=PH, d="H",
         ans="He might be waiting for his sister.")]
BANK_17 = {"r": P17[:7], "p": P17[7:]}

# ================================================================== 1.9 autobiography (Track 06, light)
T06 = L("Track 06 · An autobiography: talking about our parents", "You will hear part of an autobiography by a young chess player.", "cup:ge9/track06",
        [{"e": "🏀", "t": "Basketball"}, {"e": "♟️", "t": "Chess"}, {"e": "🍲", "t": "Cooking"}])
L19 = lis([MC("Listen to Track 06. Where were the writer and his brother walking?", "to the basketball court", ["to school", "to a chess club"], o="O9", skill=LI, reason="while we were walking to the basketball court"),
           MC("Listen again. What does Austin say about Dad?", "he's hard-working and wants the best for them", ["he's very funny", "he's always busy"], o="O9", skill=AB, reason="He's hardworking and wants the best for us"),
           MC("Listen again. What does the writer like most about Mum?", "she helps him with his chess", ["she buys him games", "she plays basketball"], o="O9", skill=AB, reason="Most of all, I like that she helps me with my chess.")], T06)
P19 = [F("She ___ to get up at five every morning.", "used", "", "used to", sk=AB), F("'Try again,' she ___ say. (habit in the past)", "would", "", "would", sk=AB),
       F("An autobiography is written in the ___ person.", "first", "", "first person", sk=AB), F("Type the word: not willing to change your mind.", "stubborn", "s…", "stubborn", sk="Vocabulary"),
       W("Write about a person who matters to you (6–8 sentences), as if it were part of your autobiography. Include a habit (used to / would), their exact words, and how you feel about them now.",
         [("uses used to or would", "\\b(used to|would)\\b"), ("uses direct speech", "['\"‘“][^'\"’”]{3,}['\"’”]")],
         "When I was small, my grandfather used to take me fishing every Sunday. We would leave the house before sunrise, and he would carry everything. He never caught many fish, but he always said, 'The river is the prize.' I thought that was silly at the time. I wanted to catch something big. Now I understand that he loved the quiet and the time with me. Those mornings are some of my happiest memories.",
         words=50, sent=(6, 10), sk="Writing", d="VH")]
BANK_19 = {"r": L19 + P19[:4], "p": P19[4:]}

BANK = {"1.1": BANK_11, "1.2": BANK_12, "1.3": BANK_13, "1.4": BANK_14, "1.5": BANK_15, "1.6": BANK_16, "1.7": BANK_17, "1.9": BANK_19}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 9, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "1.1": R("Magazine survey", "Read students' views on talking in class and notice -ing forms.", "Lesson 1.1 (LB pp. 12–13)", "Should students talk during lessons?",
             [["stuck", "unable to continue because something is difficult"], ["as long as", "only if"], ["the whole point", "the main reason"], ["the last word", "the final opinion"]],
             "As you read, find who is for and who is against talking in class.",
             MC("What is the article about?", "students' views on talking in class", ["a new school rule", "a football match"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("What does Linh do when she is stuck?", "asks the person next to her", ["asks the teacher", "goes home"], o="O1", skill=IN, reason="Paragraph 2."), 2),
              EVQ("Which paragraph gives a view against talking in class?", 3, 5, "Paragraph 3.", o="O1"),
              ev(MC("What has Huong got into trouble for?", "chatting about football", ["being late", "using her phone"], o="O1", skill=IN, reason="Paragraph 4."), 4),
              ev(MC("Why does Duy think talking is part of learning?", "practicing speaking matters in English lessons", ["talking is fun", "teachers like it"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “Chatting distracts me from ___ on with my work.” Type one word.", "getting", "", "from + -ing", sk=IN),
              F("Paragraph 2: “___ something to a friend helps me understand it.” Type one word.", "Explaining", "", "-ing as subject", sk=IN)],
             W2("Read to write: write two sentences giving your view on talking in class. Use -ing forms.", [("uses an -ing form", "\\b\\w{3,}ing\\b"), ("gives a view", "\\b(i think|in my view|i believe|i agree|i disagree|for me)\\b")],
                "I think talking quietly in class is helpful. Explaining things to friends helps me remember them.")),
    "1.2": R("Science magazine article", "Read about the teenage brain and work out the meaning of words from context.", "Lesson 1.2 (LB pp. 14–15)", "How is the teenage brain different?",
             [["connection", "a link between two things"], ["judgement", "the ability to make good decisions"], ["on the whole", "generally"], ["researcher", "a person who studies something carefully"]],
             "As you read, underline three words you don't know and guess their meaning from the context.",
             MC("What is the main idea of the article?", "the teenage brain is changing and learning fast", ["teenagers are lazy", "phones damage the brain"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("When is the brain busy rebuilding itself?", "between about twelve and twenty-five", ["before age five", "after forty"], o="O2", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph explains why some teenagers take risks?", 4, 5, "Paragraph 4.", o="O2"),
              ev(MC("What do brain scans show?", "teenagers develop remarkable skills", ["teenagers sleep too much", "the brain stops growing"], o="O2", skill=CX, reason="Paragraph 3."), 3),
              ev(MC("What does the researcher say teenagers are NOT?", "unfinished adults", ["fast learners", "creative"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “most young people have developed ___ skills”. Type one word.", "remarkable", "", "context clue", sk=CX),
              F("Paragraph 4: “some teenagers can be ___ – taking silly risks”. Type one word.", "reckless", "", "context clue", sk=CX)],
             W2("Read to write: explain the meaning of 'remarkable' in your own words, and say how you guessed it.", [("gives a meaning", "\\b(very good|impressive|amazing|special|excellent|great)\\b"), ("explains the clue", "\\b(because|describes|positive|context|praising)\\b")],
                "Remarkable means very good or impressive. I guessed it because it describes skills and the writer is praising teenagers.")),
    "1.3": R("Student blog", "Read a blog about a role model and notice the present simple and present continuous.", "Lesson 1.3 (LB pp. 16–17)", "Who is your role model?",
             [["complain", "say that you are not happy about something"], ["abroad", "in another country"], ["stranger", "a person you don't know"], ["extraordinary", "very unusual and special"]],
             "As you read, find what the aunt usually does and what she is doing now.",
             MC("What is the blog about?", "the writer's role model, an aunt who is a nurse", ["a famous footballer", "a trip abroad"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("What does Aunt Thu do at the moment?", "an evening course in English", ["a summer holiday", "a cooking class"], o="O3", skill=PS, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about celebrities as role models?", 4, 5, "Paragraph 4.", o="O3"),
              ev(MC("Who does she help?", "patients, neighbours and strangers", ["only her family", "nobody"], o="O3", skill=PS, reason="Paragraph 3."), 3),
              ev(MC("What is the writer doing now?", "saving up for a trip", ["working in a hospital", "writing a book"], o="O3", skill=PS, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “She's always ___ people”. Type one word.", "helping", "", "always + continuous", sk=PS),
              F("Paragraph 2: “At the moment she's ___ an evening course”. Type one word.", "doing", "", "present continuous", sk=PS)],
             W2("Read to write: write two sentences about someone you admire: one with the present simple and one with the present continuous.", [("present simple", "\\b(works|lives|helps|loves|always|never|every)\\b"), ("present continuous", "\\b(is|are|'s|am|'m) \\w+ing\\b")],
                "My cousin works in a bakery. At the moment she's learning to make wedding cakes.")),
    "1.4": R("Magazine article", "Read about a student project on stereotypes and notice the present simple passive.", "Lesson 1.4 (LB pp. 18–19)", "Are teenagers really rude?",
             [["common", "found often"], ["actual", "real"], ["nephew", "the son of your brother or sister"], ["rarely", "not often"]],
             "As you read, compare the two sets of words the adults used.",
             MC("What is the article about?", "a project that tested stereotypes of teenagers", ["a TV programme", "a new phone"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("What were the most common words at first?", "lazy, noisy and addicted to phones", ["kind and helpful", "polite and quiet"], o="O4", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph explains where stereotypes come from?", 4, 5, "Paragraph 4.", o="O4"),
              ev(MC("Who did the adults describe the second time?", "teenagers they actually knew", ["teenagers on TV", "teachers"], o="O4", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What do the students hope?", "their results will be shared with journalists", ["to make a film", "to stop using phones"], o="O4", skill=PP, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “Teenagers are often ___ as rude”. Type one word.", "described", "", "are + past participle", sk=PP),
              F("Paragraph 4: “Good behaviour is rarely ___.” Type one word.", "reported", "", "is + past participle", sk=PP)],
             W2("Read to write: write two sentences about how teenagers are shown in the media. Use the passive.", [("uses the passive", "\\b(is|are|isn't|aren't) (often |usually |rarely |sometimes |always |never )?\\w+(ed|en|n|t)\\b"), ("mentions the media", "\\b(media|news|tv|television|film|internet|newspapers?)\\b")],
                "Teenagers are often shown as lazy on TV. Their good ideas are rarely reported in the news.")),
    "1.5": R("Two newspaper reports", "Read two reports of the same event and compare how they show the writers' attitudes.", "Lesson 1.5 (LB pp. 20–21)", "Can two reports tell different stories?",
             [["chaos", "a state of complete confusion"], ["held up", "delayed"], ["polluted", "dirty and harmful"], ["well organised", "planned carefully"]],
             "As you read, underline words that sound positive and words that sound negative.",
             MC("What do both reports describe?", "the same student march in Can Tho", ["two different marches", "a football match"], o="O5", skill=RA, reason="The whole text."),
             [ev(MC("What does Report A say happened to traffic?", "it was held up for over an hour", ["it was faster", "it stopped for a day"], o="O5", skill=RA, reason="Paragraph 1."), 1),
              EVQ("Where does Report B begin?", 3, 5, "Paragraph 3.", o="O5"),
              ev(MC("What did the police say, according to Report B?", "the march was calm and well organised", ["the march was dangerous", "nothing"], o="O5", skill=RA, reason="Paragraph 4."), 4),
              ev(MC("What does Ngan say is their future?", "the river", ["their exams", "the city centre"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “Hundreds of ___ students took the afternoon off school”. Type one word.", "noisy", "", "negative word", sk=RA),
              F("Paragraph 3: “hundreds of students walked ___ through Can Tho”. Type one word.", "peacefully", "", "positive word", sk=RA)],
             W2("Read to write: write two sentences comparing the headlines of the two reports.", [("mentions both headlines or reports", "\\b(report a|report b|first|second|both|headline)\\b"), ("comments on attitude", "\\b(negative|positive|chaos|bias|attitude|impression|sounds)\\b")],
                "The first headline sounds negative because it uses the word 'chaos'. The second headline is positive and shows the students care about their river.")),
    "1.6": R("Conversation", "Read a conversation before a presentation and notice the present continuous passive.", "Lesson 1.6 (LB pp. 22–23)", "What can go wrong before a presentation?",
             [["technician", "a person who fixes machines"], ["instead", "in place of something else"], ["placard", "a large card with a message on it"], ["that always works", "that is always successful"]],
             "As you read, find three things that are being done right now.",
             MC("What are the students getting ready for?", "a presentation on teenage life", ["a music exam", "a football match"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("Who is checking the slides?", "Mr Tuan", ["Lan", "the technician"], o="O6", skill=PC, reason="Line 1."), 1),
              EVQ("In which line do we learn about the projector?", 3, 5, "Line 3.", o="O6"),
              ev(MC("Where will the presentation be?", "Room 12", ["the hall", "the art room"], o="O6", skill=RD, reason="Line 2."), 2),
              ev(MC("What advice does Minh give at the end?", "speak slowly and look at the audience", ["read from the slides", "speak fast"], o="O6", skill=RD, reason="Line 5."), 5)],
             [F("Line 2: “it's ___ used for a music exam”. Type one word.", "being", "", "is being + past participle", sk=PC),
              F("Line 3: “it's being ___ at the moment”. Type one word.", "repaired", "", "past participle", sk=PC)],
             W2("Read to write: write two sentences about things that are being prepared for a school event.", [("uses the present continuous passive", "\\b(is|are|'s|'re) being \\w+(ed|en|n|t)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "The stage is being decorated with flowers. Chairs are being carried into the hall.")),
    "1.7": R("Photo account (model)", "Read a model account of a photo and notice language for speculating.", "Lesson 1.7 (LB pp. 24–25)", "What story does a photo tell?",
             [["harbour", "a place where boats stay"], ["empty", "with nobody or nothing in it"], ["as if", "in a way that suggests"], ["nearly over", "almost finished"]],
             "As you read, find each word that shows the writer is not sure.",
             MC("What is the account about?", "a photo of two girls by the sea", ["a holiday diary", "a football match"], o="O7", skill=RD, reason="The whole text."),
             [ev(MC("What time of day is it, probably?", "early evening", ["early morning", "midday"], o="O7", skill=PH, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the background?", 3, 4, "Paragraph 3.", o="O7"),
              ev(MC("Why does the writer think the girl laughing must have read something funny?", "she is holding a phone and laughing", ["she is crying", "she is asleep"], o="O7", skill=PH, reason="Paragraph 2."), 2),
              ev(MC("How do the girls look, according to the writer?", "happy but also a little sad", ["angry", "bored"], o="O7", skill=PH, reason="Paragraph 4.")
                 , 4)],
             [F("Paragraph 1: “It looks as ___ it's early evening”. Type one word.", "if", "", "as if", sk=PH),
              F("Paragraph 3: “They are ___ coming back to the harbour”. Type one word.", "probably", "", "probably", sk=PH)],
             W2("Read to write: write two sentences speculating about what is happening in a photo you like.", [("speculates", "\\b(probably|might|must|could|looks as if|perhaps|maybe)\\b"), ("present continuous", "\\b(is|are|'s|'re) \\w+ing\\b")],
                "The man in the photo is probably a fisherman. He might be waiting for the tide to come in.")),
    "1.9": R("Autobiography extract", "Read part of a young person's autobiography and notice how people are brought to life.", "Lesson 1.9 (LB pp. 28–31)", "Who taught you something important?",
             [["furious", "very angry"], ["arms folded", "arms crossed in front of your body"], ["filling", "the food inside something"], ["silence", "no sound at all"]],
             "As you read, find the grandmother's habits and her exact words.",
             MC("What is the extract about?", "a summer spent learning to cook with a grandmother", ["a school trip", "a cooking TV show"], o="O9", skill=AB, reason="The whole text."),
             [ev(MC("How did the writer feel when the parents left?", "furious", ["happy", "relaxed"], o="O9", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the first spring rolls?", 3, 5, "Paragraph 3.", o="O9"),
              ev(MC("What did the grandmother do every evening?", "checked the writer's maths", ["sold vegetables", "watched TV"], o="O9", skill=AB, reason="Paragraph 4."), 4),
              ev(MC("What did she say when the writer won?", "Hands slower. I told you.", ["Well done, you're the best.", "Nothing."], o="O9", skill=AB, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Every afternoon she ___ call me into her kitchen”. Type one word.", "would", "", "would for past habits", sk=AB),
              F("Paragraph 4: “She ___ to get up at five”. Type one word.", "used", "", "used to", sk=AB)],
             W2("Read to write: write two sentences about a habit of someone in your family when you were younger. Use used to or would.", [("uses used to or would", "\\b(used to|would)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "My father used to read to me every night. He would always do the voices of the animals.")),
}

STOPS = {
    "1.1": [K("O1", "In the opening text, why does Linh ask the person next to her?", "so she doesn't interrupt the teacher", "to chat", "to copy", "instead of interrupting the teacher."),
            K("O1", "Which word means “take someone's attention away”?", "distract", "concentrate", "encourage", "distract."),
            K("O1", "After a preposition, we use …", "the -ing form", "to + verb", "the past simple", "for chatting."),
            K("O1", "___ ideas helps me to learn.", "Sharing", "Share", "To sharing", "-ing as subject."),
            K("O1", "I don't mind ___ in pairs.", "working", "work", "to work", "mind + -ing."),
            K("O1", "I got into trouble for ___.", "chatting", "chat", "to chat", "for + -ing."),
            K("O1", "Which sentence is correct?", "She avoids interrupting the teacher.", "She avoids to interrupt the teacher.", "She avoids interrupt the teacher.", "avoid + -ing.")],
    "1.2": [K("O2", "In the article, between which ages is the brain rebuilding itself?", "about twelve and twenty-five", "five and ten", "thirty and forty", "twelve and twenty-five."),
            K("O2", "Which word means “facts that show something is true”?", "evidence", "ambition", "focus", "evidence."),
            K("O2", "To guess a new word, first look at …", "the words around it", "the page number", "the picture only", "context."),
            K("O2", "'Remarkable' describes skills, so it is …", "an adjective", "a verb", "an adverb", "adjective."),
            K("O2", "'Reckless' is followed by 'taking silly risks'. It is …", "negative", "positive", "neutral", "negative."),
            K("O2", "Which part of the brain develops last?", "planning and judgement", "music", "memory", "planning and judgement."),
            K("O2", "Today's teenagers are, on the whole, …", "more sensible than their parents were", "less sensible", "lazier", "more sensible.")],
    "1.3": [K("O3", "In the opening blog, what is Aunt Thu's job?", "a nurse", "a teacher", "a singer", "a nurse."),
            K("O3", "Which words mean “admire and respect”?", "look up to", "look after", "look for", "look up to."),
            K("O3", "We use the present continuous for …", "things happening now and arrangements", "habits", "facts", "now and arrangements."),
            K("O3", "Every week, my coach ___ me to believe in myself.", "encourages", ("is encouraging", "“Every week” shows a habit. For a habit we use the present simple."), ("encourage", "My coach is one person: he or she. Which ending does the verb need?"), "“Every week” shows a habit, so we use the present simple. My coach = he or she, so the verb takes -s: encourages."),
            K("O3", "I ___ a book about her at the moment.", "'m reading", "read", "reads", "now."),
            K("O3", "She ___ to a tennis camp next month.", "'s going", "goes", "go", "arrangement."),
            K("O3", "Which sentence is correct?", "He's always helping other people.", "He always is helping other people.", "He's always help other people.", "always + continuous.")],
    "1.4": [K("O4", "In the article, how many adults were asked?", "eighty", "eight", "eighteen", "eighty."),
            K("O4", "Which word means “not willing to obey rules”?", "rebellious", "considerate", "polite", "rebellious."),
            K("O4", "The present simple passive is …", "am / is / are + past participle", "have + past participle", "was + -ing", "is + past participle."),
            K("O4", "We ___ told that we are lazy.", "are", "is", "be", "are."),
            K("O4", "Teenagers are often ___ as rude.", "described", "describe", "describing", "described."),
            K("O4", "___ this word used about adults?", "Is", "Does", "Are", "Is."),
            K("O4", "Which sentence is correct?", "Good behaviour is rarely reported.", "Good behaviour rarely reports.", "Good behaviour is rarely report.", "is + past participle.")],
    "1.5": [K("O5", "In the reports, what was the march about?", "cleaning up the river", "longer holidays", "school food", "the river."),
            K("O5", "Which word means “the title of a newspaper article”?", "headline", "petition", "placard", "headline."),
            K("O5", "Writers show their attitude through …", "the words they choose", "the font", "the page number", "word choice."),
            K("O5", "'Students cause chaos' gives a ___ impression.", "negative", "positive", "neutral", "negative."),
            K("O5", "'Walked peacefully' sounds …", "positive", "negative", "angry", "positive."),
            K("O5", "A report that only shows one side may have …", "bias", "a petition", "a headline", "bias."),
            K("O5", "Which report quotes a student?", "Report B", "Report A", "neither", "Report B.")],
    "1.6": [K("O6", "In the opening text, why can't they use the hall?", "it's being used for a music exam", "it's being painted", "it's closed", "a music exam."),
            K("O6", "Which word means “practice before a performance”?", "rehearse", "involve", "interrupt", "rehearse."),
            K("O6", "The present continuous passive is …", "am / is / are + being + past participle", "is + past participle", "has been + -ing", "is being + past participle."),
            K("O6", "The slides are ___ checked now.", "being", "been", "be", "being."),
            K("O6", "The projector is being ___.", "repaired", "repairing", "repair", "repaired."),
            K("O6", "___ the posters being printed?", "Are", "Is", "Do", "Are."),
            K("O6", "Which sentence is correct?", "The hall is being used for an exam.", "The hall is using for an exam.", "The hall being used for an exam.", "is being used.")],
    "1.7": [K("O7", "In the model account, where are the girls?", "on a wall by the sea", "on a bus", "in a classroom", "by the sea."),
            K("O7", "Which word means “the part of a picture behind the main things”?", "background", "foreground", "expression", "background."),
            K("O7", "To show you are not sure, use …", "might, probably, could", "always, never", "yesterday, last week", "might / probably."),
            K("O7", "It looks as ___ it's early evening.", "if", "like", "that", "as if."),
            K("O7", "She ___ be happy – she's smiling.", "must", "might not", "can't", "must."),
            K("O7", "We describe what is happening with …", "the present continuous", "the past simple", "the future", "is holding."),
            K("O7", "A good photo account ends with …", "an idea about what happens next", "a list of colours", "the date", "what happens next.")],
    "1.9": [K("O9", "In the extract, who did the writer live with?", "a grandmother", "an uncle", "a teacher", "a grandmother."),
            K("O9", "Which word means “not willing to change your mind”?", "stubborn", "patient", "proud", "stubborn."),
            K("O9", "An autobiography is written in the ___ person.", "first", "third", "second", "first person."),
            K("O9", "She ___ to get up at five.", "used", "use", "was used", "used to."),
            K("O9", "Every afternoon she ___ call me into the kitchen.", "would", "will", "was", "would."),
            K("O9", "What happened to the first spring rolls?", "they burst open", "they were perfect", "they were burnt", "they burst open."),
            K("O9", "What did the writer win?", "first prize at a food festival", "a chess game", "a race", "first prize.")],
}

# ------------------------------------------------------------------ Unit Test
T02t = L("Track 02 · Talking in class", "Six students give their views on talking in class.", "cup:ge9/track02", [{"e": "🗣️", "t": "Talking"}, {"e": "🤫", "t": "Quiet"}])
T07t = L("Track 07 · The chess coach", "A young chess player remembers what his coach taught him.", "cup:ge9/track07", [{"e": "♟️", "t": "Chess"}, {"e": "🚦", "t": "Crossing the street"}])
T04t = L("Track 04 · Word clouds", "Two boys discuss words used to describe teenagers.", "cup:ge9/track04", [{"e": "☁️", "t": "Word clouds"}, {"e": "😤", "t": "Rebellious"}])
T03t = L("Track 03 · Role models", "Three friends talk about their role models.", "cup:ge9/track03", [{"e": "🎾", "t": "Tennis"}, {"e": "📚", "t": "Books"}])
LA1 = [MC("What do Joseph's teachers let students do at the end of the lesson?", "talk about what they've learned", ["go home early", "play games"], reason="our teachers let us talk about what we've learned"),
       MC("According to Han, what happens if you talk too much?", "you won't hear what the teacher is saying", ["you'll get better at Spanish", "you'll finish faster"], reason="you won't hear what the teacher is saying"),
       MC("When does Milo say you need to be quiet?", "when you're doing a difficult maths problem", ["in Spanish lessons", "at lunchtime"], reason="when you're doing a difficult maths problem. You need to be quiet"),
       C("Complete the summary. (2 marks)", "Anna says talking {0} you from getting on with your work, and teachers get tired of {1} people to be quiet.", ["distracts", "telling"], "", "distracts / telling", sk=LI)]
LA2 = [MC("How long has the group been working with Coach Shawn?", "three months", ["three weeks", "a year"], reason="We've been working here for three months now"),
       MC("What does the coach say is not enough?", "knowing the moves", ["practicing every day", "winning games"], reason="knowing the moves is not enough"),
       MC("Why had Tani's mum talked to him about crossing the street?", "the roads in New York are very busy", ["he was often late", "he had an accident"], reason="the roads in New York are a lot busier"),
       C("Complete the summary. (2 marks)", "The coach says you must think the {0} through. Tani decided he really wanted to be a chess {1}.", ["consequences", "player"], "", "consequences / player", sk=LI)]
LB1 = [MC("What does 'cheeky' mean, according to Boy 1?", "answering back, not showing respect", ["being very funny", "being shy"], reason="Cheeky – answering back, not showing respect."),
       MC("What does Boy 2 say about adults?", "they do those bad-mannered things too", ["they are always polite", "they never interrupt"], reason="Well, adults do all of those things!"),
       MC("What does 'civil' mean?", "polite in a formal way", ["angry", "careless"], reason="sort of polite in a formal way"),
       C("Complete the summary. (2 marks)", "In the study, students wrote reports about their own {0} over three {1}.", ["behaviour", "days"], "", "behaviour / days", sk=LI)]
LB2 = [MC("What does the magazine article say about teenagers?", "they are obsessed by celebrities", ["they read too much", "they don't like sport"], reason="teenagers like us are obsessed by celebrities"),
       MC("Who is Leila's role model?", "Marley Dias", ["Mr Peters", "her uncle"], reason="Marley Dias is my role model."),
       MC("What did Marley Dias want to collect?", "a thousand books about girls who had adventures", ["money for a school", "photos of celebrities"], reason="collect a thousand books about girls who had adventures"),
       C("Complete the summary. (2 marks)", "Mai says celebrities can be good role models if they've done some {0} in the {1}.", ["good", "world"], "", "good / world", sk=LI)]
TXA = """The Silent Library Rule
Last term, our school library introduced a new rule: complete silence from 7 a.m. until 5 p.m. Talking was not allowed, not even quietly.
At first, many students complained. 'Working on group projects became impossible,' says Tam, 14. 'We were told to go outside, but it was raining for weeks.'
Others loved it. 'I'm someone who needs total quiet to concentrate,' explains Hanh. 'Reading in a silent room helps me remember much more.'
After a month, the librarian suggested a compromise. Now the ground floor is used for group work and the first floor is kept silent. 'Listening to students was the best decision I made all year,' she says."""
TXB = """Not Just a Phone Generation
Teenagers are often described as glued to their screens. But a new survey of 500 students in Da Nang tells a different story.
The students were asked how they spent their free time. Only a third said that phones were their main hobby. More than half are involved in sport, music or volunteering.
Khoa, 15, is typical. He plays the guitar in a band and is learning to code. 'Of course I use my phone,' he says. 'But I'm always making something with it, not just scrolling.'
The survey is being repeated in three other cities this year. The organisers hope adults will start seeing teenagers as they really are."""
RDA = [MC("When was talking not allowed in the library?", "from 7 a.m. until 5 p.m.", ["only at lunchtime", "only on Fridays"], reason="complete silence from 7 a.m. until 5 p.m."),
      MC("Why did Tam find the rule difficult?", "group projects became impossible", ["he likes noise", "the library was closed"], reason="Working on group projects became impossible"),
      MC("Why did Hanh like the rule?", "she needs total quiet to concentrate", ["she likes rules", "she never reads"], reason="needs total quiet to concentrate"),
      MC("Who suggested a compromise?", "the librarian", ["Tam", "the head teacher"], reason="the librarian suggested a compromise"),
      MC("How is the ground floor used now?", "for group work", ["for silent reading", "for exams"], reason="the ground floor is used for group work"),
      F("In paragraph 4, which word means 'an agreement where both sides accept less than they wanted'? Type it.", "compromise", "", "compromise", sk=RD),
      C("Evidence (2 marks): did all students like the new rule? Type yes or no, then copy the words that show it.", EV, ["no", "/many students complained/i || many students complained"], "", "no – “many students complained”.", sk=RD),
      C("Evidence (2 marks): is the first floor quiet now? Type yes or no, then copy the words that show it.", EV, ["yes", "/the first floor is kept silent/i || the first floor is kept silent"], "", "yes – “the first floor is kept silent”.", sk=RD)]
RB = [MC("How many students took part in the survey?", "500", ["50", "5,000"], reason="a new survey of 500 students"),
      MC("How many said phones were their main hobby?", "only a third", ["more than half", "all of them"], reason="Only a third said that phones were their main hobby."),
      MC("What does Khoa do in his free time?", "plays the guitar and learns to code", ["only uses his phone", "plays football"], reason="He plays the guitar in a band and is learning to code."),
      MC("How does Khoa use his phone?", "to make things, not just scroll", ["only for games", "he doesn't have one"], reason="I'm always making something with it, not just scrolling."),
      MC("What is happening to the survey this year?", "it is being repeated in three other cities", ["it is being stopped", "it is being sold"], reason="The survey is being repeated in three other cities"),
      F("In paragraph 1, which words mean 'always looking at'? Type them.", "glued to", "", "glued to", sk=RD),
      C("Evidence (2 marks): do most students spend their free time only on phones? Type yes or no, then copy the words that show it.", EV, ["no", "/more than half are involved in sport, music or volunteering/i || More than half are involved in sport, music or volunteering"], "", "no – “More than half are involved in sport, music or volunteering”.", sk=RD),
      C("Evidence (2 marks): does Khoa use a phone? Type yes or no, then copy the words that show it.", EV, ["yes", "/of course i use my phone/i || Of course I use my phone"], "", "yes – “Of course I use my phone”.", sk=RD)]
GA = [F("Use of English: ___ ideas helps me to learn. (share)", "Sharing", "", "Sharing", sk=IN), F("Use of English: I got into trouble for ___. (chat)", "chatting", "", "chatting", sk=IN),
      F("Use of English: 'Remarkable' describes skills, so it is an ___.", "adjective", "", "adjective", sk=CX), F("Use of English: I ___ a book about her at the moment. (read)", "'m reading|am reading", "", "'m reading", sk=PS),
      F("Use of English: We ___ told that teenagers are lazy.", "are", "", "are", sk=PP), F("Use of English: 'Walked peacefully' gives a ___ impression.", "positive", "", "positive", sk=RA),
      F("Use of English: The hall is ___ used for an exam.", "being", "", "being", sk=PC), F("Use of English: It looks as ___ it's going to rain.", "if", "", "if", sk=PH),
      F("Use of English: She ___ to get up at five. (habit)", "used", "", "used", sk=AB),
      MC("Use of English: Choose the correct sentence.", "He's always helping other people.", ["He always is helping other people.", "He's always help other people."], reason="always + continuous")]
GB = [F("Use of English: You can learn by ___ answers. (compare)", "comparing", "", "comparing", sk=IN), F("Use of English: My coach ___ me. (encourage, habit)", "encourages", "", "encourages", sk=PS),
      F("Use of English: Teenagers are often ___ as rude. (describe)", "described", "", "described", sk=PP), F("Use of English: The slides are being ___. (check)", "checked", "", "checked", sk=PC),
      F("Use of English: They ___ be waiting for a bus. (possible)", "might|could|may", "", "might", sk=PH), F("Use of English: 'Try again,' she ___ say. (past habit)", "would", "", "would", sk=AB),
      F("Use of English: The title of a news article is the ___.", "headline", "", "headline", sk=RA), F("Use of English: Scientists have found ___ that teenagers are sensible.", "evidence", "", "evidence", sk=CX),
      F("Use of English: She ___ to a tennis camp next month. (go)", "'s going|is going", "", "'s going", sk=PS),
      MC("Use of English: Choose the correct sentence.", "She avoids interrupting the teacher.", ["She avoids to interrupt the teacher.", "She avoids interrupt the teacher."], reason="avoid + -ing")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about talking in class. Use an -ing form as the subject.",
            [("starts with an -ing form", "^\\s*[A-Z][a-z]+ing\\b"), ("gives a view", "\\b(helps|is|makes|can|stops|distracts)\\b")],
            "Talking quietly about the lesson helps me to understand it.", words=6, sent=(1, 1), o="O1", hint="Sharing … helps me … / Chatting … distracts …")
    q28 = W("Q28 (2 marks). Write TWO sentences about teenagers: one with the present simple passive and one with the present continuous.",
            [("present simple passive", "\\b(am|is|are|isn't|aren't) (often |usually |always |rarely |sometimes |never )?\\w+(ed|en|n|t)\\b"), ("present continuous", "\\b(am|is|are|'m|'s|'re) \\w+ing\\b")],
            "Teenagers are often described as lazy. But my friends are doing lots of volunteer work this year.", words=14, sent=(2, 2), o="O4", hint="… are often described as … · … are …ing …")
    q29 = W("Q29 (6 marks). Write an account of a photo (80–100 words) showing a group of teenagers. Describe what is happening, speculate about who they are and what is happening, and say what might happen next.",
            [("Content: describes the scene", "\\b(is|are|'s|'re) \\w+ing\\b"), ("Content: says what might happen next", "\\b(next|going to|will|later|soon)\\b"),
             ("Organisation: uses position words", "\\b(on the left|on the right|in the background|in the foreground|in the middle|behind|in front)\\b"), ("Organisation: more than one paragraph", "\\n"),
             ("Language: speculation", "\\b(probably|might|must|could|looks as if|perhaps|maybe)\\b"), ("Language: varied vocabulary", "\\b(expression|smiling|laughing|nervous|excited|proud|worried|happy)\\b")],
            "In the photo, four teenagers are standing in front of a large poster in a school hall. It looks as if they are about to give a presentation.\nThe girl in the middle is holding some notes and smiling. She must be the leader of the group. The boy on the left looks nervous; he might be worried about forgetting his words.\nIn the background, a teacher is setting up a projector. I think the presentation will go well, and the boy will probably feel proud of himself afterwards.",
            words=70, sent=(5, 12), o="O7", hint="In the photo, … are … · It looks as if … · She must be … · He might …")
    return [q27, q28, q29]


TESTS = {1: (paper((T02t, LA1), (T07t, LA2), TXA, RDA, GA, writing_set()), paper((T04t, LB1), (T03t, LB2), TXB, RB, GB, writing_set()))}
