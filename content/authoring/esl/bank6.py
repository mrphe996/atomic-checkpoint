# -*- coding: utf-8 -*-
"""Camday ESL Stage 6: typed practice banks and the four-section Unit Tests, unit by unit.
BANK["1.1"] = {"r": [...], "p": [...], "a": [...], "m": [...]} replaces those Practice pools of the lesson (pools not given keep the
template questions). TESTS[unit] = (paper A, paper B): 29 items, 40 marks, sections A Listening / B Reading / C Use of English / D Writing.
Grammar answers are marked strictly (q.strict): contractions = full forms, no spelling slip forgiven. mis = [[wrong answers], targeted feedback].
Every sentence and text is a Camday original; listening uses the licensed Global English 6 recordings (Noor and Leo cross the Future City to find Professor Quill's treasure)."""
from ekit import Q, S, MC, CZ

PP, PR, VP, TN, FE, RD, WR = "Present perfect", "Prepositions", "Verb patterns", "Present perfect or past simple", "Feelings", "Reading for evidence", "Writing"


def A(s):
    """answers split by |; a pattern /…/ may carry a plain model answer after ' || ' (shown in the solutions)"""
    if s.startswith("/"): return [x.strip() for x in s.split(" || ")]
    return [x.strip() for x in s.split("|")]


def M(*pairs): return [[A(w), fb] for w, fb in pairs]


def F(p, acc, hint, why, mis=(), sk=PP, o="O1", d="M", ans=None, **kw):
    """one typed answer, marked strictly; a pattern answer (/…/) also carries a plain model answer (ans) for the solutions"""
    return S(p, A(acc) + ([ans] if ans else []), d=d, o=o, reason=why, hint=hint, skill=sk, strict=True, mis=M(*mis) or None, **kw)


def C(p, text, blanks, hint, why, mis=(), sk=PP, o="O1", d="M", **kw):
    """a sentence, dialogue or paragraph with gaps {0} {1} …, marked strictly gap by gap"""
    return CZ(p, text, [A(b) for b in blanks], d=d, o=o, reason=why, hint=hint, skill=sk, strict=True, mis=M(*mis) or None, **kw)


def W(task, pts, model, words=20, sent=(2, 4), need=None, sk=WR, o="O1", d="H", pts_=None, **kw):
    """the learner's own writing: a mark scheme (point, regex), a model answer; the server marks tests with AI and a teacher if unsure"""
    return Q.base("para", task, d, o, sk, sentences=list(sent), minWords=words, frame="", rubric=[{"pt": p, "kw": [k]} for p, k in pts],
                  need=need or len(pts), model=model, partial=[], esl=True, ws=1,
                  hint=kw.pop("hint", "Plan first: what must each sentence do? Then check every verb: have/has + past participle, or the past simple for a finished time."), **kw)


# ------------------------------------------------------------------ Lesson 1.1: feelings, then the present perfect
# Listening uses the original Cambridge Global English 6 recordings (Camday holds a written CUP licence, 2 Dec 2026). They are served
# only to signed-in learners through the api route `audio` (cup:<file>, sealed copies in supabase/sealed/audio); the words of
# Tracks 01 and 03 are not shown, Track 02 is shown part by part for listen-and-repeat.
# pictures the recordings talk about: Camday's own drawn scenes (emoji), chosen so they never give away an answer
T01 = {"title": "Track 01 · Photos and feelings", "set": "Two boys look at these four photos and say how each one makes them feel.", "audio": "cup:ge6/track01", "lines": [],
       "pics": [{"e": "🐈", "t": "Photo 1 · a cat"}, {"e": "🐻‍❄️", "t": "Photo 2 · a polar bear"}, {"e": "👦🎮👦", "t": "Photo 3 · children playing a video game"}, {"e": "🦂", "t": "Photo 4 · a scorpion"}]}
T03 = {"title": "Track 03 · Comparing our drawings", "set": "Two boys compare the drawings and words on their Connections game papers.", "audio": "cup:ge6/track03", "lines": [],
       "pics": [{"e": "❓❓❓\n❓❓❓", "t": "First boy's paper: six parts"}, {"e": "❓❓❓\n❓❓❓", "t": "Second boy's paper: six parts"}]}

LR = Q.base("repeat", "Track 02: the teacher explains the Connections game. For each part: listen, read the words, say them (record yourself if you like), then answer.", "M", "O1", "Listening",
            segs=[{"audio": "cup:ge6/track02-1", "pics": [{"e": "👩‍🏫🧑‍🤝‍🧑", "t": "The teacher and the class"}], "text": "Listen everyone. We're going to play the Connections game!", "ask": "What is the name of the game?", "accept": A("the Connections game|Connections|the Connections|Connections game"), "hint": "Listen for the word 'game'. Which word comes before it?", "why": "The teacher says: the Connections game."},
                  {"audio": "cup:ge6/track02-2", "pics": [{"e": "📄✂️", "t": "A piece of paper"}], "text": "First, you take a piece of paper and divide it into six parts.", "ask": "How many parts do you divide the paper into?", "accept": A("six|6|six parts|6 parts"), "hint": "Listen to the end: divide it into … parts.", "why": "Divide the paper into six parts."},
                  {"audio": "cup:ge6/track02-3", "pics": [{"e": "✏️🖼️", "t": "a picture"}, {"e": "🖊️🔤", "t": "a word"}], "text": "Then, in each part, I want you to draw something or write a word that you connect with one of the emotions:", "ask": "Type the two verbs: what can you do in each part?", "accept": A("/^\\s*(draw\\s*(,|and|or|&)\\s*write|write\\s*(,|and|or|&)\\s*draw)\\s*\\.?\\s*$/i || draw and write"), "hint": "Two action words: … something or … a word.", "why": "draw (something) and write (a word)."},
                  {"audio": "cup:ge6/track02-4", "pics": [{"e": "😀🤩😬", "t": "Feelings 1–3"}, {"e": "😠🤔😱", "t": "Feelings 4–6"}], "text": "happy, excited, nervous, angry, interested, scared. We are going to find out what connects us.", "ask": "Type two of the six emotions.", "accept": A("/^\\s*(happy|excited|nervous|angry|interested|scared)\\s*(,|and|&)?\\s*(happy|excited|nervous|angry|interested|scared)\\s*\\.?\\s*$/i || happy, scared"), "hint": "Type two words with a comma between them, e.g. happy, scared.", "why": "Any two of: happy, excited, nervous, angry, interested, scared."},
                  {"audio": "cup:ge6/track02-5", "pics": [{"e": "👩‍🏫📄", "t": "The teacher's example"}], "text": "Look at my example here … I have drawn a car. Why do you think I've drawn …", "ask": "What has the teacher drawn?", "accept": A("a car|car|she has drawn a car|he has drawn a car|the teacher has drawn a car"), "hint": "I have drawn a … ?", "why": "I have drawn a car. Now say your own guess: I think you have drawn a car because …"}])

L1 = [F("Listen to Track 01. How does the cat photo make the first boy feel? Type one word.", "nervous", "Listen to the start: the cat photo makes me feel …", "The cat photo makes him feel nervous.", (("scared", "He uses a different word for the cat. Listen to the start again."),), sk=FE, listen=T01),
      F("Listen again. Complete the reason: his grandma's cat always jumps on him and ___ him.", "scratches", "What does a cat do with its claws?", "That cat always jumps on him and scratches him.", (("scratch", "Grammar check: the cat always … him → scratches (he/she/it + s)."),), sk=FE, listen=T01),
      F("Listen again. Which photo makes the second boy angry? Type the animal.", "polar bear|a polar bear|the polar bear|polar bears", "It lives in the Arctic.", "The picture of the polar bear makes him angry.", sk=FE, listen=T01),
      F("Write the reason. Complete: “I get angry when pollution ___ wild animals.”", "harms|hurts", "Which verb means 'hurts or damages'? Remember he/she/it + s.", "I get angry when pollution harms wild animals.", (("harm", "pollution = it → harms."),), sk=FE, listen=T01)]

PP1 = F("Example: Leo / just / find / a clue → Leo has just found a clue.\nNow you: Noor / just / unlock / the gate → Noor ___ the gate.", "has just unlocked",
        "Look at the gap: Noor is one person – has or have? Then put just before the past participle.",
        "Noor has just unlocked the gate: has + just + unlocked (regular verb: add -ed). Compare: I have unlocked / She has unlocked.",
        (("have just unlocked", "Check the helper verb: Noor = she → has, not have."), ("has just unlock", "Look at the verb after just: it needs the past participle. unlock → ?"), ("just unlocked", "Something is missing before just. Noor ___ just unlocked: which helper verb?")))
PP2 = F("We ___ (not / find) the blue gem yet.", "have not found",
        "Where does not go: before or after have? And which form of find comes after have?",
        "We have not (haven't) found: have + not + past participle. find → found → found. Compare: I have found / She has found.",
        (("have not find|haven't find", "Look at the verb after haven't: it needs the past participle. find → ?"), ("has not found|hasn't found", "Check the helper verb: we → have."), ("didn't find|did not find", "yet tells you to use the present perfect: have/has + not + past participle.")))
WCMP = W("Compare the two boys in Track 01. Write 2–3 sentences: one feeling they share and one difference. Use both, but or too.",
         [("says a feeling both boys share (angry about the polar bear / pollution)", "both|too|also|me too"), ("says a difference (e.g. the cat: nervous / happy, or the scorpion: scared / cool)", "but|whereas|while|however"),
          ("uses a feeling word correctly", "nervous|angry|excited|scared|happy|interested")],
         "Both boys get angry about the polar bear photo because pollution harms wild animals. The cat photo makes the first boy nervous, but the second boy loves most animals. The scorpion makes the first boy scared, but his friend thinks it is cool.", words=18, sent=(2, 3), sk=WR)
PP3 = C("Complete the question. Use ever and the verb in brackets.", "{0} you {1} (ride) on a sky train?", ["have", "ever ridden"],
        "Questions start with the helper verb. ride is irregular: ride – rode – ?",
        "Have you ever ridden …? ride → rode → ridden. ever goes between you and the past participle.",
        (("ever rode", "rode is the past simple. After have you need the past participle: ridden."), ("ever ride", "After have you need the past participle of ride."), ("has", "you → have.")))
PP4 = F("Leo ___ (just / write) the code on the map.", "has just written", "Leo = he → has. write is irregular: write – wrote – ?",
        "Leo has just written: has + just + written. write → wrote → written.",
        (("has just wrote", "wrote is the past simple. After has you need the past participle: written."), ("have just written", "Leo = he → has."), ("has just write", "After has you need the past participle of write.")))
PP5 = F("I can't open the treasure box because I ___ the key. (I still don't know where it is.)", "have lost|have just lost",
        "The key is still lost now. Use have + past participle of lose.", "I have lost the key: it happened before now and it matters now.",
        (("lost", "The problem is still true now: use have + lost."), ("have lose", "After have you need the past participle: lose → lost."), ("has lost", "I → have.")))
PP6 = F("“Is the route map ready?” “No, we haven't finished it ___.”", "yet", "Which word goes at the END of a negative sentence in the present perfect?",
        "yet = up to now; it goes at the end of negatives and questions: We haven't finished it yet.",
        (("just", "just goes before the past participle (I've just finished), not at the end of a negative."), ("ever", "ever is for questions about any time in your life.")))
PP7 = F("“Have you ___ seen a real volcano?” “Yes, once, in Iceland!”", "ever", "The question asks about any time in your whole life.",
        "Have you ever seen …? ever = at any time in your life.", (("yet", "yet asks whether something has happened up to now that you expect. Here we ask about any time in your life."), ("just", "just means a moment ago.")))
PP8 = F("Find the mistake. Type the whole sentence correctly: “Leo have visited the Sky Tower.”", "Leo has visited the Sky Tower",
        "Look at the helper verb after Leo.", "Leo has visited …: Leo = he → has.", (("Leo has visit the Sky Tower", "Now check the main verb: after has use the past participle (visited)."),), d="H")
PP9 = F("Re-check: The robot ___ (sing) three songs today.", "has sung", "sing – sang – ? Today is not finished, so use the present perfect.",
        "The robot has sung: sing → sang → sung. Today is not finished, so we use has + past participle.",
        (("has sang", "sang is the past simple. After has you need sung."), ("sang", "Today is not finished: use has + past participle."), ("have sung", "The robot = it → has.")))
PP10 = F("Look! Mina ___ (write) a message to the team. Here it is.", "has written|has just written", "Mina = she → has; write – wrote – ?",
         "Mina has written a message: has + written (the message is here now).", (("has wrote", "wrote is the past simple. After has use written."), ("wrote", "Here it is! – the result is now, so use has + past participle.")))
PP11 = F("Find the mistake. Type the whole sentence correctly: “I have never visit a lighthouse before.”", "I have never visited a lighthouse before",
         "Look at the verb after never.", "I have never visited …: have + never + past participle.", (("I have never visited lighthouse before", "You have dropped a word: a lighthouse."),), d="H")
PP12 = F("Find the mistake. Type the whole sentence correctly: “Have you finish the route map yet?”", "Have you finished the route map yet",
         "Look at the main verb.", "Have you finished …? have + past participle.", (), d="H")
PP13 = F("Answer with never: “Have you ever flown a drone?” “No, I ___ a drone.”", "have never flown", "fly – flew – ?",
         "I have never flown: have + never + past participle. fly → flew → flown.",
         (("have never flew", "flew is the past simple. After have never use flown."), ("never flew", "Use have + never + past participle."), ("have never fly", "After have never use the past participle of fly.")))
PP14 = F("Turn it into a question with yet: “The team has found the gem.”", "Has the team found the gem yet",
         "Move has to the front, then put yet at the end.", "Has the team found the gem yet? – helper verb first, yet at the end.", (("Have the team found the gem yet", "the team = one group → has (in British English have is also possible, but use has here)."),), d="H")
PP15 = F("Rewrite with just: “The guide opened the door a moment ago.”", "The guide has just opened the door", "a moment ago → has just + past participle.",
         "The guide has just opened the door: just = a moment ago.", (("The guide just opened the door", "In British English use has just + past participle."), ("The guide has just open the door", "After has just use the past participle: opened.")), d="H")
PP16 = C("Complete the dialogue. Use the words in brackets.", "Leo: {0} you packed your torch yet?\nNoor: Yes, and I've {1} had a message from the professor.\nLeo: What does it say?\nNoor: She {2} (hide) the last clue in the lighthouse.\nLeo: Wow! I {3} never {4} (be) inside a lighthouse!",
         ["have", "just", "has hidden", "have", "been"], "Questions start with Have. Look for a word meaning a moment ago. hide – hid – hidden; be – was – been.",
         "Have you packed …? / I've just had … / She has hidden … / I have never been …", (("has hid", "hid is the past simple. After has use hidden."), ("was", "After have never use been.")), d="H")
PP17 = C("Complete the explorer's log. Use the verbs in brackets.", "Today we {0} (walk) ten kilometres. We {1} (not reach) the bridge yet, but Leo {2} (see) it on the map. I {3} (never feel) so tired!",
         ["have walked", "have not reached", "has seen", "have never felt"], "Each gap needs have or has + a past participle. Check: we / Leo / I.",
         "have walked / haven't reached / has seen / have never felt: today and yet tell us to use the present perfect.", (("has saw", "saw is the past simple. After has use seen."), ("have never feel", "feel → felt → felt.")), d="H")
PP18 = F("Complete Noor's answer with the present perfect. Leo: “Have you ever tried robot food?” Noor: “No, ___”",
         "/\\b(i\\s+)?(have\\s+(not|never)|haven[’']t|[’']ve\\s+never)\\b/i", "Start: No, I … Use haven't or have never.", "No, I haven't. / No, I have never tried it.", d="H", ans="I have never tried it")
PP19 = W("Your turn: write your own question with ever, then your own answer (2 sentences).",
         [("asks a question with Have/Has + ever + past participle", "\\b(have|has)\\s+\\w+\\s+ever\\s+\\w+"), ("answers with have/has (or haven't / hasn't)", "\\b(i|we|she|he|they)\\s+(have|has|haven[’']t|hasn[’']t|[’']ve)\\b")],
         "Have you ever eaten durian? Yes, I have eaten it twice. It smells strong but it tastes sweet.", words=10, sent=(2, 3), d="VH")
PP20 = W("Write a message to Professor Quill (3–4 sentences) about what your team has done today. Use just, yet and never.",
         [("uses just correctly (has/have just + past participle)", "\\b(have|has|[’']ve|[’']s)\\s+just\\s+\\w+"), ("uses yet in a question or negative", "\\byet\\b"), ("uses never with have/has", "\\b(have|has|[’']ve|[’']s)\\s+never\\s+\\w+"),
          ("writes to the professor about the team's day", "professor|quill|team|today|we")],
         "Dear Professor Quill, we have just reached the old bridge. We haven't found the blue gem yet, but Leo has seen it on the map. I have never walked so far in one day!", words=30, sent=(3, 4), need=3, d="VH")

# ------------------------------------------------------------------ Lesson 1.2: prepositions
P1 = F("Example: We met at the station. Now you: “Wait for me ___ the main gate.” (an exact meeting point)", "at", "Exact places and meeting points take …", "at + an exact place: at the main gate.", (("in", "in is for inside buildings, cities and countries. A meeting point takes at."), ("on", "on is for surfaces, islands and transport.")), sk=PR, o="O2")
P2 = F("The lighthouse is ___ a small island. (islands)", "on", "Islands, beaches and mountains take …", "on a small island: islands take on.", (("in", "We say on an island, not in an island."), ("at", "at is for an exact point; islands take on.")), sk=PR, o="O2")
P3 = F("Hanoi is ___ Asia. (continents)", "in", "Cities, countries and continents take …", "in Asia: continents take in.", (("on", "on is for islands and transport. Continents take in."),), sk=PR, o="O2")
P4 = F("Our guide is ___ Peru, but she lives in Vietnam now. (where she comes from)", "from", "Is this where she is now, or where she comes from?", "from = origin; in = where she is now. She is from Peru but lives in Vietnam.", (("in", "in tells us where she lives now. Which word tells us where she comes from?"),), sk=PR, o="O2")
P5 = F("We travelled across the city ___ the sky train.", "on", "Buses, trains and planes take …", "on the sky train: public transport takes on.", (("in", "Public transport (bus, train, plane) takes on. We say in a car."), ("by the", "by + no article: by train. With the use on the sky train.")), sk=PR, o="O2")
P6 = C("Complete the message.", "Let's meet {0} the café {1} Sunday.", ["at", "on"], "An exact place takes …; days take …", "at the café (exact place), on Sunday (days).", (("in", "in is for inside a building or a city. A meeting point takes at."),), sk=PR, o="O2")
P7 = F("I couldn't see Leo ___ the crowd.", "in", "A crowd is a group of people. Groups take …", "in the crowd: groups of people take in.", (("on", "Groups of people take in."), ("at", "Groups of people take in.")), sk=PR, o="O2")
P8 = C("Origin or where now?", "Noor is {0} Malaysia, but now she lives {1} the Future City.", ["from", "in"], "First gap: where she comes from. Second gap: where she lives now.",
       "from Malaysia (origin), in the Future City (where she is now).", (("in", "Check the first gap: is it where she comes from?"),), sk=PR, o="O2")
P9 = C("Where is the treasure map?", "The treasure map is {0} the wall {1} the professor's office.", ["on", "in"], "A wall is a surface; an office is inside a building.", "on the wall (surface), in the office (inside).", sk=PR, o="O2")
P10 = F("Find the mistake. Type the whole sentence correctly: “I'm in Mount Fuji now!”", "I'm on Mount Fuji now|I am on Mount Fuji now", "Single mountains take …", "on Mount Fuji: single mountains take on.", sk=PR, o="O2", d="H")
P11 = F("Find the mistake. Type the whole sentence correctly: “She studied at the same class as me.”", "She studied in the same class as me", "A class is a group of people.", "in the same class: groups (class, team) take in.", sk=PR, o="O2", d="H")
P12 = F("Find the mistake. She was born in China but she lives in Spain. Type the sentence correctly: “The architect in China was on TV.”", "The architect from China was on TV",
        "Is she in China now? Which word shows where she comes from?", "from China = her origin. She is in Spain now, so in China is wrong.", (("The architect in Spain was on TV", "That is true too, but the task is about where she comes from: use from China."),), sk=PR, o="O2", d="H")
P13 = F("Write one sentence saying where the gem is. Use: gem / small island", "/\\b(gem|it)\\b.*\\bon\\s+(a|the)\\s+small\\s+island\\b/i", "Islands take on.", "The gem is on a small island.", sk=PR, o="O2", d="H", ans="The gem is on a small island")
P14 = F("Tell a teammate where to meet. The place is the clock tower. Write one sentence.", "/\\bmeet\\b.*\\bat\\s+the\\s+clock\\s+tower\\b/i", "Use meet and the preposition for an exact meeting point.", "Let's meet at the clock tower.", sk=PR, o="O2", d="H", ans="Let's meet at the clock tower")
P15 = F("Write one sentence about Kemal using from and in: Kemal – Turkey (origin) – London (now).", "/(\\bfrom\\s+turkey\\b.*\\bin\\s+london\\b)|(\\bin\\s+london\\b.*\\bfrom\\s+turkey\\b)/i",
        "Use from for where he comes from and in for where he lives now.", "Kemal is from Turkey, but he lives in London now.", sk=PR, o="O2", d="VH", ans="Kemal is from Turkey, but he lives in London now")
P16 = C("Complete the guidebook text.", "Port Lumen is the smallest city {0} the Future Sea. It sits {1} a rocky island. Most visitors arrive {2} a ferry {3} the mainland, and the ferry stops {4} the old harbour.",
        ["in", "on", "on", "from", "at"], "sea/area → in; island → on; transport → on; starting point → from; exact stop → at.", "in the Future Sea / on a rocky island / on a ferry / from the mainland / at the old harbour.", sk=PR, o="O2", d="VH")
P17 = C("Complete the phone call.", "Leo: Where are you?\nNoor: I'm {0} the library, {1} the second floor.\nLeo: I'm {2} the bus. Let's meet {3} the entrance.", ["at|in", "on", "on", "at"],
        "a building as a place → at (or in, inside); floors → on; buses → on; a meeting point → at.", "at/in the library, on the second floor, on the bus, at the entrance.", sk=PR, o="O2", d="VH")
P18 = C("Complete the postcard.", "Mai is {0} Vietnam. This week she's {1} holiday {2} Spain with her family. Today they're {3} a beach {4} the south coast.", ["from", "on", "in", "on|at", "on"],
        "origin → from; holiday → on; country → in; beach → on; coast → on.", "from Vietnam, on holiday, in Spain, on a beach, on the south coast.", sk=PR, o="O2", d="VH")
P19 = W("Write a message to a new teammate (3 sentences): say where you are from, where you live now and where to meet.",
        [("says where the writer is from (from + place)", "\\bfrom\\s+[A-Za-z]"), ("says where the writer lives now (in + place)", "\\b(live|living|am|'m)\\b.*\\bin\\s+[A-Za-z]"), ("says where to meet with at + an exact place", "\\bmeet\\b.*\\bat\\s+")],
        "Hi! I'm Linh and I'm from Vietnam. Now I live in Singapore with my family. Let's meet at the school gate at eight o'clock.", words=20, sent=(3, 4), sk=WR, o="O2", d="VH")
P20 = W("Describe where the treasure is hidden on the map (3 sentences). Use at, on and in.",
        [("uses at for an exact place", "\\bat\\s+(the|a)\\b"), ("uses on for an island, a beach, a wall or transport", "\\bon\\s+(the|a)\\b"), ("uses in for a building, a city or a country", "\\bin\\s+(the|a)\\b")],
        "The treasure is on a small island in the Future Sea. It is in an old lighthouse. The key is at the top of the stairs.", words=20, sent=(3, 4), sk=WR, o="O2", d="VH")

# ------------------------------------------------------------------ Lesson 1.4: verb patterns, and present perfect → past simple
V1 = F("My friend persuaded me ___ (try) rock climbing.", "to try", "persuade + person + to + verb.", "persuaded me to try: persuade someone to do something.", (("try|trying", "persuade + person needs to + verb."), ("me to try", "me is already in the sentence – type only the missing words.")), sk=VP, o="O4")
V2 = F("The guide told ___ (we) a funny story.", "us", "tell + person + thing. Which word is the object form of we?", "told us a story: tell + person (object form) + thing.", (("we", "After a verb use the object form: we → us."), ("to us", "tell + person: no to before the person.")), sk=VP, o="O4")
V3 = F("Leo asked Noor ___ (hold) the torch.", "to hold", "ask + person + to + verb.", "asked Noor to hold: ask someone to do something.", (("hold|holding", "ask + person needs to + verb."),), sk=VP, o="O4")
V4 = F("Grandma taught me ___ a kite. (one verb with to)", "to fly|to make|to build", "teach + person + to + verb.", "taught me to fly / to make a kite.", (("fly|flying|make|making", "teach + person needs to + verb."),), sk=VP, o="O4")
V5 = F("Before we left, the professor gave ___ a map. (a person)", "us|me|them|him|her|leo|noor|the team", "give + person + thing: no to before the person here.", "gave us a map: give + person + thing.", (("to us|to me|to them", "give + person + thing has no to. (You can say: gave a map to us.)"), ("we|i", "Use the object form: us, me.")), sk=VP, o="O4")
V6 = F("Find the mistake. Type the whole sentence correctly: “My teacher told me close my eyes.”", "My teacher told me to close my eyes", "tell + person + ? + verb.", "told me to close: tell someone to do something.", sk=VP, o="O4", d="H")
V7 = F("Find the mistake. Type the whole sentence correctly: “She persuaded to me join the club.”", "She persuaded me to join the club", "persuade + person + to + verb: where does the person go?", "persuaded me to join: the person comes straight after the verb.", sk=VP, o="O4", d="H")
T1 = C("Introduce, then give the detail. Use the verbs in brackets.", "I {0} (ride) a camel once. I {1} (ride) it in Egypt last year.", ["have ridden", "rode"],
       "First sentence: an experience, no time → present perfect. Second: a finished time (last year) → past simple.", "I have ridden (experience) … I rode it last year (finished time).",
       (("have rode", "After have use ridden."), ("have ridden", "last year is a finished time: use the past simple in the second gap.")), sk=TN, o="O4")
T2 = C("Complete the answer.", "“Have you ever been to a concert?” “Yes, I {0}. I {1} to one in May.”", ["have", "went"],
       "Short answer: Yes, I … Then a finished time (in May) → past simple of go.", "Yes, I have. I went to one in May.", (("have gone|have been", "in May is a finished time: use the past simple, went."), ("did", "Answer with the same helper as the question: Have you …? → Yes, I have.")), sk=TN, o="O4")
T3 = F("Find the mistake. Type the whole sentence correctly: “I have visited Rome last summer.”", "I visited Rome last summer", "last summer is a finished time.", "last summer → past simple: I visited Rome last summer.", sk=TN, o="O4", d="H")
T4 = F("Leo has flown in a sky pod. Now give the detail: when? (last Friday) Write one sentence.", "/\\b(he|leo)\\s+flew\\b.*\\blast\\s+friday\\b|\\blast\\s+friday\\b.*\\b(he|leo)\\s+flew\\b/i",
       "A finished time (last Friday) → past simple: fly → flew.", "He flew in it last Friday.", sk=TN, o="O4", d="H", ans="He flew in it last Friday")
T5 = C("Complete the first-time story.", "I {0} (never / be) so scared! Last week my cousin {1} (persuade) me {2} (go) on the Dragon Coaster. It {3} (be) terrifying, but I loved it.",
       ["have never been", "persuaded", "to go", "was"], "Gap 1: experience up to now. Gaps 2–4: last week → past simple; persuade + person + to + verb.",
       "I have never been … / my cousin persuaded me to go … / It was terrifying.", sk=TN, o="O4", d="VH")
W2 = W("Write a message (2–3 sentences) to persuade a friend to try something new with you. Use one verb pattern: ask / want / persuade / tell + person + to + verb.",
       [("names the new activity", "\\b(try|go|join|learn|play|visit|come)\\b"), ("uses verb + person + to + verb", "\\b(ask|asked|want|persuade|persuaded|tell|told|invite)\\s+(you|me|him|her|us|them)\\s+to\\s+\\w+"), ("gives a reason", "because|so|it's|it is")],
       "Hi Sam! I want you to come to the climbing wall with me on Saturday. My brother has persuaded me to try it because it is good fun.", words=18, sent=(2, 3), sk=WR, o="O4", d="VH")

# ------------------------------------------------------------------ Lesson 1.5: read and respond with evidence ("A boy called River")
E = lambda p, b, hint, why, d="H": C(p, "{0}. The words that show it: “{1}”", b, hint, why, sk=RD, o="O5", d=d)
R1 = E("How does River feel about his name at the start? Type one feeling, then copy the words from the story that show it.", ["/^\\s*(unhappy|annoyed|embarrassed|fed up|sad|upset|angry)\\s*$/i || unhappy", "/do not call it river|give it an ordinary name|i have asked them why/i || Do not call it River"],
       "Read the first two paragraphs: what does he tell the reader to do?", "unhappy / embarrassed – he says: Do not call it River.")
R2 = E("What does Tomas think of River's drawings? Type one word, then copy the evidence.", ["/^\\s*(intense|too much|a lot|strange|funny)\\s*$/i || intense", "/(a bit intense|map of a very wet country)/i || a bit intense"],
       "Find what Tomas says about the maths book.", "He thinks they are a bit intense – “a map of a very wet country”.")
R3 = E("How does River feel at the end? Type one feeling, then copy the words that show it.", ["/^\\s*(proud|happy|pleased|confident)\\s*$/i || proud", "/(did not rub it out|in big letters|nobody made the tap noise)/i || I did not rub it out"],
       "Look at what he does on the bus.", "proud – for the first time, he did not rub his name out.", d="VH")
R4 = F("Why did the guide's words change River's feelings? Answer in one sentence.", "/\\briver\\b.*\\b(kept|keeps|important|alive|no city)\\b|\\b(kept|alive)\\b.*\\briver\\b/i",
       "What did the small river do for the city?", "Because a river kept everybody in the city alive, so his name stands for something important.", sk=RD, o="O5", d="VH", ans="A small river kept everybody in the city alive")

# ------------------------------------------------------------------ Lesson 1.6: check your progress (every objective), then reflect
CHK = [F("Check 1 · Feelings: “I get ___ before a big match.” (worried about what is going to happen)", "nervous", "a feeling before something happens", "nervous = worried about what will happen.", sk=FE, o="O1"),
       F("Check 2 · Present perfect: “___ you ___ (finish) your lunch yet?” Type both missing words with a space.", "have finished", "Have you … yet? + past participle", "Have you finished …?", sk=PP, o="O1"),
       F("Check 3 · Present perfect: “I've ___ seen a spider in the cupboard!” (a moment ago)", "just", "a moment ago", "I've just seen …", sk=PP, o="O1"),
       F("Check 4 · Prepositions: “How long does it take to fly ___ Shanghai to Lima?”", "from", "the starting point", "from Shanghai to Lima.", sk=PR, o="O2"),
       F("Check 5 · Prepositions: “We went ___ a school trip to the animal sanctuary.”", "on", "trips and holidays take …", "on a school trip.", sk=PR, o="O2"),
       F("Check 6 · Talks: which phrase starts a talk? “___, I'm going to talk about my hero.” (one word)", "today", "the first word of the model talk", "Today, I'm going to talk about …", sk="Talks and presentations", o="O3"),
       F("Check 7 · Verb patterns: “My mum told me ___ (tidy) my room.”", "to tidy", "tell + person + to + verb", "told me to tidy.", sk=VP, o="O4"),
       F("Check 8 · Tenses: “I ___ (see) a whale last summer.”", "saw", "last summer = finished time", "I saw a whale last summer.", sk=TN, o="O4"),
       F("Check 9 · Nouns: “He showed great ___ when he rescued the cat.” (brave → noun)", "bravery", "brave → ?", "bravery = the quality of being brave.", sk="Vocabulary", o="O4"),
       F("Check 10 · Writing in order: which word adds a fact? “My name is Linh. It is ___ my grandmother's name.”", "also", "a word like too, in the middle of a sentence", "It is also my grandmother's name.", sk=WR, o="O6")]
REFL = W("Reflect. Look at the sentence you have just corrected. Then finish: “Next time, I will check …” (what will you check, and how?)",
         [("says what to check next time", "next time|i will check|i'll check"), ("names a real point (the helper verb, the past participle, yet/just/ever, a preposition, to + verb …)", "has|have|participle|yet|just|ever|preposition|\\bat\\b|\\bon\\b|\\bin\\b|from|to \\+|to\\s+\\w+|tense|past simple")],
         "Next time, I will check the verb after has: it must be the past participle, like found or written.", words=8, sent=(1, 2), sk="Reflection", o="O6", d="M", reflect=True)

T05 = {"title": "Track 05 · A person I admire", "set": "Aliya starts her talk with clues. Her classmates guess who the person is.", "audio": "cup:ge6/track05", "lines": [],
       "pics": [{"e": "👧🎤", "t": "Aliya's talk"}, {"e": "❓", "t": "Who is it?"}]}
TALK = "Talks and presentations"
L13 = [F("Listen to Track 05. Who is the famous person? Type her first name.", "Malala", "The classmate guesses at the end.", "Classmate: I know! It's Malala.", sk="Listening", o="O3", listen=T05),
       F("Listen again. How many girls in the world can't go to school? More than ___ million.", "130|one hundred and thirty|a hundred and thirty", "Listen for the first clue.", "more than 130 million girls", sk="Listening", o="O3", listen=T05),
       MC("Listen again. What does the person campaign for?", "girls' education", ["clean oceans", "children's sport"], o="O3", skill="Listening", listen=T05, reason="a famous activist, who campaigns for girls' education"),
       F("Listen again. Which famous supporter does Aliya name? Type his surname.", "Obama|Barack Obama", "a former US president", "the former US president, Barack Obama", sk="Listening", o="O3", listen=T05),
       F("Talks: which word starts Aliya's talk? “___, I'm going to talk about a famous person.”", "Today", "Look at the first sentence of a talk.", "Today, I'm going to talk about …", sk=TALK, o="O3"),
       F("Talks: finish a talk. “To ___ up, I admire her because she never gave up.”", "sum", "To … up = to finish", "To sum up, …", sk=TALK, o="O3"),
       F("Talks: “She was attacked in 2012. ___ then, she has spoken all over the world.” (one word)", "Since", "Since then + present perfect", "Since then, she has …", (("After", "After then is not English. Which word goes with then + present perfect?"),), sk=TALK, o="O3")]

BANK = {
    "1.3": {"r": L13},
    "1.1": {"r": [LR] + L1 + [PP1, PP2], "p": [WCMP, PP3, PP4, PP5, PP6, PP7, PP8, PP9], "a": [PP10, PP11, PP12, PP13, PP14, PP15, PP16], "m": [PP17, PP18, PP19, PP20]},
    "1.2": {"r": [P1, P2, P3, P4, P5, P6, P7], "p": [P8, P9, P10, P11, P12, P13, P14], "a": [P15, P16, P17, P18, P19, P20]},
    "1.4": {"r": [V1, V2, V3, T1, V4, V6, T2], "p": [V5, V7, T3, T4, T5, W2]},
    "1.5": {"a": [R1, R2, R3, R4]},
    "1.6": {"m": CHK + [REFL]},
}
BANK_KEEP_WRITING = {"1.1": "m", "1.4": "p"}   # the lesson's own writing task (P lines) joins this pool


# ------------------------------------------------------------------ Unit Test (Unit 1): 29 items, 40 marks, about 45 minutes
LIS, REA, USE, WRI = "A · Listening", "B · Reading", "C · Use of English", "D · Writing"


def P(q, sec, pts, teacher=False):
    q = dict(q); q["sec"] = sec; q["pts"] = pts
    if teacher: q["teacher"] = True
    return q


def paper(t1, t2, text, rq, gq, wq):
    """t1, t2 = (listen payload, 4 questions: 3 × 1 mark, the last 2 marks); text = reading context; rq = 8 reading items (6 × 1, 2 × 2);
    gq = 10 Use of English items; wq = 3 writing tasks (2, 2, 6 marks)"""
    out = []
    for L, qs in (t1, t2):
        for i, q in enumerate(qs): q = dict(q); q["listen"] = L; q["skill"] = "Listening"; out.append(P(q, LIS, 2 if i == 3 else 1))
    for i, q in enumerate(rq): q = dict(q); q["ctx"] = text; out.append(P(q, REA, 2 if i >= 6 else 1))
    out += [P(q, USE, 1) for q in gq]
    out += [P(q, WRI, p, teacher=True) for q, p in zip(wq, (2, 2, 6))]
    assert len(out) == 29 and sum(q["pts"] for q in out) == 40, (len(out), sum(q["pts"] for q in out))
    assert sum(1 for q in gq if q["type"] in ("short", "cloze")) >= 8
    return out


LA1 = [F("How does the first boy feel when he makes things in the video game? Type one word.", "excited", "", "I get excited when I make things.", sk="Listening"),
       MC("Why does the first boy think the game is awesome?", "You can build cool buildings and whole new worlds.", ["You can play it with your grandma.", "It teaches you about animals."], reason="You can build really cool buildings and whole new worlds."),
       F("How does the scorpion photo make the first boy feel? Type one word.", "scared", "", "That makes me feel scared.", sk="Listening"),
       C("Complete the reason. (2 marks)", "His uncle was {0} by a scorpion in the {1} and had to go to hospital.", ["bitten", "desert"], "", "bitten / desert", sk="Listening")]
LA2 = [F("What have both boys drawn? Type one word.", "football|a football", "", "we've both drawn a football", sk="Listening"),
       F("Who does the first boy like watching football with? Type: his ___.", "dad|father", "", "with my dad", sk="Listening"),
       MC("What does the second boy prefer?", "playing football", ["watching football on TV", "going to games with his dad"], reason="I like watching football too, but I prefer playing it."),
       C("Complete the summary. (2 marks)", "The first boy wrote '{0}' because unkind people make him angry. The second boy wrote '{1}', which is similar.", ["mean", "bully"], "", "mean / bully", sk="Listening")]
LB1 = [F("How do most animals make the second boy feel? Type one word.", "happy", "", "they make me feel happy", sk="Listening"),
       MC("Where did the second boy watch a documentary about the Arctic?", "in class", ["at home", "at the zoo"], reason="a documentary I watched in class"),
       F("What does the second boy say about the scorpion? It's so ___.", "cool", "", "that's so cool", sk="Listening"),
       C("Complete the reason. (2 marks)", "Pollution causes {0} to melt in the Arctic, so polar bears can't hunt and they {1}.", ["ice", "starve"], "", "ice / starve", sk="Listening")]
LB2 = [F("What makes the first boy excited at football games? The big ___ and the chanting.", "crowds|crowd", "", "the big crowds and the chanting", sk="Listening"),
       F("How does the second boy feel before a match? Type one word.", "nervous", "", "I get nervous before a match", sk="Listening"),
       MC("When does the second boy feel really happy?", "when his team wins", ["when he watches with his dad", "when the crowd chants"], reason="I feel really happy when we win."),
       C("Complete the summary. (2 marks)", "One difference: the first boy really likes {0} football, but the second boy prefers {1} it.", ["watching", "playing"], "", "watching / playing", sk="Listening")]

TXA = """The Lighthouse Club
Ana has lived on Gull Island for three weeks. Before that, she lived in a flat in the centre of a busy city, where the only water she saw was in the swimming pool.
On her first day at the island school, a girl called Pia asked her to join the Lighthouse Club. 'We meet at the lighthouse every Saturday,' Pia said. 'We count the seabirds and clean the beach.' Ana said she would think about it. She did not tell Pia that she had never been inside a lighthouse, or that she was afraid of the dark stairs she imagined.
On Saturday, Ana stood at the bottom of the lighthouse for a long time. Then Pia's grandfather, who has kept the lighthouse for forty years, gave her a torch. 'One hundred and twelve steps,' he said. 'Count them out loud. It helps.'
At the top, the wind pulled at her hair. The whole island was below her, and the sea went on and on. Ana counted forty-one seabirds that morning, more than anyone else. When she came down, she wrote her name in the club book in her best handwriting."""
TXB = """The Night Market Map
Omar has lived in Port Lumen for a month. His family moved there from a small village in the mountains, where everybody knew everybody.
At school, his teacher asked him to help with a project: a map of the night market for new families. 'You can see the city with new eyes,' she said. Omar was not sure. The market was loud, the streets were narrow, and he had already got lost twice.
On Friday evening he went with his older sister, Hala. She told him to walk slowly and draw only what he could see. He drew the fruit stalls at the entrance, the lantern shop on the corner and the noodle stand in the middle, where the steam made the lights look soft.
By nine o'clock his notebook was full. On Monday his teacher put the map on the classroom wall. A new girl stood in front of it for a long time, then asked Omar to show her the noodle stand. For the first time, he knew the way."""
RA = [MC("How long has Ana lived on Gull Island?", "for three weeks", ["for forty years", "since she was born"], reason="Ana has lived on Gull Island for three weeks."),
      F("Where did Ana live before? Type the missing words: in a flat in the centre of a ___.", "busy city|city", "", "in a flat in the centre of a busy city", sk="Reading"),
      F("Who asked Ana to join the club? Type the name.", "Pia", "", "a girl called Pia asked her to join", sk="Reading"),
      MC("What does the club do?", "It counts seabirds and cleans the beach.", ["It paints the lighthouse.", "It sails round the island."], reason="We count the seabirds and clean the beach."),
      F("What did Pia's grandfather give Ana? Type one word.", "torch|a torch", "", "gave her a torch", sk="Reading"),
      MC("Why did the grandfather tell Ana to count the steps out loud?", "to help her feel less afraid", ["to test her maths", "to wake up the birds"], reason="Count them out loud. It helps. – she was afraid of the dark stairs."),
      C("Inference with evidence (2 marks): How did Ana feel before she went up? Type one feeling, then copy the words that show it.", "{0}. The words that show it: “{1}”", ["/^\\s*(nervous|afraid|scared|worried|frightened)\\s*$/i || nervous", "/(afraid of the dark stairs|stood at the bottom of the lighthouse for a long time|never been inside a lighthouse)/i || afraid of the dark stairs"], "", "nervous / afraid – “she was afraid of the dark stairs” or “stood at the bottom … for a long time”.", sk="Reading"),
      C("Inference with evidence (2 marks): How did Ana feel at the end? Type one feeling, then copy the words that show it.", "{0}. The words that show it: “{1}”", ["/^\\s*(proud|happy|pleased|confident)\\s*$/i || proud", "/(in her best handwriting|wrote her name in the club book|more than anyone else)/i || she wrote her name in the club book in her best handwriting"], "", "proud – “she wrote her name in the club book in her best handwriting”.", sk="Reading")]
RB = [MC("How long has Omar lived in Port Lumen?", "for a month", ["for a year", "since he was born"], reason="Omar has lived in Port Lumen for a month."),
      F("Where did Omar's family live before? Type: in a small village in the ___.", "mountains", "", "a small village in the mountains", sk="Reading"),
      F("What did the teacher ask Omar to make? Type: a map of the ___.", "night market", "", "a map of the night market", sk="Reading"),
      MC("Who went to the market with Omar?", "his older sister, Hala", ["his teacher", "a new girl"], reason="he went with his older sister, Hala"),
      F("What was in the middle of the market? Type: the ___ stand.", "noodle", "", "the noodle stand in the middle", sk="Reading"),
      MC("Why did Hala tell Omar to walk slowly?", "so he could draw only what he could see", ["because the market was closing", "because she was tired"], reason="told him to walk slowly and draw only what he could see"),
      C("Inference with evidence (2 marks): How did Omar feel about the project at first? Type one feeling, then copy the words that show it.", "{0}. The words that show it: “{1}”", ["/^\\s*(unsure|nervous|worried|uncertain|doubtful)\\s*$/i || unsure", "/(was not sure|had already got lost twice|the market was loud)/i || Omar was not sure"], "", "unsure – “Omar was not sure” / “he had already got lost twice”.", sk="Reading"),
      C("Inference with evidence (2 marks): How did Omar feel at the end? Type one feeling, then copy the words that show it.", "{0}. The words that show it: “{1}”", ["/^\\s*(proud|happy|confident|pleased)\\s*$/i || proud", "/(for the first time, he knew the way|he knew the way|put the map on the classroom wall)/i || For the first time, he knew the way"], "", "proud / confident – “For the first time, he knew the way.”", sk="Reading")]

GA = [F("Use of English: Leo ___ (just / climb) the old tower.", "has just climbed", "", "has just climbed", sk=PP),
      F("Use of English: Have you ___ (ever / eat) a dragon fruit?", "ever eaten", "", "Have you ever eaten …?", sk=PP),
      F("Use of English: We ___ (not / see) the new film yet.", "have not seen", "", "We haven't seen it yet.", sk=PP),
      F("Use of English: “Is the cake ready?” “No, it hasn't finished baking ___.”", "yet", "", "yet at the end of a negative.", sk=PP),
      F("Use of English: The ferry stops ___ the harbour. (an exact place)", "at", "", "at the harbour", sk=PR, o="O2"),
      F("Use of English: My grandparents live ___ a small island.", "on", "", "on an island", sk=PR, o="O2"),
      C("Use of English: origin or where now?", "Hugo is {0} Brazil, but he goes to school {1} Japan.", ["from", "in"], "", "from Brazil, in Japan", sk=PR, o="O2"),
      C("Use of English: introduce, then give the detail.", "I {0} (meet) a famous singer! I {1} (meet) her at the airport last week.", ["have met", "met"], "", "have met (experience) … met her last week (finished time)", sk=TN, o="O4"),
      F("Use of English: Type the whole sentence correctly: “I have seen a dolphin yesterday.”", "I saw a dolphin yesterday", "", "yesterday → past simple: I saw a dolphin yesterday.", sk=TN, o="O4"),
      F("Use of English: My coach persuaded me ___ (enter) the race.", "to enter", "", "persuade + person + to + verb", sk=VP, o="O4")]
GB = [F("Use of English: Noor ___ (just / open) the secret door.", "has just opened", "", "has just opened", sk=PP),
      F("Use of English: Have you ___ (ever / swim) in a lake?", "ever swum", "", "Have you ever swum …? swim → swam → swum.", sk=PP),
      F("Use of English: They ___ (not / finish) the puzzle yet.", "have not finished", "", "They haven't finished it yet.", sk=PP),
      F("Use of English: “Have you ___ been to a castle?” “Yes, twice.”", "ever", "", "Have you ever been …?", sk=PP),
      F("Use of English: Let's meet ___ the bus stop. (an exact place)", "at", "", "at the bus stop", sk=PR, o="O2"),
      F("Use of English: Are you ___ the train yet?", "on", "", "on the train", sk=PR, o="O2"),
      C("Use of English: origin or where now?", "Aiko is {0} Japan, but now she lives {1} Canada.", ["from", "in"], "", "from Japan, in Canada", sk=PR, o="O2"),
      C("Use of English: introduce, then give the detail.", "My sister {0} (win) a medal! She {1} (win) it at the swimming gala on Saturday.", ["has won", "won"], "", "has won … won it on Saturday", sk=TN, o="O4"),
      F("Use of English: Type the whole sentence correctly: “We have gone to Paris in 2024.”", "We went to Paris in 2024", "", "in 2024 → past simple: We went to Paris in 2024.", sk=TN, o="O4"),
      F("Use of English: Mum told us ___ (wait) by the door.", "to wait", "", "tell + person + to + verb", sk=VP, o="O4")]

def writing_set(sfx):
    q27 = W(f"Q27 (2 marks). Write ONE question to ask a friend about an experience. Use ever and the present perfect.{sfx}",
            [("a question that starts with Have/Has and uses ever", "^\\s*(have|has)\\b.*\\bever\\b"), ("a correct past participle after ever", "\\bever\\s+(been|seen|eaten|flown|ridden|swum|met|tried|visited|climbed|made|played|heard|had|done|gone|written|read|\\w+ed)\\b")],
            "Have you ever ridden a camel?", words=4, sent=(1, 1))
    q28 = W(f"Q28 (2 marks). Write a short message to a new classmate: say where you are from and where to meet tomorrow. Use from and at.{sfx}",
            [("says where the writer is from with from + place", "\\bfrom\\s+[A-Za-z]"), ("says where to meet with at + an exact place", "\\bmeet\\b.*\\bat\\s+")],
            "Hi Leo, I'm from Thailand. Let's meet at the library door at ten o'clock tomorrow.", words=10, sent=(2, 2), o="O2")
    q29 = W(f"Q29 (6 marks). Write a story about the first time you did something (70–90 words). Give it a title. Begin with the present perfect, then use the past simple for the details. Say how you felt.{sfx}",
            [("Content: says clearly what the writer did for the first time", "first time|first|never|for the first"), ("Content: says how the writer felt and why", "felt|feel|nervous|proud|excited|scared|terrified|happy|amazed|because"),
             ("Organisation: has a title and a clear beginning, middle and end", "\\n|title|^\\s*[A-Z][^.!?\\n]{2,40}\\n"), ("Organisation: links ideas in order (first, then, after that, finally, when)", "\\b(first|then|after that|afterwards|finally|in the end|when|later)\\b"),
             ("Language: present perfect to introduce (have/has + past participle)", "\\b(have|has|[’']ve|[’']s)\\s+(never\\s+|just\\s+|only\\s+|ever\\s+)?\\w+(ed|en|wn|un|ung|ought|ound|one|een)\\b"), ("Language: past simple for the details (a finished time: last year, when I was …)", "\\b(last|ago|when i was|yesterday|in 20\\d\\d)\\b")],
            "My First Dive\nI have only dived into deep water once. Last summer my cousin persuaded me to jump from the big board at the city pool. First I stood at the edge for a long time because I was terrified. Then I looked down, closed my eyes and jumped. The water was cold, but when I came up everybody was clapping. I felt so proud of myself! Since then, I have been back to the pool five times.",
            words=60, sent=(5, 10), o="O4")
    return [q27, q28, q29]


TESTS = {1: (paper((T01, LA1), (T03, LA2), TXA, RA, GA, writing_set("")), paper((T01, LB1), (T03, LB2), TXB, RB, GB, writing_set("")))}


# ------------------------------------------------------------------ Units 2–9 (one module each)
for _n in range(2, 10):
    try: _m = __import__(f"bank6_u{_n}")
    except ImportError: continue
    BANK.update(_m.BANK); TESTS.update(_m.TESTS)


# ------------------------------------------------------------------ Stage 7–9 standard (up6_uN.py): pause questions, Reading rounds, full typed practice
READ, STOPS = {}, {}
for _n in range(1, 10):
    try: _m = __import__(f"up6_u{_n}")
    except ImportError: continue
    READ.update(getattr(_m, "READ", {})); STOPS.update(getattr(_m, "STOPS", {}))
    for _sid, _pools in getattr(_m, "MORE", {}).items():
        _b = BANK.setdefault(_sid, {})
        for _k, _qs in _pools.items():
            if _k.endswith("+"): _b[_k[0]] = _b.get(_k[0], []) + _qs   # add to the pool
            else: _b[_k] = _qs                                          # replace the pool
