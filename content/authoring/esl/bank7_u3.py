# -*- coding: utf-8 -*-
"""Camday ESL Stage 7 · Unit 3 What we wear, what we waste: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE7 recordings (Tracks 17–26); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

MV, MF, CA, MO, PM = "Multi-word verbs", "Past simple and made of / from", "Comparative adverbs", "Modal verbs of obligation", "Present passive with modals"
NP, FL, PS = "Numbers in a speech", "Formal letters", "Personification"

# ================================================================== 3.1 multi-word verbs (Track 17 + repeat)
T17 = L("Track 17 · Shopping for clothes", "A reporter asks Amani and Milan about clothes and shopping.", "cup:ge7/track17",
        [{"e": "🛍️", "t": "Amani"}, {"e": "👟", "t": "Milan"}, {"e": "📸", "t": "Family photos"}])
L31 = lis([MC("Listen to Track 17. Where is the reporter?", "at a shopping centre", ["at a school", "at a wedding"], o="O1", skill=LI, reason="We're at the Westway Shopping Centre."),
           MC("Listen again. Why does Amani love shopping for clothes?", "she loves fashion", ["her mum pays", "it's quick"], o="O1", skill=LI, reason="I love shopping for clothes because I love fashion."),
           MC("Listen again. Is Amani tidy?", "No – her mum complains about her room.", ["Yes, very tidy.", "Yes, she folds everything."], o="O1", skill=LI, reason="I'm not very tidy. My mum complains all the time."),
           F("Listen again. How many pairs of trainers has Milan got? Type a number.", "2|two", "", "Only two.", sk=LI),
           MC("Listen again. How does Milan buy new trainers?", "online", ["with his mum", "at a market"], o="O1", skill=LI, reason="I just go online and find the ones I like.")], T17)
LR31 = REP("Track 17: everyday phrases. Listen, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge7/track17-1", "I often go window-shopping with my friends after school.", "Window-shopping means looking in shops without ___. Type one word.", "buying", "Do they pay?", "window-shopping = looking, not buying", ("🪟", "Window-shopping")),
            seg("cup:ge7/track17-2", "Sometimes we go into the shops just to try things on.", "Type the multi-word verb you hear: try things ___.", "on", "try … on", "try things on", ("👗", "Try on")),
            seg("cup:ge7/track17-3", "When I get something new for a family party or a wedding or something like that, I put it on as soon as I get home.", "Where does the pronoun go? Type: put ___ on.", "it", "put + pronoun + on", "put it on", ("🧥", "Put on")),
            seg("cup:ge7/track17-4", "She says, \"Why don't you put things away?\"", "Type the small word after 'put things'.", "away", "put … away", "put things away", ("🧺", "Put away")),
            seg("cup:ge7/track17-5", "Do you dress up for those? Not if I can help it.", "Does Milan like dressing up? Type yes or no.", "no", "Not if I can help it!", "Not if I can help it = I try not to.", ("🤵", "Dress up"))], o="O1")
P31 = [F("Example: It's cold. Put your coat on. → Put it on.\nNow you: Your laces are undone. Do ___ up.", "them", "pronoun before the small word", "Do them up.", (("up them", "With a pronoun: do them up."),), sk=MV),
       F("These jeans look nice. Can I try ___ on?", "them", "", "try them on", sk=MV),
       F("Take ___ your shoes before you come in.", "off", "", "take off = stop wearing", (("on", "take off, not take on."),), sk=MV),
       F("Please hang your jacket ___ on the hook.", "up", "", "hang up", sk=MV),
       F("Put your clothes ___ in the wardrobe, please.", "away", "", "put away", sk=MV),
       F("Do you ___ up for weddings? (wear smart clothes)", "dress", "", "dress up", sk=MV),
       F("It's raining. Put ___ your raincoat.", "on", "", "put on", sk=MV),
       # Practice
       F("Rewrite with a pronoun: Put on your hat. → Put ___ on.", "it", "", "Put it on.", sk=MV),
       F("Rewrite with a pronoun: Take off your trainers. → Take ___ off.", "them", "", "Take them off.", sk=MV),
       F("Find the mistake. Type the whole sentence correctly: “I tried on it, but it was too small.”", "I tried it on, but it was too small|I tried it on but it was too small", "", "try it on", sk=MV, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Can you do up them for me?”", "Can you do them up for me", "", "do them up", sk=MV, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Put away them, please.”", "Put them away, please|Put them away please", "", "put them away", sk=MV, d="H"),
       F("Type the word: the part of a shirt that goes round your neck.", "collar", "c…", "collar", sk="Vocabulary"),
       F("Type the word: strings that you tie to close your shoes.", "laces", "l…", "laces", sk="Vocabulary"),
       C("Complete the message with on, off, up and away.", "Mum says: Take {0} your wet socks, hang your coat {1}, put your toys {2} and put {3} your pyjamas!",
         ["off", "up", "away", "on"], "stop wearing / hook / back in place / start wearing", "off / up / away / on", sk=MV, d="H"),
       # Advanced
       F("Answer with a full sentence: What do you put on when it's cold?", "/\\bput\\s+(on\\s+\\w+|\\w+(\\s+\\w+)?\\s+on)\\b/i", "I put on …", "I put on my warm jacket.", sk=MV, d="H", ans="I put on my warm jacket"),
       F("Write one sentence about what you do with your clothes at night. Use put away or hang up.", "/\\b(put|hang)\\s+(\\w+\\s+){0,2}(away|up)\\b|\\b(put away|hang up)\\b/i", "I hang my …", "I hang my shirt up and put my socks away.", sk=MV, d="H",
         ans="I hang my shirt up and put my socks away"),
       W("Write 3–4 sentences about what you wear after school and how you look after your clothes. Use three multi-word verbs (put on, take off, do up, try on, hang up, put away, dress up).",
         [("uses three multi-word verbs", "(\\b(put|take|do|try|hang|dress)\\b[\\s\\S]{0,25}?\\b(on|off|up|away)\\b[\\s\\S]*){3}"), ("names clothes", "shirt|jeans|hoodie|t-shirt|trainers|shoes|jacket|uniform|tracksuit|socks|dress")],
         "When I get home, I take off my uniform and hang it up. Then I put on a T-shirt and tracksuit bottoms. I don't like shirts with buttons to do up.", words=24, sent=(3, 5), sk="Writing", d="VH",
         hint="Plan: when you get home → what you put on → what you do with your uniform. Check: pronoun before on / off / up / away."),
       # More
       F("Review: Can I try ___ jacket on?", "this|the|that", "", "try this jacket on", sk=MV),
       F("Review: Your shirt is open. Do it ___.", "up", "", "do it up", sk=MV),
       MC("Review: which sentence is correct?", "I put them away.", ["I put away them.", "I away put them."], o="O1", skill=MV, reason="With a pronoun: put them away."),
       ]
BANK_31 = {"r": L31[:2] + P31[0:5], "p": L31[2:] + [LR31] + P31[5:15], "a": P31[15:18], "m": P31[18:]}

# ================================================================== 3.2 past simple / made of (Track 18)
T18 = L("Track 18 · Clothes in Ancient China", "A museum guide talks about clothes and jewellery in Ancient China.", "cup:ge7/track18",
        [{"e": "🏯", "t": "Ancient China"}, {"e": "🪡", "t": "Silk"}, {"e": "🔗", "t": "A belt buckle"}])
L32 = lis([MC("Listen to Track 18. What was clothing in Ancient China?", "a status symbol", ["a secret", "a game"], o="O2", skill=LI, reason="Clothing in Ancient China was a status symbol."),
           F("Listen again. What did poor people make their clothes from? Type one word.", "hemp", "a plant fibre", "Poor people made their clothes from hemp.", sk=LI),
           MC("Listen again. Who wore clothes made of silk?", "people of higher status", ["poor people", "only children"], o="O2", skill=LI, reason="People of higher status wore clothes made of silk."),
           F("Listen again. Only the emperor could wear one colour. Which colour? Type one word.", "yellow", "", "Only the emperor could wear yellow.", sk=LI),
           MC("Listen again. What was the most important jewellery for men?", "the buckle on their belt", ["a gold ring", "a necklace"], o="O2", skill=LI, reason="The most important jewellery for men was the buckle on their belt.")], T18)
P32 = [F("Example: Egyptian clothes were made of linen.\nNow you: Rich people ___ (wear) jewellery made of gold.", "wore", "wear is irregular", "wore", (("weared", "wear → wore."),), sk=MF),
       F("Most clothes in Ancient Egypt ___ made of linen.", "were", "plural, past", "were", (("was", "Clothes is plural: were."),), sk=MF),
       F("This belt is made ___ leather. (you can see the leather)", "of", "", "made of", (("from", "You can still see the leather: made of."),), sk=MF),
       F("Paper is made ___ wood. (the wood has changed)", "from", "", "made from", (("of", "The wood has changed: made from."),), sk=MF),
       F("Poor people ___ (make) their clothes from hemp.", "made", "", "made", (("maked", "make → made."),), sk=MF),
       F("Only the emperor ___ (can) wear yellow.", "could", "", "could", sk=MF),
       F("___ Egyptian men wear make-up?", "Did", "", "Did … wear?", (("Were", "An action verb → Did."),), sk=MF),
       # Practice
       F("Sandals ___ (not be) common in Ancient Egypt.", "weren't|were not", "", "weren't", sk=MF),
       F("Rich people ___ (shave) their heads and wore wigs.", "shaved", "", "shaved", sk=MF),
       F("What ___ the wigs made of?", "were", "", "What were they made of?", sk=MF),
       F("Find the mistake. Type the whole sentence correctly: “The jewellery were made from gold.”", "The jewellery was made of gold", "", "Jewellery is uncountable: was; you can see the gold: made of.", sk=MF, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Did the pharaoh wore sandals?”", "Did the pharaoh wear sandals", "", "Did + base verb.", sk=MF, d="H"),
       F("Type the word: a soft, shiny cloth made by silkworms.", "silk", "s…", "silk", sk="Vocabulary"),
       F("Type the word: false hair that you wear on your head.", "wig|a wig", "w…", "wig", sk="Vocabulary"),
       C("Complete the museum label.", "This bracelet {0} (belong) to a rich woman. It is made {1} gold and blue stones. People {2} (believe) that the colour blue {3} (protect) them.",
         ["belonged", "of", "believed", "protected"], "past simple / made of", "belonged / of / believed / protected", sk=MF, d="H"),
       # Advanced
       F("Answer in a full sentence: What is your school bag made of?", "/\\b(it'?s|it is|my (school )?bag is)\\s+made\\s+(of|from)\\s+\\w+/i", "It's made of …", "It's made of nylon.", sk=MF, d="H", ans="It's made of nylon"),
       F("Write one sentence about what people wore in the past in your country. Use the past simple.", "/\\b(wore|were|was|made|used)\\b/i", "People wore …", "In the past, women in Vietnam wore the ao tu than.", sk=MF, d="H",
         ans="In the past, women in Vietnam wore long silk dresses"),
       W("Write 3–4 sentences comparing clothes in the past and today. Use the past simple and made of / made from.",
         [("uses the past simple", "\\b(wore|were|was|made|had|used|didn't)\\b"), ("uses made of or made from", "made (of|from)"), ("compares with today", "today|now|nowadays")],
         "In Ancient Egypt, most clothes were made of linen. People didn't wear shoes very often. Today, many clothes are made of cotton or polyester, and almost everyone wears shoes.",
         words=24, sent=(3, 5), sk="Writing", d="VH", hint="Past → what people wore and what it was made of. Today → what we wear now."),
       F("Review: The scarab ___ (be) a lucky symbol.", "was", "", "was", sk=MF),
       F("Review: Glass is made ___ sand.", "from", "", "made from", sk=MF),
       MC("Review: which sentence is correct?", "Their sandals were made of leather.", ["Their sandals was made of leather.", "Their sandals made of leather were."], o="O2", skill=MF, reason="Plural → were made of."),
       ]
BANK_32 = {"r": L32[:2] + P32[0:5], "p": L32[2:] + P32[5:15], "a": P32[15:18], "m": P32[18:]}

# ================================================================== 3.3 comparative adverbs (Tracks 19, 20)
T19 = L("Track 19 · A clothes quiz (Part 1)", "Lian and her brother Hao answer a magazine quiz about clothes.", "cup:ge7/track19", [{"e": "📰", "t": "A quiz"}, {"e": "👧", "t": "Lian"}, {"e": "👦", "t": "Hao"}])
T20 = L("Track 20 · A clothes quiz (Part 2)", "Lian and Hao talk about what their clothes and accessories are made of.", "cup:ge7/track20", [{"e": "👖", "t": "Jeans"}, {"e": "⌚", "t": "A watch"}, {"e": "📿", "t": "A bracelet"}])
L33 = lis([MC("Listen to Track 19. Does Hao enjoy shopping for clothes?", "No – he thinks it's a waste of time.", ["Yes, he loves it.", "Only with his sister."], o="O3", skill=LI, reason="It's such a waste of time."),
           MC("Listen again. Why doesn't Hao always try clothes on?", "he knows his size", ["the shop is too busy", "he doesn't like mirrors"], o="O3", skill=LI, reason="You know your size so you know it will fit."),
           MC("Listen again. How does Lian feel about dressing up?", "She loves it.", ["She hates it.", "She doesn't mind it."], o="O3", skill=LI, reason="I love it!")], T19) + \
      lis([F("Listen to Track 20. What are jeans and T-shirts made of? Type one word.", "cotton", "", "They're made of cotton.", sk=LI),
           MC("Listen again. What is Lian's friendship bracelet made of?", "thread", ["metal", "leather"], o="O3", skill=LI, reason="It's made of thread."),
           F("Listen again. What is Hao's belt made of? Type one word.", "leather", "", "It's made of leather.", sk=LI)], T20)
P33 = [F("Example: Long shops fast. Mai shops more slowly.\nNow you: Hao shops ___ (fast) than his sister.", "faster", "short adverb + -er", "faster", (("more fast", "Short adverb: faster."), ("more faster", "Never more + -er.")), sk=CA),
       F("Lian chooses clothes ___ (carefully) than Hao.", "more carefully", "-ly → more …", "more carefully", (("carefullier", "-ly adverbs use more."),), sk=CA),
       F("My dad dresses ___ (well) than my uncle.", "better", "", "better", (("more well", "well → better."),), sk=CA),
       F("I fold my clothes ___ (neatly) than my brother.", "more neatly", "", "more neatly", sk=CA),
       F("Cotton dries ___ (slowly) than polyester.", "more slowly", "", "more slowly", sk=CA),
       F("My little sister dresses ___ (badly) than me.", "worse", "", "worse", (("badlier", "badly → worse."),), sk=CA),
       F("I buy clothes ___ (often) than before. (= not as often)", "less often", "", "less often", sk=CA),
       # Practice
       F("Mai's clothes last ___ (long) than Long's.", "longer", "", "longer", sk=CA),
       F("Online shopping arrives ___ (quickly) than I expect.", "more quickly", "", "more quickly", sk=CA),
       F("Who works ___ (hard) in your family?", "harder", "", "harder", sk=CA),
       F("Find the mistake. Type the whole sentence correctly: “She dresses more better than me.”", "She dresses better than me", "", "better, not more better.", sk=CA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He packs his bag more quick than me.”", "He packs his bag more quickly than me", "", "-ly adverb: more quickly.", sk=CA, d="H"),
       F("Type the word: made by people, not natural.", "synthetic", "s…", "synthetic", sk="Vocabulary"),
       F("Type the word: owned by someone else before.", "second-hand|secondhand", "s…-h…", "second-hand", sk="Vocabulary"),
       C("Compare the twins.", "Long shops {0} (fast) than Mai, but Mai shops {1} (carefully). Her clothes last {2} (long), and she dresses {3} (well).",
         ["faster", "more carefully", "longer", "better"], "short → -er; -ly → more; well → better", "faster / more carefully / longer / better", sk=CA, d="H"),
       # Advanced
       F("Answer with a full sentence: Who in your family gets ready faster than you?", "/\\b(faster|more quickly)\\b/i", "My … gets ready faster than me.", "My brother gets ready faster than me.", sk=CA, d="H",
         ans="My brother gets ready faster than me"),
       F("Write one sentence comparing how you and a friend look after your clothes. Use more carefully or more neatly.", "/\\bmore\\s+(carefully|neatly|tidily)\\b/i", "My friend … more carefully than me.",
         "My friend folds her clothes more neatly than me.", sk=CA, d="H", ans="My friend folds her clothes more neatly than me"),
       W("Write 3–4 sentences comparing how two people you know shop for or look after clothes. Use three comparative adverbs.",
         [("uses three comparative adverbs", "(\\b(\\w+er|more \\w+ly|less \\w+|better|worse)\\b[\\s\\S]*){3}"), ("uses than", "\\bthan\\b")],
         "My sister shops more often than me. She chooses clothes more carefully, and she dresses better. I get ready faster than her!", words=20, sent=(3, 5), sk="Writing", d="VH",
         hint="Choose two people. Compare: how often, how carefully, how fast, how well."),
       F("Review: He runs ___ (fast) than his brother.", "faster", "", "faster", sk=CA),
       F("Review: She speaks ___ (clearly) than before.", "more clearly", "", "more clearly", sk=CA),
       MC("Review: which sentence is correct?", "Lian chooses more carefully than Hao.", ["Lian chooses carefullier than Hao.", "Lian chooses more careful than Hao."], o="O3", skill=CA, reason="-ly adverb → more carefully."),
       ]
BANK_33 = {"r": L33[:2] + P33[0:5], "p": L33[2:] + P33[5:15], "a": P33[15:18], "m": P33[18:]}

# ================================================================== 3.4 must / have to / ought to / need to (Tracks 22, 23)
T22 = L("Track 22 · Think globally, act locally", "A reporter asks three young people what 'think globally, act locally' means to them.", "cup:ge7/track22",
        [{"e": "🌍", "t": "The world"}, {"e": "🚲", "t": "Cycling"}, {"e": "👕", "t": "Fashion"}])
T23 = L("Track 23 · What can we do?", "Three friends discuss plastic bottles and clothes.", "cup:ge7/track23", [{"e": "🧴", "t": "Plastic bottles"}, {"e": "🌊", "t": "The sea"}, {"e": "👖", "t": "Jeans"}])
L34 = lis([MC("Listen to Track 22. According to the first girl, what must we cut down on?", "the things we use every day, like plastic cups and bottles", ["school homework", "electricity at night"], o="O4", skill=LI,
              reason="we must cut down on the things we use every day like plastic cups and plastic bottles"),
           MC("Listen again. What does the boy say we could do instead of going everywhere by car?", "cycle more", ["fly less", "take a taxi"], o="O4", skill=LI, reason="we could cycle more instead of going everywhere by car"),
           F("Listen again. The fashion industry is responsible for about ___ percent of global carbon emissions. Type a number.", "10|ten", "", "about 10 percent", sk=LI)], T22) + \
      lis([MC("Listen to Track 23. What does the boy say you don't need to do?", "buy a new plastic bottle every day", ["go to school", "drink water"], o="O4", skill=LI, reason="You don't need to buy a new plastic bottle every day."),
           MC("Listen again. What does Girl 2 think people should do?", "buy a few really good things that will last", ["buy more clothes", "stop wearing jeans"], o="O4", skill=LI, reason="It's better to buy a few really good things that you like and that will last.")], T23)
P34 = [F("Example: We must cut down on plastic. (necessary)\nNow you: You ___ drop litter in the park. (not allowed)", "mustn't|must not", "not allowed", "mustn't", (("don't have to", "Not allowed → mustn't."),), sk=MO),
       F("You ___ buy water. You can bring your own bottle. (not necessary)", "don't have to|don't need to|needn't", "", "don't have to", (("mustn't", "Not necessary → don't have to."),), sk=MO),
       F("We ___ to cycle more. (a good idea)", "ought", "ought to", "ought to", sk=MO),
       F("Everyone ___ to reuse and recycle more. (necessary)", "needs|has", "", "needs to", sk=MO),
       F("I've ___ to remember my water bottle tomorrow.", "got", "", "I've got to", sk=MO),
       F("___ we have to recycle these cans?", "Do", "", "Do we have to …?", sk=MO),
       F("You ___ put batteries in the normal bin. It's dangerous.", "mustn't|must not", "", "mustn't", sk=MO),
       # Practice
       F("She ___ (have to) walk to school because the bus has stopped.", "has to", "she → has to", "has to", (("have to", "She → has to."),), sk=MO),
       F("We ___ (not have to) wear uniform on Fridays.", "don't have to|do not have to", "", "don't have to", sk=MO),
       F("Rewrite with ought to: You should turn off the lights. → You ___ turn off the lights.", "ought to", "", "ought to", sk=MO),
       F("Find the mistake. Type the whole sentence correctly: “You mustn't to waste water.”", "You mustn't waste water|You must not waste water", "", "mustn't + base verb.", sk=MO, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He have to recycle the bottles.”", "He has to recycle the bottles", "", "He → has to.", sk=MO, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “We ought cycle more.”", "We ought to cycle more", "", "ought to + verb.", sk=MO, d="H"),
       F("Type the word: dirty or harmful things in the air, water or land.", "pollution", "p…", "pollution", sk="Vocabulary"),
       C("Complete the Green Club rules.", "You {0} drop litter (not allowed). You {1} bring your own bottle (necessary). You {2} buy a new one (not necessary). We {3} to walk to school more (a good idea).",
         ["mustn't", "must", "don't have to", "ought"], "not allowed / necessary / not necessary / a good idea", "mustn't / must / don't have to / ought", sk=MO, d="H"),
       # Advanced
       F("Write one rule for your classroom with mustn't.", "/\\b(you|we|students)\\s+(mustn't|must not)\\s+\\w+/i", "You mustn't …", "You mustn't leave the lights on.", sk=MO, d="H", ans="You mustn't leave the lights on"),
       F("Write one piece of advice about the environment with ought to.", "/\\bought to\\s+\\w+/i", "We ought to …", "We ought to use less plastic.", sk=MO, d="H", ans="We ought to use less plastic"),
       W("What can students at your school do for the environment? Write 3–4 sentences. Use must, mustn't, don't have to and ought to.",
         [("uses must or have to", "\\b(must|have to|has to|need to|'ve got to)\\b(?! not)"), ("uses mustn't", "mustn't|must not"), ("uses don't have to / needn't", "don't have to|doesn't have to|needn't|don't need to"),
          ("uses ought to or should", "ought to|should")],
         "We must recycle paper and plastic. We mustn't leave the lights on in empty rooms. We don't have to buy water in plastic bottles. We ought to walk or cycle to school.",
         words=26, sent=(3, 5), sk="Writing", d="VH", hint="necessary → must; not allowed → mustn't; not necessary → don't have to; good idea → ought to."),
       F("Review: You ___ wear a coat today. It's warm. (not necessary)", "don't have to|don't need to|needn't", "", "don't have to", sk=MO),
       F("Review: Visitors ___ touch the animals. (not allowed)", "mustn't|must not", "", "mustn't", sk=MO),
       MC("Review: which sentence means 'it is not necessary'?", "You don't have to come.", ["You mustn't come.", "You must come."], o="O4", skill=MO, reason="don't have to = not necessary."),
       ]
BANK_34 = {"r": L34[:2] + P34[0:5], "p": L34[2:] + P34[5:15], "a": P34[15:18], "m": P34[18:]}

# ================================================================== 3.5 present passive with modals
P35 = [F("Example: People can recycle bottles. → Bottles can be recycled.\nNow you: Old clothes should ___ reused.", "be", "modal + be + past participle", "should be reused", (("been", "After a modal: be."),), sk=PM),
       F("Plastic bottles can be ___ (recycle).", "recycled", "", "can be recycled", (("recycle", "Past participle: recycled."),), sk=PM),
       F("Shoes can be ___ (make) from plastic bottles.", "made", "", "made", (("maked", "make → made."),), sk=PM),
       F("Batteries ___ be thrown in the normal bin. (not allowed)", "must not|mustn't", "", "must not be thrown", sk=PM),
       F("Glass ___ be recycled many times. (possible)", "can", "", "can be recycled", sk=PM),
       F("Food waste can be ___ (turn) into compost.", "turned", "", "turned", sk=PM),
       F("This jacket should be ___ (wash) at 30 degrees.", "washed", "", "washed", sk=PM),
       # Practice
       F("Rewrite in the passive: People should reuse bags. → Bags ___.", "should be reused", "", "Bags should be reused.", sk=PM),
       F("Rewrite in the passive: We can mend old jeans. → Old jeans ___.", "can be mended", "", "Old jeans can be mended.", sk=PM),
       F("Rewrite in the passive: You must not throw plastic into the sea. → Plastic ___ into the sea.", "must not be thrown|mustn't be thrown", "", "Plastic must not be thrown into the sea.", sk=PM, d="H"),
       F("Make a question: can / old phones / recycle? → ___ old phones be recycled?", "Can", "", "Can old phones be recycled?", sk=PM),
       F("Find the mistake. Type the whole sentence correctly: “Paper can recycled.”", "Paper can be recycled", "", "can + be + past participle.", sk=PM, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Cans should be recycle.”", "Cans should be recycled", "", "Past participle: recycled.", sk=PM, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Old clothes can been reused.”", "Old clothes can be reused", "", "After can: be.", sk=PM, d="H"),
       F("Type the word: a big hole in the ground where rubbish is buried.", "landfill", "l…", "landfill", sk="Vocabulary"),
       F("Type the word: slowly break down into very small pieces.", "degrade", "d…", "degrade", sk="Vocabulary"),
       C("Complete the poster.", "Old T-shirts can {0} (turn) into bags. Glass jars should {1} (reuse). Plastic must not {2} (throw) away. Food waste can {3} (make) into compost.",
         ["be turned", "be reused", "be thrown", "be made"], "be + past participle", "be turned / be reused / be thrown / be made", sk=PM, d="H"),
       # Advanced
       F("Answer with a passive sentence: What can be made from old newspapers?", "/\\bcan be (made|turned|used)\\b/i", "… can be made from old newspapers.", "Paper bags can be made from old newspapers.", sk=PM, d="H",
         ans="Paper bags can be made from old newspapers"),
       F("Write one rule for a recycling bin with must / should + be + past participle.", "/\\b(must|should|can)( not|n't)? be \\w+(ed|en|wn|de)\\b/i", "Bottles should be …", "Bottles should be washed before they are recycled.", sk=PM, d="H",
         ans="Bottles should be washed before they are recycled"),
       W("Write 3–4 sentences for a school poster: how can waste be reused or recycled? Use can be / should be / must not be + past participle.",
         [("uses can be + past participle", "can be \\w+"), ("uses should be or must not be + past participle", "(should|must|mustn't|must not)( not)? be \\w+"), ("names a material", "plastic|glass|paper|cans|clothes|food|bottles")],
         "Plastic bottles can be made into new clothes. Old paper should be put in the blue bin. Food waste can be turned into compost. Batteries must not be thrown away with normal rubbish.",
         words=26, sent=(3, 5), sk="Writing", d="VH", hint="Choose three materials. Say what can be done with each: can be + past participle."),
       F("Review: Aluminium cans can ___ recycled again and again.", "be", "", "be", sk=PM),
       F("Review: Old phones should be ___ (take) to a recycling centre.", "taken", "", "taken", sk=PM),
       MC("Review: which sentence is correct?", "Glass can be recycled.", ["Glass can recycled.", "Glass can be recycle."], o="O5", skill=PM, reason="can + be + past participle."),
       ]
P35 += [F("Practice: Cans should ___ washed before they are recycled.", "be", "", "should be washed", sk=PM),
        F("Practice: Old newspapers can be ___ (use) to wrap presents.", "used", "", "can be used", sk=PM),
        F("Rewrite in the passive: We should repair broken toys. → Broken toys ___.", "should be repaired", "", "Broken toys should be repaired.", sk=PM, d="H")]
BANK_35 = {"r": P35[0:7], "p": P35[7:17] + P35[23:], "a": P35[17:20], "m": P35[20:23]}

# ================================================================== 3.6 numbers in a speech (Track 24)
T24 = L("Track 24 · Facts about waste", "Two speakers give facts and figures about waste.", "cup:ge7/track24", [{"e": "🛍️", "t": "Plastic bags"}, {"e": "🐢", "t": "Marine animals"}, {"e": "🍞", "t": "Food waste"}])
L36 = lis([MC("Listen to Track 24. How many plastic bags are used every year worldwide?", "around a trillion", ["around a million", "around a billion"], o="O6", skill=LI, reason="Around a trillion bags are used every year worldwide."),
           F("Listen again. A single plastic bag can take ___ years or more to degrade. Type a number.", "500|five hundred", "", "500 years or more", sk=LI),
           MC("Listen again. By 2050, what will the oceans contain more of than fish?", "plastic", ["oil", "rubbish bags"], o="O6", skill=LI, reason="more plastic by weight than fish"),
           MC("Listen again. Where is more than half of wasted food thrown away?", "at home", ["in restaurants", "in shops"], o="O6", skill=LI, reason="More than half of all food that is wasted is thrown away at home."),
           F("Listen again. How many recycled plastic bottles make the filling for one ski jacket? Type a number.", "5|five", "", "It only takes five recycled plastic bottles.", sk=LI)], T24)
P36 = [F("over 50% = more than ___", "half", "", "more than half", sk=NP),
       F("about 33% = about a ___", "third", "", "a third", sk=NP),
       F("25% = a ___", "quarter", "", "a quarter", sk=NP),
       F("Start a speech with a question: ___ you know that …?", "Did", "", "Did you know …?", sk=NP),
       F("Find the mistake. Type the whole sentence correctly: “Over a hundred thousands animals die every year.”", "Over a hundred thousand animals die every year", "", "a hundred thousand (no -s)", sk=NP, d="H"),
       C("Complete the speech.", "{0} you know that {1} than half of all food waste is thrown away at home? That's {2} 50 percent!", ["Did", "more", "over"], "", "Did / more / over", sk=NP, d="H"),
       F("Write the first sentence of a speech about waste. Start with a question to the audience.", "/^\\s*(did|do|have|how|what|why|can)\\b.*\\?\\s*$/i", "Did you know …?", "Did you know that a plastic bag can take 500 years to degrade?", sk=NP, d="H",
         ans="Did you know that a plastic bag can take 500 years to degrade?"),
       W("Write a short speech (4–6 sentences) about one kind of waste. Start with a question, give two facts with numbers, say what people should do, and end politely.",
         [("starts with a question", "^[^.!]*\\?"), ("gives facts with numbers", "\\d|half|third|quarter|percent|million|billion|trillion|thousand|hundred"), ("says what people should do", "should|must|ought to|need to|can|let's|take|use"),
          ("ends politely", "thank you|thanks for listening")],
         "Did you know that one third of all food goes to waste? More than half of it is thrown away at home. That's a lot of food! We should only buy what we need and use our leftovers. Thank you for listening.",
         words=35, sent=(4, 8), sk="Writing", d="VH")]
BANK_36 = {"r": L36[:3] + P36[:4], "p": L36[3:] + P36[4:]}

# ================================================================== 3.7 formal letter (light)
P37 = [MC("Which is the correct opening for a letter to the council?", "Dear Sir or Madam,", ["Hi guys,", "Hey council!"], o="O7", skill=FL, reason="Formal letter → Dear Sir or Madam."),
       F("Complete: I am writing ___ suggest a new use for the old shop.", "to", "", "I am writing to …", sk=FL),
       F("Complete with a connective (another reason): ___, it would help young people.", "In addition|Also|Moreover", "", "In addition adds a reason.", sk=FL),
       F("Complete with a connective (contrast): Some people want a car park. ___, there is too much traffic.", "However", "", "However shows a contrast.", sk=FL),
       F("Complete: I look forward to ___ from you.", "hearing", "", "look forward to + -ing", sk=FL),
       F("Find the mistake. Type the whole sentence correctly: “Yours faithfuly,”", "Yours faithfully,|Yours faithfully", "", "faithfully (double l)", sk=FL, d="H"),
       MC("You start with 'Dear Sir or Madam'. How do you end?", "Yours faithfully,", ["Yours sincerely,", "Love,"], o="O7", skill=FL, reason="Dear Sir or Madam → Yours faithfully."),
       F("Write the first sentence of a letter to your council saying why you are writing.", "/\\bi am writing (to|about|because)\\b/i", "I am writing to …", "I am writing to suggest a new use for the empty cinema.", sk=FL, d="H",
         ans="I am writing to suggest a new use for the empty cinema")]
BANK_37 = {"r": P37[:7], "p": P37[7:]}

# ================================================================== 3.9 personification (Tracks 25, 26)
T25 = L("Track 25 · A poem about shoes", "You will hear a poem in which a pair of shoes rests at night.", "cup:ge7/track25", [{"e": "👟", "t": "Shoes"}, {"e": "🌙", "t": "Night"}])
T26 = L("Track 26 · A poem about a shirt", "You will hear a poem about an old camping shirt.", "cup:ge7/track26", [{"e": "👕", "t": "A shirt"}, {"e": "🏕️", "t": "Camping"}])
L39 = lis([MC("Listen to Track 25. Where do the shoes rest at night?", "under the bed", ["in the wardrobe", "by the door"], o="O9", skill=LI, reason="They rest all night under the bed."),
           MC("Listen again. What do the shoes dream about?", "walking", ["swimming", "flying"], o="O9", skill=LI, reason="They dream of walking."),
           MC("Listen again. Which human action do the shoes do?", "they stretch and fall asleep", ["they cook breakfast", "they read a book"], o="O9", skill=LI, reason="Personification: the shoes stretch, sleep and dream.")], T25) + \
      lis([MC("Listen to Track 26. What kind of shirt is the poem about?", "a camping shirt", ["a school shirt", "a party shirt"], o="O9", skill=LI, reason="The poem is about a flannel camping shirt."),
           MC("Listen again. Where does the poet keep the shirt?", "hidden in the bottom drawer", ["on a hook", "in a suitcase"], o="O9", skill=LI, reason="It is kept hidden in the bottom drawer.")], T26)
P39 = [F("Type the human verb: 'My school bag groans when I pack it.'", "groans", "", "groans", sk=PS),
       F("Type the human adjective: 'the tired old trainers'", "tired", "", "tired", sk=PS),
       F("Change to personification: The umbrella is by the door. → The umbrella ___ by the door. (a human action)", "/^\\s*(waits|stands|sleeps|rests|sits|hides|leans|watches)\\s*$/i", "waits?", "waits", sk=PS, ans="waits"),
       W("Write a short poem (4–6 lines) about something you wear or use every day. Use personification: give it at least two human actions or feelings.",
         [("gives the object human actions or feelings", "(\\b(sleeps?|dreams?|waits?|sighs?|groans?|yawns?|smiles?|laughs?|cries|cry|whispers?|listens?|naps?|rests?|tired|lonely|happy|sad|brave)\\b[\\s\\S]*){2}"),
          ("writes several lines", "\\n|/")],
         "My old trainers sleep beside the door,\nThey dream of running on the shore,\nThey sigh when it is time for school,\nBut love the puddles and the pool.", words=16, sent=(1, 8), sk="Writing", d="VH",
         hint="Choose an object. What would it do if it were a person? sleep, dream, wait, sigh …")]
BANK_39 = {"r": L39[:5] + P39[:2], "p": P39[2:]}

BANK = {"3.1": BANK_31, "3.2": BANK_32, "3.3": BANK_33, "3.4": BANK_34, "3.5": BANK_35, "3.6": BANK_36, "3.7": BANK_37, "3.9": BANK_39}
BANK_KEEP_WRITING = {}

# ================================================================== Reading rounds (inside Practice)
def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 7, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


READ = {
    "3.1": R("Personal account", "Find out how one student looks after their clothes and notice multi-word verbs.", "Lesson 3.1 (LB pp. 64–65)",
             "A student describes what they wear after school.", [["comfortable", "nice to wear, not tight"], ["slip on", "put on quickly and easily"], ["changing room", "a small room in a shop where you try clothes on"], ["smart", "neat and formal"]],
             "As you read, find three things the writer does with clothes after school.",
             MC("What is the text mainly about?", "what the writer wears and how they look after clothes", ["how to make clothes", "a fashion show"], o="O1", skill=RD, reason="Every paragraph is about the writer's clothes."),
             [ev(MC("Where does the writer put the school shoes?", "under the bed", ["in the wardrobe", "by the door"], o="O1", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph explains why the writer never undoes the laces?", 3, 5, "Paragraph 3: it saves time."),
              ev(MC("Why does the writer buy the same things again?", "they don't like trying clothes on", ["they are cheap", "their friends do"], o="O1", skill=RD, reason="One step of inference from paragraph 4."), 4),
              ev(F("At the wedding, what did the writer even do up? The top ___. Type one word.", "button", "", "Paragraph 5.", sk=RD), 5)],
             [F("Paragraph 1: “I hang my shirt ___ in the wardrobe.” Type the small word.", "up", "", "hang up", sk=MV),
              F("Paragraph 2: “Then I put ___ something comfortable.” Type the small word.", "on", "", "put on", sk=MV)],
             W("Read to write: describe your own routine with clothes after school in 3 sentences. Use two multi-word verbs.",
               [("uses two multi-word verbs", "(\\b(put|take|do|try|hang|dress|slip)\\b[\\s\\S]{0,25}?\\b(on|off|up|away)\\b[\\s\\S]*){2}"), ("names clothes", "shirt|jeans|hoodie|t-shirt|trainers|shoes|uniform|socks")],
               "After school, I take off my uniform and put it away. Then I put on jeans and a T-shirt. I leave my trainers by the door.", words=20, sent=(3, 4), sk="Writing", d="VH")),
    "3.2": R("Information text", "Learn about clothes in Ancient Egypt.", "Lesson 3.2 (LB pp. 66–67)",
             "People in Ancient Egypt dressed for a very hot country.", [["flax", "a plant used to make linen"], ["barefoot", "not wearing shoes"], ["protect", "keep safe"], ["scarab", "a kind of beetle; a lucky symbol in Egypt"]],
             "As you read, find what each item was made of.",
             MC("What is the main idea?", "Egyptian clothes and jewellery suited the hot climate and showed status", ["Egyptians loved shopping", "Egypt had a cold climate"], o="O2", skill=RD, reason="Paragraphs 1 and 4."),
             [ev(MC("What was linen made from?", "the flax plant", ["cotton", "animal skin"], o="O2", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph tells you about wigs?", 3, 5, "Paragraph 3: wigs made of human hair."),
              ev(MC("What did jewellery show?", "a person's status", ["their age", "their job"], o="O2", skill=RD, reason="Paragraph 4."), 4),
              ev(F("What were important people's sandals made of? Leather or ___. Type one word.", "papyrus", "", "Paragraph 5.", sk=RD), 5)],
             [F("Paragraph 1: “Most clothes ___ made of linen.” Type the verb.", "were", "", "were made of", sk=MF),
              F("Paragraph 2: “Women ___ long, straight dresses.” Type the verb.", "wore", "", "wore", sk=MF)],
             W("Read to write: describe what a rich and a poor Egyptian wore in 3 sentences. Use made of.",
               [("uses made of / from", "made (of|from)"), ("compares rich and poor", "rich[\\s\\S]*poor|poor[\\s\\S]*rich")],
               "A rich Egyptian wore linen clothes, a wig and gold jewellery. A poor Egyptian wore simple linen clothes and jewellery made of copper. Poor people usually walked barefoot.",
               words=22, sent=(3, 4), sk="Writing", d="VH")),
    "3.3": R("Magazine article", "Compare two ways of shopping and notice comparative adverbs.", "Lesson 3.3 (LB pp. 68–69)",
             "Twins Mai and Long shop for clothes in very different ways.", [["twins", "two children born at the same time to the same mother"], ["admit", "agree that something is true"], ["last", "stay in good condition"], ["click", "press a button on a screen"]],
             "As you read, decide who you are more like: Mai or Long.",
             MC("What is the article about?", "two different ways of buying clothes", ["how to make polyester", "a school uniform"], o="O3", skill=RD, reason="Paragraph 1: they shop very differently."),
             [ev(MC("How often does Long wear each T-shirt?", "only two or three times", ["every day", "for years"], o="O3", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about second-hand clothes?", 4, 5, "Paragraph 4."),
              ev(MC("Which materials does Mai like?", "cotton and wool", ["polyester and nylon", "plastic"], o="O3", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What does Long admit?", "his sister dresses better than him", ["he never shops", "polyester is natural"], o="O3", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “Mai shops more slowly and more ___.” Type the adverb.", "carefully", "", "more carefully", sk=CA),
              F("Paragraph 5: “Her clothes last ___, too.” Type the comparative.", "longer", "", "longer", sk=CA)],
             W("Read to write: are you more like Mai or Long? Explain in 3 sentences with two comparative adverbs.",
               [("names Mai or Long", "mai|long"), ("uses two comparative adverbs", "(\\b(\\w+er|more \\w+ly|less \\w+|better|worse)\\b[\\s\\S]*){2}")],
               "I am more like Mai. I shop less often than my friends and I choose clothes more carefully. My clothes last longer too.", words=20, sent=(3, 4), sk="Writing", d="VH")),
    "3.4": R("School newsletter", "Find out what a school Green Club asks students to do.", "Lesson 3.4 (LB pp. 70–71)",
             "A school club explains how students can help the environment.", [["motto", "a short sentence that shows a group's ideas"], ["fountain", "a place where you can drink water"], ["bin", "a container for rubbish"], ["difference", "a change"]],
             "As you read, find one thing that is necessary and one that is not allowed.",
             MC("What is the purpose of the newsletter?", "to persuade students to make small green changes", ["to sell bikes", "to advertise a shop"], o="O4", skill=RD, reason="Paragraph 5: small changes, big difference."),
             [ev(MC("What does the Green Club's motto ask people to think about first?", "problems that affect the whole world", ["their homework", "school lunches"], o="O4", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about travel?", 3, 5, "Paragraph 3: walk or cycle."),
              ev(MC("Where can students fill their bottles?", "at the water fountain", ["in the canteen shop", "at home only"], o="O4", skill=RD, reason="Paragraph 2."), 2),
              ev(F("How many students are in the school? Type a number.", "900|nine hundred", "", "Paragraph 5.", sk=RD), 5)],
             [F("Paragraph 4: “Remember: you ___ put food in the paper bin!” Type the modal.", "mustn't", "", "mustn't = not allowed", sk=MO),
              F("Paragraph 2: “You don't ___ to buy a new plastic bottle.” Type the missing word.", "have", "", "don't have to", sk=MO)],
             W("Read to write: write two rules and one piece of advice for your own Green Club.",
               [("uses must / mustn't", "must|mustn't"), ("uses ought to / should", "ought to|should")], "We must switch off the lights. You mustn't leave taps running. We ought to grow plants in the classroom.",
               words=16, sent=(3, 4), sk="Writing", d="VH")),
    "3.5": R("Science article", "Find out how plastic bottles become clothes and notice passive verbs.", "Lesson 3.5 (LB pp. 72–73)",
             "Old plastic bottles can become something useful.", [["melt", "become liquid when hot"], ["filling", "soft material inside a jacket or pillow"], ["millions", "very many"], ["softer", "less hard"]],
             "As you read, put the steps from bottle to jacket in order.",
             MC("What is the article mainly about?", "how plastic bottles are recycled into fabric", ["how to make glass", "why jackets are expensive"], o="O5", skill=RD, reason="Paragraphs 2–3."),
             [ev(MC("What happens after the bottles are cut into pieces?", "they are melted and pulled into fibres", ["they are thrown away", "they are painted"], o="O5", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph tells you the number of bottles needed for one jacket?", 3, 5, "Paragraph 3: about five bottles."),
              ev(MC("Why are recycled fibres combined with cotton or wool?", "to make the fabric softer and stronger", ["to make it cheaper", "to change the colour"], o="O5", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What does the writer think is the best answer?", "using less plastic", ["making more bottles", "burning plastic"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “But plastic bottles can ___ recycled.” Type the missing word.", "be", "", "can be recycled", sk=PM),
              F("Paragraph 5: “they should be ___, not thrown away.” Type the past participle.", "recycled", "", "should be recycled", sk=PM)],
             W("Read to write: explain in 3 sentences how a bottle becomes a jacket. Use the passive.",
               [("uses the passive", "\\b(is|are|can be|should be)\\s+\\w+(ed|en|de|lt)\\b"), ("uses sequence words", "first|then|next|finally|after")],
               "First, the bottles are collected and cleaned. Then they are cut, melted and made into fibres. Finally, the fibres can be made into fabric for a jacket.",
               words=22, sent=(3, 4), sk="Writing", d="VH")),
    "3.6": R("Short speech", "See how a speaker uses questions and numbers.", "Lesson 3.6 (LB pp. 74–75)",
             "A student gives a short speech about plastic bags.", [["planet", "the Earth"], ["caught", "trapped"], ["simple", "easy"], ["cloth", "material made from cotton, wool etc."]],
             "As you read, underline every number.",
             MC("What is the speaker's main message?", "use a strong cloth bag instead of plastic bags", ["buy more bags", "stop shopping"], o="O6", skill=RD, reason="Paragraph 4."),
             [ev(MC("How does the speaker begin?", "with a question to the audience", ["with a joke", "with a poem"], o="O6", skill=RD, reason="Paragraph 1: Did you know …?"), 1),
              EVQ("Which paragraph is about the sea?", 3, 5, "Paragraph 3: marine animals."),
              ev(F("How many years can a bag take to degrade? Type a number.", "500|five hundred", "", "Paragraph 2.", sk=RD), 2),
              ev(MC("What are the three small words at the end?", "reduce, reuse, recycle", ["stop, look, listen", "buy, use, throw"], o="O6", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “___ a hundred thousand marine animals die every year.” Type the first word.", "Over", "", "Over = more than", sk=NP)],
             W("Read to write: write the opening of your own speech about waste: a question and one fact with a number.",
               [("asks a question", "\\?"), ("gives a number", "\\d|half|third|quarter|percent|million|billion|trillion|thousand|hundred")], "Good morning. Did you know that a third of all food goes to waste?",
               words=10, sent=(1, 3), sk="Writing", d="VH")),
    "3.7": R("Formal letter (model)", "See how a formal letter to the council is organised.", "Lesson 3.7 (LB pp. 76–77)",
             "A Year 7 student writes to the council about an empty shop.", [["repair", "fix something that is broken"], ["café", "a small restaurant"], ["litter", "rubbish on the ground"], ["suggest", "give an idea"]],
             "As you read, give each paragraph a job: opening / reason 1 / reason 2 / conclusion.",
             MC("What kind of text is this?", "a formal letter", ["a text message", "a story"], o="O7", skill=RD, reason="Dear Sir or Madam … Yours faithfully."),
             [EVQ("Which paragraph says why Linh is writing?", 2, 5, "Paragraph 2: I am writing about the empty shop."),
              EVQ("Which paragraph gives the first reason?", 3, 5, "Paragraph 3: Firstly …"),
              ev(MC("Which connective shows a contrast in paragraph 4?", "However", ["Firstly", "In addition"], o="O7", skill=FL, reason="However."), 4),
              EVQ("Which paragraph closes the letter?", 5, 5, "Paragraph 5: I look forward to hearing from you.")],
             [F("Paragraph 3: “___, it would bring together people of all ages.” Type the connective.", "In addition", "", "In addition", sk=FL),
              F("Paragraph 4: “___, I believe a repair café would be much better.” Type the connective.", "Therefore", "", "Therefore", sk=FL)],
             W("Read to write: plan your own letter – one short note for each paragraph.",
               [("an opening", "dear|writing"), ("reasons with connectives", "firstly|in addition|however|therefore"), ("a closing", "yours|look forward")],
               "1 Dear Sir or Madam – empty cinema.\n2 I am writing to suggest a youth centre.\n3 Firstly – nowhere to meet. In addition – volunteers.\n4 However – car park idea; therefore youth centre.\n5 I look forward to hearing from you. Yours faithfully.",
               words=20, sent=(1, 8), sk="Writing", d="VH")),
    "3.9": R("Poem (Camday)", "Read a poem that uses personification.", "Lesson 3.9 Poetry (LB pp. 80–83)",
             "In this poem, a school bag behaves like a person.", [["strap", "a strip of material for carrying a bag"], ["sore", "painful"], ["slump", "fall or sit down heavily"], ["zip", "a fastener with two rows of teeth"]],
             "As you read, find every human action the bag does.",
             MC("What is the poem about?", "a school bag that behaves like a person", ["a holiday", "a lost book"], o="O9", skill=RD, reason="The bag waits, groans, naps and dreams."),
             [ev(MC("How does the bag feel in verse 1?", "tired and sore", ["excited", "angry"], o="O9", skill=RD, reason="Verse 1: it's tired and sore."), 1),
              EVQ("Which verse tells you what the bag does at school?", 2, 3, "Verse 2: it naps beneath my desk."),
              ev(F("Which word rhymes with 'wall' in verse 3? Type it.", "all", "", "wall / all", sk=PS), 3),
              ev(MC("How does the poet feel about the bag?", "fond of it – it is a faithful friend", ["angry with it", "bored with it"], o="O9", skill=RD, reason="One step of inference: My faithful friend."), 3)],
             [F("Verse 2: type the human verb in “It naps beneath my desk all day”.", "naps", "", "naps", sk=PS),
              F("Verse 3: what does the zip do? It ___ open.", "yawns", "", "yawns", sk=PS)],
             W("Read to write: add two lines to the poem in which the bag does two more human actions.",
               [("uses human actions", "(\\b(sleeps?|dreams?|waits?|sighs?|groans?|yawns?|smiles?|laughs?|cries|whispers?|listens?|naps?|rests?|sings?|hums?)\\b[\\s\\S]*){2}"), ("writes two lines", "\\n|/|,")],
               "It sighs when homework fills it up,\nAnd smiles to hold my lunch and cup.", words=8, sent=(1, 6), sk="Writing", d="VH")),
}

# ================================================================== 7 pause questions per video (k1–k7)
STOPS = {
    "3.1": [K("O1", "In the opening text, what does the writer do first after school?", "takes off the uniform", "does homework", "goes shopping", "The first thing I do is take off my uniform."),
            K("O1", "Which word means “the part of a shirt that goes round your neck”?", "collar", "sleeve", "laces", "collar."),
            K("O1", "A multi-word verb is …", "a verb + a small word like on, off or up", "a very long verb", "a verb in the past", "e.g. put on, take off."),
            K("O1", "Which is correct?", "Put it on.", "Put on it.", "Put it.", "With a pronoun: put it on."),
            K("O1", "Your shirt is open. Do it ___.", "up", "on", "away", "do up = close."),
            K("O1", "Please put your clothes ___ in the wardrobe.", "away", "off", "up", "put away = put back in place."),
            K("O1", "Which sentence is correct?", "I tried it on.", "I tried on it.", "I tried it.", "try it on.")],
    "3.2": [K("O2", "In the opening text, what were most Egyptian clothes made of?", "linen", "silk", "wool", "Most clothes were made of linen."),
            K("O2", "Which word means “false hair that you wear on your head”?", "wig", "silk", "status", "wig."),
            K("O2", "We use made of when …", "we can still see the material", "the material has changed", "we talk about the future", "a belt made of leather."),
            K("O2", "Rich people ___ jewellery made of gold.", "wore", "weared", "wear", "wear → wore."),
            K("O2", "Paper is made ___ wood.", "from", "of", "by", "The wood has changed: made from."),
            K("O2", "___ men wear make-up in Ancient Egypt?", "Did", "Were", "Do", "Did + base verb."),
            K("O2", "Which sentence is correct?", "The sandals were made of leather.", "The sandals was made of leather.", "The sandals made of leather.", "Plural: were made of.")],
    "3.3": [K("O3", "In the opening text, who shops more carefully?", "Mai", "Long", "both of them", "Mai shops more slowly and more carefully."),
            K("O3", "Which word means “made by people, not natural”?", "synthetic", "cotton", "wool", "synthetic."),
            K("O3", "Comparative adverbs compare …", "how people do things", "two nouns", "past and present", "e.g. faster, more carefully."),
            K("O3", "Hao shops ___ than his sister.", "faster", "more fast", "fastly", "Short adverb: faster."),
            K("O3", "Lian chooses clothes ___ than Hao.", "more carefully", "carefullier", "more careful", "-ly → more carefully."),
            K("O3", "My dad dresses ___ than my uncle.", "better", "more well", "weller", "well → better."),
            K("O3", "Which sentence is correct?", "She dresses better than me.", "She dresses more better than me.", "She dresses gooder than me.", "better, not more better.")],
    "3.4": [K("O4", "In the opening text, what is the Green Club's motto?", "Think globally, act locally", "Buy more, waste less", "Every day is a holiday", "'Think globally, act locally'."),
            K("O4", "Which word means “use or do less of something”?", "cut down on", "recycle", "affect", "cut down on."),
            K("O4", "mustn't means …", "it is not allowed", "it is not necessary", "it is a good idea", "mustn't = not allowed."),
            K("O4", "You ___ buy water. You can bring your own bottle.", "don't have to", "mustn't", "must", "Not necessary → don't have to."),
            K("O4", "You ___ drop litter. It's against the rules.", "mustn't", "don't have to", "ought to", "Not allowed → mustn't."),
            K("O4", "We ___ to cycle more instead of going by car.", "ought", "must", "should", "ought to = a good idea."),
            K("O4", "Which sentence is correct?", "He has to recycle the bottles.", "He have to recycle the bottles.", "He has recycle the bottles.", "He → has to.")],
    "3.5": [K("O5", "In the opening text, how many bottles fill one warm jacket?", "about five", "about fifty", "one", "Only about five bottles are needed."),
            K("O5", "Which word means “a big hole in the ground where rubbish is buried”?", "landfill", "fabric", "fibre", "landfill."),
            K("O5", "We use the passive when …", "the action is more important than who does it", "we talk about the future", "we give an order", "Bottles can be recycled."),
            K("O5", "Plastic bottles can ___ recycled.", "be", "been", "being", "modal + be + past participle."),
            K("O5", "Shoes can be ___ from plastic bottles.", "made", "make", "maked", "Past participle: made."),
            K("O5", "Batteries ___ be thrown in the normal bin.", "must not", "must", "can", "Not allowed: must not be thrown."),
            K("O5", "Which sentence is correct?", "Old clothes can be reused.", "Old clothes can reused.", "Old clothes can been reused.", "can + be + past participle.")],
    "3.6": [K("O6", "In the opening speech, how many plastic bags are used every year?", "around a trillion", "around a million", "around a thousand", "around a trillion."),
            K("O6", "Which word means “an amount out of 100”?", "percentage", "trillion", "statistic", "percentage."),
            K("O6", "Why do speakers use numbers and facts?", "to make the speech stronger", "to make it longer", "to confuse the audience", "Facts make a speech stronger."),
            K("O6", "Over 50% is …", "more than half", "about a third", "a quarter", "more than half."),
            K("O6", "About 33% is …", "about a third", "a quarter", "more than half", "a third."),
            K("O6", "Which is a good way to start a speech?", "Did you know that …?", "The end.", "Goodbye, everyone.", "A question makes the audience think."),
            K("O6", "Which is correct?", "a hundred thousand animals", "a hundred thousands animals", "a hundreds thousand animals", "No -s after a number.")],
    "3.7": [K("O7", "In the opening letter, what does Linh suggest?", "a repair café", "a car park", "a fast-food restaurant", "a community repair café."),
            K("O7", "Which word means “the group of people who make decisions for a town”?", "council", "volunteer", "issue", "council."),
            K("O7", "How does a formal letter to an unknown person start?", "Dear Sir or Madam,", "Hi!", "Hello friend,", "Dear Sir or Madam."),
            K("O7", "Which connective adds another reason?", "In addition", "However", "Therefore", "In addition."),
            K("O7", "Which connective shows a contrast?", "However", "In addition", "Firstly", "However."),
            K("O7", "I look forward to ___ from you.", "hearing", "hear", "heard", "look forward to + -ing."),
            K("O7", "Dear Sir or Madam … how do you end?", "Yours faithfully,", "Love,", "See you,", "Yours faithfully.")],
    "3.9": [K("O9", "In the opening poem, what does the school bag do each morning?", "groans", "sings", "laughs", "It groans each morning when I pack."),
            K("O9", "Which word means “describing a thing as if it were a person”?", "personification", "ode", "rhyme", "personification."),
            K("O9", "Why do poets use personification?", "to make us feel close to the object", "to make the poem shorter", "to talk about the past", "The object feels like a friend."),
            K("O9", "In 'The tired trainers sleep', which word is a human action?", "sleep", "trainers", "the", "sleep."),
            K("O9", "In 'my lonely umbrella', the human feeling is …", "lonely", "my", "umbrella", "lonely."),
            K("O9", "A poem that praises something is an …", "ode", "advert", "opera", "ode."),
            K("O9", "Which line uses personification?", "My jacket waits patiently by the door.", "My jacket is blue.", "I bought a jacket.", "waits is a human action.")],
}

# ================================================================== Unit Test 3
T17t = L("Track 17 · Shopping for clothes", "A reporter talks to Amani and Milan.", "cup:ge7/track17", [{"e": "🛍️", "t": "Amani"}, {"e": "👟", "t": "Milan"}])
T20t = L("Track 20 · What are they made of?", "Lian and Hao talk about their clothes.", "cup:ge7/track20", [{"e": "👖", "t": "Jeans"}, {"e": "⌚", "t": "A watch"}])
T18t = L("Track 18 · Clothes in Ancient China", "A museum guide talks about clothes in Ancient China.", "cup:ge7/track18", [{"e": "🏯", "t": "China"}, {"e": "🪡", "t": "Silk"}])
T24t = L("Track 24 · Facts about waste", "Two speakers give facts about waste.", "cup:ge7/track24", [{"e": "🛍️", "t": "Bags"}, {"e": "🍞", "t": "Food"}])
LA1 = [MC("What does Amani often do with her friends after school?", "go window-shopping", ["play football", "do homework"], reason="I often go window-shopping with my friends after school."),
       MC("Who does Amani go with when she wants to buy something new?", "her mum", ["her friends", "her brother"], reason="Then I go with my mum."),
       MC("Why doesn't Milan dress up for family occasions?", "he hasn't really got any smart clothes", ["he is always ill", "he doesn't go"], reason="I haven't really got any smart clothes."),
       C("Complete the summary. (2 marks)", "Amani puts new clothes {0} as soon as she gets home. Milan buys trainers {1}.", ["on", "online"], "", "on / online", sk=LI)]
LA2 = [F("What are Lian's and Hao's jeans and T-shirts made of? Type one word.", "cotton", "", "They're made of cotton.", sk=LI),
       MC("What is Lian's watch made of?", "plastic", ["metal", "leather"], reason="Mine's made of plastic."),
       MC("What is a thread?", "a long, thin piece of cotton or wool", ["a kind of metal", "a small stone"], reason="long, thin pieces of cotton and wool"),
       C("Complete the summary. (2 marks)", "Hao's belt is made of {0} and it has got a metal {1}.", ["leather", "buckle"], "", "leather / buckle", sk=LI)]
LB1 = [MC("Why could you tell who was rich or poor in Ancient China?", "by the way they dressed", ["by their houses", "by their names"], reason="you could tell who was rich and who was poor by the way they dressed"),
       MC("Who were the first to make silk?", "the Chinese", ["the Egyptians", "the Romans"], reason="The Chinese were the first to make silk."),
       MC("Why do Chinese brides wear red?", "red shows happiness", ["red is cheap", "the emperor wore red"], reason="People wore red to show happiness."),
       C("Complete the summary. (2 marks)", "Only the emperor could wear {0}. Women wore a lot of jewellery in their {1}.", ["yellow", "hair"], "", "yellow / hair", sk=LI)]
LB2 = [MC("How long can a single plastic bag take to degrade?", "500 years or more", ["50 years", "5 years"], reason="500 years or more"),
       MC("Which can be recycled many times with no loss of quality?", "glass bottles and aluminium cans", ["plastic bags", "food"], reason="Glass bottles and aluminium cans can be recycled many times."),
       F("Up to what percent of thrown-away textiles could be recycled? Type a number.", "95|ninety-five", "", "Up to 95 percent.", sk=LI),
       C("Complete the summary. (2 marks)", "Over one-{0} of all food goes to waste, and more than {1} of wasted food is thrown away at home.", ["third", "half"], "", "third / half", sk=LI)]
TXA = """The Swap Shop
At Riverside School, students don't throw their old clothes away. Once a term, they bring them to the Swap Shop, which is held in the school hall.
The idea is simple. For every clean item you bring, you get a ticket. Then you can use your tickets to choose something new to you from the tables. Nothing has to be bought, and nothing has to be thrown away.
The Swap Shop was started two years ago by the Green Club. 'Teenagers grow fast, and clothes are expensive,' says Daniel, aged 13. 'Here, a jacket that is too small for me can be worn by someone younger.'
Clothes that nobody chooses are not wasted. They are given to a local charity or cut up and made into cleaning cloths. 'I used to buy new clothes every month,' says Daniel. 'Now I shop much less often, and I feel better about it.'"""
TXB = """The Repair Café
On the first Saturday of every month, a small library in the town of Hillford becomes a Repair Café. Local people bring broken things, and volunteers help them to fix them for free.
You can bring almost anything: a lamp that doesn't work, a bike with a flat tyre, or a jumper with a hole in it. The volunteers don't just fix things for you – they show you how to do it yourself.
The café was opened by Ms Patel, a retired science teacher, three years ago. 'Too many things are thrown away when they could be repaired,' she says. 'And repairing is fun!'
Last month, 14-year-old Sara fixed her grandmother's old radio there. 'I was nervous at first, but the volunteers explained everything clearly,' she says. 'Now I want to learn more.'"""
RA = [MC("Where is the Swap Shop held?", "in the school hall", ["in the library", "in a shopping centre"], reason="which is held in the school hall"),
      MC("How often is the Swap Shop held?", "once a term", ["every week", "once a year"], reason="Once a term."),
      F("What do you get for every clean item you bring? A ___. Type one word.", "ticket", "", "you get a ticket", sk=RD),
      MC("Who started the Swap Shop?", "the Green Club", ["the head teacher", "Daniel's mum"], reason="started two years ago by the Green Club"),
      F("According to Daniel, teenagers grow ___. Type one word.", "fast", "", "Teenagers grow fast.", sk=RD),
      MC("What happens to clothes that nobody chooses?", "they go to a charity or become cleaning cloths", ["they are thrown away", "they are sold"], reason="given to a local charity or cut up and made into cleaning cloths"),
      C("Evidence (2 marks): does Daniel buy new clothes as often as before? Type yes or no, then copy the words that show it.", EV, ["no", "/now i shop much less often/i || Now I shop much less often"], "", "no – “Now I shop much less often”.", sk=RD),
      C("Evidence (2 marks): how does Daniel feel about the change? Type one word, then copy the words that show it.", EV, ["/^\\s*(better|good|happy|happier|pleased)\\s*$/i || better", "/i feel better about it/i || I feel better about it"], "", "better – “I feel better about it”.", sk=RD)]
RB = [MC("Where is the Repair Café?", "in a small library", ["in a school", "in a factory"], reason="a small library in the town of Hillford"),
      MC("When does it open?", "on the first Saturday of every month", ["every evening", "once a year"], reason="On the first Saturday of every month."),
      MC("How much does a repair cost?", "nothing – it's free", ["five pounds", "it depends"], reason="volunteers help them to fix them for free"),
      F("Who opened the café? Ms ___. Type her name.", "Patel", "", "Ms Patel", sk=RD),
      F("What did Ms Patel use to teach? Type one word.", "science", "", "a retired science teacher", sk=RD),
      MC("What did Sara fix?", "her grandmother's old radio", ["a bike", "a lamp"], reason="Sara fixed her grandmother's old radio"),
      C("Evidence (2 marks): do the volunteers only fix things for you? Type yes or no, then copy the words that show it.", EV, ["no", "/they show you how to do it yourself/i || they show you how to do it yourself"], "", "no – “they show you how to do it yourself”.", sk=RD),
      C("Evidence (2 marks): how did Sara feel at first? Type one word, then copy the words that show it.", EV, ["/^\\s*(nervous|worried|scared)\\s*$/i || nervous", "/i was nervous at first/i || I was nervous at first"], "", "nervous – “I was nervous at first”.", sk=RD)]
GA = [F("Use of English: It's cold. Put your coat ___.", "on", "", "on", sk=MV),
      F("Use of English: These shoes are nice. Can I try ___ on?", "them", "", "them", sk=MV),
      F("Use of English: Most Egyptian clothes ___ made of linen.", "were", "", "were", sk=MF),
      F("Use of English: Paper is made ___ wood.", "from", "", "from", sk=MF),
      F("Use of English: Mai shops ___ (carefully) than Long.", "more carefully", "", "more carefully", sk=CA),
      F("Use of English: My brother runs ___ (fast) than me.", "faster", "", "faster", sk=CA),
      F("Use of English: You ___ drop litter. (not allowed)", "mustn't|must not", "", "mustn't", sk=MO),
      F("Use of English: You ___ buy a new bottle. (not necessary)", "don't have to|don't need to|needn't", "", "don't have to", sk=MO),
      F("Use of English: Plastic bottles can be ___ (recycle).", "recycled", "", "recycled", sk=PM),
      MC("Use of English: Choose the correct sentence.", "Old clothes should be reused.", ["Old clothes should reused.", "Old clothes should be reuse."], reason="should + be + past participle")]
GB = [F("Use of English: Take ___ your shoes before you come in.", "off", "", "off", sk=MV),
      F("Use of English: Your clothes are on the floor. Put them ___.", "away", "", "away", sk=MV),
      F("Use of English: Rich people ___ (wear) gold jewellery.", "wore", "", "wore", sk=MF),
      F("Use of English: This belt is made ___ leather.", "of", "", "of", sk=MF),
      F("Use of English: My dad dresses ___ (well) than my uncle.", "better", "", "better", sk=CA),
      F("Use of English: Cotton dries ___ (slowly) than polyester.", "more slowly", "", "more slowly", sk=CA),
      F("Use of English: We ___ to cycle more. (a good idea)", "ought", "", "ought", sk=MO),
      F("Use of English: She ___ to walk to school. (have to)", "has", "", "has", sk=MO),
      F("Use of English: Shoes can be ___ (make) from plastic.", "made", "", "made", sk=PM),
      MC("Use of English: Choose the correct sentence.", "I tried it on.", ["I tried on it.", "I on tried it."], reason="pronoun before on")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about what you do with your clothes when you get home. Use a multi-word verb with a pronoun (it / them).",
            [("multi-word verb with a pronoun", "\\b(put|take|hang|do|try)\\s+(it|them)\\s+(on|off|up|away)\\b"), ("names clothes", "shirt|uniform|shoes|clothes|jacket|socks|trainers|coat")],
            "I take my uniform off and hang it up.", words=6, sent=(1, 1), o="O1", hint="take it off / hang it up / put them away")
    q28 = W("Q28 (2 marks). Write TWO sentences about the environment: one rule with mustn't and one passive sentence with can be or should be.",
            [("a rule with mustn't", "mustn't|must not"), ("a passive with can be / should be", "(can|should) be \\w+")],
            "You mustn't drop litter in the park. Old clothes can be given to a charity.", words=12, sent=(2, 2), o="O4", hint="mustn't + verb; can be + past participle")
    q29 = W("Q29 (6 marks). Write a formal letter to your school head teacher (80–100 words) suggesting one way to reduce waste at school. Give two reasons and use connectives.",
            [("Content: says why you are writing and gives a clear idea", "i am writing|would like to suggest|suggest"), ("Content: two reasons", "firstly|first|in addition|also|second"),
             ("Organisation: formal opening and closing", "dear[\\s\\S]*yours|dear[\\s\\S]*look forward"), ("Organisation: connectives", "however|therefore|in addition|firstly"),
             ("Language: a modal of obligation or advice", "must|have to|ought to|should|need to"), ("Language: a passive with a modal", "(can|should|must) be \\w+")],
            "Dear Mrs Hoa,\nI am writing to suggest a swap shop for old uniforms at our school.\nFirstly, uniforms are expensive, and students grow quickly. A blazer that is too small can be worn by a younger student. In addition, fewer clothes would be thrown away, which is better for the environment.\nSome students might feel shy about second-hand clothes. However, if everything is washed first, the uniforms look like new. Therefore, I think we ought to try it next term.\nI look forward to hearing from you.\nYours sincerely,\nAn",
            words=70, sent=(5, 12), o="O7", hint="Dear … / I am writing to … / Firstly … In addition … / However … Therefore … / Yours sincerely")
    return [q27, q28, q29]


TESTS = {3: (paper((T17t, LA1), (T20t, LA2), TXA, RA, GA, writing_set()), paper((T18t, LB1), (T24t, LB2), TXB, RB, GB, writing_set()))}
