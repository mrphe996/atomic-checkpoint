# -*- coding: utf-8 -*-
"""Stage 5 Unit 6 · Space Explorers: comparing with as … as / not as … as (6.1), reported speech (6.2).
Tracks 15, 13 (practice), 30, 38 (Unit Test)."""
from ekit import MC
from bank6 import F, C, W, paper

AA, RS, LI, RD = "as … as", "Reported speech", "Listening", "Reading"
HR = "Plan first. Then check: as + adjective + as; in reported speech, move the verb one step back (is → was, can → could, will → would) and change I → he / she."
EV = "{0}. The words that show it: “{1}”"

# ------------------------------------------------------------------ Lesson 6.1: as … as (Track 15 · London, past and present)
T15 = {"title": "Track 15 · London, past and present", "set": "A student compares two photos of central London: one from 1910 and one from today.", "audio": "cup:ge5/track15", "lines": [],
       "pics": [{"e": "🚌🎩", "t": "Photo 1 · long ago"}, {"e": "🚕🚦🚇", "t": "Photo 2 · today"}]}
L1 = [F("Listen to Track 15. Which year is the old photo from? Type a number.", "1910", "Listen to Part 1.", "This is a photo from the year 1910.", sk=LI),
      MC("Listen again. What did passengers climb to get to the top deck of the old bus?", "spiral stairs", ["a ladder", "a lift"], o="O1", skill=LI, reason="the spiral stairs that the passengers climb to get to the top deck"),
      MC("Listen again. What didn't the top deck of the old bus have?", "a roof", ["seats", "windows"], o="O1", skill=LI, reason="The top deck has no roof."),
      F("Listen again. The big black taxis are called Hackney ___.", "Cabs|cab", "another word for taxis", "big black taxis called Hackney Cabs", sk=LI),
      C("Listen again and compare: in the modern photo, the streets are not {0} crowded {1} in the older photo.", "The streets are not {0} crowded {1} in the older photo.", ["as", "as"],
        "not … adjective … : the same small word twice", "not as crowded as: not as + adjective + as.", (("so", "In this unit use not as … as."), ("than", "than goes with -er words. Here: as … as.")), sk=AA),
      MC("Listen again. Why does the speaker prefer modern London?", "It's easier to travel around because of the underground.", ["The buses have no roof.", "There are more old cars."], o="O1", skill=LI,
         reason="it's easier to travel around now as we have the underground"),
      MC("Listen again. What makes it easier to control the traffic today?", "traffic lights", ["police officers", "bicycles"], o="O1", skill=LI, reason="there are traffic lights, which means it's easier to control the traffic")]
for q in L1: q["listen"] = T15
P1 = C("Example: Kai is 140 cm. Mira is 140 cm. → Kai is as tall as Mira.\nNow you: Venus is almost the same size as Earth.", "Venus is almost {0} big {1} Earth.", ["as", "as"],
       "the same → as + adjective + as", "as big as: two things are (almost) the same.", (("than", "than is for -er comparisons. The same → as … as."),), sk=AA)
P2 = F("Mars is not as hot ___ Venus.", "as", "not as … ?", "not as hot as: the second word is as too.", (("than", "With not as … the second word is as, not than."),), sk=AA)
P3 = F("A day on Mars is almost as ___ as a day on Earth. (the opposite of short)", "long", "as + adjective + as", "as long as: as + adjective + as.", (("longer", "Use the plain adjective after as: long, not longer."),), sk=AA)
P4 = MC("Kai is 140 cm. Mira is 140 cm. Which sentence is true?", "Kai is as tall as Mira.", ["Kai is taller than Mira.", "Kai is not as tall as Mira."], o="O1", skill=AA, reason="The same height → as tall as.")
P5 = MC("The rocket goes at 500 km/h. The space bus goes at 200 km/h. Which sentence is true?", "The space bus is not as fast as the rocket.", ["The space bus is as fast as the rocket.", "The rocket is not as fast as the space bus."], o="O1", skill=AA,
        reason="200 is less than 500 → the bus is not as fast as the rocket.")
P6 = F("Find the mistake. Type the whole sentence correctly: “My bike is as fast than yours.”", "My bike is as fast as yours", "as … ?", "as fast as: as + adjective + as.", sk=AA, d="H")
P7 = F("Find the mistake. Type the whole sentence correctly: “Mercury is not as bigger as Earth.”", "Mercury is not as big as Earth", "After as use the plain adjective.", "not as big as (not bigger).", sk=AA, d="H")
P8 = F("Rewrite with not as … as: “Mars is smaller than Earth.” → Mars is not …", "Mars is not as big as Earth|Mars isn't as big as Earth|Mars is not as large as Earth|Mars isn't as large as Earth",
       "smaller → not as big as", "Mars is not as big as Earth: smaller than = not as big as.", (("Mars is not as small as Earth", "Check the meaning: Mars is smaller, so it is NOT as big."),), sk=AA, d="H")
P9 = F("Rewrite with as … as: “The old bus and the new bus are the same length.” → The old bus is …", "The old bus is as long as the new bus|The old bus is as long as the new one", "the same length → as long as",
       "The old bus is as long as the new bus.", sk=AA, d="H")
P10 = C("Compare the two cities from Track 14.", "Shanghai is crowded and noisy. The village in Italy is not {0} noisy {1} Shanghai. It is {2} peaceful {3} a library!", ["as", "as", "as", "as"],
        "not as … as (different) / as … as (the same)", "not as noisy as Shanghai / as peaceful as a library", sk=AA, d="H")
P11 = F("Write one sentence comparing two people in your family with as … as or not as … as.", "/\\b(not\\s+as|isn['’]t\\s+as|as)\\s+\\w+\\s+as\\b/i", "My brother is not as tall as my dad.",
        "My sister is not as tall as me.", sk=AA, d="H", ans="My sister is not as tall as me")
P12 = W("Compare your town today with your town long ago (3 sentences). Use as … as or not as … as twice.",
        [("talks about long ago and today", "long ago|years ago|in the past|before|today|now"), ("uses as / not as + adjective + as", "\\bas\\s+\\w+\\s+as\\b"),
         ("uses it a second time", "\\bas\\s+\\w+\\s+as\\b[\\s\\S]*\\bas\\s+\\w+\\s+as\\b")],
        "Long ago, my town was not as busy as it is today. The streets were not as noisy, because there were no motorbikes. But the market is as colourful as it was a hundred years ago.", words=25, sent=(3, 4), d="VH", hint=HR)
P13 = W("Track 15: the speaker prefers modern London. Write 2–3 sentences about a place you know: do you prefer it now or in the past? Use as … as once.",
        [("gives a preference", "prefer|like|better|i think"), ("uses as / not as + adjective + as", "\\bas\\s+\\w+\\s+as\\b"), ("gives a reason", "because|so|as there|since")],
        "I prefer my school now. In the past the classrooms were not as bright as they are today, because there were no big windows.", words=18, sent=(2, 3), d="VH", hint=HR)
P14 = F("Jupiter is much bigger than Earth. Earth is not ___ big ___ Jupiter. Type the two missing words with a space.", "as as", "not … big …", "Earth is not as big as Jupiter.", sk=AA)
P15 = F("Find the mistake. Type the whole sentence correctly: “Neptune is as cold like Uranus.”", "Neptune is as cold as Uranus", "as … ?", "as cold as.", sk=AA, d="H")
P16 = MC("Which sentence means the same as “The Moon is smaller than Earth”?", "The Moon is not as big as Earth.", ["The Moon is as big as Earth.", "Earth is not as big as the Moon."], o="O1", skill=AA,
         reason="smaller than = not as big as.")
P17 = C("Complete the fact file.", "Saturn is almost {0} big {1} Jupiter, but it is not {2} heavy {3} Jupiter.", ["as", "as", "as", "as"], "as … as (nearly the same) / not as … as (different)",
        "almost as big as / not as heavy as", sk=AA, d="VH")
P18 = F("Rewrite with as … as: “Mira and Kai are the same age.” → Mira is …", "Mira is as old as Kai|Mira's as old as Kai", "the same age → as old as", "Mira is as old as Kai.", sk=AA, d="H")
P19 = F("Find the mistake. Type the whole sentence correctly: “Today the city is not so crowded than in 1910.”", "Today the city is not as crowded as in 1910|Today the city isn't as crowded as in 1910",
        "not as … as", "not as crowded as.", sk=AA, d="H")

# ------------------------------------------------------------------ Lesson 6.2: reported speech (Track 13 · Meet the children)
T13 = {"title": "Track 13 · Meet the children", "set": "Three children answer questions about themselves.", "audio": "cup:ge5/track13", "lines": [],
       "pics": [{"e": "👧🎻👧", "t": "Speaker 1 and her sister"}, {"e": "👧🏀👧", "t": "Speaker 2 and her sister"}, {"e": "👦🏄👦", "t": "Speaker 3 and his brother"}]}
L2 = [MC("Listen to Track 13, Speaker 1. Which hobby does she prefer?", "playing the violin", ["skating", "reading"], o="O2", skill=LI, reason="I quite like skating, but I prefer playing the violin."),
      F("Listen again and report: “I'm really shy.” → She said that she ___ really shy.", "was", "is / am → one step back", "She said that she was really shy: am → was.", (("is", "Move the verb one step back: am / is → was."), ("were", "she → was.")), sk=RS),
      MC("Listen again. Speaker 2: where is Maria from?", "Mexico", ["Spain", "Argentina"], o="O2", skill=LI, reason="I'm from Mexico."),
      F("Listen again and report: “My sister is a bit lazy.” → Maria said that her sister ___ a bit lazy.", "was", "is → ?", "her sister was a bit lazy: is → was.", (("is", "Move the verb one step back: is → was."),), sk=RS),
      F("Listen again. Speaker 3: how old is Brad's little brother? Type a number.", "8|eight", "Listen for Here he is.", "My little brother Tom. He's eight.", sk=LI),
      F("Listen again and report: “I can go surfing every day.” → Brad said that he ___ go surfing every day.", "could", "can → ?", "Brad said that he could go: can → could.", (("can", "Move the verb one step back: can → could."),), sk=RS),
      MC("Listen again. What do Brad's friends think he is like?", "cheerful and sociable", ["shy and quiet", "lazy and grumpy"], o="O2", skill=LI, reason="they think I'm a cheerful and a sociable person")]
for q in L2: q["listen"] = T13
S1 = F("Example: “Mars is cold,” she said. → She said that Mars was cold.\nNow you: “The rocket is ready,” said Astro. → Astro said that the rocket ___ ready.", "was", "is → one step back", "is → was.",
       (("is", "Move the verb one step back: is → was."),), sk=RS, o="O2")
S2 = F("“I can fix it,” said Bolt. → Bolt said that he ___ fix it.", "could", "can → ?", "can → could.", (("can", "can → could."),), sk=RS, o="O2")
S3 = F("“We will win,” they said. → They said that they ___ win.", "would", "will → ?", "will → would.", (("will", "will → would."),), sk=RS, o="O2")
S4 = F("“I like pizza,” said Kai. → Kai said that he ___ pizza.", "liked", "present simple → past simple", "like → liked.", (("likes", "Move the verb one step back: like → liked."),), sk=RS, o="O2")
S5 = F("“I am tired,” said Mira. → Mira said that ___ was tired. (the pronoun)", "she", "I → he or she?", "I → she (Mira).", (("i", "Change the pronoun: Mira → she."),), sk=RS, o="O2")
S6 = F("Astro ___ us that the trip was safe. (said / told)", "told", "Which verb is followed by a person (us)?", "told + person: Astro told us that …", (("said", "said is not followed by a person: said that … / told us that …"),), sk=RS, o="O2")
S7 = F("Mira ___ that she loved the stars. (said / told)", "said", "No person after the gap.", "said that: no person after said.", (("told", "told needs a person after it (told me / told us)."),), sk=RS, o="O2")
S8 = MC("“I live on Planet Pip,” said the alien. Which report is correct?", "The alien said that it lived on Planet Pip.", ["The alien said that I live on Planet Pip.", "The alien said that it lives on Planet Pips."], o="O2", skill=RS,
        reason="I → it, live → lived.")
S9 = F("Report it: “I am hungry,” said Kai. → Kai said that …", "/^\\s*(kai said (that )?)?he was hungry\\s*\\.?\\s*$/i", "I → he; am → was", "Kai said that he was hungry.", sk=RS, o="O2", d="H", ans="he was hungry")
S10 = F("Report it: “We can see the rings,” said the children. → The children said that …", "/^\\s*(the children said (that )?)?they could see the rings\\s*\\.?\\s*$/i", "we → they; can → could", "The children said that they could see the rings.", sk=RS, o="O2", d="H",
        ans="they could see the rings")
S11 = F("Find the mistake. Type the whole sentence correctly: “She told that Mars was cold.”", "She said that Mars was cold|She told us that Mars was cold|She told me that Mars was cold", "told needs a person – or use said.",
        "She said that … / She told us that …", sk=RS, o="O2", d="H")
S12 = F("Find the mistake. Type the whole sentence correctly: “Bolt said that he can speak twelve languages.”", "Bolt said that he could speak twelve languages", "can → ?", "could: move the verb one step back.", sk=RS, o="O2", d="H")
S13 = C("Report the interview.", "Brad said that he {0} 11 years old and that he {1} crazy about surfing. He told us that he {2} (can) go every day.", ["was", "was", "could"], "is / am → was; can → could",
        "was / was / could", sk=RS, o="O2", d="VH")
S14 = W("Interview a friend or family member (two questions). Then report their answers in 2–3 sentences.",
        [("reports with said (that) or told me (that)", "\\b(said|told (me|us|him|her))\\b"), ("moves a verb one step back (was, could, would, liked …)", "\\b(was|were|could|would|liked|loved|lived|had|wanted|went)\\b"), ("changes the pronoun (he / she / they)", "\\b(he|she|they)\\b")],
        "I asked my brother about his hobbies. He said that he loved football and that he could play every Saturday. He told me that he would be in the school team next year.", words=25, sent=(2, 4), o="O2", d="VH", hint=HR)
CHK = [F("Check 1 · as … as: “My bag is as heavy ___ yours.”", "as", "as … as", "as heavy as", sk=AA, o="O1"),
       F("Check 2 · not as … as: “Mars is not as ___ as Jupiter.” (the opposite of small)", "big|large", "plain adjective", "not as big as", sk=AA, o="O1"),
       F("Check 3 · Reported speech: “I am happy,” she said. → She said that she ___ happy.", "was", "am → was", "was", sk=RS, o="O2"),
       F("Check 4 · Reported speech: “I can swim,” he said. → He said that he ___ swim.", "could", "can → could", "could", sk=RS, o="O2"),
       F("Check 5 · Reported speech: “It will rain,” they said. → They said that it ___ rain.", "would", "will → would", "would", sk=RS, o="O2"),
       F("Check 6 · said or told? “Astro ___ me a story.”", "told", "a person after the gap", "told me", sk=RS, o="O2")]
REFL = W("Reflect. Look at a sentence you have just corrected. Then finish: “Next time, I will check …” (what will you check, and how?)",
         [("says what to check next time", "next time|i will check|i'll check"), ("names a real point (as … as, one step back, the pronoun, said / told …)", "as|back|was|could|would|pronoun|said|told|he|she")],
         "Next time, I will check that I move the verb one step back, like can → could, and change I to he or she.", words=8, sent=(1, 2), sk="Reflection", o="O2", d="M", reflect=True)

BANK = {
    "6.1": {"r": L1, "p": [P1, P2, P3, P4, P5, P14, P16, P13], "a": [P6, P7, P8, P9, P10, P11, P15], "m": [P17, P18, P19, P12]},
    "6.2": {"r": L2, "p": [S1, S2, S3, S4, S5, S6, S7, S8], "a": [S9, S10, S11, S12, S13, S14], "m": CHK + [REFL]},
}

# ------------------------------------------------------------------ Unit Test (Unit 6)
T30 = {"title": "Track 30 · A secret on the Endeavour", "set": "The start of a story about Captain Cook's famous voyage.", "audio": "cup:ge5/track30", "lines": [],
       "pics": [{"e": "⛵🌊", "t": "A sailing ship"}, {"e": "🧭🗺️", "t": "A voyage"}, {"e": "👦📓", "t": "A journal"}]}
T38 = {"title": "Track 38 · What do I do?", "set": "Four people talk about their jobs, but they don't say the names of the jobs.", "audio": "cup:ge5/track38", "lines": [],
       "pics": [{"e": "1️⃣", "t": "Speaker 1"}, {"e": "2️⃣", "t": "Speaker 2"}, {"e": "3️⃣", "t": "Speaker 3"}, {"e": "4️⃣", "t": "Speaker 4"}]}
LA1 = [F("In which year did Captain Cook set sail? Type a number.", "1768", "", "in the summer of 1768", sk=LI),
       MC("What was the name of the ship?", "HMS Endeavour", ["HMS Discovery", "HMS Victory"], reason="set sail from England on the HMS Endeavour"),
       MC("How long was the journey?", "three years", ["three months", "three weeks"], reason="on a three-year journey"),
       C("Complete the summary. (2 marks)", "A young boy called Nicholas {0} was hiding on the ship. He wrote about the voyage in his {1}.", ["Young", "journal|diary"], "", "Young / journal", sk=LI)]
LB1 = [MC("Which country did the ship sail from?", "England", ["Australia", "Spain"], reason="set sail from England"),
       MC("What did the voyage hope to discover?", "an unknown continent on the other side of the world", ["a new kind of animal", "a lost city of gold"], reason="to discover an unknown continent on the other side of the world"),
       MC("Did most of the crew know about the boy?", "No – he was hiding.", ["Yes – he was the captain's son.", "Yes – he was a sailor."], reason="Most of the crew didn't know that a young boy … was hiding on the ship."),
       C("Complete the summary. (2 marks)", "His journal was full of tales of hurricanes, disease, new lands and strange {0}. The speaker calls the boy {1} (a word that means brave).", ["animals", "courageous"], "", "animals / courageous", sk=LI)]
LA2 = [MC("Which job does Speaker 1 probably do?", "an explorer", ["an artist", "a film director"], reason="I like to discover and find out about different parts of the world … brave and determined"),
       MC("What did Speaker 2 win competitions for at school?", "drawings and paintings", ["running races", "science projects"], reason="I used to win competitions for my drawings and paintings"),
       MC("What does Speaker 3 spend hours doing?", "experiments", ["drawing maps", "acting"], reason="I like to spend hours doing experiments and observing things"),
       C("Complete the summary. (2 marks)", "Speaker 4 directs actors during {0}. In that job you need to be positive, creative and fun to work {1}.", ["filming", "with"], "", "filming / with", sk=LI)]
LB2 = [F("Speaker 1 says you need to be brave and ___.", "determined", "", "you need to be brave and determined to succeed", sk=LI),
       MC("Which job does Speaker 2 probably do?", "an artist", ["a scientist", "an explorer"], reason="drawings and paintings … very creative"),
       MC("Which job does Speaker 3 probably do?", "a scientist", ["an actor", "a pilot"], reason="experiments … find solutions … determined and intelligent"),
       C("Reported speech (2 marks): complete the report.", "Speaker 4 said that he {0} large groups of actors and that they {1} to do lots of takes.", ["directed", "had"], "", "direct → directed / have to → had to", sk=RS)]

TXA = """Two Planets: Kai and Mira's Notes
Kai and Mira have visited many planets on their journey. Here are their notes on two of them.
Planet Frost is a small, icy planet. A day there lasts 30 hours, so it is not as short as a day on Earth. The temperature is usually minus 40 °C, and the wind is strong enough to knock you over. Frost has one moon, which is as bright as our Moon.
Planet Bloom is about as big as Earth. It is not as cold as Frost – in summer it can reach 25 °C. Its flowers grow as tall as trees, and the air smells of honey. Bloom has three moons, so its nights are never completely dark.
Which planet would we choose to live on? Bloom, of course – but Astro says Frost is the best place in the galaxy to watch shooting stars."""
TXB = """Should Robots Teach Children?
On Station Nova, the school has no teacher this year. Some people want Bolt, the station robot, to teach the children. Is it a good idea?
Arguments for: Astro said that robots never got tired or angry. He told us that Bolt could speak twelve languages and knew every fact in the station library. Kai said he would like a teacher who could fix his bike, too!
Arguments against: The station doctor said that children needed people, not machines. She told us that a good teacher understood when a child was sad. Mira said that Bolt was kind, but he couldn't tell a joke without his lights turning pink.
Conclusion: A robot teacher has some good points, but it might not be able to give children everything they need. What do you think?"""
RA = [MC("What kind of planet is Frost?", "small and icy", ["large and hot", "covered in flowers"], reason="Planet Frost is a small, icy planet."),
      F("How many hours does a day last on Frost? Type a number.", "30|thirty", "", "A day there lasts 30 hours.", sk=RD),
      F("How many moons does Bloom have? Type a number.", "3|three", "", "Bloom has three moons.", sk=RD),
      MC("Which sentence is true?", "Bloom is about as big as Earth.", ["Bloom is as cold as Frost.", "Frost is as big as Earth."], reason="Planet Bloom is about as big as Earth."),
      F("What does the air on Bloom smell of? Type one word.", "honey", "", "the air smells of honey", sk=RD),
      MC("Why are Bloom's nights never completely dark?", "It has three moons.", ["Its flowers glow.", "The Sun never sets."], reason="Bloom has three moons, so its nights are never completely dark."),
      C("Compare (2 marks): is Bloom as cold as Frost? Type yes or no, then copy the words that show it.", EV, ["no", "/(it is not as cold as frost|not as cold as frost)/i || It is not as cold as Frost"], "", "no – “It is not as cold as Frost”.", sk=RD),
      C("Opinion (2 marks): which planet would Kai and Mira choose to live on? Type the name, then copy the words that show it.", EV, ["Bloom", "/bloom, of course/i || Bloom, of course"], "", "Bloom – “Bloom, of course”.", sk=RD)]
RB = [MC("Why does the school need a teacher?", "It has no teacher this year.", ["The teacher is on holiday.", "There are too many children."], reason="the school has no teacher this year"),
      F("How many languages can Bolt speak? Type a number.", "12|twelve", "", "Bolt could speak twelve languages", sk=RD),
      MC("What did Astro say about robots?", "They never got tired or angry.", ["They were funnier than people.", "They needed a lot of sleep."], reason="Astro said that robots never got tired or angry."),
      F("What would Kai like a teacher to fix? Type one word.", "bike|his bike", "", "a teacher who could fix his bike", sk=RD),
      MC("Who said that children needed people, not machines?", "the station doctor", ["Mira", "Astro"], reason="The station doctor said that children needed people, not machines."),
      MC("What does the conclusion say?", "A robot teacher has good points, but might not give children everything they need.", ["Bolt must be the teacher.", "Robots should never go to school."], reason="has some good points, but it might not be able to give children everything they need"),
      C("Reported speech (2 marks): what did the doctor say a good teacher understood? Complete: when a child was …, then copy the words that show it.", EV,
        ["sad", "/a good teacher understood when a child was sad/i || a good teacher understood when a child was sad"], "", "sad – “a good teacher understood when a child was sad”.", sk=RD),
      C("Balance (2 marks): does the text only give reasons FOR robot teachers? Type yes or no, then copy the heading that shows it.", EV, ["no", "/arguments against/i || Arguments against"], "", "no – there is a section called “Arguments against”.", sk=RD)]

GA = [C("Use of English: complete the sentence.", "Venus is almost {0} big {1} Earth.", ["as", "as"], "", "as big as", sk=AA),
      F("Use of English: Mars is not as hot ___ Venus.", "as", "", "not as hot as", sk=AA),
      F("Use of English: Rewrite with not as … as: “Mars is smaller than Earth.” → Mars is not …", "Mars is not as big as Earth|Mars isn't as big as Earth|Mars is not as large as Earth|Mars isn't as large as Earth", "", "not as big as", sk=AA),
      F("Use of English: Type the whole sentence correctly: “My bike is as fast than yours.”", "My bike is as fast as yours", "", "as fast as", sk=AA),
      MC("Use of English: Kai is 140 cm. Mira is 140 cm. Which sentence is true?", "Kai is as tall as Mira.", ["Kai is taller than Mira.", "Kai is not as tall as Mira."], reason="the same → as … as"),
      F("Use of English: “Mars is cold,” she said. → She said that Mars ___ cold.", "was", "", "is → was", sk=RS, o="O2"),
      F("Use of English: “I can fix it,” said Bolt. → Bolt said that he ___ fix it.", "could", "", "can → could", sk=RS, o="O2"),
      F("Use of English: “We will win,” they said. → They said that they ___ win.", "would", "", "will → would", sk=RS, o="O2"),
      F("Use of English: “I like pizza,” said Kai. → Kai said that he ___ pizza.", "liked", "", "like → liked", sk=RS, o="O2"),
      F("Use of English: Astro ___ us that the trip was safe. (said / told)", "told", "", "told + person", sk=RS, o="O2")]
GB = [C("Use of English: complete the sentence.", "Saturn is almost {0} big {1} Jupiter.", ["as", "as"], "", "as big as", sk=AA),
      F("Use of English: The Moon is not as big ___ Earth.", "as", "", "not as big as", sk=AA),
      F("Use of English: Rewrite with not as … as: “The bus is slower than the rocket.” → The bus is not …", "The bus is not as fast as the rocket|The bus isn't as fast as the rocket|The bus is not as quick as the rocket", "", "not as fast as", sk=AA),
      F("Use of English: Type the whole sentence correctly: “Neptune is as cold like Uranus.”", "Neptune is as cold as Uranus", "", "as cold as", sk=AA),
      MC("Use of English: The red box is 2 kg. The blue box is 5 kg. Which sentence is true?", "The red box is not as heavy as the blue box.", ["The red box is as heavy as the blue box.", "The blue box is not as heavy as the red box."], reason="2 kg < 5 kg"),
      F("Use of English: “The planet is beautiful,” said Mira. → Mira said that the planet ___ beautiful.", "was", "", "is → was", sk=RS, o="O2"),
      F("Use of English: “I can see a comet,” said Kai. → Kai said that he ___ see a comet.", "could", "", "can → could", sk=RS, o="O2"),
      F("Use of English: “It will be cold,” said Astro. → Astro said that it ___ be cold.", "would", "", "will → would", sk=RS, o="O2"),
      F("Use of English: “I love space,” said Mira. → Mira said that she ___ space.", "loved", "", "love → loved", sk=RS, o="O2"),
      F("Use of English: Mira ___ that she was tired. (said / told)", "said", "", "said that (no person)", sk=RS, o="O2")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence comparing two places or planets. Use as … as or not as … as.",
            [("uses as / not as + adjective + as", "\\bas\\s+\\w+\\s+as\\b"), ("names two places or planets", "\\b([A-Z]\\w+|earth|mars|moon|city|village|town|planet|country)\\b[\\s\\S]*\\b([A-Z]\\w+|earth|mars|moon|city|village|town|planet|country)\\b")],
            "Hanoi is not as big as Ho Chi Minh City.", words=6, sent=(1, 1), hint=HR)
    q28 = W("Q28 (2 marks). Report two things a friend or teacher said to you this week. Use said that and told me that.",
            [("uses said (that)", "\\bsaid\\b"), ("uses told + person and a verb moved one step back", "\\btold\\s+(me|us)\\b[\\s\\S]*\\b(was|were|could|would|had|liked|loved|wanted|needed|went)\\b")],
            "My teacher said that the test was on Friday. My friend told me that she could come to my party.", words=12, sent=(2, 2), o="O2", hint=HR)
    q29 = W("Q29 (6 marks). Write a balanced discussion (70–90 words): Should we build a city on the Moon? Give it a title. Write arguments for, arguments against and a conclusion. Report what people said, and compare with as … as.",
            [("Content: gives at least one argument for", "for|good|could|would help|exciting|space|science|room"), ("Content: gives at least one argument against", "against|but|however|dangerous|expensive|far|cold|no air"),
             ("Organisation: a title, then for, against and a conclusion", "conclusion|in conclusion|to sum up|what do you think|overall"), ("Organisation: linking words (also, however, on the other hand, finally)", "\\b(also|however|on the other hand|finally|but|because)\\b"),
             ("Language: reported speech (said / told us that + a verb one step back)", "\\b(said|told (me|us|our class))\\b[^.!?]*\\b(was|were|could|would|had|needed|wanted)\\b"), ("Language: a comparison with as … as or not as … as", "\\bas\\s+\\w+\\s+as\\b")],
            "A City on the Moon?\nArguments for: A scientist told our class that a Moon city would help us explore space. She said that the Moon was only three days away. Arguments against: However, the Moon is not as warm as Earth and there is no air to breathe. My teacher said that it would be extremely expensive. Conclusion: A Moon city could be exciting, but it would not be as safe as a city on Earth. What do you think?",
            words=60, sent=(5, 10), hint="Plan: arguments for, arguments against, conclusion. Then check said / told + a verb one step back, and as … as.")
    return [q27, q28, q29]


TESTS = {6: (paper((T30, LA1), (T38, LA2), TXA, RA, GA, writing_set()), paper((T30, LB1), (T38, LB2), TXB, RB, GB, writing_set()))}
