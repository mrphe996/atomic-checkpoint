# -*- coding: utf-8 -*-
"""Camday ESL Stage 7 · Unit 9 The digital world: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE7 recordings (Tracks 67–75); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

RS, TE, QP, MV, CD = "Reported speech", "Talking about technology", "Indefinite and quantifying pronouns", "Multi-word verbs", "Zero and first conditional with unless"
NC, PR, NF = "Words for natural conversation", "Writing a presentation", "A conversational non-fiction style"

# ================================================================== 9.1 reported speech (Track 67 + repeat Track 68)
T67 = L("Track 67 · Life in the digital age", "A radio presenter interviews Professor Anderson about digital communication and young people.", "cup:ge7/track67",
        [{"e": "📻", "t": "Radio"}, {"e": "🎓", "t": "The professor"}, {"e": "📱", "t": "Phones"}])
L91 = lis([MC("Listen to Track 67. What is the professor talking about?", "how digital communication affects young people", ["how to build a phone", "the history of radio"], o="O1", skill=LI, reason="the effect that digital communication has on children and young people"),
           MC("Listen again. Why don't young people have to go to libraries?", "they can find information on their phones", ["libraries are closed", "books are too heavy"], o="O1", skill=LI, reason="They can find out anything they need to know by simply using the search facility on their phone."),
           MC("Listen again. Why is digital communication not always meaningful?", "messages and emojis are not real conversation", ["phones are too expensive", "the internet is slow"], o="O1", skill=LI, reason="communication should be so much more than an exchange of messages and emojis"),
           MC("Listen again. What happens when students copy information from the internet?", "they don't understand or remember it", ["they get better marks", "they learn it faster"], o="O1", skill=LI, reason="use it in their work without understanding it. And they don't remember it."),
           MC("Listen again. Why do young people find essays difficult?", "they mostly write short notes", ["they never write anything", "they don't have computers"], o="O1", skill=LI, reason="they're mostly writing short notes, not complete sentences")], T67)
LR91 = REP("Track 68: listeners give their opinions. Listen, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge7/track68-1", "People spend too much time looking at their phones.", "Report it: He said that people ___ too much time looking at their phones. Type one word.", "spent", "s…", "spend → spent", ("📱", "Phones")),
            seg("cup:ge7/track68-2", "It's so easy to keep in touch with friends.", "Report it: She said it ___ so easy to keep in touch with friends. Type one word.", "was", "w…", "is → was", ("🤝", "Friends")),
            seg("cup:ge7/track68-3", "There's so much music you can download.", "Report it: He said there was so much music you ___ download. Type one word.", "could", "c…", "can → could", ("🎵", "Music")),
            seg("cup:ge7/track68-4", "I find voice recognition really useful.", "What does she find really useful? Voice ___. Type one word.", "recognition", "r…", "voice recognition", ("🎙️", "Voice")),
            seg("cup:ge7/track68-5", "I don't think it's fair to download music for free.", "Report it: He said he didn't think it ___ fair. Type one word.", "was", "w…", "is → was", ("⚖️", "Fair?"))], o="O1")
P91 = [F("Example: 'I love this app.' → She said she loved that app.\nNow you: 'We can video call.' → They said they ___ video call.", "could", "", "can → could", (("can", "In reported speech, can usually becomes could."),), sk=RS),
       F("'I will upload the photos.' → He said he ___ upload the photos.", "would", "", "will → would", sk=RS),
       F("'Do you use Wi-Fi?' → She asked me ___ I used Wi-Fi.", "if|whether", "", "yes / no question → if", sk=RS),
       F("'What do you mean?' → He asked her what she ___.", "meant", "", "no did; mean → meant", sk=RS),
       F("'Please stay.' → She asked him ___ stay.", "to", "", "asked + person + to", sk=RS),
       F("'I'm tired.' → Lan said she ___ tired.", "was", "", "am → was", sk=RS),
       F("Type the words: stay in contact with someone. (three words)", "keep in touch", "k… i… t…", "keep in touch", sk="Vocabulary"),
       # Practice
       F("'My friend sends a lot of emojis.' → Minh said his friend ___ a lot of emojis.", "sent", "", "sends → sent", sk=RS),
       F("'Where do you live?' → She asked me where I ___.", "lived", "", "live → lived", sk=RS),
       F("'Please call me.' → He asked me ___ ___ him. (two words)", "to call", "", "asked + me + to call", sk=RS),
       F("Find the mistake. Type the whole sentence correctly: “She asked me where did I live.”", "She asked me where I lived", "", "no did; normal word order", sk=RS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He said he can swim.”", "He said he could swim", "", "can → could", sk=RS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She asked me that I liked music.”", "She asked me if I liked music|She asked me whether I liked music", "", "yes / no question → if", sk=RS, d="H"),
       F("Type the word: a small picture you use in a message.", "emoji|an emoji", "e…", "emoji", sk="Vocabulary"),
       F("Type the word: copy something from the internet to your device.", "download", "d…", "download", sk="Vocabulary"),
       C("Report the conversation.", "Bao: 'I use my phone every day.' → Bao said he {0} his phone every day. Linh: 'Can you help me?' → Linh asked me if I {1} help her. Mum: 'Turn off the TV.' → Mum told me {2} turn off the TV. Dad: 'What are you doing?' → Dad asked what I {3} doing.",
         ["used", "could", "to", "was"], "reported speech", "used / could / to / was", sk=RS, d="H"),
       F("Practice: 'I have a new laptop.' → She said she ___ a new laptop.", "had", "", "have → had", sk=RS),
       # Advanced
       F("Report this: Ms Hanh: 'Real friends spend time together.' Start: Ms Hanh said that …", "/^ms hanh said (that )?real friends spent time together\\.?$/i", "Ms Hanh said that …", "Ms Hanh said that real friends spent time together.", sk=RS, d="H",
         ans="Ms Hanh said that real friends spent time together"),
       F("Report this question: Linh: 'Do you play games on your phone?' Start: Linh asked me …", "/^linh asked me (if|whether) i played games on my phone\\.?$/i", "Linh asked me if …", "Linh asked me if I played games on my phone.", sk=RS, d="H",
         ans="Linh asked me if I played games on my phone"),
       W("Think of a conversation you had today. Write 3–4 sentences reporting what people said and asked. Use said, asked … if and asked … to.",
         [("reports a statement", "\\bsaid\\b"), ("reports a question or request", "\\basked\\b[\\s\\S]*\\b(if|whether|what|where|when|why|how|who|to)\\b")],
         "At breakfast, my mum asked me if I had done my homework. I said that I had finished it. Then my brother asked me to lend him my charger. I said he could borrow it after school.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: 'I can't find my phone.' → He said he ___ find his phone.", "couldn't|could not", "", "can't → couldn't", sk=RS),
       MC("Review: which sentence is correct?", "She asked me if I had Wi-Fi.", ["She asked me do I have Wi-Fi.", "She asked me that I had Wi-Fi."], o="O1", skill=RS, reason="asked + if + normal word order."),
       ]
BANK_91 = {"r": L91[:2] + P91[0:5], "p": L91[2:] + [LR91] + P91[5:15], "a": P91[15:18], "m": P91[18:]}

# ================================================================== 9.2 a café with a difference (light, reading)
P92 = [F("The robot has a ___ camera. (part of the machine)", "built-in", "", "built-in", sk=TE), F("The robots ___ every night. (charge, passive)", "are charged", "", "are charged", sk=TE),
       F("If a robot ___, a person fixes it. (stop working correctly)", "malfunctions", "", "malfunctions", sk=TE), F("Type the word: a robot that looks like a person.", "humanoid|a humanoid", "h…", "humanoid", sk="Vocabulary"),
       MC("Which sentence reports what the manager said correctly?", "He said the café was very busy.", ["He said the café is being very busy.", "He said that is the café very busy."], o="O2", skill=RS, reason="is → was."),
       MC("Why might facial recognition be useful for a robot waiter?", "it can greet regular customers by name", ["it can cook faster", "it can charge itself"], o="O2", skill=TE, reason="it greets them by name"),
       F("Find the mistake. Type the whole sentence correctly: “The robots is charged every night.”", "The robots are charged every night", "", "robots → are", sk=TE, d="H"),
       F("Write one sentence about a job you think a robot could do in the future.", "/\\b(robot|robots)\\b[\\s\\S]*\\b(could|can|will|might)\\b/i", "Robots could …", "Robots could clean the classrooms after school.", sk=TE, d="H",
         ans="Robots could clean the classrooms after school")]
BANK_92 = {"r": P92[:7], "p": P92[7:]}

# ================================================================== 9.3 indefinite and quantifying pronouns (Track 70)
T70 = L("Track 70 · The survey results", "Kyle and Zeena read out the survey results for their year group.", "cup:ge7/track70",
        [{"e": "📋", "t": "Survey"}, {"e": "💻", "t": "Devices"}, {"e": "📊", "t": "Results"}])
L93 = lis([MC("Listen to Track 70. How many students have got a desktop computer?", "nobody", ["a few", "almost all"], o="O3", skill=QP, reason="zero percent … So nobody has got a desktop computer."),
           F("Listen again. What percentage have got a mobile phone? Type a number.", "95|95%|ninety-five", "", "95 percent so that's almost all", sk=LI),
           MC("Listen again. How does Zeena describe 5% with an e-reader?", "hardly anyone", ["several", "half"], o="O3", skill=QP, reason="e An e-reader, only 5 percent. Hardly anyone."),
           MC("Listen again. How many have a games console?", "quite a few", ["nobody", "everyone"], o="O3", skill=QP, reason="65 percent – quite a few"),
           MC("Listen again. Which device has everyone got?", "a television", ["a tablet", "a smartwatch"], o="O3", skill=QP, reason="h A television – 100 percent. That's everyone.")], T70)
P93 = [F("Example: 100% → Everyone has a television.\nNow you: 0% → ___ has a desktop computer.", "Nobody|No one", "", "0% = nobody", sk=QP),
       F("Everyone ___ a mobile phone. (have)", "has", "", "everyone + singular verb", (("have", "Everyone takes a singular verb: has."),), sk=QP),
       F("Not many ___ a smartwatch. (have)", "have", "", "not many + plural verb", sk=QP),
       F("95% is almost ___.", "all", "", "almost all", sk=QP),
       F("5% is hardly ___.", "anyone", "", "hardly anyone", sk=QP),
       F("50% is ___.", "half", "", "half", sk=QP),
       F("Type the word: a set of questions you ask many people.", "survey|a survey", "s…", "survey", sk="Vocabulary"),
       # Practice
       F("Nobody in my class ___ an e-reader. (have)", "has", "", "nobody + singular verb", sk=QP),
       F("65%: Quite a ___ have a games console.", "few", "", "quite a few", sk=QP),
       F("40%: ___ have a tablet. (starts with s)", "Several", "", "several", sk=QP),
       F("Find the mistake. Type the whole sentence correctly: “Everyone have a phone.”", "Everyone has a phone", "", "everyone + has", sk=QP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Nobody don't have a desktop computer.”", "Nobody has a desktop computer", "", "nobody + positive verb", sk=QP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Hardly nobody has an e-reader.”", "Hardly anyone has an e-reader", "", "hardly anyone", sk=QP, d="H"),
       F("Type the words: a machine for playing video games. (two words)", "games console|a games console", "g… c…", "games console", sk="Vocabulary"),
       F("Type the word: worried and nervous.", "anxious", "a…", "anxious", sk="Vocabulary"),
       F("Type the words: together in the same place. (three words)", "face to face", "f… t… f…", "face to face", sk="Vocabulary"),
       C("Complete the survey report.", "{0} has a television (100%). {1} all have a mobile phone (95%). Quite a {2} have a games console (65%). {3} has a desktop computer (0%).",
         ["Everyone", "Almost", "few", "Nobody|No one"], "survey pronouns", "Everyone / Almost / few / Nobody", sk=QP, d="H"),
       # Advanced
       F("Write one sentence about your class with 'Not many'.", "/\\bnot many\\b[\\s\\S]*\\b(have|use|like|play|read|watch|go|own|walk|eat|are)\\b/i", "Not many …", "Not many students in my class have a smartwatch.", sk=QP, d="H",
         ans="Not many students in my class have a smartwatch"),
       F("Write one sentence about your family with 'Everyone'.", "/\\beveryone\\b[\\s\\S]*\\b(has|uses|likes|plays|reads|watches|is|loves|eats|goes)\\b/i", "Everyone in my family …", "Everyone in my family has a mobile phone.", sk=QP, d="H",
         ans="Everyone in my family has a mobile phone"),
       W("Do a mini survey of your family or friends (or invent the results). Write 3–4 sentences reporting the results with at least three of: everyone, almost all, a lot, quite a few, half, several, a few, not many, hardly anyone, nobody.",
         [("uses three survey pronouns", "(\\b(everyone|almost all|a lot|quite a few|half|several|a few|not many|hardly anyone|nobody|no one)\\b[\\s\\S]*){3}"), ("talks about devices or habits", "phone|tablet|laptop|computer|television|tv|console|watch|game|online|app")],
         "I asked ten friends about their devices. Everyone has a mobile phone, and almost all of them use it every day. Quite a few have a games console, but nobody has a smartwatch.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: 100%: ___ has a television.", "Everyone|Everybody", "", "everyone", sk=QP),
       F("Review: Not many students ___ an e-reader. (have)", "have", "", "not many + plural verb", sk=QP),
       MC("Review: which sentence is correct?", "Hardly anyone has an e-reader.", ["Hardly anyone have an e-reader.", "Hardly nobody has an e-reader."], o="O3", skill=QP, reason="hardly anyone + singular verb."),
       ]
BANK_93 = {"r": L93[:2] + P93[0:5], "p": L93[2:] + P93[5:16], "a": P93[16:19], "m": P93[19:]}

# ================================================================== 9.4 multi-word verbs (Track 71)
T71 = L("Track 71 · Using a computer", "You will hear instructions for using a computer to find information.", "cup:ge7/track71",
        [{"e": "💻", "t": "Computer"}, {"e": "🔐", "t": "Password"}, {"e": "🔍", "t": "Zoom"}])
L94 = lis([MC("Listen to Track 71. What are the instructions for?", "using a computer to find information", ["making a phone call", "taking a photo"], o="O4", skill=LI, reason="if you want to search for information, click on the internet icon"),
           MC("Listen again. What do you do after the screen opens?", "type in your password", ["switch off the computer", "zoom in"], o="O4", skill=MV, reason="a screen will open with a request for your password. Type in your password to log in."),
           MC("Listen again. Which website should you choose?", "the one that looks the most relevant", ["the first one", "the shortest one"], o="O4", skill=LI, reason="Select the one that looks the most relevant."),
           MC("Listen again. How do you see the detail of a webpage more clearly?", "select 'Zoom in'", ["scroll down", "shut down"], o="O4", skill=MV, reason="select 'Zoom in' from the drop-down menu"),
           MC("Listen again. How do you close the window?", "click on the red button", ["hold down the on/off button", "type in key words"], o="O4", skill=MV, reason="click on the red button to close the window")], T71)
P94 = [F("Example: Switch on the computer.\nNow you: Type ___ your password.", "in", "", "type in", sk=MV),
       F("Scroll ___ to the bottom of the page.", "down", "", "scroll down", sk=MV),
       F("Zoom in ___ the top corner of the photo.", "on", "", "zoom in on", sk=MV),
       F("Hold ___ the on/off button for three seconds.", "down", "", "hold down", sk=MV),
       F("Click ___ the red button to close the window.", "on", "", "click on", sk=MV),
       F("When you've finished, ___ down the computer.", "shut", "", "shut down", sk=MV),
       F("Type the words: start a machine. (two words)", "switch on|turn on", "s… o…", "switch on", sk="Vocabulary"),
       # Practice
       F("___ in to the website with your username.", "Log", "", "log in", sk=MV),
       F("To get the euro symbol, hold ___ the Alt key and press 2.", "down", "", "hold down", sk=MV),
       F("Please switch ___ your phones before the test. (stop)", "off", "", "switch off", sk=MV),
       F("Find the mistake. Type the whole sentence correctly: “Type on your password.”", "Type in your password", "", "type in", sk=MV, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Zoom in at the photo.”", "Zoom in on the photo", "", "zoom in on", sk=MV, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Scroll under to the bottom.”", "Scroll down to the bottom", "", "scroll down", sk=MV, d="H"),
       F("Type the word: a small picture on a screen that you click to open an app.", "icon|an icon", "i…", "icon", sk="Vocabulary"),
       F("Type the words: keep pressing a button. (two words)", "hold down", "h… d…", "hold down", sk="Vocabulary"),
       C("Complete the instructions.", "First, switch {0} the laptop. Then type {1} your password. Click {2} the internet icon and scroll {3} to find the website.",
         ["on", "in", "on", "down"], "multi-word verbs", "on / in / on / down", sk=MV, d="H"),
       F("Practice: To make the picture bigger, zoom ___.", "in", "", "zoom in", sk=MV),
       # Advanced
       F("Write one instruction for logging in to a website. Use 'type in'.", "/\\btype in\\b/i", "Type in …", "Type in your username and password.", sk=MV, d="H", ans="Type in your username and password"),
       F("Write one instruction with 'First' and one multi-word verb.", "/^first,?\\s[\\s\\S]*\\b(switch on|turn on|log in|type in|click on|scroll down|scroll up|zoom in|hold down|shut down|switch off)\\b/i", "First, …", "First, switch on your phone.", sk=MV, d="H",
         ans="First, switch on your phone"),
       W("Write instructions (4–5 steps) for taking a photo with a phone and sending it to a friend. Use sequence words and at least three multi-word verbs.",
         [("uses sequence words", "\\b(first|then|next|after that|finally|when)\\b"), ("uses three multi-word verbs", "(\\b(switch on|turn on|log in|type in|click on|scroll down|scroll up|zoom in|hold down|shut down|switch off|press down|pick up|look for|send off)\\b[\\s\\S]*){3}")],
         "First, switch on your phone and open the camera app. Then zoom in on your subject and press the white button. Next, click on the photo and scroll down to 'Share'. Finally, choose your friend's name and touch 'Send'.",
         words=30, sent=(3, 6), sk="Writing", d="VH"),
       F("Review: Please ___ off your computer at the end of the day.", "switch|turn", "", "switch off", sk=MV),
       F("Review: Click ___ the link at the top of the page.", "on", "", "click on", sk=MV),
       MC("Review: which instruction is correct?", "Hold down the button for three seconds.", ["Hold on down the button for three seconds.", "Hold in the button down three seconds."], o="O4", skill=MV, reason="hold down."),
       ]
BANK_94 = {"r": L94[:2] + P94[0:5], "p": L94[2:] + P94[5:16], "a": P94[16:19], "m": P94[19:]}

# ================================================================== 9.5 zero and first conditional with unless
P95 = [F("Example: If plants don't get light, they die.\nNow you: If you heat water to 100°C, it ___. (boil)", "boils", "", "always true → present", sk=CD),
       F("If the drone ___ a problem, it will send a message. (find)", "finds", "", "if + present", (("will find", "After if, use the present, not will."),), sk=CD),
       F("If it rains tomorrow, we ___ need to water the crops. (not)", "won't|will not", "", "won't + verb", sk=CD),
       F("___ we act now, we won't have enough food. (if not)", "Unless", "", "unless = if not", sk=CD),
       F("Unless you ___ the seeds, they won't grow. (water)", "water", "", "unless + positive verb", sk=CD),
       F("If farmers use drones, they ___ save time.", "will|'ll", "", "will + verb", sk=CD),
       F("Plants won't grow ___ they get enough water. (if not)", "unless", "", "unless", sk=CD),
       # Practice
       F("If you ___ ice, it melts. (heat)", "heat", "", "zero conditional", sk=CD),
       F("If we ___ more trees, the air will be cleaner. (plant)", "plant", "", "if + present", sk=CD),
       F("Unless you hurry, you ___ miss the bus.", "will|'ll", "", "will + verb", sk=CD),
       F("Find the mistake. Type the whole sentence correctly: “If it will rain, the sensors will tell us.”", "If it rains, the sensors will tell us", "", "if + present", sk=CD, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Unless you don't water the plants, they will die.”", "Unless you water the plants, they will die|If you don't water the plants, they will die", "", "unless = if not (no don't)", sk=CD, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “If you mix red and blue, you will got purple.”", "If you mix red and blue, you get purple|If you mix red and blue, you will get purple", "", "always true → present", sk=CD, d="H"),
       F("Type the word: collect crops when they are ready.", "harvest", "h…", "harvest", sk="Vocabulary"),
       F("Type the word: a small flying machine with no pilot.", "drone|a drone", "d…", "drone", sk="Vocabulary"),
       C("Complete the text.", "If you {0} (grow) lettuce in a field, you get three harvests a year. If farmers {1} (use) drones, they will save water. {2} the soil is dry, the sensors don't switch on. If we eat more insects, we {3} (need) fewer cows.",
         ["grow", "use", "Unless", "will need|'ll need"], "conditionals", "grow / use / Unless / will need", sk=CD, d="H"),
       F("Practice: If you don't sleep, you ___ tired. (feel)", "feel|will feel|'ll feel", "", "feel / will feel", sk=CD),
       F("Practice: ___ you charge your phone, it will stop working. (if not)", "Unless", "", "Unless", sk=CD),
       # Advanced
       F("Rewrite with unless: 'If you don't charge your phone, you won't be able to call me.' Start: Unless …", "/^unless you charge your phone,? you won'?t be able to call me\\.?$/i", "Unless you charge …", "Unless you charge your phone, you won't be able to call me.", sk=CD, d="H",
         ans="Unless you charge your phone, you won't be able to call me"),
       F("Finish the sentence: If I finish my homework early, …", "/^if i finish my homework early,?\\s+\\S+[\\s\\S]*\\b(will|'ll|won't)\\b/i", "If I finish my homework early, I'll …", "If I finish my homework early, I'll play football with my friends.", sk=CD, d="H",
         ans="If I finish my homework early, I'll play football with my friends"),
       W("How can technology help farmers in your country? Write 3–4 sentences with if, unless and will.",
         [("uses if + present", "\\bif\\b[^.!?]*\\b(use|uses|grow|grows|have|has|get|gets|plant|plants|is|are|find|finds)\\b"), ("uses unless", "\\bunless\\b"), ("uses will or won't", "\\b(will|won't|'ll)\\b")],
         "If farmers use drones, they will save a lot of time. Sensors can measure the water in the soil. Unless the soil is dry, the water won't switch on. If we use these ideas, we will grow more food with less water.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: If you heat water to 100°C, it ___. (boil)", "boils", "", "boils", sk=CD),
       F("Review: Unless you ___, you'll be late. (hurry)", "hurry", "", "unless + present", sk=CD),
       MC("Review: which sentence is correct?", "Unless we save water, we won't have enough.", ["Unless we don't save water, we won't have enough.", "Unless we will save water, we won't have enough."], o="O5", skill=CD, reason="unless + positive present verb."),
       ]
P95 += [F("Practice: If the sensors ___ dry soil, they switch on the water. (find)", "find", "", "find", sk=CD), F("Practice: We won't go outside ___ it stops raining. (if not)", "unless", "", "unless", sk=CD)]
BANK_95 = {"r": P95[0:7], "p": P95[7:18] + P95[24:], "a": P95[18:21], "m": P95[21:24]}

# ================================================================== 9.6 doing without digital (Track 73, light)
T73 = L("Track 73 · Idris's challenge", "Idris talks about a challenge his school set: a week without phones and laptops.", "cup:ge7/track73",
        [{"e": "📵", "t": "No phone"}, {"e": "📺", "t": "A film"}, {"e": "⚽", "t": "Football"}])
L96 = lis([MC("Listen to Track 73. What was the challenge?", "a week without using his phone and laptop", ["a week without school", "running every day"], o="O6", skill=LI, reason="As soon as we turned off our devices … turn on my phone and laptop again."),
           MC("Listen again. How did Idris feel on the first evening?", "a bit lost", ["very happy", "angry"], o="O6", skill=NC, reason="I felt a bit lost."),
           MC("Listen again. What did Idris do on Wednesday evening instead of checking his news feeds?", "he watched a good film on TV", ["he played basketball", "he read a book"], o="O6", skill=LI, reason="instead of checking my news feeds … I watched a really good film on TV"),
           MC("Listen again. Where does Idris have family?", "in Canada", ["in Kenya", "in South Africa"], o="O6", skill=LI, reason="I wanted to talk to my family in Canada"),
           MC("Listen again. What did he learn from the challenge?", "he wasn't as dependent on his phone as he thought", ["he needs a new phone", "he hates football"], o="O6", skill=LI, reason="I learned that I wasn't as dependent on my phone and social media as I thought.")], T73)
P96 = [F("I felt ___ bit lost.", "a", "", "a bit", sk=NC), F("I played football ___ after school. (immediately)", "straight", "", "straight after", sk=NC),
       F("I ___ picked up a book! (surprising)", "even", "", "even", sk=NC),
       F("Type the word: something difficult that tests you.", "challenge|a challenge", "c…", "challenge", sk="Vocabulary"),
       F("Find the mistake. Type the whole sentence correctly: “It was a real good film.”", "It was a really good film", "", "really + adjective", sk=NC, d="H"),
       F("Write one sentence about your day with 'straight after'.", "/\\bstraight after\\b/i", "I … straight after …", "I did my homework straight after dinner.", sk=NC, d="H", ans="I did my homework straight after dinner"),
       W("Imagine you spent a weekend without any digital devices. Write 3–4 informal sentences about it. Use at least three of: a bit, really, quite, straight, even, just.",
         [("uses three conversational words", "(\\b(a bit|really|quite|straight|even|just)\\b[\\s\\S]*){3}"), ("talks about the challenge", "phone|screen|device|tablet|laptop|without|digital|tv")],
         "On Saturday morning, I felt a bit bored without my phone. I went to the park straight after breakfast and played football. In the evening, I even read a whole book! It was really good.",
         words=28, sent=(3, 6), sk="Writing", d="VH")]
BANK_96 = {"r": L96[:3] + P96[:4], "p": L96[3:] + P96[4:]}

# ================================================================== 9.7 presentation (light)
P97 = [F("A good presentation starts with a bold ___.", "statement", "", "an opening statement", sk=PR), F("The people listening to a talk are the ___.", "audience", "", "audience", sk=PR),
       F("___ example, I use a maths app every day.", "For", "", "For example", sk=PR), F("Type the word: facts and numbers.", "data", "d…", "data", sk="Vocabulary"),
       MC("What should the end of a presentation do?", "give a conclusion or say what we can do", ["ask the audience to leave", "give a new example"], o="O7", skill=PR, reason="Give a conclusion."),
       MC("Which is the best opening for a presentation about phones?", "There are more phones in the world than people!", ["My presentation is about phones.", "Phones are things."], o="O7", skill=PR, reason="a bold statement catches attention"),
       F("Find the mistake. Type the whole sentence correctly: “A survey of 200 students find that 60% use a tablet.”", "A survey of 200 students found that 60% use a tablet", "", "found (past)", sk=PR, d="H"),
       F("Write a bold opening statement or question for a presentation about video games.", "/[?!]|\\b(did you know|imagine|every|more than|most)\\b/i", "Did you know …?", "Did you know that more than half of all teenagers play video games every day?", sk=PR, d="H",
         ans="Did you know that more than half of all teenagers play video games every day?")]
BANK_97 = {"r": P97[:7], "p": P97[7:]}

# ================================================================== 9.9 non-fiction (Track 75, light)
T75 = L("Track 75 · A very old banknote", "You will hear a writer describe an old object from China for a radio programme.", "cup:ge7/track75",
        [{"e": "📜", "t": "Paper"}, {"e": "🐉", "t": "Dragons"}, {"e": "🇨🇳", "t": "China"}])
L99 = lis([MC("Listen to Track 75. What object does the writer describe?", "an old piece of paper money", ["a painting of dragons", "a Chinese book"], o="O9", skill=LI, reason="this note doesn't look at all like modern paper money"),
           MC("Listen again. How old is the note?", "about 600 years old", ["about 60 years old", "about 6,000 years old"], o="O9", skill=LI, reason="it's around 600 years old"),
           MC("Listen again. What is around the border of the note?", "dragons", ["flowers", "coins"], o="O9", skill=LI, reason="a decorative border of dragons all round the sheet")], T75)
P99 = [F("Can you ___ paying for lunch with a stone?", "imagine", "", "Can you imagine …?", sk=NF), F("Some stones are as heavy ___ a small car.", "as", "", "as … as", sk=NF),
       F("Nobody ___ moved the stone! (surprising)", "even", "", "even", sk=NF), F("Type the word: the money used in a country.", "currency|a currency", "c…", "currency", sk="Vocabulary"),
       W("Describe a banknote or coin from your country in 3–4 sentences, in a friendly, conversational style. Ask the reader a question and make a comparison.",
         [("asks the reader a question", "\\?"), ("makes a comparison", "\\b(as \\w+ as|\\w+er than|more \\w+ than|like a|like the)\\b"), ("describes the money", "note|coin|colour|color|picture|green|blue|red|paper|plastic|metal|size|small|big")],
         "Have you ever looked closely at a 500,000 dong note? It's bright blue and it's made of plastic, so it's much stronger than paper. On one side, there's a picture of Ho Chi Minh. On the other, you can see his home village – it's even got tiny trees!",
         words=30, sent=(3, 6), sk="Writing", d="VH")]
BANK_99 = {"r": L99 + P99[:4], "p": P99[4:]}

BANK = {"9.1": BANK_91, "9.2": BANK_92, "9.3": BANK_93, "9.4": BANK_94, "9.5": BANK_95, "9.6": BANK_96, "9.7": BANK_97, "9.9": BANK_99}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 7, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "9.1": R("School blog", "Read about a class discussion and notice reported speech.", "Lesson 9.1 (LB pp. 196–197)", "A class asks their teacher about phones and friendship.",
             [["friendship", "being friends"], ["messaging", "sending messages"], ["conversation", "talking together"], ["lunchtime", "the time when you eat lunch"]],
             "As you read, find what each person asked or said.",
             MC("What is the blog post about?", "a class talk about phones and friendship", ["how to download apps", "a school sports day"], o="O1", skill=RD, reason="Paragraph 1."),
             [ev(MC("What did Bao ask Ms Hanh?", "if she sent a lot of emojis", ["where she lived", "what her favourite app was"], o="O1", skill=RS, reason="Paragraph 2."), 2),
              EVQ("Which paragraph tells us what real friends are?", 4, 5, "Paragraph 4."),
              ev(MC("What did Linh ask?", "what the biggest problem was", ["if Ms Hanh had a phone", "when the class ended"], o="O1", skill=RS, reason="Paragraph 3."), 3),
              ev(MC("What did Ms Hanh ask the class to do?", "try a face-to-face Friday", ["send her a message", "download a new app"], o="O1", skill=RS, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “young people ___ keep in touch much more easily”. Type the modal.", "could", "", "can → could", sk=RS),
              F("Paragraph 2: “Bao asked her ___ she sent a lot of emojis”. Type one word.", "if", "", "asked … if", sk=RS)],
             W2("Read to write: report two things someone said or asked you this week.", [("reports with said", "\\bsaid\\b"), ("reports with asked", "\\basked\\b")],
                "My friend said that she had a new phone. My teacher asked me if I had finished my project.")),
    "9.2": R("Online article", "Read about a robot café and find words about technology.", "Lesson 9.2 (LB pp. 198–199)", "In this café, robots bring your food.",
             [["waiter", "a person who brings food in a restaurant"], ["regular", "coming often"], ["greet", "say hello to"], ["crowded", "full of people"]],
             "As you read, find three things the robots can do.",
             MC("What makes the café different?", "robots serve the food", ["it is open all night", "the food is free"], o="O2", skill=RD, reason="Paragraph 1."),
             [ev(MC("How many customers visit every day?", "around 300", ["around 30", "around 3,000"], o="O2", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph explains how to order?", 2, 4, "Paragraph 2."),
              ev(MC("Why did the little brother scream with joy?", "the robot said his name", ["the noodles were free", "the robot sang"], o="O2", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("When do the robots sometimes malfunction?", "when the café is very crowded", ["in the morning", "when it rains"], o="O2", skill=TE, reason="Paragraph 4."), 4)],
             [F("Paragraph 3: “The robot at the door has ___ facial recognition.” Type the hyphenated adjective.", "built-in", "", "built-in", sk=TE),
              F("Paragraph 4: “The robots are ___ for four hours every night.” Type the past participle.", "charged", "", "are charged", sk=TE)],
             W2("Read to write: would you like to eat at the robot café? Answer in 2–3 sentences and give a reason.", [("gives an opinion", "\\b(would|wouldn't|like|love|think|don't)\\b"), ("gives a reason", "because|so|as|but")],
                "I would love to eat there because I like robots. But I think people are friendlier than machines.")),
    "9.3": R("Survey report", "Read a class survey and notice pronouns like everyone and nobody.", "Lesson 9.3 (LB pp. 200–201)", "Class 7B answered questions about their devices.",
             [["device", "a machine like a phone"], ["e-reader", "a device for reading books"], ["take up", "use (time or space)"], ["face to face", "together in the same place"]],
             "As you read, find the number words for each result.",
             MC("What is the report about?", "the devices students in Class 7B use", ["a new school computer room", "a sports survey"], o="O3", skill=RD, reason="Paragraph 1."),
             [ev(MC("Which device does nobody have?", "a desktop computer", ["a television", "a phone"], o="O3", skill=QP, reason="Paragraph 3."), 3),
              EVQ("Which paragraph is about time and feelings?", 4, 5, "Paragraph 4."),
              ev(MC("How many said devices take up too much time?", "half", ["everyone", "nobody"], o="O3", skill=QP, reason="Paragraph 4."), 4),
              ev(MC("What do a lot of students do more than online chatting?", "spend time with friends face to face", ["play games", "read e-books"], o="O3", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Everyone ___ a television”. Type the verb.", "has", "", "everyone + has", sk=QP),
              F("Paragraph 3: “___ anyone has an e-reader”. Type one word.", "hardly", "", "hardly anyone", sk=QP)],
             W2("Read to write: write two sentences about your class with everyone, nobody or quite a few.", [("uses a survey pronoun", "\\b(everyone|nobody|no one|quite a few|almost all|not many|hardly anyone|a lot|several|half)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Everyone in my class has a school bag. Quite a few students walk to school.")),
    "9.4": R("Instructions", "Read instructions for a video call and notice multi-word verbs.", "Lesson 9.4 (LB pp. 202–203)", "How to video call your grandparents, step by step.",
             [["passcode", "a secret number to open a device"], ["contacts list", "the names saved on your phone"], ["answer", "pick up a call"], ["end", "finish"]],
             "As you read, number the steps in order.",
             MC("What is the purpose of the text?", "to explain how to make a video call", ["to sell a tablet", "to tell a story about Grandma"], o="O4", skill=RD, reason="The title."),
             [ev(MC("What do you click on after you type in the passcode?", "the video call app", ["the red button", "the camera"], o="O4", skill=MV, reason="Paragraph 2."), 2),
              EVQ("Which paragraph tells you how to show your drawing?", 4, 5, "Paragraph 4."),
              ev(MC("Why do you hold the tablet in front of your face?", "so that Grandma can see you", ["so that it doesn't fall", "to charge it"], o="O4", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What is the last thing you do?", "switch off the tablet", ["type in the passcode", "zoom in"], o="O4", skill=MV, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Scroll ___ until you find 'Grandma'.” Type one word.", "down", "", "scroll down", sk=MV),
              F("Paragraph 4: “zoom in ___ it with two fingers”. Type one word.", "on", "", "zoom in on", sk=MV)],
             W2("Read to write: write two instructions for turning on and using a computer.", [("uses a multi-word verb", "\\b(switch on|turn on|log in|type in|click on|scroll down|zoom in|hold down|shut down|switch off)\\b"), ("writes at least two instructions", "[.!?][\\s\\S]*[.!?]")],
                "First, switch on the computer. Then type in your password to log in.")),
    "9.5": R("Information text", "Read about farming and technology and notice if and unless.", "Lesson 9.5 (LB pp. 204–205)", "Technology is changing the way we grow food.",
             [["warehouse", "a large building for storing things"], ["spray", "send out liquid in small drops"], ["fertiliser", "something that helps plants grow"], ["soil", "the ground plants grow in"]],
             "As you read, find four new farming ideas.",
             MC("What is the main idea of the text?", "technology can help us grow food in new ways", ["farms are disappearing", "insects are dangerous"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("What helps lettuce grow inside the warehouse?", "special lights", ["rain", "drones"], o="O5", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about rice farmers?", 2, 4, "Paragraph 2."),
              ev(MC("What do the sensors measure?", "how wet the soil is", ["how tall the plants are", "the temperature of the air"], o="O5", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("How could eating insects help the planet?", "we will need fewer cows", ["insects eat rubbish", "insects grow trees"], o="O5", skill=CD, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “If farmers use drones, they ___ save time and money.” Type one word.", "will", "", "first conditional", sk=CD),
              F("Paragraph 3: “___ the soil is dry, the sensors don't switch on the water.” Type one word.", "Unless", "", "unless = if not", sk=CD)],
             W2("Read to write: which farming idea do you like best? Explain with an if sentence.", [("uses if", "\\bif\\b"), ("uses will or present", "\\b(will|'ll|won't|is|are|can|get|save)\\b")],
                "I like the drones best. If farmers use drones, they will save a lot of water.")),
    "9.6": R("Blog post", "Read about a week without screens and notice conversational words.", "Lesson 9.6 (LB pp. 206–207)", "A student describes a week without any digital devices.",
             [["whole", "all of"], ["cousin", "the child of your aunt or uncle"], ["proud", "pleased with what you did"], ["switch on", "start a machine"]],
             "As you read, notice how the writer's feelings change.",
             MC("What is the blog post about?", "a week without phones and computers", ["a holiday by the sea", "a new phone"], o="O6", skill=RD, reason="Paragraph 1."),
             [ev(MC("What did the writer do on the first evening?", "sat on the bed", ["played badminton", "watched a video"], o="O6", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes the hardest part?", 4, 5, "Paragraph 4."),
              ev(MC("Who did the writer play badminton with?", "a cousin", ["a teacher", "Dad"], o="O6", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What did the writer learn?", "they are not as dependent on the phone as they thought", ["phones are dangerous", "badminton is boring"], o="O6", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “I finished my homework and felt a ___ lost.” Type one word.", "bit", "", "a bit", sk=NC),
              F("Paragraph 3: “I ___ helped my dad cook dinner!” Type one word.", "even", "", "even", sk=NC)],
             W2("Read to write: could you do this challenge? Answer in 2 sentences with really or quite.", [("uses really or quite", "\\b(really|quite)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I think it would be really hard for me. I'm quite dependent on my phone!")),
    "9.7": R("Presentation (model)", "Read a model presentation and see how it is organised.", "Lesson 9.7 Improve your writing (LB pp. 208–209)", "A student presents a project about tablets in school.",
             [["impressive", "very good"], ["average", "the usual or middle amount"], ["discover", "find out"], ["replay", "play again"]],
             "As you read, find the title, the opening, an example, data and the conclusion.",
             MC("What is the presentation about?", "how tablets helped students learn", ["why textbooks are better", "how to make a video"], o="O7", skill=RD, reason="Paragraphs 1–2."),
             [ev(MC("How does the presentation catch attention?", "with a question", ["with a joke", "with a song"], o="O7", skill=PR, reason="Paragraph 1."), 1),
              EVQ("Which paragraph gives the data?", 4, 5, "Paragraph 4."),
              ev(MC("Which example does the student give?", "students could pause and replay videos", ["students played games all day", "students wrote by hand"], o="O7", skill=PR, reason="Paragraph 3."), 3),
              ev(MC("What does the conclusion say?", "devices are great for learning if we use them wisely", ["devices are always bad", "everyone needs two tablets"], o="O7", skill=PR, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “___ example, they could pause and replay a video”. Type one word.", "For", "", "For example", sk=PR),
              F("Paragraph 4: “78% of the students said they understood lessons better”. Type the number that shows the test score went up.", "12%|12", "", "went up by 12%", sk=PR)],
             W2("Read to write: write a bold opening and one piece of data for a presentation about phones.", [("bold opening", "[?!]|did you know|imagine"), ("includes data", "\\d|per cent|percent|%")],
                "Did you know that 9 out of 10 teenagers have a phone? A survey found that 75% use it for homework.")),
    "9.9": R("Non-fiction (Camday)", "Read about stone money and notice a friendly, conversational style.", "Lesson 9.9 Non-fiction (LB pp. 212–214)", "On one island, money was made of huge stones.",
             [["wheel", "a round thing with a hole in the middle"], ["exhausting", "making you very tired"], ["worth", "having a value of"], ["belong to", "be owned by"]],
             "As you read, find the questions the writer asks you.",
             MC("What is the text about?", "huge stones used as money on Yap", ["how to build a canoe", "modern banks"], o="O9", skill=RD, reason="Paragraph 1."),
             [ev(MC("How did the islanders travel to get the stones?", "by canoe", ["by plane", "on foot"], o="O9", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph does the writer call 'the amazing part'?", 3, 5, "Paragraph 3."),
              ev(MC("Where is one stone now?", "at the bottom of the sea", ["in a museum", "on a beach"], o="O9", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("How does the writer end the text?", "by comparing stone money with money today", ["with a joke about stones", "with a list of numbers"], o="O9", skill=NF, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “Can you ___ paying for something with a stone?” Type one word.", "imagine", "", "Can you imagine …?", sk=NF),
              F("Paragraph 3: “nobody ___ touched it!” Type one word.", "even", "", "even", sk=NF)],
             W2("Read to write: write two sentences about stone money in a friendly style. Ask the reader a question.", [("asks a question", "\\?"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Can you imagine carrying a stone as big as a car to the shops? I definitely couldn't!")),
}

STOPS = {
    "9.1": [K("O1", "In the opening text, how many emojis does Ms Hanh use?", "one", "none", "a lot", "she only used one."),
            K("O1", "Which words mean “stay in contact with someone”?", "keep in touch", "log in", "download", "keep in touch."),
            K("O1", "In reported speech, the tense usually …", "moves back", "stays the same", "moves to the future", "present → past."),
            K("O1", "'We can video call.' → They said they ___ video call.", "could", "can", "will", "can → could."),
            K("O1", "'Do you use Wi-Fi?' → She asked me ___ I used Wi-Fi.", "if", "that", "do", "yes / no → if."),
            K("O1", "'Please stay.' → She asked him ___ stay.", "to", "that", "for", "asked + person + to."),
            K("O1", "Which sentence is correct?", "She asked me where I lived.", "She asked me where did I live.", "She asked me where I live did.", "no did, normal word order.")],
    "9.2": [K("O2", "In the opening text, where is the robot café?", "in Da Nang", "in Ha Noi", "in Hue", "in Da Nang."),
            K("O2", "Which word means “stop working correctly”?", "malfunction", "charge", "interact", "malfunction."),
            K("O2", "Built-in means …", "made as part of something", "built very quickly", "inside a building", "a built-in camera."),
            K("O2", "The robots ___ for four hours every night.", "are charged", "charge", "is charged", "passive."),
            K("O2", "You order on a ___ at your table.", "tablet", "table", "tablets", "a tablet."),
            K("O2", "'We're busy.' → He said they ___ busy.", "were", "are", "was", "are → were."),
            K("O2", "Why does the café still need people?", "robots sometimes malfunction", "robots can't move", "robots are too fast", "the robots sometimes malfunctioned.")],
    "9.3": [K("O3", "In the opening text, which device does everyone have?", "a television", "a tablet", "a desktop computer", "Everyone has a television."),
            K("O3", "Which word means “a set of questions you ask many people”?", "survey", "device", "console", "survey."),
            K("O3", "Which pronoun means 0%?", "nobody", "a few", "several", "nobody."),
            K("O3", "Everyone ___ a mobile phone.", "has", "have", "having", "everyone + singular."),
            K("O3", "Not many ___ a smartwatch.", "have", "has", "having", "not many + plural."),
            K("O3", "5% is hardly ___.", "anyone", "nobody", "someone", "hardly anyone."),
            K("O3", "Which sentence is correct?", "Nobody has a desktop computer.", "Nobody doesn't have a desktop computer.", "Nobody have a desktop computer.", "nobody + positive singular verb.")],
    "9.4": [K("O4", "In the opening text, what do you do first?", "switch on the tablet and type in the passcode", "call Grandma", "zoom in", "First, switch on your tablet …"),
            K("O4", "Which words mean “make something on a screen look bigger”?", "zoom in", "scroll down", "shut down", "zoom in."),
            K("O4", "A multi-word verb is …", "a verb + a small word like on or in", "two verbs together", "a very long verb", "switch on, type in."),
            K("O4", "Type ___ your password.", "in", "on", "at", "type in."),
            K("O4", "Scroll ___ to the bottom of the page.", "down", "under", "low", "scroll down."),
            K("O4", "Zoom in ___ the photo.", "on", "at", "to", "zoom in on."),
            K("O4", "Which instruction is correct?", "Hold down the button for three seconds.", "Hold on down the button.", "Hold the button in down.", "hold down.")],
    "9.5": [K("O5", "In the opening text, where is the lettuce grown?", "in an old warehouse", "in a field", "on a boat", "inside an old warehouse."),
            K("O5", "Which word means “collect crops when they are ready”?", "harvest", "spray", "plant", "harvest."),
            K("O5", "Unless means …", "if … not", "when", "because", "unless = if not."),
            K("O5", "If plants don't get light, they ___.", "die", "will died", "dying", "zero conditional."),
            K("O5", "If the drone ___ a problem, it will send a message.", "finds", "will find", "found", "if + present."),
            K("O5", "___ we act now, we won't have enough food.", "Unless", "If", "When not", "unless."),
            K("O5", "Which sentence is correct?", "Unless you water the seeds, they won't grow.", "Unless you don't water the seeds, they won't grow.", "Unless you will water the seeds, they won't grow.", "unless + positive present.")],
    "9.6": [K("O6", "In the opening text, how long did the challenge last?", "a week", "a day", "a month", "a whole week."),
            K("O6", "Which word means “something difficult that tests you”?", "challenge", "news feed", "self-control", "challenge."),
            K("O6", "We use words like a bit, really and even to …", "make conversation sound natural", "ask questions", "talk about the future", "natural, informal English."),
            K("O6", "I felt ___ bit lost.", "a", "an", "the", "a bit."),
            K("O6", "I played football ___ after school.", "straight", "straightly", "straights", "straight after."),
            K("O6", "I ___ helped my dad cook dinner!", "even", "ever", "every", "even = surprising."),
            K("O6", "Which sentence is correct?", "It was a really good film.", "It was a real good film.", "It was a really goodly film.", "really + adjective.")],
    "9.7": [K("O7", "In the model, where was the tablet project?", "in a secondary school in Hai Phong", "in a primary school in Hue", "at a university", "Hai Phong."),
            K("O7", "Which word means “the people who listen to a talk”?", "audience", "audition", "argument", "audience."),
            K("O7", "A presentation should start with …", "a bold statement or question", "the conclusion", "a list of data", "catch attention."),
            K("O7", "Numbers and percentages are ___.", "data", "dates", "slides", "data."),
            K("O7", "___ example, I use a maths app every day.", "For", "By", "As", "For example."),
            K("O7", "A survey of 200 students ___ that 60% use a tablet.", "found", "find", "founded", "found."),
            K("O7", "Which is the best conclusion?", "So, let's use devices wisely.", "My first slide is about phones.", "For example, tablets.", "a conclusion says what we can do.")],
    "9.9": [K("O9", "In the opening text, where was stone money used?", "on the island of Yap", "in China", "in Viet Nam", "the island of Yap."),
            K("O9", "Which word means “the money used in a country”?", "currency", "canoe", "value", "currency."),
            K("O9", "A conversational non-fiction writer often …", "asks the reader questions", "never uses you", "only gives numbers", "Can you imagine …?"),
            K("O9", "Can you ___ paying with a stone?", "imagine", "imagination", "imaginary", "Can you imagine …?"),
            K("O9", "Some stones are as heavy ___ a car.", "as", "than", "like", "as … as."),
            K("O9", "Nobody ___ moved the stone!", "even", "ever", "every", "even."),
            K("O9", "Which line talks directly to the reader?", "Imagine you are standing on a beach.", "The stones were heavy.", "The island is in the Pacific.", "Imagine …")],
}

# ------------------------------------------------------------------ Unit Test
T69t = L("Track 69 · Doing the survey", "Kyle and Zeena ask each other the questions in a survey about digital devices.", "cup:ge7/track69", [{"e": "📋", "t": "Survey"}, {"e": "🎮", "t": "Games"}])
T74t = L("Track 74 · Numbers we use every day", "You will hear part of a history book for young people about numbers.", "cup:ge7/track74", [{"e": "🔢", "t": "Numbers"}, {"e": "🏛️", "t": "Romans"}])
T72t = L("Track 72 · Using a phone", "You will hear instructions for using a smartphone.", "cup:ge7/track72", [{"e": "📱", "t": "Phone"}, {"e": "🤏", "t": "Pinch"}])
T68t = L("Track 68 · What do you think?", "Listeners give their opinions about digital life.", "cup:ge7/track68", [{"e": "💬", "t": "Opinions"}, {"e": "🎵", "t": "Music"}])
LA1 = [MC("Which devices has Kyle got?", "a mobile, a tablet and a games console", ["a laptop, a mobile and a smartwatch", "only a mobile"], reason="I've got a mobile, I've got a tablet and I've got a games console."),
       MC("Why does Kyle think his time on devices is well spent?", "he enjoys games and uses the internet for homework", ["he watches films with his family", "he reads e-books"], reason="I really enjoy playing video games. And when I'm doing my homework, I look things up on the internet."),
       MC("How does Zeena feel without her phone?", "she's OK without it for a time", ["she feels very anxious", "she can't do anything"], reason="I'm OK without my phone for a time."),
       C("Complete the summary. (2 marks)", "Zeena has got a laptop, a mobile and a {0}. Kyle was bored on holiday because there was no {1}.", ["smartwatch", "Wi-Fi|wifi|wi fi|internet"], "", "smartwatch / Wi-Fi", sk=LI)]
LA2 = [MC("Which two things is the writer especially grateful to the Arabs for?", "wonderful stories and the number system", ["paper and printing", "maps and boats"], reason="the wonderful tales … The second is … our 'Arabic' numbers"),
       MC("How did the Romans write 12?", "XII", ["IIX", "XIII"], reason="Like this: 'XII'."),
       MC("Who did the Arabs get the number system from?", "the Indians", ["the Romans", "the Chinese"], reason="We owe it to the Arabs, who themselves owe it to the Indians."),
       C("Complete the summary. (2 marks)", "With Arabic numbers, a number's value depends on its {0}. We write one hundred with a one followed by two {1}.", ["position|place", "zeros|zeroes|noughts"], "", "position / zeros", sk=LI)]
LB1 = [MC("How long do you hold down the on/off button?", "three seconds", ["one second", "ten seconds"], reason="hold down the on/off button for three seconds"),
       MC("What is a passcode usually?", "a series of numbers", ["a word", "a photo"], reason="This is usually a series of numbers."),
       MC("How do you make a picture bigger?", "pinch the screen with two fingers", ["touch Go", "hold down the on/off button"], reason="you pinch the screen with two fingers"),
       C("Complete the summary. (2 marks)", "To make a phone call, touch the phone {0}. Scroll up and down using your finger or your {1}.", ["icon", "thumb"], "", "icon / thumb", sk=LI)]
LB2 = [MC("What does the first boy think?", "people spend too much time on their phones", ["phones are too expensive", "phones are useful"], reason="People spend too much time looking at their phones."),
       MC("What does the woman find really useful?", "voice recognition", ["emojis", "free music"], reason="I find voice recognition really useful."),
       MC("What does the first man think about downloading music for free?", "it isn't fair", ["it's a great idea", "it's too slow"], reason="I don't think it's fair to download music for free."),
       C("Complete the summary. (2 marks)", "One girl says {0} are so useful. Another man says Wi-Fi is useful when you're on {1}.", ["emojis", "holiday"], "", "emojis / holiday", sk=LI)]
TXA = """The Robot Librarian
Students at a secondary school in Can Tho have a new member of staff: a robot librarian called Sách.
Sách is about one metre tall and moves around the library on wheels. If you tell it the name of a book, it will take you to the right shelf. It also has built-in facial recognition, so it knows which students have borrowed books.
The school's head teacher, Mrs Lan, said that the robot had saved the librarian a lot of time. 'Now our librarian can spend more time helping students choose good books,' she explained.
Not everyone was happy at first. A few students said the robot was a bit scary. But after a month, almost all of them liked it. 'It even tells jokes!' said one Year 7 student. 'Unless you ask for a joke, though, it stays quiet.'"""
TXB = """A Farm in a Box
In a car park in Ha Noi, there is a farm that is only twelve metres long. It is inside an old shipping container.
The container is full of shelves, and on each shelf grow hundreds of herbs and salad plants. There is no soil and no sunlight. Instead, the plants grow in water with special food, under pink LED lights.
The farmer, Mr Duc, checks the farm on his phone. Sensors measure the temperature and the water. If anything goes wrong, the phone sends him a message. 'I can be at home and still know exactly what's happening,' he said.
The farm uses 90% less water than a field. Mr Duc delivers his salads to restaurants by bike, straight after he picks them. 'If people want really fresh food,' he said, 'it doesn't come fresher than this.'"""
RA = [MC("Where is the school?", "in Can Tho", ["in Ha Noi", "in Da Lat"], reason="a secondary school in Can Tho"),
      MC("How does the robot move?", "on wheels", ["on legs", "it can't move"], reason="moves around the library on wheels"),
      MC("What happens if you tell Sách the name of a book?", "it takes you to the right shelf", ["it reads the book to you", "it buys the book"], reason="If you tell it the name of a book, it will take you to the right shelf."),
      MC("Why can the librarian spend more time helping students?", "the robot saves her time", ["the library is closed", "there are fewer books"], reason="the robot had saved the librarian a lot of time"),
      MC("How did a few students feel about the robot at first?", "it was a bit scary", ["it was boring", "it was too slow"], reason="A few students said the robot was a bit scary."),
      F("In paragraph 2, 'it' in 'it will take you' refers to the ___. Type one word.", "robot|Sách|Sach", "", "it = the robot", sk=RD),
      C("Evidence (2 marks): did students like the robot after a month? Type yes or no, then copy the words that show it.", EV, ["yes", "/almost all of them liked it/i || almost all of them liked it"], "", "yes – “almost all of them liked it”.", sk=RD),
      C("Evidence (2 marks): does the robot tell jokes all the time? Type yes or no, then copy the words that show it.", EV, ["no", "/unless you ask for a joke,? though,? it stays quiet/i || Unless you ask for a joke, though, it stays quiet"], "", "no – “Unless you ask for a joke, though, it stays quiet”.", sk=RD)]
RB = [F("How long is the farm? Type a number of metres.", "12|twelve", "", "only twelve metres long", sk=RD),
      MC("What is the farm inside?", "an old shipping container", ["a school", "a greenhouse"], reason="inside an old shipping container"),
      MC("What do the plants grow in?", "water with special food", ["soil", "sand"], reason="the plants grow in water with special food"),
      MC("What colour are the lights?", "pink", ["white", "green"], reason="under pink LED lights"),
      MC("How does Mr Duc know if something goes wrong?", "his phone sends him a message", ["a neighbour calls him", "he stays at the farm all night"], reason="If anything goes wrong, the phone sends him a message."),
      F("How much less water does the farm use than a field? Type a percentage.", "90%|90 per cent|90|ninety per cent", "", "90% less water", sk=RD),
      C("Evidence (2 marks): does Mr Duc have to be at the farm to check it? Type yes or no, then copy the words that show it.", EV, ["no", "/i can be at home and still know exactly what'?s happening/i || I can be at home and still know exactly what's happening"], "", "no – “I can be at home and still know exactly what's happening”.", sk=RD),
      C("Evidence (2 marks): are the salads delivered soon after they are picked? Type yes or no, then copy the words that show it.", EV, ["yes", "/straight after he picks them/i || straight after he picks them"], "", "yes – “straight after he picks them”.", sk=RD)]
GA = [F("Use of English: 'I love this app.' → She said she ___ that app.", "loved", "", "loved", sk=RS), F("Use of English: 'Do you text?' → He asked me ___ I texted.", "if|whether", "", "if", sk=RS),
      F("Use of English: The robots ___ every night. (charge, passive)", "are charged", "", "are charged", sk=TE), F("Use of English: 0% → ___ has a desktop computer.", "Nobody|No one", "", "Nobody", sk=QP),
      F("Use of English: Everyone ___ a television. (have)", "has", "", "has", sk=QP), F("Use of English: Type ___ your password.", "in", "", "type in", sk=MV),
      F("Use of English: If the drone ___ a problem, it will send a message. (find)", "finds", "", "finds", sk=CD), F("Use of English: ___ we act now, we won't have enough food. (if not)", "Unless", "", "Unless", sk=CD),
      F("Use of English: I felt a ___ lost.", "bit", "", "a bit", sk=NC),
      MC("Use of English: Choose the correct sentence.", "She asked me where I lived.", ["She asked me where did I live.", "She asked me where do I live."], reason="no did; normal word order")]
GB = [F("Use of English: 'We can help.' → They said they ___ help.", "could", "", "could", sk=RS), F("Use of English: 'Please call me.' → She asked me ___ call her.", "to", "", "to", sk=RS),
      F("Use of English: The robot has a ___ camera. (part of the machine)", "built-in", "", "built-in", sk=TE), F("Use of English: Not many ___ an e-reader. (have)", "have", "", "have", sk=QP),
      F("Use of English: 5% is hardly ___.", "anyone", "", "anyone", sk=QP), F("Use of English: Zoom in ___ the photo.", "on", "", "zoom in on", sk=MV),
      F("Use of English: If you heat ice, it ___. (melt)", "melts", "", "melts", sk=CD), F("Use of English: Unless you hurry, you ___ miss the bus.", "will|'ll", "", "will", sk=CD),
      F("Use of English: I played football ___ after school. (immediately)", "straight", "", "straight", sk=NC),
      MC("Use of English: Choose the correct sentence.", "Unless we save water, we won't have enough.", ["Unless we don't save water, we won't have enough.", "Unless we will save water, we won't have enough."], reason="unless + positive present")]


def writing_set():
    q27 = W("Q27 (2 marks). Report this in ONE sentence: Minh: 'I can fix your laptop.' Start: Minh said …",
            [("starts with Minh said", "^\\s*minh said"), ("moves can back to could", "\\bcould\\b")],
            "Minh said that he could fix my laptop.", words=6, sent=(1, 1), o="O1", hint="Minh said that he …")
    q28 = W("Q28 (2 marks). Write TWO sentences about technology: one with if and will, and one with unless.",
            [("an if sentence with will", "\\bif\\b[\\s\\S]*\\b(will|won't|'ll)\\b"), ("a sentence with unless", "\\bunless\\b")],
            "If I finish my homework, I will play a video game. Unless I charge my phone, it won't work tomorrow.", words=14, sent=(2, 2), o="O5", hint="If …, I will … · Unless …")
    q29 = W("Q29 (6 marks). Write a short presentation (80–100 words) on 'The advantages of using digital devices' for people of your age. Include a title, a bold opening, an example, some data and a conclusion.",
            [("Content: gives advantages of devices", "help|learn|keep in touch|useful|easier|save|find"), ("Content: gives an example", "for example|for instance|such as"),
             ("Organisation: title and bold opening", "^[^\\n]{3,60}\\n|\\?|!"), ("Organisation: ends with a conclusion", "to sum up|in conclusion|so,|finally|let'?s|wisely"),
             ("Language: includes data", "\\d|per cent|percent|%|half|most"), ("Language: uses if, can or will", "\\b(if|can|will|could)\\b")],
            "The power in your pocket\nDid you know that your phone is more powerful than the computers that sent people to the Moon? Digital devices help us in many ways. For example, we can use a translation app to talk to visitors, or watch a video to learn a new skill. A survey of 300 students at my school found that 85% use an app for homework. Devices also help us keep in touch with family who live far away. To sum up, digital devices make our lives easier – so let's use them wisely.",
            words=70, sent=(5, 12), o="O7", hint="Title · Did you know …? · For example, … · 85% … · To sum up, …")
    return [q27, q28, q29]


TESTS = {9: (paper((T69t, LA1), (T74t, LA2), TXA, RA, GA, writing_set()), paper((T72t, LB1), (T68t, LB2), TXB, RB, GB, writing_set()))}
