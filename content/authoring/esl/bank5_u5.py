# -*- coding: utf-8 -*-
"""Stage 5 Unit 5 · Myths and Legends: the past perfect (5.1), story structure and sequence words (5.2).
Tracks 35, 33 (practice), 11, 34 (Unit Test)."""
from ekit import MC
from bank6 import F, C, W, paper

PF, SS, LI, RD = "Past perfect", "Story structure", "Listening", "Reading"
HS = "Plan first: beginning, problem, climax, ending. Then check: had + past participle for what happened earlier; at first, then, meanwhile, at last, in the end to move the story on."
EV = "{0}. The words that show it: “{1}”"

# ------------------------------------------------------------------ Lesson 5.1: past perfect (Track 35 · The Lambton Worm)
T35 = {"title": "Track 35 · The Lambton Worm (a legend)", "set": "An old legend from the north of England, told as a funny poem.", "audio": "cup:ge5/track35", "lines": [],
       "pics": [{"e": "🎣🏞️", "t": "A river"}, {"e": "🪱🕳️", "t": "A well"}, {"e": "⚔️🛡️", "t": "Knights"}, {"e": "⛰️🐄", "t": "A hill and a farm"}]}
L1 = [MC("Listen to Track 35. What was John Lambton doing at the start?", "fishing in the river", ["walking on a hill", "milking cows"], o="O1", skill=LI, reason="One morning John Lambton was fishing."),
      MC("Listen again. What did he do with the strange fish?", "He threw it down a well.", ["He took it home.", "He gave it to a knight."], o="O1", skill=LI, reason="he couldn't be bothered to carry it home, so he threw it down a well"),
      MC("Listen again. What did Lambton do next?", "He joined a group of knights and went to fight in wars.", ["He became a farmer.", "He went to look for the worm."], o="O1", skill=LI,
         reason="he thought he would like to be a soldier … he joined a group of knights"),
      F("Use the past perfect: When Lambton came home, the worm ___ (grow) to an awful size.", "had grown", "Which happened first: the growing or the coming home? had + past participle of grow.",
        "the worm had grown: it grew BEFORE he came home → had + grown.", (("grew", "The growing happened before he came home: had grown."), ("had grew", "After had use the past participle: grown."), ("has grown", "The story is in the past: had, not has.")), sk=PF),
      MC("Listen again. What did the worm do when it felt thirsty?", "It milked a dozen cows.", ["It drank the river dry.", "It went back to the well."], o="O1", skill=LI, reason="If it felt thirsty on the way, it milked a dozen cows."),
      F("Listen again. How many times did the worm wrap itself round the hill? Type a number.", "10|ten", "Listen for a number with times.", "wrapped itself ten times round the hill", sk=LI),
      MC("Listen again. How did Sir John stop the worm?", "He cut it in half.", ["He threw it into the sea.", "He sang it to sleep."], o="O1", skill=LI, reason="caught the beast and cut it into halves")]
for q in L1: q["listen"] = T35
P1 = F("Example: I got to the cinema. The film started before that. → When I got to the cinema, the film had started.\nNow you: When Kai woke up, Astro ___ (leave).", "had left",
       "Astro left first, then Kai woke up. had + past participle of leave.", "Astro had left: the earlier action → had + left.", (("left", "Astro left BEFORE Kai woke up → had left."), ("had leave", "After had use the past participle: left.")), sk=PF)
P2 = F("She couldn't open the door because she ___ (lose) the key.", "had lost", "She lost the key first.", "had lost: the earlier action.", (("lost", "The losing happened first → had lost."), ("has lost", "Past story → had.")), sk=PF)
P3 = F("By the time we arrived, the rocket ___ (take off).", "had taken off", "take → took → taken", "had taken off: had + taken.", (("had took off", "took is the past simple. After had use taken."), ("took off", "It happened before we arrived → had taken off.")), sk=PF)
P4 = F("The captain ___ (never / learn) the words to stop the mill.", "had never learned|had never learnt", "had + never + past participle", "had never learned: never goes after had.", (("never had learned", "never goes after had: had never learned."),), sk=PF)
P5 = C("Complete the sentence.", "Mira {0} (never / see) a comet before she {1} (go) to Planet Pip.", ["had never seen", "went"], "First action: had + past participle. Second action: past simple.",
       "had never seen (earlier) … went (later).", (("had went|had gone", "The second action is the later one: past simple went."), ("never saw", "The earlier action needs had: had never seen.")), sk=PF)
P6 = F("Find the mistake. Type the whole sentence correctly: “When I got to the station, the train has left.”", "When I got to the station, the train had left|When I got to the station the train had left",
       "The story is in the past.", "the train had left: past story → had.", sk=PF, d="H")
P7 = F("Find the mistake. Type the whole sentence correctly: “Lambton had threw the fish down a well.”", "Lambton had thrown the fish down a well", "throw → threw → ?", "had thrown: after had use the past participle.", sk=PF, d="H")
P8 = MC("Which happened FIRST? “When the knights arrived, the worm had eaten all the sheep.”", "The worm ate the sheep.", ["The knights arrived.", "Both at the same time."], o="O1", skill=PF,
        reason="had eaten = the earlier action.")
P9 = F("Join with had: “The worm grew enormous. Then Lambton came home.” → When Lambton came home, …", "/^\\s*(when lambton came home,?\\s*)?the worm had grown (enormous|huge)\\s*\\.?\\s*$/i",
       "… the worm had grown enormous.", "When Lambton came home, the worm had grown enormous.", sk=PF, d="H", ans="the worm had grown enormous")
P10 = F("Make a question: you / finish / your homework / before dinner? → Had …", "Had you finished your homework before dinner|Had you finished your homework before dinner?", "Had + you + past participle …?",
        "Had you finished your homework before dinner?", sk=PF, d="H")
P11 = C("Complete the myth.", "Long ago the sea {0} (be) sweet. A greedy captain {1} (steal) a magic mill. He {2} (already / load) his ship with fish, and he {3} (want) salt.",
        ["was", "stole", "had already loaded", "wanted"], "Main story: past simple. The earlier action: had + past participle.", "was / stole / had already loaded / wanted", (("had stole", "After had use stolen – but here the stealing is the main story: stole."),), sk=PF, d="VH")
P12 = F("Write one sentence about this morning with the past perfect: what had happened before you got to school?", "/\\b(had|'d)\\s+(already\\s+|just\\s+|never\\s+)?\\w+(ed|en|wn|un|ught|ade|ot|one|een|eft|ost|ept|ung|it)\\b/i",
        "When I got to school, … had …", "When I got to school, the bell had already rung.", sk=PF, d="H", ans="When I got to school, the bell had already rung")
P13 = W("Retell the Lambton Worm in 3 sentences. Use the past perfect at least once (what had happened before).",
        [("names Lambton or the worm", "lambton|worm|john"), ("uses had + past participle", "\\b(had|'d)\\s+(already\\s+|never\\s+)?\\w+(ed|en|wn|un|ught|ade|ot|one|een|eft|ost|ept|ung|ew)\\b"), ("tells the events in order", "when|then|after|later|in the end|finally|before")],
        "John Lambton threw a strange fish down a well and went away to fight in wars. When he came home, the fish had grown into a terrible worm. In the end, Sir John cut the worm in half.", words=30, sent=(3, 4), d="VH", hint=HS)
P14 = F("When we got to the café, Astro ___ (already / order) the pizza.", "had already ordered", "had + already + past participle", "had already ordered: already goes after had.", (("already had ordered", "already goes after had."),), sk=PF)
P15 = F("The villagers didn't come because the boy ___ (lie) to them twice.", "had lied", "He lied first; then they didn't come.", "had lied: the earlier action.", (("lied", "The lying happened first → had lied."),), sk=PF)
P16 = F("Find the mistake. Type the whole sentence correctly: “I was tired because I hadn't sleep well.”", "I was tired because I hadn't slept well|I was tired because I had not slept well", "sleep → slept → slept",
        "hadn't slept: after had use the past participle.", sk=PF, d="H")
P17 = W("Track 35 ends happily. Write 2–3 sentences: how did the villagers feel after the worm had gone? Use had once.",
        [("says how the villagers felt", "happy|relieved|safe|glad|grateful|thankful|calm"), ("uses had + past participle", "\\b(had|'d)\\s+(already\\s+|never\\s+)?\\w+(ed|en|wn|un|ught|ade|ot|one|een|eft|ost|ept|ung|ew)\\b")],
        "The villagers felt safe at last. The worm had eaten their sheep and cows for years, so they had lived in fear. Now they could sleep again.", words=18, sent=(2, 3), d="VH", hint=HS)
P18 = F("Find the mistake. Type the whole sentence correctly: “Before the knights came, the worm had ate all the sheep.”", "Before the knights came, the worm had eaten all the sheep|Before the knights came the worm had eaten all the sheep",
        "eat → ate → ?", "had eaten: after had use the past participle.", sk=PF, d="H")
P19 = C("Complete with had or the past simple.", "When Sir John {0} (arrive), the worm {1} (already / eat) twelve cows.", ["arrived", "had already eaten"], "Later action: past simple. Earlier action: had + already + past participle.",
        "arrived (later) … had already eaten (earlier)", sk=PF, d="H")

# ------------------------------------------------------------------ Lesson 5.2: story structure (Track 33 · two fables)
T33 = {"title": "Track 33 · Two fables", "set": "Story 1: a shepherd boy plays a trick. Story 2: a fisherman is saved at sea.", "audio": "cup:ge5/track33", "lines": [],
       "pics": [{"e": "👦🐑🐺", "t": "Story 1"}, {"e": "🎣🌊🐢", "t": "Story 2"}]}
L2 = [MC("Listen to Track 33, Story 1. Why did the shepherd boy shout “Wolf!” the first time?", "He was lonely and wanted people to talk to.", ["He really saw a wolf.", "He wanted to scare the sheep."], o="O2", skill=LI,
         reason="It was lonely for him all day, so he thought of a plan so he could get some friends to talk to."),
      MC("Listen again. Why didn't the villagers come when the wolf really came?", "They had been tricked twice before.", ["They were asleep.", "They were afraid of the wolf."], o="O2", skill=LI,
         reason="they had been fooled twice before"),
      F("Listen again. The moral: a liar will not be ___, even when he speaks the truth.", "believed", "the opposite of not trusted", "A liar will not be believed, even when he speaks the truth.", sk=LI),
      MC("Listen to Story 2. What is the problem at the start?", "A big wave hits the fisherman's boat and he falls into the sea.", ["The fisherman loses his net.", "A storm destroys the village."], o="O2", skill=SS,
         reason="a large wave smashed into his boat. He hit his head and fell into the water."),
      MC("Listen again. Who helped the fisherman get back to the shore?", "two turtles", ["two dolphins", "his friends"], o="O2", skill=LI, reason="two turtles were helping him"),
      F("Listen again. Where had the leatherback turtles come from? Type: the ___ Ocean.", "Indian", "Listen near the end of Story 2.", "They have come all the way from the Indian Ocean.", sk=LI),
      F("Listen again. Story 2's moral: One good turn deserves ___.", "another", "If someone helps you, you help them back.", "One good turn deserves another.", sk=LI)]
for q in L2: q["listen"] = T33
S1 = F("Example: At first, nobody spoke.\nNow you: ___, she reached the top of the mountain. (finally, after a long time) Type two words.", "At last", "two words: at …", "At last = finally, after a long time.",
       (("At first", "At first is for the beginning. Finally, after a long time → At last."), ("In the end", "In the end is close, but here: after a long time → At last.")), sk=SS, o="O2")
S2 = F("For three days Amara climbed. ___, the villagers waited and hoped. (at the same time) Type one word.", "Meanwhile", "at the same time, somewhere else", "Meanwhile = at the same time.", (("Then", "Then is the next thing. At the same time → Meanwhile."),), sk=SS, o="O2")
S3 = F("___, nobody believed her, but later everyone did. (at the beginning) Type two words.", "At first", "at the beginning = at …", "At first = at the beginning.", sk=SS, o="O2")
S4 = F("___, Amara returned home as a hero. (to finish the story) Type three words.", "In the end", "the last part of the story", "In the end = finally, at the end of the story.", sk=SS, o="O2")
S5 = MC("Which part of a story is the most exciting moment, just before the ending?", "the climax", ["the setting", "the beginning"], o="O2", skill=SS, reason="the climax = the most exciting moment.")
S6 = MC("“In a village by the mountains …” Which part of the story is this?", "the setting", ["the climax", "the ending"], o="O2", skill=SS, reason="the setting = where and when the story happens.")
S7 = MC("“The river had stopped flowing and the people were thirsty.” Which part of the story is this?", "the problem", ["the ending", "the journey"], o="O2", skill=SS, reason="the problem = what goes wrong.")
S8 = F("Put the words in order: then / at first / in the end. Type them with commas.", "at first, then, in the end|At first, then, in the end", "Start → middle → finish.", "at first → then → in the end", sk=SS, o="O2", d="H")
S9 = F("Find the mistake. Type the whole sentence correctly: “At the last, the dragon moved aside.”", "At last, the dragon moved aside|At last the dragon moved aside", "One word is extra.", "At last (no the).", sk=SS, o="O2", d="H")
S10 = C("Complete the legend with sequence words: At first, Meanwhile, At last, In the end.", "{0}, the hero was afraid. For days he walked through the forest. {1}, his sister was waiting at home. {2}, he found the golden apple. {3}, the kingdom was saved.",
        ["At first", "Meanwhile", "At last", "In the end"], "beginning / same time / finally / last part", "At first / Meanwhile / At last / In the end", sk=SS, o="O2", d="VH")
S11 = F("Write one sentence that begins a legend. Use Long ago or Once upon a time.", "/^\\s*(long ago|once upon a time|once there was|a long time ago)\\b/i", "Start with Long ago, …", "Long ago, a brave girl lived in a village by the sea.", sk=SS, o="O2", d="H",
        ans="Long ago, a brave girl lived in a village by the sea")
S12 = W("Plan a legend in 4 short sentences: setting, problem, climax, ending. Start each sentence with a sequence word.",
        [("a setting (where / when)", "long ago|once|in a|on a|village|planet|forest|mountain"), ("a problem", "problem|stolen|lost|broken|dry|danger|monster|dragon|storm|stopped|missing"),
         ("uses at least two sequence words", "(at first|then|meanwhile|soon|at last|in the end|finally)[\\s\\S]*(at first|then|meanwhile|soon|at last|in the end|finally)")],
        "Long ago, on Planet Frost, a storm broke the only bridge. At first, nobody knew what to do. At last, a girl sang a magic song and a bridge of ice grew. In the end, the village was saved.", words=30, sent=(4, 5), o="O2", d="VH", hint=HS)
S13 = W("Story 1 in Track 33 teaches a moral. Write 2–3 sentences: what is the moral, and when could it be useful in real life?",
        [("gives the moral (liars are not believed / tell the truth)", "liar|lie|truth|believ|trust|honest"), ("gives a real-life example", "school|friend|teacher|mum|dad|brother|sister|if you|when you|for example")],
        "The moral is that people don't believe liars, even when they tell the truth. For example, if you often say you are ill to miss school, your mum won't believe you when you really are ill.", words=20, sent=(2, 3), o="O2", d="VH", hint=HS)
CHK = [F("Check 1 · Past perfect: “When we arrived, the show ___ (start).”", "had started", "had + past participle", "had started", sk=PF, o="O1"),
       F("Check 2 · Past perfect: “He was hungry because he ___ (not eat) breakfast.”", "hadn't eaten|had not eaten", "had not + past participle", "hadn't eaten", sk=PF, o="O1"),
       F("Check 3 · Past perfect: “She ___ (never / fly) before that trip.”", "had never flown", "fly → flew → flown", "had never flown", sk=PF, o="O1"),
       F("Check 4 · Sequence: ___, I was scared, but soon I felt brave. (two words)", "At first", "the beginning", "At first", sk=SS, o="O2"),
       F("Check 5 · Sequence: one word for at the same time.", "Meanwhile", "M…", "Meanwhile", sk=SS, o="O2"),
       F("Check 6 · Story parts: the most exciting moment is the ___.", "climax", "c…", "climax", sk=SS, o="O2")]
REFL = W("Reflect. Look at a sentence you have just corrected. Then finish: “Next time, I will check …” (what will you check, and how?)",
         [("says what to check next time", "next time|i will check|i'll check"), ("names a real point (had + past participle, which happened first, a sequence word …)", "had|participle|first|earlier|before|sequence|at last|meanwhile|order")],
         "Next time, I will check which action happened first, and use had + past participle for it.", words=8, sent=(1, 2), sk="Reflection", o="O2", d="M", reflect=True)

BANK = {
    "5.1": {"r": L1, "p": [P1, P2, P3, P4, P5, P8, P14, P15], "a": [P6, P7, P9, P10, P11, P12, P16], "m": [P18, P19, P17, P13]},
    "5.2": {"r": L2, "p": [S1, S2, S3, S4, S5, S6, S7, S8], "a": [S9, S10, S11, S12, S13], "m": CHK + [REFL]},
}

# ------------------------------------------------------------------ Unit Test (Unit 5)
T11 = {"title": "Track 11 · Stone Soup (a folk tale)", "set": "A hungry traveller comes to a village where nobody has any food.", "audio": "cup:ge5/track11", "lines": [],
       "pics": [{"e": "🧳🚶", "t": "A traveller"}, {"e": "🏘️", "t": "A village"}, {"e": "🍲🪨", "t": "A pot of soup"}]}
T34 = {"title": "Track 34 · Something in the trees", "set": "A girl remembers a camping trip when she was younger.", "audio": "cup:ge5/track34", "lines": [],
       "pics": [{"e": "🏕️⛰️", "t": "The camping trip"}, {"e": "🌲❓", "t": "Something in the trees"}, {"e": "📷", "t": "A camera"}]}
LA1 = [MC("Why did the young man have no money?", "Every day he sold less and less.", ["Someone stole his bag.", "He spent it on a horse."], reason="every day he sold less and less until he didn't have any money at all"),
       MC("What did the woman at the first house say?", "She had no food at all.", ["She had only bread.", "She was too busy."], reason="sadly the woman answered that she had no food at all"),
       F("What did the young man put in the pot of water? Type: a smooth ___.", "stone", "", "The young man took a smooth stone out of his bag.", sk=LI),
       C("Complete the summary. (2 marks)", "The old man brought onions and a head of {0}. The little girl added beans and some salt and {1}.", ["cabbage", "pepper"], "", "cabbage / pepper", sk=LI)]
LB1 = [MC("What did the young man ask the old man for?", "a large pot of water", ["a bowl of soup", "a bed for the night"], reason="asked him if he had a large pot of water that he could spare"),
       F("What did the neighbour bring for the soup? Type one food.", "meat|carrots|potatoes|a chunk of meat|a bunch of carrots|a sack of potatoes", "", "a chunk of meat, a bunch of carrots, and a sack of potatoes", sk=LI),
       MC("What was the woman from the first house collecting in her garden?", "herbs and mushrooms", ["apples and pears", "eggs and milk"], reason="collecting some herbs and mushrooms"),
       C("Complete the summary. (2 marks)", "In the end everyone had a bowl of {0} soup, and the young man smiled to {1}.", ["delicious|stone|delicious stone", "himself"], "", "delicious / himself", sk=LI)]
LA2 = [F("How old was the speaker on the camping trip? Type a number.", "7|seven", "", "When I was 7 …", sk=LI),
       MC("Where did the family go camping?", "in the Blue Ridge Mountains in Georgia", ["by a lake in Florida", "on a beach in Georgia"], reason="went camping in the Blue Ridge Range in Georgia"),
       MC("What did the speaker and her dad hear in the trees?", "a strange noise", ["a man shouting", "a bird singing"], reason="we heard a strange noise in the trees"),
       C("Complete the summary. (2 marks)", "The speaker tried to get her {0}, but it was too {1}.", ["camera", "late"], "", "camera / late", sk=LI)]
LB2 = [MC("Which state did the family drive from?", "Florida", ["Georgia", "California"], reason="We drove from Florida to Georgia."),
       F("Type one activity the family did on the trip.", "hiking|fishing|mountain biking|biking|cycling", "", "We went hiking, fishing and mountain biking.", sk=LI),
       MC("Which animals live in the Blue Ridge Mountains?", "deer and black bears", ["wolves and foxes", "lions and tigers"], reason="deer and black bears live in the Blue Ridge Mountain Range"),
       C("Complete the summary. (2 marks)", "The creature ran off into the {0}. Was it a bear, or was it {1}?", ["forest|woods", "Bigfoot"], "", "forest / Bigfoot", sk=LI)]

TXA = """Why Planet Pip Has Rings
Long ago, Planet Pip had no rings. In those days a giant called Oro lived on its highest mountain. Oro loved to juggle: first rocks, then moons, then whole comets.
One night he had a terrible idea. He had already juggled every moon in the sky, so he decided to juggle the planet's own stars. At first, the stars enjoyed it. They laughed and spun through the air. But soon Oro grew tired, and before he had caught the last star, he fell asleep.
The stars could not get back to the sky. Meanwhile, they spun round and round the planet, faster and faster, until they turned into glittering dust.
In the end, the dust made seven bright rings. When Oro woke up, he had lost his stars forever – but he had given Planet Pip the most beautiful rings in the galaxy.
'And that,' said Astro, who had told the story a hundred times, 'is why the children of Pip never juggle at bedtime.'"""
TXB = """The Legend of the Ice Bridge
On Planet Frost, people tell the story of a girl called Lumi. Long ago, a storm had broken the only bridge across the Great Crack, and the village on the other side had run out of food.
At first, nobody knew what to do. The bridge-builders had left the planet years before. Then Lumi remembered a song her grandmother had taught her: a song that turned water into ice.
For seven nights Lumi stood at the edge of the Great Crack and sang. Meanwhile, the villagers carried buckets of water and threw it into the air. Slowly, a bridge of ice began to grow.
At last, on the seventh night, the bridge reached the other side. Lumi was the first to cross, carrying a basket of bread.
In the end, the village was saved. Today the Ice Bridge still shines in the moonlight, and children on Planet Frost learn Lumi's song before they can read."""
RA = [MC("What did Planet Pip not have long ago?", "rings", ["moons", "mountains"], reason="Long ago, Planet Pip had no rings."),
      F("Where did Oro live? Type: on the planet's highest ___.", "mountain", "", "on its highest mountain", sk=RD),
      MC("What did Oro love to do?", "juggle", ["sing", "sleep"], reason="Oro loved to juggle."),
      MC("What happened before Oro caught the last star?", "He fell asleep.", ["He dropped a comet.", "Astro stopped him."], reason="before he had caught the last star, he fell asleep"),
      F("How many rings did the dust make? Type a number.", "7|seven", "", "the dust made seven bright rings", sk=RD),
      F("Which word in the text means “at the same time”? Type one word.", "Meanwhile", "", "Meanwhile, they spun round and round the planet.", sk=RD),
      C("Myth (2 marks): what does this myth explain about Planet Pip? Type one word, then copy the words that show it.", EV,
        ["/^\\s*(rings|its rings|the rings)\\s*$/i || rings", "/(the dust made seven bright rings|given planet pip the most beautiful rings|why planet pip has rings)/i || the dust made seven bright rings"], "",
        "rings – “the dust made seven bright rings”.", sk=RD),
      C("Evidence (2 marks): how did the stars feel at first? Type one feeling, then copy the words that show it.", EV,
        ["/^\\s*(happy|excited|joyful|delighted|glad|cheerful)\\s*$/i || happy", "/(they laughed and spun through the air|the stars enjoyed it)/i || They laughed and spun through the air."], "",
        "happy – “They laughed and spun through the air.”", sk=RD)]
RB = [MC("What had the storm done?", "It had broken the only bridge.", ["It had frozen the river.", "It had blown away the village."], reason="a storm had broken the only bridge across the Great Crack"),
      MC("Why did the village on the other side need help?", "It had run out of food.", ["It had no water.", "It had no light."], reason="the village on the other side had run out of food"),
      F("Who had taught Lumi the song? Type: her ___.", "grandmother|grandma|granny", "", "a song her grandmother had taught her", sk=RD),
      F("For how many nights did Lumi sing? Type a number.", "7|seven", "", "For seven nights Lumi stood … and sang.", sk=RD),
      MC("What did the villagers do meanwhile?", "They threw buckets of water into the air.", ["They built a wooden bridge.", "They left the planet."], reason="the villagers carried buckets of water and threw it into the air"),
      F("What did Lumi carry across the bridge? Type: a basket of ___.", "bread", "", "carrying a basket of bread", sk=RD),
      C("Structure (2 marks): what is the problem in the legend? Type one word (the bridge was …), then copy the words that show it.", EV,
        ["/^\\s*(broken|destroyed|gone)\\s*$/i || broken", "/(a storm had broken the only bridge|had broken the only bridge)/i || a storm had broken the only bridge"], "", "broken – “a storm had broken the only bridge”.", sk=RD),
      C("Evidence (2 marks): is Lumi still remembered today? Type yes or no, then copy the words that show it.", EV,
        ["yes", "/(learn lumi['’]s song|still shines in the moonlight)/i || children on Planet Frost learn Lumi's song before they can read"], "", "yes – “children on Planet Frost learn Lumi's song”.", sk=RD)]

GA = [F("Use of English: When we arrived, the film ___ (start).", "had started", "", "had started", sk=PF),
      F("Use of English: She couldn't open the door because she ___ (lose) the key.", "had lost", "", "had lost", sk=PF),
      F("Use of English: By the time Astro came back, Kai ___ (eat) all the cake.", "had eaten", "", "had eaten", sk=PF),
      C("Use of English: complete the sentence.", "Mira {0} (never / see) a comet before she {1} (go) to Planet Pip.", ["had never seen", "went"], "", "had never seen / went", sk=PF),
      F("Use of English: Type the whole sentence correctly: “When I got to the station, the train has left.”", "When I got to the station, the train had left|When I got to the station the train had left", "", "had left", sk=PF),
      F("Use of English: The captain ___ (not learn) the words to stop the mill.", "hadn't learned|had not learned|hadn't learnt|had not learnt", "", "hadn't learned", sk=PF),
      F("Use of English: ___, nobody believed her. (at the beginning) Type two words.", "At first", "", "At first", sk=SS, o="O2"),
      F("Use of English: ___, she reached the top of the mountain. (finally, after a long time) Type two words.", "At last", "", "At last", sk=SS, o="O2"),
      MC("Use of English: Which word shows two things happening at the same time?", "Meanwhile", ["Then", "At first"], o="O2", reason="Meanwhile = at the same time"),
      F("Use of English: Which part of a story is the most exciting moment? Type one word.", "climax|the climax", "", "the climax", sk=SS, o="O2")]
GB = [F("Use of English: When Kai woke up, Astro ___ (leave).", "had left", "", "had left", sk=PF),
      F("Use of English: He was hungry because he ___ (not eat) breakfast.", "hadn't eaten|had not eaten", "", "hadn't eaten", sk=PF),
      F("Use of English: By the time we arrived, the rocket ___ (take off).", "had taken off", "", "had taken off", sk=PF),
      C("Use of English: complete the sentence.", "Kai {0} (never / ride) a camel before he {1} (visit) Egypt.", ["had never ridden", "visited"], "", "had never ridden / visited", sk=PF),
      F("Use of English: Type the whole sentence correctly: “Lambton had threw the fish down a well.”", "Lambton had thrown the fish down a well", "", "had thrown", sk=PF),
      F("Use of English: The villagers didn't come because the boy ___ (lie) twice.", "had lied", "", "had lied", sk=PF),
      F("Use of English: ___, the hero was saved. (to finish the story) Type three words.", "In the end", "", "In the end", sk=SS, o="O2"),
      F("Use of English: One word for at the same time (M…).", "Meanwhile", "", "Meanwhile", sk=SS, o="O2"),
      MC("Use of English: “Long ago, in a land of ice …” Which part of a story is this?", "the setting", ["the climax", "the ending"], o="O2", reason="where and when = the setting"),
      F("Use of English: What do we call the lesson a fable teaches? Type one word.", "moral|the moral", "", "the moral", sk=SS, o="O2")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence with the past perfect: say what had happened before you got to school today.",
            [("uses had + past participle", "\\b(had|'d)\\s+(already\\s+|just\\s+|never\\s+)?\\w+(ed|en|wn|un|ught|ade|ot|one|een|eft|ost|ept|ung|it)\\b"), ("links it to a later past action (when / before / by the time …)", "when|before|by the time|after|because")],
            "When I got to school, my friends had already started the game.", words=8, sent=(1, 1), hint=HS)
    q28 = W("Q28 (2 marks). Write the first two sentences of a legend. Use Long ago (or Once upon a time) and At first.",
            [("starts with Long ago / Once upon a time", "^\\s*(long ago|once upon a time|once there was|a long time ago)"), ("uses At first", "\\bat first\\b")],
            "Long ago, a dragon lived under the mountain. At first, nobody in the village knew it was there.", words=12, sent=(2, 2), o="O2", hint=HS)
    q29 = W("Q29 (6 marks). Write a myth (70–90 words) that explains something in nature (why the moon changes shape, why the zebra has stripes …). Give it a title. Use sequence words and the past perfect.",
            [("Content: explains something in nature", "why|that is why|that's why|explains|since then|ever since"), ("Content: has a clear problem and climax", "problem|but|suddenly|one day|one night"),
             ("Organisation: a title and a beginning, middle and end", "\\n|title|^\\s*[A-Z][^.!?\\n]{2,40}\\n"), ("Organisation: sequence words (at first, then, meanwhile, at last, in the end)", "\\b(at first|then|meanwhile|soon|at last|in the end|finally)\\b"),
             ("Language: the past perfect (had + past participle)", "\\b(had|'d)\\s+(already\\s+|never\\s+)?\\w+(ed|en|wn|un|ught|ade|ot|one|een|eft|ost|ept|ung|ew)\\b"), ("Language: the past simple for the main story", "\\b(was|were|lived|went|saw|said|made|took|came|found|decided|wanted)\\b")],
            "Why the Zebra Has Stripes\nLong ago, the zebra was white all over. At first, she was proud of her coat. One night, she went to drink at a lake where a lion had hidden behind the tall grass. Then the moon came out and the lion saw her shining coat. Meanwhile, the clever trees threw their long shadows across her back. The lion could not see her any more. In the end, the shadows stayed, and that is why the zebra has stripes.",
            words=60, sent=(5, 10), hint="Plan: what does your myth explain? Setting, problem, climax, ending. Then check had + past participle and your sequence words.")
    return [q27, q28, q29]


TESTS = {5: (paper((T11, LA1), (T34, LA2), TXA, RA, GA, writing_set()), paper((T11, LB1), (T34, LB2), TXB, RB, GB, writing_set()))}
