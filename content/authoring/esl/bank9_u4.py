# -*- coding: utf-8 -*-
"""Camday ESL Stage 9 · Unit 4 Science: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE9 recordings (Tracks 20–24); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

CJ, PS, PPC, PPP = "Conjunctions: after, before, when, while", "The passive in science texts", "Present perfect continuous", "Present perfect active and passive"
FO, VP, ES, PO = "Fact and opinion", "Verbs followed by prepositions", "Linking ideas in an essay", "Features of poems"

# ================================================================== 4.1 conjunctions (Track 20)
T20 = L("Track 20 · Words for colours", "Two friends talk about colour words in different languages.", "cup:ge9/track20",
        [{"e": "🎨", "t": "Colours"}, {"e": "🗣️", "t": "Languages"}, {"e": "🏠", "t": "Houses"}])
L41 = lis([MC("Listen to Track 20. How many colour words does everybody in English know and use?", "11", ["5", "99"], o="O1", skill=LI, reason="there are 11 colour words that everybody knows and uses"),
           MC("Listen again. Where did Girl 1 learn about it?", "in art", ["in science", "on TV"], o="O1", skill=LI, reason="We learnt about it in art today."),
           MC("Listen again. In some languages, what would people call orange or pink?", "red", ["yellow", "brown"], o="O1", skill=LI, reason="they would call 'red'"),
           MC("Listen again. Which languages have two separate words for blue?", "Russian, Greek and Turkish", ["English, French and Spanish", "Chinese and Japanese"], o="O1", skill=LI, reason="in Russian, Greek and Turkish, there are two separate words for blue"),
           MC("Listen again. How does Girl 2 describe the house on the right?", "pale orange", ["deep yellow", "yellowish-brown"], o="O1", skill=CJ, reason="this one on the right is pale orange")], T20)
P41 = [F("Example: We can't see colours when it is dark.\nNow you: Read about the artist ___ you visit the gallery. (earlier)", "before", "", "before", sk=CJ),
       F("___ the sun goes down, everything looks grey. (later)", "After", "", "after", sk=CJ), F("Birds spot ripe fruit ___ they are flying. (at the same time)", "while", "", "while", sk=CJ),
       F("___ I put on my new glasses, the colours were brighter.", "When", "", "when", sk=CJ), F("___ we were walking home, the sky turned orange.", "While", "", "while + continuous", sk=CJ),
       F("I hadn't noticed the colours ___ the teacher pointed them out.", "before|until", "", "before", sk=CJ),
       F("Type the word: a cell in the eye that senses colour.", "cone|a cone", "c…", "cone", sk="Vocabulary"),
       F("Wash your brushes ___ you finish painting.", "after|when", "", "after", sk=CJ), F("Don't look at the sun ___ you are using a telescope.", "while|when", "", "while", sk=CJ),
       F("Mix the colours ___ the paint dries. (earlier)", "before", "", "before", sk=CJ),
       F("Find the mistake. Type the whole sentence correctly: “While the sun went down, we took photos of the sky.”", "While the sun was going down, we took photos of the sky|As the sun went down, we took photos of the sky|When the sun went down, we took photos of the sky", "", "while + continuous", sk=CJ, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Before you will paint, draw the outline.”", "Before you paint, draw the outline", "", "present after before", sk=CJ, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “After it got dark we couldn't see colours, it was cold.”", "After it got dark, we couldn't see colours", "", "one clause each", sk=CJ, d="H"),
       F("Type the word: the part at the back of the eye that receives light.", "retina|the retina", "r…", "retina", sk="Vocabulary"),
       F("Type the word: a slightly different form of a colour.", "shade|a shade", "s…", "shade", sk="Vocabulary"),
       C("Complete the text.", "{0} you choose paint for your room, look at the colours in daylight. Colours change {1} the sun moves across the sky. {2} it gets dark, everything looks grey. So test a small area {3} you paint the whole wall!",
         ["Before", "while|as|when", "When|After|Once", "before"], "conjunctions", "Before / while / When / before", sk=CJ, d="H"),
       F("Practice: I always check the colours ___ I print a photo. (earlier)", "before", "", "before", sk=CJ),
       F("Write one sentence with before or after about your morning.", "/\\b(before|after)\\b[\\s\\S]{5,}/i", "Before I leave …", "Before I leave the house, I check the weather.", sk=CJ, d="H",
         ans="Before I leave the house, I check the weather."),
       F("Write one sentence with while and the past continuous.", "/\\bwhile\\b[\\s\\S]*\\b(was|were) \\w+ing\\b|\\b(was|were) \\w+ing\\b[\\s\\S]*\\bwhile\\b/i", "While I was …, …", "While I was walking to school, I saw a rainbow.", sk=CJ, d="H",
         ans="While I was walking to school, I saw a rainbow."),
       W("Describe how you see colours at different times of day (3–4 sentences). Use after, before, when and while.",
         [("uses before or after", "\\b(before|after)\\b"), ("uses when or while", "\\b(when|while)\\b")],
         "Before the sun rises, the sky outside my window is dark blue. When it comes up, everything turns gold. While I am eating lunch, the light is bright and white. After the sun sets, the colours fade to grey.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: ___ it is dark, we can't see colours.", "When", "", "when", sk=CJ),
       F("Review: Birds look for food ___ they are flying.", "while", "", "while", sk=CJ),
       MC("Review: which sentence is correct?", "Before you paint, draw the outline.", ["Before you will paint, draw the outline.", "Before painting you will draw, the outline."], o="O1", skill=CJ, reason="present after before."),
       ]
BANK_41 = {"r": L41[:2] + P41[0:5], "p": L41[2:] + P41[5:16], "a": P41[16:19], "m": P41[19:]}

# ================================================================== 4.2 passive in science texts (light)
P42 = [F("Smallpox ___ eradicated in 1980.", "was", "", "past simple passive", sk=PS), F("Penicillin was ___ by accident. (discover)", "discovered", "", "past participle", sk=PS),
       F("Malaria is ___ by mosquitoes. (spread)", "spread", "", "irregular participle", sk=PS), F("Type the word: a substance that protects people from a disease.", "vaccine|a vaccine", "v…", "vaccine", sk="Vocabulary"),
       MC("Why do science texts often use the passive?", "the action is more important than the person", ["it is shorter", "it is more polite"], o="O2", skill=PS, reason="focus on the action"),
       MC("Which sentence is correct?", "Millions of children were vaccinated.", ["Millions of children was vaccinated.", "Millions of children were vaccinate."], o="O2", skill=PS, reason="were + past participle"),
       F("Find the mistake. Type the whole sentence correctly: “Penicillin was discover in 1928.”", "Penicillin was discovered in 1928", "", "past participle", sk=PS, d="H"),
       F("Write one sentence about a medical discovery. Use was or were + past participle.", "/\\b(was|were) \\w+(ed|en|n|t)\\b/i", "… was discovered …", "The first vaccine was developed more than two hundred years ago.", sk=PS, d="H",
         ans="The first vaccine was developed more than two hundred years ago.")]
BANK_42 = {"r": P42[:7], "p": P42[7:]}

# ================================================================== 4.3 present perfect continuous (Track 21)
T21 = L("Track 21 · DNA and genetics", "A family talks about what the children have been learning at school.", "cup:ge9/track21",
        [{"e": "🧬", "t": "DNA"}, {"e": "👆", "t": "Fingerprints"}, {"e": "👪", "t": "Family"}])
L43 = lis([MC("Listen to Track 21. What has the girl been learning about?", "DNA, genetics and the human genome", ["colours and light", "volcanoes"], o="O3", skill=PPC, reason="we've been learning about DNA, genetics and the human genome"),
           MC("Listen again. How much of all humans' DNA is the same?", "99.9 per cent", ["50 per cent", "10 per cent"], o="O3", skill=LI, reason="99.9 per cent of our DNA is the same"),
           MC("Listen again. What do genes control, for example?", "eye colour, hair colour and skin colour", ["how fast you run", "what you like to eat"], o="O3", skill=LI, reason="control eye colour, hair colour, skin colour"),
           MC("Listen again. What did they use to find their fingerprints?", "some white powder", ["black ink", "a camera"], o="O3", skill=LI, reason="find our fingerprints, using some white powder"),
           MC("Listen again. Who uses DNA to solve crimes?", "the police and forensic experts", ["teachers", "doctors only"], o="O3", skill=LI, reason="the police and forensic experts use DNA to solve crimes")], T21)
P43 = [F("Example: We've been learning about DNA.\nNow you: She ___ been studying genetics since September.", "has|'s", "", "has been + -ing", sk=PPC),
       F("How long have you ___ working on this project?", "been", "", "have been + -ing", sk=PPC), F("I'm out of breath because I've been ___. (run)", "running", "", "double the n", sk=PPC),
       F("They've been ___ fingerprints in class. (compare)", "comparing", "", "-e → -ing", sk=PPC), F("He's been reading about genes ___ two hours.", "for", "", "for + period", sk=PPC),
       F("We've been doing experiments ___ Monday.", "since", "", "since + point in time", sk=PPC),
       F("Type the words: twins who come from one egg and look almost the same. (two words)", "identical twins", "i… t…", "identical twins", sk="Vocabulary"),
       F("What ___ you been doing this week?", "have", "", "question form", sk=PPC), F("It's ___ raining all morning. (be)", "been", "", "has been + -ing", sk=PPC),
       F("My hands are dirty because I've ___ gardening.", "been", "", "visible result", sk=PPC),
       F("Find the mistake. Type the whole sentence correctly: “I have been study genetics for a year.”", "I have been studying genetics for a year|I've been studying genetics for a year", "", "-ing", sk=PPC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She has been working here since three years.”", "She has been working here for three years|She's been working here for three years", "", "for + period", sk=PPC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “How long are you learning English?”", "How long have you been learning English", "", "present perfect continuous", sk=PPC, d="H"),
       F("Type the word: the pattern of lines on the end of your finger.", "fingerprint|a fingerprint", "f…", "fingerprint", sk="Vocabulary"),
       F("Type the word: the only one of its kind.", "unique", "u…", "unique", sk="Vocabulary"),
       C("Complete the text.", "This term we {0} (learn) about genetics. Our teacher {1} (show) us how DNA works, and we {2} (do) experiments {3} September.",
         ["have been learning|'ve been learning", "has been showing|'s been showing", "have been doing|'ve been doing", "since"], "present perfect continuous", "have been learning / has been showing / have been doing / since", sk=PPC, d="H"),
       F("Practice: You look tired. ___ you been studying late?", "Have", "", "question form", sk=PPC),
       F("Write one sentence about something you have been doing this week.", "/\\b(have|has|'ve|'s) been \\w+ing\\b/i", "I've been …", "I've been reading a book about the human brain.", sk=PPC, d="H",
         ans="I've been reading a book about the human brain."),
       F("Write one question with How long … been …?", "/^how long (have|has) \\w+ been \\w+ing\\b/i", "How long have you been …?", "How long have you been learning the piano?", sk=PPC, d="H",
         ans="How long have you been learning the piano?"),
       W("Write 3–4 sentences about what you have been learning at school this week. Use the present perfect continuous at least twice and for or since once.",
         [("uses have / has been + -ing", "\\b(have|has|'ve|'s) been \\w+ing\\b"), ("uses for or since", "\\b(for|since)\\b")],
         "This week we've been learning about the solar system in science. Our teacher has been showing us videos of the planets. In English we've been writing stories since Monday. I've been enjoying it a lot.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: We've ___ learning about DNA.", "been", "", "have been + -ing", sk=PPC),
       F("Review: She's been working here ___ 2020.", "since", "", "since + point in time", sk=PPC),
       MC("Review: which sentence is correct?", "I've been reading for two hours.", ["I've been read for two hours.", "I'm reading since two hours."], o="O3", skill=PPC, reason="have been + -ing + for."),
       ]
BANK_43 = {"r": L43[:2] + P43[0:5], "p": L43[2:] + P43[5:16], "a": P43[16:19], "m": P43[19:]}

# ================================================================== 4.4 present perfect active + passive (Track 22)
T22 = L("Track 22 · Clever ideas", "A radio programme about a young inventor's lion lights.", "cup:ge9/track22",
        [{"e": "🦁", "t": "Lions"}, {"e": "💡", "t": "Lights"}, {"e": "🐄", "t": "Cattle"}])
L44 = lis([MC("Listen to Track 22. How old was Richard when he invented the lion lights?", "11", ["15", "21"], o="O4", skill=LI, reason="when he was just 11 years old"),
           MC("Listen again. How many flashing light settings do the lights have now?", "16", ["6", "60"], o="O4", skill=PPP, reason="they have 16 different flashing light settings"),
           MC("Listen again. What has Richard built for cloudy days?", "a homemade wind turbine", ["a bigger battery", "a petrol generator"], o="O4", skill=PPP, reason="He has also built a homemade wind turbine"),
           MC("Listen again. How has Richard learnt about electronics?", "by taking things to pieces", ["at university", "from his father"], o="O4", skill=PPP, reason="he has taught himself about electronics by taking things to pieces"),
           MC("Listen again. How many cows were killed each week before the lights?", "around nine", ["around ninety", "one"], o="O4", skill=LI, reason="killing around nine cows a week")], T22)
P44 = [F("Example: The lights have been installed on many farms.\nNow you: Hoa ___ invented a warning system.", "has|'s", "", "has + past participle", sk=PPP),
       F("The system has ___ installed on sixty farms.", "been", "", "has been + past participle", sk=PPP), F("Very few crops have been ___. (damage)", "damaged", "", "past participle", sk=PPP),
       F("She has ___ her design many times. (improve)", "improved", "", "past participle", sk=PPP), F("The invention has been ___ an award. (give)", "given", "", "irregular participle", sk=PPP),
       F("Many farmers ___ asked for the system.", "have|'ve", "", "have + past participle", sk=PPP),
       F("Type the word: an animal that kills and eats other animals.", "predator|a predator", "p…", "predator", sk="Vocabulary"),
       F("The idea has been ___ by other villages. (copy)", "copied", "", "-y → -ied", sk=PPP), F("No elephants have been ___. (hurt)", "hurt", "", "irregular participle", sk=PPP),
       F("___ the system been tested in the rainy season?", "Has", "", "question form", sk=PPP),
       F("Find the mistake. Type the whole sentence correctly: “The lights have installed on many farms.”", "The lights have been installed on many farms", "", "passive", sk=PPP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She has win a national award.”", "She has won a national award", "", "past participle", sk=PPP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Her design has been improve by engineers.”", "Her design has been improved by engineers", "", "past participle", sk=PPP, d="H"),
       F("Type the word: farm animals such as cows and goats.", "livestock", "l…", "livestock", sk="Vocabulary"),
       F("Type the word: put a machine in place so it can be used.", "install", "i…", "install", sk="Vocabulary"),
       C("Complete the text.", "A student in our school {0} (design) a water filter. It {1} (test) by scientists, and it {2} (install) in three villages. Since then, no one {3} (get) ill from the water.",
         ["has designed|'s designed", "has been tested|'s been tested", "has been installed|'s been installed", "has got|has gotten|'s got"], "present perfect active and passive", "has designed / has been tested / has been installed / has got", sk=PPP, d="H"),
       F("Practice: The new bridge ___ been opened. (passive)", "has", "", "has been + past participle", sk=PPP),
       F("Write one sentence about an invention with has / have been + past participle.", "/\\b(has|have) been \\w+(ed|en|n|t)\\b/i", "… has been …", "The smartphone has been used by billions of people.", sk=PPP, d="H",
         ans="The smartphone has been used by billions of people."),
       F("Write one sentence about something you have made or done this year (active).", "/\\b(have|has|'ve) (made|built|written|done|won|learnt|learned|finished|created|designed)\\b/i", "I've made …", "I've built a small robot for the science fair.", sk=PPP, d="H",
         ans="I've built a small robot for the science fair."),
       W("Write 3–4 sentences about an invention that has changed people's lives. Use the present perfect active and passive.",
         [("uses the active", "\\b(has|have) (changed|made|helped|saved|become|given)\\b"), ("uses the passive", "\\b(has|have) been \\w+(ed|en|n|t)\\b")],
         "The mobile phone has changed the way we live. It has been used by people all over the world for more than thirty years. Phones have been improved many times. They have helped farmers check prices and students learn online.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: The lights have ___ installed.", "been", "", "passive", sk=PPP),
       F("Review: She has ___ an award. (win)", "won", "", "irregular participle", sk=PPP),
       MC("Review: which sentence is correct?", "The system has been improved.", ["The system has improved by engineers.", "The system has been improve."], o="O4", skill=PPP, reason="has been + past participle."),
       ]
BANK_44 = {"r": L44[:2] + P44[0:5], "p": L44[2:] + P44[5:16], "a": P44[16:19], "m": P44[19:]}

# ================================================================== 4.5 fact and opinion (light)
P45 = [F("___ to a 2022 report, the number has doubled.", "According", "", "fact signal", sk=FO), F("An animal that no longer exists is ___.", "extinct", "", "extinct", sk=FO),
       F("People who hunt animals illegally are ___.", "poachers", "", "poacher", sk=FO), F("Type the word: based on facts, not feelings.", "objective", "o…", "objective", sk="Vocabulary"),
       MC("Which sentence is a fact?", "Scientists estimate that fewer than 100 saola survive.", ["It's a disgrace that we might lose the saola.", "Surely we can do more!"], o="O5", skill=FO, reason="numbers and sources"),
       MC("Which sentence is an opinion?", "I believe every species matters.", ["The saola was discovered in 1992.", "It is listed as critically endangered."], o="O5", skill=FO, reason="I believe …"),
       F("Find the mistake. Type the whole sentence correctly: “The dodo is endangered since 1681.”", "The dodo has been extinct since 1681", "", "extinct + present perfect", sk=FO, d="H"),
       F("Write one opinion sentence about protecting animals. Use I believe, I think or In my opinion.", "/\\b(i believe|i think|in my opinion|surely)\\b[\\s\\S]{5,}/i", "I believe …", "I believe we should protect forests before it is too late.", sk=FO, d="H",
         ans="I believe we should protect forests before it is too late.")]
BANK_45 = {"r": P45[:7], "p": P45[7:]}

# ================================================================== 4.6 verbs + prepositions (Track 23)
T23 = L("Track 23 · Views on zoos", "Six people give their opinions about zoos.", "cup:ge9/track23",
        [{"e": "🐼", "t": "Zoo"}, {"e": "👍", "t": "For"}, {"e": "👎", "t": "Against"}])
L46 = lis([MC("Listen to Track 23. Why does Amir feel sorry for zoo animals?", "they suffer from stress and boredom", ["they eat too much", "they are too cold"], o="O6", skill=VP, reason="they suffer from stress and boredom"),
           MC("Listen again. What did Isla's parents use to do?", "take them to the zoo", ["work at a zoo", "watch nature programmes"], o="O6", skill=LI, reason="My parents used to take us to the zoo"),
           MC("Listen again. What do some zoos specialise in, according to Huyen?", "breeding animals in captivity", ["selling animals", "training animals for films"], o="O6", skill=VP, reason="some zoos specialise in breeding animals in captivity"),
           MC("Listen again. What can good wildlife parks protect animals from, according to Onel?", "habitat loss and poachers", ["visitors", "bad weather"], o="O6", skill=VP, reason="protected from problems such as habitat loss and from being killed by poachers"),
           MC("Listen again. What does Kareem think seeing real animals does?", "makes people more concerned about protecting them", ["makes people afraid", "teaches people to hunt"], o="O6", skill=LI, reason="should make people more concerned about protecting them")], T23)
P46 = [F("Example: Some zoos specialise in breeding pandas.\nNow you: Animals can suffer ___ boredom.", "from", "", "suffer from", sk=VP),
       F("I don't approve ___ keeping wild animals.", "of", "", "approve of", sk=VP), F("I agree ___ Kareem.", "with", "", "agree with", sk=VP),
       F("You should listen ___ the experts.", "to", "", "listen to", sk=VP), F("Zoos have succeeded ___ breeding elephants.", "in", "", "succeed in", sk=VP),
       F("The animals responded ___ their keepers.", "to", "", "respond to", sk=VP),
       F("Type the word: the state of being kept in a cage or enclosure.", "captivity", "c…", "captivity", sk="Vocabulary"),
       F("Parks protect animals ___ poachers.", "from", "", "protect … from", sk=VP), F("The survival of many species depends ___ us.", "on", "", "depend on", sk=VP),
       F("We should concentrate ___ protecting forests.", "on", "", "concentrate on", sk=VP),
       F("Find the mistake. Type the whole sentence correctly: “I don't approve with zoos.”", "I don't approve of zoos|I do not approve of zoos", "", "approve of", sk=VP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Some zoos specialise on breeding tigers.”", "Some zoos specialise in breeding tigers", "", "specialise in", sk=VP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Zoos have succeeded in breed pandas.”", "Zoos have succeeded in breeding pandas", "", "preposition + -ing", sk=VP, d="H"),
       F("Type the word: let an animal go free.", "release", "r…", "release", sk="Vocabulary"),
       F("Type the word: an area with a fence or wall around it.", "enclosure|an enclosure", "e…", "enclosure", sk="Vocabulary"),
       C("Complete the text.", "I don't approve {0} small zoos. Animals suffer {1} stress there. But I agree {2} people who say wildlife parks can protect animals {3} poachers.",
         ["of", "from", "with", "from"], "verbs + prepositions", "of / from / with / from", sk=VP, d="H"),
       F("Practice: It depends ___ the zoo.", "on", "", "depend on", sk=VP),
       F("Write one sentence about zoos with approve of or agree with.", "/\\b(approve of|agree with|disagree with)\\b/i", "I don't approve of …", "I don't approve of keeping elephants in small enclosures.", sk=VP, d="H",
         ans="I don't approve of keeping elephants in small enclosures."),
       F("Write one sentence with suffer from, depend on or specialise in.", "/\\b(suffers? from|depends? on|speciali[sz]es? in|succeeded in|succeeds? in)\\b/i", "Some zoos specialise in …", "Some zoos specialise in protecting rare turtles.", sk=VP, d="H",
         ans="Some zoos specialise in protecting rare turtles."),
       W("Give your opinion about zoos in 3–4 sentences. Use at least three verbs followed by prepositions.",
         [("uses a verb + preposition", "\\b(approve of|agree with|suffer from|depend on|specialise in|succeed in|listen to|respond to|protect \\w+ from|concentrate on)\\b"),
          ("uses three", "(\\b(approve of|agree with|suffer from|suffers from|depend on|depends on|specialise in|succeed in|succeeded in|listen to|respond to|responded to|from|concentrate on)\\b[\\s\\S]*){3}")],
         "I partly agree with people who don't like zoos. Animals often suffer from stress in small cages. However, some parks specialise in breeding endangered species. In my opinion, it depends on how well the animals are looked after.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I agree ___ you.", "with", "", "agree with", sk=VP),
       F("Review: They suffer ___ stress.", "from", "", "suffer from", sk=VP),
       MC("Review: which sentence is correct?", "Some zoos specialise in breeding pandas.", ["Some zoos specialise on breeding pandas.", "Some zoos specialise in breed pandas."], o="O6", skill=VP, reason="specialise in + -ing."),
       ]
BANK_46 = {"r": L46[:2] + P46[0:5], "p": L46[2:] + P46[5:16], "a": P46[16:19], "m": P46[19:]}

# ================================================================== 4.7 essay (light)
P47 = [F("___, zoos help save endangered species. (first point)", "Firstly|First", "", "Firstly", sk=ES), F("___, they teach children about nature. (another point)", "Furthermore|Moreover|In addition", "", "Furthermore", sk=ES),
       F("Some animals adapt well, ___ others become stressed.", "whereas|while", "", "whereas", sk=ES), F("Type the word: the last part of an essay, which sums up.", "conclusion|the conclusion", "c…", "conclusion", sk="Vocabulary"),
       MC("What should the conclusion of a for-and-against essay do?", "sum up and give your opinion", ["add a new argument", "tell a joke"], o="O7", skill=ES, reason="sum up + opinion"),
       MC("Which word introduces a contrast?", "However", ["Furthermore", "Firstly"], o="O7", skill=ES, reason="However"),
       F("Find the mistake. Type the whole sentence correctly: “In conclude, I think zoos are useful.”", "In conclusion, I think zoos are useful", "", "In conclusion", sk=ES, d="H"),
       F("Write the first sentence of a conclusion. Start with On balance or In conclusion.", "/^(on balance|in conclusion)\\b[\\s\\S]{8,}/i", "On balance, …", "On balance, I believe good wildlife parks do more good than harm.", sk=ES, d="H",
         ans="On balance, I believe good wildlife parks do more good than harm.")]
BANK_47 = {"r": P47[:7], "p": P47[7:]}

# ================================================================== 4.9 poetry (Track 24, light)
T24 = L("Track 24 · Poetry: a race", "You will hear a narrative poem about a famous race between two animals.", "cup:ge9/track24",
        [{"e": "🐢", "t": "Tortoise"}, {"e": "🐇", "t": "Hare"}, {"e": "🏁", "t": "Race"}])
L49 = lis([MC("Listen to Track 24. Which animal says the other is slow?", "Hare", ["Tortoise", "Fox"], o="O9", skill=LI, reason="'Tortoise, you're very slow you know.'"),
           MC("Listen again. Who chooses the place for the race?", "Fox", ["Hare", "Tortoise"], o="O9", skill=LI, reason="we'll let Fox choose the place"),
           MC("Listen again. Why doesn't Hare win straight away?", "he falls asleep in the sun", ["he gets lost", "he hurts his leg"], o="O9", skill=PO, reason="fell deep asleep in the sun")], T24)
P49 = [F("Words that end with the same sound ___.", "rhyme", "", "rhyme", sk=PO), F("A group of lines in a poem is a ___.", "stanza", "", "stanza", sk=PO),
       F("The lesson at the end of a fable is the ___.", "moral", "", "moral", sk=PO), F("Type the word: a regular pattern of beats.", "rhythm", "r…", "rhythm", sk="Vocabulary"),
       W("Write a short narrative poem (8–12 lines) about two animals. Include dialogue in speech marks, at least two pairs of rhyming lines, and a moral at the end.",
         [("uses dialogue", "['‘’\"“”][\\s\\S]{3,}['‘’\"“”]"), ("has a moral or lesson", "\\b(moral|lesson|learn|learned|learnt|wins|never|always|remember)\\b")],
         "'I'm the strongest,' said Buffalo, 'the king of the land!'\nThe little Crab answered, 'Then give me a hand.'\nThe Buffalo laughed and he stamped on the ground,\nHe bellowed so loudly, he shook all around.\nThe Crab dug a tunnel, so careful and slow,\nTo bring the cool water to fields far below.\nThe rice began growing, the farmers were glad,\nThey thanked the small Crab for the patience he had.\nThe Buffalo wondered and lowered his head:\n'It's not just your strength, it's your work,' the Crab said.\nMoral: patient hard work wins in the end.",
         words=50, sent=(1, 20), sk="Writing", d="VH")]
BANK_49 = {"r": L49 + P49[:4], "p": P49[4:]}

BANK = {"4.1": BANK_41, "4.2": BANK_42, "4.3": BANK_43, "4.4": BANK_44, "4.5": BANK_45, "4.6": BANK_46, "4.7": BANK_47, "4.9": BANK_49}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 9, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "4.1": R("Science magazine", "Read about how we see colour and notice conjunctions.", "Lesson 4.1 (LB pp. 78–79)", "Do we all see the same colours?",
             [["absorb", "take in"], ["reflect", "send back light"], ["signal", "a message sent by nerves"], ["ultraviolet", "light that humans can't see"]],
             "As you read, find how humans and animals see colour differently.",
             MC("What is the article about?", "how humans and animals see colour", ["how to paint", "rainbows"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("What does a red flower reflect?", "red wavelengths", ["all light", "blue light"], o="O1", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about colour blindness?", 3, 5, "Paragraph 3.", o="O1"),
              ev(MC("What do cones detect?", "red, green and blue light", ["sound", "heat"], o="O1", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("How many types of receptor can the mantis shrimp have?", "up to sixteen", ["three", "one"], o="O1", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 1: “___ light hits a red flower”. Type one word.", "When", "", "when", sk=CJ),
              F("Paragraph 5: “So ___ you and a friend look at the same shade”. Type one word.", "when", "", "when", sk=CJ)],
             W2("Read to write: write two sentences about colour using before, after, when or while.", [("uses a conjunction", "\\b(before|after|when|while)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "When the sun sets, the sky turns orange and pink. After it gets dark, we can't see colours clearly.")),
    "4.2": R("History website", "Read about the history of disease and notice the passive.", "Lesson 4.2 (LB pp. 80–81)", "How have we fought disease?",
             [["germ", "a very small living thing that causes illness"], ["milkmaid", "a woman who milks cows"], ["breakthrough", "an important discovery"], ["campaign", "a planned set of actions"]],
             "As you read, find three important dates.",
             MC("What is the text about?", "the history of fighting disease", ["how to cook healthy food", "a new hospital"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("When was the first vaccine developed?", "in 1796", ["in 1928", "in 1980"], o="O2", skill=PS, reason="Paragraph 3."), 3),
              EVQ("Which paragraph is about penicillin?", 4, 5, "Paragraph 4.", o="O2"),
              ev(MC("Why were ships kept apart?", "to stop disease from spreading", ["to save money", "because of storms"], o="O2", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("Why are scientists still working on new medicines?", "new diseases still appear", ["old medicines are too expensive", "they are bored"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “smallpox was declared ___”. Type one word.", "eradicated", "", "past participle", sk=PS),
              F("Paragraph 4: “penicillin was ___ by accident”. Type one word.", "discovered", "", "past participle", sk=PS)],
             W2("Read to write: write two sentences about a medicine or vaccine. Use the passive.", [("uses the passive", "\\b(is|are|was|were|has been|have been) \\w+(ed|en|n|t)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Vaccines are given to babies in every province. They have been used for more than two hundred years.")),
    "4.3": R("Class blog", "Read a class blog about genetics and notice the present perfect continuous.", "Lesson 4.3 (LB pp. 82–83)", "What makes each of us unique?",
             [["fascinating", "very interesting"], ["instruction", "information about how to do something"], ["press", "push firmly"], ["related", "in the same family"]],
             "As you read, find what the class has been doing.",
             MC("What is the blog about?", "what a class has been learning about genetics", ["a sports competition", "a school trip"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("What does DNA carry?", "the instructions for building a living thing", ["water", "food"], o="O3", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about fingerprints?", 3, 5, "Paragraph 3.", o="O3"),
              ev(MC("What has the teacher been showing them?", "how scientists use DNA to find related animals", ["how to draw animals", "how to catch fish"], o="O3", skill=PPC, reason="Paragraph 4."), 4),
              ev(MC("What does the writer think is amazing?", "every person's DNA is unique", ["elephants are big", "science is easy"], o="O3", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “we've been ___ about DNA and genetics”. Type one word.", "learning", "", "have been + -ing", sk=PPC),
              F("Paragraph 3: “This week we've been ___ experiments with fingerprints”. Type one word.", "doing", "", "have been + -ing", sk=PPC)],
             W2("Read to write: write two sentences about what you have been learning in science.", [("uses have / has been + -ing", "\\b(have|has|'ve|'s) been \\w+ing\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "We've been learning about plants in science this month. Our teacher has been showing us how seeds grow.")),
    "4.4": R("News website", "Read about a young inventor and notice the present perfect active and passive.", "Lesson 4.4 (LB pp. 84–85)", "Can one idea protect farmers and wild animals?",
             [["motion sensor", "a device that notices movement"], ["loudspeaker", "a machine that makes sound louder"], ["crop", "a plant grown for food"], ["neighbour", "a person who lives near you"]],
             "As you read, find what Hoa has done and what has been done to her system.",
             MC("What is the article about?", "a girl whose invention protects farms and elephants", ["a new zoo", "a farm robot"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("What did the elephants eat?", "bananas and rice", ["grass only", "fish"], o="O4", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph explains how the system works?", 3, 5, "Paragraph 3.", o="O4"),
              ev(MC("What do farmers play through the loudspeaker?", "a recording of buzzing bees", ["music", "a lion's roar"], o="O4", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What has happened to the elephants?", "no elephants have been hurt", ["many have been caught", "they have left the park"], o="O4", skill=PPP, reason="Paragraph 4."), 4)],
             [F("Paragraph 4: “the system has been ___ on more than sixty farms”. Type one word.", "installed", "", "has been + past participle", sk=PPP),
              F("Paragraph 5: “Hoa has ___ a national science award”. Type one word.", "won", "", "has + past participle", sk=PPP)],
             W2("Read to write: write two sentences about Hoa's invention. Use one active and one passive sentence.", [("uses the present perfect", "\\b(has|have) (been )?\\w+(ed|en|n|t)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Hoa has helped many farmers in her village. Her system has been installed on more than sixty farms.")),
    "4.5": R("Science report and blog", "Read two texts about the saola and tell the difference between fact and opinion.", "Lesson 4.5 (LB pp. 86–87)", "How do writers show facts and feelings?",
             [["horn", "a hard, pointed part on an animal's head"], ["snare", "a wire trap for catching animals"], ["estimate", "guess a number carefully"], ["disgrace", "something very bad and shameful"]],
             "As you read, mark the facts in Article A and the opinions in Article B.",
             MC("What are both articles about?", "the saola, a rare forest animal", ["unicorns", "a new zoo"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("Where was the saola discovered?", "in the Annamite Mountains", ["in a zoo", "on an island"], o="O5", skill=FO, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is the first one in Article B?", 3, 5, "Paragraph 3.", o="O5"),
              ev(MC("How many saola may survive?", "fewer than 100", ["about 1,000", "none"], o="O5", skill=FO, reason="Paragraph 2."), 2),
              ev(MC("What does the blog writer want for people who set snares?", "prison", ["a warning", "a prize"], o="O5", skill=FO, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “Scientists ___ that fewer than 100 saola may survive.” Type one word.", "estimate", "", "fact signal", sk=FO),
              F("Paragraph 5: “I ___ every species is part of the ecosystem.” Type one word.", "believe", "", "opinion signal", sk=FO)],
             W2("Read to write: write one fact and one opinion about an animal you know.", [("gives an opinion", "\\b(i think|i believe|in my opinion|surely|i feel)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Elephants can live for about seventy years. I think they are the most intelligent animals in the world.")),
    "4.6": R("Class discussion", "Read a class discussion about zoos and notice verbs followed by prepositions.", "Lesson 4.6 (LB pp. 88–89)", "Are zoos good or bad?",
             [["go against", "be opposite to"], ["documentary", "a film about real life"], ["connection", "a feeling of being linked"], ["rare", "not common"]],
             "As you read, decide who is for and who is against zoos.",
             MC("What is the discussion about?", "whether zoos are good or bad", ["how to feed animals", "a trip to the forest"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("What does Lan say animals suffer from?", "stress and boredom", ["hunger", "the cold"], o="O6", skill=VP, reason="Paragraph 1."), 1),
              EVQ("Who talks about documentaries?", 4, 5, "Paragraph 4.", o="O6"),
              ev(MC("What have some zoos succeeded in?", "breeding rare turtles", ["selling animals", "training tigers"], o="O6", skill=VP, reason="Paragraph 2."), 2),
              ev(MC("What does Hoa think about books and TV?", "they don't give the same connection", ["they are better than zoos", "they are boring"], o="O6", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “some zoos specialise ___ breeding endangered animals”. Type one word.", "in", "", "specialise in", sk=VP),
              F("Paragraph 3: “good parks can protect animals ___ poachers”. Type one word.", "from", "", "protect … from", sk=VP)],
             W2("Read to write: whose view do you agree with most? Answer in two sentences.", [("uses agree with", "\\bagree with\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I agree with Vy most of all. Good wildlife parks can protect animals from poachers and teach people.")),
    "4.7": R("Model essay", "Read a model for-and-against essay and notice how it is organised.", "Lesson 4.7 (LB pp. 90–91)", "How do you write a balanced essay?",
             [["captivity", "being kept in a cage or enclosure"], ["otherwise", "if not"], ["repeated", "done again and again"], ["old-fashioned", "not modern"]],
             "As you read, find the paragraph for each part of the essay.",
             MC("What is the essay about?", "whether wild animals should be kept in zoos", ["the best zoo in the world", "elephants in Africa"], o="O7", skill=ES, reason="The whole text."),
             [ev(MC("What does the introduction do?", "asks a question and says there are two sides", ["gives the conclusion", "tells a story"], o="O7", skill=ES, reason="Paragraph 1."), 1),
              EVQ("Which paragraph gives arguments against zoos?", 3, 5, "Paragraph 3.", o="O7"),
              ev(MC("Which example does the writer give of animals bred in zoos?", "turtles and deer", ["lions and tigers", "pandas"], o="O7", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("What does the writer believe should happen to small zoos?", "they should close", ["they should get bigger", "they should be free"], o="O7", skill=ES, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “___, zoos teach children about animals”. Type one word.", "Furthermore", "", "Furthermore", sk=ES),
              F("Paragraph 3: “in the wild, ___ in a zoo they may have very little space”. Type one word.", "whereas", "", "whereas", sk=ES)],
             W2("Read to write: write two sentences for the start of an essay: 'Should pets be allowed in flats?'", [("asks or introduces the topic", "\\b(should|many people|some people|question|debate|arguments)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Many families in cities live in flats and would love to have a pet. But should pets be allowed in small homes?")),
    "4.9": R("Narrative poem", "Read a narrative poem and notice rhyme, rhythm, dialogue and a moral.", "Lesson 4.9 (LB pp. 94–97)", "Who wins: the fast or the patient?",
             [["reeds", "tall grass that grows in water"], ["plank", "a long, flat piece of wood"], ["dart", "a sudden quick movement"], ["wriggle", "twist your body from side to side"]],
             "As you read, find the pairs of rhyming words.",
             MC("What is the poem about?", "a boastful fish and a patient bird", ["a fishing trip", "a race between two birds"], o="O9", skill=RD, reason="The whole text."),
             [ev(MC("What does the Carp boast about?", "being the quickest fish", ["being the biggest fish", "living in the sea"], o="O9", skill=PO, reason="Stanza 1."), 1),
              EVQ("Which stanza tells us the moral?", 5, 5, "Stanza 5.", o="O9"),
              ev(MC("What does the Heron say it is?", "the patient one", ["the quick one", "the king of the lake"], o="O9", skill=PO, reason="Stanza 2."), 2),
              ev(MC("What happens when the Heron moves?", "it catches the Carp for a moment", ["it flies away", "it falls in the water"], o="O9", skill=RD, reason="Stanza 4."), 4)],
             [F("Stanza 1: which word rhymes with 'pond'? Type it.", "beyond", "", "rhyme", sk=PO),
              F("Stanza 3: “The Heron stood still, and still, and ___”. Type one word.", "still", "", "repetition", sk=PO)],
             W2("Read to write: write two rhyming lines about an animal.", [("has two lines or sentences", "[.!?,\\n][\\s\\S]*[.!?]"), ("uses animal words", "\\b\\w+\\b")],
                "The little grey gecko climbed up the wall. It watched the moths dancing and caught them all.")),
}

STOPS = {
    "4.1": [K("O1", "In the article, where are the cones?", "in the retina", "in the brain", "in the skin", "retina."),
            K("O1", "Which word means “light in colour”?", "pale", "deep", "bright", "pale."),
            K("O1", "Which conjunction shows two things at the same time?", "while", "before", "after", "while."),
            K("O1", "We can't see colours ___ it is dark.", "when", "before", "after", "when."),
            K("O1", "Read about the artist ___ you visit the gallery.", "before", "while", "after", "before."),
            K("O1", "___ we were walking home, the sky turned orange.", "While", "Before", "After", "while."),
            K("O1", "Which sentence is correct?", "Before you paint, draw the outline.", "Before you will paint, draw the outline.", "Before painting will you draw.", "present after before.")],
    "4.2": [K("O2", "In the text, when was smallpox declared eradicated?", "in 1980", "in 1796", "in 1928", "1980."),
            K("O2", "Which word means “a medicine that kills bacteria”?", "antibiotic", "vaccine", "quarantine", "antibiotic."),
            K("O2", "Science texts often use the passive because …", "the action is more important", "it is shorter", "it is polite", "focus."),
            K("O2", "Penicillin was ___ by accident.", "discovered", "discover", "discovering", "past participle."),
            K("O2", "Millions of children ___ vaccinated.", "were", "was", "are being been", "were."),
            K("O2", "Malaria is ___ by mosquitoes.", "spread", "spreaded", "spreading", "irregular."),
            K("O2", "Which sentence is correct?", "Smallpox was eradicated in 1980.", "Smallpox eradicated in 1980 by.", "Smallpox was eradicate in 1980.", "passive.")],
    "4.3": [K("O3", "In the blog, what have they been doing with fingerprints?", "experiments", "drawings", "games", "experiments."),
            K("O3", "Which word means “the only one of its kind”?", "unique", "identical", "genetic", "unique."),
            K("O3", "The present perfect continuous is …", "have / has been + -ing", "was / were + -ing", "will be + -ing", "form."),
            K("O3", "We've ___ learning about DNA.", "been", "be", "being", "been."),
            K("O3", "She's been studying ___ September.", "since", "for", "during", "since."),
            K("O3", "I've been reading ___ two hours.", "for", "since", "from", "for."),
            K("O3", "Which question is correct?", "How long have you been learning English?", "How long are you learning English?", "How long you have been learning English?", "question form.")],
    "4.4": [K("O4", "In the article, what do farmers play through the loudspeaker?", "buzzing bees", "music", "a lion's roar", "bees."),
            K("O4", "Which word means “an animal that kills and eats other animals”?", "predator", "livestock", "crop", "predator."),
            K("O4", "The present perfect passive is …", "have / has been + past participle", "have / has + -ing", "was + past participle", "form."),
            K("O4", "The system has ___ installed.", "been", "be", "being", "been."),
            K("O4", "Hoa ___ won an award.", "has", "have", "is", "has."),
            K("O4", "No elephants have been ___.", "hurt", "hurted", "hurting", "irregular."),
            K("O4", "Which sentence is correct?", "Her design has been improved.", "Her design has improved by engineers.", "Her design has been improve.", "passive.")],
    "4.5": [K("O5", "In Article A, how many saola may survive?", "fewer than 100", "about 1,000", "none", "fewer than 100."),
            K("O5", "Which word means “no longer existing”?", "extinct", "vulnerable", "endangered", "extinct."),
            K("O5", "Objective writing uses …", "facts and numbers", "feelings", "jokes", "facts."),
            K("O5", "Which phrase shows an opinion?", "I believe …", "According to a report …", "In 1992 …", "opinion."),
            K("O5", "Which phrase shows a fact?", "Scientists estimate …", "Surely …", "It's a disgrace …", "fact."),
            K("O5", "Grass → deer → tiger is a …", "food chain", "habitat", "species", "food chain."),
            K("O5", "Which article is subjective?", "Article B", "Article A", "neither", "Article B.")],
    "4.6": [K("O6", "In the discussion, who wants people to watch documentaries?", "Tuan", "Lan", "Vy", "Tuan."),
            K("O6", "Which word means “let an animal go free”?", "release", "breed", "keep", "release."),
            K("O6", "After a preposition we use …", "a noun or -ing", "to + verb", "a past participle", "-ing."),
            K("O6", "Animals suffer ___ stress.", "from", "of", "with", "suffer from."),
            K("O6", "I don't approve ___ zoos.", "of", "with", "for", "approve of."),
            K("O6", "Some zoos specialise ___ breeding.", "in", "on", "at", "specialise in."),
            K("O6", "Which sentence is correct?", "I agree with Kareem.", "I agree to Kareem.", "I am agree with Kareem.", "agree with.")],
    "4.7": [K("O7", "In the model essay, what is the writer's overall view?", "good zoos do more good than harm", "all zoos should close", "zoos are perfect", "on balance."),
            K("O7", "Which word means “after thinking about both sides”?", "on balance", "firstly", "furthermore", "on balance."),
            K("O7", "A for-and-against essay ends with …", "a conclusion and your opinion", "a new argument", "a question only", "conclusion."),
            K("O7", "___, zoos help save species. (first point)", "Firstly", "However", "Whereas", "Firstly."),
            K("O7", "___, many animals suffer. (contrast)", "However", "Furthermore", "Firstly", "However."),
            K("O7", "Some animals adapt, ___ others get stressed.", "whereas", "furthermore", "firstly", "whereas."),
            K("O7", "Which is a good conclusion opener?", "On balance, …", "Firstly, …", "Furthermore, …", "On balance.")],
    "4.9": [K("O9", "In the poem, who is patient?", "the Heron", "the Carp", "the reeds", "the Heron."),
            K("O9", "Which word means “a group of lines in a poem”?", "stanza", "rhyme", "moral", "stanza."),
            K("O9", "A narrative poem …", "tells a story", "has no words", "is always funny", "story."),
            K("O9", "'Pond' rhymes with …", "beyond", "pool", "pound", "rhyme."),
            K("O9", "The lesson at the end is the …", "moral", "rhythm", "title", "moral."),
            K("O9", "What does the Carp do at the end?", "wriggles free", "flies away", "wins a race", "“He wriggled free” means that he escaped."),
            K("O9", "What is the moral?", "The patient one wins.", "Fast is always best.", "Birds are clever.", "moral.")],
}

# ------------------------------------------------------------------ Unit Test
T21t = L("Track 21 · DNA and genetics", "A family talks about DNA and genetics.", "cup:ge9/track21", [{"e": "🧬", "t": "DNA"}, {"e": "👆", "t": "Fingerprints"}])
T23t = L("Track 23 · Views on zoos", "Six people give their views on zoos.", "cup:ge9/track23", [{"e": "👍", "t": "For"}, {"e": "👎", "t": "Against"}])
T20t = L("Track 20 · Words for colours", "Two friends talk about colour words.", "cup:ge9/track20", [{"e": "🎨", "t": "Colours"}, {"e": "🏠", "t": "Houses"}])
T22t = L("Track 22 · Clever ideas", "A radio programme about lion lights.", "cup:ge9/track22", [{"e": "🦁", "t": "Lions"}, {"e": "💡", "t": "Lights"}])
LA1 = [MC("What does DNA stand for?", "deoxyribonucleic acid", ["digital nature analysis", "double nucleus acid"], reason="It stands for deoxyribonucleic acid."),
       MC("What is genetics, according to the girl?", "the study of genes and inherited characteristics", ["the study of fingerprints", "the study of the brain"], reason="Genetics is the study of genes and inherited characteristics."),
       MC("How did the girl describe the fingerprint experiment?", "really fun and a bit messy", ["boring", "too difficult"], reason="really fun and a bit messy"),
       C("Complete the summary. (2 marks)", "Even identical {0} have small differences in their genes. The human {1} is the complete DNA profile of a human.", ["twins", "genome"], "", "twins / genome", sk=LI)]
LA2 = [MC("What did Isla like seeing at the zoo?", "animals she had seen in books", ["the restaurants", "the shops"], reason="seeing all the animals that we'd seen in books in real life"),
       MC("Why does Huyen think taking animals from the wild is bad?", "it reduces genetic diversity", ["it costs too much", "animals get lost"], reason="reduces genetic diversity"),
       MC("What does Shashi think people should do if they want to see wild animals?", "take more interest in wildlife around them", ["visit more zoos", "buy pets"], reason="take more interest in the wildlife around them"),
       C("Complete the summary. (2 marks)", "Onel says some zoos breed endangered species to {0} them into the wild, which helps save animals from {1}.", ["release", "extinction"], "", "release / extinction", sk=LI)]
LB1 = [MC("In some languages, how many colour words do people commonly use?", "five", ["eleven", "two"], reason="in some languages there are just five colour words"),
       MC("What do the friends decide to do?", "an experiment to see if they see the same colours", ["paint a picture", "go to an art gallery"], reason="Shall we do an experiment?"),
       MC("How does Girl 1 describe the house on the left?", "yellowish-brown", ["pale orange", "deep yellow"], reason="I'd describe that colour as yellowish-brown"),
       C("Complete the summary. (2 marks)", "Girl 2 says the house on the right is pale {0}, but Girl 1 says it is deep {1}.", ["orange", "yellow"], "", "orange / yellow", sk=LI)]
LB2 = [MC("How are the lights powered now?", "by the sun", ["by petrol", "by batteries only"], reason="They are now solar-powered"),
       MC("What did Richard break when he was a child?", "his mum's radio", ["a TV", "a phone"], reason="he broke his mum's radio"),
       MC("How much was each cow worth?", "about $1000", ["about $100", "about $10,000"], reason="each cow being worth about $1000"),
       C("Complete the summary. (2 marks)", "Before the lights, lion attacks happened on a {0} basis. After the lights were installed, the family had no more {1}.", ["daily", "problems"], "", "daily / problems", sk=LI)]
TXA = """The Mosquito Factory
In a laboratory in Ho Chi Minh City, scientists have been breeding millions of mosquitoes. But these mosquitoes are not dangerous – they are helping to fight disease.
The insects carry a natural bacteria called Wolbachia. When these mosquitoes are released, they pass the bacteria to wild mosquitoes, which then find it much harder to spread dengue fever.
Since the project began, the mosquitoes have been released in several cities. In some areas, cases of dengue have fallen dramatically.
Not everyone was happy at first. 'People were worried when they heard that scientists were releasing mosquitoes,' says one researcher. 'We had to explain the science very carefully before they agreed.'"""
TXB = """The Turtle Hospital
On a quiet beach in central Vietnam, a small hospital has been treating injured sea turtles for ten years.
Most of the turtles are brought in by fishermen. They have been caught in nets or have swallowed plastic. After they arrive, vets clean their wounds and give them medicine.
Some turtles stay for months while their shells heal. When they are strong enough, they are released at the same beach where they were found. More than 300 turtles have been returned to the sea.
The volunteers say the most important work is education. 'Every child who visits learns why plastic is dangerous,' says the head vet. 'That protects more turtles than we could ever treat.'"""
RA = [MC("Where is the laboratory?", "in Ho Chi Minh City", ["in Hanoi", "in Hue"], reason="In a laboratory in Ho Chi Minh City"),
      MC("What have scientists been doing?", "breeding millions of mosquitoes", ["killing all mosquitoes", "making medicine"], reason="scientists have been breeding millions of mosquitoes"),
      MC("What do the mosquitoes carry?", "a natural bacteria called Wolbachia", ["a poison", "a virus"], reason="a natural bacteria called Wolbachia"),
      MC("Which disease does the project fight?", "dengue fever", ["malaria", "smallpox"], reason="spread dengue fever"),
      MC("How did people feel at first?", "worried", ["excited", "bored"], reason="People were worried"),
      F("In paragraph 3, which word means 'very much'? Type it.", "dramatically", "", "dramatically", sk=RD),
      C("Evidence (2 marks): are these mosquitoes dangerous? Type yes or no, then copy the words that show it.", EV, ["no", "/these mosquitoes are not dangerous/i || these mosquitoes are not dangerous"], "", "no – “these mosquitoes are not dangerous”.", sk=RD),
      C("Evidence (2 marks): did the scientists explain the project to people? Type yes or no, then copy the words that show it.", EV, ["yes", "/we had to explain the science very carefully/i || We had to explain the science very carefully"], "", "yes – “We had to explain the science very carefully”.", sk=RD)]
RB = [MC("How long has the hospital been treating turtles?", "for ten years", ["for one year", "for fifty years"], reason="for ten years"),
      MC("Who brings most of the turtles?", "fishermen", ["tourists", "children"], reason="brought in by fishermen"),
      MC("What has happened to many turtles?", "they have been caught in nets or have swallowed plastic", ["they have been sold", "they have got lost"], reason="caught in nets or have swallowed plastic"),
      MC("Where are the turtles released?", "at the beach where they were found", ["in a zoo", "in a river"], reason="at the same beach where they were found"),
      MC("How many turtles have been returned to the sea?", "more than 300", ["about 30", "3,000"], reason="More than 300 turtles"),
      F("In paragraph 2, which word means 'injuries'? Type it.", "wounds", "", "wounds", sk=RD),
      C("Evidence (2 marks): do some turtles stay at the hospital a long time? Type yes or no, then copy the words that show it.", EV, ["yes", "/some turtles stay for months/i || Some turtles stay for months"], "", "yes – “Some turtles stay for months”.", sk=RD),
      C("Evidence (2 marks): do the volunteers think treating turtles is the most important work? Type yes or no, then copy the words that show it.", EV, ["no", "/the most important work is education/i || the most important work is education"], "", "no – “the most important work is education”.", sk=RD)]
GA = [F("Use of English: We can't see colours ___ it is dark.", "when", "", "when", sk=CJ), F("Use of English: Penicillin was ___ in 1928. (discover)", "discovered", "", "discovered", sk=PS),
      F("Use of English: We've been ___ about DNA. (learn)", "learning", "", "learning", sk=PPC), F("Use of English: The system has been ___. (install)", "installed", "", "installed", sk=PPP),
      F("Use of English: ___ to the report, numbers have fallen.", "According", "", "According", sk=FO), F("Use of English: Animals suffer ___ stress.", "from", "", "from", sk=VP),
      F("Use of English: ___, zoos teach children. (another point)", "Furthermore|Moreover|In addition", "", "Furthermore", sk=ES), F("Use of English: 'Pond' rhymes with 'be___'.", "yond", "", "beyond", sk=PO),
      F("Use of English: She's been studying ___ September.", "since", "", "since", sk=PPC),
      MC("Use of English: Choose the correct sentence.", "Some zoos specialise in breeding pandas.", ["Some zoos specialise on breeding pandas.", "Some zoos specialise in breed pandas."], reason="specialise in + -ing")]
GB = [F("Use of English: Birds look for food ___ they are flying.", "while", "", "while", sk=CJ), F("Use of English: Smallpox ___ eradicated in 1980.", "was", "", "was", sk=PS),
      F("Use of English: How long have you ___ waiting?", "been", "", "been", sk=PPC), F("Use of English: Hoa has ___ an award. (win)", "won", "", "won", sk=PPP),
      F("Use of English: I ___ every species matters. (opinion)", "believe|think", "", "believe", sk=FO), F("Use of English: I don't approve ___ small cages.", "of", "", "of", sk=VP),
      F("Use of English: Some animals adapt, ___ others get stressed.", "whereas|while", "", "whereas", sk=ES), F("Use of English: A group of lines in a poem is a ___.", "stanza", "", "stanza", sk=PO),
      F("Use of English: I agree ___ you.", "with", "", "with", sk=VP),
      MC("Use of English: Choose the correct sentence.", "The lights have been installed on many farms.", ["The lights have installed on many farms.", "The lights has been installed on many farms."], reason="have been + past participle")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about something you have been doing this week. Use the present perfect continuous.",
            [("uses have / has been + -ing", "\\b(have|has|'ve|'s) been \\w+ing\\b"), ("adds detail", "\\b\\w+\\b[\\s\\S]{15,}")],
            "I've been practicing the guitar every evening this week.", words=6, sent=(1, 1), o="O3", hint="I've been … -ing …")
    q28 = W("Q28 (2 marks). Write TWO sentences about zoos: one with a verb + preposition (approve of, suffer from, specialise in …) and one with whereas or however.",
            [("verb + preposition", "\\b(approve of|agree with|suffer from|depend on|specialise in|succeed in|protect \\w+ from|respond to)\\b"), ("contrast word", "\\b(whereas|however|while|on the other hand)\\b")],
            "Some zoos specialise in breeding rare animals. However, many animals suffer from boredom in small cages.", words=14, sent=(2, 2), o="O6", hint="… specialise in … · However, …")
    q29 = W("Q29 (6 marks). Write a for-and-against essay (100–120 words): 'Should students be allowed to use phones in science lessons?' Include an introduction, arguments for, arguments against and a conclusion with your opinion.",
            [("Content: arguments for", "\\b(help|useful|research|calculator|photos|learn|information|camera)\\b"), ("Content: arguments against", "\\b(distract|games|social media|cheat|noise|attention|waste)\\b"),
             ("Organisation: introduction", "^.{0,200}\\?"), ("Organisation: conclusion", "\\b(in conclusion|on balance|to sum up|overall)\\b"),
             ("Language: linking words", "\\b(firstly|furthermore|however|on the other hand|whereas|in addition)\\b"), ("Language: opinion phrase", "\\b(i believe|i think|in my opinion)\\b")],
            "Should students be allowed to use phones in science lessons? Many schools are discussing this question. Firstly, phones can be very useful. Students can take photos of experiments, look up information quickly and use them as calculators. Furthermore, some apps help students to understand difficult ideas. However, phones can also distract students. Some may play games or check social media instead of listening. On the other hand, teachers could set clear rules about when phones may be used. In conclusion, I believe phones should be allowed in science lessons, but only for specific tasks. On balance, they can help students learn if they are used sensibly.",
            words=90, sent=(6, 16), o="O7", hint="Firstly, … Furthermore, … However, … In conclusion, …")
    return [q27, q28, q29]


TESTS = {4: (paper((T21t, LA1), (T23t, LA2), TXA, RA, GA, writing_set()), paper((T20t, LB1), (T22t, LB2), TXB, RB, GB, writing_set()))}
