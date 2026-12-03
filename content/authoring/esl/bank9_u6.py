# -*- coding: utf-8 -*-
"""Camday ESL Stage 9 · Unit 6 Rules and laws: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE9 recordings (Tracks 33–37); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

PI, OR, RQ, TC = "Passive verbs followed by the infinitive", "Words for organisation", "Reported questions and statements", "Third conditional and if only"
CZ, PC, EM, NF = "Words about citizenship", "Past continuous, past simple and was going to", "Writing an email reply", "Making real events exciting"

# ================================================================== 6.1 passive + infinitive (Track 33)
T33 = L("Track 33 · The strictest school", "A reporter has lunch with Year 9 students at a very strict school.", "cup:ge9/track33",
        [{"e": "🏫", "t": "School"}, {"e": "🍽️", "t": "Lunch"}, {"e": "🚶", "t": "Corridors"}])
L61 = lis([MC("Listen to Track 33. What does Girl 1 think the rules are really about?", "good behaviour and respect for other people", ["winning prizes", "saving money"], o="O1", skill=LI, reason="it's about good behaviour and respect for other people"),
           MC("Listen again. What are students expected to do at lunch?", "serve food and drinks for each other and clear the plates", ["eat in silence", "bring their own lunch"], o="O1", skill=PI, reason="we're expected to serve the food and drinks for each other and then clear the plates"),
           MC("Listen again. How are students expected to walk in the corridors?", "quickly and in single file", ["slowly in pairs", "however they like"], o="O1", skill=PI, reason="We're expected to walk quickly and in single file."),
           MC("Listen again. What are students not allowed to have out in class?", "earphones or a mobile phone", ["a pen", "a ruler"], o="O1", skill=PI, reason="not allowed to wear earphones or have a mobile phone out in class"),
           MC("Listen again. What do new students have to do before they start?", "a week of preparation", ["an exam", "a sports test"], o="O1", skill=LI, reason="you have to do a week of preparation before you start")], T33)
P61 = [F("Example: We're expected to serve lunch for each other.\nNow you: We're not ___ to talk in the corridors. (permission)", "allowed", "", "not allowed to", sk=PI),
       F("We're supposed ___ sit up straight.", "to", "", "supposed to + verb", sk=PI), F("Students are ___ to talk to visitors. (it is encouraged)", "encouraged", "", "be encouraged to", sk=PI),
       F("You ___ required to wear the correct uniform.", "are|'re", "", "be required to", sk=PI), F("Players are expected ___ arrive early.", "to", "", "expected to", sk=PI),
       F("We ___ not supposed to look out of the window.", "are|'re", "", "be supposed to", sk=PI),
       F("Type the word: having to stay at school after lessons as a punishment.", "detention|a detention", "d…", "detention", sk="Vocabulary"),
       F("Phones are not ___ in class. (permitted)", "allowed|permitted", "", "not allowed", sk=PI), F("Students are required ___ hand in homework on time.", "to", "", "required to", sk=PI),
       F("You're ___ to say please and thank you. (it is expected)", "expected|supposed", "", "be expected to", sk=PI),
       F("Find the mistake. Type the whole sentence correctly: “We are not allow to talk in the corridors.”", "We are not allowed to talk in the corridors|We're not allowed to talk in the corridors", "", "past participle", sk=PI, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Students are expected serving lunch.”", "Students are expected to serve lunch", "", "expected to + verb", sk=PI, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “We supposed to wear a uniform.”", "We are supposed to wear a uniform|We're supposed to wear a uniform", "", "be supposed to", sk=PI, d="H"),
       F("Type the words: one behind another in a line. (two words)", "single file|in single file", "s… f…", "single file", sk="Vocabulary"),
       F("Type the word: arriving on time.", "punctual", "p…", "punctual", sk="Vocabulary"),
       C("Complete the text.", "At my school, we're {0} (expect) to arrive by 7 a.m. We're not {1} (allow) to use phones in lessons, and we're {2} (suppose) to stand up when the teacher comes in. Older students are {3} (encourage) to help the younger ones.",
         ["expected", "allowed", "supposed", "encouraged"], "passive + infinitive", "expected / allowed / supposed / encouraged", sk=PI, d="H"),
       F("Practice: Visitors are ___ to sign in at the office. (required)", "required", "", "be required to", sk=PI),
       F("Write one sentence about a rule at your school with be (not) allowed to.", "/\\b(are|is|'re|am|'m)( not)? allowed to \\w+/i", "We're not allowed to …", "We're not allowed to eat in the classrooms.", sk=PI, d="H",
         ans="We're not allowed to eat in the classrooms."),
       F("Write one sentence with be expected to or be supposed to.", "/\\b(are|is|'re|am|'m)( not)? (expected|supposed) to \\w+/i", "We're expected to …", "We're expected to keep our desks tidy.", sk=PI, d="H",
         ans="We're expected to keep our desks tidy."),
       W("Describe the rules at your school (3–4 sentences). Use at least three of: allowed to, expected to, supposed to, required to, encouraged to.",
         [("uses a passive + infinitive", "\\b(allowed|expected|supposed|required|encouraged) to\\b"),
          ("uses three", "(\\b(allowed|expected|supposed|required|encouraged) to\\b[\\s\\S]*){3}")],
         "At my school, we're expected to wear a white shirt every day. We aren't allowed to use our phones in lessons. We're supposed to stand up when the teacher comes in. Students are encouraged to join at least one club.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: We're not ___ to run in the corridors.", "allowed", "", "not allowed to", sk=PI),
       F("Review: We're supposed ___ be punctual.", "to", "", "supposed to", sk=PI),
       MC("Review: which sentence is correct?", "We're expected to serve lunch.", ["We're expect to serve lunch.", "We're expected serving lunch."], o="O1", skill=PI, reason="be expected to + verb."),
       ]
BANK_61 = {"r": L61[:2] + P61[0:5], "p": L61[2:] + P61[5:16], "a": P61[16:19], "m": P61[19:]}

# ================================================================== 6.2 organisation words (light)
P62 = [F("Working well without wasting time is being ___.", "efficient", "", "efficient", sk=OR), F("A job you do regularly at home is a ___.", "chore", "", "chore", sk=OR),
       F("A list showing who does which job is a ___.", "rota", "", "rota", sk=OR), F("Type the word: comments about how well someone did.", "feedback", "f…", "feedback", sk="Vocabulary"),
       MC("Which noun comes from 'productive'?", "productivity", ["productiveness's", "producted"], o="O2", skill=OR, reason="productive → productivity"),
       MC("Which noun comes from 'responsible'?", "responsibility", ["responsibleness", "responsibling"], o="O2", skill=OR, reason="responsible → responsibility"),
       F("Find the mistake. Type the whole sentence correctly: “Each child has a responsability.”", "Each child has a responsibility", "", "spelling", sk=OR, d="H"),
       F("Write one sentence about a chore you are responsible for at home.", "/\\b(responsible for|in charge of|my job is|i have to)\\b[\\s\\S]{5,}/i", "I'm responsible for …", "I'm responsible for feeding the cat every morning.", sk=OR, d="H",
         ans="I'm responsible for feeding the cat every morning.")]
BANK_62 = {"r": P62[:7], "p": P62[7:]}

# ================================================================== 6.3 reported speech (Track 34)
T34 = L("Track 34 · House rules", "Two friends, Alisha and Raheem, compare their family rules.", "cup:ge9/track34",
        [{"e": "🏠", "t": "Home"}, {"e": "📵", "t": "No phones"}, {"e": "🛏️", "t": "Bed"}])
L63 = lis([MC("Listen to Track 34. How does Alisha describe Raheem's parents?", "calm and easy-going", ["very strict", "always busy"], o="O3", skill=RQ, reason="your parents were quite calm and easy-going"),
           MC("Listen again. Which rule do both families have at mealtimes?", "no phones at the table", ["no talking", "no meat"], o="O3", skill=LI, reason="we have a ban on phones at the table too"),
           MC("Listen again. When is Raheem supposed to do his homework?", "as soon as he gets in from school", ["after dinner", "at the weekend"], o="O3", skill=LI, reason="as soon as we get in from school"),
           MC("Listen again. Does Raheem always make his bed?", "no", ["yes", "he doesn't have a bed"], o="O3", skill=RQ, reason="I should do that, but I don't always"),
           MC("Listen again. Why doesn't Raheem think of his family rules as rules?", "they're things he has always done", ["he doesn't follow them", "they change every week"], o="O3", skill=LI, reason="they're the sort of things we've always done")], T34)
P63 = [F("Example: 'Can I stay up late?' → She asked if she could stay up late.\nNow you: 'What time are you going?' → He asked what time I ___ going.", "was", "", "backshift", sk=RQ),
       F("'I've finished my homework.' → She said she ___ finished her homework.", "had", "", "past perfect", sk=RQ), F("'Can I take the bats?' → He asked if he ___ take the bats.", "could", "", "can → could", sk=RQ),
       F("'I'll be back at six.' → He said he ___ be back at six.", "would", "", "will → would", sk=RQ), F("'Is it fair?' → She asked ___ it was fair.", "whether|if", "", "whether", sk=RQ),
       F("'Do you have rules about screens?' → She asked if I ___ rules about screens.", "had", "", "normal word order", sk=RQ),
       F("Type the word: being allowed to do something.", "permission", "p…", "permission", sk="Vocabulary"),
       F("'Where are you going?' → Mum asked where I ___ going.", "was", "", "question word + normal order", sk=RQ), F("'I don't like rules.' → He said he ___ like rules.", "didn't|did not", "", "backshift", sk=RQ),
       F("'Have you tidied your room?' → Dad asked if I ___ tidied my room.", "had", "", "past perfect", sk=RQ),
       F("Find the mistake. Type the whole sentence correctly: “She asked me where was I going.”", "She asked me where I was going", "", "normal word order", sk=RQ, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He asked if could he go out.”", "He asked if he could go out", "", "normal word order", sk=RQ, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Mum asked did I finish my homework.”", "Mum asked if I had finished my homework|Mum asked whether I had finished my homework", "", "if + backshift", sk=RQ, d="H"),
       F("Type the words: go to bed later than usual. (two words)", "stay up", "s… u…", "stay up", sk="Vocabulary"),
       F("Type the word: neat and in order.", "tidy", "t…", "tidy", sk="Vocabulary"),
       C("Complete the report.", "My sister asked Mum {0} she could go to a party. Mum asked her where the party {1}. My sister said it {2} at her friend's house. Then Mum asked what time she {3} be home.",
         ["if|whether", "was", "was", "would"], "reported questions", "if / was / was / would", sk=RQ, d="H"),
       F("Practice: 'Are you hungry?' → She asked if I ___ hungry.", "was", "", "backshift", sk=RQ),
       F("Report this question: 'Can I borrow your bike?' Start with He asked …", "/^he asked (me )?(if|whether) he could borrow (my|your|the) bike\\b/i", "He asked if …", "He asked if he could borrow my bike.", sk=RQ, d="H",
         ans="He asked if he could borrow my bike."),
       F("Report this: 'Where do you live?' Start with She asked me …", "/^she asked me where i lived\\b/i", "She asked me where …", "She asked me where I lived.", sk=RQ, d="H",
         ans="She asked me where I lived."),
       W("Think of a time you asked your parents for permission. Report the conversation in 3–4 sentences. Use at least two reported questions.",
         [("uses asked if / whether", "\\basked (me |him |her |them )?(if|whether)\\b"), ("uses another reported question or statement", "\\b(asked (me |him |her )?(what|where|when|why|how|who)|said (that )?\\w+)\\b")],
         "Last month I asked my mum if I could go camping with my friends. She asked me where we were going to stay. I said that we were staying at a campsite near the lake. She asked whether an adult would be there, and in the end she said yes.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: 'Can I go?' → He asked if he ___ go.", "could", "", "can → could", sk=RQ),
       F("Review: 'Where are you?' → She asked where I ___.", "was", "", "backshift", sk=RQ),
       MC("Review: which sentence is correct?", "She asked me where I was going.", ["She asked me where was I going.", "She asked me where am I going."], o="O3", skill=RQ, reason="normal word order."),
       ]
BANK_63 = {"r": L63[:2] + P63[0:5], "p": L63[2:] + P63[5:16], "a": P63[16:19], "m": P63[19:]}

# ================================================================== 6.4 third conditional (Track 36)
T36 = L("Track 36 · What would you have done?", "People discuss three moral dilemmas.", "cup:ge9/track36",
        [{"e": "💵", "t": "Money"}, {"e": "🤫", "t": "A secret"}, {"e": "🧾", "t": "A bill"}])
L64 = lis([MC("Listen to Track 36. In Brandon's dilemma, what did the man say he would have done first?", "looked to see if anyone was around", ["kept the money", "called the police"], o="O4", skill=TC, reason="I would have looked to see if there was anyone around"),
           MC("Listen again. Where would he have handed the money in?", "at the school office", ["at a bank", "at a shop"], o="O4", skill=TC, reason="handed it in the next day at the school office"),
           MC("Listen again. In Rona's dilemma, why would it have been difficult for the woman?", "she had promised not to tell anyone", ["she was too busy", "she didn't know the friend"], o="O4", skill=TC, reason="If I'd promised not to tell anyone, it would have been difficult."),
           MC("Listen again. Who would the woman have asked for advice?", "her parents or a teacher", ["the police", "a doctor"], o="O4", skill=TC, reason="explained the situation to my parents or a teacher and asked them for advice"),
           MC("Listen again. In Bella's dilemma, who might have got into trouble?", "the young waitress", ["the manager", "Bella's mother"], o="O4", skill=LI, reason="the young waitress might have got into trouble")], T36)
P64 = [F("Example: If I had found the money, I would have handed it in.\nNow you: If she ___ told a teacher, they would have helped.", "had|'d", "", "if + past perfect", sk=TC),
       F("I wouldn't have known if you ___ told me.", "hadn't|had not", "", "if + past perfect negative", sk=TC), F("If only I ___ said something!", "had|'d", "", "if only + past perfect", sk=TC),
       F("What would you ___ done?", "have", "", "would have", sk=TC), F("If I'd seen the owner, I would have ___ them. (ask)", "asked", "", "past participle", sk=TC),
       F("If only we ___ left earlier!", "had|'d", "", "if only + past perfect", sk=TC),
       F("Type the word: a difficult choice between two options.", "dilemma|a dilemma", "d…", "dilemma", sk="Vocabulary"),
       F("If he had been honest, he wouldn't have ___ into trouble. (get)", "got|gotten", "", "past participle", sk=TC), F("If they ___ studied, they would have passed.", "had|'d", "", "if + past perfect", sk=TC),
       F("She would have come if you had ___ her. (invite)", "invited", "", "past participle", sk=TC),
       F("Find the mistake. Type the whole sentence correctly: “If I would have known, I would have helped.”", "If I had known, I would have helped|If I'd known, I would have helped", "", "if + past perfect", sk=TC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “If she had asked, I would helped her.”", "If she had asked, I would have helped her|If she'd asked, I would have helped her", "", "would have + participle", sk=TC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “If only I have told the truth!”", "If only I had told the truth|If only I'd told the truth", "", "if only + past perfect", sk=TC, d="H"),
       F("Type the word: admit you have done something wrong.", "confess", "c…", "confess", sk="Vocabulary"),
       F("Type the word: the feeling that tells you what is right.", "conscience", "c…", "conscience", sk="Vocabulary"),
       C("Complete the text.", "Yesterday I missed the bus. If I {0} (get up) earlier, I {1} (catch) it. If I had caught it, I {2} (not be) late for my test. If only I {3} (set) my alarm!",
         ["had got up|'d got up", "would have caught", "wouldn't have been|would not have been", "had set|'d set"], "third conditional", "had got up / would have caught / wouldn't have been / had set", sk=TC, d="H"),
       F("Practice: If you had asked me, I ___ have helped.", "would|could", "", "would have", sk=TC),
       F("Write one third conditional sentence about something that happened yesterday.", "/\\bif \\w+ (had|'d|hadn't) \\w+[\\s\\S]*\\bwould(n't| not)? have \\w+/i", "If I had …, I would have …", "If I had checked the weather, I would have taken an umbrella.", sk=TC, d="H",
         ans="If I had checked the weather, I would have taken an umbrella."),
       F("Write one sentence with If only + past perfect.", "/^if only \\w+ (had|'d|hadn't) \\w+/i", "If only I had …", "If only I had listened to my mum.", sk=TC, d="H",
         ans="If only I had listened to my mum."),
       W("Describe a time you had to make a difficult choice (3–4 sentences). Say what you did, and what would have happened if you had done something different. Use the third conditional at least twice.",
         [("uses if + past perfect", "\\bif \\w+ (had|'d|hadn't) \\w+"), ("uses would have", "\\bwould(n't| not)? have \\w+")],
         "Last year I found my friend's diary on the bus. I gave it back to her without reading it. If I had read it, I would have felt guilty for weeks. If she had found out, she wouldn't have trusted me again.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: If I had known, I ___ have told you.", "would", "", "would have", sk=TC),
       F("Review: If only I ___ listened!", "had|'d", "", "if only + past perfect", sk=TC),
       MC("Review: which sentence is correct?", "If I had seen it, I would have told you.", ["If I would have seen it, I would have told you.", "If I saw it, I would have told you."], o="O4", skill=TC, reason="if + past perfect, would have + participle."),
       ]
BANK_64 = {"r": L64[:2] + P64[0:5], "p": L64[2:] + P64[5:16], "a": P64[16:19], "m": P64[19:]}

# ================================================================== 6.5 citizenship (light)
P65 = [F("Every student has the right ___ be heard.", "to", "", "the right to", sk=CZ), F("We are responsible ___ keeping the school clean.", "for", "", "responsible for", sk=CZ),
       F("A group chosen to make decisions is a ___.", "council", "", "council", sk=CZ), F("Type the word: choose someone by voting.", "elect", "e…", "elect", sk="Vocabulary"),
       MC("Which responsibility goes with 'the right to be heard'?", "listening to others", ["speaking loudly", "voting twice"], o="O5", skill=CZ, reason="rights and responsibilities in pairs"),
       MC("Which sentence is correct?", "We are responsible for reporting bullying.", ["We are responsible to report bullying of.", "We are responsible of reporting bullying."], o="O5", skill=CZ, reason="responsible for + -ing"),
       F("Find the mistake. Type the whole sentence correctly: “Every student has the right of education.”", "Every student has the right to education|Every student has a right to education", "", "the right to", sk=CZ, d="H"),
       F("Write one right and one responsibility for students at your school (one sentence).", "/\\bright to\\b[\\s\\S]*\\b(responsible|responsibility|must|should)\\b/i", "We have the right to …, so we …", "We have the right to a clean school, so we are responsible for not dropping litter.", sk=CZ, d="H",
         ans="We have the right to a clean school, so we are responsible for not dropping litter.")]
BANK_65 = {"r": P65[:7], "p": P65[7:]}

# ================================================================== 6.6 past continuous / was going to (no listening)
P66 = [F("Example: I was waiting for the bus when I saw a phone.\nNow you: While we were talking, the bus ___. (arrive)", "arrived", "", "past simple", sk=PC),
       F("I was ___ to call you, but my battery died.", "going", "", "was going to", sk=PC), F("We were going to play outside, but it ___. (rain)", "rained", "", "past simple", sk=PC),
       F("She ___ reading when the phone rang.", "was", "", "past continuous", sk=PC), F("They were going to ___ the match, but it was cancelled. (watch)", "watch", "", "going to + base verb", sk=PC),
       F("Where were you going when I ___ you? (see)", "saw", "", "past simple", sk=PC),
       F("Type the word: a long seat for two or more people.", "bench|a bench", "b…", "bench", sk="Vocabulary"),
       F("I was going to hand it in, ___ the office was closed.", "but", "", "contrast", sk=PC), F("It ___ raining when we left school. (rain)", "was", "", "past continuous", sk=PC),
       F("While I ___ cooking, the lights went out. (cook)", "was", "", "past continuous", sk=PC),
       F("Find the mistake. Type the whole sentence correctly: “I was sitting on a bench when I was noticing a phone.”", "I was sitting on a bench when I noticed a phone", "", "past simple for the short action", sk=PC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I was going to calling you.”", "I was going to call you", "", "going to + base verb", sk=PC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “While I walked home, it started to rain.”", "While I was walking home, it started to rain", "", "while + past continuous", sk=PC, d="H"),
       F("Type the word: happy because a worry has gone.", "relieved", "r…", "relieved", sk="Vocabulary"),
       F("Type the words: a place where things that people have lost are kept. (two words)", "lost property", "l… p…", "lost property", sk="Vocabulary"),
       C("Complete the story.", "I {0} (wait) for my friend outside the cinema when I saw a wallet on the ground. I {1} (go) to give it to the cinema staff, but then a man {2} (run) towards me. 'That's mine!' he shouted. He {3} (be) so relieved.",
         ["was waiting", "was going", "ran|came running", "was"], "past continuous, past simple, was going to", "was waiting / was going / ran / was", sk=PC, d="H"),
       F("Practice: We were going to ___ a picnic, but it rained. (have)", "have", "", "going to + base verb", sk=PC),
       F("Write one sentence with was going to … but …", "/\\b(was|were) going to \\w+[\\s\\S]*\\bbut\\b/i", "I was going to …, but …", "I was going to finish my project, but my computer crashed.", sk=PC, d="H",
         ans="I was going to finish my project, but my computer crashed."),
       F("Write one sentence with the past continuous and when + past simple.", "/\\b(was|were) \\w+ing\\b[\\s\\S]*\\bwhen\\b[\\s\\S]*\\b\\w+(ed|ang|ame|aw|ell|ook|ent|ot|ew)\\b/i", "I was …ing when …", "I was walking to school when I met my old teacher.", sk=PC, d="H",
         ans="I was walking to school when I met my old teacher."),
       W("Write the beginning of a story about finding something (3–4 sentences). Use the past continuous for background, the past simple for actions and was going to once.",
         [("uses the past continuous", "\\b(was|were) \\w+ing\\b"), ("uses was / were going to", "\\b(was|were) going to \\w+\\b")],
         "It was a hot Saturday morning. I was walking along the beach with my dog when I saw a small bottle in the sand. There was a note inside. I was going to open it, but my dog grabbed it and ran away.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I ___ sleeping when the phone rang.", "was", "", "past continuous", sk=PC),
       F("Review: We were going to swim, but it ___ too cold. (be)", "was", "", "past simple", sk=PC),
       MC("Review: which sentence is correct?", "I was going to call you, but I forgot.", ["I was going to called you, but I forgot.", "I going to call you, but I forgot."], o="O6", skill=PC, reason="was going to + base verb."),
       F("Extra: While we ___ playing, it got dark.", "were", "", "past continuous", sk=PC),
       F("Extra: She ___ going to tell me, but she changed her mind.", "was", "", "was going to", sk=PC),
       F("Extra: What were you doing when the storm ___? (start)", "started", "", "past simple", sk=PC)]
BANK_66 = {"r": P66[0:7], "p": P66[7:18] + P66[24:27], "a": P66[18:21], "m": P66[21:24]}

# ================================================================== 6.7 email (light)
P67 = [F("___ for your email about your project.", "Thanks|Thank you", "", "Thanks for", sk=EM), F("You ___ about our school rules.", "asked", "", "You asked about", sk=EM),
       F("I look forward ___ hearing from you.", "to", "", "look forward to", sk=EM), F("Type the word: answer a letter or message.", "reply", "r…", "reply", sk="Vocabulary"),
       MC("Which is a good way to end an informal email?", "Best wishes, Lan", ["Yours faithfully, Lan", "Bye bye bye"], o="O7", skill=EM, reason="friendly but polite"),
       MC("Why does a good reply ask a question at the end?", "to keep the conversation going", ["to make it longer", "because it is a rule"], o="O7", skill=EM, reason="ask a question back"),
       F("Find the mistake. Type the whole sentence correctly: “I look forward to hear from you.”", "I look forward to hearing from you", "", "look forward to + -ing", sk=EM, d="H"),
       F("Write one sentence that answers a question about your school uniform.", "/\\b(wear|uniform|shirt|trousers|skirt|scarf)\\b[\\s\\S]{5,}/i", "At my school, we …", "At my school, we wear a white shirt and dark blue trousers.", sk=EM, d="H",
         ans="At my school, we wear a white shirt and dark blue trousers.")]
BANK_67 = {"r": P67[:7], "p": P67[7:]}

# ================================================================== 6.9 non-fiction (Track 37, light)
T37 = L("Track 37 · Non-fiction: a true story of survival", "You will hear an extract from a non-fiction book about boys who were shipwrecked on an island.", "cup:ge9/track37",
        [{"e": "🏝️", "t": "Island"}, {"e": "🔥", "t": "Fire"}, {"e": "🤝", "t": "Teamwork"}])
L69 = lis([MC("Listen to Track 37. What had the boys built by the time the captain arrived?", "a small community with a garden", ["a boat", "a stone castle"], o="O9", skill=LI, reason="the boys had set up a small commune with a food garden"),
           MC("Listen again. How did Stephen make fire?", "using two sticks", ["with matches", "with a glass bottle"], o="O9", skill=NF, reason="managed to produce a spark using two sticks"),
           MC("Listen again. What did the boys do when they quarrelled?", "went to opposite ends of the island to cool down", ["stopped speaking for ever", "fought"], o="O9", skill=LI, reason="go to opposite ends of the island to cool their tempers")], T37)
P69 = [F("The water ___ risen while they were inside.", "had", "", "past perfect", sk=NF), F("Twelve boys were ___ in the cave.", "trapped", "", "trapped", sk=NF),
       F("Divers carried tanks of ___.", "oxygen", "", "oxygen", sk=NF), F("Type the word: work together.", "cooperate|co-operate", "c…", "cooperate", sk="Vocabulary"),
       W("Write a short non-fiction account (6–8 sentences) of a real event where people worked together to solve a problem (it can be in your town or school). Use numbers and times, one quotation and the past perfect once.",
         [("uses numbers or times", "\\b(\\d+|one|two|three|four|five|six|seven|eight|nine|ten|hundred|thousand|morning|evening|hours|days)\\b"), ("uses a quotation", "['‘’\"“”][\\s\\S]{3,}['‘’\"“”]")],
         "Last October, heavy rain flooded the road outside our school. By eight o'clock, the water had reached the school gate. Teachers carried the youngest pupils across on their backs. Older students made a human chain to pass bags and books to safety. Parents brought dry clothes and hot drinks. 'Nobody told us what to do,' said our head teacher. 'Everyone just helped.' By ten o'clock, all 600 pupils were dry and safe.",
         words=50, sent=(6, 10), sk="Writing", d="VH")]
BANK_69 = {"r": L69 + P69[:4], "p": P69[4:]}

BANK = {"6.1": BANK_61, "6.2": BANK_62, "6.3": BANK_63, "6.4": BANK_64, "6.5": BANK_65, "6.6": BANK_66, "6.7": BANK_67, "6.9": BANK_69}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 9, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "6.1": R("Sports magazine", "Read about a strict football academy and notice passive verbs followed by the infinitive.", "Lesson 6.1 (LB pp. 122–123)", "Are strict rules good for you?",
             [["reputation", "what people think about someone or something"], ["pitch", "a field for playing football"], ["lap", "once round a track or field"], ["improve", "get better"]],
             "As you read, find three rules at the academy.",
             MC("What is the article about?", "the rules at a strict football academy", ["a football match", "a new stadium"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("What are players expected to clean?", "their own boots", ["the pitch", "the classroom"], o="O1", skill=PI, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about punishment?", 4, 5, "Paragraph 4.", o="O1"),
              ev(MC("What time are players supposed to be in bed?", "by ten o'clock", ["by midnight", "by eight o'clock"], o="O1", skill=PI, reason="Paragraph 3."), 3),
              ev(MC("What has improved for Duc?", "his football", ["his maths", "his cooking"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Players are ___ to arrive fifteen minutes before training”. Type one word.", "expected", "", "be expected to", sk=PI),
              F("Paragraph 3: “they are ___ to switch off their phones”. Type one word.", "required", "", "be required to", sk=PI)],
             W2("Read to write: write two sentences about the rules of a club or team you know.", [("uses a passive + infinitive", "\\b(allowed|expected|supposed|required|encouraged) to\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "In my art club, we're expected to clean our brushes after class. We aren't allowed to take paint home.")),
    "6.2": R("Lifestyle magazine", "Read about a family that holds weekly meetings and learn words about organisation.", "Lesson 6.2 (LB pp. 124–125)", "Can a family be run like a team?",
             [["manage", "be in charge of"], ["in charge of", "responsible for"], ["shared", "belonging to everyone"], ["hobby", "something you do for fun"]],
             "As you read, find each person's job.",
             MC("What is the article about?", "a family that organises chores at a weekly meeting", ["a factory", "a cooking show"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("When is the family meeting?", "every Sunday evening", ["every morning", "once a month"], o="O2", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about the family's monthly goal?", 5, 5, "Paragraph 5.", o="O2"),
              ev(MC("What does Lan do?", "plans one family meal a week", ["waters the plants", "takes out the recycling"], o="O2", skill=OR, reason="Paragraph 3."), 3),
              ev(MC("What did Mum do before the meetings?", "almost everything", ["nothing", "only cooking"], o="O2", skill=RD, reason="Paragraph 4.") , 4)],
             [F("Paragraph 2: “The meeting has an ___.” Type one word.", "agenda", "", "agenda", sk=OR),
              F("Paragraph 4: “Now the house is more ___”. Type one word.", "efficient", "", "efficient", sk=OR)],
             W2("Read to write: suggest two jobs for people in your family. Use responsible for or in charge of.", [("uses responsible for / in charge of", "\\b(responsible for|in charge of)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "My brother could be responsible for washing the dishes. I could be in charge of feeding our cat.")),
    "6.3": R("Family blog", "Read a blog about asking for permission and notice reported questions and statements.", "Lesson 6.3 (LB pp. 126–127)", "How do you ask your parents for permission?",
             [["sleepover", "when friends stay the night at your house"], ["borrow", "use something that belongs to someone else"], ["charge", "put electricity into a battery"], ["science fiction", "stories about the future and science"]],
             "As you read, find what Khang asked for each day.",
             MC("What is the blog about?", "a boy asking his parents for permission", ["a school trip", "a film review"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("What did Khang want on Friday?", "a sleepover with two friends", ["a new phone", "to go swimming"], o="O3", skill=RQ, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about the cinema?", 4, 5, "Paragraph 4.", o="O3"),
              ev(MC("What did Khang want to borrow?", "Dad's camera", ["Dad's car", "Mum's phone"], o="O3", skill=RQ, reason="Paragraph 3."), 3),
              ev(MC("What does Khang say about the house rules?", "parents are easy-going if they follow them", ["there are no rules", "they are too strict"], o="O3", skill=RD, reason="Paragraph 5.") , 5)],
             [F("Paragraph 2: “he asked Mum ___ he could invite two friends”. Type one word.", "if", "", "if", sk=RQ),
              F("Paragraph 3: “he asked Dad ___ he could borrow his camera”. Type one word.", "whether", "", "whether", sk=RQ)],
             W2("Read to write: report a question you asked a parent this week and their answer.", [("uses asked if / whether", "\\basked \\w+ (if|whether)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I asked my dad if I could go to the park. He said I could go after lunch.")),
    "6.4": R("Class discussion", "Read students' answers to three dilemmas and notice the third conditional.", "Lesson 6.4 (LB pp. 128–129)", "What would you have done?",
             [["copy", "write the same as someone else, to cheat"], ["accidentally", "not on purpose"], ["unkind", "not nice"], ["speak up", "say what you think"]],
             "As you read, decide what you would have done in each dilemma.",
             MC("What is the text about?", "students discussing three moral dilemmas", ["a maths test", "a football match"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("What did Tuan see?", "his friend copying in a test", ["a lost wallet", "a fight"], o="O4", skill=TC, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about a photo online?", 4, 5, "Paragraph 4.", o="O4"),
              ev(MC("How did Linh break the flowerpot?", "with a football", ["with her bike", "on purpose"], o="O4", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What does Linh wish?", "that she had spoken up sooner", ["that she had won", "that she had moved house"], o="O4", skill=TC, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “If I had been Linh, I would ___ knocked on the door”. Type one word.", "have", "", "would have", sk=TC),
              F("Paragraph 5: “If only I ___ spoken up sooner.” Type one word.", "had", "", "if only + past perfect", sk=TC)],
             W2("Read to write: what would you have done in Dilemma 1? Answer in two sentences.", [("uses would have", "\\bwould(n't| not)? have \\w+"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "If I had been Tuan, I would have spoken to my friend after the test. I wouldn't have told the teacher straight away.")),
    "6.5": R("Student council document", "Read a school charter and learn words about rights and responsibilities.", "Lesson 6.5 (LB pp. 130–131)", "Do rights come with responsibilities?",
             [["survey", "questions asked to many people"], ["calm", "quiet and peaceful"], ["disagree", "have a different opinion"], ["representative", "a person chosen to speak for others"]],
             "As you read, match each right with its responsibility.",
             MC("What is the document?", "a charter of students' rights and responsibilities", ["a school timetable", "a menu"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("What is Right 1?", "to learn in a calm classroom", ["to use phones", "to choose teachers"], o="O5", skill=CZ, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about feeling safe online?", 4, 5, "Paragraph 4.", o="O5"),
              ev(MC("What must students not do when others speak?", "laugh at other people's ideas", ["take notes", "listen"], o="O5", skill=CZ, reason="Paragraph 3."), 3),
              ev(MC("Who is Thao?", "the council president", ["the head teacher", "a parent"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “Every student has the right to be ___.” Type one word.", "heard", "", "the right to", sk=CZ),
              F("Paragraph 5: “students ___ two representatives from each class”. Type one word.", "elect", "", "elect", sk=CZ)],
             W2("Read to write: add one right and its responsibility to the charter.", [("uses right to", "\\bright to\\b"), ("uses a responsibility", "\\b(responsible|responsibility|must|should)\\b")],
                "Right 4: Every student has the right to a clean school. Responsibility: we are responsible for putting litter in the bins.")),
    "6.6": R("Short story", "Read a story about finding a phone and notice the past continuous, past simple and was going to.", "Lesson 6.6 (LB pp. 132–133)", "What would you do with a lost phone?",
             [["comic", "a magazine with picture stories"], ["screen", "the front of a phone"], ["turn round", "move to face the other way"], ["nearly", "almost"]],
             "As you read, find two things Hoa was going to do but didn't.",
             MC("What is the story about?", "a girl who returns a lost phone", ["a girl who loses her bus ticket", "a piano competition"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("What was the weather like?", "rainy", ["sunny", "snowy"], o="O6", skill=PC, reason="Paragraph 1."), 1),
              EVQ("In which paragraph does Hoa chase the girl?", 4, 5, "Paragraph 4.", o="O6"),
              ev(MC("What was Hoa going to do when the phone rang?", "answer it", ["throw it away", "take a photo"], o="O6", skill=PC, reason="Paragraph 2."), 2),
              ev(MC("Where was Hoa going?", "to a piano lesson", ["to school", "home"], o="O6", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “Hoa was ___ on a bench at the bus stop”. Type one word.", "sitting", "", "past continuous", sk=PC),
              F("Paragraph 3: “She was ___ to get on”. Type one word.", "going", "", "was going to", sk=PC)],
             W2("Read to write: write two sentences about something you were going to do last week but didn't.", [("uses was going to", "\\b(was|were) going to \\w+"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I was going to visit my grandparents on Sunday. But my little brother was ill, so we stayed at home.")),
    "6.7": R("Email (model)", "Read a model email reply and notice how it answers questions.", "Lesson 6.7 (LB pp. 134–135)", "How do you reply to an email from abroad?",
             [["flag ceremony", "a school event when the national flag is raised"], ["break", "a short rest between lessons"], ["take turns", "do something one after another"], ["own", "belonging to you"]],
             "As you read, find Lan's answers to Sofia's questions.",
             MC("What is the email about?", "the rules at Lan's school", ["a holiday", "a birthday party"], o="O7", skill=EM, reason="The whole text."),
             [ev(MC("What does Lan wear on Mondays?", "a red scarf", ["a hat", "sports clothes"], o="O7", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph answers the question about phones?", 3, 5, "Paragraph 3.", o="O7"),
              ev(MC("What do students do when the teacher comes in?", "stand up", ["sit down", "clap"], o="O7", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("How does Lan end the email?", "with a question and Best wishes", ["with a joke", "with Yours faithfully"], o="O7", skill=EM, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “___ for your email about your project”. Type one word.", "Thanks", "", "Thanks for", sk=EM),
              F("Paragraph 3: “___ at break we can use them for twenty minutes”. Type one word.", "whereas", "", "whereas", sk=EM)],
             W2("Read to write: write the first two sentences of a reply to an email from a new pen friend.", [("thanks the writer", "\\bthank"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Dear Carlos, Thanks for your email. It was great to hear about your school in Mexico.")),
    "6.9": R("Non-fiction", "Read a true story of a cave rescue and notice how the writer makes real events exciting.", "Lesson 6.9 (LB pp. 138–141)", "How did thousands of people save thirteen lives?",
             [["explore", "travel around a place to learn about it"], ["shelf", "a flat surface, here on rock"], ["pump", "move water with a machine"], ["cheer", "shout because you are happy"]],
             "As you read, underline the numbers and dates.",
             MC("What is the text about?", "the rescue of a football team from a flooded cave", ["a football match", "a holiday in Thailand"], o="O9", skill=RD, reason="The whole text."),
             [ev(MC("Why couldn't the boys get out?", "water had blocked the way out", ["the cave fell in", "they got lost in the forest"], o="O9", skill=NF, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the volunteers?", 3, 5, "Paragraph 3.", o="O9"),
              ev(MC("How did the boys get drinking water?", "from water dripping from the rocks", ["from bottles", "from the river"], o="O9", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("What did one diver ask when they found the boys?", "How many of you?", ["Are you hungry?", "Who is your coach?"], o="O9", skill=NF, reason="Paragraph 4."), 4)],
             [F("Paragraph 1: “the water ___ blocked the way out”. Type one word.", "had", "", "past perfect", sk=NF),
              F("Paragraph 5: “a story not of one hero, but of thousands of people who ___”. Type one word.", "cooperated", "", "cooperate", sk=NF)],
             W2("Read to write: write two sentences explaining why the rescue was successful.", [("explains a reason", "\\b(because|so|cooperated|worked together|helped|volunteers)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "The rescue worked because thousands of people cooperated. Divers, engineers and farmers all helped in different ways.")),
}

STOPS = {
    "6.1": [K("O1", "In the article, what happens to players who break the rules?", "they run extra laps", "they get a detention", "they go home", "extra laps."),
            K("O1", "Which word means “arriving on time”?", "punctual", "strict", "polite", "punctual."),
            K("O1", "After be allowed / expected / supposed we use …", "to + verb", "-ing", "a past participle", "to + verb."),
            K("O1", "We're not ___ to talk in the corridors.", "allowed", "allow", "allowing", "allowed."),
            K("O1", "We're supposed ___ sit up straight.", "to", "for", "at", "to."),
            K("O1", "Students are ___ to talk to visitors.", "encouraged", "encourage", "encouraging", "encouraged."),
            K("O1", "Which sentence is correct?", "We're expected to serve lunch.", "We're expect to serve lunch.", "We're expected serving lunch.", "be expected to.")],
    "6.2": [K("O2", "In the article, who waters the plants?", "Mai", "Bao", "Lan", "Mai."),
            K("O2", "Which word means “a list that shows who does which job”?", "rota", "agenda", "goal", "rota."),
            K("O2", "The noun from 'efficient' is …", "efficiency", "efficientness", "efficienting", "efficiency."),
            K("O2", "Each child has a ___.", "responsibility", "responsible", "respond", "noun."),
            K("O2", "A job you do regularly at home is a ___.", "chore", "goal", "rota", "chore."),
            K("O2", "Comments about how well you did are ___.", "feedback", "agenda", "productivity", "feedback."),
            K("O2", "What was last month's goal?", "one evening a week with no screens", "more pocket money", "a holiday", "no screens.")],
    "6.3": [K("O3", "In the blog, what did Khang want to borrow?", "Dad's camera", "Mum's car", "a bike", "camera."),
            K("O3", "Which word means “being allowed to do something”?", "permission", "rule", "ban", "permission."),
            K("O3", "For yes/no reported questions we use …", "if or whether", "that", "what", "if / whether."),
            K("O3", "'Can I go?' → He asked if he ___ go.", "could", "can", "will", "could."),
            K("O3", "'Where are you?' → She asked where I ___.", "was", "am", "were", "was."),
            K("O3", "'I'll help.' → He said he ___ help.", "would", "will", "shall", "would."),
            K("O3", "Which sentence is correct?", "She asked me where I was going.", "She asked me where was I going.", "She asked me where am I going.", "normal word order.")],
    "6.4": [K("O4", "In the discussion, what did Linh break?", "a flowerpot", "a window", "a phone", "flowerpot."),
            K("O4", "Which word means “a difficult choice”?", "dilemma", "conscience", "regret", "dilemma."),
            K("O4", "The third conditional talks about …", "imagined situations in the past", "real future plans", "habits", "past imagined."),
            K("O4", "If I had seen it, I would ___ told you.", "have", "had", "has", "would have."),
            K("O4", "If she ___ asked, I would have helped.", "had", "has", "would", "past perfect."),
            K("O4", "If only I ___ listened!", "had", "have", "would", "if only + past perfect."),
            K("O4", "Which sentence is correct?", "If I had known, I would have come.", "If I would have known, I would have come.", "If I knew, I would have came.", "third conditional.")],
    "6.5": [K("O5", "In the charter, how often does the council meet the head teacher?", "once a month", "once a year", "every day", "once a month."),
            K("O5", "Which word means “choose someone by voting”?", "elect", "charter", "council", "elect."),
            K("O5", "We say have the right ___ + verb.", "to", "of", "for", "to."),
            K("O5", "We are responsible ___ reporting bullying.", "for", "to", "of", "for."),
            K("O5", "A group chosen to make decisions is a ___.", "council", "counsel", "charter", "council."),
            K("O5", "Treating everyone equally is being ___.", "fair", "fare", "fear", "fair."),
            K("O5", "Which goes with the right to be heard?", "the responsibility to listen", "the right to shout", "no responsibility", "pair.")],
    "6.6": [K("O6", "In the story, what was Hoa reading?", "a comic", "a newspaper", "a text message", "comic."),
            K("O6", "Which word means “happy because a worry has gone”?", "relieved", "cancelled", "noticed", "relieved."),
            K("O6", "was going to shows …", "a past plan that didn't happen", "a future plan", "a habit", "past plan."),
            K("O6", "I ___ waiting when I saw a phone.", "was", "were", "am", "was."),
            K("O6", "While we were talking, the bus ___.", "arrived", "was arriving", "arrives", "past simple."),
            K("O6", "I was going to ___ you, but I forgot.", "call", "calling", "called", "base verb."),
            K("O6", "What did Hoa's teacher say?", "That was the right decision.", "You're late!", "Go home.", "right decision.")],
    "6.7": [K("O7", "In the model email, what does Lan attach?", "a photo", "a video", "a map", "photo."),
            K("O7", "Which word means “answer a message”?", "reply", "attach", "compare", "reply."),
            K("O7", "A good email reply ends with …", "a question and a friendly closing", "a list of rules", "nothing", "question + closing."),
            K("O7", "___ for your email.", "Thanks", "Thank", "Thanking", "Thanks."),
            K("O7", "I look forward to ___ from you.", "hearing", "hear", "heard", "-ing."),
            K("O7", "We wear blue, ___ they wear green.", "whereas", "furthermore", "because", "whereas."),
            K("O7", "Which is a good informal closing?", "Best wishes", "Yours faithfully", "To whom it may concern", "Best wishes.")],
    "6.9": [K("O9", "In the text, how many people were trapped?", "thirteen", "twelve", "twenty", "thirteen."),
            K("O9", "Which word means “unable to escape”?", "trapped", "rescued", "cooperated", "trapped."),
            K("O9", "Non-fiction writers make events exciting with …", "numbers, quotations and short sentences", "made-up dragons", "song lyrics", "techniques."),
            K("O9", "The water ___ risen while they were inside.", "had", "has", "have", "past perfect."),
            K("O9", "Divers carried tanks of ___.", "oxygen", "water", "food", "oxygen."),
            K("O9", "How did farmers help?", "they let their fields flood", "they dug a tunnel", "they swam in", "fields."),
            K("O9", "What is the main message?", "people cooperated", "one hero saved everyone", "caves are fun", "cooperation.")],
}

# ------------------------------------------------------------------ Unit Test
T33t = L("Track 33 · The strictest school", "Students describe the rules at a very strict school.", "cup:ge9/track33", [{"e": "🏫", "t": "School"}, {"e": "🚶", "t": "Corridors"}])
T35t = L("Track 35 · Asking for permission", "Two teenagers ask their parents for permission.", "cup:ge9/track35", [{"e": "📺", "t": "Football"}, {"e": "🏓", "t": "Table tennis"}])
T34t = L("Track 34 · House rules", "Two friends compare their family rules.", "cup:ge9/track34", [{"e": "🏠", "t": "Home"}, {"e": "📵", "t": "No phones"}])
T36t = L("Track 36 · What would you have done?", "People discuss three dilemmas.", "cup:ge9/track36", [{"e": "💵", "t": "Money"}, {"e": "🧾", "t": "A bill"}])
LA1 = [MC("What are students encouraged to do?", "make conversation and talk to visitors", ["play sport every day", "sing at lunch"], reason="we're encouraged to make conversation and talk to visitors"),
       MC("What is down the middle of the corridor?", "a line", ["a carpet", "a screen"], reason="there's a line down the middle of the corridor"),
       MC("What happens if you get a detention?", "you stay behind after school and do extra work", ["you go home early", "you clean the kitchen"], reason="You have to stay behind after school and do extra work."),
       C("Complete the summary. (2 marks)", "Students are expected to have everything they need for the lesson, such as a {0}. They have to wear the correct school {1}.", ["pen|pencil|ruler", "uniform"], "", "pen / uniform", sk=LI)]
LA2 = [MC("Why does Alisha want to stay up later?", "to watch the women's cup final", ["to finish a book", "to see a film"], reason="It's the women's cup final."),
       MC("What must Alisha do first?", "all her homework", ["tidy her room", "walk the dog"], reason="you will have to do all your homework first"),
       MC("Where is Raheem going to play table tennis?", "at Ali's house", ["at school", "at the park"], reason="Ali's house."),
       C("Complete the summary. (2 marks)", "Alisha can make pizza, but she has to clean the {0} afterwards. Raheem is going at around half past {1}.", ["kitchen", "ten"], "", "kitchen / ten", sk=LI)]
LB1 = [MC("What does Alisha say her family has at mealtimes?", "a ban on phones", ["music", "a TV on"], reason="we have a ban on phones at the table too"),
       MC("What happens if Raheem's parents think he is using screens too much?", "they suggest doing something else", ["they take his phone", "they give him a detention"], reason="they suggest doing something else"),
       MC("Does Alisha have to make her bed?", "yes", ["no", "only at weekends"], reason="We have to do that."),
       C("Complete the summary. (2 marks)", "Alisha's family also has rules about turning {0} and computers off. She has to ask her parents if she wants to stay up {1}.", ["lights", "late"], "", "lights / late", sk=LI)]
LB2 = [MC("What would the man have asked someone he saw?", "if they'd lost any money", ["for directions", "for their name"], reason="I would have asked them if they'd lost any money."),
       MC("What does the woman think she would have tried to do in Rona's dilemma?", "persuade the friend to tell someone", ["keep the secret for ever", "tell everyone"], reason="tried to persuade the friend to tell someone"),
       MC("What would the man have done in Bella's dilemma?", "phoned the café", ["gone to the police", "forgotten about it"], reason="I would have phoned the café and told them what had happened."),
       C("Complete the summary. (2 marks)", "In Bella's dilemma, the waitress had made a {0}. The woman thinks Bella could have told the {1}.", ["mistake", "manager"], "", "mistake / manager", sk=LI)]
TXA = """The Phone-Free School
Last year, a secondary school in Can Tho made a surprising decision: students would not be allowed to use phones at any time during the school day.
Every morning, students are required to put their phones in a locked box by the gate. They get them back at 4.30 p.m.
At first, many students were angry. 'I thought I would be bored at break,' says Thanh, 14. 'But now we play football and talk to each other.'
After six months, teachers noticed that students were concentrating better, and fewer students were sent to detention. However, some parents complained that they couldn't contact their children during the day, so the school set up a phone in the office for emergencies."""
TXB = """The Youngest Judge
Every Friday afternoon, a group of students at a school in Quang Ninh meet in the library. They are the members of the school's 'peace court'.
When two students have an argument, they can ask the court for help. The members listen to both sides and then suggest a solution. They are not allowed to give punishments.
Mai, 13, is the youngest member. 'At first I was nervous,' she says. 'But I've learned that most arguments start because people don't listen to each other.'
Since the court started two years ago, the number of fights at the school has fallen by half. If the students hadn't set it up, says the head teacher, 'we would have had many more problems.'"""
RA = [MC("Where is the school?", "in Can Tho", ["in Hanoi", "in Hue"], reason="a secondary school in Can Tho"),
      MC("Where do students put their phones?", "in a locked box by the gate", ["in their bags", "in the classroom"], reason="put their phones in a locked box by the gate"),
      MC("When do students get their phones back?", "at 4.30 p.m.", ["at lunchtime", "the next day"], reason="They get them back at 4.30 p.m."),
      MC("What do students do at break now?", "play football and talk", ["sleep", "do homework"], reason="now we play football and talk to each other"),
      MC("What did the school set up for emergencies?", "a phone in the office", ["a new app", "a second box"], reason="a phone in the office for emergencies"),
      F("In paragraph 4, which word means 'said they were unhappy about something'? Type it.", "complained", "", "complained", sk=RD),
      C("Evidence (2 marks): were all students happy at first? Type yes or no, then copy the words that show it.", EV, ["no", "/at first, many students were angry/i || At first, many students were angry"], "", "no – “At first, many students were angry”.", sk=RD),
      C("Evidence (2 marks): did the rule help students concentrate? Type yes or no, then copy the words that show it.", EV, ["yes", "/students were concentrating better/i || students were concentrating better"], "", "yes – “students were concentrating better”.", sk=RD)]
RB = [MC("When does the peace court meet?", "every Friday afternoon", ["every morning", "once a month"], reason="Every Friday afternoon"),
      MC("Who can ask the court for help?", "two students who have an argument", ["teachers", "parents"], reason="When two students have an argument"),
      MC("What are court members not allowed to do?", "give punishments", ["listen", "suggest solutions"], reason="They are not allowed to give punishments."),
      MC("What has Mai learned?", "most arguments start because people don't listen", ["judges are always right", "arguments are fun"], reason="most arguments start because people don't listen to each other"),
      MC("What has happened to the number of fights?", "it has fallen by half", ["it has doubled", "it is the same"], reason="has fallen by half"),
      F("In paragraph 2, which word means 'a way of solving a problem'? Type it.", "solution", "", "solution", sk=RD),
      C("Evidence (2 marks): was Mai confident at the beginning? Type yes or no, then copy the words that show it.", EV, ["no", "/at first i was nervous/i || At first I was nervous"], "", "no – “At first I was nervous”.", sk=RD),
      C("Evidence (2 marks): does the head teacher think the court has helped? Type yes or no, then copy the words that show it.", EV, ["yes", "/we would have had many more problems/i || we would have had many more problems"], "", "yes – “we would have had many more problems”.", sk=RD)]
GA = [F("Use of English: We're not ___ to use phones in class.", "allowed", "", "allowed", sk=PI), F("Use of English: 'Can I go?' → He asked if he ___ go.", "could", "", "could", sk=RQ),
      F("Use of English: If I had known, I would ___ helped.", "have", "", "have", sk=TC), F("Use of English: I was ___ to call you, but I forgot.", "going", "", "going", sk=PC),
      F("Use of English: We are responsible ___ keeping the school clean.", "for", "", "for", sk=CZ), F("Use of English: A list showing who does which job is a ___.", "rota", "", "rota", sk=OR),
      F("Use of English: I look forward to ___ from you. (hear)", "hearing", "", "hearing", sk=EM), F("Use of English: The water ___ blocked the way out.", "had", "", "had", sk=NF),
      F("Use of English: If only I ___ listened!", "had", "", "had", sk=TC),
      MC("Use of English: Choose the correct sentence.", "She asked me where I was going.", ["She asked me where was I going.", "She asked me where am I going."], reason="normal word order")]
GB = [F("Use of English: We're expected ___ arrive on time.", "to", "", "to", sk=PI), F("Use of English: 'Is it fair?' → She asked ___ it was fair.", "whether|if", "", "whether", sk=RQ),
      F("Use of English: If she ___ asked, I would have helped.", "had", "", "had", sk=TC), F("Use of English: While I ___ walking home, it started to rain.", "was", "", "was", sk=PC),
      F("Use of English: Every student has the right ___ be heard.", "to", "", "to", sk=CZ), F("Use of English: Comments about how well you did are ___.", "feedback", "", "feedback", sk=OR),
      F("Use of English: ___ for your email.", "Thanks", "", "Thanks", sk=EM), F("Use of English: Thousands of people ___ to rescue the boys.", "cooperated|worked together", "", "cooperated", sk=NF),
      F("Use of English: We're supposed ___ wear a uniform.", "to", "", "to", sk=PI),
      MC("Use of English: Choose the correct sentence.", "If I had seen it, I would have told you.", ["If I would have seen it, I would have told you.", "If I saw it, I would have told you."], reason="third conditional")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about a rule at your school. Use be (not) allowed to, expected to or supposed to.",
            [("uses a passive + infinitive", "\\b(allowed|expected|supposed|required) to\\b"), ("adds detail", "\\b\\w+\\b[\\s\\S]{15,}")],
            "We're not allowed to bring snacks into the library.", words=6, sent=(1, 1), o="O1", hint="We're (not) allowed to …")
    q28 = W("Q28 (2 marks). Write TWO sentences: one reported question and one third conditional sentence.",
            [("reported question", "\\basked (me |him |her |them )?(if|whether|what|where|when|why|how)\\b"), ("third conditional", "\\bif \\w+ (had|'d|hadn't) \\w+[\\s\\S]*would(n't| not)? have\\b")],
            "My teacher asked me why I was late. If I had left home earlier, I wouldn't have missed the bus.", words=14, sent=(2, 2), o="O4", hint="He asked if … · If I had …, I would have …")
    q29 = W("Q29 (6 marks). Write an email (100–120 words) to a student in another country who asked about rules at your school and at home. Thank them, answer their questions, use paragraphs and ask a question at the end.",
            [("Content: school rules", "\\b(school|uniform|lesson|class|teacher)\\b"), ("Content: home rules", "\\b(home|parents|house|bedtime|chores|family)\\b"),
             ("Organisation: greeting and thanks", "^\\s*(dear|hi|hello)\\b[\\s\\S]{0,80}\\bthank"), ("Organisation: closing", "\\b(best wishes|regards|love|see you|look forward)\\b"),
             ("Language: rule phrases", "\\b(allowed to|expected to|supposed to|have to|must)\\b"), ("Language: linking", "\\b(whereas|in addition|however|also|but)\\b")],
            "Dear Ana, Thanks for your email. I'm happy to tell you about the rules in my life! At school, we're expected to wear a white shirt and blue trousers. We aren't allowed to use phones in lessons, but we can use them at lunch. In addition, we're supposed to stand up when the teacher comes in. At home, my parents are quite easy-going. However, I have to finish my homework before I watch TV, and I'm not allowed to stay up after ten on school nights. I also have to help with the washing-up. What about you? Are your parents strict? I look forward to hearing from you. Best wishes, Minh",
            words=90, sent=(6, 16), o="O7", hint="Thanks for … · We're expected to … · In addition … · What about you?")
    return [q27, q28, q29]


TESTS = {6: (paper((T33t, LA1), (T35t, LA2), TXA, RA, GA, writing_set()), paper((T34t, LB1), (T36t, LB2), TXB, RB, GB, writing_set()))}
