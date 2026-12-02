# -*- coding: utf-8 -*-
"""Stage 5 Unit 2 · Amazing Inventions: the present perfect (2.1) and the passive (2.2). Tracks 59, 50 (practice), 25, 16 (Unit Test)."""
from ekit import MC
from bank6 import F, C, W, paper

PP, PS, LI, RD = "Present perfect", "The passive", "Listening", "Reading"
HP = "Plan first. Then check every verb: have / has + past participle for changes up to now; is / are + past participle for the passive."
EV = "{0}. The words that show it: “{1}”"

# ------------------------------------------------------------------ Lesson 2.1: present perfect (Track 59 · Beijing then and now)
T59 = {"title": "Track 59 · My city, then and now", "set": "Chung compares life in Beijing 100 years ago with life today.", "audio": "cup:ge5/track59", "lines": [],
       "pics": [{"e": "🏮🏠", "t": "Beijing 100 years ago"}, {"e": "🏙️🚗", "t": "Beijing today"}, {"e": "🧊📺📱", "t": "Things at home"}]}
L1 = [F("Listen to Track 59. Which city does Chung live in?", "Beijing", "Listen to the start: I live in …", "I'm Chung and I live in Beijing.", sk=LI),
      MC("Listen again. 100 years ago, whole families lived together around …", "a courtyard", ["a lake", "a shopping mall"], o="O1", skill=LI, reason="entire families lived together around a courtyard"),
      MC("Listen again. What did those old houses NOT have?", "proper kitchens, bathrooms or toilets", ["a sitting room", "small houses for older family members"], o="O1", skill=LI,
         reason="These houses didn't have proper kitchens, bathrooms or toilets."),
      MC("Listen again. How did people travel round the city 100 years ago?", "They walked or rode bicycles.", ["They went by car.", "They took the underground."], o="O1", skill=LI,
         reason="People walked or rode their bicycles to get around the city."),
      F("Listen again. Chung thinks people should ride bikes more because the air is very ___.", "polluted|dirty", "Listen for what is wrong with the air.", "because the air in the city is very polluted", sk=LI),
      F("Listen again. Type one modern appliance Chung's family has got.", "fridge|a fridge|microwave|a microwave|dishwasher|a dishwasher|television|a television|tv|a tv|mobile phone|mobile phones|phones",
        "Listen for the list after We've got …", "We've got a fridge, a microwave, a dishwasher, a television and mobile phones.", sk=LI),
      F("Use the present perfect: Beijing ___ (change) a lot in 100 years.", "has changed", "Beijing = it → has + past participle.", "Beijing has changed: a change from then until now.",
        (("have changed", "Beijing = it → has."), ("changed", "From 100 years ago until NOW → present perfect: has changed."), ("has change", "After has use the past participle: changed.")), sk=PP)]
for q in L1: q["listen"] = T59
P1 = F("Example: Phones / change / a lot → Phones have changed a lot.\nNow you: Computers ___ (get) much smaller.", "have got|have become", "Computers = they → have. get → got → got.",
       "Computers have got smaller: have + past participle.", (("has got", "Computers = they → have."), ("got", "A change up to now → have got."), ("have get", "After have use the past participle: got.")), sk=PP)
P2 = F("Have you ___ used a 3D printer?", "ever", "a question about any time in your life", "Have you ever used …? ever = at any time.", (("never", "never is for negative sentences. In a question use ever."), ("yet", "yet asks about something you expect. Here: any time in your life.")), sk=PP)
P3 = F("I have ___ seen a robot dog. (not at any time)", "never", "not at any time = ?", "I have never seen …: never = not at any time.", (("ever", "ever is for questions. In a negative sentence use never."), ("not", "I have not seen … is fine, but here use one word meaning not at any time.")), sk=PP)
P4 = F("Astro ___ (fly) to forty planets.", "has flown", "Astro = he → has. fly → flew → ?", "has flown: fly → flew → flown.", (("has flew", "flew is the past simple. After has use flown."), ("have flown", "Astro = he → has.")), sk=PP)
P5 = F("We ___ (make) a robot arm in our science club.", "have made", "we → have. make → made → made.", "We have made …: have + past participle.", (("has made", "we → have."), ("have make", "After have use the past participle: made.")), sk=PP)
P6 = C("Complete the question and the answer.", "“{0} you ever {1} (see) a solar car?” “No, I haven't.”", ["have", "seen"], "Have you ever + past participle? see → saw → seen.",
       "Have you ever seen …? see → saw → seen.", (("saw", "saw is the past simple. After have you ever use seen."), ("has", "you → have.")), sk=PP)
P7 = F("Find the mistake. Type the whole sentence correctly: “Mira have invented a new game.”", "Mira has invented a new game", "Mira = she → ?", "Mira has invented …: she → has.", sk=PP, d="H")
P8 = F("Find the mistake. Type the whole sentence correctly: “I have never went to a science museum.”", "I have never been to a science museum|I have never gone to a science museum",
       "After have never use the past participle of go.", "have never been (to) / have never gone: go → went → gone; been = gone and come back.", sk=PP, d="H")
P9 = F("Find the mistake. Type the whole sentence correctly: “Has you ever ridden an electric scooter?”", "Have you ever ridden an electric scooter", "you → have or has?", "Have you ever ridden …? you → have.", sk=PP, d="H")
P10 = F("Kai ___ (write) a story about a time machine.", "has written", "Kai = he → has. write → wrote → ?", "has written: write → wrote → written.", (("has wrote", "wrote is the past simple. After has use written."),), sk=PP, d="H")
P11 = F("Answer with never: “Have you ever eaten space food?” “No, I ___ space food.”", "have never eaten", "eat → ate → ?", "I have never eaten: eat → ate → eaten.",
        (("have never ate", "ate is the past simple. After have never use eaten."), ("never ate", "Use have + never + past participle.")), sk=PP, d="H")
P12 = F("Turn it into a question with ever: “Astro has met an alien.”", "Has Astro ever met an alien", "Move has to the front and put ever after Astro.", "Has Astro ever met an alien? – has first, ever before the past participle.", sk=PP, d="H")
P13 = C("Complete Mira's blog.", "Our lives {0} (change) so much! My grandma {1} (never / use) a computer, but I {2} (make) three videos this week.",
        ["have changed", "has never used", "have made"], "lives → have; grandma → has; I → have. never goes between has and the past participle.",
        "have changed / has never used / have made", (("has changed", "lives = they → have."),), sk=PP, d="VH")
P14 = F("Write one true sentence about an invention you have used. Use I have …", "/\\b(i\\s+have|i[’']ve)\\s+(never\\s+|often\\s+|just\\s+|already\\s+)?\\w+(ed|en|wn|un|ught|ade|ot|one|een|it|ept|ead|ung)\\b/i",
        "I have used / I have tried / I have ridden …", "I have used a tablet at school.", sk=PP, d="H", ans="I have used a tablet at school")
P15 = W("Write 3 sentences about how one invention has changed your family's life. Use the present perfect at least twice.",
        [("names an invention", "phone|computer|tablet|car|bike|fridge|internet|television|tv|washing machine|microwave|robot|scooter|camera"), ("uses have / has + past participle", "\\b(have|has|[’']ve|[’']s)\\s+(never\\s+|always\\s+|just\\s+|already\\s+)?\\w+(ed|en|wn|un|ught|ade|ot|one|een|it|ept|ead|ung)\\b"),
         ("says how life is different now", "easier|faster|better|now|change|different|quicker|more|less")],
        "The internet has changed my family's life. My parents have worked from home since last year. My grandma has learned to video-call us, so she feels less lonely now.", words=25, sent=(3, 4), d="VH", hint=HP)
P16 = W("Track 59: Chung said living in Beijing now is probably better. Write 3 sentences: do you agree? Use the present perfect once.",
        [("gives an opinion (agree / disagree / I think)", "agree|i think|in my opinion|better|worse"), ("gives a reason from the recording or your life", "because|so|polluted|cars|bike|appliance|fridge|microwave|kitchen|toilet"),
         ("uses have / has + past participle", "\\b(have|has|[’']ve|[’']s)\\s+\\w+(ed|en|wn|un|ught|ade|ot|one|een)\\b")],
        "I agree with Chung. Homes have got proper kitchens and bathrooms, so life is easier. But the air has become very polluted, so I think we should ride our bikes more.", words=25, sent=(3, 4), d="VH", hint=HP)
P17 = F("Mira and Kai ___ (visit) six planets so far.", "have visited", "Mira and Kai = they → have.", "have visited: so far = up to now.", (("has visited", "Mira and Kai = two people → have."), ("visited", "so far = up to now → have visited.")), sk=PP)
P18 = F("Find the mistake. Type the whole sentence correctly: “I have saw a flying car in a film.”", "I have seen a flying car in a film", "see → saw → ?", "I have seen: see → saw → seen.", sk=PP, d="H")
P19 = C("Complete the dialogue.", "Kai: {0} you ever {1} (take) a photo with a drone?\nMira: No, I {2}. But my dad {3} (buy) one!", ["have", "taken", "haven't|have not", "has bought"],
        "Have you ever + past participle? Short answer: No, I haven't. dad = he → has.", "Have you ever taken …? No, I haven't. My dad has bought one.",
        (("took", "took is the past simple. After have you ever use taken."), ("have bought", "dad = he → has.")), sk=PP, d="VH")

# ------------------------------------------------------------------ Lesson 2.2: the passive (Track 50 · a museum tour)
T50 = {"title": "Track 50 · A museum tour", "set": "A guide shows visitors round the Rome and Egypt rooms of a museum.", "audio": "cup:ge5/track50", "lines": [],
       "pics": [{"e": "🏛️💧", "t": "1 · a model"}, {"e": "🐎🛞", "t": "2 · a replica"}, {"e": "👕", "t": "3 · clothes"}, {"e": "🏺", "t": "4 · a jar"}, {"e": "𓂀✍️", "t": "5 · picture writing"}, {"e": "🦁🗿", "t": "6 · a statue"}]}
L2 = [MC("Listen to Track 50. What does the working model of the aqueduct show?", "how fresh water was carried into big cities", ["how roads were built", "how houses were heated"], o="O2", skill=LI,
         reason="a working model of a Roman aqueduct which shows how fresh water was transported into the big cities"),
      F("Listen again and use the passive: Chariot races ___ (hold) on special racetracks called circuses.", "were held", "In the past + many races → were + past participle. hold → held.",
        "Chariot races were held on racetracks: were + held.", (("was held", "races = plural → were."), ("held", "The passive needs a form of be: were held."), ("were hold", "After were use the past participle: held.")), sk=PS),
      F("Listen again. Which piece of clothing did all Roman men wear? Type one word.", "tunic|a tunic|tunics", "Listen to item 3.", "this is a tunic which all Roman men wore", sk=LI),
      MC("Listen again. What was the canopic jar used for?", "to keep parts of the king's body, like the liver", ["to carry water", "to hold coins"], o="O2", skill=LI,
         reason="used to put the organs of the king's body in, such as the liver and the stomach"),
      F("Listen again. The Egyptians used pictures called ___ for objects, actions and sounds.", "hieroglyphics|hieroglyphs", "Listen to item 5.", "examples of hieroglyphics", sk=LI),
      MC("Listen again. Why were Sphinxes built, according to archaeologists?", "to guard the tomb and frighten away robbers", ["to show the way to Rome", "to hold fresh water"], o="O2", skill=LI,
         reason="built to guard the tomb and to frighten away tomb raiders")]
for q in L2: q["listen"] = T50
S1 = F("Example: People make paper from wood. → Paper is made from wood.\nNow you: People use robots in factories. → Robots ___ in factories.", "are used", "Robots = plural → are + past participle.",
       "Robots are used in factories: are + used.", (("is used", "Robots = plural → are."), ("are use", "After are use the past participle: used."), ("used", "The passive needs is / are.")), sk=PS, o="O2")
S2 = F("Glass ___ (make) from sand.", "is made", "Glass = one thing → is. make → made.", "Glass is made from sand: is + made.", (("are made", "Glass = uncountable → is."), ("is make", "After is use the past participle: made.")), sk=PS, o="O2")
S3 = F("These bikes ___ (build) in Vietnam.", "are built", "bikes = plural → are. build → built.", "are built: are + past participle.", (("is built", "bikes = plural → are."), ("are build", "After are use the past participle: built.")), sk=PS, o="O2")
S4 = F("English ___ (speak) all over the world.", "is spoken", "speak → spoke → ?", "English is spoken: is + spoken.", (("is spoke", "spoke is the past simple. After is use spoken."), ("are spoken", "English = one language → is.")), sk=PS, o="O2")
S5 = F("Find the mistake. Type the whole sentence correctly: “Chocolate is make from cocoa beans.”", "Chocolate is made from cocoa beans", "After is: the past participle.", "is made: make → made.", sk=PS, o="O2", d="H")
S6 = F("Find the mistake. Type the whole sentence correctly: “Solar panels is used on the space station.”", "Solar panels are used on the space station", "panels = plural.", "Solar panels are used: plural → are.", sk=PS, o="O2", d="H")
S7 = F("Rewrite in the passive: “Farmers grow rice in Vietnam.” → Rice …", "Rice is grown in Vietnam", "Rice is + past participle of grow (grew, grown).", "Rice is grown in Vietnam: is + grown.",
       (("Rice is grew in Vietnam", "grew is the past simple. Use grown."), ("Rice grows in Vietnam", "That is true, but the task asks for the passive: is + past participle.")), sk=PS, o="O2", d="H")
S8 = F("Rewrite in the passive: “Astro cleans the rocket every day.” → The rocket …", "The rocket is cleaned every day|The rocket is cleaned by Astro every day|The rocket is cleaned every day by Astro",
       "The rocket is + past participle of clean.", "The rocket is cleaned every day (by Astro).", sk=PS, o="O2", d="H")
S9 = C("Complete the fact file.", "Paper {0} (make) from trees. It {1} (use) for books and boxes. Old paper {2} (collect) and recycled.", ["is made", "is used", "is collected"],
       "Paper = one thing → is + past participle each time.", "is made / is used / is collected", (("are made", "Paper is uncountable → is."),), sk=PS, o="O2", d="H")
S10 = MC("Which sentence is in the passive?", "The rocket is checked every morning.", ["Astro checks the rocket every morning.", "The rocket checks the stars every morning."], o="O2", skill=PS,
         reason="is + past participle (is checked) = the passive. We care about the rocket, not who checks it.")
S11 = F("Question in the passive: Where ___ these phones ___ (make)? Type both missing words with a space.", "are made", "Where + are + phones + past participle?",
        "Where are these phones made?", (("is made", "phones = plural → are."),), sk=PS, o="O2", d="H")
S12 = C("Complete the explanation: How does a solar torch work?", "Sunlight {0} (collect) by a small panel. The energy {1} (store) in a battery. At night the light {2} (switch) on.",
        ["is collected", "is stored", "is switched"], "Each subject is one thing → is + past participle.", "is collected / is stored / is switched", sk=PS, o="O2", d="VH")
S13 = F("Write one passive sentence about something in your classroom. Use is / are + made / used.", "/\\b(is|are)\\s+(made|used)\\b/i", "Pencils are made … / The board is used …",
        "Our desks are made of wood.", sk=PS, o="O2", d="H", ans="Our desks are made of wood")
S14 = W("Explain how something is made or used (3 sentences). Use the passive at least twice.",
        [("names the object", "\\b\\w+\\b"), ("uses is / are + past participle", "\\b(is|are)\\s+\\w+(ed|en|wn|ade|ught|ilt|ung|own)\\b"), ("uses a second passive or an order word (first, then)", "\\b(is|are)\\s+\\w+(ed|en|wn|ade|ught|ilt|ung|own)\\b.*\\b(is|are)\\s+\\w+(ed|en|wn|ade|ught|ilt|ung|own)\\b|first|then|after that")],
        "Bread is made from flour, water and yeast. First the dough is mixed, then it is left to grow. Finally it is baked in a hot oven.", words=25, sent=(3, 4), o="O2", d="VH", hint=HP)
CHK = [F("Check 1 · Present perfect: “Have you ___ (try) a smart watch?”", "ever tried|tried", "Have you (ever) + past participle", "Have you (ever) tried …?", sk=PP, o="O1"),
       F("Check 2 · Present perfect: “Mum ___ (buy) a new laptop.”", "has bought", "Mum = she → has; buy → bought", "has bought", sk=PP, o="O1"),
       F("Check 3 · Present perfect: “We have ___ (never / fly) in a plane.” Type the two missing words.", "never flown", "never + past participle", "have never flown", sk=PP, o="O1"),
       F("Check 4 · Passive: “Cars ___ (make) in this factory.”", "are made", "plural → are + past participle", "are made", sk=PS, o="O2"),
       F("Check 5 · Passive: “The letter ___ (write) in French.”", "is written", "one letter → is; write → written", "is written", sk=PS, o="O2"),
       F("Check 6 · Passive: “Rice ___ (eat) all over Asia.”", "is eaten", "is + past participle", "is eaten", sk=PS, o="O2")]
REFL = W("Reflect. Look at a sentence you have just corrected. Then finish: “Next time, I will check …” (what will you check, and how?)",
         [("says what to check next time", "next time|i will check|i'll check"), ("names a real point (has / have, is / are, the past participle …)", "has|have|is|are|participle|plural|irregular|ever|never")],
         "Next time, I will check if the subject is plural, so I choose are made, not is made.", words=8, sent=(1, 2), sk="Reflection", o="O2", d="M", reflect=True)

BANK = {
    "2.1": {"r": L1, "p": [P1, P2, P3, P4, P5, P6, P7, P16], "a": [P8, P9, P10, P11, P12, P13, P14], "m": [P17, P18, P19, P15]},
    "2.2": {"r": L2 + [S1], "p": [S2, S3, S4, S5, S6, S7, S8, S10], "a": [S9, S11, S12, S13, S14], "m": CHK + [REFL]},
}

# ------------------------------------------------------------------ Unit Test (Unit 2)
T25 = {"title": "Track 25 · Famous lives", "set": "You will hear short facts about six famous people.", "audio": "cup:ge5/track25", "lines": [],
       "pics": [{"e": "☎️", "t": "1"}, {"e": "🎨", "t": "2"}, {"e": "⛵🗺️", "t": "3"}, {"e": "🎼", "t": "4"}, {"e": "🔬", "t": "5"}, {"e": "💻📱", "t": "6"}]}
T16 = {"title": "Track 16 · Homes a hundred years ago", "set": "A speaker describes English homes a hundred years ago.", "audio": "cup:ge5/track16", "lines": [],
       "pics": [{"e": "🏠🕯️", "t": "A home 100 years ago"}, {"e": "🔥🍲", "t": "The kitchen"}, {"e": "👕🧺", "t": "Wash day"}]}
LA1 = [F("Where was Alexander Graham Bell born? Type the city.", "Edinburgh", "", "He was born in Edinburgh, Scotland.", sk=LI),
       F("In which year did Bell send the first message over a telephone?", "1876", "", "In 1876, he sent the first message over a telephone.", sk=LI),
       MC("When did Frida Kahlo start painting?", "after she was hurt in a bus accident", ["when she was at art school in Paris", "after she met a famous painter"], reason="She started painting after she was hurt in a bus accident."),
       C("Complete the summary. (2 marks)", "Marie Curie was born in {0}, Poland. In 1903 she became the first woman to win the Nobel Prize for {1}.", ["Warsaw", "Physics"], "", "Warsaw / Physics", sk=LI)]
LB1 = [MC("What was Bell's job before he became an inventor, like his father?", "a teacher", ["a doctor", "a sailor"], reason="Like his father, Bell was a teacher."),
       F("Which country was Bach born in?", "Germany", "", "He was born in Germany in 1685.", sk=LI),
       MC("What was Captain Cook famous for?", "his navigating and map-making", ["his paintings", "his music"], reason="He was famous for his navigating and map making skills."),
       C("Complete the summary. (2 marks)", "Steve Jobs was a co-founder of {0} Computers. Its inventions included the iPod, the iPhone and the {1}.", ["Apple", "iPad"], "", "Apple / iPad", sk=LI)]
LA2 = [MC("Why did people cook on stoves powered by oil or wood?", "There was no electricity.", ["Food tasted better.", "Electricity was too expensive."], reason="There was no electricity, so people cooked on stoves powered by oil or wood."),
       F("There weren't any machines to wash the pots and pans. Which machines? Type one word.", "dishwashers|dishwasher", "", "There weren't any dishwashers.", sk=LI),
       MC("How did people wash their clothes?", "by hand", ["in the river", "at a laundry shop"], reason="People washed clothes by hand."),
       C("Complete the summary. (2 marks)", "There were no {0} and no mobile phones. Some homes had irons to {1} clothes.", ["televisions|television|TVs|TV", "press|iron"], "", "televisions / press", sk=LI)]
LB2 = [F("How many years ago does the speaker talk about? Type a number.", "100|a hundred|one hundred", "", "A hundred years ago …", sk=LI),
       MC("Which machine for heating food quickly was missing?", "a microwave", ["a fridge", "a kettle"], reason="or microwaves to heat food quickly"),
       MC("What does the speaker say about life then?", "It was much more difficult than it is today.", ["It was easier than it is today.", "It was the same as today."], reason="life was much more difficult than it is today"),
       C("Complete the summary. (2 marks)", "Stoves were powered by {0} or {1}, and clothes were washed by hand.", ["oil|wood", "wood|oil"], "", "oil / wood", sk=LI)]

TXA = """The Museum of Small Things
On Planet Gizmo there is a museum where every invention is smaller than a hand. Kai and Mira visited it on their way to the Star Treasure.
'People have invented some amazing things,' said Astro, who has visited the museum fifty times. 'But the best inventions are often the simplest.'
In the first room there was a paper clip. A sign said: Paper clips are made from one piece of wire. Millions are used every day.
In the second room there was a zip. Mira had never thought about zips before. 'They are used on coats, bags and even tents,' she read. 'The first zips were invented over a hundred years ago.'
The last room was empty except for a tiny glass box. Inside it was a seed.
'That isn't an invention,' said Kai.
'No,' said Astro. 'But every pencil, every paper clip and every museum has started with an idea as small as this. Look after your ideas.'
Kai wrote that in his notebook. He has kept it ever since."""
TXB = """Chef Bolt
Bolt is a robot who has worked on Station Nova for twenty years. He cleans the corridors, fixes the lights and answers the radio. But he has never cooked a meal.
One day the cook fell ill. 'Bolt can make dinner,' said Mira. Everybody laughed.
Bolt studied the station's recipe book all afternoon. He learned that bread is made from flour, water and yeast, and that soup is cooked slowly. He found out that pancakes are flipped in the air – that was his favourite part.
At six o'clock, forty hungry travellers sat down. The soup was hot and the bread was soft. Then Bolt brought out the pancakes. He flipped the last one so high that it stuck to the ceiling.
Nobody laughed at Bolt now – except Bolt. 'I have learned something new today,' he said. 'Pancakes are cooked in a pan, not on the ceiling.'
Since that day, the travellers have asked for Bolt's pancakes every Sunday."""
RA = [MC("What is special about the museum on Planet Gizmo?", "Every invention is smaller than a hand.", ["It is the oldest museum in the galaxy.", "It only shows robots."], reason="every invention is smaller than a hand"),
      F("How many times has Astro visited the museum? Type a number.", "50|fifty", "", "who has visited the museum fifty times", sk=RD),
      F("What are paper clips made from? Type: one piece of ___.", "wire", "", "Paper clips are made from one piece of wire.", sk=RD),
      MC("Where are zips used, according to the sign?", "on coats, bags and tents", ["on doors and windows", "on shoes only"], reason="They are used on coats, bags and even tents."),
      F("What was inside the glass box? Type one word.", "seed|a seed", "", "Inside it was a seed.", sk=RD),
      MC("What does Astro think about the best inventions?", "They are often the simplest.", ["They are always the newest.", "They are the most expensive."], reason="the best inventions are often the simplest"),
      C("Evidence (2 marks): had Mira thought about zips before her visit? Type yes or no, then copy the words that show it.", EV,
        ["no", "/(had never thought about zips before|never thought about zips)/i || Mira had never thought about zips before."], "", "no – “Mira had never thought about zips before.”", sk=RD),
      C("Evidence (2 marks): did Astro's words matter to Kai? Type yes or no, then copy the words that show it.", EV,
        ["yes", "/(wrote that in his notebook|has kept it ever since)/i || He has kept it ever since."], "", "yes – “Kai wrote that in his notebook. He has kept it ever since.”", sk=RD)]
RB = [MC("How long has Bolt worked on Station Nova?", "for twenty years", ["for two years", "since last Sunday"], reason="who has worked on Station Nova for twenty years"),
      MC("Which job had Bolt never done before?", "cooking a meal", ["fixing the lights", "answering the radio"], reason="But he has never cooked a meal."),
      F("Why did Bolt make dinner? Complete: the cook ___ ill.", "fell|was|got|became", "", "One day the cook fell ill.", sk=RD),
      F("What is bread made from? Type: flour, water and ___.", "yeast", "", "bread is made from flour, water and yeast", sk=RD),
      F("How many travellers sat down for dinner? Type a number.", "40|forty", "", "forty hungry travellers sat down", sk=RD),
      MC("What happened to the last pancake?", "It stuck to the ceiling.", ["It fell on the floor.", "Astro ate it."], reason="He flipped the last one so high that it stuck to the ceiling."),
      C("Evidence (2 marks): at first, did people believe Bolt could cook? Type yes or no, then copy the words that show it.", EV, ["no", "/everybody laughed/i || Everybody laughed."], "", "no – “Everybody laughed.”", sk=RD),
      C("Evidence (2 marks): was Bolt's dinner a success? Type yes or no, then copy the words that show it.", EV,
        ["yes", "/(have asked for bolt['’]s pancakes every sunday|the soup was hot and the bread was soft|nobody laughed at bolt now)/i || the travellers have asked for Bolt's pancakes every Sunday"], "",
        "yes – “the travellers have asked for Bolt's pancakes every Sunday”.", sk=RD)]

GA = [F("Use of English: Phones ___ (change) a lot since 2000.", "have changed", "", "have changed", sk=PP),
      F("Use of English: Have you ___ used a robot vacuum?", "ever", "", "ever in questions", sk=PP),
      F("Use of English: My grandad ___ (never / send) an email.", "has never sent", "", "has never sent", sk=PP),
      F("Use of English: Kai ___ (build) a model rocket.", "has built", "", "has built", sk=PP),
      F("Use of English: Type the whole sentence correctly: “We has made a solar oven.”", "We have made a solar oven", "", "we → have", sk=PP),
      F("Use of English: Glass ___ (make) from sand.", "is made", "", "is made", sk=PS, o="O2"),
      F("Use of English: These toys ___ (sell) all over the world.", "are sold", "", "are sold", sk=PS, o="O2"),
      MC("Use of English: Which sentence is in the passive?", "Tea is grown in India.", ["India grows tea.", "They grow tea in India."], o="O2", reason="is + past participle"),
      F("Use of English: Rewrite in the passive: “People use computers in every office.” → Computers …", "Computers are used in every office", "", "are used", sk=PS, o="O2"),
      C("Use of English: complete the fact.", "Chocolate {0} (make) from cocoa beans, which {1} (grow) in hot countries.", ["is made", "are grown"], "", "is made / are grown", sk=PS, o="O2")]
GB = [F("Use of English: Computers ___ (get) much faster.", "have got|have become", "", "have got", sk=PP),
      F("Use of English: I have ___ seen a hologram. (not at any time)", "never", "", "never", sk=PP),
      F("Use of English: Mira ___ (write) an app for the station.", "has written", "", "has written", sk=PP),
      F("Use of English: ___ you ever ___ (ride) a hoverboard? Type both missing words with a space.", "have ridden", "", "Have you ever ridden …?", sk=PP),
      F("Use of English: Type the whole sentence correctly: “Astro have visited forty planets.”", "Astro has visited forty planets", "", "Astro → has", sk=PP),
      F("Use of English: Paper ___ (make) from wood.", "is made", "", "is made", sk=PS, o="O2"),
      F("Use of English: Bikes ___ (use) by millions of people.", "are used", "", "are used", sk=PS, o="O2"),
      MC("Use of English: Which sentence is in the passive?", "The robots are tested every day.", ["Astro tests the robots every day.", "The robots test the rocket every day."], o="O2", reason="are + past participle"),
      F("Use of English: Rewrite in the passive: “They speak Spanish in Mexico.” → Spanish …", "Spanish is spoken in Mexico", "", "is spoken", sk=PS, o="O2"),
      C("Use of English: complete the fact.", "Rice {0} (grow) in wet fields. Then it {1} (cook) in water.", ["is grown", "is cooked"], "", "is grown / is cooked", sk=PS, o="O2")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE question to ask a friend about an invention or gadget. Use Have you ever … + past participle.",
            [("a question that starts with Have you ever", "^\\s*have\\s+you\\s+ever\\b"), ("a correct past participle after ever", "\\bever\\s+(used|tried|seen|ridden|flown|played|made|built|eaten|had|been|watched|driven|written|taken)\\b")],
            "Have you ever used a 3D printer?", words=5, sent=(1, 1), hint=HP)
    q28 = W("Q28 (2 marks). Write two sentences about how something is made or used. Use the passive (is / are + past participle).",
            [("one sentence with is / are + past participle", "\\b(is|are)\\s+\\w+(ed|en|wn|ade|ught|ilt|ung|own)\\b"), ("a second passive sentence", "\\b(is|are)\\s+\\w+(ed|en|wn|ade|ught|ilt|ung|own)\\b[^.!?]*[.!?].*\\b(is|are)\\s+\\w+(ed|en|wn|ade|ught|ilt|ung|own)\\b")],
            "Bottles are made from glass or plastic. Old bottles are collected and recycled.", words=12, sent=(2, 2), o="O2", hint=HP)
    q29 = W("Q29 (6 marks). Write about an invention that has changed our lives (70–90 words). Give it a title. Say what it is, how it is used and how life has changed.",
            [("Content: names the invention and says how it is used", "used|use|helps|lets|for"), ("Content: says how life has changed (before / now)", "before|now|today|in the past|years ago|changed|easier|faster"),
             ("Organisation: has a title and a clear beginning, middle and end", "\\n|title|^\\s*[A-Z][^.!?\\n]{2,40}\\n"), ("Organisation: links ideas (first, also, but, so, in the past, today, finally)", "\\b(also|but|so|however|in the past|today|nowadays|finally|first)\\b"),
             ("Language: present perfect (have / has + past participle)", "\\b(have|has|[’']ve|[’']s)\\s+(never\\s+|always\\s+|really\\s+|completely\\s+)?\\w+(ed|en|wn|un|ught|ade|ot|one|een)\\b"), ("Language: the passive (is / are + past participle)", "\\b(is|are)\\s+\\w+(ed|en|wn|ade|ught|ilt|ung|own)\\b")],
            "The Washing Machine\nThe washing machine has changed family life more than any other machine. A hundred years ago, clothes were washed by hand, and it took a whole day. Today, clothes are put in the machine, water is added and the machine does the hard work. My mum says this invention has given her free time. Washing machines are used in almost every home now, so I think it is the best invention ever.",
            words=60, sent=(5, 10), hint="Plan: which invention? How is it used? How has life changed? Then check have / has and is / are + past participle.")
    return [q27, q28, q29]


TESTS = {2: (paper((T25, LA1), (T16, LA2), TXA, RA, GA, writing_set()), paper((T25, LB1), (T16, LB2), TXB, RB, GB, writing_set()))}
