# -*- coding: utf-8 -*-
"""Stage 6 Unit 7 (Nature's Power): past simple and past continuous (7.1), connecting words for safety advice (7.3).
Listening: Global English 6 Tracks 48 and 51 in practice, Tracks 49 and 50 in the Unit Test (licensed, cup:). Texts are Camday originals."""
from bank6 import F, C, W, paper, WR
from ekit import MC

PC, CW, LIS = "Past simple and past continuous", "Connecting words", "Listening"
T48 = {"title": "Track 48 · A photographer at the volcano (part 1)", "set": "A presenter interviews a photographer who films volcanoes.", "audio": "cup:ge6/track48", "lines": [], "pics": [{"e": "🌋", "t": "an erupting volcano"}, {"e": "📷", "t": "the photographer"}]}
T51 = {"title": "Track 51 · Earthquake broadcast", "set": "A public service broadcast tells people what to do in an earthquake.", "audio": "cup:ge6/track51", "lines": [], "pics": [{"e": "🧎", "t": "Drop"}, {"e": "🙇", "t": "Cover"}, {"e": "🪑✋", "t": "Hold on"}]}
T49 = {"title": "Track 49 · A photographer at the volcano (part 2)", "set": "The interview continues: why get so close to a volcano?", "audio": "cup:ge6/track49", "lines": [], "pics": [{"e": "🌋🎆", "t": "the volcano's display"}]}
T50 = {"title": "Track 50 · How lightning happens", "set": "An explanation of how lightning forms in a storm.", "audio": "cup:ge6/track50", "lines": [], "pics": [{"e": "☁️", "t": "storm cloud"}, {"e": "⚡", "t": "lightning"}, {"e": "🌳🗼", "t": "tall objects"}]}

L71 = [F("Listen to Track 48. In which country did the volcano suddenly explode?", "Indonesia", "the first story", "We were making a film in Indonesia", sk=LIS, listen=T48),
       F("Listen again. How fast can molten lava travel? ___ km an hour.", "450|four hundred and fifty", "a big number", "at a speed of 450 km an hour", sk=LIS, listen=T48),
       MC("Listen again. What was happening to the houses in Hawaii?", "They were disappearing into cracks in the earth.", ["They were burning in a forest fire.", "They were floating away."], skill=LIS, listen=T48, reason="Houses were disappearing as the earth opened up in huge cracks."),
       F("Listen again. Clouds of smoke and ash can go as high as ___ km.", "30|thirty", "a number", "as high as 30 km into the air", sk=LIS, listen=T48),
       F("“We ___ (make) a film when the volcano exploded.” (a longer action)", "were making", "was / were + -ing for the longer action", "We were making a film …", (("made", "The longer action in the background takes the past continuous."), ("was making", "We → were.")), sk=PC),
       F("“While they were filming, the lava suddenly ___ (stop).” (a short action)", "stopped", "past simple for the short action", "the lava suddenly stopped", (("was stopping", "The short, sudden action takes the past simple."),), sk=PC),
       F("“The ground ___ (shake) when we arrived.”", "was shaking", "a background action: was + -ing", "The ground was shaking …", (("shaked|shook", "This is the background: was shaking."),), sk=PC)]
P71 = [F("“I ___ (not / sleep) when the storm started.”", "was not sleeping", "wasn't + -ing", "I wasn't sleeping", (("didn't sleep", "The longer background action: wasn't sleeping."),), sk=PC),
       F("“What ___ you doing when the lights went out?”", "were", "you → were", "What were you doing?", (("was|did", "you → were + -ing."),), sk=PC),
       F("Find the mistake. Type the whole sentence correctly: “She was walking home when it was starting to rain.”", "She was walking home when it started to rain", "The sudden action takes the past simple.", "… when it started to rain.", sk=PC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “They was watching TV when the earthquake hit.”", "They were watching TV when the earthquake hit", "they → were", "They were watching TV …", sk=PC, d="H"),
       F("Join with while: “I was reading. The thunder started.”", "While I was reading, the thunder started|The thunder started while I was reading|While I was reading the thunder started", "while + past continuous", "While I was reading, the thunder started.", sk=PC, d="H"),
       C("Complete the storm story.", "It {0} (rain) hard. We {1} (play) cards when a tree {2} (fall) on the roof. Luckily, nobody {3} (be) hurt.", ["was raining", "were playing", "fell", "was"],
         "background: was / were + -ing; sudden events: past simple.", "was raining / were playing / fell / was", sk=PC, d="VH"),
       W("Write three sentences about a time the weather surprised you. Use the past continuous for the background and the past simple for what happened.",
         [("past continuous (was / were + -ing)", "\\b(was|were)\\s+\\w+ing\\b"), ("past simple for a sudden event", "\\b(when|suddenly)\\b.*\\b\\w+ed\\b|\\b(when|suddenly)\\b.*\\b(began|fell|hit|came|went|broke|blew|started)\\b")],
         "We were having a picnic in the park. Suddenly, dark clouds came over the hill. While we were running to the car, it started to hail!", words=18, sent=(3, 4), sk=WR, hint="was / were + -ing for the background; past simple for the sudden action.")]

L73 = [F("Listen to Track 51. As soon as the shaking starts, get down on your hands and ___.", "knees", "", "get down on your hands and knees", sk=LIS, o="O3", listen=T51),
       F("Listen again. Crawl under a strong ___ and hold on to its legs.", "table", "", "crawl under a strong table", sk=LIS, o="O3", listen=T51),
       MC("Listen again. Why do most people get injured?", "They try to move outside or to another part of the building.", ["They stand near the table.", "They cover their heads."], o="O3", skill=LIS, listen=T51, reason="most people get injured when they try to move outside"),
       F("Connecting words: “Hold on to the table ___ the shaking stops.” (up to that time)", "until", "up to the moment something happens", "until the shaking stops", (("while|when", "until = up to the time when."),), sk=CW, o="O3"),
       F("“___ the shaking starts, get down on the floor.” (immediately when: three words)", "As soon as", "as … as", "As soon as the shaking starts, …", sk=CW, o="O3"),
       F("“Don't use the lift ___ an earthquake.” (in the middle of it)", "during", "during + noun", "during an earthquake", (("while", "while + a clause (while it is shaking); during + noun."),), sk=CW, o="O3"),
       F("“Check for damage ___ the earthquake.” (when it has finished)", "after", "the opposite of before", "after the earthquake", sk=CW, o="O3")]
P73 = [F("“Pack a torch ___ the storm arrives.” (earlier)", "before", "earlier than", "before the storm arrives", sk=CW, o="O3"),
       F("“Stay indoors ___ the wind is strong.” (at the same time as)", "while", "while + clause", "while the wind is strong", (("during", "during + noun; while + clause."),), sk=CW, o="O3"),
       F("Find the mistake. Type the whole sentence correctly: “Stay inside during it is snowing.”", "Stay inside while it is snowing", "during + noun, while + clause", "Stay inside while it is snowing.", sk=CW, o="O3", d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Wait under the table as soon as the shaking stops.”", "Wait under the table until the shaking stops", "Which word means 'up to that time'?", "Wait under the table until the shaking stops.", sk=CW, o="O3", d="H"),
       C("Complete the flood safety card.", "{0} a flood, move valuable things upstairs. {1} the water is rising, don't walk through it. Stay on high ground {2} help arrives.", ["Before", "While", "until"], "before / while / until", "Before / While / until", sk=CW, o="O3", d="VH"),
       W("Write three safety instructions for a thunderstorm. Use before, during / while and until.",
         [("before", "\\bbefore\\b"), ("during or while", "\\b(during|while)\\b"), ("until or as soon as", "\\b(until|as soon as|after)\\b")],
         "Before the storm, close all the windows. During the storm, stay away from tall trees. Stay inside until the thunder stops.", words=18, sent=(3, 4), sk=WR, o="O3", hint="Use imperatives (Stay, Close, Don't …) with connecting words.")]

BANK = {"7.1": {"r": L71, "p": P71}, "7.3": {"r": L73, "p": P73}}

# ------------------------------------------------------------------ Unit Test
LA1 = [F("The photographer wants to show how beautiful and how ___ volcanoes are.", "powerful", "", "how beautiful and how powerful"),
       F("Volcanoes can smell like rotten ___.", "eggs", "", "like rotten eggs"),
       MC("What makes the bad smell?", "sulphur gas", ["burning trees", "hot lava"], reason="That's the sulphur gas"),
       C("Complete. (2 marks)", "Billions of years ago, volcanoes created most of the Earth's {0}. Over time, they have produced very healthy {1}.", ["surface", "soil"], "", "surface / soil")]
LB1 = [F("The sounds are like boiling water or ___.", "fireworks", "", "like boiling water or fireworks"),
       F("How does the photographer often feel when filming close to the craters?", "terrified|scared", "", "I often feel terrified"),
       MC("What else can volcanoes provide?", "power for heating", ["drinking water", "metal for cars"], reason="volcanoes can provide power for heating"),
       C("Complete. (2 marks)", "People are usually {0} of volcanoes. They are very good for the {1} around us.", ["afraid", "ecosystems|ecosystem"], "", "afraid / ecosystems")]
LA2 = [F("Lightning is ___ in the storm clouds.", "electricity", "", "Lightning is electricity"),
       F("At the top of the cloud, the water turns into small pieces of ___.", "ice", "", "small pieces of ice"),
       MC("What makes the electric charge?", "Ice pieces moving and bumping into each other", ["The sun heating the cloud", "Rain falling on the ground"], reason="cause the ice pieces to move around and bump into each other"),
       C("Complete. (2 marks)", "The small ice crystals have a {0} charge and rise to the {1} of the cloud.", ["positive", "top"], "", "positive / top")]
LB2 = [F("Warm, humid air ___ to the sky.", "rises", "", "warm, humid air which rises to the sky"),
       F("The bigger pieces of ice sink to the ___ of the cloud.", "bottom", "", "sink to the bottom"),
       MC("Why does lightning strike trees and towers?", "The positive charge needs a tall object to connect.", ["They are made of metal.", "They are always wet."], reason="This positive charge needs a tall object on the ground"),
       C("Complete. (2 marks)", "The bigger pieces of ice have a {0} charge. Lightning between the cloud and the {1} strikes tall things.", ["negative", "ground"], "", "negative / ground")]

TXA = """The Night the River Woke Up
Kiri was doing her homework when the radio crackled. 'Flood warning for the east bank,' said a calm voice. Kiri looked out of the window. The river, which was usually lazy and brown, was moving fast and making a deep, angry sound.
Her dad was already packing the car. 'Take only what you need,' he said. Kiri grabbed her school bag, her torch and the photo of her grandmother.
They drove up to the school on the hill, where the teachers were handing out blankets. All night, Kiri listened to the rain on the roof. Nobody slept much.
In the morning, the water had gone down. Their kitchen was full of mud, but the photo was safe in Kiri's bag."""
TXB = """The Lightning Tree
Everyone in the village knows the old oak on Hill Lane. It is called the Lightning Tree because it was struck three times in fifty years, and it is still alive.
Last summer, Ben and his sister were walking past it when a storm started. The sky went purple. Ben wanted to shelter under the big branches, but his sister pulled his arm. 'Not under a tree!' she shouted. They ran to a low wall and crouched behind it until the storm passed.
Ten minutes later, there was a crack like a gun, and a branch of the oak crashed to the ground exactly where Ben had wanted to stand. He didn't say anything for the rest of the walk home."""
RA = [MC("What was Kiri doing when the radio crackled?", "her homework", ["her painting", "her shopping"], reason="Kiri was doing her homework"),
      F("Which bank was the flood warning for? The ___ bank.", "east", "", "Flood warning for the east bank", sk="Reading"),
      F("Type one thing Kiri took.", "school bag|her school bag|bag|torch|her torch|photo|the photo|photo of her grandmother", "", "her school bag, her torch and the photo of her grandmother", sk="Reading"),
      MC("Where did they go?", "to the school on the hill", ["to a hotel", "to her grandmother's house"], reason="They drove up to the school on the hill"),
      F("What were the teachers handing out? ___.", "blankets", "", "handing out blankets", sk="Reading"),
      MC("What was the kitchen like in the morning?", "full of mud", ["completely dry", "full of fish"], reason="Their kitchen was full of mud"),
      C("Inference with evidence (2 marks): Was the river dangerous that night? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(moving fast and making a deep, angry sound|moving fast|angry sound) || moving fast and making a deep, angry sound"], "", "yes – “moving fast and making a deep, angry sound”", sk="Reading"),
      C("Inference with evidence (2 marks): Is the photo important to Kiri? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(the photo was safe in kiri's bag|grabbed .* the photo of her grandmother) || the photo was safe in Kiri's bag"], "", "yes – she took it and was glad it was safe", sk="Reading")]
RB = [MC("Why is the oak called the Lightning Tree?", "It was struck three times and is still alive.", ["It glows in the dark.", "It is the tallest tree."], reason="it was struck three times in fifty years, and it is still alive"),
      F("On which lane is the tree? ___ Lane.", "Hill", "", "the old oak on Hill Lane", sk="Reading"),
      F("What colour did the sky go?", "purple", "", "The sky went purple.", sk="Reading"),
      MC("Where did Ben want to shelter?", "under the big branches", ["behind a wall", "in a car"], reason="Ben wanted to shelter under the big branches"),
      F("Where did they crouch? Behind a low ___.", "wall", "", "crouched behind a low wall", sk="Reading"),
      MC("What happened ten minutes later?", "A branch crashed to the ground.", ["The tree caught fire.", "The rain stopped."], reason="a branch of the oak crashed to the ground"),
      C("Inference with evidence (2 marks): Did Ben's sister know what to do? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(not under a tree) || 'Not under a tree!' she shouted"], "", "yes – “Not under a tree!”", sk="Reading"),
      C("Inference with evidence (2 marks): How did Ben feel at the end? Type one feeling, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["/^\\s*(shocked|scared|frightened|afraid|surprised|thankful|grateful)\\s*$/i || shocked", "/(didn't say anything for the rest of the walk home|didn't say anything) || He didn't say anything for the rest of the walk home"], "", "shocked – he didn't say anything", sk="Reading")]
GA = [F("“I ___ (watch) TV when the power went off.”", "was watching", "", "was + -ing", sk=PC),
      F("“They were sleeping when the alarm ___ (ring).”", "rang", "", "ring → rang", sk=PC),
      F("“What ___ you doing at eight o'clock last night?”", "were", "", "were + -ing", sk=PC),
      F("Type the whole sentence correctly: “We was walking when it started to snow.”", "We were walking when it started to snow", "", "we → were", sk=PC),
      F("“Stay calm ___ an earthquake.” (in the middle of it)", "during", "", "during + noun", sk=CW, o="O3"),
      F("“Wait inside ___ the storm has passed.” (up to that time)", "until", "", "until", sk=CW, o="O3"),
      F("“___ you hear thunder, go inside.” (immediately when: three words)", "As soon as", "", "As soon as", sk=CW, o="O3"),
      F("Type the whole sentence correctly: “Don't go out during it is raining.”", "Don't go out while it is raining|Do not go out while it is raining", "", "while + clause", sk=CW, o="O3"),
      MC("Choose: “The island is famous ___ its volcano.”", "for", ["of", "with"], o="O4", reason="famous for"),
      MC("Choose the news-report sentence.", "Strong winds were blowing when the bridge collapsed.", ["Strong winds blew when the bridge was collapsing.", "Strong winds were blowing when the bridge was collapsed."], o="O6", reason="background past continuous, event past simple")]
GB = [F("“She ___ (cook) when the phone rang.”", "was cooking", "", "was + -ing", sk=PC),
      F("“While we were swimming, a big wave ___ (hit) the beach.”", "hit", "", "past simple", sk=PC),
      F("“___ it raining when you left?”", "Was", "", "Was + it + -ing", sk=PC),
      F("Type the whole sentence correctly: “He was reading when the lights were going out.”", "He was reading when the lights went out", "", "sudden action → past simple", sk=PC),
      F("“Close the windows ___ the storm.” (earlier)", "before", "", "before", sk=CW, o="O3"),
      F("“Hold on ___ the shaking stops.”", "until", "", "until", sk=CW, o="O3"),
      F("“Keep away from windows ___ the wind is strong.” (at the same time)", "while", "", "while + clause", sk=CW, o="O3"),
      F("Type the whole sentence correctly: “Check the house after the storm will stop.”", "Check the house after the storm stops|Check the house after the storm has stopped|Check the house after the storm", "", "after + present", sk=CW, o="O3"),
      MC("Choose: “The valley is covered ___ snow.”", "in", ["of", "by"], o="O4", reason="covered in"),
      MC("Choose the news-report sentence.", "The children were playing when the earthquake struck.", ["The children played when the earthquake was striking.", "The children were play when the earthquake struck."], o="O6", reason="past continuous + past simple")]


def WS():
    return [W("Q27 (2 marks). Write ONE sentence about what you were doing when something surprising happened. Use was / were + -ing and the past simple.",
              [("past continuous", "\\b(was|were)\\s+\\w+ing\\b"), ("past simple for the surprise (when / suddenly)", "\\b(when|suddenly)\\b")],
              "I was reading in bed when the lights suddenly went out.", words=7, sent=(1, 1), o="O1"),
            W("Q28 (2 marks). Write ONE safety instruction for a flood. Use until, before or as soon as.",
              [("a connecting word (until / before / as soon as)", "\\b(until|before|as soon as|after|during|while)\\b"), ("an instruction (imperative)", "^\\s*(stay|move|go|take|turn|don['’]t|do not|keep|leave|climb|call|wait|switch|pack)\\b")],
              "Move to higher ground as soon as you hear the warning.", words=6, sent=(1, 1), o="O3"),
            W("Q29 (6 marks). Write a short news report about a storm (70–90 words). Give it a headline. Say what, where and when, describe what happened, and include a quote from a witness.",
              [("Content: what, where and when", "\\b(on|in|at|last|yesterday)\\b"), ("Content: a quote from a witness", "[\"“'].+[\"”']|\\bsaid\\b"),
               ("Organisation: headline and clear paragraphs", "\\n|^\\s*[A-Z][^.!?\\n]{2,60}\\n"), ("Organisation: events in order with connecting words", "\\b(when|while|then|after|before|as soon as|until|later)\\b"),
               ("Language: past continuous for the background", "\\b(was|were)\\s+\\w+ing\\b"), ("Language: past simple for the events", "\\b(\\w+ed|fell|blew|broke|hit|came|went|began)\\b")],
              "Storm Hits the Future City\nA powerful storm hit the Future City last night. People were watching the football final when the wind suddenly blew the roof off the stadium. Trees fell across Sky Street and the trains stopped until midnight. Nobody was badly hurt. 'We were cheering a goal when we heard a huge crack,' said Lina Park, 12. Workers started to clear the roads as soon as the rain stopped.",
              words=60, sent=(5, 10), o="O6")]


TESTS = {7: (paper((T49, LA1), (T50, LA2), TXA, RA, GA, WS()), paper((T49, LB1), (T50, LB2), TXB, RB, GB, WS()))}
