# -*- coding: utf-8 -*-
"""Camday ESL Stage 8 · Unit 8 Storytelling: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE8 recordings (Tracks 53–60); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

PA, SU, PC, PN, SS, RQ = "Present perfect with ever, never, already, just, still and yet", "Summarising with key words", "The present perfect continuous", "Preposition + noun", "Writing a summary of a story", "Reported questions with ask and wonder"
OE, RH = "Linking phrases in an opinion essay", "Repetition and humour in storytelling"

# ================================================================== 8.1 present perfect + adverbs (Track 54)
T54 = L("Track 54 · Books we've enjoyed", "Four students talk about books they have enjoyed.", "cup:ge8/track54",
        [{"e": "🕵️", "t": "Spy story"}, {"e": "👻", "t": "Horror"}, {"e": "🚀", "t": "Science fiction"}])
L81 = lis([MC("Listen to Track 54. Why does the first student like the Alice Steele stories?", "they're exciting and the plots aren't too complicated", ["they're very long", "they're true stories"], o="O1", skill=LI, reason="They're very exciting. The plots aren't too complicated"),
           MC("Listen again. Who is Alice Steele?", "a teenage spy", ["a teacher", "a detective's mother"], o="O1", skill=LI, reason="a teenage girl called Alice. She's a spy"),
           MC("Listen again. Where is The Monster in the Deep set?", "in Scotland", ["in China", "on another planet"], o="O1", skill=LI, reason="it's set in Scotland"),
           MC("Listen again. What kind of stories does the third student usually prefer?", "real-life stories", ["horror stories", "spy stories"], o="O1", skill=LI, reason="I don't usually read historical fiction; I prefer real-life stories"),
           MC("Listen again. What has the fourth student just read about?", "two boys who build their own spaceship", ["a girl who becomes a spy", "a monster in a lake"], o="O1", skill=PA, reason="I've just read a book called The Amazing Trip to Planet Orb … about two boys who build their own spaceship")], T54)
P81 = [F("Example: Have you ever read a book twice?\nNow you: I've ___ read a book so quickly. (not at any time)", "never", "", "never", sk=PA),
       F("I've ___ started reading it again. (sooner than expected)", "already", "", "already", sk=PA), F("I've ___ finished the last chapter. (a moment ago)", "just", "", "just", sk=PA),
       F("I ___ haven't finished it. (it's taking a long time)", "still", "", "still", sk=PA), F("I haven't finished it ___.", "yet", "", "yet", sk=PA),
       F("Has she read it ___?", "yet", "", "yet in questions", sk=PA),
       F("Type the word: the events that happen in a story.", "plot|the plot", "p…", "plot", sk="Vocabulary"),
       # Practice
       F("Have you ___ been to a book festival?", "ever", "", "ever", sk=PA), F("We've ___ talked about the ending. (a moment ago)", "just", "", "just", sk=PA),
       F("He ___ hasn't returned my book!", "still", "", "still", sk=PA),
       F("Find the mistake. Type the whole sentence correctly: “I haven't yet finished it.”", "I haven't finished it yet|I have not finished it yet", "", "yet at the end", sk=PA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I've finished already it.”", "I've already finished it|I have already finished it", "", "already after have", sk=PA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Have you read ever this book?”", "Have you ever read this book?|Have you ever read this book", "", "ever before the past participle", sk=PA, d="H"),
       F("Type the word: easy to guess.", "predictable", "p…", "predictable", sk="Vocabulary"),
       F("Type the word: so exciting that you can't stop reading.", "gripping", "g…", "gripping", sk="Vocabulary"),
       C("Complete the chat.", "A: Have you {0} read 'The Lantern Thief'? B: Yes! I've {1} finished it – ten minutes ago! A: I {2} haven't started it. B: Don't worry, you haven't missed the book club {3}.",
         ["ever", "just", "still", "yet"], "present perfect adverbs", "ever / just / still / yet", sk=PA, d="H"),
       F("Practice: I've ___ seen that film. Let's watch something else. (sooner than expected)", "already", "", "already", sk=PA),
       # Advanced
       F("Write one question about books with 'Have you ever …?'", "/^have you ever \\w+(ed|en|n|t|ne)\\b[\\s\\S]*\\?$/i", "Have you ever read …?", "Have you ever read a book in English?", sk=PA, d="H",
         ans="Have you ever read a book in English?"),
       F("Write one sentence about something you haven't done yet this week.", "/\\bhaven'?t\\b[\\s\\S]*\\byet\\b/i", "I haven't … yet.", "I haven't finished my science project yet.", sk=PA, d="H",
         ans="I haven't finished my science project yet."),
       W("Write 3–4 sentences about a book or story you have read recently. Use at least three of: ever, never, already, just, still, yet.",
         [("uses the present perfect", "\\b(have|has|'ve|'s|haven't|hasn't)\\b[\\s\\S]*\\b\\w+(ed|en|n|t)\\b"),
          ("uses three adverbs", "(\\b(ever|never|already|just|still|yet)\\b[\\s\\S]*){3}")],
         "I've just finished a book called 'The Lantern Thief'. I've never read a historical story so quickly. My friend still hasn't started it, but I've already told her she'll love it.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: Have you finished your homework ___?", "yet", "", "yet", sk=PA),
       F("Review: I've ___ met a famous writer. (not at any time)", "never", "", "never", sk=PA),
       MC("Review: which sentence is correct?", "I haven't read it yet.", ["I haven't yet read it yet.", "I didn't read it yet already."], o="O1", skill=PA, reason="yet at the end."),
       ]
BANK_81 = {"r": L81[:2] + P81[0:5], "p": L81[2:] + P81[5:16], "a": P81[16:19], "m": P81[19:]}

# ================================================================== 8.2 storytelling traditions (light, reading)
P82 = [F("To ___ a text, give the main points in a few words.", "summarise|summarize", "", "summarise", sk=SU), F("Leave ___ small details and examples.", "out", "", "leave out", sk=SU),
       F("A ___ is a short story with animals that teaches a lesson.", "fable", "", "fable", sk=SU), F("Type the word: a person who tells stories.", "storyteller|a storyteller", "s…", "storyteller", sk="Vocabulary"),
       MC("Which is the best summary of paragraph 1?", "Every culture has old stories that entertain and teach.", ["Griots play instruments.", "Children like bedtime stories."], o="O2", skill=SU, reason="the main point only"),
       MC("What should you leave out of a summary?", "small details and examples", ["the main idea", "the topic"], o="O2", skill=SU, reason="leave out details"),
       F("Find the mistake. Type the whole sentence correctly: “A summary is longer than the text.”", "A summary is shorter than the text", "", "shorter", sk=SU, d="H"),
       F("Summarise the article in one sentence.", "/\\b(stor(y|ies)|tale|legend)\\b[\\s\\S]*\\b(culture|world|countr|people|still|told|teach|entertain)/i", "All over the world, …", "All over the world, people have always told stories to entertain and teach, and they still do today.", sk=SU, d="H",
         ans="All over the world, people have always told stories to entertain and teach, and they still do today.")]
BANK_82 = {"r": P82[:7], "p": P82[7:]}

# ================================================================== 8.3 present perfect continuous (Track 56)
T56 = L("Track 56 · Our favourite childhood stories", "Nadya, Yousef and Amira talk about the stories they loved as children.", "cup:ge8/track56",
        [{"e": "🌲", "t": "Dark forest"}, {"e": "🪔", "t": "Magic lamp"}, {"e": "🐻", "t": "Three bears"}])
L83 = lis([MC("Listen to Track 56. What kind of stories did Yousef like?", "a little bit scary and not too predictable", ["funny stories about school", "true stories"], o="O3", skill=LI, reason="I liked stories that were a little bit scary and not too predictable."),
           MC("Listen again. Why did Yousef know his favourite story by heart?", "his parents read it to him every night", ["he wrote it himself", "he read it at school"], o="O3", skill=LI, reason="I used to make my parents read the story to me every night. In the end, I knew it by heart"),
           MC("Listen again. What has Amira been doing recently?", "reading the story to her younger brother", ["writing a new story", "watching the film"], o="O3", skill=PC, reason="I've been reading it to my younger brother recently"),
           MC("Listen again. What does a boy find in Amira's favourite story?", "a magic lamp", ["a golden key", "a talking horse"], o="O3", skill=LI, reason="it's about a boy who finds a magic lamp"),
           MC("Listen again. Which words does Nadya still remember?", "Who's been sleeping in my bed?", ["Once upon a time", "The end"], o="O3", skill=PC, reason="'Who's been sleeping in my bed?'")], T56)
P83 = [F("Example: I've been reading the story to my brother.\nNow you: We've been ___ about our favourite books. (talk)", "talking", "", "been + -ing", sk=PC),
       F("Who's been ___ in my chair? (sit)", "sitting", "", "sitting", sk=PC), F("How long ___ you been learning English?", "have", "", "have you been", sk=PC),
       F("She ___ been practising the piano all morning.", "has", "", "has been", sk=PC), F("They've been ___ for an hour. (wait)", "waiting", "", "been waiting", sk=PC),
       F("I've been ___ about this all week. (think)", "thinking", "", "been thinking", sk=PC),
       F("Type the words: from memory, without looking. (two words)", "by heart", "b… h…", "by heart", sk="Vocabulary"),
       # Practice
       F("It ___ been raining since lunchtime.", "has", "", "it has been", sk=PC), F("Your eyes are red. Have you been ___? (cry)", "crying", "", "been crying", sk=PC),
       F("I'm tired because I've been ___ all day. (study)", "studying", "", "been studying", sk=PC),
       F("Find the mistake. Type the whole sentence correctly: “I've been read this book all week.”", "I've been reading this book all week|I have been reading this book all week", "", "been reading", sk=PC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She have been waiting for an hour.”", "She has been waiting for an hour", "", "she has", sk=PC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “How long are you learning English?”", "How long have you been learning English?|How long have you been learning English", "", "have you been", sk=PC, d="H"),
       F("Type the word: a picture in a book.", "illustration|an illustration", "i…", "illustration", sk="Vocabulary"),
       F("Type the word: very interesting.", "fascinating", "f…", "fascinating", sk="Vocabulary"),
       C("Complete the message.", "Hi Lan! I {0} (read) a great book this week. My little brother {1} (ask) me to read it to him every night, so we {2} (go) to bed late. Mum says we {3} (talk) too much!",
         ["have been reading|'ve been reading", "has been asking|'s been asking", "have been going|'ve been going", "have been talking|'ve been talking"], "present perfect continuous", "have been reading / has been asking / have been going / have been talking", sk=PC, d="H"),
       F("Practice: We've ___ playing football since three o'clock. (be)", "been", "", "have been", sk=PC),
       # Advanced
       F("Write one sentence about something you have been doing recently.", "/\\b(have|has|'ve|'s) been \\w+ing\\b/i", "Recently, I've been …ing …", "Recently, I've been learning to play the guitar.", sk=PC, d="H",
         ans="Recently, I've been learning to play the guitar."),
       F("Ask a question with 'How long have you been …?'", "/^how long have you been \\w+ing\\b[\\s\\S]*\\?$/i", "How long have you been …?", "How long have you been reading that book?", sk=PC, d="H",
         ans="How long have you been reading that book?"),
       W("Describe your favourite childhood story (3–4 sentences) and say what you have been doing with books or stories recently. Use the present perfect continuous at least twice.",
         [("uses the present perfect continuous", "\\b(have|has|'ve|'s) been \\w+ing\\b"), ("uses it twice", "(\\b(have|has|'ve|'s) been \\w+ing\\b[\\s\\S]*){2}")],
         "My favourite childhood story was 'The Legend of the Watermelon'. My grandfather told it to me many times. Recently, I've been reading it to my little sister, and she's been drawing pictures of the island.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I've ___ waiting for you! (be)", "been", "", "have been", sk=PC),
       F("Review: How long has he been ___ here? (live)", "living", "", "been living", sk=PC),
       MC("Review: which sentence is correct?", "We've been talking for an hour.", ["We've talking for an hour.", "We've been talk for an hour."], o="O3", skill=PC, reason="have been + -ing."),
       ]
BANK_83 = {"r": L83[:2] + P83[0:5], "p": L83[2:] + P83[5:16], "a": P83[16:19], "m": P83[19:]}

# ================================================================== 8.4 preposition + noun (Track 57)
T57 = L("Track 57 · A walk in the park", "Listen to a short story about a brother and sister who go to the park.", "cup:ge8/track57",
        [{"e": "🏀", "t": "Basketball"}, {"e": "🐈‍⬛", "t": "Black cat"}, {"e": "🌳", "t": "Park"}])
L84 = lis([MC("Listen to Track 57. When does the story take place?", "on a cold, grey day in January", ["on a hot day in August", "on a rainy morning in May"], o="O4", skill=PN, reason="It was a cold, grey day in January."),
           MC("Listen again. What time did they decide to go to the park?", "at about 4 o'clock", ["at midday", "at 8 o'clock"], o="O4", skill=PN, reason="At about 4 o'clock, we decided to go to the park."),
           MC("Listen again. What was sitting on a wall in the street?", "a black cat with yellow eyes", ["a dog", "a big bird"], o="O4", skill=PN, reason="one black cat which was sitting on a wall. Its yellow eyes followed us"),
           MC("Listen again. What did the two people who came running ask?", "if they had seen anything unusual", ["where the park was", "what time it was"], o="O4", skill=LI, reason="'Have you seen … anything unusual?' one of them asked anxiously."),
           MC("Listen again. What had escaped from the zoo?", "a black panther", ["a monkey", "a bear"], o="O4", skill=LI, reason="looking for a black panther which had escaped")], T57)
P84 = [F("Example: At six o'clock, we went to the market.\nNow you: It happened ___ January.", "in", "", "in + month", sk=PN),
       F("We walked ___ the river. (beside it, from one end)", "along", "", "along", sk=PN), F("We ran ___ the lights. (in the direction of)", "towards", "", "towards", sk=PN),
       F("A man ___ a red hat was selling lanterns.", "with", "", "with", sk=PN), F("___ the holidays, the market is very busy.", "During", "", "during", sk=PN),
       F("She was standing ___ the bridge.", "on", "", "on the bridge", sk=PN),
       F("Type the word: quickly. (adverb)", "swiftly", "s…", "swiftly", sk="Vocabulary"),
       # Practice
       F("We could hear music ___ the distance.", "in", "", "in the distance", sk=PN), F("The cat ___ yellow eyes watched us.", "with", "", "with", sk=PN),
       F("We'll meet ___ Saturday morning.", "on", "", "on + day", sk=PN),
       F("Find the mistake. Type the whole sentence correctly: “We met at Monday.”", "We met on Monday", "", "on + day", sk=PN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “A girl of long hair was singing.”", "A girl with long hair was singing", "", "with = has", sk=PN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “While the holidays, we visited Hue.”", "During the holidays, we visited Hue|During the holidays we visited Hue", "", "during + noun", sk=PN, d="H"),
       F("Type the word: come closer.", "approach", "a…", "approach", sk="Vocabulary"),
       F("Type the word: empty, with no people.", "deserted", "d…", "deserted", sk="Vocabulary"),
       C("Complete the story.", "It was a cold night {0} December. {1} about nine o'clock, we walked {2} the beach. Suddenly, a boy {3} a torch ran towards us.",
         ["in", "At", "along", "with"], "preposition + noun", "in / At / along / with", sk=PN, d="H"),
       F("Practice: The dog ran ___ the road. (from one side to the other)", "across", "", "across", sk=PN),
       # Advanced
       F("Write the first sentence of a story with a time and a place.", "/\\b(in|at|on|during)\\b[\\s\\S]*\\b(in|at|on|along|by|near)\\b/i", "It was … in …, and we were at …", "It was a rainy evening in October, and we were at the bus station.", sk=PN, d="H",
         ans="It was a rainy evening in October, and we were at the bus station."),
       F("Describe a person in your story with 'with'.", "/\\b(a|an|the) (man|woman|boy|girl|person|child|stranger)\\b[\\s\\S]*\\bwith\\b/i", "A woman with …", "A woman with a green umbrella stood by the door.", sk=PN, d="H",
         ans="A woman with a green umbrella stood by the door."),
       W("Write the beginning of a short story (3–4 sentences). Use prepositions for time, place, direction and possession.",
         [("time", "\\b(in (january|february|march|april|may|june|july|august|september|october|november|december|the morning|the evening)|at \\w+ o'clock|on \\w+day|during)\\b"),
          ("direction", "\\b(along|towards|across|into|through|past)\\b"), ("possession", "\\bwith (a|an|the|long|short|\\w+)\\b")],
         "It was a hot afternoon in July. At about three o'clock, I was walking along the beach towards the old lighthouse. Suddenly, I saw an old man with a long white beard.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: The shop opens ___ eight o'clock.", "at", "", "at + time", sk=PN),
       F("Review: We walked ___ the park. (in the direction of)", "towards", "", "towards", sk=PN),
       MC("Review: which sentence is correct?", "A girl with a red bag ran along the path.", ["A girl of a red bag ran along the path.", "A girl with a red bag ran during the path."], o="O4", skill=PN, reason="with = has; along = direction."),
       ]
BANK_84 = {"r": L84[:2] + P84[0:5], "p": L84[2:] + P84[5:16], "a": P84[16:19], "m": P84[19:]}

# ================================================================== 8.5 summary of a legend (light, reading)
P85 = [F("A summary tells the main ___ in order.", "events", "", "main events", sk=SS), F("Mai An Tiem ___ sent to a desert island.", "was", "", "was sent", sk=SS),
       F("He ___ watermelons and became rich. (grow)", "grew", "", "grew", sk=SS), F("Type the word: not showing thanks.", "ungrateful", "u…", "ungrateful", sk="Vocabulary"),
       MC("Which sentence belongs in a summary of the legend?", "Mai An Tiem grew watermelons on the island.", ["'Look, Father!' he said happily.", "The seeds were black and small."], o="O5", skill=SS, reason="a main event"),
       MC("What is the lesson of the legend?", "hard work brings success", ["kings are always right", "islands are dangerous"], o="O5", skill=RD, reason="Mai An Tiem had been right about hard work"),
       F("Find the mistake. Type the whole sentence correctly: “He growed watermelons.”", "He grew watermelons", "", "grew", sk=SS, d="H"),
       F("Write a one-sentence summary of the legend.", "/\\b(mai an tiem|he)\\b[\\s\\S]*\\b(island)\\b[\\s\\S]*\\b(watermelon|melon)/i", "Mai An Tiem was sent to … where he …", "Mai An Tiem was sent to a desert island, where he grew watermelons, became rich and was forgiven by the king.", sk=SS, d="H",
         ans="Mai An Tiem was sent to a desert island, where he grew watermelons, became rich and was forgiven by the king.")]
BANK_85 = {"r": P85[:7], "p": P85[7:]}

# ================================================================== 8.6 reported questions (Track 58)
T58 = L("Track 58 · A classic tale continues", "Listen to the second half of a famous tale about a boy, a magic lamp and a sorcerer.", "cup:ge8/track58",
        [{"e": "🪔", "t": "Lamp"}, {"e": "🏰", "t": "Palace"}, {"e": "🧙", "t": "Sorcerer"}])
L86 = lis([MC("Listen to Track 58. What happened when Aladdin's mother rubbed the lamp?", "a genie appeared", ["the lamp broke", "it became gold"], o="O6", skill=LI, reason="His mother began to rub the lamp when suddenly a genie appeared."),
           MC("Listen again. What did Aladdin ask the genie for first?", "something to eat", ["a palace", "gold"], o="O6", skill=RQ, reason="Can you bring us some good things to eat?"),
           MC("Listen again. What did the sorcerer wonder?", "what had happened to the lamp", ["where Aladdin's mother lived", "if the sultan was rich"], o="O6", skill=RQ, reason="I wonder what's happened to that lamp"),
           MC("Listen again. What did the sorcerer shout in the streets?", "New lamps for old!", ["Gold for sale!", "Magic rings here!"], o="O6", skill=LI, reason="New lamps for old, new lamps for old!"),
           MC("Listen again. How many days did Aladdin ask the sultan for?", "forty", ["four", "fourteen"], o="O6", skill=LI, reason="give me forty days and you will have your daughter back")], T58)
P86 = [F("Example: 'Where is my daughter?' → The sultan asked where his daughter was.\nNow you: 'Has anyone seen the lamp?' → He asked ___ anyone had seen the lamp.", "if|whether", "", "if", sk=RQ),
       F("'What has happened?' → He wondered what ___ happened.", "had", "", "had happened", sk=RQ), F("'Can we exchange it?' → She wondered if they ___ exchange it.", "could", "", "could", sk=RQ),
       F("'Did you take it?' → He asked if I ___ taken it.", "had", "", "had taken", sk=RQ), F("He asked where she ___ gone.", "had", "", "had gone", sk=RQ),
       F("'Why are you sad?' → He asked her why she ___ sad.", "was", "", "was", sk=RQ),
       F("Type the word: a magic spirit that grants wishes.", "genie|a genie", "g…", "genie", sk="Vocabulary"),
       # Practice
       F("She ___ if the old lamp was valuable. (thought about the question)", "wondered", "", "wondered", sk=RQ), F("'Are you hungry?' → She asked if I ___ hungry.", "was", "", "was", sk=RQ),
       F("'Where did you find it?' → He asked where I ___ found it.", "had", "", "had found", sk=RQ),
       F("Find the mistake. Type the whole sentence correctly: “He asked where was the lamp.”", "He asked where the lamp was", "", "statement word order", sk=RQ, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She wondered if they can exchange it.”", "She wondered if they could exchange it", "", "can → could", sk=RQ, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He asked me did I see it.”", "He asked me if I had seen it|He asked me if I saw it", "", "asked if", sk=RQ, d="H"),
       F("Type the word: gold, jewels and other valuable things.", "treasure", "t…", "treasure", sk="Vocabulary"),
       F("Type the word: a man with evil magic powers.", "sorcerer|a sorcerer", "s…", "sorcerer", sk="Vocabulary"),
       C("Report the questions.", "'Where is the jar?' → Ba asked where the jar {0}. 'Has anyone taken it?' → He wondered {1} anyone had taken it. 'Did I say too much?' → She wondered if she {2} said too much. 'Can you forgive me?' → The neighbour asked if Ba {3} forgive him.",
         ["was", "if|whether", "had", "could"], "reported questions", "was / if / had / could", sk=RQ, d="H"),
       F("Practice: 'Who has eaten my cake?' → She wondered who ___ eaten her cake.", "had", "", "had eaten", sk=RQ),
       # Advanced
       F("Report this: 'What have you done with the lamp?' Start: The sultan asked Aladdin …", "/^the sultan asked aladdin what he had done with the lamp\\.?$/i", "The sultan asked Aladdin what he had …", "The sultan asked Aladdin what he had done with the lamp.", sk=RQ, d="H",
         ans="The sultan asked Aladdin what he had done with the lamp."),
       F("Write one sentence with 'I wondered if …' about something that happened to you.", "/^i wondered (if|whether) [\\s\\S]*\\b(had|could|would|was|were)\\b/i", "I wondered if …", "I wondered if I had left my keys at school.", sk=RQ, d="H",
         ans="I wondered if I had left my keys at school."),
       W("Retell a short part of a story you know (3–4 sentences). Report at least two questions with asked and wondered.",
         [("uses asked", "\\basked\\b[\\s\\S]*\\b(if|whether|where|what|why|who|how|when)\\b"), ("uses wondered", "\\bwondered\\b[\\s\\S]*\\b(if|whether|where|what|why|who|how|when)\\b")],
         "When the king heard about the watermelons, he wondered where they had come from. He asked his servants if anyone had visited the island. Then he realised that Mai An Tiem had survived.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: 'Where are you going?' → She asked where I ___ going.", "was", "", "was", sk=RQ),
       F("Review: He wondered ___ the lamp was magic.", "if|whether", "", "if", sk=RQ),
       MC("Review: which sentence is correct?", "She asked where the lamp was.", ["She asked where was the lamp.", "She asked where is the lamp?"], o="O6", skill=RQ, reason="statement word order."),
       ]
BANK_86 = {"r": L86[:2] + P86[0:5], "p": L86[2:] + P86[5:16], "a": P86[16:19], "m": P86[19:]}

# ================================================================== 8.7 opinion essay (light)
P87 = [F("___ of all, I think a good story needs a gripping plot.", "First", "", "First of all", sk=OE), F("In my ___, characters are the most important thing.", "opinion", "", "in my opinion", sk=OE),
       F("___, some people prefer true stories. (contrast)", "However", "", "However", sk=OE), F("Type the word: the bad character in a story.", "villain|a villain", "v…", "villain", sk="Vocabulary"),
       MC("What goes in the last paragraph of an essay?", "a conclusion that sums up your view", ["a new example", "a question"], o="O7", skill=OE, reason="In conclusion …"),
       MC("Which phrase introduces an example?", "such as", ["however", "in conclusion"], o="O7", skill=OE, reason="such as / for example"),
       F("Find the mistake. Type the whole sentence correctly: “In my opinion of, magic stories are the best.”", "In my opinion, magic stories are the best", "", "in my opinion", sk=OE, d="H"),
       F("Write one sentence that gives a contrasting view. Start with However or On the other hand.", "/^(however|on the other hand),\\s+\\w+/i", "However, some people …", "However, some people prefer stories based on real events.", sk=OE, d="H",
         ans="However, some people prefer stories based on real events.")]
BANK_87 = {"r": P87[:7], "p": P87[7:]}

# ================================================================== 8.9 fiction (Track 59, light)
T59 = L("Track 59 · A traditional story from Australia", "You will hear the beginning of a traditional Aboriginal story about a very thirsty frog.", "cup:ge8/track59",
        [{"e": "🐸", "t": "Frog"}, {"e": "🏜️", "t": "Drought"}, {"e": "🦘", "t": "Kangaroo"}])
L89 = lis([MC("Listen to Track 59. What did the little frog do when he was thirsty?", "he drank all the water in the land", ["he went to the sea", "he asked for help"], o="O9", skill=RH, reason="he grew and grew and grew … as he continued to drink all the water throughout the land"),
           MC("Listen again. What happened to the land?", "there was a great drought", ["it flooded", "it became a forest"], o="O9", skill=LI, reason="A great drought spread throughout the land."),
           MC("Listen again. Which animals went to see the frog?", "the kangaroo, dingo, goanna and emu", ["the eel and the kookaburra", "only the kangaroo"], o="O9", skill=LI, reason="The Kangaroo, Dingo, Goanna and Emu went together to see Tidalick.")], T59)
P89 = [F("He crowed and crowed and ___.", "crowed", "", "repetition", sk=RH), F("The lesson of a fable is called the ___.", "moral", "", "moral", sk=RH),
       F("He liked to ___ about his beautiful voice.", "boast", "", "boast", sk=RH), F("Type the word: not thinking you are better than others.", "humble", "h…", "humble", sk="Vocabulary"),
       W("Write a short fable (6–8 sentences) about an animal that learns a lesson. Use repetition, some humour and a moral at the end.",
         [("uses repetition", "\\b(\\w+) and \\1\\b|(\\b\\w+\\b)[^.]*\\.\\s*[^.]*\\b\\2\\b"), ("gives a moral", "\\b(moral|lesson|learned|learnt|never again|from that day)\\b")],
         "Once upon a time, there was a buffalo who was very lazy. Every day he slept and slept and slept under a big tree. 'Work is for ducks,' he laughed. One day, the rain came, and the river rose higher and higher. The ducks swam away happily, but the buffalo was stuck in the mud. From that day on, he helped the farmer every morning. The moral? Hard work keeps you out of trouble.",
         words=50, sent=(6, 10), sk="Writing", d="VH")]
BANK_89 = {"r": L89 + P89[:4], "p": P89[4:]}

BANK = {"8.1": BANK_81, "8.2": BANK_82, "8.3": BANK_83, "8.4": BANK_84, "8.5": BANK_85, "8.6": BANK_86, "8.7": BANK_87, "8.9": BANK_89}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 8, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "8.1": R("Conversation", "Read a book club conversation and notice the present perfect with ever, never, already, just, still and yet.", "Lesson 8.1 (LB pp. 178–179)", "Students talk about a book they have read.",
             [["chapter", "one part of a book"], ["put down", "stop reading"], ["come alive", "seem real"], ["decide", "make a choice"]],
             "As you read, find who has finished the book and who hasn't.",
             MC("What are the students talking about?", "a book they have been reading", ["a film", "a school trip"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("Why has Linh started the book again?", "she enjoyed it so much", ["she lost it", "she didn't understand it"], o="O1", skill=PA, reason="Line 2."), 2),
              EVQ("In which line does Minh ask people not to tell him the ending?", 3, 5, "Line 3.", o="O1"),
              ev(MC("Has Minh read historical fiction before?", "no, never", ["yes, lots", "only once"], o="O1", skill=PA, reason="Line 4."), 4),
              ev(MC("What hasn't Lan decided yet?", "what to read next", ["the ending", "her favourite character"], o="O1", skill=PA, reason="Line 5."), 5)],
             [F("Line 2: “I've ___ started reading it again.” Type one word.", "already", "", "already", sk=PA),
              F("Line 3: “I haven't finished it ___.” Type one word.", "yet", "", "yet", sk=PA)],
             W2("Read to write: write two sentences about a book you are reading. Use still and yet.", [("uses still", "\\bstill\\b"), ("uses yet", "\\byet\\b")],
                "I'm reading a mystery story. I still don't know who the thief is, and I haven't finished it yet.")),
    "8.2": R("Magazine article", "Read about storytelling traditions and practise summarising.", "Lesson 8.2 (LB pp. 180–181)", "Stories are told all over the world.",
             [["aloud", "so that people can hear"], ["stringed instrument", "an instrument with strings, like a guitar"], ["crowd", "a large group of people"], ["reward", "give something good for good behaviour"]],
             "As you read, underline one key idea in each paragraph.",
             MC("What is the main idea of the article?", "stories have always been important all over the world", ["griots are musicians", "children prefer films"], o="O2", skill=SU, reason="The whole text."),
             [ev(MC("Why were stories told before people could write?", "to entertain, teach and remember the past", ["to sell things", "to win prizes"], o="O2", skill=SU, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about Japan?", 3, 5, "Paragraph 3.", o="O2"),
              ev(MC("What do griots often do while they speak?", "play a stringed instrument", ["dance", "draw pictures"], o="O2", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("Why are old stories still told today?", "a good story never gets old", ["there are no films", "they are short"], o="O2", skill=SU, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “the job is passed ___ from parent to child”. Type one word.", "down", "", "pass down", sk=SU),
              F("Paragraph 4: “These stories teach that kindness and honesty are ___.” Type one word.", "rewarded", "", "rewarded", sk=RD)],
             W2("Read to write: summarise paragraph 4 in one sentence of your own.", [("mentions Viet Nam or grandparents", "\\b(viet ?nam|grandparent|grandmother|grandfather|vietnamese)\\b"), ("mentions what stories teach", "\\b(teach|kind|honest|lesson|reward)\\w*\\b")],
                "In Viet Nam, grandparents tell folk tales that teach children to be kind and honest.", words=10, sent=(1, 2))),
    "8.3": R("Personal account", "Read about a favourite childhood story and notice the present perfect continuous.", "Lesson 8.3 (LB pp. 182–183)", "A girl remembers the story her grandmother told her.",
             [["jealous", "unhappy because someone has something you want"], ["stepsister", "the daughter of your stepmother or stepfather"], ["spirit", "a being that is not alive in a body"], ["pillow", "a soft thing to put your head on in bed"]],
             "As you read, find what the writer has been doing recently.",
             MC("What is the text about?", "a favourite childhood story", ["a trip with a grandmother", "how to write a fairy tale"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("What is 'Tam and Cam' really about?", "good and evil", ["a journey", "a competition"], o="O3", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes the repetition in the story?", 3, 5, "Paragraph 3.", o="O3"),
              ev(MC("What have the writer and Bao been doing?", "looking at the illustrations together", ["writing a book", "watching TV"], o="O3", skill=PC, reason="Paragraph 4."), 4),
              ev(MC("What did Bao ask?", "Who's been hiding my story?", ["Where is my bed?", "Can I have a new book?"], o="O3", skill=PC, reason="Paragraph 5."), 5)],
             [F("Paragraph 4: “I've ___ reading the story to my little cousin”. Type one word.", "been", "", "have been reading", sk=PC),
              F("Paragraph 5: “Who's been ___ my story?” Type one word.", "hiding", "", "been hiding", sk=PC)],
             W2("Read to write: write two sentences about something you've been doing this week.", [("uses the present perfect continuous", "\\b(have|has|'ve|'s) been \\w+ing\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "This week, I've been practising for a piano exam. My brother has been helping me.")),
    "8.4": R("Short story", "Read a short story and notice prepositions with nouns.", "Lesson 8.4 (LB pp. 184–185)", "Two children go to a night market.",
             [["straw hat", "a hat made of dried grass"], ["grilled", "cooked over a fire"], ["grab", "take quickly"], ["shoulder", "where your arm joins your body"]],
             "As you read, find the time, the place and the surprise.",
             MC("What is the story about?", "a monkey at a night market", ["a lost brother", "a fishing trip"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("When did they go to the market?", "at about six o'clock", ["at midnight", "at lunchtime"], o="O4", skill=PN, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes the monkey taking the banana?", 3, 5, "Paragraph 3.", o="O4"),
              ev(MC("What did the man with a worried face ask?", "if they had seen a monkey", ["where the market was", "for a banana"], o="O4", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Where did they see the man on the way home?", "on the bridge", ["in the river", "at the stall"], o="O4", skill=PN, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “We walked ___ the river towards the lights.” Type one word.", "along", "", "along", sk=PN),
              F("Paragraph 2: “A woman ___ a straw hat was selling grilled corn.” Type one word.", "with", "", "with", sk=PN)],
             W2("Read to write: write two sentences describing a busy place. Use prepositions of place and possession.", [("uses a place preposition", "\\b(in|on|at|along|near|next to|behind|above)\\b"), ("uses with", "\\bwith\\b")],
                "In the square, children were playing on the grass. A man with a guitar was singing by the fountain.")),
    "8.5": R("Vietnamese legend", "Read a famous Vietnamese legend and notice what belongs in a summary.", "Lesson 8.5 (LB pp. 186–187)", "How did watermelons come to Viet Nam?",
             [["adopted", "taken into a family as a son or daughter"], ["flesh", "the soft part of a fruit"], ["trade", "buy and sell"], ["realise", "understand"]],
             "As you read, note the five main events.",
             MC("What is the legend about?", "how a hard-working man survived on an island", ["how to grow rice", "a king's journey"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("Why did the king send Mai An Tiem away?", "he thought he was ungrateful", ["he was lazy", "he stole food"], o="O5", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes how the family became rich?", 4, 5, "Paragraph 4.", o="O5"),
              ev(MC("Where did the seeds come from?", "birds were eating them", ["the king gave them", "a sailor sold them"], o="O5", skill=SS, reason="Paragraph 3."), 3),
              ev(MC("How does the legend end?", "the king forgives Mai An Tiem", ["the island sinks", "Mai An Tiem becomes king"], o="O5", skill=SS, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “He ___ Mai An Tiem and his family to a desert island”. Type one word.", "sent", "", "sent", sk=SS),
              F("Paragraph 5: “He ___ him and brought the family home.” Type one word.", "forgave", "", "forgave", sk=SS)],
             W2("Read to write: summarise the legend in two sentences.", [("mentions the island", "\\bisland\\b"), ("mentions the watermelons or the ending", "\\b(watermelon|melon|forgave|forgive|rich)\\w*\\b")],
                "Mai An Tiem was sent to a desert island by the king. He grew watermelons, became rich and was forgiven.")),
    "8.6": R("Traditional tale", "Read a tale about a magic jar and notice reported questions.", "Lesson 8.6 (LB pp. 188–189)", "A poor farmer finds something magic.",
             [["clay", "earth used to make pots"], ["greedy", "wanting more than you need"], ["trusting", "believing that people are honest"], ["honest", "telling the truth"]],
             "As you read, find all the reported questions.",
             MC("What is the tale about?", "a magic jar and a greedy neighbour", ["a farmer who finds gold in a river", "a trip to the market"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("What did the neighbour wonder?", "where Ba had found the money", ["why Ba was sad", "if Ba was ill"], o="O6", skill=RQ, reason="Paragraph 2."), 2),
              EVQ("In which paragraph is the jar stolen?", 3, 5, "Paragraph 3.", o="O6"),
              ev(MC("What did Ba ask his wife?", "where the jar had gone", ["what she had cooked", "if she was tired"], o="O6", skill=RQ, reason="Paragraph 4."), 4),
              ev(MC("What did the neighbour ask Ba at the end?", "if he could forgive him", ["for more coins", "to sell the jar"], o="O6", skill=RQ, reason="Paragraph 5."), 5)],
             [F("Paragraph 4: “Ba asked his wife where the jar ___ gone.” Type one word.", "had", "", "had gone", sk=RQ),
              F("Paragraph 5: “asked Ba ___ he could forgive him”. Type one word.", "if", "", "asked if", sk=RQ)],
             W2("Read to write: report two questions someone asked you this week.", [("uses asked", "\\basked\\b"), ("uses if or a question word", "\\b(if|whether|where|what|why|who|how|when)\\b")],
                "My teacher asked if I had finished my project. My friend asked where I had bought my new bag.")),
    "8.7": R("Opinion essay (model)", "Read a model essay and notice how it is organised.", "Lesson 8.7 (LB pp. 190–191)", "What makes a good story?",
             [["realistic", "like real life"], ["cruel", "very unkind"], ["imagination", "the ability to make new pictures in your mind"], ["stay in your mind", "be remembered"]],
             "As you read, find the introduction, examples, contrast and conclusion.",
             MC("What is the essay about?", "what makes a good story", ["how to write a fairy tale", "the life of an author"], o="O7", skill=OE, reason="The whole text."),
             [ev(MC("What gets the writer bored?", "guessing the ending too early", ["long books", "pictures"], o="O7", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph gives a contrasting view?", 4, 5, "Paragraph 4.", o="O7"),
              ev(MC("Why do readers care about Tam?", "she is kind and brave", ["she is rich", "she is funny"], o="O7", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("Which phrase starts the conclusion?", "In conclusion", ["First of all", "However"], o="O7", skill=OE, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “___ of all, I think a good story must have an unpredictable plot.” Type one word.", "First", "", "First of all", sk=OE),
              F("Paragraph 4: “___, I know that some people prefer realistic stories”. Type one word.", "However", "", "However", sk=OE)],
             W2("Read to write: write two sentences giving your opinion about a story, with an example.", [("gives an opinion", "\\b(i think|in my opinion|i believe|my view)\\b"), ("gives an example", "\\b(for example|such as|like)\\b")],
                "In my opinion, a good story needs a brave hero. For example, Mai An Tiem never gives up.")),
    "8.9": R("Fable", "Read a fable and notice repetition, humour and the moral.", "Lesson 8.9 (LB pp. 192–195)", "A rooster thinks he is very important.",
             [["climb", "go up"], ["roll your eyes", "move your eyes up to show you think something is silly"], ["tuck", "put something into a small space"], ["anyway", "even so"]],
             "As you read, find the repetition and the funny moment.",
             MC("What is the fable about?", "a proud rooster who learns a lesson", ["a duck who wants to fly", "a farmer and his buffalo"], o="O9", skill=RD, reason="The whole text."),
             [ev(MC("What did the rooster boast about?", "that his voice woke the sun", ["his speed", "his golden eggs"], o="O9", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is the funny moment when the sun rises?", 4, 5, "Paragraph 4.", o="O9"),
              ev(MC("What did the rooster decide to do?", "not to crow", ["to sing louder", "to leave the village"], o="O9", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What is the moral?", "even the loudest voice cannot make the sun rise", ["get up early", "ducks are clever"], o="O9", skill=RH, reason="Paragraph 5."), 5)],
             [F("Paragraph 4: “The ducks laughed and laughed and ___.” Type one word.", "laughed", "", "repetition", sk=RH),
              F("Paragraph 2: “'Look!' he ___ to the other animals.” Type one word.", "boasted", "", "boasted", sk=RH)],
             W2("Read to write: write the moral of a story you know in one sentence.", [("gives a lesson", "\\b(should|never|always|don't|lesson|moral|can't|cannot)\\b"), ("is one or two sentences", "[.!?]")],
                "The moral is that you should never be too proud.", words=8, sent=(1, 2))),
}

STOPS = {
    "8.1": [K("O1", "In the opening text, why has Linh started the book again?", "she enjoyed it so much", "she lost it", "she was bored", "she enjoyed it so much."),
            K("O1", "Which word means “easy to guess”?", "predictable", "gripping", "suspense", "predictable."),
            K("O1", "Yet usually goes …", "at the end of the sentence", "before have", "after ever", "I haven't finished it yet."),
            K("O1", "Have you ___ read a book twice?", "ever", "never", "yet", "ever."),
            K("O1", "I've ___ finished it. (a moment ago)", "just", "yet", "ever", "just."),
            K("O1", "I ___ haven't finished it.", "still", "yet", "already", "still."),
            K("O1", "Which sentence is correct?", "I've already started it again.", "I've started already it again.", "I've yet started it again.", "already after have.")],
    "8.2": [K("O2", "In the opening text, what are griots?", "storytellers in West Africa", "Japanese theatres", "folk tales", "storytellers."),
            K("O2", "Which word means “a short story with animals that teaches a lesson”?", "fable", "myth", "legend", "fable."),
            K("O2", "A summary is …", "shorter than the original", "longer than the original", "the same length", "shorter."),
            K("O2", "To summarise, first find the ___ words.", "key", "long", "difficult", "key words."),
            K("O2", "Leave ___ small details.", "out", "in", "off", "leave out."),
            K("O2", "Use your ___ words.", "own", "self", "alone", "your own words."),
            K("O2", "Who tells Vietnamese children folk tales?", "grandparents", "griots", "robots", "grandparents.")],
    "8.3": [K("O3", "In the opening text, who told the writer the story?", "her grandmother", "her teacher", "her cousin", "her grandmother."),
            K("O3", "Which words mean “from memory, without looking”?", "by heart", "by hand", "by chance", "by heart."),
            K("O3", "The present perfect continuous is …", "have/has been + -ing", "had + past participle", "was + -ing", "have been reading."),
            K("O3", "We've been ___ about books.", "talking", "talked", "talk", "been talking."),
            K("O3", "Who's been ___ in my chair?", "sitting", "sat", "siting", "sitting."),
            K("O3", "How long ___ you been learning English?", "have", "has", "did", "have you been."),
            K("O3", "Which sentence is correct?", "She has been waiting for an hour.", "She have been waiting for an hour.", "She has been wait for an hour.", "has been + -ing.")],
    "8.4": [K("O4", "In the opening story, what did the monkey take?", "a banana", "a lantern", "a hat", "a banana."),
            K("O4", "Which word means “come closer”?", "approach", "shiver", "deserted", "approach."),
            K("O4", "Along, towards and across show …", "direction", "time", "possession", "direction."),
            K("O4", "___ six o'clock, we went to the market.", "At", "In", "On", "at + time."),
            K("O4", "We walked ___ the river.", "along", "during", "with", "along."),
            K("O4", "A man ___ a red hat was selling lanterns.", "with", "of", "in", "with."),
            K("O4", "Which sentence is correct?", "During the holidays, we visited Hue.", "While the holidays, we visited Hue.", "At the holidays during, we visited Hue.", "during + noun.")],
    "8.5": [K("O5", "In the legend, where was Mai An Tiem sent?", "to a desert island", "to the mountains", "to China", "a desert island."),
            K("O5", "Which word means “not showing thanks”?", "ungrateful", "hard-working", "humble", "ungrateful."),
            K("O5", "A story summary leaves out …", "dialogue and small details", "the main events", "the ending", "details."),
            K("O5", "Mai An Tiem ___ sent to a desert island.", "was", "were", "is", "was sent."),
            K("O5", "He ___ watermelons. (grow)", "grew", "growed", "grown", "grew."),
            K("O5", "___ the end, the king forgave him.", "In", "At", "On", "in the end."),
            K("O5", "What does the legend teach?", "hard work brings success", "kings are always right", "never trade", "hard work.")],
    "8.6": [K("O6", "In the opening tale, what did Ba find?", "an old clay jar", "a magic lamp", "a gold coin", "an old clay jar."),
            K("O6", "Which word means “a magic spirit that grants wishes”?", "genie", "sorcerer", "sultan", "genie."),
            K("O6", "Reported yes/no questions use …", "if", "that", "do", "if."),
            K("O6", "'Where is my daughter?' → He asked where his daughter ___.", "was", "is", "were", "was."),
            K("O6", "He wondered what ___ happened.", "had", "has", "have", "had happened."),
            K("O6", "She wondered if they ___ exchange it.", "could", "can", "will", "could."),
            K("O6", "Which sentence is correct?", "He asked where the lamp was.", "He asked where was the lamp.", "He asked where is the lamp?", "statement order.")],
    "8.7": [K("O7", "In the model essay, which story is the example?", "Tam and Cam", "Aladdin", "The Lantern Thief", "Tam and Cam."),
            K("O7", "Which word means “the bad character in a story”?", "villain", "hero", "plot", "villain."),
            K("O7", "An essay ends with …", "a conclusion", "a question", "a new example", "In conclusion …"),
            K("O7", "___ of all, I think …", "First", "Firstly of", "At first", "First of all."),
            K("O7", "Some stories, ___ as fairy tales, use magic.", "such", "like", "so", "such as."),
            K("O7", "___, some people prefer true stories.", "However", "Although", "Because", "However."),
            K("O7", "Which phrase shows contrast?", "On the other hand", "For example", "In conclusion", "contrast.")],
    "8.9": [K("O9", "In the fable, what colour were the rooster's feathers?", "golden", "black", "red", "golden."),
            K("O9", "Which word means “talk too proudly about yourself”?", "boast", "crow", "moral", "boast."),
            K("O9", "Storytellers repeat words to …", "help listeners remember and join in", "make it longer", "confuse listeners", "repetition."),
            K("O9", "He crowed and crowed and ___.", "crowed", "crowing", "crows", "crowed."),
            K("O9", "The lesson of a fable is the ___.", "moral", "morale", "plot", "moral."),
            K("O9", "What happened when the rooster didn't crow?", "the sun rose anyway", "it stayed dark", "it rained", "the sun rose anyway."),
            K("O9", "At the end, the rooster was more ___.", "humble", "proud", "angry", "humble.")],
}

# ------------------------------------------------------------------ Unit Test
T55t = L("Track 55 · The book club", "Students discuss a book at their school book club.", "cup:ge8/track55", [{"e": "📚", "t": "Book club"}, {"e": "🏰", "t": "16th century"}])
T60t = L("Track 60 · The thirsty frog (part 2)", "You will hear how the animals try to make the frog laugh.", "cup:ge8/track60", [{"e": "🐸", "t": "Frog"}, {"e": "🐍", "t": "Eel"}])
T57t = L("Track 57 · A walk in the park", "A short story about a brother and sister.", "cup:ge8/track57", [{"e": "🏀", "t": "Basketball"}, {"e": "🐆", "t": "Panther"}])
T59t = L("Track 59 · The thirsty frog (part 1)", "The beginning of a traditional Aboriginal story.", "cup:ge8/track59", [{"e": "🐸", "t": "Frog"}, {"e": "🏜️", "t": "Drought"}])
LA1 = [MC("Why did Luisa start reading the book again?", "she had missed some details about the characters", ["she lost her place", "the teacher asked her to"], reason="I think I missed some of the details about the characters the first time"),
       MC("How long did it take Luisa to read the book?", "two days", ["two weeks", "two hours"], reason="I read it from start to finish in two days"),
       MC("When is the story set?", "in the 16th century", ["in the future", "in the 19th century"], reason="it's set in the 16th century"),
       C("Complete the summary. (2 marks)", "One student hasn't finished the book {0} – she has two more {1} to read.", ["yet", "chapters"], "", "yet / chapters", sk=LI)]
LA2 = [MC("Who tried to make the frog laugh with jokes?", "the kookaburra", ["the kangaroo", "the eel"], reason="The next creature to try was the kookaburra. He knew so many great jokes"),
       MC("How did the frog react?", "he just sat there without smiling", ["he laughed loudly", "he jumped away"], reason="But not Tidalick! He just sat there. Not a smile, not a grin"),
       MC("Why was the eel upset?", "he had lost his watery home", ["nobody laughed at his jokes", "he was hungry"], reason="an eel, who had lost his watery home to Tidalick"),
       C("Complete the summary. (2 marks)", "The eel became all twisted and {0} up. He looked so {1}!", ["knotted", "funny"], "", "knotted / funny", sk=LI)]
LB1 = [MC("What did Adi and Taslin take to the park?", "a basketball", ["a football", "a kite"], reason="I picked up a basketball"),
       MC("What did they see moving swiftly towards them?", "a massive black shape", ["a small dog", "a bicycle"], reason="we saw a massive black shape moving swiftly towards us"),
       MC("What did Mum say when they got home?", "they had been reading too many horror stories", ["they were late", "they had lost the ball"], reason="You've been reading too many horror stories."),
       C("Complete the summary. (2 marks)", "The next morning, a newsflash said a black {0} had escaped from the {1}.", ["panther", "zoo"], "", "panther / zoo", sk=LI)]
LB2 = [MC("What kind of animal is Tidalick?", "a frog", ["a kangaroo", "a fish"], reason="Tidalick, the little frog"),
       MC("What happened as he drank more and more?", "he grew larger and larger", ["he became smaller", "he fell asleep"], reason="he grew and grew and grew, larger and larger"),
       MC("What did the creatures decide to do?", "ask him to share the water", ["chase him away", "dig a new river"], reason="ask him to share some of the water with others"),
       C("Complete the summary. (2 marks)", "A great {0} spread through the land because Tidalick was so {1}.", ["drought", "greedy"], "", "drought / greedy", sk=LI)]
TXA = """The Library Under the Bridge
For the last five years, an old man called Mr Duc has been running a tiny library under a bridge in Can Tho. It has no walls, no roof and no rules – just three wooden shelves and a few plastic stools.
Mr Duc started it after he retired. 'I've always loved stories,' he says. 'I've just been sharing them.' People leave books they've already read and take new ones.
Children from the nearby school have been coming every afternoon. Some have never owned a book before. 'I've read twenty books this year,' says Vy, 11. 'I still haven't found one I didn't like.'
When it rains, Mr Duc covers the shelves with plastic. He has never closed the library – not even for one day."""
TXB = """The Night the Lights Went Out
It was a hot night in August. At about nine o'clock, all the lights in our street suddenly went out. My brother Kien and I were sitting on the balcony with our grandmother.
'What happened?' Kien asked anxiously. Grandma smiled. 'When I was your age, we never had electricity,' she said. 'Shall I tell you a story?'
She told us about a girl with a magic fan who could call the wind. We listened in the dark, and we could hear dogs barking in the distance.
By the time the lights came back on, we had forgotten all about them. Kien asked Grandma if she could tell another story. Since then, we have been turning off the lights every Saturday night – just for the stories."""
RA = [MC("How long has Mr Duc been running the library?", "for five years", ["for one year", "for fifty years"], reason="For the last five years"),
      MC("Where is the library?", "under a bridge in Can Tho", ["in a school", "on a boat"], reason="under a bridge in Can Tho"),
      MC("What does the library have?", "three wooden shelves and some stools", ["a big building", "computers"], reason="just three wooden shelves and a few plastic stools"),
      MC("How do people use the library?", "they leave books they've read and take new ones", ["they pay to borrow books", "they read online"], reason="People leave books they've already read and take new ones."),
      MC("How many books has Vy read this year?", "twenty", ["two", "two hundred"], reason="I've read twenty books this year"),
      F("In paragraph 2, which word means 'stopped working because of age'? Type it.", "retired", "", "after he retired", sk=RD),
      C("Evidence (2 marks): do the children visit often? Type yes or no, then copy the words that show it.", EV, ["yes", "/have been coming every afternoon/i || Children from the nearby school have been coming every afternoon"], "", "yes – “have been coming every afternoon”.", sk=RD),
      C("Evidence (2 marks): has Mr Duc ever closed the library? Type yes or no, then copy the words that show it.", EV, ["no", "/he has never closed the library/i || He has never closed the library"], "", "no – “He has never closed the library”.", sk=RD)]
RB = [MC("When did the lights go out?", "at about nine o'clock on a hot night in August", ["at midnight in December", "in the morning"], reason="It was a hot night in August. At about nine o'clock"),
      MC("Where were the children?", "on the balcony with their grandmother", ["at school", "in the park"], reason="sitting on the balcony with our grandmother"),
      MC("How did Kien ask the question?", "anxiously", ["happily", "angrily"], reason="'What happened?' Kien asked anxiously."),
      MC("What was Grandma's story about?", "a girl with a magic fan", ["a lost dog", "a dragon"], reason="a girl with a magic fan who could call the wind"),
      MC("What could they hear in the distance?", "dogs barking", ["music", "the sea"], reason="we could hear dogs barking in the distance"),
      F("In paragraph 4, what did Kien ask Grandma? Complete: if she could tell ___ story.", "another", "", "another story", sk=RD),
      C("Evidence (2 marks): did they notice when the lights came back? Type yes or no, then copy the words that show it.", EV, ["no", "/we had forgotten all about them/i || we had forgotten all about them"], "", "no – “we had forgotten all about them”.", sk=RD),
      C("Evidence (2 marks): do they still have story nights? Type yes or no, then copy the words that show it.", EV, ["yes", "/we have been turning off the lights every saturday night/i || we have been turning off the lights every Saturday night"], "", "yes – “we have been turning off the lights every Saturday night”.", sk=RD)]
GA = [F("Use of English: I haven't finished it ___.", "yet", "", "yet", sk=PA), F("Use of English: Have you ___ read a legend?", "ever", "", "ever", sk=PA),
      F("Use of English: Leave ___ small details in a summary.", "out", "", "out", sk=SU), F("Use of English: We've been ___ about books. (talk)", "talking", "", "talking", sk=PC),
      F("Use of English: We walked ___ the river.", "along", "", "along", sk=PN), F("Use of English: He ___ watermelons. (grow)", "grew", "", "grew", sk=SS),
      F("Use of English: He wondered what ___ happened.", "had", "", "had", sk=RQ), F("Use of English: ___, some people prefer true stories. (contrast)", "However", "", "However", sk=OE),
      F("Use of English: He crowed and crowed and ___.", "crowed", "", "crowed", sk=RH),
      MC("Use of English: Choose the correct sentence.", "I've already started it again.", ["I've started already it again.", "I've yet started it again."], reason="already after have")]
GB = [F("Use of English: I've ___ finished it. (a moment ago)", "just", "", "just", sk=PA), F("Use of English: I ___ haven't finished it.", "still", "", "still", sk=PA),
      F("Use of English: Who's been ___ in my chair? (sit)", "sitting", "", "sitting", sk=PC), F("Use of English: A man ___ a red hat was selling lanterns.", "with", "", "with", sk=PN),
      F("Use of English: ___ six o'clock, we went out.", "At", "", "At", sk=PN), F("Use of English: He asked ___ I had seen the lamp.", "if|whether", "", "if", sk=RQ),
      F("Use of English: In ___, my view is that stories matter.", "conclusion", "", "conclusion", sk=OE), F("Use of English: The lesson of a fable is the ___.", "moral", "", "moral", sk=RH),
      F("Use of English: ___ the end, the king forgave him.", "In", "", "In", sk=SS),
      MC("Use of English: Choose the correct sentence.", "She asked where the lamp was.", ["She asked where was the lamp.", "She asked where is the lamp?"], reason="statement order")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about a book or film. Use the present perfect with already, just, still or yet.",
            [("uses the present perfect", "\\b(have|has|'ve|'s|haven't|hasn't)\\b"), ("uses already/just/still/yet", "\\b(already|just|still|yet)\\b")],
            "I've just finished a great book about a dragon.", words=6, sent=(1, 1), o="O1", hint="I've just … / I haven't … yet.")
    q28 = W("Q28 (2 marks). Write TWO sentences: one with the present perfect continuous and one reported question with asked or wondered.",
            [("present perfect continuous", "\\b(have|has|'ve|'s) been \\w+ing\\b"), ("reported question", "\\b(asked|wondered)\\b[\\s\\S]*\\b(if|whether|where|what|why|who|how|when)\\b")],
            "I've been reading a book of folk tales. My sister asked if she could borrow it.", words=14, sent=(2, 2), o="O3", hint="I've been …ing · … asked if …")
    q29 = W("Q29 (6 marks). Write an opinion essay (80–100 words): What makes a good story? Give your opinion, an example, a contrasting view and a conclusion.",
            [("Content: gives an opinion", "\\b(i think|in my opinion|i believe|my view)\\b"), ("Content: gives an example", "\\b(for example|such as|like)\\b"),
             ("Organisation: contrasting view", "\\b(however|on the other hand|although|some people)\\b"), ("Organisation: conclusion", "\\b(in conclusion|to conclude|in summary)\\b"),
             ("Language: ordering phrases", "\\b(first of all|firstly|secondly|finally)\\b"), ("Language: story vocabulary", "\\b(plot|character|hero|villain|ending|suspense|unpredictable|exciting)\\b")],
            "First of all, I think a good story needs an exciting plot and interesting characters.\nIn my opinion, the hero doesn't have to be perfect. For example, in 'The Legend of the Watermelon', Mai An Tiem makes the king angry, but we admire his hard work.\nHowever, some people prefer funny stories with no message. On the other hand, I believe the best stories teach us something.\nIn conclusion, my view is that a good story is gripping, has characters we care about and stays in our minds.",
            words=70, sent=(5, 12), o="O7", hint="First of all, I think … · For example, … · However, … · In conclusion, …")
    return [q27, q28, q29]


TESTS = {8: (paper((T55t, LA1), (T60t, LA2), TXA, RA, GA, writing_set()), paper((T57t, LB1), (T59t, LB2), TXB, RB, GB, writing_set()))}
