# -*- coding: utf-8 -*-
"""Camday ESL Stage 7 · Unit 2 Time to celebrate: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE7 recordings (Tracks 10–15); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

PT, CA, NR, PA, ME = "Prepositions in time phrases", "Compound adjectives", "Non-defining relative clauses", "-ed and -ing adjectives", "Asking about words"
AG, DS, PO = "Talking about ages", "Organising a description", "Language of poems"

# ================================================================== 2.1 in / on / at (Track 10)
T10 = L("Track 10 · New Year in Cuba", "A presenter describes New Year traditions in Cuba.", "cup:ge7/track10",
        [{"e": "🇨🇺", "t": "Cuba"}, {"e": "🍇", "t": "Midnight"}, {"e": "🪣", "t": "After midnight"}])
L21 = lis([MC("Listen to Track 10. Which country is it about?", "Cuba", ["China", "Colombia"], o="O1", skill=LI, reason="In Cuba, we have a lot of traditions connected with New Year."),
           F("Listen again. At midnight, people eat twelve ___, one for each month. Type one word.", "grapes", "A small round fruit.", "At midnight, we eat twelve grapes.", sk=LI),
           MC("Listen again. What do people write on one piece of paper?", "their wishes and dreams", ["a shopping list", "a letter to a friend"], o="O1", skill=LI, reason="We write down our wishes and dreams."),
           MC("Listen again. What happens to the paper with the bad things?", "people burn it", ["people keep it", "people send it to a friend"], o="O1", skill=LI, reason="We also burn the paper where we've written all the bad things."),
           F("Listen again. After midnight, people throw a bucket of ___ out of the door. Type one word.", "water", "", "everybody throws a bucket of water out of their door", sk=LI)], T10)
P21 = [F("Example: Many festivals take place in spring. (season → in)\nNow you: Tet is ___ January or February.", "in", "Months → in.", "in January", (("on", "on is for days and dates."), ("at", "at is for clock times and festivals.")), sk=PT),
       F("We visit our grandparents ___ the first day of the year.", "on", "a day → on", "on the first day", (("in", "A day → on."),), sk=PT),
       F("The fireworks start ___ midnight.", "at", "clock times → at", "at midnight", (("in", "Clock times → at."),), sk=PT),
       F("My birthday is ___ 3rd May.", "on", "dates → on", "on 3rd May", (("in", "A date → on."),), sk=PT),
       F("We always have a big meal ___ New Year.", "at", "festivals → at", "at New Year", (("in", "A festival → at."), ("on", "on New Year's Day, but at New Year.")), sk=PT),
       F("Do they set off fireworks in the afternoon or ___ the evening?", "in", "parts of the day → in", "in the evening", (("at", "in the evening (but at night)."),), sk=PT),
       F("There is a big parade ___ the end of the festival.", "at", "at the start / end of …", "at the end of", (("in", "at the end of …"),), sk=PT),
       # Practice
       F("Hanami takes place ___ spring.", "in", "", "Seasons → in.", sk=PT),
       F("The festival started ___ 1903.", "in", "", "Years → in.", sk=PT),
       F("Children receive lucky money ___ New Year's morning.", "on", "", "A specific day's morning → on.", (("in", "in the morning, but on New Year's morning."),), sk=PT),
       F("We clean the house ___ the weekend before Tet.", "at", "", "British English: at the weekend.", sk=PT),
       F("Find the mistake. Type the whole sentence correctly: “Diwali is at October or November.”", "Diwali is in October or November", "", "Months → in.", sk=PT, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “We watch the fireworks in midnight.”", "We watch the fireworks at midnight", "", "Clock times → at.", sk=PT, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “My family has a special meal in New Year's Eve.”", "My family has a special meal on New Year's Eve", "", "A day → on.", sk=PT, d="H"),
       C("Complete the email with in, on or at.", "Hi Sam! Tet is {0} February this year. {1} the first day, we visit my grandparents. {2} midnight, there are fireworks over the river. We go back to school {3} the end of the week.",
         ["in", "On", "At", "at"], "month / day / clock time / the end of …", "in / On / At / at", sk=PT, d="H"),
       # Advanced
       C("Complete the paragraph about New Year in Cuba.", "{0} New Year's Eve, families write down their wishes. {1} midnight, they eat twelve grapes. {2} the morning, the streets are still wet!",
         ["On", "At", "In"], "a day / a clock time / part of the day", "On / At / In", sk=PT, d="VH"),
       F("Answer with a full sentence: When is your birthday? (use on + a date)", "/\\b(my birthday|it)\\s+is\\s+on\\s+(the\\s+)?\\d{1,2}(st|nd|rd|th)?\\b|\\bon\\s+\\d{1,2}(st|nd|rd|th)?\\s+\\w+/i", "My birthday is on …",
         "My birthday is on 14th August.", sk=PT, d="H", ans="My birthday is on 14th August"),
       F("Write one sentence about what your family does at New Year. Use at New Year or at midnight.", "/\\bat\\s+(new year|midnight)\\b/i", "At New Year, we …", "At New Year, we visit our grandparents.", sk=PT, d="H", ans="At New Year, we visit our grandparents"),
       W("Write 3–4 sentences about how your family celebrates New Year. Use in, on and at in time phrases.",
         [("uses in + a month, season or part of the day", "\\bin\\s+(january|february|march|april|may|june|july|august|september|october|november|december|spring|summer|autumn|winter|the morning|the afternoon|the evening)\\b"),
          ("uses on + a day or date", "\\bon\\s+(new year|the first|the last|monday|tuesday|wednesday|thursday|friday|saturday|sunday|\\d)"), ("uses at + a time or festival", "\\bat\\s+(midnight|new year|\\d|the start|the end|night)\\b")],
         "Tet is in January or February. On New Year's Eve, we have a big family dinner. At midnight, we watch the fireworks. On the first day, we visit my grandparents.",
         words=30, sent=(3, 5), sk="Writing", d="VH", hint="Plan: when it is, the evening before, midnight, the first day. Then check in / on / at."),
       # More
       F("Review: The Lantern Festival is ___ the fifteenth day.", "on", "", "A day → on.", sk=PT),
       F("Review: Many people travel home ___ Tet.", "at", "", "A festival → at.", sk=PT),
       MC("Review: which sentence is correct?", "The festival is in spring.", ["The festival is on spring.", "The festival is at spring."], o="O1", skill=PT, reason="Seasons → in."),
       ]
BANK_21 = {"r": L21[:2] + P21[0:5], "p": L21[2:] + P21[5:15], "a": P21[15:19], "m": P21[19:]}

# ================================================================== 2.2 Asking about words (light)
P22 = [F("Ask about the meaning of 'fasting'. Type the question: What ___ 'fasting' mean?", "does", "What does … mean?", "What does 'fasting' mean?", sk=ME),
       F("Ask how to spell 'procession': How do you ___ 'procession'?", "spell", "", "How do you spell …?", sk=ME),
       F("Ask about 'diyas' (plural): What ___ 'diyas'?", "are", "plural → are", "What are 'diyas'?", sk=ME),
       F("Ask politely for a repeat: ___ you say that again, please?", "Can|Could", "", "Can / Could you say that again?", sk=ME),
       F("Find the mistake. Type the whole sentence correctly: “What means 'reflection'?”", "What does 'reflection' mean|What does reflection mean", "", "What does … mean?", sk=ME, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “How you spell 'temple'?”", "How do you spell 'temple'|How do you spell temple", "", "How do you spell …?", sk=ME, d="H"),
       F("Type the word: going without food or drink for a time.", "fasting", "f…", "fasting", sk="Vocabulary"),
       F("Type the word: a line of people walking slowly in a celebration.", "procession|a procession", "p…", "procession", sk="Vocabulary"),
       F("Write a question to ask how long a festival lasts.", "/^\\s*how long (does|do|is)\\b.*\\??\\s*$/i", "How long does … last?", "How long does Diwali last?", sk=ME, d="H", ans="How long does Diwali last?"),
       W("Write 3–4 questions you would ask a friend about a festival they celebrate (when, how long, what people do, the meaning of a word).",
         [("a question with When", "\\bwhen\\b"), ("a question with How long", "how long"), ("asks about the meaning of a word", "what does .* mean|what is|what are")],
         "When does your festival take place? How long does it last? What do people eat? What does 'rangoli' mean?", words=18, sent=(3, 5), sk="Writing", d="VH", hint="Start each question with a question word. Check the word order: does / do + subject + verb.")]
BANK_22 = {"r": P22[:7], "p": P22[7:]}

# ================================================================== 2.3 Compound adjectives (Track 11)
T11 = L("Track 11 · The carnival of Barranquilla", "A reporter talks to a girl at a carnival in Colombia.", "cup:ge7/track11",
        [{"e": "🇨🇴", "t": "Barranquilla"}, {"e": "💐", "t": "The Battle of Flowers"}, {"e": "🎭", "t": "Costumes"}])
L23 = lis([MC("Listen to Track 11. Where is the reporter?", "in Barranquilla in Colombia", ["in Rio de Janeiro", "in Havana"], o="O3", skill=LI, reason="I'm in Barranquilla in Colombia."),
           MC("Listen again. How big is the carnival?", "the second-largest carnival in the world", ["the smallest carnival in Colombia", "the newest carnival in the world"], o="O3", skill=LI, reason="the second-largest carnival in the world"),
           F("Listen again. How long does the carnival last? A ___-day event. Type the number as a word.", "four", "", "It's a four-day event.", sk=LI),
           F("Listen again. In which year did the Battle of Flowers start?", "1903", "", "It goes back to 1903.", sk=LI),
           MC("Listen again. Why did people throw flowers?", "to celebrate the end of a war", ["to welcome spring", "to say goodbye to winter"], o="O3", skill=LI, reason="It celebrated the end of the Thousand Days' war.")], T11)
P23 = [F("Example: streets covered in snow → snow-covered streets\nNow you: a festival that lasts four days → a ___ festival", "four-day", "number + noun, no -s, with a hyphen", "a four-day festival",
         (("four-days", "No -s: four-day."), ("four day", "Add a hyphen: four-day.")), sk=CA),
       F("pancakes that are made at home → ___ pancakes", "home-made|homemade", "", "home-made pancakes", (("made-home", "home-made."),), sk=CA),
       F("a carnival that is famous all over the world → a ___ carnival", "world-famous", "", "world-famous", sk=CA),
       F("a sleigh that is drawn by horses → a ___ sleigh", "horse-drawn", "", "horse-drawn", (("horses-drawn", "No -s: horse-drawn."),), sk=CA),
       F("coats that are lined with fur → ___ coats", "fur-lined", "", "fur-lined", sk=CA),
       F("trees covered in frost → ___ trees", "frost-covered", "", "frost-covered", sk=CA),
       F("a day filled with fun → a ___ day", "fun-filled", "", "fun-filled", sk=CA),
       # Practice
       F("a dome shaped like an onion → an ___ dome", "onion-shaped", "", "onion-shaped", sk=CA),
       F("a blanket decorated beautifully → a ___ blanket", "beautifully decorated", "adverb + past participle, no hyphen", "beautifully decorated", sk=CA),
       F("a walk that lasts two hours → a ___ walk", "two-hour", "", "two-hour", (("two-hours", "No -s: two-hour."),), sk=CA),
       F("Find the mistake. Type the whole sentence correctly: “It was a three-days festival.”", "It was a three-day festival", "", "No -s in a compound adjective: three-day.", sk=CA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “We ate made-home cakes.”", "We ate home-made cakes|We ate homemade cakes", "", "home-made", sk=CA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She is a twelve years old girl.”", "She is a twelve-year-old girl", "", "twelve-year-old (no -s, hyphens)", sk=CA, d="H"),
       C("Complete the travel website description with compound adjectives.", "Barranquilla has a {0} (famous all over the world) carnival. It is a {1} (lasting four days) event. Dancers wear {2} (in bright colours) costumes.",
         ["world-famous", "four-day", "brightly coloured"], "noun + adjective / number + noun / adverb + participle", "world-famous / four-day / brightly coloured", sk=CA, d="H"),
       # Advanced
       F("Rewrite with a compound adjective: “The festival lasts a week.” → It's a ___ festival.", "week-long|one-week", "", "a week-long festival", sk=CA, d="H"),
       F("Rewrite: “The lanterns are made by hand.” → They are ___ lanterns.", "hand-made|handmade", "", "hand-made lanterns", sk=CA, d="VH"),
       F("Write one sentence about a festival in your country with a compound adjective.", "/\\b\\w+-(made|covered|filled|day|long|famous|lined|drawn|shaped|coloured|old)\\b|\\bbrightly coloured\\b/i", "It's a three-day …",
         "Tet is a week-long festival with home-made food.", sk=CA, d="H", ans="Tet is a week-long festival with home-made food"),
       W("Describe a festival picture or scene (3–4 sentences) for a travel website. Use at least three compound adjectives.",
         [("uses at least three compound adjectives", "(\\b\\w+-\\w+\\b[\\s\\S]*){3}|(\\b\\w+-\\w+\\b[\\s\\S]*){2}brightly coloured|brightly coloured[\\s\\S]*(\\b\\w+-\\w+\\b[\\s\\S]*){2}"), ("describes what people do", "people|dancers|children|families")],
         "The four-day carnival fills the streets with music. Dancers wear brightly coloured costumes and hand-made masks. Families sell home-made food, and the world-famous parade starts at noon.",
         words=24, sent=(3, 5), sk="Writing", d="VH", hint="Look for things you can describe with two words: number + day, home + made, world + famous."),
       F("Review: a city covered in snow → a ___ city", "snow-covered", "", "snow-covered", sk=CA),
       F("Review: a tradition that is 400 years old → a ___ tradition", "400-year-old|four-hundred-year-old", "", "400-year-old", sk=CA),
       MC("Review: which is correct?", "a world-famous carnival", ["a famous-world carnival", "a world-famouses carnival"], o="O3", skill=CA, reason="world-famous"),
       ]
BANK_23 = {"r": L23[:2] + P23[0:5], "p": L23[2:] + P23[5:14], "a": P23[14:18], "m": P23[18:]}

# ================================================================== 2.4 Ages (Tracks 12, 13)
T12 = L("Track 12 · Lisa's family photo", "Lisa shows Ella a photo of her family.", "cup:ge7/track12", [{"e": "📷", "t": "The photo"}, {"e": "👶", "t": "The new baby"}, {"e": "👵", "t": "Great-grandmother"}])
T13 = L("Track 13 · A special birthday in Mexico", "A reporter asks Lorena about a special birthday in her country.", "cup:ge7/track13", [{"e": "🇲🇽", "t": "Mexico"}, {"e": "👗", "t": "A long dress"}, {"e": "🎉", "t": "A party"}])
L24 = lis([MC("Listen to Track 12. Why did Lisa's family get together?", "to celebrate the birth of a baby", ["for a wedding", "for New Year"], o="O4", skill=LI, reason="to celebrate the birth of her baby"),
           F("Listen again. How old is Lisa's sister? Type a number.", "25|twenty-five", "", "She's 25.", sk=LI),
           MC("Listen again. Lisa's great-grandmother is 89. Which word describes her?", "elderly", ["middle-aged", "a teenager"], o="O4", skill=LI, reason="89 → elderly.")], T12) + \
      lis([F("Listen to Track 13. Where is Lorena from? Type one word.", "Mexico", "", "In Mexico, we have a special party when we're 15.", sk=LI),
           MC("Listen again. Was Lorena's sister worried about something?", "Yes – about falling over in her long dress.", ["Yes – about the food.", "No, not at all."], o="O4", skill=LI, reason="She was afraid she might fall over!")], T13)
P24 = [F("Lisa's nephew is three months old. He's a ___.", "baby", "0–1", "a baby", sk=AG),
       F("My cousin is 15. She's in her ___ teens.", "mid", "14–16", "mid-teens", sk=AG),
       F("My uncle is 28. He's in his late ___.", "twenties", "20–29", "late twenties", sk=AG),
       F("My parents are 45 and 48. They're ___.", "middle-aged", "40–60", "middle-aged", sk=AG),
       F("Find the mistake. Type the whole sentence correctly: “My brother is in his early teenagers.”", "My brother is in his early teens", "", "in his early teens", sk=AG, d="H"),
       C("Describe the family.", "My niece is learning to walk, so she's a {0}. My brother is 13 – he's in his {1} teens. My grandfather is 85, so he's {2}.", ["toddler", "early", "elderly"], "1–2 / 12–14 / 80+", "toddler / early / elderly", sk=AG, d="H"),
       F("Write a sentence about the youngest person in your family. Use an age word.", "/\\b(baby|toddler|teenager|child|teens|twenties|thirties)\\b/i", "My … is the youngest. She's a …", "My cousin's son is the youngest. He's a toddler.", sk=AG, d="H",
         ans="My cousin's son is the youngest. He's a toddler"),
       W("Write 3–4 sentences about a family occasion you went to. Say what it was and describe the ages of three people who were there.",
         [("says what the occasion was", "birthday|wedding|party|celebration|tet|new year|occasion"), ("describes ages with the unit's words", "baby|toddler|teen|twenties|thirties|middle-aged|elderly|adult")],
         "Last month we went to my cousin's wedding. My cousin is in her late twenties. Her nephew is a toddler, and her grandmother is elderly – she's 86!", words=22, sent=(3, 5), sk="Writing", d="VH")]
BANK_24 = {"r": L24[:3] + P24[:4], "p": L24[3:] + P24[4:]}

# ================================================================== 2.5 Non-defining relative clauses
P25 = [F("Example: Yannis lives in Athens. He has the same name as his cousin. → Yannis, who lives in Athens, has …\nNow you: Tet, ___ lasts about a week, is in spring.", "which", "a thing → which", "Tet, which lasts …",
         (("that", "Non-defining clauses never use that."), ("who", "Tet is a thing → which.")), sk=NR),
       F("My grandmother, ___ chose my name, is 80.", "who", "a person → who", "My grandmother, who chose my name, …", (("which", "A person → who."), ("that", "Not that in a non-defining clause.")), sk=NR),
       F("Ayodeji, ___ name means 'twice the joy', became a singer.", "whose", "his name → whose", "whose name", (("who's", "who's = who is. Possession → whose."),), sk=NR),
       F("The contest, ___ is 400 years old, takes place in spring.", "which", "", "which", (("that", "Not that between commas."),), sk=NR),
       F("The referee, ___ stands between the babies, tries to make them cry.", "who", "", "who", sk=NR),
       F("Simba, ___ means 'lion', is a popular name.", "which", "", "which", sk=NR),
       F("My cousin, ___ baby was born last week, is very happy.", "whose", "", "whose", sk=NR),
       # Practice
       F("Join: “Bejide is a Yoruba name. It means 'child born in the rainy time'.” → Bejide, ___ means 'child born in the rainy time', is a Yoruba name.", "which", "", "which", sk=NR),
       F("Join with who: “My grandfather was Spanish. He died before I was born.” → My grandfather, …, was Spanish.", "/^\\s*(my grandfather,?\\s*)?who died before i was born,?\\s*(was spanish)?\\s*\\.?\\s*$/i", "who replaces he; commas round the clause",
         "My grandfather, who died before I was born, was Spanish.", sk=NR, d="H", ans="My grandfather, who died before I was born, was Spanish"),
       F("Join with which: “The name Kusuma means 'flower'. It comes from Sanskrit.” → The name Kusuma, …, means 'flower'.", "/^\\s*(the name kusuma,?\\s*)?which comes from sanskrit,?\\s*(means 'flower'|means flower)?\\s*\\.?\\s*$/i", "which replaces it",
         "The name Kusuma, which comes from Sanskrit, means 'flower'.", sk=NR, d="H", ans="The name Kusuma, which comes from Sanskrit, means 'flower'"),
       F("Join with whose: “My sister is called Beth at home. Her real name is Elizabeth.” → My sister, …, is called Beth at home.", "/^\\s*(my sister,?\\s*)?whose (real )?name is elizabeth,?\\s*(is called beth at home)?\\s*\\.?\\s*$/i", "whose replaces her",
         "My sister, whose real name is Elizabeth, is called Beth at home.", sk=NR, d="H", ans="My sister, whose real name is Elizabeth, is called Beth at home"),
       F("Find the mistake. Type the whole sentence correctly: “Nakizumo, that is a Japanese tradition, is very popular.”", "Nakizumo, which is a Japanese tradition, is very popular", "", "Not that in a non-defining clause.", sk=NR, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “My aunt, who she lives in Hue, is a doctor.”", "My aunt, who lives in Hue, is a doctor", "", "who replaces she.", sk=NR, d="H"),
       MC("Which sentence gives EXTRA information about the only grandmother the writer has?", "My grandmother, who lives in Da Nang, is a teacher.", ["My grandmother who lives in Da Nang is a teacher.", "My grandmother that lives in Da Nang is a teacher."], o="O5", skill=NR,
          reason="The commas show extra information: the writer means her only grandmother."),
       C("Complete the article.", "The red-egg party, {0} is held when a baby is one month old, is popular in China. The grandparents, {1} often choose the name, are the guests of honour. The baby, {2} cheeks are painted red, gets lots of gifts.",
         ["which", "who", "whose"], "thing / people / possession", "which / who / whose", sk=NR, d="VH"),
       # Advanced
       F("Write one sentence about a family member with a non-defining clause (who / whose).", "/,\\s*(who|whose)\\b[^,]+,/i", "My uncle, who …, is …", "My uncle, who lives in Canada, is a pilot.", sk=NR, d="H", ans="My uncle, who lives in Canada, is a pilot"),
       F("Write one sentence about a festival with a non-defining clause (which).", "/,\\s*which\\b[^,]+,/i", "Tet, which …, is …", "Diwali, which lasts five days, is the festival of lights.", sk=NR, d="H", ans="Diwali, which lasts five days, is the festival of lights"),
       W("Write 3–4 sentences about the names in your family. Use who, which and whose in non-defining clauses (with commas).",
         [("uses , who …", ",\\s*who\\b"), ("uses , which …", ",\\s*which\\b"), ("uses , whose …", ",\\s*whose\\b")],
         "My name, which means 'peace', was chosen by my grandmother. My grandmother, who is 78, loves old names. My cousin Long, whose name means 'dragon', was born at Tet.",
         words=24, sent=(3, 5), sk="Writing", d="VH", hint="Who for people, which for things, whose for 'his / her'. Put commas round the extra information."),
       F("Review: Wesak, ___ is a Buddhist festival, takes place at the full moon.", "which", "", "which", sk=NR),
       F("Review: The singer, ___ songs are famous, is from Nigeria.", "whose", "", "whose", sk=NR),
       F("Review: Lorena, ___ is from Mexico, told us about her sister.", "who", "", "who", sk=NR),
       F("Review: Type the whole sentence correctly: “Eid, that comes after Ramadan, is a happy time.”", "Eid, which comes after Ramadan, is a happy time", "", "Not that between commas.", sk=NR, d="H"),
       ]
P25 += [F("Practice: The Yoruba naming ceremony, ___ takes place on the seventh or ninth day, is a big family event.", "which", "", "which", sk=NR),
        F("Practice: My cousin Mai, ___ is in her late twenties, is a nurse.", "who", "", "who", sk=NR),
        F("Practice: The baby, ___ grandmother chose her name, was born on New Year's Day.", "whose", "", "whose", sk=NR),
        F("Find the mistake. Type the whole sentence correctly: “Sweden, who is in the north of Europe, has a silver-spoon tradition.”", "Sweden, which is in the north of Europe, has a silver-spoon tradition", "", "A country → which.", sk=NR, d="H")]
BANK_25 = {"r": P25[0:7], "p": P25[7:15] + P25[22:], "a": P25[15:18], "m": P25[18:22]}

# ================================================================== 2.6 -ed / -ing adjectives (Track 14 + repeat)
T14 = L("Track 14 · April Fools' Day", "Hasan and Zahra talk about April Fools' jokes.", "cup:ge7/track14",
        [{"e": "🃏", "t": "Jokes"}, {"e": "🐆", "t": "Leopard Land"}, {"e": "🐟", "t": "A paper fish"}])
L26 = lis([MC("Listen to Track 14. What day is it?", "1st April – April Fools' Day", ["New Year's Day", "the day of the English exam"], o="O6", skill=LI, reason="It's on April 1st too. It's today!"),
           MC("Listen again. What was strange about the leopard photo?", "the colours were the wrong way round", ["it was a photo of a tiger", "it had no spots"], o="O6", skill=LI, reason="So the colours are the wrong way round."),
           F("Listen again. In which country is April Fools' Day catching on? Type one word.", "China", "", "April Fools' Day is catching on in China.", sk=LI),
           MC("Listen again. What did Zahra think about the paper fish trick?", "It doesn't sound very exciting.", ["It is amazing.", "It is frightening."], o="O6", skill=LI, reason="That doesn't sound very exciting.")], T14)
LR26 = REP("Track 14: everyday expressions. Listen, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge7/track14-1", "I read that April Fools' Day is catching on in China.", "What does 'catching on' mean? Type: becoming ___.", "popular", "becoming …", "catch on = become popular", ("📈", "Catching on")),
            seg("cup:ge7/track14-2", "I was surprised because I thought it was just something we did here.", "Type the -ed adjective you hear.", "surprised", "How did she feel?", "I was surprised", ("😲", "Surprised")),
            seg("cup:ge7/track14-3", "Hang on a minute.", "What does 'Hang on a minute' mean? Type: ___ a moment.", "wait", "Wait a …", "Hang on a minute = wait a moment.", ("✋", "Hang on")),
            seg("cup:ge7/track14-4", "What's that you've got on your back?", "What is on her back? Type two words: a paper ___.", "fish", "Poisson d'avril", "a paper fish", ("🐟", "A paper fish")),
            seg("cup:ge7/track14-5", "Anyway, I'm bored with this now.", "Type the -ed adjective you hear.", "bored", "How does she feel?", "I'm bored", ("🥱", "Bored"))], o="O6")
P26 = [F("Example: The film was boring. → I was bored.\nNow you: It was an ___ story, but I didn't believe it. (interest)", "interesting", "The story causes the feeling → -ing.", "interesting",
         (("interested", "-ed is how a person feels. The story → interesting."),), sk=PA),
       F("We stayed up late, so we were really ___ this morning. (tire)", "tired", "How we feel → -ed.", "tired", (("tiring", "How we feel → tired."),), sk=PA),
       F("We got lost because the directions were ___. (confuse)", "confusing", "", "confusing", (("confused", "The directions → confusing."),), sk=PA),
       F("The film made me laugh. It was very ___. (amuse)", "amusing", "", "amusing", sk=PA),
       F("I was ___ to get such a good mark. (amaze)", "amazed", "", "amazed", (("amazing", "How I felt → amazed."),), sk=PA),
       F("Zahra was ___ when she read about China. (surprise)", "surprised", "", "surprised", sk=PA),
       F("The paper fish trick isn't very ___. (excite)", "exciting", "", "exciting", sk=PA),
       # Practice
       F("Are you ___ in festivals? (interest)", "interested", "", "interested in", sk=PA),
       F("The fireworks were a bit ___ for the baby. (frighten)", "frightening", "", "frightening", sk=PA),
       F("The baby was ___ by the fireworks. (frighten)", "frightened", "", "frightened", sk=PA),
       F("Find the mistake. Type the whole sentence correctly: “I'm boring with this now.”", "I'm bored with this now|I am bored with this now", "", "How you feel → bored.", sk=PA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The headline was very surprised.”", "The headline was very surprising", "", "The headline → surprising.", sk=PA, d="H"),
       F("Type the expression that means 'wait a moment': Hang ___ a minute.", "on", "", "Hang on a minute.", sk="Vocabulary"),
       F("Type the expression: believe a joke that isn't true → fall ___ it", "for", "", "fall for it", sk="Vocabulary"),
       C("Complete the message.", "Guess what? I was really {0} (amaze) by the festival. The parade was {1} (excite) and the music was {2} (amuse). By the end, though, I was very {3} (tire)!",
         ["amazed", "exciting", "amusing", "tired"], "feeling → -ed; thing → -ing", "amazed / exciting / amusing / tired", sk=PA, d="H"),
       # Advanced
       F("Rewrite with an -ed adjective: “The news surprised me.” → I was …", "/^\\s*(i was\\s+)?surprised( by the news| at the news)?\\s*\\.?\\s*$/i", "I was surprised …", "I was surprised by the news.", sk=PA, d="H", ans="I was surprised by the news"),
       F("Rewrite with an -ing adjective: “I was bored by the film.” → The film was …", "/^\\s*(the film was\\s+)?boring\\s*\\.?\\s*$/i", "The film was …", "The film was boring.", sk=PA, d="H", ans="boring"),
       W("Have you ever played a trick on someone, or fallen for one? Write 3–4 sentences. Use one -ed and one -ing adjective and one expression from the lesson (fall for it, Guess what?, By the way, Hang on a minute).",
         [("uses an -ed adjective", "\\b(amazed|surprised|bored|confused|interested|frightened|annoyed|excited|tired|amused)\\b"),
          ("uses an -ing adjective", "\\b(amazing|surprising|boring|confusing|interesting|frightening|annoying|exciting|tiring|amusing)\\b"),
          ("uses an expression from the lesson", "fell for|fall for|guess what|by the way|hang on|nice one|catching on|wrong way round")],
         "Last April, I told my brother that school was closed. He fell for it and stayed in bed! He was really annoyed later, but my parents thought it was amusing. Guess what? This year he tricked me.",
         words=30, sent=(3, 6), sk="Writing", d="VH", hint="Who? What trick? How did people feel (-ed)? What was it like (-ing)?"),
       F("Review: The story was ___. (confuse)", "confusing", "", "confusing", sk=PA),
       F("Review: I felt ___ after the long walk. (exhaust)", "exhausted", "", "exhausted", sk=PA),
       MC("Review: which sentence is correct?", "The trick was amusing.", ["The trick was amused.", "I was amusing by the trick."], o="O6", skill=PA, reason="The trick → amusing."),
       ]
BANK_26 = {"r": L26[:1] + P26[0:6], "p": L26[1:] + [LR26] + P26[6:15], "a": P26[15:18], "m": P26[18:]}

# ================================================================== 2.7 Improve your writing (light)
P27 = [MC("You are writing for a partner school. What should paragraph 1 answer?", "When? Where? Why?", ["Who are your best friends?", "What did you eat yesterday?"], o="O7", skill=DS, reason="Paragraph 1: when, where and why."),
       F("Complete with a sequence word: ___, we decorate the pole. Then we lift it.", "First", "", "First starts the sequence.", sk=DS),
       F("Complete: ___, we have a special meal. (after that)", "Afterwards|Next|Later|Then", "", "Afterwards / Next / Later.", sk=DS),
       F("Join with which: “We eat banh chung. It is a square rice cake.” → We eat banh chung, …", "/^\\s*(we eat banh chung,\\s*)?which is a square rice cake\\s*\\.?\\s*$/i", ", which …", "We eat banh chung, which is a square rice cake.", sk=NR, d="H",
         ans="which is a square rice cake"),
       F("Find the mistake. Type the whole sentence correctly: “The most excited moment is the fireworks.”", "The most exciting moment is the fireworks", "", "The moment → exciting.", sk=PA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “It is a three-days festival.”", "It is a three-day festival", "", "three-day", sk=CA, d="H"),
       MC("Which sentence is the best conclusion?", "All in all, Midsummer brings everyone together and I love it.", ["First, we decorate the pole.", "It takes place in June."], o="O7", skill=DS, reason="A conclusion sums up and gives a final opinion."),
       F("Write the first sentence of a description of a festival in your country. Say when and where it takes place.", "/\\b(every year|each year|in|on|at)\\b.*\\b(takes place|is celebrated|celebrate|there (is|are))\\b|\\b(takes place|is celebrated)\\b.*\\b(in|on|at)\\b/i",
         "Every year in …, … takes place …", "Every year in February, people all over Vietnam celebrate Tet.", sk=DS, d="H", ans="Every year in February, people all over Vietnam celebrate Tet")]
BANK_27 = {"r": P27[:7], "p": P27[7:]}

# ================================================================== 2.9 Poetry (Track 15)
T15 = L("Track 15 · Two festival poems", "You will hear two poems: one about dragon boat races and one about a New Year dragon.", "cup:ge7/track15",
        [{"e": "🛶", "t": "Poem 1"}, {"e": "🐉", "t": "Poem 2"}])
L29 = lis([MC("Listen to Track 15. What is the first poem about?", "dragon boat races", ["a lantern festival", "a spring picnic"], o="O9", skill=LI, reason="The title is about the dragon boat races."),
           MC("Listen again. At the start of the first poem, the air and water are …", "quiet and still, before the race", ["noisy and wild", "full of fireworks"], o="O9", skill=LI, reason="The poem begins in silence before the race."),
           MC("Listen again. What is the dragon doing in the second poem?", "dancing and putting on a show", ["sleeping", "flying over the sea"], o="O9", skill=LI, reason="It moves to and fro and puts on a show."),
           MC("Listen again. What does the dragon bring at the end of the second poem?", "good luck and a happy new year", ["rain", "a storm"], o="O9", skill=LI, reason="It is a sign of good luck and a happy new year.")], T15)
P29 = [F("Type a word that rhymes with 'night' and means what lanterns give.", "light", "", "night / light", sk=PO),
       F("Type a word that rhymes with 'gold'.", "/^\\s*(told|old|cold|bold|hold|sold|fold|rolled|gold|mould)\\s*$/i", "-old", "told, old, cold …", sk=PO, ans="told"),
       F("Change to an -ing form for a poem: The drums beat. → Drums ___", "beating", "", "beating", sk=PO),
       W("Write a short poem (4–6 lines) about a festival you know. Use -ing words, colours and at least one rhyme.",
         [("uses -ing words", "\\b\\w+ing\\b[\\s\\S]*\\b\\w+ing\\b"), ("uses colour words", "red|gold|green|blue|yellow|white|silver|pink|orange|purple"), ("has a rhyme (lines ending in the same sound)", "[\\s\\S]")],
         "Lanterns glowing, red and gold,\nDrums are beating, brave and bold,\nChildren laughing in the street,\nDragons dancing to the beat.", words=16, sent=(1, 8), sk="Writing", d="VH", hint="Choose a festival. Think: what can you see, hear and feel? Make two lines end with the same sound.")]
BANK_29 = {"r": L29 + P29[:3], "p": P29[3:]}

BANK = {"2.1": BANK_21, "2.2": BANK_22, "2.3": BANK_23, "2.4": BANK_24, "2.5": BANK_25, "2.6": BANK_26, "2.7": BANK_27, "2.9": BANK_29}
BANK_KEEP_WRITING = {}

# ================================================================== Reading rounds (inside Practice)
def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 7, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


READ = {
    "2.1": R("Information text", "Find out how Tet is celebrated and why its traditions matter.", "Lesson 2.1 (LB p. 42)",
             "Tet is the Vietnamese New Year. You are going to read about what families do before and during it.",
             [["lunar", "connected with the moon"], ["ancestors", "family members who lived long ago"], ["offering", "something you give to show respect"], ["symbolise", "be a sign of"]],
             "As you read, find one thing people do before Tet and one thing they do on the first day.",
             MC("What is the text mainly about?", "how Tet is celebrated", ["how to cook banh chung", "fireworks around the world"], o="O1", skill=RD, reason="Each paragraph describes a Tet tradition."),
             [ev(MC("Why does Tet fall in January or February?", "it follows the lunar calendar", ["it is always on 1st January", "it is in the summer"], o="O1", skill=RD, reason="Paragraph 1: it welcomes the lunar New Year."), 1),
              EVQ("Which paragraph tells you what people do with money they owe?", 2, 6, "Paragraph 2: they pay back any money they owe."),
              ev(F("When do families make offerings to their ancestors? On the last ___ of the old year. Type one word.", "afternoon", "", "Paragraph 3: on the last afternoon of the old year.", sk=RD), 3),
              ev(MC("Why do children receive lucky money?", "in return for their good wishes to their grandparents", ["for doing homework", "for cleaning the house"], o="O1", skill=RD,
                    reason="One step of inference: paragraph 4 says they wish their grandparents a long life and 'in return' receive money."), 4),
              EVQ("Which paragraph explains what banh chung symbolises?", 5, 6, "Paragraph 5: it symbolises the earth."),
              ev(MC("In paragraph 6, what does 'this guest' refer to?", "the first visitor of the New Year", ["the grandmother", "the ancestor"], o="O1", skill=RD, reason="The first visitor to the house in the New Year."), 6)],
             [F("Paragraph 3: “___ midnight, people welcome the New Year.” Type the preposition.", "At", "", "At midnight.", sk=PT),
              F("Paragraph 4: “___ the first day of Tet, people visit their close family.” Type the preposition.", "On", "", "On the first day.", sk=PT),
              F("Paragraph 1: “it usually falls ___ late January”. Type the preposition.", "in", "", "in + month.", sk=PT)],
             W("Read to write: describe one New Year tradition from your family in 3–4 sentences. Use in, on and at.",
               [("uses in / on / at in time phrases", "\\b(in|on|at)\\s+(january|february|new year|midnight|the first|the morning|the evening|the last)"), ("describes what your family does", "we|my family|my parents|my grandparents")],
               "On New Year's Eve, my family cooks a big dinner. At midnight, we go outside and watch the fireworks. On the first morning, we visit my grandparents.", words=25, sent=(3, 5), sk="Writing", d="VH")),
    "2.2": R("Information text", "Compare three festivals of light.", "Lesson 2.2 (LB pp. 44–45)",
             "Diwali, Eid al-Fitr and Wesak are celebrated by millions of people.",
             [["religion", "a belief in a god or gods"], ["fasting", "going without food or drink"], ["procession", "a line of people walking in a celebration"], ["reflection", "careful thinking"]],
             "As you read, find when each festival takes place.",
             MC("What do the three festivals have in common, according to the text?", "they all have light at their centre and bring families together", ["they are all in October", "they all last five days"], o="O2", skill=RD, reason="Paragraphs 1 and 5."),
             [EVQ("Which paragraph is about Eid al-Fitr?", 3, 5, "Paragraph 3 describes Eid al-Fitr."),
              ev(MC("What are diyas?", "small oil lamps", ["colourful patterns", "sweet dishes"], o="O2", skill=RD, reason="Paragraph 2: small oil lamps called diyas."), 2),
              ev(F("What do families share after prayers at Eid? Sweet ___. Type one word.", "dishes", "", "Paragraph 3: share sweet dishes.", sk=RD), 3),
              ev(MC("Which festival takes place at the full moon?", "Wesak", ["Diwali", "Eid al-Fitr"], o="O2", skill=RD, reason="Paragraph 4: at the full moon in April, May or early June."), 4),
              ev(MC("Why does the writer call the festivals 'a time for reflection'?", "people think about their lives and about being kind", ["people look in mirrors", "people stay at home alone"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Ask about a word from paragraph 2: What ___ 'rangoli' mean?", "does", "", "What does … mean?", sk=ME),
              F("Ask how to spell the festival in paragraph 4: How do you ___ 'Wesak'?", "spell", "", "How do you spell …?", sk=ME)],
             W("Read to write: compare two of the festivals in 3 sentences (when, how long, one key feature).",
               [("names two festivals", "(diwali|eid|wesak)[\\s\\S]*(diwali|eid|wesak)"), ("says when or how long", "october|november|moon|april|may|june|days|ramadan|lasts"), ("gives a key feature", "lamp|diya|rangoli|prayer|sweet|white|lantern|temple")],
               "Diwali takes place in October or November and lasts five days. Wesak is at the full moon in spring. At Diwali people light diyas, but at Wesak they carry paper lanterns.", words=25, sent=(3, 4), sk="Writing", d="VH")),
    "2.3": R("Information text", "Find out about hanami and notice compound adjectives.", "Lesson 2.3 (LB p. 46)",
             "In Japan, people welcome spring under the cherry trees.", [["blossom", "flowers on a tree"], ["emperor", "the ruler of an empire"], ["colleague", "a person you work with"], ["gather", "come together"]],
             "As you read, find out why the blossom is special.",
             MC("What is the main idea?", "hanami is a spring tradition of enjoying cherry blossom together", ["Japan has many emperors", "picnics are expensive in Japan"], o="O3", skill=RD, reason="Paragraph 1 and paragraph 5."),
             [ev(MC("How old is the tradition?", "more than a thousand years", ["about ten years", "about a hundred years"], o="O3", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph tells you what people eat?", 3, 5, "Paragraph 3: rice balls, sweet rice cakes and bento boxes."),
              ev(F("What is night-time viewing called? Type one word.", "yozakura", "", "Paragraph 4.", sk=RD), 4),
              ev(MC("Why do people arrive early?", "to find the best places", ["to cook breakfast", "to meet the emperor"], o="O3", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What does the writer think hanami teaches?", "to slow down and enjoy the moment", ["to work harder", "to travel more"], o="O3", skill=RD, reason="One step of inference from paragraph 5."), 5)],
             [F("Paragraph 1: “the ___ cherry trees” (pink and white). Type the compound adjective.", "pink-and-white", "", "pink-and-white", sk=CA),
              F("Paragraph 3: “They bring ___ picnics.” Type the compound adjective.", "home-made", "", "home-made", sk=CA)],
             W("Read to write: describe a festival or picnic you went to in 3 sentences. Use two compound adjectives.",
               [("uses two compound adjectives", "\\b\\w+-\\w+\\b[\\s\\S]*\\b\\w+-\\w+\\b|brightly coloured"), ("describes the event", "picnic|festival|park|trees|party|celebrat")], "Last spring we had a fun-filled picnic in the park. My aunt brought home-made cakes, and the trees were covered in pink blossom.",
               words=20, sent=(2, 4), sk="Writing", d="VH")),
    "2.4": R("Information text", "Compare coming-of-age celebrations.", "Lesson 2.4 (LB p. 48)",
             "In many countries, families celebrate when a teenager starts to become an adult.", [["adult", "a grown-up person"], ["formal", "following polite rules for a special event"], ["kimono", "a long traditional Japanese robe"], ["proud", "pleased about someone's success"]],
             "As you read, note the age for each celebration.",
             MC("What is the text about?", "celebrations for teenagers becoming adults", ["wedding traditions", "birthday cakes"], o="O4", skill=RD, reason="Paragraph 1."),
             [ev(MC("At what age is a quinceañera?", "15", ["16", "20"], o="O4", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes a less formal party?", 4, 5, "Paragraph 4: a sweet sixteen is usually less formal."),
              ev(F("In which month is Coming of Age Day? Type it.", "January", "", "Paragraph 3.", sk=RD), 3),
              ev(MC("What do all the celebrations show, according to the writer?", "the family is proud of the teenager", ["teenagers want presents", "adults like parties"], o="O4", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: young people who turn 20 are in their early ___. Type one word.", "twenties", "", "20 → early twenties.", sk=AG)],
             W("Read to write: describe a special birthday or occasion in your country in 3 sentences. Say the age and what happens.",
               [("gives an age", "\\d+|teen|twent|adult"), ("says what happens", "party|wear|family|celebrate|gift|eat")], "In my country, a first birthday is special. The baby wears new clothes and chooses an object from a tray. All the family come to celebrate.",
               words=22, sent=(3, 4), sk="Writing", d="VH")),
    "2.5": R("Information text", "Learn how families welcome a new baby and notice extra information in commas.", "Lesson 2.5 (LB p. 50)",
             "Families around the world have special traditions for a new baby.", [["ceremony", "a formal event"], ["dye", "change the colour of something"], ["guest of honour", "the most important guest"], ["tray", "a flat object for carrying things"]],
             "As you read, find what happens in each country.",
             MC("What is the main idea?", "families have different ways to welcome a baby", ["babies sleep a lot", "names are hard to choose"], o="O5", skill=RD, reason="Paragraph 1."),
             [ev(MC("Why are the eggs red in China?", "red means happiness", ["red is cheap", "babies like red"], o="O5", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about Nigeria?", 3, 5, "Paragraph 3: the Yoruba community."),
              ev(MC("What might the object a baby chooses in Vietnam show?", "what he or she might become", ["what the baby wants to eat", "the baby's name"], o="O5", skill=RD, reason="Paragraph 4."), 4),
              ev(F("What is the traditional gift in Sweden? A silver ___. Type one word.", "spoon", "", "Paragraph 5.", sk=RD), 5)],
             [F("Paragraph 2: “The red-egg party, ___ is held at the end of the first month, …” Type the relative pronoun.", "which", "", "which = a thing", sk=NR),
              F("Paragraph 3: “The baby's grandparents, ___ often choose one of the names, …” Type it.", "who", "", "who = people", sk=NR)],
             W("Read to write: describe a baby tradition from your country in 3 sentences, with one non-defining clause.",
               [("uses a non-defining clause", ",\\s*(who|which|whose)\\b"), ("describes a baby tradition", "baby|birthday|tradition|name")], "In Vietnam, a baby's first birthday, which is called thoi noi, is a big event. The baby chooses an object from a tray. The grandparents, who love the party, give red envelopes.",
               words=25, sent=(3, 4), sk="Writing", d="VH")),
    "2.6": R("Information text", "Read about famous April Fools' jokes and notice -ed and -ing adjectives.", "Lesson 2.6 (LB p. 52)",
             "On 1st April, people play jokes – and so do newspapers and TV.", [["viewer", "a person who watches TV"], ["announce", "tell people officially"], ["annoyed", "a little angry"], ["hurtful", "making someone feel sad"]],
             "As you read, decide which joke you think is the best.",
             MC("What is the text mainly about?", "famous April Fools' jokes", ["how to grow spaghetti", "the history of France"], o="O6", skill=RD, reason="Paragraph 1."),
             [EVQ("Which paragraph is about a joke on television?", 2, 5, "Paragraph 2: a British television programme."),
              ev(MC("How did people feel after the bell joke?", "annoyed", ["amused", "bored"], o="O6", skill=RD, reason="Paragraph 3."), 3),
              ev(F("What is the French trick called in English? April ___. Type one word.", "fish", "", "Paragraph 4.", sk=RD), 4),
              ev(MC("What does the writer think a good joke should NOT be?", "hurtful", ["amusing", "short"], o="O6", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Many viewers were ___.” Type the -ed adjective.", "amazed", "", "amazed = how people felt", sk=PA),
              F("Paragraph 5: “The best jokes are ___, not hurtful.” Type the -ing adjective.", "amusing", "", "amusing", sk=PA)],
             W("Read to write: which joke in the text do you like best? Explain in 3 sentences with one -ed and one -ing adjective.",
               [("names a joke", "spaghetti|bell|fish"), ("uses -ed and -ing adjectives", "\\w+ed\\b[\\s\\S]*\\w+ing\\b|\\w+ing\\b[\\s\\S]*\\w+ed\\b")], "I like the spaghetti joke best. It was amusing because nobody was hurt. I would be amazed to see spaghetti on a tree!",
               words=22, sent=(3, 4), sk="Writing", d="VH")),
    "2.7": R("Description (model)", "See how a good festival description is organised.", "Lesson 2.7 (LB pp. 54–55)",
             "This is a model description of Midsummer in Sweden, written for a partner school.", [["meadow", "a field of grass and flowers"], ["pole", "a long, tall piece of wood"], ["crown", "a ring worn on the head"], ["neighbour", "a person who lives near you"]],
             "As you read, give each paragraph a job: when / what / detail / opinion / conclusion.",
             MC("How is the description organised?", "five paragraphs, each with one job", ["one long paragraph", "a list of questions"], o="O7", skill=RD, reason="Paragraphs: when and why → what happens → more detail → personal → conclusion."),
             [EVQ("Which paragraph answers When? Where? Why?", 1, 5, "Paragraph 1."),
              EVQ("Which paragraph uses First and Next?", 2, 5, "Paragraph 2."),
              ev(MC("Which word in paragraph 3 shows the order of events?", "Afterwards", ["amusing", "traditional"], o="O7", skill=DS, reason="Afterwards is a sequence word."), 3),
              EVQ("Which paragraph is the conclusion?", 5, 5, "Paragraph 5 sums up.")],
             [F("Paragraph 2: “Next, we lift it up together, ___ is always the most exciting moment.” Type the missing word.", "which", "", ", which …", sk=NR),
              F("Paragraph 3: “Some of the songs are quite ___.” Type the -ing adjective.", "amusing", "", "amusing", sk=PA)],
             W("Read to write: write a plan for your own description – one short note for each of the five paragraphs.",
               [("paragraph 1: when / where / why", "when|where|why|every year|in|on"), ("what happens with sequence words", "first|next|then|later|afterwards"), ("conclusion", "all in all|conclusion|everyone|love")],
               "1 Tet, late January, all over Vietnam, new year.\n2 First clean the house, next offerings, then fireworks.\n3 Banh chung, which …\n4 My favourite: fireworks.\n5 All in all, family time.",
               words=20, sent=(1, 8), sk="Writing", d="VH")),
    "2.9": R("Poem (Camday)", "Read a festival poem and notice rhyme and -ing words.", "Lesson 2.9 Poetry (LB pp. 58–60)",
             "Poems about festivals help us see, hear and feel the celebration.", [["verse", "a group of lines in a poem"], ["rhyme", "words with the same end sound"], ["mooncake", "a round cake eaten at the Mid-Autumn Festival"], ["fade", "slowly become quieter or weaker"]],
             "As you read, find the words that rhyme.",
             MC("What is the poem about?", "a night-time lantern festival", ["a boat race", "a snowy morning"], o="O9", skill=RD, reason="Lanterns, moon and mooncakes at night."),
             [ev(MC("What are the dragons doing in verse 2?", "dancing and swirling", ["sleeping", "flying away"], o="O9", skill=RD, reason="Verse 2: dragons dancing, swirling, free."), 2),
              EVQ("Which verse tells you what each lantern holds?", 3, 3, "Verse 3: every lantern holds a wish."),
              ev(F("Which word rhymes with 'run' in verse 2? Type it.", "everyone", "", "run / everyone", sk=PO), 2),
              ev(MC("How does the poet feel about the festival?", "warm and happy", ["bored", "frightened"], o="O9", skill=RD, reason="One step of inference: welcome, wishes, light guiding us home."), 3)],
             [F("Verse 1: find the word that rhymes with 'bright'. Type it.", "Night", "", "bright / Night", sk=PO),
              F("Verse 2: find an -ing word that describes the drums. Type it.", "beating", "", "Drums are beating", sk=PO)],
             W("Read to write: add one more verse (2–4 lines) to 'Lantern Night' with a rhyme and an -ing word.",
               [("uses an -ing word", "\\b\\w+ing\\b"), ("writes at least two lines", "\\n|/")], "Grandpa smiling, tea in hand,\nMusic floating through the land.", words=8, sent=(1, 6), sk="Writing", d="VH")),
}

# ================================================================== 7 pause questions per video (k1–k7)
STOPS = {
    "2.1": [K("O1", "In the opening text, when does Tet usually fall?", "in late January or in February", "in December", "in the summer", "It welcomes the lunar New Year in late January or February."),
            K("O1", "Which word means “connected with the moon”?", "lunar", "crops", "wisdom", "lunar = connected with the moon."),
            K("O1", "Which preposition do we use with months and seasons?", "in", "on", "at", "in January, in spring."),
            K("O1", "Which is correct?", "on New Year's Eve", "in New Year's Eve", "at New Year's Eve", "A day → on."),
            K("O1", "The fireworks start ___ midnight.", "at", "in", "on", "Clock times → at."),
            K("O1", "We always have a big meal ___ New Year.", "at", "on", "in", "Festivals → at."),
            K("O1", "Which sentence is correct?", "We watch the fireworks at midnight.", "We watch the fireworks in midnight.", "We watch the fireworks on midnight.", "at midnight.")],
    "2.2": [K("O2", "In the opening text, what do the three festivals have at their centre?", "light", "music", "food", "Festivals of light."),
            K("O2", "Which word means “going without food or drink”?", "fasting", "prayers", "reflection", "fasting."),
            K("O2", "Why do we ask questions about new words?", "to understand their meaning and spelling", "to finish faster", "to change the topic", "We ask what they mean and how to spell them."),
            K("O2", "Which question is correct?", "What does 'fasting' mean?", "What means 'fasting'?", "What does 'fasting' means?", "What does … mean?"),
            K("O2", "How do you ___ 'procession'?", "spell", "spelling", "spells", "How do you spell …?"),
            K("O2", "Which question asks about a plural word?", "What are 'diyas'?", "What is 'diyas'?", "What does 'diyas'?", "Plural → What are …?"),
            K("O2", "Which question is correct?", "How do you spell 'temple'?", "How you spell 'temple'?", "How does you spell 'temple'?", "How do you …?")],
    "2.3": [K("O3", "In the opening text, what does hanami mean?", "looking at flowers", "eating rice", "a spring dance", "Hanami means 'looking at flowers'."),
            K("O3", "Which word means “a large fire outside”?", "bonfire", "lantern", "pancake", "bonfire."),
            K("O3", "A compound adjective is …", "two words joined to describe a noun", "a verb in the past", "a long sentence", "e.g. snow-covered."),
            K("O3", "Streets covered in snow are …", "snow-covered streets", "covered-snow streets", "snow-cover streets", "noun + past participle."),
            K("O3", "A festival that lasts four days is a …", "four-day festival", "four-days festival", "four days festival", "No -s: four-day."),
            K("O3", "Which is correct?", "brightly coloured costumes", "bright-colour costumes", "coloured-brightly costumes", "adverb + adjective."),
            K("O3", "Which sentence is correct?", "It was a three-day festival.", "It was a three-days festival.", "It was a festival three-day.", "three-day before the noun.")],
    "2.4": [K("O4", "In the opening text, how old is a girl at her quinceañera?", "15", "18", "21", "Her fifteenth birthday."),
            K("O4", "Which word means “a young child who is learning to walk”?", "toddler", "teenager", "adult", "toddler."),
            K("O4", "In your early teens means you are …", "13 or 14", ("16–19", "That is the end of the teens. Early means the first years."), ("20–29", "These are your twenties. Which ages end in -teen?"), "Teens end in -teen: thirteen to nineteen. Early means the first of them: 13 or 14. Twelve is not a teen yet."),
            K("O4", "My uncle is 28. He's in his …", "late twenties", "early twenties", "late teens", "28 is late twenties."),
            K("O4", "My parents are 45 and 48. They're …", "middle-aged", "elderly", "teenagers", "40 to 60 is middle-aged."),
            K("O4", "My great-grandmother is 89. She's …", "elderly", "middle-aged", "a toddler", "Over 80 is elderly."),
            K("O4", "Which sentence is correct?", "My brother is in his early teens.", "My brother is in his early teenagers.", "My brother is in early teen.", "in his early teens.")],
    "2.5": [K("O5", "In the opening text, what colour are the eggs at a Chinese baby's party?", "red", "white", "gold", "Eggs dyed red."),
            K("O5", "Which word means “a short, well-known saying that gives advice”?", "proverb", "contest", "referee", "proverb."),
            K("O5", "A non-defining relative clause …", "adds extra information between commas", "tells us which person we mean", "never has commas", "Extra information, with commas."),
            K("O5", "Which word can we NOT use in a non-defining clause?", "that", "which", "who", "Never that between commas."),
            K("O5", "Tet, ___ lasts about a week, is in spring.", "which", "who", "that", "A thing → which."),
            K("O5", "Ayodeji, ___ name means 'twice the joy', is a singer.", "whose", "who's", "which", "His name → whose."),
            K("O5", "Which sentence is correct?", "My aunt, who lives in Hue, is a doctor.", "My aunt, who she lives in Hue, is a doctor.", "My aunt, that lives in Hue, is a doctor.", "who replaces she; not that.")],
    "2.6": [K("O6", "In the opening text, what did the 1957 TV programme show?", "spaghetti growing on trees", "a flying car", "a talking cat", "Farmers picking spaghetti from trees."),
            K("O6", "What does “fall for something” mean?", "believe something that is not true", "fall over", "fall in love", "fall for = believe a trick."),
            K("O6", "-ed adjectives describe …", "how people feel", "the thing that causes the feeling", "the past", "-ed = how people feel."),
            K("O6", "The film made me laugh. It was very …", "amusing", "amused", "amuse", "The film → -ing."),
            K("O6", "I was ___ to get such a good mark.", "amazed", "amazing", "amaze", "How I felt → -ed."),
            K("O6", "We got lost because the directions were …", "confusing", "confused", "confuse", "The directions → -ing."),
            K("O6", "Which sentence is correct?", "I'm bored with this now.", "I'm boring with this now.", "I'm bore with this now.", "How you feel → bored.")],
    "2.7": [K("O7", "In the opening description, what is the most exciting moment?", "lifting up the pole", "the meal", "the songs", "Lifting the pole."),
            K("O7", "Which word means “after something else has happened”?", "afterwards", "village", "choir", "afterwards."),
            K("O7", "What does paragraph 1 of a description answer?", "When? Where? Why?", "What is your opinion?", "What did you eat?", "When, where and why."),
            K("O7", "Which word starts a sequence?", "First", "Afterwards", "Finally", "First."),
            K("O7", "The cake, ___ has fruit on top, is delicious.", "which", "who", "that", "Extra information about a thing → which."),
            K("O7", "Which sentence is the best conclusion?", "All in all, everyone has a wonderful time.", "First, we decorate the pole.", "It takes place in June.", "A conclusion sums up."),
            K("O7", "Which sentence is correct?", "The most exciting moment is the fireworks.", "The most excited moment is the fireworks.", "The most excite moment is the fireworks.", "The moment → exciting.")],
    "2.9": [K("O9", "In the opening poem, what colours are the lanterns?", "red and gold", "blue and white", "green and silver", "Lanterns floating, red and gold."),
            K("O9", "Which word means “words that end with the same sound”?", "rhyme", "rhythm", "verse", "rhyme."),
            K("O9", "Why do poets use -ing words?", "to show movement and action", "to make the poem shorter", "to talk about the past", "-ing words show movement."),
            K("O9", "Which word rhymes with 'night'?", "light", "late", "moon", "night / light."),
            K("O9", "A group of lines in a poem is a …", "verse", "prow", "paddle", "verse."),
            K("O9", "Which is the most vivid verb for a dragon?", "dances", "is", "goes", "dances."),
            K("O9", "Which line has a rhyme pair?", "Drums are beating, children run, / Mooncakes shared with everyone", "Lanterns floating, red and blue, / Moon above the river bright", "Paper stars and paper birds, / Every lantern holds a wish", "run / everyone rhyme.")],
}

# ================================================================== Unit Test 2
T10t = L("Track 10 · New Year in Cuba", "A presenter describes New Year traditions in Cuba.", "cup:ge7/track10", [{"e": "🇨🇺", "t": "Cuba"}, {"e": "🍇", "t": "Midnight"}])
T13t = L("Track 13 · A special birthday", "Lorena talks about a special birthday in her country.", "cup:ge7/track13", [{"e": "🇲🇽", "t": "Mexico"}, {"e": "👗", "t": "The party"}])
T11t = L("Track 11 · The carnival of Barranquilla", "A reporter talks to a girl at a carnival.", "cup:ge7/track11", [{"e": "🇨🇴", "t": "Colombia"}, {"e": "💐", "t": "Flowers"}])
T12t = L("Track 12 · A family photo", "Lisa shows Ella a family photo.", "cup:ge7/track12", [{"e": "📷", "t": "The photo"}, {"e": "👪", "t": "The family"}])
LA1 = [MC("Why do people in Cuba clean the house before New Year?", "to get rid of old things they don't need", ["because guests are coming", "to find lost money"], reason="We clean the house to get rid of old things that we don't need any more."),
       F("Where do people put the candles? In the ___. Type one word.", "windows", "", "we light candles and put them in the windows", sk=LI),
       MC("What do people eat with the whole family on New Year's Eve?", "a special meal with meat, salad and fried bananas", ["only twelve grapes", "a birthday cake"], reason="It may include meat with salad, fried bananas and a special pudding."),
       C("Complete the summary. (2 marks)", "At midnight people eat twelve {0}. After midnight they throw a bucket of {1} out of the door.", ["grapes", "water"], "", "grapes / water", sk=LI)]
LA2 = [MC("At what age do girls have a special party in Lorena's country?", "15", ["18", "21"], reason="we have a special party when we're 15"),
       MC("What kind of occasion is it?", "a formal occasion", ["a small family dinner", "a school event"], reason="It's a formal occasion."),
       F("What must boys wear as guests? A smart ___. Type one word.", "suit", "", "they have to wear a smart suit", sk=LI),
       C("Complete the summary. (2 marks)", "Lorena's sister was worried about wearing a long {0}, but she had a {1} time.", ["dress", "lovely"], "", "dress / lovely", sk=LI)]
LB1 = [MC("How big is the carnival of Barranquilla?", "the second-largest carnival in the world", ["the largest in the world", "a small local carnival"], reason="the second-largest carnival in the world"),
       F("When is the carnival? At the end of February or the beginning of ___. Type one word.", "March", "", "the beginning of March", sk=LI),
       MC("What is the first day called?", "the Battle of Flowers", ["the Night of Lanterns", "the Day of Music"], reason="The first day is the Battle of Flowers."),
       C("Complete the summary. (2 marks)", "It is a {0}-day event. The Battle of Flowers goes back to {1}.", ["four", "1903"], "", "four / 1903", sk=LI)]
LB2 = [MC("Why did Lisa's family get together?", "to celebrate the birth of a baby", ["for a wedding", "for New Year"], reason="to celebrate the birth of her baby"),
       F("How old is Lisa's brother? Type a number.", "18|eighteen", "", "He's 18.", sk=LI),
       MC("Where are Lisa's parents standing in the photo?", "at the back", ["at the front", "in the middle"], reason="They're standing at the back."),
       C("Complete the summary. (2 marks)", "Lisa's mum is {0} and her great-grandmother is {1}.", ["45", "89"], "", "45 / 89", sk=LI)]
TXA = """The Kite Festival
Every year on 14th January, the sky over the city of Ahmedabad in India fills with thousands of colourful kites. This is Uttarayan, which celebrates the end of winter and the start of longer, warmer days.
Preparations start weeks before. Families buy paper kites and spools of string, and some people make their own kites at home. On the morning of the festival, everyone goes up onto the flat roofs of their houses.
The aim of the game is to cut the strings of other people's kites. When a kite is cut, people shout 'Kai po che!', which means 'I have cut it!'. Children run through the streets to catch the falling kites.
In the evening, people send paper lanterns into the dark sky. 'It's my favourite moment,' says Priya, aged 13. 'The sky looks like it is full of stars. I always feel a bit sad when the festival ends.'"""
TXB = """Lanterns on the River
Once a month, on the night of the full moon, the old town of Hoi An in Vietnam turns off its electric lights. The streets glow instead with hundreds of silk lanterns in red, yellow and blue.
The tradition began in 1998, when the town wanted to celebrate its history as a busy trading port. Today, visitors from all over the world come to see it.
Children sell small paper lanterns with candles inside. People place them on the Thu Bon River and make a wish as the lanterns float away. In the streets, there are traditional games, music and poetry.
'I come every month with my grandmother,' says Nam, aged 12. 'She tells me stories about the old days. It is never boring – I always see something new.'"""
RA = [MC("When does Uttarayan take place?", "on 14th January", ["at the full moon", "in the summer"], reason="Every year on 14th January."),
      F("What does Uttarayan celebrate? The end of ___. Type one word.", "winter", "", "the end of winter", sk=RD),
      MC("Where do people go on the morning of the festival?", "onto the flat roofs of their houses", ["to the river", "to the temple"], reason="everyone goes up onto the flat roofs"),
      F("What do people shout when a kite is cut? Type the two words in quotation marks: Kai po ___", "che|che!", "", "'Kai po che!'", sk=RD),
      MC("What do children do?", "run through the streets to catch falling kites", ["sell lanterns", "sing songs"], reason="Children run through the streets to catch the falling kites."),
      F("In paragraph 3, what does 'which' refer to in “which means 'I have cut it!'”? The words Kai po ___. Type one word.", "che", "", "which = the shout 'Kai po che!'", sk=RD),
      C("Evidence (2 marks): is the evening Priya's favourite part? Type yes or no, then copy the words that show it.", EV, ["yes", "/it['’]s my favourite moment/i || It's my favourite moment"], "", "yes – “It's my favourite moment”.", sk=RD),
      C("Evidence (2 marks): how does Priya feel when the festival ends? Type one feeling, then copy the words that show it.", EV, ["/^\\s*(sad|a bit sad|unhappy)\\s*$/i || sad", "/i always feel a bit sad/i || I always feel a bit sad"], "", "sad – “I always feel a bit sad”.", sk=RD)]
RB = [MC("How often is the lantern night in Hoi An?", "once a month", ["once a year", "every night"], reason="Once a month, on the night of the full moon."),
      F("When did the tradition begin? Type the year.", "1998", "", "in 1998", sk=RD),
      MC("Why did the town start the tradition?", "to celebrate its history as a trading port", ["to save electricity", "to welcome spring"], reason="to celebrate its history as a busy trading port"),
      F("Where do people place the small lanterns? On the Thu Bon ___. Type one word.", "River", "", "on the Thu Bon River", sk=RD),
      MC("What do people do as the lanterns float away?", "make a wish", ["sing a song", "take photos"], reason="make a wish as the lanterns float away"),
      F("Who does Nam come with? His ___. Type one word.", "grandmother", "", "I come every month with my grandmother", sk=RD),
      C("Evidence (2 marks): does Nam find the evening boring? Type yes or no, then copy the words that show it.", EV, ["no", "/it is never boring/i || It is never boring"], "", "no – “It is never boring”.", sk=RD),
      C("Evidence (2 marks): what does Nam's grandmother do? Type a short answer, then copy the words that show it.", EV,
        ["/(tells|tell)( him)? stories|stories/i || tells stories", "/she tells me stories about the old days/i || She tells me stories about the old days"], "", "tells stories – “She tells me stories about the old days”.", sk=RD)]
GA = [F("Use of English: Many festivals take place ___ spring.", "in", "", "in", sk=PT),
      F("Use of English: The fireworks start ___ midnight.", "at", "", "at", sk=PT),
      F("Use of English: We visit our grandparents ___ New Year's Day.", "on", "", "on", sk=PT),
      F("Use of English: a festival that lasts four days → a ___ festival", "four-day", "", "four-day", sk=CA),
      F("Use of English: pancakes made at home → ___ pancakes", "home-made|homemade", "", "home-made", sk=CA),
      F("Use of English: Tet, ___ lasts about a week, is in spring.", "which", "", "which", sk=NR),
      F("Use of English: My aunt, ___ name is Lan, lives in Hue.", "whose", "", "whose", sk=NR),
      F("Use of English: The film was very ___. (amuse)", "amusing", "", "amusing", sk=PA),
      F("Use of English: I was ___ by the news. (surprise)", "surprised", "", "surprised", sk=PA),
      MC("Use of English: Choose the correct sentence.", "Eid, which comes after Ramadan, is a happy time.", ["Eid, that comes after Ramadan, is a happy time.", "Eid, who comes after Ramadan, is a happy time."], reason="which, not that")]
GB = [F("Use of English: My birthday is ___ 3rd May.", "on", "", "on", sk=PT),
      F("Use of English: Diwali is ___ October or November.", "in", "", "in", sk=PT),
      F("Use of English: There is a parade ___ the end of the festival.", "at", "", "at", sk=PT),
      F("Use of English: a carnival famous all over the world → a ___ carnival", "world-famous", "", "world-famous", sk=CA),
      F("Use of English: a sleigh drawn by horses → a ___ sleigh", "horse-drawn", "", "horse-drawn", sk=CA),
      F("Use of English: My grandmother, ___ chose my name, is 80.", "who", "", "who", sk=NR),
      F("Use of English: Simba, ___ means 'lion', is a popular name.", "which", "", "which", sk=NR),
      F("Use of English: We were ___ after the long day. (tire)", "tired", "", "tired", sk=PA),
      F("Use of English: The directions were ___. (confuse)", "confusing", "", "confusing", sk=PA),
      MC("Use of English: Choose the correct sentence.", "It was a three-day festival.", ["It was a three-days festival.", "It was a three days festival."], reason="three-day")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about when you celebrate an important festival. Use in, on or at correctly.",
            [("in / on / at with a time phrase", "\\b(in|on|at)\\s+(january|february|march|april|may|june|july|august|september|october|november|december|spring|summer|autumn|winter|new year|midnight|the first|the end|the start|\\d)"), ("names a festival or celebration", "tet|festival|new year|diwali|eid|christmas|birthday|celebrat")],
            "We celebrate Tet in January or February.", words=6, sent=(1, 1), o="O1", hint="Month → in, day → on, clock time / festival → at.")
    q28 = W("Q28 (2 marks). Write TWO sentences about a festival: one with an -ing adjective (the festival) and one with an -ed adjective (your feelings).",
            [("an -ing adjective", "\\b(amazing|exciting|interesting|amusing|surprising|boring|frightening|tiring)\\b"), ("an -ed adjective", "\\b(amazed|excited|interested|amused|surprised|bored|frightened|tired)\\b")],
            "The fireworks were amazing. I was very excited at midnight.", words=10, sent=(2, 2), o="O6", hint="The thing → -ing. How you feel → -ed.")
    q29 = W("Q29 (6 marks). Write a description of a festival or celebration in your country for a partner school (80–100 words). Use paragraphs: when / where / why, what happens, detail, your opinion.",
            [("Content: when, where and why", "every year|takes place|celebrate|in|on|because"), ("Content: what happens, with detail", "people|we|families|eat|wear|decorate|fireworks|visit"),
             ("Organisation: paragraphs and sequence words", "\\n[\\s\\S]*\\b(first|next|later|afterwards|then)\\b|\\b(first|next|later|afterwards|then)\\b[\\s\\S]*\\n"), ("Organisation: a personal opinion or conclusion", "i love|my favourite|all in all|i think|the best|everyone"),
             ("Language: in / on / at and a compound adjective", "\\b(in|on|at)\\s+\\w+[\\s\\S]*\\b\\w+-\\w+\\b|\\b\\w+-\\w+\\b[\\s\\S]*\\b(in|on|at)\\s+\\w+"), ("Language: a non-defining clause or -ing adjective", ",\\s*(which|who|whose)\\b|\\b\\w+ing\\b")],
            "Every year in late January or February, families all over Vietnam celebrate Tet, which is the lunar New Year.\nFirst, we clean the house and buy peach blossom. On New Year's Eve, we have a big family meal. At midnight, there are amazing fireworks.\nAfterwards, we visit our grandparents, who give us lucky money in red envelopes. We eat banh chung, a square rice cake.\nAll in all, Tet is my favourite time of the year because the whole family is together.",
            words=70, sent=(5, 12), o="O7", hint="Plan four paragraphs. Check in / on / at, -ed / -ing, and use one clause with which or who.")
    return [q27, q28, q29]


TESTS = {2: (paper((T10t, LA1), (T13t, LA2), TXA, RA, GA, writing_set()), paper((T11t, LB1), (T12t, LB2), TXB, RB, GB, writing_set()))}
