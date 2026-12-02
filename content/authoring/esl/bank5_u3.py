# -*- coding: utf-8 -*-
"""Stage 5 Unit 3 · Poems from Many Places: personification (3.1), synonyms, syllables and haiku (3.2).
Tracks 48, 06 (practice), 49, 53 (Unit Test). The recorded poems are not printed; questions quote only a few words."""
from ekit import MC
from bank6 import F, C, W, paper

PE, SY, LI, RD = "Personification", "Synonyms and syllables", "Listening", "Reading"
HPo = "Plan first: what will you describe? Then check: does a thing do something only people do (smile, whisper, yawn)? Is every word the strongest one?"
EV = "{0}. The words that show it: “{1}”"
HV = "(human|person) verbs"

# ------------------------------------------------------------------ Lesson 3.1: personification (Track 48 · Mr Tree Frog)
T48 = {"title": "Track 48 · A Visit with Mr Tree Frog (poem)", "set": "A poem about a tiny rainforest frog. Listen for the things he does that only people do.", "audio": "cup:ge5/track48", "lines": [],
       "pics": [{"e": "🐸🌳", "t": "Mr Tree Frog"}, {"e": "🌧️🌴", "t": "A rainforest"}, {"e": "🦗🪰🦋", "t": "Food"}]}
L1 = [F("Listen to Track 48. Which country did Tree Frog come from?", "Brazil", "Listen to the start: He flew in from …", "He flew in from Brazil.", sk=LI),
      MC("Listen again. How did Tree Frog travel, in the poem?", "in a tiny toy plane", ["on a big ship", "on a bird's back"], o="O1", skill=LI, reason="He flew in … in his tiny toy plane."),
      MC("Listen again. What colour are his toes?", "bright orange", ["dark green", "light blue"], o="O1", skill=LI, reason="He has bright orange toes."),
      F("Listen again. What colour are his eyes? Type one word.", "red", "Listen to the second half.", "His eyes are really red.", sk=LI),
      MC("Listen again. What does he eat?", "crickets, flies and moths", ["leaves and fruit", "fish and worms"], o="O1", skill=LI, reason="crickets and flies, and moths are for a treat"),
      F("Listen again. When does Tree Frog nap? During the ___.", "day|daytime", "Is a tree frog busy at night or in the day?", "During the day, he naps.", sk=LI),
      MC("Personification: which line from the poem makes the frog sound most like a person?", "He flew in from Brazil in his tiny toy plane.", ["He has bright orange toes.", "His eyes are really red."], o="O1", skill=PE,
         reason="Flying a toy plane is something only people do – that is personification. Toes and red eyes are real frog facts.")]
for q in L1: q["listen"] = T48
P1 = F("Example: The wind blew. → The wind whispered through the trees.\nNow you: The old door ___ (groan) when I opened it.", "groaned", "Groan is a sound people make. The story is in the past.",
       "The old door groaned: a door can't really groan – that is personification.", (("groans", "The story is in the past (opened) → groaned."), ("groan", "Add the past ending: groaned.")), sk=PE)
P2 = F("The kettle ___ (sing) every morning.", "sings", "The kettle = it → add -s.", "The kettle sings: it → sings. Kettles can't really sing – personification.", (("sing", "The kettle = it → sings."),), sk=PE)
P3 = F("The trees ___ (dance) in the storm.", "dance", "The trees = they → no -s.", "The trees dance: they → dance.", (("dances", "The trees = plural → dance, no -s."),), sk=PE)
P4 = F("Look at the lesson poem: “The streetlights blink their sleepy eyes.” Which body part does the poet give the streetlights? Type one word.", "eyes", "Streetlights don't really have these.",
       "eyes – giving a thing a body part is personification.", sk=PE)
P5 = F("In the lesson poem, where does the river rush off to? Type: to ___.", "work", "What do people rush off to in the morning?", "The river rushes off to work – like a person going to work.", sk=PE)
P6 = MC("Which sentence uses personification?", "The moon watched over the sleeping town.", ["The moon was big and bright.", "The moon is far from Earth."], o="O1", skill=PE,
        reason="watched is something people do – the moon is given a human action.")
P7 = F("Type the human verb in: “The hungry fire ate the dry wood.”", "ate", "Which action do people (and animals) do at meals?", "ate – a fire can't really eat: personification.", (("hungry", "hungry is an adjective. Type the verb."),), sk=PE)
P8 = F("Find the mistake. Type the whole sentence correctly: “The sun smile at the children.”", "The sun smiles at the children|The sun smiled at the children", "The sun = it.",
       "The sun smiles (it → -s) or smiled (past).", sk=PE, d="H")
P9 = MC("Which word rhymes with “night”?", "fight", ["nice", "nine"], o="O1", skill=PE, reason="night / fight end with the same sound: -ight.")
P10 = F("Write a word that rhymes with “rain”. (a way to travel)", "plane|train|crane", "fly in a … / ride on a …", "rain / plane / train", sk=PE, d="H")
P11 = F("Make it personification. Rewrite with coughed: “The old car stopped.”", "/\\bcar\\b.*\\bcoughed\\b|\\bcoughed\\b.*\\bcar\\b/i", "The old car coughed and …", "The old car coughed and stopped.", sk=PE, d="H", ans="The old car coughed and stopped")
P12 = F("Write one sentence where the rocket does something people do (sing, yawn, sleep, sneeze, laugh, wake up …).",
        "/\\brocket\\b.*\\b(sang|sings|sing|yawn\\w*|slept|sleeps|sleep|snor\\w*|sneez\\w*|laugh\\w*|cr(y|ies|ied)|sigh\\w*|groan\\w*|whisper\\w*|shout\\w*|smil\\w*|wak\\w*|woke|breath\\w*|danc\\w*|cough\\w*|stretch\\w*|giggl\\w*)/i",
        "The rocket + a human verb.", "The rocket yawned and woke up.", sk=PE, d="H", ans="The rocket yawned and woke up")
P13 = C("Complete the poem. Use the verbs in brackets.", "The sun {0} (smile) at the sleepy sea,\nThe waves {1} (laugh) and run to me,\nThe wind {2} (whisper) in the tall green tree.", ["smiles", "laugh", "whispers"],
        "sun / wind = it → -s; waves = they → no -s.", "smiles / laugh / whispers", (("smile", "The sun = it → smiles."), ("laughs", "The waves = they → laugh.")), sk=PE, d="VH")
P14 = C("Complete with a human verb: yawns, cries, snores.", "At night the old house {0}, the tired clock {1}, and the rain {2} on the window.", ["snores|yawns|sighs", "yawns|snores|ticks", "cries|taps|knocks"],
        "Choose a human action for each thing.", "the house snores / the clock yawns / the rain cries", sk=PE, d="VH")
P15 = W("Write a short poem (3–4 lines) about an object in your home that comes alive at night. Use personification in every line.",
        [("names an object in the home", "\\b(kettle|clock|door|chair|lamp|fridge|bed|tv|television|window|sofa|book|phone|cupboard|fan|car|shoe|curtain|tap|table)s?\\b"),
         ("uses at least two human actions", "(sing|sang|smil|laugh|whisper|yawn|sleep|slept|snor|danc|cr(y|ies|ied)|sigh|groan|talk|walk|wak|woke|cough|sneez|giggl|shout|dream|wav|watch|breath|stretch|hum)\\w*.*(sing|sang|smil|laugh|whisper|yawn|sleep|slept|snor|danc|cr(y|ies|ied)|sigh|groan|talk|walk|wak|woke|cough|sneez|giggl|shout|dream|wav|watch|breath|stretch|hum)\\w*"),
         ("writes in lines (3 or more)", "\\n.*\\n|/.*/")],
        "The fridge hums a lonely song,\nThe clock yawns all night long,\nThe tired door sighs and stretches wide,\nAnd my shoes dance side by side.", words=16, sent=(1, 4), d="VH", hint=HPo)
P16 = W("Track 48 gives Tree Frog human qualities. Write 2–3 sentences about another animal in the same way (it travels, works or feels like a person).",
        [("names an animal", "\\b(cat|dog|sloth|parrot|monkey|lion|tiger|rabbit|bear|fish|snail|ant|bee|bird|owl|horse|elephant|frog|turtle|panda|mouse)s?\\b"),
         ("gives it a human action", "(drives|drove|reads|read|cooks|cooked|works|worked|goes to|went to|flies a|flew a|rides|rode|plays the|played the|talks|talked|writes|wrote|wears|wore|sings|sang|dances|danced)"),
         ("gives it a human feeling or quality", "kind|friendly|shy|proud|brave|happy|sad|grumpy|polite|lazy|clever|funny|worried")],
        "Mr Snail drives a tiny red bus to school every morning. He is very polite and always says thank you. But he is shy, so he hides in his shell when people look at him.", words=20, sent=(2, 3), d="VH", hint=HPo)
P17 = F("The bakery ___ (breathe) out warm, sweet bread.", "breathes|breathed", "The bakery = it → -s (or the past).", "The bakery breathes out bread – a building can't really breathe.", (("breathe", "The bakery = it → breathes."),), sk=PE)
P18 = MC("Which line from the lesson poem is personification?", "At dawn the city stretches and yawns,", ["And I'm still lying in my bed!", "And windows open to the skies."], o="O1", skill=PE,
         reason="A city can't really stretch and yawn – those are human actions.")
P19 = F("Find the mistake. Type the whole sentence correctly: “The waves laughs on the sand.”", "The waves laugh on the sand|The waves laughed on the sand", "The waves = they.", "The waves laugh: they → no -s.", sk=PE, d="H")

# ------------------------------------------------------------------ Lesson 3.2: synonyms, syllables and haiku (Track 06 · two funny poems)
T06 = {"title": "Track 06 · Two funny poems", "set": "Poem A is about a very strong boy. Poem B is about a teacher who can do almost everything.", "audio": "cup:ge5/track06", "lines": [],
       "pics": [{"e": "💪🐘", "t": "Poem A"}, {"e": "👨‍🏫🎸🎨", "t": "Poem B"}]}
L2 = [MC("Listen to Track 06, Poem A. What does the boy like to carry?", "elephants", ["cars", "rocks"], o="O2", skill=LI, reason="I like to carry elephants."),
      F("Listen again. He picks up “half a dozen”. How many is that? Type a number.", "6|six", "A dozen = 12.", "half a dozen = 6", sk=LI),
      F("Listen again. His muscles are enormous. Type a synonym of enormous: huge / tiny / soft.", "huge", "enormous = very, very big", "enormous = huge (a synonym: the same meaning).", (("tiny", "tiny is the opposite (an antonym)."),), sk=SY),
      MC("Listen again. Who is stronger than the boy?", "his grandma", ["his teacher", "an elephant"], o="O2", skill=LI, reason="My grandma carries me."),
      MC("Listen to Poem B. What is the only thing the class wishes the teacher would learn?", "how to comb his hair", ["how to swim", "how to play chess"], o="O2", skill=LI, reason="The only thing we wish he'd learn is how to comb his hair."),
      F("Listen again. The teacher speaks “a dozen” languages. How many is that? Type a number.", "12|twelve", "a dozen = ?", "a dozen = 12", sk=LI),
      F("Syllables: how many syllables are in “elephants”? (Clap it: el-e-phants.) Type a number.", "3|three", "Clap each beat.", "el – e – phants = 3 syllables.", sk=SY)]
for q in L2: q["listen"] = T06
S1 = F("Example: a big wave → an enormous wave.\nNow you: “Be quiet,” she ___ softly. (a stronger word for said)", "whispered", "softly = very quietly.", "whispered = said very quietly.",
       (("shouted", "shouted is loud. softly → whispered."), ("said", "Find a stronger word for said.")), sk=SY, o="O2")
S2 = F("“Help!” he ___ loudly. (a stronger word for said)", "shouted|yelled|screamed|cried", "loudly = ?", "shouted / yelled / screamed: said loudly.", (("whispered", "whispered is quiet. loudly → shouted."),), sk=SY, o="O2")
S3 = F("A stronger word for very cold: It was a ___ winter morning. (f…)", "freezing", "It starts with f.", "freezing = very, very cold.", (("cold", "Find a stronger word."), ("cool", "cool is not as cold.")), sk=SY, o="O2")
S4 = F("A synonym for walked slowly: She ___ along the beach. Choose: strolled / raced / jumped", "strolled", "walked slowly and happily", "strolled = walked slowly.", (("raced", "raced is fast."),), sk=SY, o="O2")
S5 = F("How many syllables are in “butterfly”? Type a number.", "3|three", "but – ter – fly", "but-ter-fly = 3", sk=SY, o="O2")
S6 = F("How many syllables are in “caterpillar”? Type a number.", "4|four", "cat – er – pil – lar", "cat-er-pil-lar = 4", sk=SY, o="O2")
S7 = F("A haiku has three lines. How many syllables are in the middle line? Type a number.", "7|seven", "5 – ? – 5", "A haiku: 5 – 7 – 5 syllables.", sk=SY, o="O2")
S8 = F("How many syllables does a whole haiku have? Type a number.", "17|seventeen", "5 + 7 + 5", "5 + 7 + 5 = 17", sk=SY, o="O2")
S9 = F("Count the syllables in the haiku line: “Hot sand burns my feet”. Type a number.", "5|five", "Clap: hot – sand – burns – my – feet.", "5 syllables – a first or last line.", sk=SY, o="O2", d="H")
S10 = MC("Which word is the strongest synonym for “happy”?", "delighted", ["fine", "okay"], o="O2", skill=SY, reason="delighted = very happy.")
S11 = F("Make it stronger: a big wave → an ___ wave. (Hint: an → the word starts with a vowel.)", "enormous|immense", "e…", "an enormous wave", (("huge", "huge is right, but after an the word must start with a vowel: enormous."),), sk=SY, o="O2", d="H")
S12 = C("Complete the haiku pattern.", "Line 1: {0} syllables · Line 2: {1} syllables · Line 3: {2} syllables", ["5|five", "7|seven", "5|five"], "Short – long – short.", "5 – 7 – 5", sk=SY, o="O2", d="H")
S13 = F("This haiku line has 8 syllables: “The very big enormous moon”. Cut words so the line has 5 syllables and keeps the strongest word. Type the new line.",
        "/^\\s*the\\s+(enormous|gigantic)\\s+moon\\s*[.,!–-]?\\s*$/i", "very big means the same as enormous – which words can go?",
        "The enormous moon: the (1) + e-nor-mous (3) + moon (1) = 5. Strong words make short lines.", sk=SY, o="O2", d="VH", ans="The enormous moon")
S14 = W("Write a haiku (5–7–5) about space, the sea or the weather. Use one strong word (not big, nice or good).",
        [("writes three lines", "\\n[^\\n]+\\n|/[^/]+/"), ("uses a strong word, not big / nice / good", "^(?![\\s\\S]*\\b(big|nice|good)\\b)[\\s\\S]+$")],
        "Silver stars twinkle,\nthe sleepy moon yawns and smiles –\nthe night is freezing.", words=8, sent=(1, 3), o="O2", d="VH", hint=HPo)
CHK = [F("Check 1 · Personification: “The wind ___ (whisper) through the trees.”", "whispers|whispered", "it → -s, or the past", "whispers / whispered", sk=PE, o="O1"),
       MC("Check 2 · Which sentence uses personification?", "The kettle sang on the cooker.", ["The kettle was very hot.", "The kettle is in the kitchen."], o="O1", skill=PE, reason="sang = a human action"),
       F("Check 3 · Synonym: a stronger word for said quietly.", "whispered", "very quietly", "whispered", sk=SY, o="O2"),
       F("Check 4 · Synonym: a stronger word for very big (e…)", "enormous", "e…", "enormous", sk=SY, o="O2"),
       F("Check 5 · Syllables in “banana”?", "3|three", "ba-na-na", "3", sk=SY, o="O2"),
       F("Check 6 · Syllables in the last line of a haiku?", "5|five", "5 – 7 – ?", "5", sk=SY, o="O2")]
REFL = W("Reflect. Look at a line you have just corrected. Then finish: “Next time, I will check …” (what will you check, and how?)",
         [("says what to check next time", "next time|i will check|i'll check"), ("names a real point (syllables, a stronger word, -s after it, a human verb …)", "syllable|clap|strong|synonym|-s|\\bs\\b|human|verb|it|they|rhyme")],
         "Next time, I will clap each line of my haiku to check the syllables: 5, 7, 5.", words=8, sent=(1, 2), sk="Reflection", o="O2", d="M", reflect=True)

BANK = {
    "3.1": {"r": L1, "p": [P1, P2, P3, P4, P5, P6, P7, P16], "a": [P8, P9, P10, P11, P12, P13, P14], "m": [P17, P18, P19, P15]},
    "3.2": {"r": L2, "p": [S1, S2, S3, S4, S5, S6, S7, S8], "a": [S9, S10, S11, S12, S13, S14], "m": CHK + [REFL]},
}

# ------------------------------------------------------------------ Unit Test (Unit 3)
T49 = {"title": "Track 49 · If I Were a Sloth (poem)", "set": "A poem in which the poet imagines being a sloth in the rainforest.", "audio": "cup:ge5/track49", "lines": [],
       "pics": [{"e": "🦥🌳", "t": "A sloth"}, {"e": "🌴🌧️", "t": "The rainforest"}, {"e": "🐆", "t": "A big cat"}]}
T53 = {"title": "Track 53 · Mum Won't Let Me Keep a Rabbit (poem)", "set": "A child lists all the animals Mum won't let them keep.", "audio": "cup:ge5/track53", "lines": [],
       "pics": [{"e": "🐇🦇🦔", "t": "Some animals"}, {"e": "🐍🦘🐊", "t": "More animals"}, {"e": "🏡", "t": "Home and garden"}]}
LA1 = [MC("Where does the sloth hang?", "from a tree", ["from a bridge", "from a rope"], reason="a sloth hanging from a tree"),
       F("Which animal is the sloth's fierce enemy? Type one word.", "jaguar|the jaguar|a jaguar", "", "hiding from jaguar, my fierce enemy", sk=LI),
       MC("When does the sloth play?", "only at night", ["only in the morning", "all day long"], reason="I am nocturnal. I only play at night."),
       C("Complete the summary. (2 marks)", "The sloth moves very {0}. Its coat is grey-{1}.", ["slowly|slow", "green"], "", "slowly / green", sk=LI)]
LB1 = [MC("How does the sloth see the world?", "upside down", ["from a plane", "through a window"], reason="I would see the world hanging upside down."),
       F("Which word does the poet use for an animal that is active at night? Type one word.", "nocturnal", "", "I am nocturnal.", sk=LI),
       MC("What can the sloth do like a bird?", "whistle", ["fly", "build a nest"], reason="I can whistle like a bird."),
       C("Complete the summary. (2 marks)", "Hanging from a tree, the sloth looks like a {0} high above the ground. People stare at its long, long {1}.", ["coconut", "arms"], "", "coconut / arms", sk=LI)]
LA2 = [MC("What is the poem about?", "a child whose mum says no to every pet", ["a child who works in a zoo", "a mum who loves wild animals"], reason="Mum won't let me keep … (a long list of animals)"),
       F("Which animal is in the title? Type one word.", "rabbit|a rabbit", "", "Mum won't let me keep a rabbit.", sk=LI),
       MC("Where does the child keep a pet ant in the end?", "in the garden", ["in the attic", "under the bed"], reason="So out in the garden I keep a pet ant."),
       C("Rhyme (2 marks): complete with words from the poem.", "In the poem, “snails” rhymes with “{0}”, and “bee” rhymes with “{1}”.", ["nails", "flea"], "", "snails / nails, bumblebee / flea", sk=LI)]
LB2 = [MC("Which of these animals is in the poem?", "a kangaroo", ["a giraffe", "a panda"], reason="I can't keep kangaroos or wallabies."),
       F("The mamba's meal is in the poem too. What is it? Type one word.", "mouse|a mouse", "", "a mamba or its meal, a mouse", sk=LI),
       MC("How does the child feel about Mum's rules?", "unlucky – it isn't fair", ["proud of Mum", "scared of the animals"], reason="it's just my luck … it isn't very clear why I can't …"),
       C("Rhyme (2 marks): complete with words from the poem.", "“Frogs” rhymes with water “{0}”, and “deer” rhymes with “{1}”.", ["hogs", "clear"], "", "frogs / hogs, deer / clear", sk=LI)]

TXA = """The Night Rocket
At midnight on Moon Base Three,
the rocket wakes and stretches tall.
It hums a tune to the sleepy stars
and waves its silver wings to all.
The engines cough, the engines roar,
the launch pad shivers with delight,
and Kai and Mira, holding hands,
climb in to chase the treasure tonight.
The moon looks down with a lazy smile,
the comets race to say hello,
and Astro whispers, 'Hold on tight –
there's one more planet still to go!'"""
TXB = """Mira's Haiku Diary
Mira writes a haiku every evening on the rocket. A haiku has three lines: five syllables, then seven, then five.
Monday – Planet Frost
Silent ice mountains,
the cold wind bites at my nose –
I miss the warm sun.
Wednesday – Planet Bloom
Flowers tall as trees
giggle when the bees tickle –
the whole planet laughs.
Friday – Station Nova
Astro mends the lights,
his metal fingers dancing.
Bolt sings us to sleep.
'Haiku are short,' Mira says, 'so every word must be the right one. I never use "big" or "nice". I always look for a stronger word.'"""
RA = [MC("When does the rocket wake up?", "at midnight", ["at sunrise", "at lunchtime"], reason="At midnight on Moon Base Three"),
      F("Where is the rocket? Type: on Moon Base ___.", "Three|3", "", "on Moon Base Three", sk=RD),
      F("What does the rocket hum to the stars? Type: a ___.", "tune", "", "It hums a tune to the sleepy stars", sk=RD),
      MC("Who climbs into the rocket?", "Kai and Mira", ["Astro and Bolt", "the comets"], reason="Kai and Mira, holding hands, climb in"),
      F("Which word in the poem rhymes with “tall”? Type one word.", "all", "", "tall / all", sk=RD),
      MC("Which line is NOT personification?", "and Kai and Mira, holding hands,", ["The moon looks down with a lazy smile,", "The engines cough, the engines roar,"],
         reason="Kai and Mira are people, so holding hands is not personification. The moon smiling and engines coughing are."),
      C("Evidence (2 marks): how does the launch pad feel? Type one feeling, then copy the words that show it.", EV,
        ["/^\\s*(happy|excited|delighted|thrilled|glad|joyful)\\s*$/i || excited", "/shivers with delight/i || the launch pad shivers with delight"], "", "excited – “the launch pad shivers with delight”.", sk=RD),
      C("Evidence (2 marks): is the journey finished? Type yes or no, then copy the words that show it.", EV, ["no", "/(one more planet still to go|still to go)/i || there's one more planet still to go"], "",
        "no – “there's one more planet still to go”.", sk=RD)]
RB = [MC("When does Mira write a haiku?", "every evening", ["every morning", "once a week"], reason="Mira writes a haiku every evening on the rocket."),
      F("How many lines does a haiku have? Type a number.", "3|three", "", "A haiku has three lines.", sk=RD),
      F("Which planet did Mira visit on Monday? Type: Planet ___.", "Frost", "", "Monday – Planet Frost", sk=RD),
      MC("On Planet Bloom, what makes the flowers giggle?", "the bees tickle them", ["the wind sings to them", "the rain falls on them"], reason="giggle when the bees tickle"),
      F("Who mends the lights? Type the name.", "Astro", "", "Astro mends the lights", sk=RD),
      MC("Which two words does Mira never use?", "big and nice", ["cold and warm", "sun and moon"], reason="I never use 'big' or 'nice'."),
      C("Evidence (2 marks): in which haiku does the wind act like a person? Type the day, then copy the words that show it.", EV,
        ["Monday", "/(the cold wind bites at my nose|wind bites)/i || the cold wind bites at my nose"], "", "Monday – “the cold wind bites at my nose”.", sk=RD),
      C("Evidence (2 marks): how did Mira feel on Planet Frost? Type one feeling, then copy the words that show it.", EV,
        ["/^\\s*(cold|homesick|lonely|sad|freezing|unhappy)\\s*$/i || cold", "/(i miss the warm sun|the cold wind bites at my nose)/i || I miss the warm sun."], "", "cold / homesick – “I miss the warm sun.”", sk=RD)]

GA = [F("Use of English: The wind ___ (whisper) through the trees.", "whispers|whispered", "", "whispers / whispered", sk=PE),
      F("Use of English: The trees ___ (dance) in the storm.", "dance|danced", "", "trees = they → dance", sk=PE),
      MC("Use of English: Which sentence uses personification?", "The kettle sang on the cooker.", ["The kettle was very hot.", "The kettle is made of metal."], reason="sang = a human action"),
      F("Use of English: Type the human verb: “The old door groaned when I opened it.”", "groaned", "", "groaned", sk=PE),
      F("Use of English: Type the whole sentence correctly: “The sun smile at the flowers.”", "The sun smiles at the flowers|The sun smiled at the flowers", "", "it → smiles", sk=PE),
      F("Use of English: A stronger word for very big: The whale was ___ (e…).", "enormous", "", "enormous", sk=SY, o="O2"),
      F("Use of English: “Stop!” he ___ loudly. (a stronger word for said)", "shouted|yelled|screamed|cried", "", "shouted", sk=SY, o="O2"),
      F("Use of English: How many syllables are in “adventure”? Type a number.", "3|three", "", "ad-ven-ture = 3", sk=SY, o="O2"),
      F("Use of English: How many syllables are in the middle line of a haiku?", "7|seven", "", "5 – 7 – 5", sk=SY, o="O2"),
      F("Use of English: a stronger word for very cold (f…).", "freezing", "", "freezing", sk=SY, o="O2")]
GB = [F("Use of English: The rain ___ (knock) on the window.", "knocks|knocked", "", "knocks / knocked", sk=PE),
      F("Use of English: The stars ___ (wink) at us.", "wink|winked", "", "stars = they → wink", sk=PE),
      MC("Use of English: Which sentence uses personification?", "The angry sea swallowed the boat.", ["The sea was deep and blue.", "The boat sailed on the sea."], reason="swallowed + angry = human actions and feelings"),
      F("Use of English: Type the human verb: “The tired clock yawned at midnight.”", "yawned", "", "yawned", sk=PE),
      F("Use of English: Type the whole sentence correctly: “The moon watch over the town.”", "The moon watches over the town|The moon watched over the town", "", "it → watches", sk=PE),
      F("Use of English: A stronger word for very small: a ___ insect (t…).", "tiny", "", "tiny", sk=SY, o="O2"),
      F("Use of English: “Shh, the baby's asleep,” she ___ (said very quietly).", "whispered", "", "whispered", sk=SY, o="O2"),
      F("Use of English: How many syllables are in “dinosaur”? Type a number.", "3|three", "", "di-no-saur = 3", sk=SY, o="O2"),
      F("Use of English: How many syllables are in a whole haiku?", "17|seventeen", "", "5 + 7 + 5 = 17", sk=SY, o="O2"),
      F("Use of English: a stronger word for very happy (d…).", "delighted", "", "delighted", sk=SY, o="O2")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence with personification about the weather (the sun, the wind, the rain, the snow …).",
            [("names a kind of weather", "\\b(sun|wind|rain|snow|storm|cloud|thunder|fog|ice|frost|lightning)s?\\b"),
             ("gives it a human action", "(smil|laugh|whisper|shout|cr(y|ies|ied)|sing|sang|danc|sleep|slept|yawn|knock|wink|sigh|groan|giggl|tickl|hug|kiss|bit|chas|play|wav|walk|run|ran|dream|scream|howl|wak|woke)\\w*")],
            "The angry wind shouted at the trees all night.", words=6, sent=(1, 1), hint=HPo)
    q28 = W("Q28 (2 marks). Write a haiku (5–7–5) about a planet or the sea.",
            [("three lines", "\\n[^\\n]+\\n|/[^/]+/"), ("a strong word or personification (not big / nice / good)", "^(?![\\s\\S]*\\b(big|nice|good)\\b)[\\s\\S]+$")],
            "Waves race to the shore,\nthe sea whispers its secrets –\nshells shine in the sand.", words=8, sent=(1, 3), o="O2", hint=HPo)
    q29 = W("Q29 (6 marks). Write a poem (8–12 lines) about a place that wakes up in the morning: a city, a beach, a school or a space station. Give it a title. Use personification at least three times and strong words.",
            [("Content: describes one place waking up", "wake|woke|morning|dawn|sunrise|open|stretch|yawn"), ("Content: describes sights and sounds", "hear|see|sound|song|hum|roar|shine|light|bright|noise|sing|bell"),
             ("Organisation: a title and the poem written in lines", "\\n[^\\n]+\\n[^\\n]+\\n"), ("Organisation: the lines follow the morning in order (at dawn, then, soon, at last)", "\\b(at dawn|first|then|soon|now|at last|later|by)\\b"),
             ("Language: at least three human actions for things (personification)", "(smil|laugh|whisper|yawn|stretch|sing|sang|danc|cough|sneez|wak|woke|breath|hum|wink|giggl|sigh|groan|shout|stretch)\\w*[\\s\\S]*(smil|laugh|whisper|yawn|stretch|sing|sang|danc|cough|sneez|wak|woke|breath|hum|wink|giggl|sigh|groan|shout)\\w*[\\s\\S]*(smil|laugh|whisper|yawn|stretch|sing|sang|danc|cough|sneez|wak|woke|breath|hum|wink|giggl|sigh|groan|shout)\\w*"),
             ("Language: strong words instead of big / nice / good", "^(?![\\s\\S]*\\b(nice|good)\\b)[\\s\\S]+$")],
            "Morning at the Beach\nAt dawn the sleepy beach wakes up,\nThe sun stretches its golden arms,\nThe waves giggle on the sand,\nThe palm trees wave to the fishing boats.\nSoon the seagulls shout their news,\nThe café yawns and opens its doors,\nThe shells shine like tiny mirrors,\nAnd at last the children run to play.",
            words=40, sent=(1, 12), hint="Plan: which place? What wakes up first? Give each thing a human action. Then swap every weak word (big, nice, good) for a stronger one.")
    return [q27, q28, q29]


TESTS = {3: (paper((T49, LA1), (T53, LA2), TXA, RA, GA, writing_set()), paper((T49, LB1), (T53, LB2), TXB, RB, GB, writing_set()))}
