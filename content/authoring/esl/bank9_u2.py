# -*- coding: utf-8 -*-
"""Camday ESL Stage 9 · Unit 2 Well-being: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE9 recordings (Tracks 08–12); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

AR, CM, AG, MH = "Articles with abstract nouns", "Comparative adjectives and adverbs", "Agreeing and disagreeing politely", "must have, might have, can't have"
IS, GQ, AD, AV = "Intensifiers and strong adjectives", "get + adjective; really, quite, a bit", "Writing advice", "Adverbs that show feelings"
NONE = "none|-|(none)|no word|nothing|0|x"

# ================================================================== 2.1 articles with abstract nouns (Track 08)
T08 = L("Track 08 · Food and health", "A presenter talks to a nutrition expert about food problems around the world.", "cup:ge9/track08",
        [{"e": "🥗", "t": "Balanced diet"}, {"e": "🍟", "t": "Junk food"}, {"e": "🗑️", "t": "Food waste"}])
L21 = lis([MC("Listen to Track 08. What does Professor Brown see as the most serious food problem?", "people suffering from malnutrition", ["people eating too slowly", "the price of meat"], o="O1", skill=LI, reason="the most serious problem is the number of people … suffering from malnutrition"),
           MC("Listen again. What do under-nourished children not get enough of?", "protein, vitamins and minerals", ["sugar and fat", "water"], o="O1", skill=AR, reason="just don't get enough protein, vitamins and minerals"),
           MC("Listen again. Why is it sometimes called 'junk food'?", "it has too many calories but not enough of what your body needs", ["it is expensive", "it is old"], o="O1", skill=LI, reason="too many calories but not enough of the things your body needs"),
           MC("Listen again. How much of the food produced in the world is wasted?", "one-third", ["half", "a tenth"], o="O1", skill=AR, reason="one-third of food being produced in the world is being wasted"),
           MC("Listen again. What can be part of a healthy diet, according to Professor Brown?", "a vegetarian diet", ["only meat and fish", "no protein"], o="O1", skill=LI, reason="a vegetarian diet can be just as healthy")], T08)
P21 = [F("Example: Poverty and obesity are linked. (no article)\nNow you: ___ health of children depends on their diet.", "The", "", "the + of", sk=AR),
       F("Good ___ is important for teenagers. (the food your body needs)", "nutrition", "", "no article in general", sk=AR),
       F("Type the word that goes in the gap, or type none: “Malnutrition affects ___ millions of people.”", NONE, "", "no article", sk=AR),
       F("___ waste that supermarkets create is a problem.", "The", "", "the + relative clause", sk=AR), F("There is a link between poverty and ___. (being very overweight)", "obesity", "", "general → no article", sk=AR),
       F("___ importance of sleep is often forgotten.", "The", "", "the + of", sk=AR),
       F("Type the words: food with a lot of fat, sugar or salt and little nutrition. (two words)", "junk food", "j… f…", "junk food", sk="Vocabulary"),
       F("Type the word that goes in the gap, or type none: “We need to reduce ___ food waste.” (in general)", NONE, "", "no article", sk=AR),
       F("___ education of girls is a big issue in some countries.", "The", "", "the + of", sk=AR), F("___ that you eat affects how you feel. (food)", "The food", "", "the + relative clause", sk=AR),
       F("Find the mistake. Type the whole sentence correctly: “The poverty is a serious problem.”", "Poverty is a serious problem", "", "general → no article", sk=AR, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Health of children is important.”", "The health of children is important", "", "the + of", sk=AR, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “A good nutrition helps you grow.”", "Good nutrition helps you grow", "", "uncountable → no a", sk=AR, d="H"),
       F("Type the word: illness caused by not eating enough good food.", "malnutrition", "m…", "malnutrition", sk="Vocabulary"),
       F("Type the word: being very poor.", "poverty", "p…", "poverty", sk="Vocabulary"),
       C("Complete the text. Type the or none.", "{0} obesity is a growing problem. {1} health of many teenagers is at risk because {2} junk food is cheap. {3} advice that doctors give is simple: eat more vegetables.",
         [NONE, "The", NONE, "The"], "articles with abstract nouns", "none / The / none / The", sk=AR, d="H"),
       F("Practice: ___ happiness of my family matters to me.", "The", "", "the + of", sk=AR),
       F("Write one sentence about nutrition in general (no article before the abstract noun).", "/^(good |healthy |poor )?(nutrition|health|exercise|sleep|happiness)\\b[\\s\\S]*\\b(is|helps|makes|can|keeps)\\b/i", "Good nutrition …", "Good nutrition helps you to concentrate at school.", sk=AR, d="H",
         ans="Good nutrition helps you to concentrate at school."),
       F("Write one sentence that starts 'The health of …'.", "/^the health of \\w+/i", "The health of …", "The health of young children depends on a balanced diet.", sk=AR, d="H",
         ans="The health of young children depends on a balanced diet."),
       W("Write 3–4 sentences about why food is a personal issue and a global issue. Use at least three abstract nouns (health, nutrition, poverty, waste, obesity).",
         [("uses an abstract noun", "\\b(health|nutrition|poverty|waste|obesity|malnutrition)\\b"), ("uses three", "(\\b(health|nutrition|poverty|waste|obesity|malnutrition|hunger)\\b[\\s\\S]*){3}")],
         "Food is personal because good nutrition affects our health and energy every day. It is also global, because poverty still causes malnutrition in many countries. At the same time, the waste of food in rich countries is a serious problem.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: ___ importance of exercise is clear.", "The", "", "the + of", sk=AR),
       F("Review: ___ is a serious problem worldwide. (being very poor)", "Poverty", "", "general → no article", sk=AR),
       MC("Review: which sentence is correct?", "The health of children depends on their diet.", ["Health of children depends on their diet.", "A health of children depends on their diet."], o="O1", skill=AR, reason="the + of."),
       ]
BANK_21 = {"r": L21[:2] + P21[0:5], "p": L21[2:] + P21[5:16], "a": P21[16:19], "m": P21[19:]}

# ================================================================== 2.2 comparatives (no listening)
P22 = [F("Example: Active people are healthier.\nNow you: Active people recover more ___. (quick)", "quickly", "", "more + -ly adverb", sk=CM),
       F("They catch colds less ___.", "often", "", "less often", sk=CM), F("Your recovery is ___ if you don't rest. (slow)", "slower", "", "-er", sk=CM),
       F("People who exercise regularly feel ___. (healthy)", "healthier", "", "-y → -ier", sk=CM), F("Blood moves ___ around the body during exercise. (fast)", "faster", "", "fast → faster", sk=CM),
       F("Lazy days make me feel ___ energetic. (negative comparison)", "less", "", "less + adjective", sk=CM),
       F("Type the word: get better after an illness.", "recover", "r…", "recover", sk="Vocabulary"),
       F("She trains ___ than she did last year. (regular)", "more regularly", "", "more + -ly adverb", sk=CM), F("Too much exercise makes you ___ susceptible to illness.", "more", "", "more + long adjective", sk=CM),
       F("Walking is ___ tiring than running. (negative)", "less", "", "less", sk=CM),
       F("Find the mistake. Type the whole sentence correctly: “Active people recover more quick.”", "Active people recover more quickly", "", "adverb", sk=CM, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I feel more healthy now.”", "I feel healthier now", "", "-y → -ier", sk=CM, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She runs fastly than me.”", "She runs faster than me", "", "fast → faster", sk=CM, d="H"),
       F("Type the word: an illness caused by bacteria or a virus.", "infection|an infection", "i…", "infection", sk="Vocabulary"),
       F("Type the word: not too much and not too little.", "moderate", "m…", "moderate", sk="Vocabulary"),
       C("Complete the text.", "Since I started cycling, I feel {0} (healthy). I sleep {1} (well) and I catch colds {2} (negative / often). I also get to school {3} (quick) than before!",
         ["healthier", "better", "less often", "more quickly"], "comparatives", "healthier / better / less often / more quickly", sk=CM, d="H"),
       F("Practice: He speaks ___ than his sister. (slow, adverb)", "more slowly", "", "more + -ly adverb", sk=CM),
       F("Write one sentence comparing how two people do something. Use more + an -ly adverb.", "/\\bmore \\w+ly\\b[\\s\\S]*\\bthan\\b/i", "… more …ly than …", "My brother eats more slowly than me.", sk=CM, d="H",
         ans="My brother eats more slowly than me."),
       F("Write one sentence with less + adjective or less often.", "/\\bless (often|\\w+)\\b/i", "… less …", "I feel less tired when I sleep well.", sk=CM, d="H", ans="I feel less tired when I sleep well."),
       W("Compare your life now with your life two years ago (3–4 sentences). Use comparative adjectives and adverbs, including one with less.",
         [("uses a comparative", "\\b(\\w+er|more \\w+|less \\w+)\\b"), ("uses less", "\\bless\\b")],
         "Two years ago I was less active than I am now. Now I walk to school, so I feel healthier and get tired less quickly. I also sleep better and wake up more easily in the morning.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I feel ___ after a good sleep. (good)", "better", "", "good → better", sk=CM),
       F("Review: Please speak more ___. (clear)", "clearly", "", "more + -ly adverb", sk=CM),
       MC("Review: which sentence is correct?", "Active people catch colds less often.", ["Active people catch colds less oftenly.", "Active people catch colds fewer often."], o="O2", skill=CM, reason="less often."),
       F("Extra: The ___ you exercise, the fitter you get. (much)", "more", "", "the more …, the …", sk=CM),
       F("Extra: This route is ___ dangerous than the main road. (negative)", "less", "", "less", sk=CM),
       F("Extra: She works ___ than anyone in her class. (hard)", "harder", "", "hard → harder", sk=CM)]
BANK_22 = {"r": P22[0:7], "p": P22[7:18] + P22[24:27], "a": P22[18:21], "m": P22[21:24]}

# ================================================================== 2.3 agreeing and disagreeing (Track 09)
T09 = L("Track 09 · Sleep and screens", "A teacher asks two students about an article on sleep and technology.", "cup:ge9/track09",
        [{"e": "📱", "t": "Phones"}, {"e": "😴", "t": "Sleep"}, {"e": "🎵", "t": "Music"}])
L23 = lis([MC("Listen to Track 09. What does Girl 1 think of the article?", "she agrees with some of the advice, but not all of it", ["she agrees with all of it", "she hasn't read it"], o="O3", skill=AG, reason="I agree with some of the advice, but not all of it."),
           MC("Listen again. What does Boy 1 say is not a good idea at night?", "watching anything too dramatic or scary", ["reading a book", "talking to parents"], o="O3", skill=AG, reason="it's not a good idea to watch anything too dramatic or scary at night"),
           MC("Listen again. Why does Girl 1 sometimes feel tired?", "she goes to bed too late", ["she drinks coffee", "she exercises too much"], o="O3", skill=LI, reason="sometimes I go to bed too late"),
           MC("Listen again. What is the best way to avoid stress, according to Boy 1?", "talk to someone about it", ["play video games", "go to bed early"], o="O3", skill=AG, reason="the best thing is to talk to someone about it"),
           MC("Listen again. What did Boy 1 read about in a study?", "a nap at midday is good for teenagers", ["teenagers need less sleep", "music keeps you awake"], o="O3", skill=LI, reason="having a nap at midday is good for teenagers")], T09)
P23 = [F("Example: Yes, definitely.\nNow you: I agree with ___ of the advice, but not all of it.", "some", "", "partial agreement", sk=AG),
       F("Yes, ___. Talking to someone helps. (strong agreement)", "definitely", "", "definitely", sk=AG), F("I see what you ___, but I need my phone for my alarm.", "mean", "", "I see what you mean, but", sk=AG),
       F("On the other ___, a short nap can help.", "hand", "", "on the other hand", sk=AG), F("I'm not ___ about that.", "sure", "", "I'm not sure about that", sk=AG),
       F("That's ___. Stress makes it hard to sleep.", "true", "", "That's true", sk=AG),
       F("Type the word: a short sleep during the day.", "nap|a nap", "n…", "nap", sk="Vocabulary"),
       F("I partly ___ with you.", "agree", "", "partly agree", sk=AG), F("I don't think ___ a problem.", "that's|that is", "", "I don't think that's …", sk=AG),
       F("I couldn't agree ___! (strong agreement)", "more", "", "I couldn't agree more", sk=AG),
       F("Find the mistake. Type the whole sentence correctly: “I am agree with you.”", "I agree with you", "", "agree is a verb", sk=AG, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “In the other hand, music helps.”", "On the other hand, music helps", "", "on the other hand", sk=AG, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I see what you say, but it's not true.”", "I see what you mean, but it's not true|I see what you mean, but it is not true", "", "I see what you mean", sk=AG, d="H"),
       F("Type the word: a feeling of worry.", "anxiety", "a…", "anxiety", sk="Vocabulary"),
       F("Type the word: quick to notice and think.", "alert", "a…", "alert", sk="Vocabulary"),
       C("Complete the chat.", "A: Phones should be banned at night. B: I see what you {0}, but I use mine as an alarm. A: That's {1}. But scrolling keeps you awake. B: Yes, {2}. On the other {3}, music helps me relax.",
         ["mean", "true", "definitely", "hand"], "agreeing and disagreeing", "mean / true / definitely / hand", sk=AG, d="H"),
       F("Practice: I agree with you ___ a point. (partly)", "up to", "", "up to a point", sk=AG),
       F("Disagree politely with this: 'Teenagers don't need much sleep.' Start with 'I'm not sure'.", "/^i'?m not (so |really )?sure\\b[\\s\\S]{5,}/i", "I'm not sure …", "I'm not sure about that. Teenagers need eight to ten hours.", sk=AG, d="H",
         ans="I'm not sure about that. Teenagers need eight to ten hours."),
       F("Partly agree with this: 'Screens are bad before bed.' Use 'but' or 'on the other hand'.", "/\\b(agree|true|see what you mean)\\b[\\s\\S]*\\b(but|on the other hand)\\b/i", "That's true, but …", "That's true, but listening to calm music on a phone can help.", sk=AG, d="H",
         ans="That's true, but listening to calm music on a phone can help."),
       W("Give your opinion on banning phones in bedrooms at night (3–4 sentences). Agree with one point, disagree with another and use at least two phrases from the lesson.",
         [("agrees", "\\b(definitely|that's true|i agree|good point)\\b"), ("disagrees or partly agrees", "\\b(i'm not sure|i see what you mean, but|on the other hand|but not all|up to a point)\\b")],
         "I agree with some of the idea, but not all of it. That's true that scrolling at night keeps you awake. On the other hand, many students use their phones as alarm clocks. I'm not sure a total ban is realistic.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: That's a good ___. (I agree)", "point", "", "good point", sk=AG),
       F("Review: I'm not ___ that's right.", "sure", "", "not sure", sk=AG),
       MC("Review: which is a polite way to disagree?", "I see what you mean, but …", ["You're wrong.", "That's stupid."], o="O3", skill=AG, reason="polite disagreement."),
       ]
BANK_23 = {"r": L23[:2] + P23[0:5], "p": L23[2:] + P23[5:16], "a": P23[16:19], "m": P23[19:]}

# ================================================================== 2.4 must have / might have / can't have (Track 10)
T10 = L("Track 10 · Words for feelings", "A presenter asks an expert why languages have more words for negative emotions.", "cup:ge9/track10",
        [{"e": "😔", "t": "Negative"}, {"e": "😊", "t": "Positive"}, {"e": "😐", "t": "Neutral"}])
L24 = lis([MC("Listen to Track 10. About how many emotion words are negative?", "approximately half", ["about ten per cent", "almost all"], o="O4", skill=LI, reason="approximately half of all the words … are negative"),
           MC("Listen again. What percentage are positive?", "30 per cent", ["50 per cent", "20 per cent"], o="O4", skill=LI, reason="30 per cent are positive"),
           MC("Listen again. Why do we analyse negative feelings carefully?", "we need to know what to do to stop them", ["they are interesting", "doctors ask us to"], o="O4", skill=MH, reason="you need to know what to do to stop them"),
           MC("Listen again. Why don't we analyse happy feelings?", "everything is fine, so we don't need to", ["they are too short", "we forget them"], o="O4", skill=LI, reason="you don't need to analyse your feelings because you're all right"),
           MC("Listen again. When do people go to see a doctor, according to Dr Redman?", "when they're unhappy", ["when they're happy", "every week"], o="O4", skill=LI, reason="You go when you're unhappy.")], T10)
P24 = [F("Example: She looks furious. Something must have gone wrong.\nNow you: He ___ have had some bad news. (perhaps)", "might|could|may", "", "might have = perhaps", sk=MH),
       F("They ___ have won – they look so sad. (sure it didn't)", "can't|cannot|couldn't", "", "can't have", sk=MH), F("She must have ___ her phone. (lose)", "lost", "", "have + past participle", sk=MH),
       F("You must have ___ very relieved! (be)", "been", "", "must have been", sk=MH), F("He could have ___ the bus. (miss)", "missed", "", "could have + past participle", sk=MH),
       F("They might have ___ the news already. (hear)", "heard", "", "irregular participle", sk=MH),
       F("Type the word: very angry.", "furious", "f…", "furious", sk="Vocabulary"),
       F("It can't have ___ easy. (be)", "been", "", "can't have been", sk=MH), F("The ground is wet. It ___ have rained. (sure)", "must", "", "must have = sure", sk=MH),
       F("She ___ have forgotten – she never forgets anything! (sure it didn't)", "can't|cannot|couldn't", "", "can't have", sk=MH),
       F("Find the mistake. Type the whole sentence correctly: “He must have forget his keys.”", "He must have forgotten his keys", "", "past participle", sk=MH, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “They can't have win the match.”", "They can't have won the match|They cannot have won the match", "", "past participle", sk=MH, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She might has lost her bag.”", "She might have lost her bag", "", "might have", sk=MH, d="H"),
       F("Type the word: happy because something bad didn't happen.", "relieved", "r…", "relieved", sk="Vocabulary"),
       F("Type the word: very tired.", "exhausted", "e…", "exhausted", sk="Vocabulary"),
       C("Complete the text.", "Lan isn't answering her phone. She {0} (perhaps / switch) it off. Her bag is still here, so she {1} (sure not / go) home. She {2} (sure / go) to the library – she always studies there. She {3} (be / perhaps) in a group meeting.",
         ["might have switched|could have switched|may have switched", "can't have gone|cannot have gone|couldn't have gone", "must have gone", "might be|could be|may be"], "modals of deduction", "might have switched / can't have gone / must have gone / might be", sk=MH, d="H"),
       F("Practice: You ___ have been tired after the trip. (sure)", "must", "", "must have", sk=MH),
       F("Your friend is smiling at a letter. Write one sentence with must have.", "/\\bmust have \\w+(ed|en|n|t|ne)\\b/i", "She must have …", "She must have got good news.", sk=MH, d="H", ans="She must have got good news."),
       F("Your teacher looks surprised and angry. Write one sentence with might have.", "/\\b(might|could|may) have \\w+(ed|en|n|t|ne)\\b/i", "Someone might have …", "Someone might have broken the window.", sk=MH, d="H",
         ans="Someone might have broken the window."),
       W("Look at this situation: your friend arrives at school wet, late and smiling. Write 3–4 sentences guessing what happened. Use must have, might have and can't have.",
         [("uses must have", "\\bmust have\\b"), ("uses might / could / can't have", "\\b(might|could|may|can't|cannot|couldn't) have\\b")],
         "He must have walked to school in the rain. He might have missed the bus. He can't have had a bad morning, though, because he's smiling. Something good might have happened on the way.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: She ___ have been happy with the result. (sure)", "must", "", "must have", sk=MH),
       F("Review: He can't have ___ that! (say)", "said", "", "past participle", sk=MH),
       MC("Review: which sentence is correct?", "They must have won the match.", ["They must had won the match.", "They must have win the match."], o="O4", skill=MH, reason="must have + past participle."),
       ]
BANK_24 = {"r": L24[:2] + P24[0:5], "p": L24[2:] + P24[5:16], "a": P24[16:19], "m": P24[19:]}

# ================================================================== 2.5 intensifiers (no listening)
P25 = [F("Example: She was very angry. → She was absolutely furious.\nNow you: I'm ___ tired after the trip. (ordinary adjective)", "very|really|extremely", "", "very + ordinary adjective", sk=IS),
       F("The film was ___ brilliant. (strong adjective)", "absolutely|totally|really", "", "absolutely + strong adjective", sk=IS), F("He was totally ___ after the race. (strong form of tired)", "exhausted", "", "strong adjective", sk=IS),
       F("It was ___ cold this morning. (works with both)", "really", "", "really", sk=IS), F("The view was absolutely ___. (strong form of beautiful)", "stunning|beautiful|gorgeous|amazing", "", "strong adjective", sk=IS),
       F("The test was absolutely ___. (strong form of difficult)", "impossible", "", "strong adjective", sk=IS),
       F("Type the word: a sudden fit of anger, especially by a child.", "tantrum|a tantrum", "t…", "tantrum", sk="Vocabulary"),
       F("I was ___ annoyed when I missed the bus. (ordinary adjective)", "very|extremely|really", "", "very + ordinary adjective", sk=IS), F("She was absolutely ___. (strong form of angry)", "furious", "", "strong adjective", sk=IS),
       F("The food was absolutely ___. (strong form of good)", "delicious|brilliant|amazing|fantastic|wonderful", "", "strong adjective", sk=IS),
       F("Find the mistake. Type the whole sentence correctly: “She was very furious.”", "She was absolutely furious|She was really furious|She was totally furious", "", "no very with strong adjectives", sk=IS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I'm absolutely tired.”", "I'm very tired|I'm really tired|I'm extremely tired|I am very tired", "", "absolutely + strong adjective only", sk=IS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The film was absolutely good.”", "The film was absolutely brilliant|The film was very good|The film was really good|The film was absolutely fantastic|The film was absolutely amazing", "", "strong adjective", sk=IS, d="H"),
       F("Type the word: kind and calm.", "gentle", "g…", "gentle", sk="Vocabulary"),
       F("Type the word: speak angrily to a child.", "scold", "s…", "scold", sk="Vocabulary"),
       C("Complete the text with very or absolutely.", "Yesterday was {0} exhausting. The bus was {1} late, the classroom was {2} freezing, and my teacher was {3} annoyed with us.",
         ["absolutely|totally|really", "very|really|extremely", "absolutely|totally|really", "very|really|extremely"], "intensifiers", "absolutely / very / absolutely / very", sk=IS, d="H"),
       F("Practice: The concert was ___ amazing!", "absolutely|totally|really", "", "absolutely + strong adjective", sk=IS),
       F("Write one sentence with absolutely + a strong adjective.", "/\\babsolutely (furious|exhausted|brilliant|amazing|delicious|terrible|awful|freezing|boiling|starving|fantastic|stunning|impossible|wonderful|enormous|tiny|terrified|delighted)\\b/i", "… absolutely …", "The new library is absolutely enormous.", sk=IS, d="H",
         ans="The new library is absolutely enormous."),
       F("Write one sentence with extremely + an ordinary adjective.", "/\\bextremely (\\w+)\\b/i", "… extremely …", "I was extremely nervous before my exam.", sk=IS, d="H", ans="I was extremely nervous before my exam."),
       W("Describe a time when you or someone you know reacted strongly to something (3–4 sentences). Use at least two intensifiers with the right adjectives.",
         [("uses absolutely / totally + strong adjective", "\\b(absolutely|totally) \\w+\\b"), ("uses very / extremely + ordinary adjective", "\\b(very|extremely|really) \\w+\\b")],
         "Last year my little brother lost his favourite toy at the beach. He was absolutely furious and refused to leave. My mum stayed very calm and helped him look for it. When we finally found it, he was totally delighted.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I was ___ starving after the hike.", "absolutely|totally|really", "", "absolutely + strong adjective", sk=IS),
       F("Review: The test was ___ difficult. (ordinary adjective)", "very|extremely|really", "", "very + ordinary adjective", sk=IS),
       MC("Review: which sentence is correct?", "She was absolutely furious.", ["She was very furious.", "She was absolutely angry."], o="O5", skill=IS, reason="absolutely + strong adjective."),
       F("Extra: Strong form of 'cold': absolutely ___.", "freezing", "", "freezing", sk=IS),
       F("Extra: Strong form of 'hungry': absolutely ___.", "starving", "", "starving", sk=IS),
       F("Extra: Strong form of 'hot': absolutely ___.", "boiling", "", "boiling", sk=IS)]
BANK_25 = {"r": P25[0:7], "p": P25[7:18] + P25[24:27], "a": P25[18:21], "m": P25[21:24]}

# ================================================================== 2.6 get + adjective; really, quite, a bit (Track 11)
T11 = L("Track 11 · How to be happy", "Four teenagers talk about what makes them happy.", "cup:ge9/track11",
        [{"e": "👨‍👩‍👧", "t": "Family"}, {"e": "🏠", "t": "Home"}, {"e": "🤝", "t": "Friends"}])
L26 = lis([MC("Listen to Track 11. Why does Asma say she is lucky?", "she has a really supportive family", ["she is very rich", "she never feels sad"], o="O6", skill=GQ, reason="I've got a really supportive family"),
           MC("Listen again. How does Dev feel about talking in front of other people?", "he gets a bit nervous", ["he loves it", "he doesn't mind"], o="O6", skill=GQ, reason="I get a bit nervous about things like talking in front of other people"),
           MC("Listen again. What is really important to Tien?", "friendship", ["sport", "money"], o="O6", skill=LI, reason="Friendship is really important to me."),
           MC("Listen again. What helps Tien feel happier when she is stressed?", "sharing the problem with a friend", ["going to bed", "watching TV"], o="O6", skill=LI, reason="just sharing the problem with a friend helps me feel much happier"),
           MC("Listen again. What does Adam do if someone calls him names?", "he walks away", ["he shouts back", "he tells a teacher at once"], o="O6", skill=LI, reason="I just walk away.")], T11)
P26 = [F("Example: I get a bit nervous in big groups.\nNow you: People ___ angry when lessons are disrupted.", "get", "", "get + adjective", sk=GQ),
       F("I'm ___ sociable – I like most people. (fairly)", "quite", "", "quite = fairly", sk=GQ), F("My family is ___ supportive. (very)", "really", "", "really = very", sk=GQ),
       F("I feel ___ down today. (a little)", "a bit", "", "a bit = a little", sk=GQ), F("I get ___ when I have nothing to do. (bore)", "bored", "", "-ed for feelings", sk=GQ),
       F("I ___ on well with most people.", "get", "", "get on with", sk=GQ),
       F("Type the word: helpful and kind when someone has problems.", "supportive", "s…", "supportive", sk="Vocabulary"),
       F("It's ___ important to have good friends. (very)", "really", "", "really", sk=GQ), F("I ___ tired after a long day.", "get", "", "get + adjective", sk=GQ),
       F("She's ___ confident now – much more than last year. (fairly)", "quite", "", "quite", sk=GQ),
       F("Find the mistake. Type the whole sentence correctly: “I get a bit of nervous.”", "I get a bit nervous", "", "a bit + adjective", sk=GQ, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I get boring in long lessons.”", "I get bored in long lessons", "", "-ed for feelings", sk=GQ, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “My friends are really support.”", "My friends are really supportive", "", "adjective", sk=GQ, d="H"),
       F("Type the word: enjoying being with other people.", "sociable", "s…", "sociable", sk="Vocabulary"),
       F("Type the word: feeling healthy and happy.", "well-being|wellbeing", "w…", "well-being", sk="Vocabulary"),
       C("Complete the text.", "I'm {0} shy (fairly), so I {1} a bit nervous at parties. But my friends are {2} kind (very), and when I'm with them I feel {3} happier (a little).",
         ["quite", "get", "really", "a bit"], "get, really, quite, a bit", "quite / get / really / a bit", sk=GQ, d="H"),
       F("Practice: I ___ worried before tests.", "get", "", "get + adjective", sk=GQ),
       F("Write one sentence about when you get nervous or stressed.", "/\\bget (a bit |quite |really |very )?(nervous|stressed|worried|anxious|angry|bored|tired|excited|upset)\\b/i", "I get a bit nervous when …", "I get a bit nervous when I speak in front of the class.", sk=GQ, d="H",
         ans="I get a bit nervous when I speak in front of the class."),
       F("Describe yourself in one sentence using quite or really.", "/\\bi'?m (quite|really|a bit) \\w+/i", "I'm quite …", "I'm quite sociable, but I'm a bit shy with adults.", sk=GQ, d="H",
         ans="I'm quite sociable, but I'm a bit shy with adults."),
       W("What makes you happy, and what makes you unhappy? (3–4 sentences) Use get + adjective and at least two of really, quite and a bit.",
         [("uses get + adjective", "\\bget (a bit |quite |really |very )?\\w+(ed|ous|ry|ious|y)\\b"), ("uses really / quite / a bit", "(\\b(really|quite|a bit)\\b[\\s\\S]*){2}")],
         "Spending time with my cousins makes me really happy. I'm quite sociable, so I love big family meals. I get a bit stressed when I have too much homework. When that happens, a short walk helps me feel better.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I'm ___ tired today. (a little)", "a bit", "", "a bit", sk=GQ),
       F("Review: I ___ excited before holidays.", "get", "", "get + adjective", sk=GQ),
       MC("Review: which sentence is correct?", "I get a bit nervous in big groups.", ["I get a bit of nervous in big groups.", "I get nervousing in big groups."], o="O6", skill=GQ, reason="get + a bit + adjective."),
       ]
BANK_26 = {"r": L26[:2] + P26[0:5], "p": L26[2:] + P26[5:16], "a": P26[16:19], "m": P26[19:]}

# ================================================================== 2.7 advice leaflet (light)
P27 = [F("___ off your phone an hour before bed.", "Switch|Turn", "", "imperative", sk=AD), F("You ___ drink coffee in the evening. (advice: not)", "shouldn't|should not", "", "shouldn't", sk=AD),
       F("Try ___ a book instead. (read)", "reading", "", "try + -ing", sk=AD), F("Type the word: a substance in coffee that keeps you awake.", "caffeine", "c…", "caffeine", sk="Vocabulary"),
       MC("Which is the best heading for a section about phones at night?", "Switch off", ["Sleep", "My phone is blue"], o="O7", skill=AD, reason="short and clear"),
       MC("Which sentence gives advice?", "It's a good idea to write your worries down.", ["I wrote my worries down.", "Worries are bad."], o="O7", skill=AD, reason="It's a good idea to …"),
       F("Find the mistake. Type the whole sentence correctly: “Avoid to eat a big meal late.”", "Avoid eating a big meal late", "", "avoid + -ing", sk=AD, d="H"),
       F("Write one piece of advice about sleep. Start with an imperative.", "/^(try|avoid|switch|turn|go|keep|put|drink|don'?t|write|make)\\b[\\s\\S]{8,}/i", "Try …", "Try going to bed at the same time every night.", sk=AD, d="H",
         ans="Try going to bed at the same time every night.")]
BANK_27 = {"r": P27[:7], "p": P27[7:]}

# ================================================================== 2.9 traditional story (Track 12, light)
T12 = L("Track 12 · A traditional story: A Rainbow in Silk (part 1)", "You will hear the beginning of a traditional story about a bored ruler.", "cup:ge9/track12",
        [{"e": "🐎", "t": "White horse"}, {"e": "🧓", "t": "Counsellor"}, {"e": "🌈", "t": "Rainbow"}])
L29 = lis([MC("Listen to Track 12. What was the Beg's problem?", "he was very, very bored", ["he was poor", "he had many enemies"], o="O9", skill=LI, reason="But the Beg was very, very bored."),
           MC("Listen again. How did the counsellor scratch his chin?", "anxiously", ["happily", "angrily"], o="O9", skill=AV, reason="He scratched his chin anxiously."),
           MC("Listen again. What gave the counsellor his idea?", "light on the tears in his eyes made a rainbow", ["a painting", "a dream about horses"], o="O9", skill=LI, reason="as the light touched the teardrops … a brilliant rainbow appeared")], T12)
P29 = [F("The merchant shouted ___. (angry)", "angrily", "", "-y → -ily", sk=AV), F("The judge decided ___. (wise)", "wisely", "", "adjective + -ly", sk=AV),
       F("She spoke ___ to the frightened boy. (gentle)", "gently", "", "-le → -ly", sk=AV), F("Type the word: a person who decides who is right in a court.", "judge|a judge", "j…", "judge", sk="Vocabulary"),
       W("Write a short traditional-style story (6–8 sentences) about a proud or greedy character who learns a lesson. Use at least four adverbs to show how characters feel and act.",
         [("uses adverbs", "(\\b\\w+ly\\b[\\s\\S]*){4}"), ("has an ending or lesson", "\\b(from that day|never again|learned|learnt|lesson|in the end|ever after)\\b")],
         "Long ago, a rich farmer lived next to a poor fisherman. Every day the farmer laughed proudly at the fisherman's small boat. One stormy night, the farmer's cows ran away, and he searched desperately in the dark. The fisherman quietly took his lantern and helped him. Together they worked patiently until morning and found every cow. The farmer bowed his head and thanked him sincerely. From that day on, he never laughed at anyone again.",
         words=50, sent=(6, 10), sk="Writing", d="VH")]
BANK_29 = {"r": L29 + P29[:4], "p": P29[4:]}

BANK = {"2.1": BANK_21, "2.2": BANK_22, "2.3": BANK_23, "2.4": BANK_24, "2.5": BANK_25, "2.6": BANK_26, "2.7": BANK_27, "2.9": BANK_29}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 9, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "2.1": R("School health page", "Read about food and health and notice articles with abstract nouns.", "Lesson 2.1 (LB pp. 34–35)", "Is your plate in balance?",
             [["carbohydrate", "food such as rice and bread that gives energy"], ["properly", "correctly"], ["opposite", "completely different"], ["go hungry", "not have enough to eat"]],
             "As you read, find the three food problems the text describes.",
             MC("What is the text about?", "food, health and food problems in the world", ["a new restaurant", "how to cook rice"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("What is good nutrition about?", "eating a balance of different foods", ["eating less", "eating only meat"], o="O1", skill=AR, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about food waste?", 4, 5, "Paragraph 4.", o="O1"),
              ev(MC("What does junk food often contain too much of?", "sugar, fat and salt", ["protein", "vitamins"], o="O1", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What is the good news?", "small changes help", ["junk food is healthy", "waste is falling"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “Good ___ isn't only about eating less.” Type one word.", "nutrition", "", "no article in general", sk=AR),
              F("Paragraph 2: “the biggest problem is still ___”. Type one word.", "malnutrition", "", "no article in general", sk=AR)],
             W2("Read to write: write two sentences about one food problem in your country.", [("uses an abstract noun", "\\b(nutrition|health|obesity|waste|poverty|malnutrition|hunger)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "In my city, obesity is becoming a problem. Junk food is cheap and easy to buy near schools.")),
    "2.2": R("Health magazine", "Read about exercise and the immune system and notice comparatives.", "Lesson 2.2 (LB pp. 36–37)", "Can exercise help you fight colds?",
             [["defence", "protection against attack"], ["germ", "a very small living thing that causes illness"], ["brisk", "quick and full of energy"], ["overdo", "do too much of something"]],
             "As you read, find what moderate exercise does and what too much exercise does.",
             MC("What is the article about?", "how exercise affects the immune system", ["how to run a marathon", "a new medicine"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("What is the immune system?", "the body's defence against infection", ["the heart", "the brain"], o="O2", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph warns about too much exercise?", 4, 5, "Paragraph 4.", o="O2"),
              ev(MC("What happens to immune cells during moderate exercise?", "they circulate more quickly", ["they sleep", "they disappear"], o="O2", skill=CM, reason="Paragraph 2."), 2),
              ev(MC("How much exercise is enough for most teenagers?", "thirty to sixty minutes a day", ["five hours", "none"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “catch colds less ___”. Type one word.", "often", "", "less often", sk=CM),
              F("Paragraph 4: “make the body more ___ to infection”. Type one word.", "susceptible", "", "more + long adjective", sk=CM)],
             W2("Read to write: write two sentences comparing active and inactive people.", [("uses a comparative", "\\b(\\w+er|more \\w+|less \\w+)\\b"), ("uses than", "\\bthan\\b")],
                "Active people recover more quickly than inactive people. They also feel less tired during the day.")),
    "2.3": R("Online forum", "Read a forum discussion about screens and sleep and notice how people agree and disagree.", "Lesson 2.3 (LB pp. 38–39)", "Should you switch off before bed?",
             [["scrolling", "moving through things on a screen"], ["realistic", "possible in real life"], ["reach", "stretch your arm to touch"], ["study", "a piece of research"]],
             "As you read, decide whether each person agrees, partly agrees or disagrees.",
             MC("What is the forum about?", "whether teenagers should switch off devices before bed", ["which phone is best", "school timetables"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("What keeps Khanh awake?", "scrolling in bed", ["music", "reading"], o="O3", skill=AG, reason="Line 2."), 2),
              EVQ("In which line does someone use their phone as an alarm?", 4, 5, "Line 4.", o="O3"),
              ev(MC("How did Thuy feel in class after stopping messages?", "more alert", ["more tired", "bored"], o="O3", skill=RD, reason="Line 3."), 3),
              ev(MC("What does Mai think matters?", "what you do, not just the screen", ["the price of the phone", "the time of day"], o="O3", skill=AG, reason="Line 5."), 5)],
             [F("Line 2: “I agree with ___ of it, but not all.” Type one word.", "some", "", "partial agreement", sk=AG),
              F("Line 4: “I see what you ___, but my phone is my alarm clock.” Type one word.", "mean", "", "I see what you mean", sk=AG)],
             W2("Read to write: reply to the forum in two sentences. Partly agree with the study.", [("partly agrees", "\\b(some of|but not all|on the other hand|i see what you mean|up to a point)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I agree with some of the study. On the other hand, I listen to audiobooks to fall asleep.")),
    "2.4": R("Photo captions", "Read captions about photos and notice must have, might have and can't have.", "Lesson 2.4 (LB pp. 40–41)", "What happened before the photo was taken?",
             [["stare", "look at something for a long time"], ["crash", "suddenly stop working (computers)"], ["night shift", "work that is done at night"], ["steps", "a set of stairs outside"]],
             "As you read, find how sure the writer is about each photo.",
             MC("What are the captions about?", "guessing what happened to people in photos", ["a photo competition", "how to take photos"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("What might the girl in Photo 1 have lost?", "all her work", ["her phone", "her bag"], o="O4", skill=MH, reason="Line 1."), 1),
              EVQ("In which line do two friends look delighted?", 3, 5, "Line 3.", o="O4"),
              ev(MC("Where is the boy in Photo 2 sitting?", "on the steps outside school", ["in a classroom", "on a bus"], o="O4", skill=RD, reason="Line 2."), 2),
              ev(MC("How does the man in Photo 4 look?", "exhausted", ["furious", "delighted"], o="O4", skill=RD, reason="Line 4."), 4)],
             [F("Line 3: “They ___ have passed their exams!” Type one word.", "must", "", "must have", sk=MH),
              F("Line 5: “The letter ___ have been bad news.” Type one word.", "can't", "", "can't have", sk=MH)],
             W2("Read to write: write two sentences guessing what happened to someone who looks relieved.", [("uses must/might/can't have", "\\b(must|might|could|can't|may) have\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "She looks really relieved this morning. She must have finished her very last exam.")),
    "2.5": R("Culture magazine", "Read about how some families teach children to stay calm and notice intensifiers.", "Lesson 2.5 (LB pp. 42–43)", "Do children learn calm from adults?",
             [["lost control", "become unable to stay calm"], ["wander", "walk without a plan"], ["careless", "not careful"], ["lecture", "a long, serious talk telling someone what to do"]],
             "As you read, find what adults do instead of shouting.",
             MC("What is the article about?", "teaching children to stay calm without shouting", ["a school sports day", "a water festival"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("What is scolding seen as?", "a sign the adult has lost control", ["good teaching", "a joke"], o="O5", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about using stories to teach?", 3, 4, "Paragraph 3.", o="O5"),
              ev(MC("How do adults try to stay, even when a child is furious?", "absolutely calm", ["very angry", "a bit annoyed"], o="O5", skill=IS, reason="Paragraph 1."), 1),
              ev(MC("Who learns to control their feelings earlier?", "children who grow up with calm adults", ["children who are scolded", "adults"], o="O5", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 1: “adults try to stay ___ calm”. Type one word.", "absolutely", "", "absolutely + adjective", sk=IS),
              F("Paragraph 2: “speak in a ___ gentle voice”. Type one word.", "very", "", "very + ordinary adjective", sk=IS)],
             W2("Read to write: write two sentences about how adults in your family deal with anger. Use an intensifier.", [("uses an intensifier", "\\b(very|really|extremely|absolutely|totally)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "My grandmother is extremely patient. Even when we are absolutely impossible, she never shouts.")),
    "2.6": R("Radio podcast", "Read a podcast transcript about happiness and notice get + adjective and really, quite, a bit.", "Lesson 2.6 (LB pp. 44–45)", "What makes you happy?",
             [["calm down", "become calm"], ["on my own", "alone"], ["teammate", "a person in the same team"], ["recipe", "a way of making something"]],
             "As you read, find what makes each person happy.",
             MC("What is the podcast about?", "what makes different people happy", ["how to cook", "a volleyball match"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("Who helps Lien calm down?", "her grandparents", ["her teacher", "her friends"], o="O6", skill=GQ, reason="Line 2."), 2),
              EVQ("In which line does someone talk about volleyball?", 4, 5, "Line 4.", o="O6"),
              ev(MC("When is Quang happiest?", "when he's drawing on his own", ["at parties", "playing football"], o="O6", skill=RD, reason="Line 3."), 3),
              ev(MC("What does the presenter conclude?", "there's no single recipe for happiness", ["sport is best", "family is everything"], o="O6", skill=RD, reason="Line 5."), 5)],
             [F("Line 2: “I ___ a bit stressed before exams”. Type one word.", "get", "", "get + adjective", sk=GQ),
              F("Line 3: “I'm ___ shy, so I don't like big parties.” Type one word.", "quite", "", "quite = fairly", sk=GQ)],
             W2("Read to write: write two sentences about what makes you happy. Use really, quite or a bit.", [("uses really / quite / a bit", "\\b(really|quite|a bit)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Cooking with my dad makes me really happy. I get a bit bored on long car journeys.")),
    "2.7": R("Advice leaflet (model)", "Read a model advice leaflet and notice its headings and advice language.", "Lesson 2.7 (LB pp. 46–47)", "How can teenagers sleep better?",
             [["matter", "be important"], ["expect", "think something will happen"], ["daytime", "the time when it is light"], ["energy drink", "a drink with a lot of caffeine and sugar"]],
             "As you read, find one piece of advice in each section.",
             MC("What is the leaflet about?", "how teenagers can sleep better", ["how to cook dinner", "a new phone"], o="O7", skill=AD, reason="The whole text."),
             [ev(MC("How much sleep do teenagers need?", "eight to ten hours", ["four hours", "twelve hours"], o="O7", skill=RD, reason="Section 1."), 1),
              EVQ("Which section is about drinks?", 4, 5, "Section 4.", o="O7"),
              ev(MC("What does the routine section advise?", "same bedtime every day", ["sleep late at weekends", "skip breakfast"], o="O7", skill=AD, reason="Section 2."), 2),
              ev(MC("What should you do with worries?", "write them down", ["ignore them", "text a friend"], o="O7", skill=AD, reason="Section 5."), 5)],
             [F("Section 3: “___ using screens for an hour before bed.” Type one word.", "Avoid", "", "avoid + -ing", sk=AD),
              F("Section 5: “It's a good ___ to write your worries down”. Type one word.", "idea", "", "It's a good idea to", sk=AD)],
             W2("Read to write: write a heading and one tip for a section about breakfast.", [("has a heading or imperative", "\\b(eat|have|try|don't|avoid|start|breakfast)\\b"), ("gives a reason", "\\b(because|so|helps|gives|energy|concentrate)\\b")],
                "Start the day well: Try eating some fruit and eggs, because they give you energy for the morning.", words=10, sent=(1, 3))),
    "2.9": R("Traditional story", "Read a traditional-style story and notice how adverbs show how characters feel.", "Lesson 2.9 (LB pp. 50–53)", "Can you sell a smell?",
             [["plain", "with nothing added"], ["delicious", "very good to eat"], ["drag", "pull someone along"], ["rang", "made a sound like a bell"]],
             "As you read, underline every adverb and decide what it tells you.",
             MC("What is the story about?", "a mean merchant and a wise judge", ["a cooking competition", "a lost student"], o="O9", skill=RD, reason="The whole text."),
             [ev(MC("What did the student do every evening?", "ate rice outside the merchant's kitchen", ["cooked fish", "worked for the merchant"], o="O9", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about the judge's decision?", 5, 5, "Paragraph 5.", o="O9"),
              ev(MC("How did the student answer the merchant?", "nervously", ["angrily", "proudly"], o="O9", skill=AV, reason="Paragraph 3."), 3),
              ev(MC("How did the judge listen?", "calmly", ["angrily", "impatiently"], o="O9", skill=AV, reason="Paragraph 4."), 4)],
             [F("Paragraph 3: “he shouted ___”. Type one word.", "angrily", "", "-y → -ily", sk=AV),
              F("Paragraph 5: “said the judge ___”. Type one word.", "wisely", "", "adjective + -ly", sk=AV)],
             W2("Read to write: write two sentences describing how the merchant felt at the end. Use adverbs.", [("uses an adverb", "\\b\\w+ly\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "The merchant walked home slowly. He looked angrily at the ground, but he knew the judge was right.")),
}

STOPS = {
    "2.1": [K("O1", "In the text, what is the biggest problem in many countries?", "malnutrition", "obesity", "waste", "malnutrition."),
            K("O1", "Which word means “illness caused by not eating enough good food”?", "malnutrition", "obesity", "nutrition", "malnutrition."),
            K("O1", "Abstract nouns in general have …", "no article", "a", "the", "no article."),
            K("O1", "___ health of children depends on their diet.", "The", "A", "no word", "the + of."),
            K("O1", "There is a link between poverty and ___.", "obesity", "the obesity", "an obesity", "no article."),
            K("O1", "___ waste that supermarkets create is a problem.", "The", "A", "no word", "the + relative clause."),
            K("O1", "Which sentence is correct?", "Good nutrition is important.", "The good nutrition is important.", "A good nutrition is important.", "no article.")],
    "2.2": [K("O2", "In the article, what does exercise help apart from the heart?", "the immune system", "the eyes", "the teeth", "the immune system."),
            K("O2", "Which word means “get better after an illness”?", "recover", "circulate", "infect", "recover."),
            K("O2", "Comparative adverbs with -ly use …", "more", "-er", "most", "more quickly."),
            K("O2", "Active people recover more ___.", "quickly", "quick", "quicker", "more quickly."),
            K("O2", "They catch colds less ___.", "often", "oftenly", "more", "less often."),
            K("O2", "People who exercise feel ___.", "healthier", "more healthy", "healthyer", "healthier."),
            K("O2", "Which sentence is correct?", "Too much exercise makes you more susceptible.", "Too much exercise makes you susceptibler.", "Too much exercise makes you most susceptible.", "more + long adjective.")],
    "2.3": [K("O3", "In the forum, what does Bao use his phone for at night?", "an alarm clock", "music", "games", "an alarm clock."),
            K("O3", "Which word means “a short sleep during the day”?", "nap", "device", "screen", "nap."),
            K("O3", "To partly agree, say …", "I agree with some of it, but …", "You're wrong.", "Yes, definitely.", "partial agreement."),
            K("O3", "I see what you ___, but …", "mean", "say", "think", "I see what you mean."),
            K("O3", "On the other ___, music helps.", "hand", "side", "way", "on the other hand."),
            K("O3", "Yes, ___!", "definitely", "definite", "define", "Yes, definitely."),
            K("O3", "Which is a polite way to disagree?", "I'm not sure about that.", "That's stupid.", "No way.", "polite.")],
    "2.4": [K("O4", "In the captions, how does the girl in Photo 1 look?", "furious", "relieved", "delighted", "furious."),
            K("O4", "Which word means “happy because something bad didn't happen”?", "relieved", "grumpy", "anxious", "relieved."),
            K("O4", "must have + past participle means …", "I'm sure it happened", "perhaps it happened", "I'm sure it didn't happen", "sure."),
            K("O4", "He ___ have had bad news. (perhaps)", "might", "must", "can't", "might have."),
            K("O4", "They ___ have won – they look so sad.", "can't", "must", "might", "can't have."),
            K("O4", "She must have ___ her phone.", "lost", "lose", "losing", "past participle."),
            K("O4", "Which sentence is correct?", "It can't have been easy.", "It can't have be easy.", "It can't has been easy.", "can't have been.")],
    "2.5": [K("O5", "In the article, what do many families use instead of punishment?", "stories", "money", "rules", "stories."),
            K("O5", "Which word means “a sudden fit of anger by a child”?", "tantrum", "lecture", "patience", "tantrum."),
            K("O5", "With strong adjectives we use …", "absolutely or totally", "very", "a bit", "absolutely."),
            K("O5", "She was absolutely ___.", "furious", "angry", "annoy", "furious."),
            K("O5", "I'm ___ tired.", "very", "absolutely", "totally", "very + ordinary adjective."),
            K("O5", "It was ___ cold. (works with both)", "really", "absolutely", "totally", "really."),
            K("O5", "Which sentence is correct?", "He was totally exhausted.", "He was very exhausted.", "He was absolutely tired.", "totally + strong adjective.")],
    "2.6": [K("O6", "In the podcast, what makes Lien happy?", "her grandparents", "volleyball", "drawing", "her grandparents."),
            K("O6", "Which word means “enjoying being with other people”?", "sociable", "supportive", "confident", "sociable."),
            K("O6", "We use get + adjective to show …", "a change", "the past", "a plan", "a change."),
            K("O6", "I ___ a bit nervous in big groups.", "get", "have", "make", "get + adjective."),
            K("O6", "I'm ___ shy. (fairly)", "quite", "a bit of", "really very", "quite."),
            K("O6", "I get ___ when I have nothing to do.", "bored", "boring", "bore", "-ed for feelings."),
            K("O6", "Which sentence is correct?", "My family is really supportive.", "My family is really support.", "My family really is supportively.", "really + adjective.")],
    "2.7": [K("O7", "In the leaflet, how much sleep do teenagers need?", "eight to ten hours", "five hours", "twelve hours", "eight to ten hours."),
            K("O7", "Which word means “a useful piece of advice”?", "tip", "heading", "routine", "tip."),
            K("O7", "Advice leaflets use …", "headings and short sections", "long paragraphs only", "no titles", "headings."),
            K("O7", "Try ___ a book. (read)", "reading", "read", "to reading", "try + -ing."),
            K("O7", "Avoid ___ late. (eat)", "eating", "eat", "to eat", "avoid + -ing."),
            K("O7", "You ___ drink coffee in the evening.", "shouldn't", "don't should", "mustn't to", "shouldn't."),
            K("O7", "Which sentence gives advice?", "It's a good idea to switch off.", "I switched off.", "Phones are blue.", "advice.")],
    "2.9": [K("O9", "In the story, what was the merchant famous for?", "being mean", "being kind", "being funny", "being mean."),
            K("O9", "Which word means “a person who decides who is right in a court”?", "judge", "merchant", "student", "judge."),
            K("O9", "Adverbs often show …", "how characters feel and act", "where the story happens", "the date", "feelings."),
            K("O9", "He shouted ___. (angry)", "angrily", "angryly", "angry", "-y → -ily."),
            K("O9", "She spoke ___. (gentle)", "gently", "gentlely", "gentle", "-le → -ly."),
            K("O9", "How many coins did the student have?", "three", "ten", "none", "three."),
            K("O9", "What did the merchant get in the end?", "nothing", "ten coins", "the student's rice", "nothing.")],
}

# ------------------------------------------------------------------ Unit Test
T08t = L("Track 08 · Food and health", "A podcast about food problems around the world.", "cup:ge9/track08", [{"e": "🥗", "t": "Diet"}, {"e": "🗑️", "t": "Waste"}])
T11t = L("Track 11 · How to be happy", "Four teenagers talk about happiness.", "cup:ge9/track11", [{"e": "🤝", "t": "Friends"}, {"e": "🏠", "t": "Home"}])
T09t = L("Track 09 · Sleep and screens", "Two students discuss an article about sleep.", "cup:ge9/track09", [{"e": "📱", "t": "Phones"}, {"e": "😴", "t": "Sleep"}])
T10t = L("Track 10 · Words for feelings", "An expert explains why we have more words for negative emotions.", "cup:ge9/track10", [{"e": "😔", "t": "Negative"}, {"e": "😊", "t": "Positive"}])
LA1 = [MC("What does advertising encourage people to consume, according to Professor Brown?", "too many carbohydrates and too much fat", ["too much water", "too many vegetables"], reason="encourages people to consume too many carbohydrates and too much fat"),
       MC("How many people globally are under-nourished?", "more than 800 million", ["about 8 million", "80,000"], reason="more than 800 million people globally are under-nourished"),
       MC("What example of shopper waste does the presenter mention?", "'buy one, get one free' offers", ["plastic bags", "long queues"], reason="'buy one, get one free'"),
       C("Complete the summary. (2 marks)", "A balanced diet means eating a {0} of food. You should eat a little {1} at every meal.", ["variety", "protein"], "", "variety / protein", sk=LI)]
LA2 = [MC("What does Asma's family encourage her to do?", "try new things and get involved in activities", ["stay at home", "study all day"], reason="They encourage me to try new things and to get involved in activities"),
       MC("What makes Dev feel unhappy?", "when people get angry or behave badly", ["being at home", "doing his hobbies"], reason="situations when people get angry or behave badly"),
       MC("How does Tien describe herself?", "quite sociable", ["very shy", "always angry"], reason="I'm quite sociable"),
       C("Complete the summary. (2 marks)", "Adam thinks happiness is a {0} of lots of things. He says bullies hate it when you show you're not {1} of them.", ["combination", "afraid"], "", "combination / afraid", sk=LI)]
LB1 = [MC("What does Girl 1 like doing after homework?", "watching a film or something on TV", ["going for a run", "playing chess"], reason="I quite like watching a film or something on TV after I've done my homework"),
       MC("Does Girl 1 think waking up to check her phone is a problem?", "no", ["yes", "she doesn't know"], reason="Occasionally, but I don't think that's a problem."),
       MC("What helps Girl 1 feel relaxed and ready for sleep?", "doing something active during the day", ["eating late", "drinking coffee"], reason="making sure I've done something active during the day"),
       C("Complete the summary. (2 marks)", "When you're stressed, things keep going round in your {0}. Putting your worries into {1} can help.", ["head", "words"], "", "head / words", sk=LI)]
LB2 = [MC("What percentage of emotion words are neutral?", "20 per cent", ["30 per cent", "50 per cent"], reason="20 per cent are neutral"),
       MC("What example of a worry does Dr Redman give?", "an exam, work or money", ["the weather", "a holiday"], reason="like an exam, or work or money"),
       MC("How does the presenter react?", "she understands and finds it interesting", ["she disagrees strongly", "she laughs"], reason="Yes, I see. That's very interesting."),
       C("Complete the summary. (2 marks)", "When you feel negative, you {0} the problem carefully. When things are going {1}, you don't need to.", ["analyse", "well"], "", "analyse / well", sk=LI)]
TXA = """The Walking School Bus
Two years ago, a primary school in Hai Phong had a problem. Most children came to school by motorbike or car, and many arrived tired and unfocused.
The head teacher suggested a 'walking school bus'. Every morning, two parents walk a set route, and children join the 'bus' at different 'stops' along the way.
The results have been remarkable. Teachers say pupils concentrate more easily in the first lesson, and the school nurse reports that children catch colds less often than before.
'At first I was absolutely exhausted,' laughs one mother. 'Now I'm the fittest I've ever been!' The idea is so popular that three other schools are copying it."""
TXB = """A Kitchen That Feeds a Street
In a narrow street in Hue, a café owner noticed something sad: every evening she threw away bowls of good soup and rice that hadn't been sold.
So she started a simple idea. Any food left at closing time is put in boxes on a shelf outside, and anyone who needs it can take it for free.
'The waste was really upsetting me,' she says. 'Now the food goes to students, workers and older neighbours.' Some customers have started paying for an extra meal so that it can be left on the shelf.
The shelf is empty by nine every night. 'It must be helping,' she smiles. 'Nobody takes food they don't need.'"""
RA = [MC("Where is the school?", "in Hai Phong", ["in Hue", "in Da Nang"], reason="a primary school in Hai Phong"),
      MC("How did most children come to school before?", "by motorbike or car", ["on foot", "by bicycle"], reason="by motorbike or car"),
      MC("Who walks with the children?", "two parents", ["the head teacher", "the school nurse"], reason="two parents walk a set route"),
      MC("What do teachers say has changed?", "pupils concentrate more easily", ["pupils are more tired", "nothing"], reason="pupils concentrate more easily in the first lesson"),
      MC("How did the mother feel at first?", "absolutely exhausted", ["very bored", "a bit angry"], reason="At first I was absolutely exhausted"),
      F("In paragraph 1, which word means 'not able to concentrate'? Type it.", "unfocused", "", "unfocused", sk=RD),
      C("Evidence (2 marks): do the children get ill more often now? Type yes or no, then copy the words that show it.", EV, ["no", "/children catch colds less often than before/i || children catch colds less often than before"], "", "no – “children catch colds less often than before”.", sk=RD),
      C("Evidence (2 marks): are other schools interested in the idea? Type yes or no, then copy the words that show it.", EV, ["yes", "/three other schools are copying it/i || three other schools are copying it"], "", "yes – “three other schools are copying it”.", sk=RD)]
RB = [MC("What did the café owner notice?", "she threw away good food every evening", ["customers were rude", "the street was dirty"], reason="every evening she threw away bowls of good soup and rice"),
      MC("Where is the leftover food put?", "in boxes on a shelf outside", ["in the bin", "in her fridge"], reason="put in boxes on a shelf outside"),
      MC("How much does the food cost?", "nothing", ["half price", "ten thousand dong"], reason="anyone who needs it can take it for free"),
      MC("Who takes the food?", "students, workers and older neighbours", ["only tourists", "only children"], reason="the food goes to students, workers and older neighbours"),
      MC("What have some customers started doing?", "paying for an extra meal", ["complaining", "cooking at home"], reason="paying for an extra meal"),
      F("In paragraph 3, which word means 'making someone unhappy'? Type it.", "upsetting", "", "upsetting", sk=RD),
      C("Evidence (2 marks): does food stay on the shelf all night? Type yes or no, then copy the words that show it.", EV, ["no", "/the shelf is empty by nine every night/i || The shelf is empty by nine every night"], "", "no – “The shelf is empty by nine every night”.", sk=RD),
      C("Evidence (2 marks): does the owner think the idea works? Type yes or no, then copy the words that show it.", EV, ["yes", "/it must be helping/i || It must be helping"], "", "yes – “It must be helping”.", sk=RD)]
GA = [F("Use of English: ___ health of children depends on their diet.", "The", "", "The", sk=AR), F("Use of English: Active people recover more ___. (quick)", "quickly", "", "quickly", sk=CM),
      F("Use of English: I see what you ___, but I disagree.", "mean", "", "mean", sk=AG), F("Use of English: She must have ___ her keys. (lose)", "lost", "", "lost", sk=MH),
      F("Use of English: He was absolutely ___. (strong form of angry)", "furious", "", "furious", sk=IS), F("Use of English: I ___ a bit nervous before tests.", "get", "", "get", sk=GQ),
      F("Use of English: Avoid ___ coffee in the evening. (drink)", "drinking", "", "drinking", sk=AD), F("Use of English: He shouted ___. (angry)", "angrily", "", "angrily", sk=AV),
      F("Use of English: They catch colds less ___.", "often", "", "often", sk=CM),
      MC("Use of English: Choose the correct sentence.", "They can't have won the match.", ["They can't have win the match.", "They can't won the match."], reason="can't have + past participle")]
GB = [F("Use of English: Good ___ helps you grow. (the food your body needs)", "nutrition", "", "nutrition", sk=AR), F("Use of English: I feel ___ now. (healthy)", "healthier", "", "healthier", sk=CM),
      F("Use of English: On the other ___, naps help.", "hand", "", "hand", sk=AG), F("Use of English: He ___ have missed the bus. (perhaps)", "might|could|may", "", "might", sk=MH),
      F("Use of English: I'm ___ tired. (ordinary adjective)", "very|really|extremely", "", "very", sk=IS), F("Use of English: I'm ___ sociable. (fairly)", "quite", "", "quite", sk=GQ),
      F("Use of English: Try ___ a book before bed. (read)", "reading", "", "reading", sk=AD), F("Use of English: She spoke ___. (gentle)", "gently", "", "gently", sk=AV),
      F("Use of English: ___ importance of sleep is often forgotten.", "The", "", "The", sk=AR),
      MC("Use of English: Choose the correct sentence.", "She was absolutely furious.", ["She was very furious.", "She was absolutely angry."], reason="absolutely + strong adjective")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence guessing what happened to someone who looks exhausted. Use must have or might have.",
            [("uses must / might have", "\\b(must|might|could|may) have\\b"), ("uses a past participle", "\\bhave \\w+(ed|en|n|t|ne)\\b")],
            "He must have run all the way to school.", words=6, sent=(1, 1), o="O4", hint="He must have … / She might have …")
    q28 = W("Q28 (2 marks). Write TWO sentences about sleep: one that partly agrees with 'Phones should be banned at night', and one with a comparative adverb.",
            [("partly agrees", "\\b(some of|but not all|on the other hand|i see what you mean|up to a point|that's true, but)\\b"), ("comparative adverb", "\\b(more|less) \\w+ly\\b|\\b(faster|better|harder|earlier|later|worse)\\b")],
            "I see what you mean, but I use my phone as an alarm. When I switch it off earlier, I fall asleep more quickly.", words=14, sent=(2, 2), o="O3", hint="I see what you mean, but … · … more quickly …")
    q29 = W("Q29 (6 marks). Write an advice leaflet (80–100 words) for teenagers about staying healthy and happy during exams. Use headings and at least four pieces of advice.",
            [("Content: at least four pieces of advice", "(\\b(try|avoid|should|shouldn't|good idea|don't|make sure|remember)\\b[\\s\\S]*){4}"), ("Content: gives reasons", "\\b(because|so that|helps|will|so)\\b"),
             ("Organisation: headings or sections", "\\n"), ("Organisation: clear opening", "^.{3,60}[:\\n]"),
             ("Language: imperatives", "(^|[.:\\n]\\s*)(try|avoid|eat|drink|take|go|keep|talk|switch|make|get)\\b"), ("Language: try / avoid + -ing", "\\b(try|avoid) \\w+ing\\b")],
            "Survive exam week!\nSleep well: Try going to bed at the same time every night. You'll remember more if you're not tired.\nEat for energy: Avoid eating junk food. Fruit, eggs and rice give you energy for longer.\nTake breaks: You shouldn't study for hours without stopping. Go for a short walk every hour.\nTalk about it: It's a good idea to share your worries with a friend or a parent, because problems feel smaller when you talk about them.",
            words=70, sent=(5, 14), o="O7", hint="Heading: … · Try …ing · Avoid …ing · You shouldn't … · It's a good idea to …")
    return [q27, q28, q29]


TESTS = {2: (paper((T08t, LA1), (T11t, LA2), TXA, RA, GA, writing_set()), paper((T09t, LB1), (T10t, LB2), TXB, RB, GB, writing_set()))}
