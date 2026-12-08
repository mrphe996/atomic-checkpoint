# -*- coding: utf-8 -*-
"""Camday ESL Stage 8 · Unit 1 Languages of the world: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE8 recordings (Tracks 02–09); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

SQ, CT, GE, PC, AN = "Subject and object questions", "although, while and whereas", "-ing forms as subjects and objects", "Present continuous for now and for feelings", "Abstract nouns"
ID, LT, PO = "Idioms", "Writing an informal letter", "Haiku and short poems"

# ================================================================== 1.1 subject / object questions (Track 02 + repeat parts)
T02 = L("Track 02 · My languages", "Four young people from Australia, Malaysia, Canada and India talk about the languages they speak.", "cup:ge8/track02",
        [{"e": "🇦🇺", "t": "Kelly"}, {"e": "🇲🇾", "t": "Azlan"}, {"e": "🇨🇦", "t": "Sophie"}, {"e": "🇮🇳", "t": "Dev"}])
L11 = lis([MC("Listen to Track 02. Which language do Kelly's grandparents speak?", "Cantonese", ["Mandarin", "English"], o="O1", skill=LI, reason="They came to Australia from China 50 years ago. They speak Cantonese."),
           MC("Listen again. Which language does Kelly learn at school?", "Mandarin", ["Cantonese", "Japanese"], o="O1", skill=LI, reason="At school we learn Mandarin."),
           MC("Listen again. What is Azlan's first language?", "Bahasa Malaysia", ["English", "Mandarin"], o="O1", skill=LI, reason="My first language is Bahasa Malaysia"),
           MC("Listen again. Where is Sophie's dad from?", "Morocco", ["Canada", "France"], o="O1", skill=LI, reason="My dad is from Morocco."),
           MC("Listen again. Why does Dev watch films with English subtitles?", "to improve his vocabulary", ["because he can't hear well", "for his homework"], o="O1", skill=LI, reason="it helps me improve my vocabulary")], T02)
LR11 = REP("Track 02 again: listen to each part, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge8/track02-1", "My dad was born here and he's bilingual.", "What is Kelly's dad? Type one word.", "bilingual", "b…", "he's bilingual", ("👨", "Kelly's dad")),
            seg("cup:ge8/track02-2", "My first language is Bahasa Malaysia, and I speak English as a second language.", "Complete: English is Azlan's ___ language. Type one word.", "second", "s…", "English as a second language", ("🇲🇾", "Azlan")),
            seg("cup:ge8/track02-3", "I'd like to become fluent in Mandarin, but it's a hard language to learn.", "Which word means 'able to speak easily and well'? Type it.", "fluent", "f…", "become fluent in Mandarin", ("🀄", "Mandarin")),
            seg("cup:ge8/track02-4", "I've grown up speaking both languages, so I'm completely bilingual.", "Type the -ing form you hear after 'grown up'.", "speaking", "s…", "grown up speaking", ("🇨🇦", "Sophie")),
            seg("cup:ge8/track02-5", "I like watching films with English subtitles because it helps me improve my vocabulary.", "What does Dev watch films with? English ___. Type one word.", "subtitles", "s…", "English subtitles", ("🎬", "Films"))], o="O1")
P11 = [F("Example: Who lives in Melbourne? (subject – no does)\nNow you: ___ speaks Japanese in your family? (subject)", "Who", "", "Who + verb", sk=SQ),
       F("Who ___ in Da Nang? (live; subject)", "lives", "", "subject question: lives", (("does live", "When who is the subject, don't use does."),), sk=SQ),
       F("Which languages ___ Lan speak? (object)", "does", "", "object question: does", sk=SQ),
       F("Whose mother ___ French? (speak; subject)", "speaks", "", "subject question: speaks", sk=SQ),
       F("Who ___ you talk to in English? (object)", "do", "", "object question: do", sk=SQ),
       F("What ___ to you in Japan? (happen; subject, past)", "happened", "", "subject question: happened", sk=SQ),
       F("Type the word: able to speak two languages very well.", "bilingual", "b…", "bilingual", sk="Vocabulary"),
       # Practice
       F("Who ___ the guitar in your class? (play; subject)", "plays", "", "plays", sk=SQ),
       F("What ___ your brother learn at school? (object)", "does", "", "does", sk=SQ),
       F("Who ___ you visit last summer? (object, past)", "did", "", "did", sk=SQ),
       F("Find the mistake. Type the whole question correctly: “Who does speak Chinese in your class?”", "Who speaks Chinese in your class?|Who speaks Chinese in your class", "", "subject question: no does", sk=SQ, d="H"),
       F("Find the mistake. Type the whole question correctly: “What you learn at school?”", "What do you learn at school?|What do you learn at school", "", "object question: do", sk=SQ, d="H"),
       F("Find the mistake. Type the whole question correctly: “Whose father speak Arabic?”", "Whose father speaks Arabic?|Whose father speaks Arabic", "", "speaks", sk=SQ, d="H"),
       F("Type the words: the language you learn first as a child. (two words)", "first language|mother tongue", "f… l…", "first language", sk="Vocabulary"),
       F("Type the word: words at the bottom of the screen that translate a film.", "subtitles", "s…", "subtitles", sk="Vocabulary"),
       C("Complete the questions.", "Answer: Lan speaks three languages. → Who {0} three languages? Answer: Lan speaks Vietnamese, English and Chinese. → Which languages {1} Lan speak? Answer: Minh's mother is French. → Whose mother {2} French? Answer: Khoa watches films. → What {3} Khoa watch?",
         ["speaks", "does", "is", "does"], "subject / object questions", "speaks / does / is / does", sk=SQ, d="H"),
       F("Practice: Who ___ to school by bus? (go; subject)", "goes", "", "goes", sk=SQ),
       # Advanced
       F("Write a subject question with Who about languages in your class.", "/^who (speaks|knows|learns|studies|understands|teaches|is|can|has|wants)\\b[^?]*\\?$/i", "Who speaks …?", "Who speaks the most languages in our class?", sk=SQ, d="H",
         ans="Who speaks the most languages in our class?"),
       F("Write an object question with Which … do you …?", "/^which [a-z ]+ do you [a-z ]+\\?$/i", "Which … do you …?", "Which languages do you want to learn?", sk=SQ, d="H", ans="Which languages do you want to learn?"),
       W("Write four questions for a class survey about languages: two subject questions (Who …? / Whose …?) and two object questions (Which … do …? / What … does …?).",
         [("uses a subject question", "\\b(who|whose \\w+) (speaks|knows|learns|is|has|lives|wants|can|plays|understands)\\b"), ("uses an object question", "\\b(what|which|who)\\b[^?]*\\b(do|does|did)\\b[^?]*\\?")],
         "Who speaks the most languages? Whose parents are from another country? Which language do you want to learn? What does your family speak at home?",
         words=22, sent=(4, 6), sk="Writing", d="VH"),
       F("Review: Who ___ Japanese? (speak; subject)", "speaks", "", "speaks", sk=SQ),
       MC("Review: which question is correct?", "Who lives in Ha Noi?", ["Who does live in Ha Noi?", "Who do lives in Ha Noi?"], o="O1", skill=SQ, reason="subject question: no does."),
       ]
BANK_11 = {"r": L11[:2] + P11[0:5], "p": L11[2:] + [LR11] + P11[5:15], "a": P11[15:18], "m": P11[18:]}

# ================================================================== 1.2 although / while / whereas
P12 = [F("Example: Although he is only twelve, he speaks four languages.\nNow you: ___ it was difficult, she kept learning. (surprising contrast)", "Although", "", "Although", sk=CT),
       F("I learn Chinese, ___ my brother learns Korean. (compare two facts; starts with w-h-e)", "whereas", "", "whereas", sk=CT),
       F("___ some languages are growing, others are endangered. (starts with W)", "While|Whereas", "", "While", sk=CT),
       F("Although few people speak it, the school ___ teaches it. (still)", "still", "", "although … still", sk=CT),
       F("Vietnamese has six tones, ___ English has none. (compare; starts with w-h-e)", "whereas", "", "whereas", sk=CT),
       F("___ she is fluent, she sometimes makes mistakes. (surprising contrast)", "Although", "", "Although", sk=CT),
       F("The north uses one dialect, ___ the south uses another. (compare; starts with w-h-i)", "while", "", "while", sk=CT),
       # Practice
       F("___ it was raining, we went to the festival. (surprising contrast)", "Although", "", "Although", sk=CT),
       F("My dad likes rice, ___ my mum prefers noodles. (compare)", "whereas|while", "", "whereas / while", sk=CT),
       F("Although the test was hard, I ___ it. (pass, past)", "passed", "", "passed", sk=CT),
       F("Find the mistake. Type the whole sentence correctly: “Although it was late, but we kept talking.”", "Although it was late, we kept talking", "", "although … (no but)", sk=CT, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Although she speaks French. She can't speak Spanish.”", "Although she speaks French, she can't speak Spanish", "", "one sentence with a comma", sk=CT, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I like maths, although my sister likes art.” (compare two facts)", "I like maths, whereas my sister likes art|I like maths, while my sister likes art", "", "whereas / while compare two facts", sk=CT, d="H"),
       F("Type the word: in danger of disappearing.", "endangered", "e…", "endangered", sk="Vocabulary"),
       F("Type the words: your first language. (two words)", "mother tongue|first language", "m… t…", "mother tongue", sk="Vocabulary"),
       C("Complete the text.", "{0} Vietnamese is the official language, many people speak another language at home. Some languages have millions of speakers, {1} others have only a few hundred. {2} many young people move to cities, they still want to {3} their heritage.",
         ["Although", "whereas|while", "Although|While", "preserve|keep"], "although / whereas", "Although / whereas / Although / preserve", sk=CT, d="H"),
       F("Practice: ___ he practices every day, he still finds the tones difficult.", "Although|While", "", "Although", sk=CT),
       F("Practice: I prefer reading, ___ my brother prefers games. (compare)", "whereas|while", "", "whereas", sk=CT),
       # Advanced
       F("Join with although: 'Tay is not an official language. Over a million people speak it.' Start: Although …", "/^although tay is not an official language,? (over )?(more than )?a million people speak it\\.?$/i", "Although …,", "Although Tay is not an official language, over a million people speak it.", sk=CT, d="H",
         ans="Although Tay is not an official language, over a million people speak it"),
       F("Write one sentence comparing you and a friend with whereas.", "/\\w+[^.]*,? whereas \\w+/i", "I …, whereas my friend …", "I love speaking English, whereas my friend prefers writing it.", sk=CT, d="H",
         ans="I love speaking English, whereas my friend prefers writing it"),
       W("Write 3–4 sentences about the languages in your family. Use although, while and whereas.",
         [("uses although", "\\balthough\\b"), ("uses while or whereas", "\\b(while|whereas)\\b")],
         "Although my parents speak Vietnamese at home, my grandmother speaks Khmer. My brother is learning Korean, whereas I am learning Japanese. While I find speaking easy, writing is harder for me.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: ___ it was cold, we swam in the sea. (surprising contrast)", "Although", "", "Although", sk=CT),
       F("Review: Cats sleep a lot, ___ dogs need lots of walks. (compare)", "whereas|while", "", "whereas", sk=CT),
       MC("Review: which sentence is correct?", "Although I was tired, I finished my homework.", ["Although I was tired, but I finished my homework.", "Although I was tired. I finished my homework."], o="O2", skill=CT, reason="although + clause, + clause."),
       ]
P12 += [F("Practice: ___ English is hard, I enjoy it. (surprising contrast)", "Although", "", "Although", sk=CT), F("Practice: Some words are short, ___ others are very long. (compare)", "whereas|while", "", "whereas", sk=CT)]
BANK_12 = {"r": P12[0:7], "p": P12[7:18] + P12[24:], "a": P12[18:21], "m": P12[21:24]}

# ================================================================== 1.3 -ing forms (Track 04)
T04 = L("Track 04 · Is it useful to know another language?", "An interviewer asks six people about the advantages of learning languages.", "cup:ge8/track04",
        [{"e": "🎙️", "t": "Interviews"}, {"e": "🧠", "t": "Brain power"}, {"e": "💼", "t": "Work"}])
L13 = lis([MC("Listen to Track 04. According to Daniel, what does speaking someone's language do?", "it makes them feel at ease", ["it makes them laugh", "it helps you get a job"], o="O3", skill=GE, reason="makes that person feel more at ease"),
           MC("Listen again. What does Elliot enjoy?", "watching French TV series", ["reading French books", "travelling to France"], o="O3", skill=GE, reason="I really enjoy watching French TV series."),
           MC("Listen again. What does Ayisha say about bilingual people?", "there is evidence that they live longer", ["they earn less", "they sleep more"], o="O3", skill=LI, reason="people who are bilingual live longer"),
           MC("Listen again. What is Ben's job?", "a history teacher", ["a doctor", "a business student"], o="O3", skill=LI, reason="I teach history"),
           F("Listen again. People who use languages in their jobs earn about ___ % more. Type a number.", "8|eight", "", "about 8% more", sk=LI)], T04)
P13 = [F("Example: Learning languages is fun.\nNow you: ___ to someone in their own language makes them happy. (speak)", "Speaking", "", "-ing as subject", sk=GE),
       F("Learning new words ___ easier with songs. (be)", "is", "", "-ing subject + is", (("are", "An -ing subject takes a singular verb."),), sk=GE),
       F("I really enjoy ___ films with subtitles. (watch)", "watching", "", "enjoy + -ing", sk=GE),
       F("___ a language takes time. (learn)", "Learning", "", "Learning", sk=GE),
       F("She practices ___ English every day. (speak)", "speaking", "", "practice + -ing", sk=GE),
       F("Do you mind ___ in front of the class? (talk)", "talking", "", "mind + -ing", sk=GE),
       F("Type the word: a good point about something.", "advantage|an advantage", "a…", "advantage", sk="Vocabulary"),
       # Practice
       F("___ music from other countries helps my listening. (listen to)", "Listening to", "", "Listening to", sk=GE),
       F("He finished ___ his essay at midnight. (write)", "writing", "", "finish + -ing", sk=GE),
       F("I spend a lot of time ___ new words. (learn)", "learning", "", "spend time + -ing", sk=GE),
       F("Find the mistake. Type the whole sentence correctly: “Learn languages is good for your brain.”", "Learning languages is good for your brain", "", "-ing as subject", sk=GE, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I enjoy to watch Korean dramas.”", "I enjoy watching Korean dramas", "", "enjoy + -ing", sk=GE, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Speaking two languages are useful.”", "Speaking two languages is useful", "", "-ing subject + is", sk=GE, d="H"),
       F("Type the words: relaxed and comfortable. (two words)", "at ease", "a… e…", "at ease", sk="Vocabulary"),
       F("Type the word: facts that show something is true.", "evidence", "e…", "evidence", sk="Vocabulary"),
       C("Complete the opinions.", "{0} (travel) to other countries is exciting. I love {1} (try) new food. {2} (know) a few words helps a lot. My sister avoids {3} (speak) in public.",
         ["Travelling|Traveling", "trying", "Knowing", "speaking"], "-ing forms", "Travelling / trying / Knowing / speaking", sk=GE, d="H"),
       F("Practice: ___ the same song many times helps me remember words. (sing)", "Singing", "", "Singing", sk=GE),
       # Advanced
       F("Write one sentence that starts with an -ing form about learning English.", "/^[A-Z][a-z]+ing\\b[\\s\\S]*\\b(is|helps|makes|takes|can|was)\\b/", "Reading …", "Reading English comics helps me learn new words.", sk=GE, d="H",
         ans="Reading English comics helps me learn new words"),
       F("Write one sentence with enjoy + -ing.", "/\\benjoys? \\w+ing\\b/i", "I enjoy …", "I enjoy listening to English podcasts.", sk=GE, d="H", ans="I enjoy listening to English podcasts"),
       W("Why is it useful to learn another language? Write 3–4 sentences. Use at least one -ing form as a subject and one after a verb like enjoy, love or practice.",
         [("uses an -ing form as subject", "(^|[.!?]\\s+)[A-Z][a-z]+ing\\b"), ("uses a verb + -ing", "\\b(enjoy|enjoys|love|loves|like|likes|practice|practices|practice|mind|avoid|finish|spend)\\b[^.!?]*\\b\\w+ing\\b")],
         "Speaking another language helps you make friends. I enjoy chatting with tourists in Hoi An. Learning English also gives you more choices for your future job. I practice speaking every day.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: ___ English songs is fun. (sing)", "Singing", "", "Singing", sk=GE),
       F("Review: She hates ___ late. (be)", "being", "", "hate + -ing", sk=GE),
       MC("Review: which sentence is correct?", "Learning new words is easier with songs.", ["Learning new words are easier with songs.", "Learn new words is easier with songs."], o="O3", skill=GE, reason="-ing subject + singular verb."),
       ]
BANK_13 = {"r": L13[:2] + P13[0:5], "p": L13[2:] + P13[5:16], "a": P13[16:19], "m": P13[19:]}

# ================================================================== 1.4 present continuous (Track 05)
T05 = L("Track 05 · Why do people like emojis?", "A radio presenter talks to a professor about emojis.", "cup:ge8/track05",
        [{"e": "😀", "t": "Emojis"}, {"e": "📻", "t": "Radio"}, {"e": "🎓", "t": "Professor"}])
L14 = lis([MC("Listen to Track 05. Why are emojis a universal language?", "they are pictures, not words", ["they are free", "they are new"], o="O4", skill=LI, reason="Everyone can understand them because they're pictures, not words."),
           MC("Listen again. Does the professor think we are writing less?", "no, we are writing more", ["yes, much less", "yes, a little less"], o="O4", skill=PC, reason="in fact we're writing more"),
           MC("Listen again. Do emojis replace whole sentences?", "no, they add to what we write", ["yes, always", "yes, in messages"], o="O4", skill=LI, reason="emojis don't replace whole sentences, they just add to what we write"),
           MC("Listen again. What does the professor use the winking emoji for?", "to say 'I'm joking'", ["to say 'thank you'", "to say 'I'm sad'"], o="O4", skill=PC, reason="the winking one to say 'I'm joking, I'm not being serious'"),
           MC("Listen again. Which emoji does the professor use to say 'thank you'?", "two hands together", ["a smiling face", "thumbs up"], o="O4", skill=LI, reason="the one with the two hands together to say 'thank you'")], T05)
P14 = [F("Example: I'm laughing a lot.\nNow you: Look! I ___ on the beach. (sit)", "'m sitting|am sitting", "", "happening now", sk=PC),
       F("She ___ very sad today. (feel)", "is feeling|'s feeling", "", "feeling now", sk=PC),
       F("I ___ emojis are useful. (think – opinion)", "think", "", "opinion: think", (("'m thinking", "Think = believe is not continuous."),), sk=PC),
       F("Wait – I ___ about your question. (think – consider)", "'m thinking|am thinking", "", "thinking = considering", sk=PC),
       F("Don't worry, I ___ serious! (be, negative)", "'m not being|am not being", "", "not being serious", sk=PC),
       F("They ___ a great time at the party. (have)", "are having|'re having", "", "having a great time", sk=PC),
       F("Type the word: understood by everyone everywhere.", "universal", "u…", "universal", sk="Vocabulary"),
       # Practice
       F("I ___ what this emoji means. (not understand)", "don't understand|do not understand", "", "understand: state verb", sk=PC),
       F("Why ___ you laughing?", "are", "", "are you laughing", sk=PC),
       F("He ___ his homework right now. (do)", "is doing|'s doing", "", "is doing", sk=PC),
       F("Find the mistake. Type the whole sentence correctly: “I'm knowing the answer.”", "I know the answer", "", "know: state verb", sk=PC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She feeling happy today.”", "She's feeling happy today|She is feeling happy today", "", "is + -ing", sk=PC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Are you enjoy the party?”", "Are you enjoying the party?|Are you enjoying the party", "", "are + -ing", sk=PC, d="H"),
       F("Type the word: close one eye quickly, often as a joke.", "wink", "w…", "wink", sk="Vocabulary"),
       F("Type the word: funny.", "amusing", "a…", "amusing", sk="Vocabulary"),
       C("Complete the message.", "Hi! I {0} (sit) on the bus. It {1} (rain) outside, but I {2} (feel) happy because I {3} (think – opinion) the concert will be great!",
         ["'m sitting|am sitting", "'s raining|is raining", "'m feeling|am feeling|feel", "think"], "present continuous / state verbs", "'m sitting / 's raining / 'm feeling / think", sk=PC, d="H"),
       F("Practice: What ___ you doing at the moment?", "are", "", "are", sk=PC),
       # Advanced
       F("Describe what you are doing now in one sentence.", "/\\b(i'm|i am) \\w+ing\\b/i", "I'm …ing …", "I'm sitting at my desk and practicing English.", sk=PC, d="H", ans="I'm sitting at my desk and practicing English"),
       F("Write one sentence about how you are feeling today.", "/\\b(i'm|i am) (feeling|not feeling)\\b/i", "I'm feeling …", "I'm feeling a bit tired but happy.", sk=PC, d="H", ans="I'm feeling a bit tired but happy"),
       W("Write a short message (3–4 sentences) to a friend about what you are doing right now, how you are feeling and your opinion of something. Add emojis if you like!",
         [("uses the present continuous", "\\b(am|is|are|'m|'s|'re)\\s+(not\\s+)?\\w+ing\\b"), ("uses think or know for an opinion", "\\b(think|know|believe|love|like)\\b")],
         "Hi Lan! I'm sitting in the park with my brother. We're eating ice cream and I'm feeling really relaxed. I think this is the best day of the holiday!",
         words=24, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I ___ about it. (think – consider)", "'m thinking|am thinking", "", "'m thinking", sk=PC),
       F("Review: She ___ the answer. (know)", "knows", "", "know: state verb", sk=PC),
       MC("Review: which sentence is correct?", "I think emojis are fun.", ["I'm thinking emojis are fun.", "I thinking emojis are fun."], o="O4", skill=PC, reason="opinion: think."),
       ]
BANK_14 = {"r": L14[:2] + P14[0:5], "p": L14[2:] + P14[5:16], "a": P14[16:19], "m": P14[19:]}

# ================================================================== 1.5 abstract nouns
P15 = [F("Example: kind → kindness\nNow you: friendly → ___", "friendliness", "", "-ness (y → i)", sk=AN),
       F("polite → ___", "politeness", "", "-ness", sk=AN), F("patient → ___", "patience", "", "-ence", sk=AN),
       F("honest → ___", "honesty", "", "-y", sk=AN), F("embarrassed → ___", "embarrassment", "", "-ment", sk=AN),
       F("A smile can express ___ in many cultures. (friendly)", "friendliness", "", "no the in general", sk=AN),
       F("In Japan, a bow shows ___. (respect – noun)", "respect", "", "respect", sk=AN),
       # Practice
       F("Try not to show ___ when people make mistakes. (impatient)", "impatience", "", "-ence", sk=AN),
       F("sad → ___", "sadness", "", "-ness", sk=AN), F("confident → ___", "confidence", "", "-ence", sk=AN),
       F("Find the mistake. Type the whole sentence correctly: “The honesty is important in every culture.”", "Honesty is important in every culture", "", "no the in general", sk=AN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Her kind surprised everyone.”", "Her kindness surprised everyone", "", "kind → kindness", sk=AN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Looking down shows respectful.”", "Looking down shows respect", "", "noun: respect", sk=AN, d="H"),
       F("Type the word: a movement of your hand or head that shows a meaning.", "gesture|a gesture", "g…", "gesture", sk="Vocabulary"),
       F("Type the words: looking directly into someone's eyes. (two words)", "eye contact", "e… c…", "eye contact", sk="Vocabulary"),
       C("Complete the text with abstract nouns.", "Eye contact can show {0} (honest) and {1} (confident). In some cultures, looking down shows {2} (polite). A smile can also hide {3} (embarrassed).",
         ["honesty", "confidence", "politeness", "embarrassment"], "abstract nouns", "honesty / confidence / politeness / embarrassment", sk=AN, d="H"),
       F("Practice: happy → ___", "happiness", "", "-iness", sk=AN),
       F("Practice: improve → ___ (verb → noun)", "improvement", "", "-ment", sk=AN),
       # Advanced
       F("Write one sentence about a gesture in your culture with an abstract noun.", "/\\b\\w+(ness|ence|ance|ment|ity|ty|tion)\\b/i", "In Viet Nam, … shows …", "In Viet Nam, giving something with two hands shows respect and politeness.", sk=AN, d="H",
         ans="In Viet Nam, giving something with two hands shows respect and politeness"),
       F("Write one sentence about the quality you value most in a friend.", "/\\b(kindness|honesty|patience|friendliness|loyalty|politeness|generosity|respect|humour|humor|confidence|happiness)\\b/i", "I value … most because …", "I value honesty most because I want to trust my friends.", sk=AN, d="H",
         ans="I value honesty most because I want to trust my friends"),
       W("Write 3–4 sentences giving advice to a visitor about body language in your country. Use at least three abstract nouns.",
         [("uses three abstract nouns", "(\\b\\w+(ness|ence|ance|ment|ity|esty|tion)\\b[\\s\\S]*){3}"), ("talks about body language", "smile|bow|eye|hand|gesture|nod|point|wave|head")],
         "In Viet Nam, giving and receiving things with two hands shows respect. Speaking quietly to older people shows politeness. A smile shows friendliness, but it can also hide embarrassment, so be patient and kind.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: kind → ___", "kindness", "", "-ness", sk=AN),
       F("Review: different → ___", "difference", "", "-ence", sk=AN),
       MC("Review: which sentence is correct?", "Patience is important when you learn a language.", ["The patience is important when you learn a language.", "Patient is important when you learn a language."], o="O5", skill=AN, reason="abstract noun, no the."),
       ]
P15 += [F("Practice: dark → ___", "darkness", "", "-ness", sk=AN), F("Practice: excite → ___ (verb → noun)", "excitement", "", "-ment", sk=AN)]
BANK_15 = {"r": P15[0:7], "p": P15[7:18] + P15[24:], "a": P15[18:21], "m": P15[21:24]}

# ================================================================== 1.6 idioms (Track 06, light)
T06 = L("Track 06 · An A to Z of idioms", "You will hear short conversations. Each one uses an idiom.", "cup:ge8/track06",
        [{"e": "🧩", "t": "Idioms"}, {"e": "💬", "t": "Conversations"}, {"e": "🍰", "t": "A piece of cake"}])
L16 = lis([MC("Listen to Track 06. How easy is sewing a button on, according to the girl?", "as easy as ABC", ["a pain in the neck", "out of the question"], o="O6", skill=ID, reason="No, it's as easy as ABC."),
           MC("Listen again. How long did the science homework take?", "20 minutes", ["two hours", "five minutes"], o="O6", skill=LI, reason="It was a piece of cake. It only took me 20 minutes."),
           MC("Listen again. What time did the boy arrive at football practice?", "exactly at six", ["late", "at half past six"], o="O6", skill=ID, reason="I was there at six on the dot."),
           MC("Listen again. How did the girl's parents feel about her Maths prize?", "very happy", ["angry", "worried"], o="O6", skill=ID, reason="They were over the moon!"),
           MC("Listen again. Why does the teacher say 'that's out of the question'?", "there's a lot of work to get through", ["the video is broken", "it's too early"], o="O6", skill=ID, reason="We've got a lot to get through this afternoon.")], T06)
P16 = [F("The maths test was a piece of ___. (very easy)", "cake", "", "a piece of cake", sk=ID), F("They were over the ___ when they won. (very happy)", "moon", "", "over the moon", sk=ID),
       F("The bus left at eight on the ___. (exactly)", "dot", "", "on the dot", sk=ID), F("Type the word: a group of words with a special meaning.", "idiom|an idiom", "i…", "idiom", sk="Vocabulary"),
       F("Find the mistake. Type the whole sentence correctly: “Going out tonight is out of the answer.”", "Going out tonight is out of the question", "", "out of the question", sk=ID, d="H"),
       F("Write one sentence with 'every so often'.", "/\\bevery so often\\b/i", "Every so often, I …", "Every so often, I make pancakes for my family.", sk=ID, d="H", ans="Every so often, I make pancakes for my family"),
       W("Write a short dialogue (4–6 lines) between two friends using at least three idioms from this lesson.",
         [("uses three idioms", "(\\b(piece of cake|over the moon|on the dot|out of the question|every so often|pain in the neck|last but not least|faintest idea|as easy as abc|anybody's guess)\\b[\\s\\S]*){3}"), ("is a dialogue", ":")],
         "Lan: How was the test? Minh: A piece of cake! Lan: My parents will be over the moon if I pass. Minh: Let's meet at five on the dot to study. Lan: Great!",
         words=26, sent=(3, 8), sk="Writing", d="VH")]
BANK_16 = {"r": L16[:3] + P16[:4], "p": L16[3:] + P16[4:]}

# ================================================================== 1.7 informal letter (light)
P17 = [F("___ students at Riverside School,", "Dear", "", "Dear", sk=LT), F("Let me ___ myself.", "introduce", "", "introduce", sk=LT),
       F("I'm looking forward to ___ from you. (hear)", "hearing", "", "look forward to + -ing", sk=LT), F("Type the words: a school whose students visit yours, and yours visit theirs. (two words)", "exchange school|an exchange school", "e… s…", "exchange school", sk="Vocabulary"),
       MC("What should the first paragraph of the letter do?", "introduce you and say why you are writing", ["ask for money", "describe the weather"], o="O7", skill=LT, reason="Let me introduce myself … I'm writing to …"),
       MC("Which is the best way to end the letter?", "I'm looking forward to hearing from you. Best wishes, Mai", ["Goodbye forever, Mai", "The end."], o="O7", skill=LT, reason="a friendly closing phrase"),
       F("Find the mistake. Type the whole sentence correctly: “I'm looking forward to hear from you.”", "I'm looking forward to hearing from you", "", "to + -ing", sk=LT, d="H"),
       F("Write the first two sentences of a letter to an exchange school.", "/^dear\\b[\\s\\S]*(my name is|i'm|i am|let me introduce)/i", "Dear …, Let me introduce myself …", "Dear students at Lakeside School, let me introduce myself. My name is Quan and I'm thirteen.", sk=LT, d="H",
         ans="Dear students at Lakeside School, let me introduce myself. My name is Quan and I'm thirteen.")]
BANK_17 = {"r": P17[:7], "p": P17[7:]}

# ================================================================== 1.9 poetry (Track 09, light)
T09 = L("Track 09 · Haiku of the sea", "You will hear two short haiku about the sea.", "cup:ge8/track09",
        [{"e": "🌊", "t": "The sea"}, {"e": "🌅", "t": "Evening"}, {"e": "🪨", "t": "A pebble"}])
L19 = lis([MC("Listen to Track 09. What colour is the sea in the first haiku?", "grey", ["blue", "green"], o="O9", skill=LI, reason="Grey as steel, the sea"),
           MC("Listen again. What time of day is the first haiku about?", "the evening, as day becomes night", ["early morning", "midday"], o="O9", skill=PO, reason="Day slides into night."),
           MC("Listen again. What is in the hand in the second haiku?", "a hot pebble", ["a shell", "a cold stone"], o="O9", skill=LI, reason="A hot pebble in the hand")], T09)
P19 = [F("A haiku has ___ lines. (number)", "three|3", "", "three lines", sk=PO), F("The syllable pattern of a haiku is 5, ___, 5.", "7|seven", "", "5-7-5", sk=PO),
       F("How many syllables are there in 'butterfly'? Type a number.", "3|three", "", "but-ter-fly", sk=PO), F("Type the word: a funny poem with five lines.", "limerick|a limerick", "l…", "limerick", sk="Vocabulary"),
       W("Write your own haiku (three lines: 5, 7 and 5 syllables) about one moment in nature where you live.",
         [("has three lines", "^[^\\n]+\\n[^\\n]+\\n[^\\n]+$"), ("describes nature", "rain|sun|sea|wind|leaf|leaves|tree|flower|river|moon|sky|bird|cloud|mountain|frog|water|rice|field|storm|snow|star")],
         "Rain on the rice fields\na white bird stands on one leg\nwaiting for the sun", words=10, sent=(1, 3), sk="Writing", d="VH")]
BANK_19 = {"r": L19 + P19[:4], "p": P19[4:]}

BANK = {"1.1": BANK_11, "1.2": BANK_12, "1.3": BANK_13, "1.4": BANK_14, "1.5": BANK_15, "1.6": BANK_16, "1.7": BANK_17, "1.9": BANK_19}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 8, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "1.1": R("Class survey", "Read about the languages in a class and notice question words.", "Lesson 1.1 (LB pp. 12–13)", "A class finds out about the languages they speak.",
             [["surprising", "not expected"], ["dream", "see pictures in your mind while you sleep"], ["comics", "stories told in pictures"], ["improve", "get better"]],
             "As you read, find the answer to each question in the text.",
             MC("What is the text about?", "the languages students in one class speak", ["how to learn Japanese", "a trip to France"], o="O1", skill=RD, reason="Paragraph 1."),
             [ev(MC("How many languages does Lan speak?", "three", ["two", "four"], o="O1", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about a bilingual student?", 3, 5, "Paragraph 3."),
              ev(MC("Why do eight students want to learn Japanese?", "they love Japanese films and comics", ["their parents are Japanese", "it is easy"], o="O1", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Whose vocabulary has grown a lot?", "Khoa's", ["Minh's", "Lan's"], o="O1", skill=SQ, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Who ___ the most languages?” Type the verb.", "speaks", "", "subject question: speaks", sk=SQ),
              F("Paragraph 4: “Which language ___ most of us want to learn next?” Type one word.", "do", "", "object question: do", sk=SQ)],
             W2("Read to write: write two questions you would ask in a survey about languages – one subject question and one object question.", [("a subject question", "\\b(who|whose \\w+) \\w+s\\b"), ("an object question", "\\b(do|does|did)\\b")],
                "Who speaks English at home in your family? Which languages do your parents speak?")),
    "1.2": R("Information text", "Read about languages in Viet Nam and notice although, while and whereas.", "Lesson 1.2 (LB pp. 14–15)", "Viet Nam is a country of many languages.",
             [["remote", "far from towns and cities"], ["record", "save sound so you can listen again"], ["post", "put something on the internet"], ["forget", "not remember"]],
             "As you read, find two contrasting facts in each paragraph.",
             MC("What is the main idea of the text?", "many languages are spoken in Viet Nam and some need protecting", ["Vietnamese is difficult", "everyone in Viet Nam speaks English"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("Which languages have more than a million speakers?", "Tay and Khmer", ["English and French", "only Vietnamese"], o="O2", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about schools?", 3, 5, "Paragraph 3."),
              ev(MC("Where is the student who records songs from?", "Ha Giang", ["Hue", "Can Tho"], o="O2", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What does the student think every language is?", "a different way of seeing the world", ["a school subject", "a kind of song"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “___ Vietnamese is the official language, more than 100 languages are spoken”. Type one word.", "Although", "", "Although", sk=CT),
              F("Paragraph 2: “… more than a million speakers, ___ others are spoken by only a few hundred”. Type one word.", "whereas", "", "whereas", sk=CT)],
             W2("Read to write: write two sentences about languages in your family or town with although and whereas.", [("uses although", "\\balthough\\b"), ("uses whereas or while", "\\b(whereas|while)\\b")],
                "Although my grandparents speak Chinese, my parents speak Vietnamese. I speak English at school, whereas my sister speaks French.")),
    "1.3": R("Blog post", "Read opinions about learning languages and notice -ing forms.", "Lesson 1.3 (LB pp. 16–17)", "A student asks people why they learn languages.",
             [["worth the effort", "good enough to spend time and work on"], ["gift", "a present"], ["drama", "a TV series with a story"], ["mentally sharp", "able to think quickly"]],
             "As you read, find each person's reason for learning languages.",
             MC("What question did the writer ask?", "whether learning a language is worth the effort", ["which language is easiest", "how to watch dramas"], o="O3", skill=RD, reason="Paragraph 1."),
             [ev(MC("Who said saying 'thank you' is like a gift?", "Mr Tuan, the English teacher", ["Bao", "the school nurse"], o="O3", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about the brain?", 4, 5, "Paragraph 4."),
              ev(MC("How has Bao's understanding changed?", "he understands a lot without subtitles now", ["he stopped watching dramas", "he moved to Korea"], o="O3", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What does the writer decide?", "to start learning Spanish", ["to work in tourism", "to stop learning languages"], o="O3", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “My friend Bao enjoys ___ Korean dramas.” Type the -ing form.", "watching", "", "enjoy + -ing", sk=GE),
              F("Paragraph 4: “___ new words exercises your memory.” Type the -ing form.", "Remembering", "", "-ing as subject", sk=GE)],
             W2("Read to write: give your own reason for learning English in two sentences. Use an -ing form.", [("uses an -ing form", "\\b\\w+ing\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Learning English helps me understand songs. I also enjoy chatting with visitors in English.")),
    "1.4": R("Message thread", "Read a chat with emojis and notice the present continuous.", "Lesson 1.4 (LB pp. 18–19)", "Two friends chat about their afternoon.",
             [["late", "after the right time"], ["sure", "certain"], ["café", "a place to buy drinks and snacks"], ["amazing", "very good"]],
             "As you read, find what each person is doing now.",
             MC("What are the friends chatting about?", "where they are and what to do this afternoon", ["a school test", "a holiday abroad"], o="O4", skill=RD, reason="The whole chat."),
             [ev(MC("What is Duc doing?", "waiting for Nam in a café", ["watching a film", "studying in the library"], o="O4", skill=PC, reason="Line 2."), 2),
              EVQ("In which line does Duc invite Linh to the cinema?", 4, 5, "Line 4."),
              ev(MC("Why will Linh have a coffee first?", "she is feeling a bit tired", ["she is hungry", "the film is late"], o="O4", skill=PC, reason="Line 5."), 5),
              ev(MC("What is Linh's opinion of emojis?", "they say a lot with a few pictures", ["they are hard to understand", "they are only for children"], o="O4", skill=RD, reason="Line 5."), 5)],
             [F("Line 2: “I'm ___ in the café”. Type the -ing form.", "sitting", "", "'m sitting", sk=PC),
              F("Line 5: “I ___ emojis are amazing”. Type the verb (opinion).", "think", "", "think = opinion", sk=PC)],
             W2("Read to write: reply to Linh in two sentences. Say what you are doing now and what you think.", [("uses the present continuous", "\\b(am|is|are|'m|'s|'re)\\s+\\w+ing\\b"), ("gives an opinion", "\\b(think|believe|like|love)\\b")],
                "I'm doing my homework at home. I think the cinema is a great idea!")),
    "1.5": R("Magazine article", "Read about gestures around the world and notice abstract nouns.", "Lesson 1.5 (LB pp. 20–21)", "The same gesture can mean different things.",
             [["communicate", "share ideas or feelings"], ["confusion", "not understanding"], ["deep", "going far down"], ["point", "show something with your finger"]],
             "As you read, find one gesture from each paragraph.",
             MC("What is the purpose of the article?", "to show that body language is different in different cultures", ["to teach people to dance", "to sell travel tickets"], o="O5", skill=RD, reason="Paragraph 1."),
             [ev(MC("Why might visitors to Bulgaria be confused?", "a small nod can mean 'no'", ["people never smile", "people bow deeply"], o="O5", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about bowing?", 4, 5, "Paragraph 4."),
              ev(MC("What can eye contact show in some cultures?", "honesty and confidence", ["anger", "tiredness"], o="O5", skill=AN, reason="Paragraph 3."), 3),
              ev(MC("What advice does the writer give at the end?", "watch carefully before you use gestures abroad", ["never smile", "always bow"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “… shows ___ and confidence.” Type the abstract noun from 'honest'.", "honesty", "", "honesty", sk=AN),
              F("Paragraph 5: “It usually shows ___”. Type the abstract noun from 'friendly'.", "friendliness", "", "friendliness", sk=AN)],
             W2("Read to write: describe one gesture in your culture and what it shows. Use an abstract noun.", [("uses an abstract noun", "\\b\\w+(ness|ence|ance|ment|ity|esty|tion)\\b|\\brespect\\b"), ("describes a gesture", "hand|bow|nod|smile|eye|wave|head|point")],
                "In Viet Nam, we give things with two hands. It shows respect and politeness.")),
    "1.6": R("Dialogue", "Read a conversation and work out the meaning of idioms.", "Lesson 1.6 (LB pp. 22–23)", "Two friends talk about a test and a trip.",
             [["prize", "something you win"], ["lucky you", "you are lucky"], ["promise", "say you will certainly do something"], ["weekend", "Saturday and Sunday"]],
             "As you read, guess the meaning of each idiom.",
             MC("What are Hoa and Nam talking about?", "a test, a prize and a trip", ["a football match", "a new teacher"], o="O6", skill=RD, reason="The whole dialogue."),
             [ev(MC("How long did Nam take to finish the test?", "twenty minutes", ["two hours", "ten minutes"], o="O6", skill=RD, reason="Line 2."), 2),
              EVQ("In which line do we learn about the trip to Da Lat?", 4, 6, "Line 4."),
              ev(MC("What does Hoa mean by 'I won't be a pain in the neck'?", "she won't be annoying", ["she has a sore neck", "she won't come"], o="O6", skill=ID, reason="Line 5."), 5),
              ev(MC("What does 'on the dot' mean in the last line?", "exactly", ["about", "after"], o="O6", skill=ID, reason="Line 6."), 6)],
             [F("Line 2: “it was a piece of ___”. Type one word.", "cake", "", "a piece of cake", sk=ID),
              F("Line 4: “they were over the ___”. Type one word.", "moon", "", "over the moon", sk=ID)],
             W2("Read to write: write Hoa's next line using an idiom.", [("uses an idiom", "piece of cake|over the moon|on the dot|out of the question|every so often|pain in the neck|last but not least|faintest idea"), ("writes a full sentence", "[.!?]")],
                "Don't worry, I'll be there at seven on the dot!", words=6, sent=(1, 3))),
    "1.7": R("Informal letter (model)", "Read a model letter and see how it is organised.", "Lesson 1.7 Improve your writing (LB pp. 24–25)", "Mai writes to students at an exchange school.",
             [["episode", "one part of a TV series"], ["street food", "food sold outside on the street"], ["spring", "the season after winter"], ["choose", "pick"]],
             "As you read, find what each paragraph is about.",
             MC("Why is Mai writing?", "to introduce herself and her school before a visit", ["to complain about food", "to ask for a job"], o="O7", skill=LT, reason="Paragraph 2."),
             [ev(MC("Which languages can students choose at Mai's school?", "Japanese or French", ["Korean or Chinese", "only English"], o="O7", skill=RD, reason="Paragraph 3."), 3),
              EVQ("Which paragraph is about Mai's free time?", 4, 7, "Paragraph 4."),
              ev(MC("What example does Mai give?", "she watches a new episode every weekend", ["she cooks every day", "she visited Japan"], o="O7", skill=LT, reason="Paragraph 3."), 3),
              ev(MC("Which questions does Mai ask?", "about sports and food", ["about the weather", "about money"], o="O7", skill=LT, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “Let me ___ myself.” Type the verb.", "introduce", "", "introduce", sk=LT),
              F("Paragraph 5: “I'm looking forward to ___ from you.” Type the -ing form.", "hearing", "", "hearing", sk=LT)],
             W2("Read to write: write two questions you could ask students at an exchange school.", [("asks a question", "\\?"), ("writes two questions", "\\?[\\s\\S]*\\?")],
                "What languages do you learn at your school? What do you do at the weekend?")),
    "1.9": R("Haiku (Camday)", "Read three haiku and notice images and syllables.", "Lesson 1.9 Poetry (LB pp. 28–30)", "Three short poems describe three seasons.",
             [["pond", "a small area of water"], ["whisper", "speak very quietly"], ["chase", "run after"], ["path", "a narrow way for walking"]],
             "As you read, picture each scene in your mind.",
             MC("What do the three poems describe?", "three moments in nature", ["a city at night", "a school day"], o="O9", skill=PO, reason="The whole text."),
             [ev(MC("What is the weather in the first haiku?", "rain", ["snow", "wind"], o="O9", skill=RD, reason="Haiku 1."), 1),
              EVQ("Which line describes children playing?", 6, 9, "Line 6."),
              ev(MC("Which haiku is about autumn?", "the third one", ["the first one", "the second one"], o="O9", skill=PO, reason="Red leaves."), 7),
              ev(MC("What does 'The wind counts his steps' suggest?", "the grandfather walks very slowly", ["the wind is strong", "the grandfather is running"], o="O9", skill=PO, reason="Line 9."), 9)],
             [F("Line 3: “The pond ___ the sky.” Type the verb.", "holds", "", "holds", sk=PO),
              F("How many syllables are there in 'grandfather'? Type a number.", "3|three", "", "grand-fa-ther", sk=PO)],
             W2("Read to write: write one more line of 5 syllables about the sea.", [("is about the sea", "sea|wave|beach|sand|boat|shell"), ("is short", "^\\W*(\\w+\\W+){2,6}\\w*\\W*$")],
                "The waves wash my feet", words=3, sent=(1, 2))),
}

STOPS = {
    "1.1": [K("O1", "In the opening text, who speaks the most languages?", "Lan", "Minh", "Khoa", "That's Lan."),
            K("O1", "Which word means “able to speak two languages very well”?", "bilingual", "fluent", "official", "bilingual."),
            K("O1", "In a subject question …", "we don't use do or does", "we always use do", "the verb goes at the end", "Who lives in Hue?"),
            K("O1", "Who ___ in Da Nang?", "lives", "does live", "do lives", "subject question."),
            K("O1", "Which languages ___ Lan speak?", "does", "do", "is", "object question."),
            K("O1", "Whose mother ___ French?", "speaks", "does speak", "speak", "subject question."),
            K("O1", "Which question is correct?", "Who speaks Chinese?", "Who does speak Chinese?", "Who do speaks Chinese?", "no does.")],
    "1.2": [K("O2", "In the opening text, how many ethnic groups live in Viet Nam?", "54", "100", "six", "54 ethnic groups."),
            K("O2", "Which word means “in danger of disappearing”?", "endangered", "heritage", "dialect", "endangered."),
            K("O2", "Whereas and while are used to …", "compare two different facts", "give a reason", "show a result", "I like tea, whereas she likes coffee."),
            K("O2", "___ he is only twelve, he speaks four languages.", "Although", "Whereas", "Because", "surprising contrast."),
            K("O2", "I learn Chinese, ___ my brother learns Korean.", "whereas", "although", "because", "compare."),
            K("O2", "Although few people speak it, the school ___ teaches it.", "still", "yet", "already", "although … still."),
            K("O2", "Which sentence is correct?", "Although it was late, we kept talking.", "Although it was late, but we kept talking.", "Although it was late. We kept talking.", "no but.")],
    "1.3": [K("O3", "In the opening text, who enjoys Korean dramas?", "Bao", "Mr Tuan", "the nurse", "Bao enjoys watching Korean dramas."),
            K("O3", "Which word means “facts that show something is true”?", "evidence", "advantage", "memory", "evidence."),
            K("O3", "An -ing form as a subject takes …", "a singular verb", "a plural verb", "no verb", "Learning is fun."),
            K("O3", "___ to someone in their language makes them happy.", "Speaking", "Speak", "To speaks", "-ing as subject."),
            K("O3", "I really enjoy ___ films.", "watching", "to watch", "watch", "enjoy + -ing."),
            K("O3", "Learning new words ___ easier with songs.", "is", "are", "be", "singular verb."),
            K("O3", "Which sentence is correct?", "I enjoy watching Korean dramas.", "I enjoy to watch Korean dramas.", "I enjoy watch Korean dramas.", "enjoy + -ing.")],
    "1.4": [K("O4", "In the opening text, where is Duc sitting?", "in a café next to the library", "at the cinema", "at home", "the café next to the library."),
            K("O4", "Which word means “understood by everyone everywhere”?", "universal", "positive", "creative", "universal."),
            K("O4", "Think is continuous when it means …", "consider", "believe", "know", "I'm thinking about it."),
            K("O4", "Look! I ___ on the beach.", "'m sitting", "sit", "sat", "happening now."),
            K("O4", "I ___ emojis are useful.", "think", "'m thinking", "thinks", "opinion."),
            K("O4", "Don't worry, I ___ serious!", "'m not being", "'m not be", "don't being", "behaviour now."),
            K("O4", "Which sentence is correct?", "I know the answer.", "I'm knowing the answer.", "I knowing the answer.", "know is a state verb.")],
    "1.5": [K("O5", "In the opening text, what can a small nod mean in Bulgaria?", "no", "yes", "hello", "a small nod can mean 'no'."),
            K("O5", "Which word means “a movement of your hand or head that shows a meaning”?", "gesture", "culture", "respect", "gesture."),
            K("O5", "Abstract nouns name …", "feelings, qualities and ideas", "things you can touch", "places", "kindness, honesty."),
            K("O5", "friendly → ___", "friendliness", "friendlyness", "friendship", "-ness."),
            K("O5", "patient → ___", "patience", "patientness", "patiently", "-ence."),
            K("O5", "A smile can show ___.", "friendliness", "the friendliness", "friendly", "no the."),
            K("O5", "Which sentence is correct?", "Honesty is important.", "The honesty is important.", "Honest is important.", "abstract noun, no the.")],
    "1.6": [K("O6", "In the opening text, how did Nam find the test?", "very easy", "very hard", "boring", "a piece of cake."),
            K("O6", "Which word means “a group of words with a special meaning”?", "idiom", "accent", "verse", "idiom."),
            K("O6", "We learn idioms as whole phrases because …", "their meaning is different from each word", "they are very long", "they are only in books", "idioms can't be translated word for word."),
            K("O6", "The test was a piece of ___.", "cake", "pie", "bread", "a piece of cake."),
            K("O6", "They were over the ___.", "moon", "sun", "stars", "over the moon."),
            K("O6", "The bus left at eight on the ___.", "dot", "spot", "point", "on the dot."),
            K("O6", "Which idiom means “sometimes”?", "every so often", "out of the question", "last but not least", "every so often.")],
    "1.7": [K("O7", "In the model letter, where is Mai's school?", "in Da Nang", "in Hue", "in London", "Song Han School in Da Nang."),
            K("O7", "Which phrase starts an informal letter?", "Dear …,", "Best wishes,", "Yours,", "Dear."),
            K("O7", "A good letter to an exchange school …", "introduces you, gives examples and asks questions", "only lists facts", "has no paragraphs", "the model."),
            K("O7", "Let me ___ myself.", "introduce", "introduction", "introducing", "let me + verb."),
            K("O7", "I'm looking forward to ___ from you.", "hearing", "hear", "heard", "to + -ing."),
            K("O7", "___ example, I love Japanese comics.", "For", "By", "As", "For example."),
            K("O7", "Which is the best closing?", "Best wishes, Mai", "The end, Mai", "Bye bye bye, Mai", "Best wishes.")],
    "1.9": [K("O9", "In the opening poems, what animal is in the first haiku?", "a frog", "a bird", "a fish", "a small green frog."),
            K("O9", "Which word means “a part of a word with one vowel sound”?", "syllable", "verse", "rhyme", "syllable."),
            K("O9", "A haiku usually …", "describes one moment in nature", "tells a long story", "has five lines", "one moment in nature."),
            K("O9", "The syllable pattern of a haiku is …", "5, 7, 5", "7, 5, 7", "5, 5, 5", "5-7-5."),
            K("O9", "How many syllables are there in 'butterfly'?", "3", "2", "4", "but-ter-fly."),
            K("O9", "A limerick has ___ lines.", "five", "three", "four", "five."),
            K("O9", "Which line creates an image?", "The pond holds the sky.", "This is a poem.", "I wrote three lines.", "a picture in your mind.")],
}

# ------------------------------------------------------------------ Unit Test
T03t = L("Track 03 · Speaking Tok Pisin", "You will hear useful phrases in English and in Tok Pisin, a language of Papua New Guinea.", "cup:ge8/track03", [{"e": "🇵🇬", "t": "Tok Pisin"}, {"e": "💬", "t": "Phrases"}])
T06t = L("Track 06 · More idioms", "Short conversations, each with an idiom.", "cup:ge8/track06", [{"e": "🧩", "t": "Idioms"}, {"e": "💬", "t": "Conversations"}])
T04t = L("Track 04 · Why learn languages?", "An interviewer asks people about the advantages of learning languages.", "cup:ge8/track04", [{"e": "🎙️", "t": "Interviews"}, {"e": "🧠", "t": "Brain"}])
T05t = L("Track 05 · Emojis", "A professor talks about why people like emojis.", "cup:ge8/track05", [{"e": "😀", "t": "Emojis"}, {"e": "🎓", "t": "Professor"}])
LA1 = [MC("What is 'thank you' in Tok Pisin?", "Tenkyu", ["Plis", "Gutbai"], reason="Thank you. – Tenkyu."),
       MC("What is 'goodbye' in Tok Pisin?", "Gutbai", ["Skius", "Hai"], reason="Goodbye. – Gutbai."),
       MC("Which phrase means 'I'm very sorry'?", "Mi sori tumas", ["Mi no harim", "Nem bilong mi"], reason="I'm very sorry. – Mi sori tumas."),
       C("Complete the summary. (2 marks)", "Many Tok Pisin words sound like English words. For example, 'Plis' means '{0}' and 'Skius' means 'excuse {1}'.", ["please", "me"], "", "please / me", sk=LI)]
LA2 = [MC("Why can't the girl say what time the next bus comes?", "there's no timetable", ["she has no watch", "the bus is broken"], reason="there's no timetable, so it's anybody's guess"),
       MC("Why is it a good job that they didn't go camping?", "there was a terrible storm", ["it was too hot", "they were ill"], reason="That storm at the weekend was really terrible."),
       MC("What does the boy think about practicing piano for three hours every night?", "it's too much", ["it's not enough", "it's perfect"], reason="That's OTT. I'm sure you don't need to do that much."),
       C("Complete the summary. (2 marks)", "The ice cream is 'out of this {0}'. The dad will 'not in a million {1}' go to New Zealand for a bungee jump.", ["world", "years"], "", "world / years", sk=LI)]
LB1 = [MC("What did Suzanne say is good when you visit another country?", "being able to say 'hello' and 'thank you'", ["having a big dictionary", "speaking perfectly"], reason="Being able to say 'hello' and 'thank you' in the language of that country is good."),
       MC("Why does Elliot understand French TV series?", "he watches them with subtitles", ["his mother is French", "he lived in France"], reason="I watch with subtitles, which really helps."),
       MC("According to Ben, what do students who know another language have?", "better reading skills and a wider vocabulary", ["more friends", "better maths marks"], reason="better reading skills and a wider vocabulary"),
       C("Complete the summary. (2 marks)", "Lisa is studying {0} studies. People who use languages in their jobs earn about {1}% more.", ["business", "8|eight"], "", "business / 8", sk=LI)]
LB2 = [MC("According to the professor, why is it useful to click on an emoji?", "it is quicker than writing", ["it is cheaper", "it is more polite"], reason="it's much quicker to click on an emoji"),
       MC("How do emojis help us?", "they help us express how we feel", ["they replace all words", "they correct our spelling"], reason="to show how we feel about something"),
       MC("What adjectives does the professor use about emojis?", "colourful, positive and amusing", ["serious, boring and old", "small, cheap and fast"], reason="They're colourful, positive and amusing"),
       C("Complete the summary. (2 marks)", "Emojis add a {0} feeling to a message. Some people are quite {1} with them.", ["friendly", "creative"], "", "friendly / creative", sk=LI)]
TXA = """The Girl Who Speaks Five Languages
Thu is fourteen and lives in Lao Cai, near the border with China. She speaks five languages: Hmong at home, Vietnamese at school, Chinese with traders at the market, and English and French with tourists.
Although she has never travelled abroad, she started learning English when she was eight. She listened to tourists, practiced with them every day and wrote new words in a small notebook. 'Speaking to visitors is the best lesson,' she says.
Last year, a travel company asked her to work as a guide at weekends. Whereas most guides speak only one or two languages, Thu can talk to almost every visitor.
Learning five languages has not always been easy. 'Every so often I mix up words,' she laughs. 'But people are always patient with me. Making mistakes is part of learning.'"""
TXB = """Talking with Your Hands
In Viet Nam, about 400,000 people are deaf or have serious hearing problems. Many of them use Vietnamese Sign Language to communicate.
Although some people think sign language is the same everywhere, it is not. Different countries have different sign languages, and even cities can have their own 'dialects'. Signers in Ha Noi, for example, use some different signs from signers in Ho Chi Minh City.
Sign language uses hands, faces and bodies. Facial expressions are very important: raising your eyebrows can turn a sentence into a question.
Hoa, a student in Hai Phong, is learning to sign so that she can talk to her deaf cousin. 'At first I felt embarrassment when I made mistakes,' she says. 'But my cousin's patience helped me. Now we chat for hours!'"""
RA = [MC("Where does Thu live?", "in Lao Cai", ["in Ha Noi", "in China"], reason="lives in Lao Cai, near the border with China"),
      MC("Which language does Thu speak at home?", "Hmong", ["Chinese", "English"], reason="Hmong at home"),
      F("How old was Thu when she started learning English? Type a number.", "8|eight", "", "she started learning English when she was eight", sk=RD),
      MC("How did Thu learn English?", "by talking to tourists and writing new words down", ["at a language school abroad", "by watching films"], reason="She listened to tourists, practiced with them every day and wrote new words in a small notebook."),
      MC("What does Thu do at weekends?", "she works as a guide", ["she goes to school", "she sells food"], reason="asked her to work as a guide at weekends"),
      F("In paragraph 4, which word means 'sometimes'? Type three words.", "every so often", "", "Every so often", sk=RD),
      C("Evidence (2 marks): has Thu been to other countries? Type yes or no, then copy the words that show it.", EV, ["no", "/she has never travelled abroad/i || she has never travelled abroad"], "", "no – “she has never travelled abroad”.", sk=RD),
      C("Evidence (2 marks): does Thu think mistakes are bad? Type yes or no, then copy the words that show it.", EV, ["no", "/making mistakes is part of learning/i || Making mistakes is part of learning"], "", "no – “Making mistakes is part of learning”.", sk=RD)]
RB = [F("How many people in Viet Nam are deaf or have serious hearing problems? Type a number.", "400,000|400000|400 000", "", "about 400,000 people", sk=RD),
      MC("Is sign language the same everywhere?", "no, countries have different sign languages", ["yes, it is universal", "yes, but only in Asia"], reason="Different countries have different sign languages"),
      MC("What can cities have?", "their own sign 'dialects'", ["their own alphabets", "no sign language"], reason="even cities can have their own 'dialects'"),
      MC("What does raising your eyebrows do?", "it turns a sentence into a question", ["it says hello", "it shows anger"], reason="raising your eyebrows can turn a sentence into a question"),
      MC("Why is Hoa learning to sign?", "to talk to her deaf cousin", ["for a school test", "to become a teacher"], reason="so that she can talk to her deaf cousin"),
      F("In paragraph 4, which abstract noun comes from 'patient'? Type it.", "patience", "", "my cousin's patience", sk=RD),
      C("Evidence (2 marks): do signers in Ha Noi and Ho Chi Minh City use exactly the same signs? Type yes or no, then copy the words that show it.", EV, ["no", "/use some different signs/i || use some different signs"], "", "no – “use some different signs”.", sk=RD),
      C("Evidence (2 marks): can Hoa communicate well with her cousin now? Type yes or no, then copy the words that show it.", EV, ["yes", "/now we chat for hours/i || Now we chat for hours"], "", "yes – “Now we chat for hours”.", sk=RD)]
GA = [F("Use of English: Who ___ in Da Nang? (live; subject)", "lives", "", "lives", sk=SQ), F("Use of English: Which languages ___ she speak?", "does", "", "does", sk=SQ),
      F("Use of English: ___ he is only twelve, he speaks four languages.", "Although", "", "Although", sk=CT), F("Use of English: I like tea, ___ my sister likes coffee. (compare)", "whereas|while", "", "whereas", sk=CT),
      F("Use of English: ___ languages is good for your brain. (learn)", "Learning", "", "Learning", sk=GE), F("Use of English: I enjoy ___ films. (watch)", "watching", "", "watching", sk=GE),
      F("Use of English: Look! I ___ on the beach. (sit)", "'m sitting|am sitting", "", "'m sitting", sk=PC), F("Use of English: polite → ___", "politeness", "", "politeness", sk=AN),
      F("Use of English: The test was a piece of ___.", "cake", "", "cake", sk=ID),
      MC("Use of English: Choose the correct sentence.", "Who speaks Chinese?", ["Who does speak Chinese?", "Who do speaks Chinese?"], reason="subject question")]
GB = [F("Use of English: Whose father ___ Arabic? (speak; subject)", "speaks", "", "speaks", sk=SQ), F("Use of English: Who ___ you talk to in English? (object)", "do", "", "do", sk=SQ),
      F("Use of English: ___ it was raining, we went out. (surprising contrast)", "Although", "", "Although", sk=CT), F("Use of English: Learning new words ___ easier with songs. (be)", "is", "", "is", sk=GE),
      F("Use of English: She practices ___ every day. (speak)", "speaking", "", "speaking", sk=GE), F("Use of English: I ___ emojis are useful. (think – opinion)", "think", "", "think", sk=PC),
      F("Use of English: She ___ very tired today. (feel)", "is feeling|'s feeling", "", "is feeling", sk=PC), F("Use of English: honest → ___", "honesty", "", "honesty", sk=AN),
      F("Use of English: They were over the ___ when they won.", "moon", "", "moon", sk=ID),
      MC("Use of English: Choose the correct sentence.", "Although I was tired, I finished my homework.", ["Although I was tired, but I finished my homework.", "Although I was tired. I finished my homework."], reason="no but")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE subject question with Who about languages in your class.",
            [("a question with Who", "^\\s*who\\b"), ("no do / does, verb with s", "^\\s*who (speaks|knows|learns|is|has|wants|can|understands|studies|plays|lives)\\b[^?]*\\?")],
            "Who speaks the most languages in our class?", words=5, sent=(1, 1), o="O1", hint="Who speaks …?")
    q28 = W("Q28 (2 marks). Write TWO sentences about learning English: one starting with an -ing form and one with although.",
            [("starts with an -ing form", "(^|[.!?]\\s+)[A-Z][a-z]+ing\\b"), ("uses although", "\\balthough\\b")],
            "Learning English is useful for travelling. Although grammar is difficult, I enjoy speaking.", words=12, sent=(2, 2), o="O3", hint="…ing … is … · Although …, …")
    q29 = W("Q29 (6 marks). Write a letter (80–100 words) to students at an exchange school. Introduce yourself, talk about languages at your school with an example, ask two questions and close the letter.",
            [("Content: introduces you", "my name is|i'm|i am|let me introduce"), ("Content: talks about languages with an example", "(language|english|learn|speak)[\\s\\S]*(for example|for instance|such as)"),
             ("Organisation: greeting at the start", "^\\s*dear\\b"), ("Organisation: closing at the end", "(best wishes|looking forward|see you|bye)[\\s\\S]{0,40}$"),
             ("Language: asks two questions", "\\?[\\s\\S]*\\?"), ("Language: uses an -ing form or although", "\\b\\w+ing\\b|\\balthough\\b")],
            "Dear students at Lakeside School,\nLet me introduce myself. My name is Quan, I'm thirteen and I live in Hai Phong. I'm writing to tell you about our school before your visit.\nAt our school, everyone learns English, and some of us also study Korean. For example, I can already sing two songs in Korean! Although Korean is difficult, I enjoy learning it.\nDo you like football? What do you do at the weekend?\nI'm looking forward to hearing from you.\nBest wishes,\nQuan",
            words=70, sent=(5, 14), o="O7", hint="Dear … · Let me introduce myself … · For example … · Do you …? · Best wishes,")
    return [q27, q28, q29]


TESTS = {1: (paper((T03t, LA1), (T06t, LA2), TXA, RA, GA, writing_set()), paper((T04t, LB1), (T05t, LB2), TXB, RB, GB, writing_set()))}
