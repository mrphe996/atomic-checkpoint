# -*- coding: utf-8 -*-
"""Camday ESL Stage 5: typed practice banks and the four-section Unit Tests (same shape as bank6.py: 29 items, 40 marks).
Storyline: Kai and Mira fly through the Star Galaxy with Astro, the robot astronaut, to find the Star Treasure.
Every sentence and text is a Camday original; listening uses the licensed Cambridge Global English 5 recordings (cup:ge5/trackNN,
numbered straight through both CDs: CD2 Track 1 = Track 32)."""
from ekit import MC
from bank6 import A, F, C, W, paper

RC, MD, LI, RD, WR = "Relative clauses", "Modals of deduction", "Listening", "Reading for evidence", "Writing"
HW = "Plan first: what must each sentence do? Then check: who for people, which for things, where for places."
HM = "Plan first. Then check: must = almost certain, might / could = possible, can't = almost certainly not. After them: be + adjective."

# ------------------------------------------------------------------ Lesson 1.1: relative clauses (Track 03 · Santiago)
T03 = {"title": "Track 03 · All about me", "set": "Santiago talks about himself, his family and his friends.", "audio": "cup:ge5/track03", "lines": [],
       "pics": [{"e": "👦🌎", "t": "Santiago"}, {"e": "👨‍👩‍👦‍👦🐹🐕", "t": "His family and pets"}, {"e": "⚽🏀", "t": "School teams"}]}
L1 = [F("Listen to Track 03. Which country is Santiago from?", "Argentina", "Listen to the start: I'm from …", "I'm from Argentina.", sk=LI, listen=T03),
      F("Listen again. Which city does he live in?", "Buenos Aires", "the capital of his country", "my little brother in Buenos Aires", sk=LI, listen=T03),
      MC("Listen again. Which sports does he play for the school team?", "football and basketball", ["tennis and swimming", "football and tennis"], o="O1", skill=LI, listen=T03, reason="I play football and basketball for the school team."),
      F("Listen again and use a relative clause: Luca is his cousin, ___ he has known all his life.", "who|whom", "Luca is a person. Which word joins a person to more information?", "my cousin Luca, who I've known all my life: who for people.",
        (("which", "Luca is a person → who."), ("that", "After a comma we do not use that. Use who.")), sk=RC, listen=T03),
      MC("Listen again. What does his family say he must change?", "He is bad-tempered in the morning.", ["He is untidy.", "He is impatient with his brother."], o="O1", skill=LI, listen=T03,
         reason="My family would say that I am very bad tempered when I get up in the morning.")]
R1 = F("Example: Astro is a robot. He flies our rocket. → Astro is the robot who flies our rocket.\nNow you: Mira is the girl ___ found the star map.", "who|that",
       "Mira is a person. Which word do we use for people?", "who for people: Mira is the girl who found the star map.",
       (("which", "which is for things. Mira is a person → who."), ("where", "where is for places. Mira is a person → who.")), sk=RC)
R2 = F("This is the rocket ___ takes us to Planet Zog.", "which|that", "A rocket is a thing.", "which (or that) for things: the rocket which takes us …",
       (("who", "who is for people. A rocket is a thing → which."), ("where", "where is for places. Here the rocket does something → which.")), sk=RC)
R3 = F("Moon Base 3 is the place ___ we sleep.", "where", "A place, and then we + verb.", "where for places: the place where we sleep.",
       (("which", "Look after the gap: we sleep (there). A place + a new subject → where."), ("who", "who is for people.")), sk=RC)
R4 = F("A detective is a person ___ solves crimes.", "who|that", "A detective is a person.", "who for people: a person who solves crimes.", (("which", "A detective is a person → who."),), sk=RC)
R5 = F("A clue is something ___ helps you solve a mystery.", "which|that", "something = a thing", "which for things: something which helps you …", (("who", "something is a thing → which."),), sk=RC)
R6 = F("A museum is a building ___ you can see very old things.", "where|in which", "a building (a place) + you can see …", "where for places: a building where you can see …",
       (("which", "Look after the gap: you can see (there). A place + a new subject → where."),), sk=RC)
R7 = C("Complete the sentence.", "Kai is the boy {0} found the key, and this is the box {1} it opened.", ["who|that", "which|that"],
       "First gap: a person. Second gap: a thing.", "the boy who found …, the box which it opened.", (("which", "Check the first gap: Kai is a person → who."), ("who", "Check the second gap: a box is a thing → which.")), sk=RC)
R8 = F("Find the mistake. Type the whole sentence correctly: “The planet who has two moons is very cold.”", "The planet which has two moons is very cold|The planet that has two moons is very cold",
       "A planet is a thing.", "which for things: The planet which has two moons …", sk=RC, d="H")
R9 = F("Find the mistake. Type the whole sentence correctly: “That's the girl which won the space quiz.”", "That's the girl who won the space quiz|That is the girl who won the space quiz|That's the girl that won the space quiz|That is the girl that won the space quiz",
       "Is the girl a person or a thing?", "who for people: That's the girl who won …", sk=RC, d="H")
R10 = F("Find the mistake. Type the whole sentence correctly: “The station where we stopped it was very old.”", "The station where we stopped was very old",
        "One word is extra. where already means 'at the station'.", "where = at that place, so we don't repeat it: The station where we stopped was very old.", sk=RC, d="H")
R11 = F("Join the sentences with where: “This is the café. We meet Astro there.”", "This is the café where we meet Astro|This is the cafe where we meet Astro",
        "where replaces there.", "This is the café where we meet Astro: where takes the place of there.", (("This is the café where we meet Astro there", "where already means there – take there out."),), sk=RC, d="H")
R12 = F("Join the sentences with who: “I have a friend. She can speak four languages.”", "I have a friend who can speak four languages|I have a friend that can speak four languages",
        "who replaces she.", "I have a friend who can speak four languages: who takes the place of she.", (("I have a friend who she can speak four languages", "who already means she – take she out."),), sk=RC, d="H")
R13 = F("Astro, ___ is two hundred years old, still loves dancing.", "who", "There are commas round the extra information.", "After a comma use who (people, robots with names) – never that.",
        (("that", "After a comma we can't use that. Use who."), ("which", "Astro has a name and talks like a person here → who.")), sk=RC, d="H")
R14 = C("Complete the travel log.", "Planet Pip is a small planet {0} the trees are blue. The aliens {1} live there are very friendly. They gave us a map {2} shows the way to the Star Treasure.",
        ["where", "who|that", "which|that"], "place + subject → where; people → who; thing → which.", "a planet where the trees are blue / the aliens who live there / a map which shows …",
        (("which", "Check each gap: is it a place, a person or a thing?"),), sk=RC, d="VH")
R15 = F("Write one sentence about your best friend. Use who.", "/\\bwho\\s+\\w+/i", "Start: My best friend is a boy / girl who …", "My best friend is a girl who loves football.", sk=RC, d="H", ans="My best friend is a girl who loves football")
R16 = F("Write a definition with which: What is a telescope? (it helps you see stars)", "/\\btelescope\\b.*\\b(which|that)\\s+(helps|lets|shows|makes)\\b/i", "A telescope is something which …",
        "A telescope is something which helps you see the stars.", sk=RC, d="H", ans="A telescope is something which helps you see the stars")
R17 = W("Write a “Who am I?” description of a person in your family or class (3 sentences) for a friend to guess. Use who, which and where.",
        [("uses who for a person", "\\bwho\\b"), ("uses which (or that) for a thing", "\\b(which|that)\\b"), ("uses where for a place", "\\bwhere\\b")],
        "I am a person who lives in your street. I have a red bike which I ride every morning. You can find me at the park where we play football on Sundays.", words=22, sent=(3, 4), d="VH", hint=HW)
R18 = W("Santiago described himself in Track 03. Write 3 sentences about yourself: where you live, a person who is important to you and one thing you want to change.",
        [("says where the writer lives", "\\blive\\b|\\bfrom\\b"), ("uses who for a person", "\\bwho\\b"), ("says one thing to change or improve", "change|improve|better|need to|want to")],
        "I live in Hanoi with my parents and my sister. My grandma, who lives next door, is very important to me. I need to change one thing: I am often late for school.", words=25, sent=(3, 4), d="VH", hint=HW)
R19 = F("The aliens ___ live on Planet Pip have green hair.", "who|that", "aliens = living beings, like people", "who for people (and beings like them): the aliens who live …", (("which", "The aliens are living beings here → who."),), sk=RC)
R20 = F("Find the mistake. Type the whole sentence correctly: “The rocket which we flew it was fast.”", "The rocket which we flew was fast|The rocket that we flew was fast|The rocket we flew was fast",
        "One word is extra. which already means the rocket.", "which = the rocket, so we don't add it: The rocket which we flew was fast.", sk=RC, d="H")
R21 = C("Complete the text about Santiago.", "Santiago lives in Buenos Aires, {0} he plays football for his school. His cousin Luca, {1} he has known all his life, is one of his best friends.", ["where", "who|whom"],
        "a city (place) → ?; a person after a comma → ?", "Buenos Aires, where he plays … / Luca, who he has known …", (("which", "Check: a place + a subject → where; a person → who."),), sk=RC, d="H")

# ------------------------------------------------------------------ Lesson 1.2: might / could / must / can't (Track 02 · What are they like?)
T02 = {"title": "Track 02 · What are they like?", "set": "Six people talk about someone they know. Listen and work out what each person is like.", "audio": "cup:ge5/track02", "lines": [],
       "pics": [{"e": "👵", "t": "Speaker 1"}, {"e": "⚽", "t": "Speaker 2"}, {"e": "📚", "t": "Speaker 3"}, {"e": "👭", "t": "Speaker 4"}, {"e": "👩‍👧", "t": "Speaker 5"}, {"e": "🗑️", "t": "Speaker 6"}]}
L2 = [MC("Listen to Track 02. Speaker 1: what surprises the grandmother about her granddaughter?", "She loves being the centre of attention.", ["She gets nervous with lots of people.", "She never speaks in class."], o="O2", skill=LI, listen=T02,
         reason="she loves to take centre stage … doesn't get nervous at all"),
      MC("Listen again. Speaker 2: what does the angry boy do?", "He stops playing and walks off the football field.", ["He shouts at the referee.", "He kicks the ball away."], o="O2", skill=LI, listen=T02,
         reason="He just stops playing and walks off the football field."),
      F("Listen again. Speaker 3: Aisha always gets ___ marks in class. Type one word.", "top", "the best marks", "she always gets top marks in class", sk=LI, listen=T02),
      F("Listen again. Speaker 4: Camilla shares everything with her friend. Type one thing they share.", "pencils|pens|secrets|sweets|chocolates|chocolate|their pencils|their pens|their secrets|their sweets",
        "Listen to the list after We share everything.", "pencils, pens, secrets, sweets and chocolates", sk=LI, listen=T02),
      F("Listen again. Speaker 5: Natasha is hiding behind her mum. Make a deduction: She ___ shy. (almost certain)", "must be",
        "Almost certain → must + be.", "She must be shy: must = almost certain, then be + adjective.", (("must", "Add the verb: must + be + shy."), ("might be", "You are almost certain → must."), ("must to be", "No to after must.")), sk=MD, listen=T02),
      MC("Listen again. Speaker 6: Ching always puts empty bottles in the bin. What must he be like?", "tidy", ["lazy", "shy"], o="O2", skill=LI, listen=T02, reason="Ching is a very tidy person.")]
M1 = F("Example: Kai is yawning. → He must be tired.\nNow you: Mira has a huge smile. She ___ be happy. (almost certain)", "must", "You are almost certain.", "must = almost certain: She must be happy.",
       (("might|could|may", "might / could = only possible. You are almost certain → must."), ("can't", "can't = almost certainly NOT true.")), sk=MD, o="O2")
M2 = F("Astro was on Planet Zog all day. He ___ be the one who ate the space cake. (almost certainly not)", "can't|cannot", "He has an alibi: he was somewhere else.", "can't = almost certainly not true: He can't be the one.",
       (("mustn't|must not", "mustn't means it is not allowed. For a deduction that is not true, use can't."), ("might not", "You are almost certain, not just unsure → can't.")), sk=MD, o="O2")
M3 = F("I'm not sure where the key is. It ___ be in the rocket. (possible)", "might|could|may", "not sure = possible", "might / could / may = possible.", (("must", "must = almost certain. You are not sure → might."),), sk=MD, o="O2")
M4 = C("Complete with two possibilities.", "The red light is flashing. It {0} be a message from Earth, or it {1} be a comet. I'm not sure.", ["might|could|may", "might|could|may"],
       "I'm not sure → two possibilities.", "It might be … or it could be …: both are possible.", (("must", "You are not sure → might or could."),), sk=MD, o="O2")
M5 = F("Find the mistake. Type the whole sentence correctly: “He must to be hungry.”", "He must be hungry", "What comes straight after must?", "must + verb with no to: He must be hungry.", sk=MD, o="O2", d="H")
M6 = F("Find the mistake. Type the whole sentence correctly: “Mira can't is at school today.”", "Mira can't be at school today|Mira cannot be at school today", "After can't we need the verb in its base form.",
       "can't + be: Mira can't be at school today.", sk=MD, o="O2", d="H")
M7 = F("Rewrite with must: “I'm sure it's Kai's helmet.”", "It must be Kai's helmet|It must be Kais helmet", "I'm sure it is → It must be …", "It must be Kai's helmet: I'm sure → must.", sk=MD, o="O2", d="H")
M8 = F("Rewrite with can't: “I'm sure it isn't Mira's bag.”", "It can't be Mira's bag|It cannot be Mira's bag", "I'm sure it isn't → It can't be …", "It can't be Mira's bag: I'm sure it isn't → can't.",
       (("It mustn't be Mira's bag", "For a deduction that is not true, use can't, not mustn't."),), sk=MD, o="O2", d="H")
M9 = F("Rewrite with might: “Perhaps the alien is friendly.”", "The alien might be friendly|It might be friendly", "perhaps → might + be", "The alien might be friendly: perhaps → might.", sk=MD, o="O2", d="H")
M10 = C("Complete the dialogue.", "Kai: Whose footprints are these?\nMira: They {0} be Astro's – robots don't have feet!\nKai: They {1} be the alien's. I'm not sure.\nMira: Look, they're tiny and they glow. They {2} be the baby alien's – I'm certain!",
        ["can't|cannot", "might|could|may", "must"], "certain NOT → can't; not sure → might; certain → must.", "can't (robots have no feet) / might (not sure) / must (certain).", sk=MD, o="O2", d="VH")
M11 = F("Look at the clues: the floor is wet and there is an umbrella by the door. Write one deduction with must.", "/\\bmust\\s+be\\b/i", "It must be … / Someone must be …", "It must be raining outside.", sk=MD, o="O2", d="H", ans="It must be raining outside")
M12 = W("Read “Three suspects” again. Write 3 sentences: who can't have eaten the cake, who might have, and which clue you think is stronger.",
        [("uses can't with Mr Patel (he has an alibi)", "can['’]?t|cannot"), ("uses might or could for Ms Ito or Mr Brown", "\\b(might|could|may)\\b"), ("gives a reason with a clue (crumbs, fingerprint, alibi)", "crumb|fingerprint|alibi|because")],
        "It can't be Mr Patel because twenty children saw him. It might be Ms Ito or Mr Brown. I think the chocolate fingerprint is stronger, so it must be Mr Brown.", words=25, sent=(3, 4), o="O2", d="VH", hint=HM)
M13 = W("Describe a mystery object for a friend to guess (3 sentences). Give clues, then write what it might, could or must be.",
        [("gives at least one clue (it has / it is / you use it)", "\\b(it has|it is|it's|you use|you can)\\b"), ("uses might or could", "\\b(might|could)\\b"), ("uses must or can't", "\\b(must|can['’]?t|cannot)\\b")],
        "It is long and thin and you use it at school. It might be a pencil or it could be a ruler. It has numbers on it, so it must be a ruler!", words=22, sent=(3, 4), o="O2", d="VH", hint=HM)
CHK = [F("Check 1 · Relative clauses: “The girl ___ sits next to me is from Japan.”", "who|that", "a person", "who for people", sk=RC, o="O1"),
       F("Check 2 · Relative clauses: “This is the park ___ we play football.”", "where", "a place + we", "where for places", sk=RC, o="O1"),
       F("Check 3 · Relative clauses: “I lost the book ___ you gave me.”", "which|that", "a thing", "which for things", sk=RC, o="O1"),
       F("Check 4 · Deduction: “Her coat is wet. It ___ be raining.” (almost certain)", "must", "almost certain", "must", sk=MD, o="O2"),
       F("Check 5 · Deduction: “He's in Spain. He ___ be at school here today.” (certainly not)", "can't|cannot", "almost certainly not", "can't", sk=MD, o="O2"),
       F("Check 6 · Deduction: “I don't know. The parcel ___ be from Grandma.”", "might|could|may", "possible", "might / could", sk=MD, o="O2")]
REFL = W("Reflect. Look at a sentence you have just corrected. Then finish: “Next time, I will check …” (what will you check, and how?)",
         [("says what to check next time", "next time|i will check|i'll check"), ("names a real point (who / which / where, must / might / can't, no to after must …)", "who|which|where|must|might|could|can['’]?t|person|thing|place|\\bto\\b")],
         "Next time, I will check if the word before the gap is a person, a thing or a place, so I choose who, which or where.", words=8, sent=(1, 2), sk="Reflection", o="O2", d="M", reflect=True)

BANK = {
    "1.1": {"r": L1 + [R1, R2], "p": [R3, R4, R5, R6, R7, R8, R9, R18], "a": [R10, R11, R12, R13, R14, R15, R16], "m": [R19, R20, R21, R17]},
    "1.2": {"r": L2[:5] + [M1, M2], "p": [L2[5], M3, M4, M5, M6, M7, M8, M9], "a": [M10, M11, M12, M13], "m": CHK + [REFL]},
}
BANK_KEEP_WRITING = {"1.1": "m", "1.2": "m"}


# ------------------------------------------------------------------ Unit Test (Unit 1)
T42 = {"title": "Track 42 · There's a Pharaoh in Our Bath (extract)", "set": "Late in the evening, two men open an old coffin in a museum store room.", "audio": "cup:ge5/track42", "lines": [],
       "pics": [{"e": "⚰️🏛️", "t": "The museum store room"}, {"e": "👨‍🔬🍬", "t": "Professor Jelly"}, {"e": "🧔", "t": "Grimstone"}]}
T18 = {"title": "Track 18 · The Lost City (extract)", "set": "Two pandas walk for hours to find a lost city.", "audio": "cup:ge5/track18", "lines": [],
       "pics": [{"e": "🐼🐼", "t": "Two friends"}, {"e": "⛰️🏯", "t": "The lost city"}, {"e": "🦁🦁", "t": "Lion statues"}]}
LA1 = [MC("Where are the two men?", "in a museum store room", ["in a pyramid", "in a library"], reason="They laid the coffin on the museum floor … the musty storeroom."),
       F("How long has the mummy been in the museum? Type the number of years.", "70|seventy|70 years|seventy years", "", "This mummy has been stuck here for 70 years.", sk=LI),
       MC("What does Grimstone hope is inside the coffin?", "a clue to a fabulous treasure", ["a map of Egypt", "a sleeping cat"], reason="a clue to a fabulous treasure is in that coffin"),
       C("Complete the summary. (2 marks)", "The writing says that the person who opens the coffin will be {0} by Anubis, the ancient Egyptian god of the {1}.", ["cursed", "dead"], "", "cursed / dead", sk=LI)]
LB1 = [MC("What does Professor Jelly put in his mouth while he works?", "a sweet", ["a sandwich", "a pencil"], reason="Professor Jelly took a sweet from his jacket pocket."),
       MC("Which message does Jelly make up as a joke?", "Please keep this way up at all times.", ["Danger! Do not touch.", "Made in ancient Egypt."], reason="That says: Please keep this way up at all times."),
       F("Which large stuffed animal is in the room? Type one word.", "rhinoceros|rhino|a rhinoceros|a rhino", "", "a large stuffed rhinoceros", sk=LI),
       C("Complete the summary. (2 marks)", "Anubis had a head like a {0}. Grimstone thinks the treasure could make them {1}.", ["jackal", "millionaires|rich"], "", "jackal / millionaires", sk=LI)]
LA2 = [F("What are the two friends looking for? Type: a lost ___.", "city", "", "We are going to find a lost city.", sk=LI),
       MC("Why does nobody live in the city now?", "It is too far from the trade routes.", ["A tiger lives there.", "There is no water."], reason="because it is too far out of the way for the trade routes"),
       F("Which food does the younger friend want? Type one word.", "bamboo", "", "Is there bamboo in the lost city? … I'm starving.", sk=LI),
       C("Complete the summary. (2 marks)", "In the middle of the city there was a golden {0}. The surprise was the music of the {1}.", ["gong", "crickets|cricket"], "", "gong / crickets", sk=LI)]
LB2 = [MC("What made the growling sound?", "a tiger", ["a gong", "a lion statue"], reason="Tiger. But it isn't near us."),
       MC("What was special about the lion statues?", "They had ruby eyes.", ["They could talk.", "They were made of bamboo."], reason="Look at their ruby eyes!"),
       F("How many steps did the younger friend run up before he stopped? Type a number.", "20|twenty", "", "After he climbed 20 of them, he stopped.", sk=LI),
       C("Complete the summary. (2 marks)", "They stood silently for an {0}. The jewels must stay in the city because they belong to the {1} who once lived there.", ["hour", "people"], "", "hour / people", sk=LI)]

TXA = """The Missing Moon Stone
Station Nova is a space station where travellers stop on their way to the outer planets. In its tiny museum there is a glass case which holds a moon stone the size of a grape. It is the oldest stone in the galaxy.
On Tuesday morning the case was empty. Astro, the robot who looks after the museum, beeped in alarm. 'Nobody has opened this case for ten years!'
Kai, who wanted to be a detective, looked for clues. The lid was open just a little. On the floor there was a trail of silver dust which led to the kitchen.
'It must be the cook,' said Kai. 'She has the only other key.'
But Mira shook her head. 'It can't be the cook. She was on Earth all week. Look – the dust is from the moon stone itself. Something small carried it.'
They followed the trail to a box behind the cooker. Inside, the station's pet space mouse, Pip, was asleep on top of the moon stone, which was still warm from the cooker.
'She might have been cold,' laughed Mira. Astro put the stone back and gave Pip a blanket of her own."""
TXB = """The Song at Midnight
On Planet Lumo, where the nights last for three days, the children of Hill School had a problem. Every night at midnight, someone sang outside their windows, and nobody could sleep.
Mira, who sleeps nearest the door, made a list of suspects. Mr Vell, the night guard, often hums while he works. The twins in Room 4 love music, but they are only six. And there is Bolt, the old robot which cleans the corridors.
'It can't be the twins,' said Kai. 'They go to bed at seven and their door is locked.'
On the third night, Mira and Kai hid behind the curtains with a torch. At midnight the song began. It wasn't a person. It was Bolt! A wire which controls his radio had come loose, and every time he cleaned near the window, the radio switched on.
Kai fixed the wire in five minutes. 'He must feel embarrassed,' whispered Mira, when Bolt's lights turned pink. The next night, the only sound in Hill School was snoring."""
EV = "{0}. The words that show it: “{1}”"
RA = [MC("What is Station Nova?", "a space station where travellers stop", ["a planet with a museum", "a rocket that carries stones"], reason="Station Nova is a space station where travellers stop …"),
      F("Who looks after the museum? Type the name.", "Astro", "", "Astro, the robot who looks after the museum", sk="Reading"),
      F("What did Kai find on the floor? Type: a trail of silver ___.", "dust", "", "a trail of silver dust", sk="Reading"),
      MC("Why did Kai think the cook took the stone?", "She has the only other key.", ["She was hungry.", "She was in the museum."], reason="She has the only other key."),
      F("Where did the trail lead? Type: to the ___.", "kitchen", "", "which led to the kitchen", sk="Reading"),
      MC("Why can't it be the cook?", "She was on Earth all week.", ["She was asleep.", "She hates moon stones."], reason="She was on Earth all week."),
      C("Evidence (2 marks): who worked out what really happened? Type the name, then copy the words that show it.", EV,
        ["Mira", "/(something small carried it|the dust is from the moon stone itself|it can['’]t be the cook)/i || Something small carried it."], "", "Mira – “Something small carried it.”", sk="Reading"),
      C("Evidence (2 marks): why did Pip take the stone? Type how Pip felt (one word), then copy the words that show it.", EV,
        ["/^\\s*(cold|chilly|freezing)\\s*$/i || cold", "/(still warm from the cooker|she might have been cold)/i || She might have been cold"], "", "cold – the stone was “still warm from the cooker”.", sk="Reading")]
RB = [MC("How long do nights last on Planet Lumo?", "three days", ["three hours", "one week"], reason="where the nights last for three days"),
      F("When did the singing start? Type: at ___.", "midnight", "", "Every night at midnight", sk="Reading"),
      F("Who sleeps nearest the door? Type the name.", "Mira", "", "Mira, who sleeps nearest the door", sk="Reading"),
      MC("Why can't it be the twins?", "They go to bed at seven and their door is locked.", ["They don't like music.", "They are on holiday."], reason="They go to bed at seven and their door is locked."),
      F("Where did Mira and Kai hide? Type: behind the ___.", "curtains|curtain", "", "hid behind the curtains", sk="Reading"),
      MC("Why did the radio switch on?", "A wire had come loose.", ["Mr Vell turned it on.", "The twins were playing."], reason="A wire which controls his radio had come loose."),
      C("Evidence (2 marks): who was singing? Type the name, then copy the words that show it.", EV, ["Bolt", "/(it was bolt|it wasn['’]t a person)/i || It was Bolt!"], "", "Bolt – “It wasn't a person. It was Bolt!”", sk="Reading"),
      C("Evidence (2 marks): how did Bolt feel at the end? Type one feeling, then copy the words that show it.", EV,
        ["/^\\s*(embarrassed|ashamed|sorry|shy)\\s*$/i || embarrassed", "/(lights turned pink|he must feel embarrassed)/i || Bolt's lights turned pink"], "", "embarrassed – “Bolt's lights turned pink”.", sk="Reading")]

GA = [F("Use of English: Kai is the boy ___ found the clue.", "who|that", "", "who for people", sk=RC),
      F("Use of English: This is the rocket ___ goes to Planet Zog.", "which|that", "", "which for things", sk=RC),
      F("Use of English: That's the café ___ we had pizza.", "where", "", "where for places", sk=RC),
      C("Use of English: complete the sentence.", "The robot {0} cleans the station is called Bolt. The room {1} he sleeps is tiny.", ["who|which|that", "where"], "", "who/which … where", sk=RC),
      F("Use of English: Type the whole sentence correctly: “The girl which won the race is my sister.”", "The girl who won the race is my sister|The girl that won the race is my sister", "", "who for people", sk=RC),
      F("Use of English: Join with which: “I have a telescope. It shows the rings of Saturn.”", "I have a telescope which shows the rings of Saturn|I have a telescope that shows the rings of Saturn", "", "which replaces it", sk=RC),
      F("Use of English: He's coughing and sneezing. He ___ be ill. (almost certain)", "must", "", "must = almost certain", sk=MD, o="O2"),
      F("Use of English: She was in London all day. She ___ be the thief. (certainly not)", "can't|cannot", "", "can't = almost certainly not", sk=MD, o="O2"),
      MC("Use of English: I'm not sure. It ___ snow tomorrow.", "might", ["must", "can't"], o="O2", reason="not sure → might"),
      F("Use of English: Rewrite with must: “I'm sure this is Mira's helmet.”", "This must be Mira's helmet|It must be Mira's helmet|This must be Miras helmet", "", "I'm sure → must", sk=MD, o="O2")]
GB = [F("Use of English: Mira is the girl ___ fixed the radio.", "who|that", "", "who for people", sk=RC),
      F("Use of English: I found a box ___ was full of moon stones.", "which|that", "", "which for things", sk=RC),
      F("Use of English: This is the planet ___ the trees are blue.", "where", "", "where for places", sk=RC),
      C("Use of English: complete the sentence.", "The museum {0} we saw the mummy is in London. The guide {1} showed us round was funny.", ["where", "who|that"], "", "where … who", sk=RC),
      F("Use of English: Type the whole sentence correctly: “The comet who we saw last night was green.”", "The comet which we saw last night was green|The comet that we saw last night was green|The comet we saw last night was green", "", "which for things", sk=RC),
      F("Use of English: Join with who: “That's my uncle. He builds rockets.”", "That's my uncle who builds rockets|That is my uncle who builds rockets|That's my uncle, who builds rockets|That is my uncle, who builds rockets", "", "who replaces he", sk=RC),
      F("Use of English: The ground is wet. It ___ have rained. (almost certain)", "must", "", "must = almost certain", sk=MD, o="O2"),
      F("Use of English: Kai is in the rocket. He ___ be in the kitchen too. (certainly not)", "can't|cannot", "", "can't = almost certainly not", sk=MD, o="O2"),
      MC("Use of English: I don't know who is at the door. It ___ be the postman.", "could", ["must", "can't"], o="O2", reason="not sure → could"),
      F("Use of English: Rewrite with can't: “I'm sure that isn't Astro's voice.”", "That can't be Astro's voice|That cannot be Astro's voice|It can't be Astro's voice|It cannot be Astro's voice", "", "I'm sure it isn't → can't", sk=MD, o="O2")]


def writing_set(n):
    q27 = W("Q27 (2 marks). Write ONE sentence about a person you know. Use who and say something about them.",
            [("uses who after a person", "\\b(friend|brother|sister|mum|dad|teacher|grandma|grandpa|cousin|boy|girl|man|woman|person|aunt|uncle)\\b.*\\bwho\\b"), ("who is followed by a verb", "\\bwho\\s+(is|was|has|can|loves|likes|lives|plays|makes|helps|works|\\w+s)\\b")],
            "My cousin is a girl who can play the guitar.", words=6, sent=(1, 1), hint=HW)
    q28 = W("Q28 (2 marks). Clues: there is mud on the carpet and the dog's lead is missing. Write two deductions: one with must and one with might, could or can't.",
            [("a deduction with must + be / have", "\\bmust\\s+(be|have)\\b"), ("a deduction with might, could or can't", "\\b(might|could|can['’]?t|cannot)\\b")],
            "Someone must have taken the dog for a walk. It might be my brother, because his boots are muddy too.", words=12, sent=(2, 2), o="O2", hint=HM)
    q29 = W("Q29 (6 marks). Write a short mystery story (70–90 words). Give it a title. Something is missing – who took it? Use who, which or where, and must, might or can't when your detective thinks.",
            [("Content: says clearly what is missing and who took it", "missing|gone|lost|took|stole|taken"), ("Content: gives at least one clue (footprints, crumbs, a key …)", "clue|footprint|crumb|key|mud|trail|feather|fingerprint|saw"),
             ("Organisation: has a title and a clear beginning, middle and end", "\\n|title|^\\s*[A-Z][^.!?\\n]{2,40}\\n"), ("Organisation: links ideas in order (first, then, after that, finally, in the end)", "\\b(first|then|after that|next|finally|in the end|at last|suddenly)\\b"),
             ("Language: a relative clause (who / which / where)", "\\b(who|which|where)\\b"), ("Language: a deduction (must / might / could / can't)", "\\b(must|might|could|can['’]?t|cannot)\\b")],
            "The Missing Cake\nOn Friday the cake which Mum made for my birthday disappeared from the kitchen. First I looked for clues. There were crumbs on the floor and tiny paw prints. 'It can't be Dad,' I thought, 'he is at work.' Then I followed the prints to the garden, where our dog Max was hiding. He had cream on his nose! It must be Max! In the end we all laughed, and Mum made a new cake.",
            words=60, sent=(5, 10), hint="Plan: what is missing? Which clues? Who did it? Then check who / which / where and must / might / can't.")
    return [q27, q28, q29]


TESTS = {1: (paper((T42, LA1), (T18, LA2), TXA, RA, GA, writing_set("A")), paper((T42, LB1), (T18, LB2), TXB, RB, GB, writing_set("B")))}


# ------------------------------------------------------------------ Units 2–6 (one module each)
for _n in range(2, 7):
    try: _m = __import__(f"bank5_u{_n}")
    except ImportError: continue
    BANK.update(_m.BANK); TESTS.update(_m.TESTS); BANK_KEEP_WRITING.update(getattr(_m, "BANK_KEEP_WRITING", {}))
