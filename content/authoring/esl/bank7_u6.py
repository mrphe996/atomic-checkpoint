# -*- coding: utf-8 -*-
"""Camday ESL Stage 7 · Unit 6 Sports and games: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE7 recordings (Tracks 40–46); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

CN, AB, PR, MA, PT = "Compound nouns", "Abstract nouns", "Pronouns: everyone, anyone, no one …", "Talking about a match", "Past simple with time expressions"
CA, PF, FE = "Comparative adverbs in a discussion", "Writing a profile", "Showing feelings"

# ================================================================== 6.1 compound nouns (Track 41 + repeat Track 40)
T41 = L("Track 41 · Sports commentaries", "You will hear eight short sports commentaries.", "cup:ge7/track41",
        [{"e": "🏏", "t": "Cricket"}, {"e": "🎾", "t": "Tennis"}, {"e": "⚽", "t": "Football"}])
L61 = lis([MC("Listen to Track 41. Which sport is commentary 1 about?", "cricket", ["baseball", "tennis"], o="O1", skill=LI, reason="The ball hit the stumps – he's out first ball."),
           F("Listen again. Commentary 2 is tennis. What is the score? Type it as words.", "love fifteen|love-fifteen|love–fifteen|0-15", "l… f…", "Love–fifteen.", sk=LI),
           F("Listen again. In commentary 4, how many times in a row has the golfer won the championship? Type a number.", "3|three", "", "for the third time in a row", sk=LI),
           MC("Listen again. In commentary 5, why does the referee give a penalty?", "there was a dangerous tackle", ["the goalkeeper was late", "the ball hit the net"], o="O1", skill=LI, reason="It was a dangerous tackle. So that's a penalty."),
           MC("Listen again. In commentary 8, what colour is the cyclist's helmet?", "yellow", ["red", "white"], o="O1", skill=LI, reason="wearing a yellow helmet")], T41)
LR61 = REP("Track 40: people talk about their sports. Listen, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge7/track40-1", "Sit down in the saddle and don't hold the reins too tightly.", "What does a rider hold? Type one word.", "reins", "r…", "the reins", ("🏇", "Riding")),
            seg("cup:ge7/track40-2", "I've only tried it twice, but I love being in the mountains.", "How many times has she tried it? Type a word.", "twice|two|2", "", "only tried it twice", ("🏂", "Snowboarding")),
            seg("cup:ge7/track40-3", "I take my skateboard everywhere.", "Type the compound noun you hear.", "skateboard", "s…", "skate + board", ("🛹", "Skateboard")),
            seg("cup:ge7/track40-4", "We all wear knee pads and helmets though – that's important.", "Type the compound noun: ___ pads.", "knee", "", "knee pads", ("🦵", "Knee pads")),
            seg("cup:ge7/track40-5", "I train every morning. I go up and down the fast lane.", "When does he train? Every ___. Type one word.", "morning", "", "every morning", ("🏊", "Swimming"))], o="O1")
P61 = [F("Example: a pool for swimming = a swimming pool.\nNow you: shoes for running = running ___", "shoes", "", "running shoes", sk=CN),
       F("My brother is the team's goal___. (he stops the ball)", "keeper", "", "goalkeeper", sk=CN),
       F("She plays table ___ every lunchtime.", "tennis", "", "table tennis", (("tenis", "Two n's: tennis."),), sk=CN),
       F("There are two tennis ___ on the court. (player)", "players", "", "Only the second word is plural.", (("tennises players", "Only the second word changes."),), sk=CN),
       F("The ___ jump is my favourite event. (not low)", "high", "", "high jump", sk=CN),
       F("You need a ___ to play badminton.", "racket", "", "racket", sk="Vocabulary"),
       F("Ice ___ is a fast team game on ice.", "hockey", "", "ice hockey", sk=CN),
       # Practice
       F("Type the compound noun: a board you ride on wheels.", "skateboard", "s…", "skateboard", sk=CN),
       F("Type the compound noun: a track for running.", "running track", "r… t…", "running track", sk=CN),
       F("Type the compound noun: a hall for sports.", "sports hall", "s… h…", "sports hall", sk=CN),
       F("Find the mistake. Type the whole sentence correctly: “There are three footballs players in my class.”", "There are three football players in my class", "", "Only the second word is plural.", sk=CN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I'm going to the pool swimming.”", "I'm going to the swimming pool|I am going to the swimming pool", "", "The kind first: swimming pool.", sk=CN, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He is a very good keeper goal.”", "He is a very good goalkeeper|He's a very good goalkeeper", "", "goalkeeper", sk=CN, d="H"),
       F("Type the word: the person who makes sure players follow the rules.", "referee|a referee", "r…", "referee", sk="Vocabulary"),
       F("Type the word: glasses that protect your eyes in water.", "goggles", "g…", "goggles", sk="Vocabulary"),
       C("Complete the sports notice.", "This week: {0} tennis in the sports hall, a football match on the {1}, and the high {2} on the running {3}.",
         ["table", "pitch", "jump", "track"], "compound nouns", "table / pitch / jump / track", sk=CN, d="H"),
       # Advanced
       F("Write one sentence about your favourite sport. Use a compound noun.", "/\\b(football|basketball|volleyball|badminton|table tennis|ice hockey|swimming pool|skateboard\\w*|goalkeeper|running \\w+|high jump|long jump|sports \\w+)\\b/i", "My favourite …", "My favourite sport is table tennis.", sk=CN, d="H",
         ans="My favourite sport is table tennis"),
       F("Explain what a goalkeeper does in one sentence.", "/\\b(stop|stops|save|saves|catch|catches)\\b/i", "A goalkeeper …", "A goalkeeper stops the ball going into the goal.", sk=CN, d="H",
         ans="A goalkeeper stops the ball going into the goal"),
       W("Describe a sport you play or watch (3–4 sentences). Name two pieces of equipment and two people in the sport. Use compound nouns.",
         [("names equipment", "racket|ball|net|helmet|goggles|skates|board|shoes|bat|glove|saddle|reins|stumps"), ("names people in the sport", "player|referee|goalkeeper|coach|rider|umpire|caddie|captain")],
         "I play badminton at the sports centre every Saturday. You need a racket and a shuttlecock. In a match, there are two players or four players, and an umpire who makes sure everyone follows the rules.",
         words=26, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: a ball for football = a ___", "football", "", "football", sk=CN),
       F("Review: a jump that is long = a long ___", "jump", "", "long jump", sk=CN),
       MC("Review: which is correct?", "two basketball players", ["two basketballs players", "two players basketball"], o="O1", skill=CN, reason="Only the second word is plural."),
       ]
BANK_61 = {"r": L61[:2] + P61[0:5], "p": L61[2:] + [LR61] + P61[5:15], "a": P61[15:18], "m": P61[18:22]}

# ================================================================== 6.2 abstract nouns
P62 = [F("Example: strong → strength\nNow you: confident → ___", "confidence", "", "confidence", (("confidency", "confident → confidence."),), sk=AB),
       F("agile → ___", "agility", "", "agility", sk=AB),
       F("determined → ___", "determination", "", "determination", sk=AB),
       F("courageous → ___", "courage", "", "courage", sk=AB),
       F("enthusiastic → ___", "enthusiasm", "", "enthusiasm", sk=AB),
       F("Weightlifters need a lot of ___. (strong)", "strength", "", "strength", (("strongness", "strong → strength."),), sk=AB),
       F("Tennis players need good hand–eye ___. (coordinated)", "coordination", "", "coordination", sk=AB),
       # Practice
       F("fast → ___", "speed", "", "speed", sk=AB),
       F("self-disciplined → ___", "self-discipline", "", "self-discipline", sk=AB),
       F("If you can keep going for a long time, you have great ___.", "stamina", "", "stamina", sk="Vocabulary"),
       F("Find the mistake. Type the whole sentence correctly: “You need the strength to lift weights.” (in general)", "You need strength to lift weights", "", "General → no article.", sk=AB, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She has a lot of confident.”", "She has a lot of confidence", "", "noun: confidence", sk=AB, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Gymnasts need agile.”", "Gymnasts need agility", "", "noun: agility", sk=AB, d="H"),
       F("Type the word: not giving up when something is difficult.", "determination", "d…", "determination", sk="Vocabulary"),
       F("Type the word: the ability to do something frightening.", "courage", "c…", "courage", sk="Vocabulary"),
       C("Complete the coach's advice.", "To be a great runner, you need {0} (strong) in your legs, {1} (determined) when you are tired and {2} (confident) in yourself. Your {3} (enthusiastic) will help the whole team.",
         ["strength", "determination", "confidence", "enthusiasm"], "abstract nouns", "strength / determination / confidence / enthusiasm", sk=AB, d="H"),
       F("Practice: Footballers need ___ to play for 90 minutes.", "stamina", "", "stamina", sk=AB),
       F("Practice: Showjumpers need great ___ to ride at high fences. (courageous)", "courage", "", "courage", sk=AB),
       # Advanced
       F("Write one sentence: which quality do you need most for your favourite sport?", "/\\b(strength|stamina|agility|coordination|determination|confidence|courage|enthusiasm|speed|self-discipline)\\b/i", "For … you need …", "For swimming, you need a lot of stamina.", sk=AB, d="H",
         ans="For swimming, you need a lot of stamina"),
       F("Write one sentence with 'the confidence that' or 'the courage to'.", "/\\bthe (confidence that|courage to|strength to|determination to)\\b/i", "You need the courage to …", "You need the courage to jump from the high board.", sk=AB, d="H",
         ans="You need the courage to jump from the high board"),
       W("What qualities do you need to be good at a sport you know? Write 3–4 sentences with three abstract nouns and say why.",
         [("uses three abstract nouns", "(\\b(strength|stamina|agility|coordination|determination|confidence|courage|enthusiasm|speed|self-discipline|concentration)\\b[\\s\\S]*){3}"), ("gives a reason", "because|so|when|if")],
         "To be good at football, you need speed and stamina because you run a lot. You also need coordination to control the ball. Most of all, you need determination when your team is losing.",
         words=26, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: speedy → ___", "speed", "", "speed", sk=AB),
       F("Review: If you are confident, you have ___.", "confidence", "", "confidence", sk=AB),
       MC("Review: which sentence is correct?", "You need strength and stamina.", ["You need strong and stamina.", "You need the strengths and the staminas."], o="O2", skill=AB, reason="General abstract nouns: no article."),
       ]
P62 += [F("Practice: concentrate → ___", "concentration", "", "concentration", sk=AB), F("Practice: Archers need great ___ to hit the target. (concentrate)", "concentration", "", "concentration", sk=AB)]
BANK_62 = {"r": P62[0:7], "p": P62[7:18] + P62[24:], "a": P62[18:21], "m": P62[21:24]}

# ================================================================== 6.3 everyone / anyone / no one (Track 42)
T42 = L("Track 42 · At the Winter Paralympics", "A reporter asks people what they think of the Winter Paralympics.", "cup:ge7/track42",
        [{"e": "🎤", "t": "Interviews"}, {"e": "🏒", "t": "Ice sledge hockey"}, {"e": "🎿", "t": "Biathlon"}])
L63 = lis([MC("Listen to Track 42. Which event does the first boy talk about?", "ice sledge hockey", ["the biathlon", "wheelchair curling"], o="O3", skill=LI, reason="Yes, the ice sledge hockey."),
           MC("Listen again. Why does the first girl want to try snowboarding again?", "watching the snowboarders inspired her", ["her doctor told her to", "her friends asked her"], o="O3", skill=LI, reason="when I watched the snowboarding yesterday, I thought, 'I could do that'"),
           MC("Listen again. In the biathlon, athletes do cross-country skiing and …", "shooting", ["skating", "snowboarding"], o="O3", skill=LI, reason="hand–eye coordination for the shooting"),
           MC("Listen again. Which quality do you need for the shooting?", "hand–eye coordination", ["speed", "courage"], o="O3", skill=LI, reason="you need brilliant hand–eye coordination for the shooting"),
           MC("Listen again. Which does the second boy think is more exciting?", "the Paralympics", ["the Olympics", "both are the same"], o="O3", skill=LI, reason="The Paralympics are more exciting than the Olympics.")], T42)
P63 = [F("Example: Everyone was amazed. (all the people)\nNow you: ___ stops them. (no thing)", "Nothing", "", "Nothing stops them.", (("Anything", "No thing = nothing."),), sk=PR),
       F("Everybody ___ having a great time.", "is", "", "singular verb", (("are", "Everybody takes a singular verb."),), sk=PR),
       F("I've never seen ___ like it.", "anything", "", "never + anything", sk=PR),
       F("Is there ___ who wasn't inspired?", "anyone|anybody", "", "Questions → anyone", sk=PR),
       F("We all got tickets, so ___ was disappointed.", "nobody|no one", "", "nobody", sk=PR),
       F("___ about the Games was brilliant. (all the things)", "Everything", "", "Everything", sk=PR),
       F("There wasn't ___ left in the shop.", "anything", "", "negative → anything", sk=PR),
       # Practice
       F("___ in my class likes sport. (all the people)", "Everyone|Everybody", "", "Everyone", sk=PR),
       F("I looked everywhere, but I couldn't find ___. (a thing)", "anything", "", "anything", sk=PR),
       F("___ came to the match because it was raining. (no person)", "Nobody|No one", "", "Nobody", sk=PR),
       F("Find the mistake. Type the whole sentence correctly: “Everyone are happy.”", "Everyone is happy", "", "Singular verb.", sk=PR, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I didn't see nothing.”", "I didn't see anything|I saw nothing", "", "Not + anything (or nothing without not).", sk=PR, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Nobody don't want to leave.”", "Nobody wants to leave", "", "Nobody + singular verb, no not.", sk=PR, d="H"),
       F("Type the word: someone who makes you want to do well.", "inspiration|an inspiration", "i…", "inspiration", sk="Vocabulary"),
       F("Type the words: stop trying. (two words)", "give up", "g… u…", "give up", sk="Vocabulary"),
       C("Complete the report.", "{0} was amazed by the wheelchair rugby. The players didn't give up – {1} stopped them! I've never seen {2} like it. Is there {3} who didn't enjoy it?",
         ["Everyone|Everybody", "nothing", "anything", "anyone|anybody"], "everyone / nothing / anything / anyone", "Everyone / nothing / anything / anyone", sk=PR, d="H"),
       F("Practice: Did ___ call me? (a person – question)", "anyone|anybody", "", "anyone", sk=PR),
       # Advanced
       F("Write one sentence about a sports event you enjoyed. Start with Everyone or Everybody.", "/^\\s*every(one|body)\\b.*\\b(was|is|had|has|enjoyed|cheered|loved)\\b/i", "Everyone was …", "Everyone was excited at the final.", sk=PR, d="H",
         ans="Everyone was excited at the final"),
       F("Write one sentence with 'never … anything like it'.", "/\\bnever\\b.*\\banything like it\\b/i", "I've never seen …", "I've never seen anything like it.", sk=PR, d="H", ans="I've never seen anything like it"),
       W("Write 3–4 sentences about an event you enjoyed (a match, a concert or a festival). Give your impressions with everyone / everybody, nothing / nobody and anything.",
         [("uses everyone / everybody / everything", "\\bevery(one|body|thing)\\b"), ("uses nothing / nobody / no one", "\\b(nothing|nobody|no one)\\b"), ("uses anything / anyone", "\\bany(thing|one|body)\\b")],
         "Last year, I went to a dragon-boat race. Everyone on the riverbank was cheering. Nobody wanted to go home, and nothing could stop the winning team. I've never seen anything like it.",
         words=26, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: ___ was ready, so we started. (all the people)", "Everyone|Everybody", "", "Everyone", sk=PR),
       F("Review: I didn't buy ___ at the shop.", "anything", "", "anything", sk=PR),
       MC("Review: which sentence is correct?", "Nothing stops them.", ["Nothing don't stop them.", "Anything stops them."], o="O3", skill=PR, reason="nothing already has a negative meaning."),
       ]
BANK_63 = {"r": L63[:2] + P63[0:5], "p": L63[2:] + P63[5:16], "a": P63[16:19], "m": P63[19:23]}

# ================================================================== 6.4 a football match (Track 43)
T43 = L("Track 43 · A TV sports quiz", "Two contestants answer questions about a famous football final.", "cup:ge7/track43", [{"e": "📺", "t": "A quiz"}, {"e": "⚽", "t": "The final"}, {"e": "🏆", "t": "The cup"}])
L64 = lis([MC("Listen to Track 43. Who was playing in the final?", "AC Milan against Liverpool", ["Liverpool against Chelsea", "AC Milan against Real Madrid"], o="O4", skill=LI, reason="It was AC Milan against Liverpool."),
           F("Listen again. In which year was the match? Type the year.", "2005", "", "on the 25th of May 2005", sk=LI),
           MC("Listen again. What was the score at half-time?", "three–nil to AC Milan", ["one–all", "two–nil to Liverpool"], o="O4", skill=LI, reason="the Italian team was 3–nil up at half-time"),
           MC("Listen again. What was the score at full-time?", "three–all", ["three–two", "three–nil"], o="O4", skill=LI, reason="It was three–all at full-time."),
           MC("Listen again. How did Liverpool win?", "3–2 on penalties", ["in extra time", "4–3 at full-time"], o="O4", skill=LI, reason="Liverpool won 3–2 on penalties.")], T43)
P64 = [F("2–0 is two–___. Type the word.", "nil", "", "two–nil", sk=MA), F("3–3 is three–___. Type the word.", "all", "", "three–all", sk=MA),
       F("It was our school ___ Hill School.", "against", "", "A against B", sk=MA), F("Type the word: a result where both teams have the same score.", "draw|a draw", "d…", "draw", sk="Vocabulary"),
       F("Find the mistake. Type the whole sentence correctly: “At half-time, we were two-zero up.”", "At half-time, we were two-nil up|At half-time we were two-nil up|At half-time, we were two–nil up", "", "two–nil", sk=MA, d="H"),
       F("Write one sentence about a match you watched. Use the past simple and a score.", "/\\b(won|lost|scored|drew|beat|was|were)\\b.*\\b(\\d|nil|all|one|two|three|four)\\b/i", "… won …–…", "Vietnam beat Thailand two–one in the final.", sk=MA, d="H",
         ans="Vietnam beat Thailand two–one in the final"),
       W("Write a short match report (3–4 sentences): who was playing, what happened in each half and the final score.",
         [("says who was playing", "against|v\\b|versus|played"), ("uses the past simple", "\\b(scored|won|lost|played|was|were|beat|drew)\\b"), ("gives a score", "\\b(nil|all|\\d)\\b")],
         "It was our class against Class 7B. They scored first, and it was one–nil at half-time. In the second half, Lan scored twice. We won two–one!", words=24, sent=(3, 5), sk="Writing", d="VH")]
BANK_64 = {"r": L64[:3] + P64[:4], "p": L64[3:] + P64[4:]}

# ================================================================== 6.5 the ancient Olympics (light)
P65 = [F("The first Olympic Games ___ in 776 BCE. (begin)", "began", "", "begin → began", sk=PT), F("They took place ___ four years.", "every", "", "every four years", sk=PT),
       F("Athletes trained ___ ten months.", "for", "", "for + a period", sk=PT), F("The Games continued ___ 394 CE.", "until", "", "until", sk=PT),
       F("They started about 2,800 years ___.", "ago", "", "… ago", sk=PT), F("Type the word: a person who watches an event.", "spectator|a spectator", "s…", "spectator", sk="Vocabulary"),
       F("Find the mistake. Type the whole sentence correctly: “Women didn't took part.”", "Women didn't take part|Women did not take part", "", "didn't + base verb", sk=PT, d="H"),
       F("Write one sentence about the modern Olympics with 'every four years'.", "/every four years/i", "The Olympics …", "The modern Olympics take place every four years.", sk=PT, d="H", ans="The modern Olympics take place every four years")]
BANK_65 = {"r": P65[:7], "p": P65[7:]}

# ================================================================== 6.6 comparative adverbs in a discussion (Track 45)
T45 = L("Track 45 · Animals in sport", "A radio programme: a vet and an animal welfare expert discuss horse and camel racing.", "cup:ge7/track45",
        [{"e": "📻", "t": "Radio"}, {"e": "🐎", "t": "Horses"}, {"e": "🐪", "t": "Camels"}])
L66 = lis([F("Listen to Track 45. How fast can a racehorse run? Up to ___ kilometres per hour. Type a number.", "88|eighty-eight", "", "race horses can reach speeds of 88 kilometres per hour", sk=LI),
           F("Listen again. How fast can a camel run in a short sprint? Up to ___ km/h. Type a number.", "65|sixty-five", "", "up to 65 kilometres per hour", sk=LI),
           MC("Listen again. What can camels do better than horses?", "keep going for longer", ["run faster in a sprint", "jump higher"], o="O6", skill=LI, reason="they can keep going much longer than a horse"),
           MC("Listen again. What is Adel's main reason against racing?", "the animal doesn't have a choice", ["the races are too long", "it costs too much"], o="O6", skill=LI, reason="the animal doesn't have a choice"),
           MC("Listen again. What does Lauren say has changed?", "horses get injured far less often now", ["camels are faster now", "there are no more races"], o="O6", skill=LI, reason="Horses get injured and exhausted far less frequently now.")], T45)
P66 = [F("Example: fast → faster\nNow you: Camels can keep going much ___ than horses. (long)", "longer", "", "longer", sk=CA),
       F("Horses run ___ than camels over short distances. (fast)", "faster", "", "faster", (("more fast", "Short adverb: faster."),), sk=CA),
       F("Camels don't run as ___ as horses.", "fast", "", "not as fast as", sk=CA),
       F("Camels can run ___ than horses. (far)", "further|farther", "", "far → further", sk=CA),
       F("Racing is much ___ safely organised now. (more / most)", "more", "", "more safely", sk=CA),
       F("I see what you ___, but I don't agree.", "mean", "", "I see what you mean, but …", sk=CA),
       F("Can you explain what you ___?", "mean", "", "explain what you mean", sk=CA),
       # Practice
       F("She trains ___ than her brother. (hard)", "harder", "", "harder", sk=CA),
       F("My dog behaves ___ than my cat. (good → adverb)", "better", "", "well → better", sk=CA),
       F("Horses get injured far ___ often than before. (opposite of more)", "less", "", "far less often", sk=CA),
       F("Find the mistake. Type the whole sentence correctly: “Camels run more slow than horses.”", "Camels run more slowly than horses|Camels run slower than horses", "", "more slowly", sk=CA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Horses don't run as far than camels.”", "Horses don't run as far as camels|Horses do not run as far as camels", "", "as … as", sk=CA, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I agree you.”", "I agree with you", "", "agree with", sk=CA, d="H"),
       F("Type the word: a doctor for animals.", "vet|a vet", "v…", "vet", sk="Vocabulary"),
       F("Type the word: very, very tired.", "exhausted", "e…", "exhausted", sk="Vocabulary"),
       C("Complete the discussion.", "A: I {0} it's fair to race horses. B: I see what you {1}, but they don't choose. A: That's {2}, but they run much {3} (fast) when they're free.",
         ["think", "mean", "true", "faster"], "opinion / clarification / agreement / comparative", "think / mean / true / faster", sk=CA, d="H"),
       F("Practice: Could I just ___ that horses love running?", "say", "", "Could I just say …?", sk=CA),
       F("Practice: In other ___, you think it's unfair?", "words", "", "In other words …", sk=CA),
       # Advanced
       F("Give your opinion in one sentence: is it fair to use animals in sport? Start with I think or I don't think.", "/^\\s*i (don't |do not )?think\\b/i", "I think …", "I don't think it's fair because the animals can't choose.", sk=CA, d="H",
         ans="I don't think it's fair because the animals can't choose"),
       F("Write one sentence comparing two animals with a comparative adverb.", "/\\b(\\w+er|more \\w+ly|less \\w+ly|better|worse|further|farther)\\s+than\\b/i", "… runs faster than …", "A cheetah runs much faster than a horse.", sk=CA, d="H",
         ans="A cheetah runs much faster than a horse"),
       W("Write your side of a discussion (3–4 sentences): is it fair to use animals in sport? Give an opinion, answer the other side and use a comparative adverb.",
         [("gives an opinion", "i think|i don't think|it seems to me|in my opinion"), ("answers the other side", "i see what you mean|that's true, but|i agree|i don't agree|however"), ("uses a comparative adverb", "\\b(\\w+er|more \\w+ly|less \\w+ly|better|further)\\s+than\\b|\\bas \\w+ as\\b")],
         "I don't think it's fair to race animals. I see what you mean about good vets, but horses still get injured. They run faster than they want to because the riders push them. In my opinion, the animals' welfare is more important than a prize.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: Cheetahs run ___ than lions. (fast)", "faster", "", "faster", sk=CA),
       F("Review: I'm not sure what you ___.", "mean", "", "mean", sk=CA),
       MC("Review: which sentence is correct?", "Camels can keep going much longer than horses.", ["Camels can keep going much more long than horses.", "Camels can keep going much longest than horses."], o="O6", skill=CA, reason="long → longer; much makes it stronger."),
       ]
BANK_66 = {"r": L66[:2] + P66[0:5], "p": L66[2:] + P66[5:16], "a": P66[16:19], "m": P66[19:]}

# ================================================================== 6.7 profile (light)
P67 = [F("Mai, ___ was born in 2005, is a swimmer.", "who", "", "who for people", sk=PF), F("She ___ swimming when she was eight. (take up)", "took up", "", "took up", sk=PF),
       F("He made his ___ at the Games in 2022.", "debut", "", "made his debut", sk=PF), F("Her coach ___ her to try para-swimming. (inspire)", "inspired", "", "inspired", sk=PF),
       F("Type the word: the exact words that someone said.", "quote|a quote", "q…", "quote", sk="Vocabulary"),
       MC("Which paragraph of a profile usually has a quote?", "the last paragraph", ["the first paragraph", "the title"], o="O7", skill=PF, reason="Paragraph 3: a quote from the athlete."),
       F("Find the mistake. Type the whole sentence correctly: “She took up swimming in when she was eight.”", "She took up swimming when she was eight", "", "took up … when", sk=PF, d="H"),
       F("Write the first sentence of a profile: name, nationality and sport.", "/[A-Z][a-z]+.*\\b(is|was)\\b.*\\b(player|athlete|swimmer|runner|footballer|gymnast|cyclist)\\b/", "… is a … player from …", "Hoang Nam is a Vietnamese badminton player.", sk=PF, d="H",
         ans="Hoang Nam is a Vietnamese badminton player")]
BANK_67 = {"r": P67[:7], "p": P67[7:]}

# ================================================================== 6.9 fiction (Track 46)
T46 = L("Track 46 · A girl who loves football", "You will hear part of a novel. A girl goes to her first training session with a football team.", "cup:ge7/track46",
        [{"e": "📖", "t": "A novel"}, {"e": "⚽", "t": "Training"}, {"e": "🧑‍🏫", "t": "The coach"}])
L69 = lis([MC("Listen to Track 46. Where does the girl usually play football?", "in the park", ["at school", "for a big club"], o="O9", skill=LI, reason="'In the park.'"),
           MC("Listen again. What hasn't she got?", "football boots", ["a shirt", "a ball"], o="O9", skill=LI, reason="'I haven't got any.'"),
           MC("Listen again. How does she feel when the ball is at her feet?", "she loses her nerves", ["she feels sick", "she wants to go home"], o="O9", skill=LI, reason="once the ball was at my feet, I lost all my nerves")], T46)
P69 = [F("When she saw her name, Hoa grinned from ear to ___.", "ear", "", "grinned from ear to ear", sk=FE), F("Type the word: a regular, repeated beat.", "rhythm", "r…", "rhythm", sk="Vocabulary"),
       F("Hoa's face ___ when she heard the bad news.", "fell", "", "her face fell", sk=FE), F("After the race, Hoa glowed with ___.", "pride", "", "glowed with pride", sk=FE),
       W("Write 3–4 sentences about a character before and after a big race or match. Show the feelings with expressions and actions, and use dialogue.",
         [("uses dialogue in quotation marks", "['‘\"“][^'’\"”]+['’\"”]"), ("shows a feeling with an expression", "grinned|beamed|frowned|face fell|glowed with pride|heart was pounding|bit (his|her) lip|smiled|shook")],
         "Before the final, Nam's heart was pounding. 'What if I miss?' he whispered. Then he scored the winning goal. He grinned from ear to ear and glowed with pride.",
         words=26, sent=(3, 6), sk="Writing", d="VH")]
BANK_69 = {"r": L69 + P69[:4], "p": P69[4:]}

BANK = {"6.1": BANK_61, "6.2": BANK_62, "6.3": BANK_63, "6.4": BANK_64, "6.5": BANK_65, "6.6": BANK_66, "6.7": BANK_67, "6.9": BANK_69}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 7, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "6.1": R("School newsletter", "Read about a school sports day and notice compound nouns.", "Lesson 6.1 (LB pp. 130–131)", "Riverside School had a busy Sports Day.",
             [["record", "the best result ever"], ["cheer", "shout to show support"], ["tournament", "a competition with many games"], ["track", "a path for running races"]],
             "As you read, find five compound nouns.",
             MC("What is the newsletter about?", "a school sports day", ["a football club", "a swimming lesson"], o="O1", skill=RD, reason="Paragraph 1."),
             [ev(MC("Which three places were busy?", "the pitch, the running track and the swimming pool", ["the library, the hall and the canteen", "the park, the beach and the river"], o="O1", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about the table tennis tournament?", 3, 5, "Paragraph 3."),
              ev(MC("Who was a brilliant goalkeeper?", "Mr Hai, the maths teacher", ["Lan", "the PE teacher"], o="O1", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What might be new next year?", "a skateboarding competition", ["a chess club", "a cycling race"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “The football pitch, the running ___ and the swimming pool”. Type the missing word.", "track", "", "running track", sk=CN),
              F("Paragraph 2: “Lan broke the school record in the ___ jump.” Type the adjective.", "high", "", "high jump", sk=CN)],
             W2("Read to write: which event would you choose at Sports Day? Answer in 2–3 sentences with two compound nouns.", [("uses compound nouns", "(\\b(high jump|long jump|table tennis|football|basketball|swimming pool|running track|sports hall|skateboard\\w*|goalkeeper)\\b[\\s\\S]*){2}"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "I would choose the long jump. I can't play table tennis very well, but I run fast.")),
    "6.2": R("Magazine interviews", "Read what young athletes say about success and notice abstract nouns.", "Lesson 6.2 (LB pp. 132–133)", "Three young athletes talk about their sports.",
             [["beam", "a narrow bar that gymnasts balance on"], ["reaction", "how quickly you move when something happens"], ["self-discipline", "making yourself do what you should do"], ["mind", "the part of you that thinks"]],
             "As you read, find which quality all three athletes agree on.",
             MC("What is the main question in the article?", "what you need to get to the top in sport", ["which sport is the most popular", "how to become a coach"], o="O2", skill=RD, reason="Paragraph 1."),
             [ev(MC("Why does Kim need confidence?", "she must believe she won't fall on the beam", ["she sings in a band", "she is the team captain"], o="O2", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about long-distance running?", 3, 5, "Paragraph 3."),
              ev(MC("What does Sara need because the ball is so fast?", "quick reactions and excellent coordination", ["a bigger racket", "strength"], o="O2", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Why is enthusiasm important, according to Duc?", "without it you won't train hard enough", ["it makes you taller", "the coach likes it"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “Running ten kilometres takes ___.” Type the abstract noun.", "stamina", "", "stamina", sk=AB),
              F("Paragraph 3: “___ is just as important.” Type the abstract noun.", "determination|Determination", "", "determination", sk=AB)],
             W2("Read to write: which athlete do you agree with most? Explain in 2–3 sentences with an abstract noun.", [("names an athlete", "kim|duc|sara"), ("uses an abstract noun", "strength|stamina|agility|coordination|determination|confidence|courage|enthusiasm|self-discipline")],
                "I agree with Duc most. Determination is very important when you are tired.")),
    "6.3": R("Blog post", "Read about a day at the Para Games and notice everyone, nothing, anyone.", "Lesson 6.3 (LB pp. 134–135)", "A student writes about watching para-sports.",
             [["fan", "a person who loves a sport or a team"], ["skill", "the ability to do something well"], ["cheer", "shout to show support"], ["organised", "well planned"]],
             "As you read, find the writer's impressions.",
             MC("What is the writer's main message?", "para-athletes are an inspiration", ["sport is boring", "the stadium was too far"], o="O3", skill=RD, reason="Paragraph 5."),
             [ev(MC("What did the writer know about para-sports before?", "nothing", ["a lot", "only about swimming"], o="O3", skill=RD, reason="Paragraph 1: I didn't know anything."), 1),
              EVQ("Which paragraph is about swimming?", 3, 5, "Paragraph 3."),
              ev(MC("What did everybody do when the swimmer won?", "stood up and cheered", ["went home", "sang a song"], o="O3", skill=RD, reason="Paragraph 3."), 3),
              ev(MC("What was outside the stadium?", "music and food", ["a swimming pool", "a car park"], o="O3", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “___ in the stadium was amazed”. Type the pronoun.", "Everyone", "", "Everyone", sk=PR),
              F("Paragraph 3: “but ___ stopped her.” Type the pronoun.", "nothing", "", "nothing", sk=PR)],
             W2("Read to write: write your impression of a sports event in 2–3 sentences with everyone and nothing.", [("uses everyone / everybody", "\\bevery(one|body)\\b"), ("uses nothing / nobody", "\\b(nothing|nobody|no one)\\b")],
                "Everyone in the stadium was excited at the match. Nothing could stop our team.")),
    "6.4": R("Match report", "Read a report of a cup final and notice how scores are given.", "Lesson 6.4 (LB pp. 136–137)", "Two schools played in a cup final.",
             [["captain", "the leader of a team"], ["header", "hitting the ball with your head"], ["foul", "an action against the rules"], ["save", "stop the ball going into the goal"]],
             "As you read, write down the score at half-time and at full-time.",
             MC("What is the report about?", "a school cup final", ["a training session", "a TV quiz"], o="O4", skill=RD, reason="Paragraph 1."),
             [ev(MC("Who scored first?", "Nam, the Hill School captain", ["Lan", "Hoa"], o="O4", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes the second half?", 3, 5, "Paragraph 3."),
              ev(MC("Why was there a penalty shoot-out?", "nobody scored in extra time", ["it was raining", "the referee was ill"], o="O4", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("How many penalties did the Riverside goalkeeper save?", "two", ["one", "four"], o="O4", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “they were two–___ up at half-time”. Type the word.", "nil", "", "two–nil", sk=MA)],
             W2("Read to write: write Hoa's interview answer about the match in 2–3 sentences (past simple).", [("uses the past simple", "\\b(was|were|scored|won|played|felt|saved)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "It was the best day of my life. I was very nervous before the penalty, but I scored.")),
    "6.5": R("Information text", "Learn about the ancient Olympics and notice time expressions.", "Lesson 6.5 (LB pp. 138–139)", "The Olympic Games are very, very old.",
             [["event", "one competition in a sports programme"], ["chariot", "a cart pulled by horses"], ["crown", "a circle worn on the head by a king or winner"], ["goddess", "a female god"]],
             "As you read, find three differences from the modern Olympics.",
             MC("What is the text about?", "the first Olympic Games in Greece", ["the next Olympic Games", "a famous runner"], o="O5", skill=RD, reason="Paragraph 1."),
             [ev(MC("What was the only event at first?", "a short sprint", ["wrestling", "a chariot race"], o="O5", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph lists the pentathlon events?", 3, 5, "Paragraph 3."),
              ev(MC("What did winners often get from their home city?", "food and money", ["a new house", "a gold medal"], o="O5", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What did women have?", "their own competition", ["the best seats", "no sport at all"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “They took place ___ four years”. Type the time word.", "every", "", "every", sk=PT),
              F("Paragraph 4: “Athletes trained ___ ten months”. Type the preposition.", "for", "", "for", sk=PT)],
             W2("Read to write: write two differences between the ancient and the modern Olympics.", [("uses the past simple", "\\b(was|were|had|took|wore|didn't|did not|lasted)\\b"), ("compares with today", "today|now|modern|but")],
                "In the ancient Games, there were no silver medals, but today there are. Women didn't take part then, but now they do.")),
    "6.6": R("Class debate", "Read a discussion about animals in sport and notice the language of discussion.", "Lesson 6.6 (LB pp. 140–141)", "Two students disagree about animal races.",
             [["choose", "decide what you want"], ["look after", "take care of"], ["course", "the area where a race takes place"], ["natural", "normal for an animal"]],
             "As you read, find one argument for and one against.",
             MC("What is the purpose of the text?", "to show two sides of a discussion", ["to sell horses", "to describe a race"], o="O6", skill=RD, reason="Mai and Tuan give different opinions."),
             [ev(MC("What happens to some animals, according to Mai?", "they get injured", ["they win prizes", "they get bored"], o="O6", skill=RD, reason="Message 2."), 2),
              EVQ("Which line says that horses fall and break their legs?", 4, 6, "Line 4."),
              ev(MC("Which phrase does Tuan use to disagree politely?", "I see what you mean, but", ["You're wrong", "No way"], o="O6", skill=CA, reason="Line 3."), 3),
              ev(MC("What does the teacher do at the end?", "summarises Tuan's idea and asks for more opinions", ["ends the lesson", "agrees with Mai"], o="O6", skill=RD, reason="Line 6."), 6)],
             [F("Line 5: “courses are far ___ now”. Type the comparative.", "safer", "", "far safer", sk=CA),
              F("Line 5: “They run ___ when they're free.” Type the comparative adverb.", "faster", "", "faster", sk=CA)],
             W2("Read to write: whose side are you on, Mai's or Tuan's? Answer in 2–3 sentences.", [("names a side", "mai|tuan"), ("gives a reason", "because|so|as")],
                "I'm on Mai's side because the animals can't choose. I see Tuan's point, but racing is still dangerous.")),
    "6.7": R("Sports profile (model)", "See how a profile of an athlete is organised.", "Lesson 6.7 (LB pp. 142–143)", "Linh Pham is a young para-swimmer (a Camday character).",
             [["impressive", "making people admire you"], ["accident", "something bad that happens by chance"], ["freedom", "being free"], ["compare", "look at how two things are different"]],
             "As you read, find what is in each paragraph.",
             MC("What is the purpose of the text?", "to tell readers about an inspiring athlete", ["to advertise a pool", "to explain swimming rules"], o="O7", skill=RD, reason="It is a profile."),
             [ev(MC("What is in paragraph 1?", "her sport, her debut and her disability", ["her quote", "her date of birth"], o="O7", skill=PF, reason="Paragraph 1."), 1),
              EVQ("Which paragraph says when Linh was born?", 2, 3, "Paragraph 2."),
              ev(MC("Why did Linh fall in love with swimming?", "the speed and the feeling of freedom", ["her friends swam", "it was easy"], o="O7", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is a quote?", 3, 3, "Paragraph 3.")],
             [F("Paragraph 2: “Linh, ___ was born in 2008”. Type the missing word.", "who", "", "who", sk=PF),
              F("Paragraph 2: “inspired her to take ___ swimming”. Type the missing word.", "up", "", "take up", sk=PF)],
             W2("Read to write: write a short quote for an athlete you admire, with says.", [("uses quotation marks", "['‘\"“]"), ("uses says or said", "says|said")],
                "'I train every day because I love my sport,' she says.", words=8, sent=(1, 3))),
    "6.9": R("Story (Camday)", "Read a story and see how the writer shows feelings.", "Lesson 6.9 Fiction (LB pp. 146–148)", "Hoa wants to race with the dragon-boat crew.",
             [["sting", "feel a sharp pain"], ["line up", "stand or wait in a line"], ["sticks", "the thin pieces of wood used to hit a drum"], ["sense", "a natural ability"]],
             "As you read, notice how Hoa's feelings change.",
             MC("What is the story mainly about?", "a girl who gets an unexpected chance in a race", ["a girl who loses her drum", "a boat that sinks"], o="O9", skill=RD, reason="She becomes the drummer when the drummer is ill."),
             [ev(MC("How did Hoa feel when her name wasn't read out?", "disappointed", ["excited", "angry with Mai"], o="O9", skill=FE, reason="Paragraph 1: Her face fell."), 1),
              EVQ("Which paragraph shows that the coach has a problem?", 3, 5, "Paragraph 3."),
              ev(MC("What happened when Hoa beat the drum?", "the paddles hit the water together", ["the boat stopped", "the crowd went quiet"], o="O9", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("Why was the coach pleased even though they didn't win?", "Hoa kept a very good rhythm", ["they were first", "Mai was ill"], o="O9", skill=RD, reason="Paragraph 5: Best rhythm all day."), 5)],
             [F("Paragraph 3: “Hoa ___ from ear to ear.” Type the verb.", "grinned", "", "grinned", sk=FE),
              F("Paragraph 5: “Hoa glowed with ___.” Type the noun.", "pride", "", "pride", sk=FE)],
             W2("Read to write: write what Hoa says to Mai after the race, with a feeling expression.", [("uses quotation marks", "['‘\"“]"), ("shows a feeling", "grinned|beamed|smiled|laughed|glowed|proud|happy")],
                "'We came third, but I loved it!' Hoa said, grinning from ear to ear.", words=10, sent=(1, 3))),
}

STOPS = {
    "6.1": [K("O1", "In the opening text, who broke the school record?", "Lan", "Mr Hai", "the PE teacher", "Lan broke the school record in the high jump."),
            K("O1", "Which word means “the person who makes sure players follow the rules”?", "referee", "goalkeeper", "racket", "referee."),
            K("O1", "A compound noun is …", "two words used together as one noun", "a verb with -ing", "a word with a capital letter", "swimming pool · goalkeeper"),
            K("O1", "Our school has a new swimming ___.", "pool", "swim", "swimmer", "swimming pool."),
            K("O1", "There are two tennis ___ on the court.", "players", "player", "playeres", "Only the second word is plural."),
            K("O1", "The ___ jump is my favourite event. (not low)", "high", "tall", "height", "high jump."),
            K("O1", "Which is correct?", "two football players", "two footballs players", "two players football", "Only the second word changes.")],
    "6.2": [K("O2", "In the opening text, what is the most important thing for Kim?", "confidence", "strength", "speed", "the most important thing is confidence."),
            K("O2", "Which word means “the energy to keep going for a long time”?", "stamina", "agility", "courage", "stamina."),
            K("O2", "An abstract noun is …", "a name for a quality or feeling", "a thing you can touch", "a kind of verb", "strength · confidence"),
            K("O2", "Weightlifters need a lot of ___. (strong)", "strength", "strong", "strongness", "strong → strength."),
            K("O2", "Marathon runners need ___. (determined)", "determination", "determined", "determine", "determined → determination."),
            K("O2", "Her ___ helps the whole team. (enthusiastic)", "enthusiasm", "enthusiastic", "enthusiasms", "enthusiastic → enthusiasm."),
            K("O2", "Which sentence is correct?", "You need strength and stamina.", "You need strong and stamina.", "You need the strength and the stamina in general.", "General → no article.")],
    "6.3": [K("O3", "In the opening text, what did the writer know about para-sports before?", "nothing", "a lot", "only basketball", "I didn't know anything about para-sports before."),
            K("O3", "Which word means “very surprised”?", "amazed", "disabled", "inspired", "amazed."),
            K("O3", "After everyone, nobody and everything we use …", "a singular verb", "a plural verb", "no verb", "Everyone was amazed."),
            K("O3", "___ was amazed by the speed of the players.", "Everyone", "Anyone", "No one", "all the people."),
            K("O3", "I've never seen ___ like it.", "anything", "nothing", "something", "never + anything."),
            K("O3", "We all got tickets, so ___ was disappointed.", "nobody", "anybody", "everybody", "nobody."),
            K("O3", "Which sentence is correct?", "Nothing stops them.", "Nothing don't stop them.", "Anything stops them.", "nothing is already negative.")],
    "6.4": [K("O4", "In the opening report, what was the score at half-time?", "two–nil to Hill School", "one–all", "two–nil to Riverside", "they were two–nil up at half-time."),
            K("O4", "Which word means “a result where both teams have the same score”?", "draw", "penalty", "half-time", "draw."),
            K("O4", "To tell what happened in a match we use …", "the past simple", "the present continuous", "will", "Linh scored in the tenth minute."),
            K("O4", "It was our school ___ Hill School.", "against", "with", "to", "A against B."),
            K("O4", "3–3 is three–___.", "all", "three", "same", "three–all."),
            K("O4", "The match went into ___ time.", "extra", "more", "over", "extra time."),
            K("O4", "Which sentence is correct?", "They won on penalties.", "They won in penalties.", "They win on penalties yesterday.", "won on penalties.")],
    "6.5": [K("O5", "In the opening text, when did the Games begin?", "in 776 BCE", "in 394 CE", "in 1896", "began … in 776 BCE."),
            K("O5", "Which word means “a person who watches an event”?", "spectator", "athlete", "ceremony", "spectator."),
            K("O5", "For finished events in history we use …", "the past simple", "the present simple", "going to", "The Games began in 776 BCE."),
            K("O5", "The Games took place ___ four years.", "every", "each of", "all", "every four years."),
            K("O5", "Athletes trained ___ ten months.", "for", "since", "during", "for + a period."),
            K("O5", "The ancient Olympics started about 2,800 years ___.", "ago", "before", "since", "… years ago."),
            K("O5", "Which sentence is correct?", "Women didn't take part.", "Women didn't took part.", "Women not took part.", "didn't + base verb.")],
    "6.6": [K("O6", "In the opening debate, what does Mai think?", "it isn't fair to race animals", "racing is safe now", "camels are faster", "I don't think it's fair."),
            K("O6", "Which word means “a doctor for animals”?", "vet", "welfare", "gallop", "vet."),
            K("O6", "Comparative adverbs compare …", "how things happen", "people's names", "places", "Horses run faster than camels."),
            K("O6", "Horses can run ___ than camels over short distances.", "faster", "more fast", "fastly", "fast → faster."),
            K("O6", "Camels don't run as ___ as horses.", "fast", "faster", "fastest", "not as fast as."),
            K("O6", "Camels can keep going much ___ than horses.", "longer", "more long", "longest", "long → longer."),
            K("O6", "Which is a polite way to disagree?", "I see what you mean, but …", "You're wrong.", "That's stupid.", "I see what you mean, but …")],
    "6.7": [K("O7", "In the model profile, what is Linh's sport?", "para-swimming", "athletics", "table tennis", "para-swimmers."),
            K("O7", "Which word means “the first time someone competes in public”?", "debut", "quote", "profile", "debut."),
            K("O7", "A profile usually ends with …", "a quote from the person", "a price", "a question to the reader", "a quote."),
            K("O7", "Mai, ___ was born in 2005, is a swimmer.", "who", "which", "where", "who for people."),
            K("O7", "She ___ swimming when she was eight.", "took up", "taken up", "takes up", "past simple."),
            K("O7", "He made his ___ at the Games in 2022.", "debut", "start", "quote", "debut."),
            K("O7", "Which is a quote?", "'I never give up,' she says.", "She never gives up.", "She is a swimmer.", "the person's exact words.")],
    "6.9": [K("O9", "In the opening story, why did Hoa's face fall?", "her name wasn't on the list", "she lost her paddle", "it was raining", "hers wasn't there. Her face fell."),
            K("O9", "Which word means “a regular, repeated beat”?", "rhythm", "crew", "paddle", "rhythm."),
            K("O9", "Writers show feelings through …", "expressions and actions", "page numbers", "only the title", "her face fell · she grinned"),
            K("O9", "Hoa grinned from ear to ___.", "ear", "eye", "face", "grinned from ear to ear."),
            K("O9", "The coach ___ at his phone. (looked unhappy)", "frowned", "beamed", "grinned", "frowned."),
            K("O9", "After the race, Hoa glowed with ___.", "pride", "proud", "proudly", "glowed with pride."),
            K("O9", "Which line shows Hoa is very happy?", "Hoa grinned from ear to ear.", "Her face fell.", "The coach frowned.", "grinned from ear to ear.")],
}

T41t = L("Track 41 · Sports commentaries", "Eight short sports commentaries.", "cup:ge7/track41", [{"e": "🏏", "t": "Cricket"}, {"e": "⚾", "t": "Baseball"}])
T43t = L("Track 43 · A TV sports quiz", "Contestants answer questions about a football final.", "cup:ge7/track43", [{"e": "📺", "t": "A quiz"}, {"e": "⚽", "t": "The final"}])
T44t = L("Track 44 · Talking about a match", "Two students talk about a women's football match.", "cup:ge7/track44", [{"e": "⚽", "t": "The match"}, {"e": "📋", "t": "The scoreboard"}])
T45t = L("Track 45 · Animals in sport", "A vet and an animal welfare expert discuss racing.", "cup:ge7/track45", [{"e": "🐎", "t": "Horses"}, {"e": "🐪", "t": "Camels"}])
LA1 = [MC("In commentary 3, who wins the point?", "the home team", ["the visiting team", "nobody"], reason="it's a point for the home team"),
       MC("In commentary 6, who catches the ball?", "the pitcher", ["the batter", "the referee"], reason="the pitcher's caught it in his glove"),
       MC("In commentary 7, which team scores a basket?", "the Spanish team", ["the Brazilian team", "the home team"], reason="it's another basket for the Spanish team"),
       C("Complete the summary. (2 marks)", "In commentary 4, the golfer is holding the {0} in one hand and his {1} in the other.", ["cup", "club"], "", "cup / club", sk=LI)]
LA2 = [MC("Where was the final played?", "in Istanbul", ["in Milan", "in Liverpool"], reason="at the Ataturk Stadium in Istanbul"),
       MC("Who scored two goals for AC Milan?", "Crespo", ["Maldini", "Gerrard"], reason="it was Crespo. He scored both the goals."),
       MC("When did Gerrard score?", "at the beginning of the second half", ["in the first minute", "in extra time"], reason="Gerrard scored at the beginning of the second half"),
       C("Complete the summary. (2 marks)", "Maldini scored in the first {0} of the game. After full-time, the match went into {1} time.", ["minute", "extra"], "", "minute / extra", sk=LI)]
LB1 = [MC("Who was playing in the match?", "Jamaica against Australia", ["Jamaica against Spain", "Australia against Brazil"], reason="It was Jamaica against Australia."),
       MC("Who scored twice in the first half?", "Kerr", ["Solaun", "the goalkeeper"], reason="Kerr scored for Australia in the 11th minute and the 42nd minute."),
       MC("What was the score at half-time?", "two–nil to Australia", ["one–all", "two–one to Jamaica"], reason="Australia was 2–nil up at half time."),
       C("Complete the summary. (2 marks)", "Solaun scored for {0} in the 49th minute. In the end, Australia won {1}–1.", ["Jamaica", "4|four"], "", "Jamaica / 4", sk=LI)]
LB2 = [MC("What is Lauren's job?", "she is a vet", ["she is a jockey", "she is a presenter"], reason="Lauren, who is a vet"),
       MC("What is Adel's job?", "an animal welfare specialist", ["a camel owner", "a sports reporter"], reason="Adel, who is an animal welfare specialist"),
       MC("What is a horse's average gallop speed?", "40 to 48 km/h", ["88 km/h", "65 km/h"], reason="their average gallop speed is 40 to 48 kilometres per hour"),
       C("Complete the summary. (2 marks)", "Camels have a lot more {0} than horses. Adel says the animal doesn't have a {1}.", ["stamina", "choice"], "", "stamina / choice", sk=LI)]
TXA = """Sepak Takraw: Volleyball with Your Feet
Sepak takraw is one of the most exciting sports in South-East Asia. It is played on a court like a badminton court, with a net in the middle, but players cannot use their hands.
Each team has three players. They hit a small rattan ball over the net with their feet, knees, chest and head. The most spectacular move is the 'roll spike', when a player jumps, turns over in the air and kicks the ball down over the net.
To play well, you need agility, strength and excellent coordination. 'You also need courage,' says Tien, aged 14, who plays for her school team. 'The first time I tried a roll spike, I was scared of falling. Now it's my favourite move.'
Sepak takraw is now played in many countries, and nobody who has seen a good match ever forgets it."""
TXB = """Wheelchair Tennis at Green Park Club
Every Saturday morning, the courts at Green Park Tennis Club are full of wheelchair tennis players. The club started the sessions three years ago, and now more than forty people come every week.
Wheelchair tennis has almost the same rules as tennis. The only important difference is that the ball can bounce twice before a player hits it. Players need strength in their arms, speed and great hand–eye coordination.
'When I lost the use of my legs, I thought I would never play sport again,' says Bao, aged 15. 'My coach showed me that nothing is impossible. I've won three tournaments now.'
The club hopes to send a team to the national championships next year. 'Everyone here works hard,' says the coach. 'They inspire me every week.'"""
RA = [MC("Where is sepak takraw very popular?", "in South-East Asia", ["in South America", "in northern Europe"], reason="one of the most exciting sports in South-East Asia"),
      MC("What can't players use?", "their hands", ["their feet", "their heads"], reason="players cannot use their hands"),
      F("How many players are in each team? Type a number.", "3|three", "", "Each team has three players.", sk=RD),
      MC("What is the ball made of?", "rattan", ["leather", "plastic"], reason="a small rattan ball"),
      F("What is the most spectacular move called? The 'roll ___'. Type one word.", "spike", "", "the 'roll spike'", sk=RD),
      F("In paragraph 3, 'who' refers to ___. Type the name.", "Tien", "", "Tien, aged 14, who plays for her school team", sk=RD),
      C("Evidence (2 marks): was Tien confident the first time she tried a roll spike? Type yes or no, then copy the words that show it.", EV, ["no", "/i was scared of falling/i || I was scared of falling"], "", "no – “I was scared of falling”.", sk=RD),
      C("Evidence (2 marks): does Tien like the roll spike now? Type yes or no, then copy the words that show it.", EV, ["yes", "/now it'?s my favourite move/i || Now it's my favourite move"], "", "yes – “Now it's my favourite move”.", sk=RD)]
RB = [MC("When are the wheelchair tennis sessions?", "every Saturday morning", ["every evening", "once a month"], reason="Every Saturday morning"),
      MC("When did the club start the sessions?", "three years ago", ["last year", "ten years ago"], reason="The club started the sessions three years ago"),
      F("How many people come every week? More than ___. Type a number.", "40|forty", "", "more than forty people", sk=RD),
      MC("What is the important difference in the rules?", "the ball can bounce twice", ["the court is smaller", "there is no net"], reason="the ball can bounce twice before a player hits it"),
      F("How many tournaments has Bao won? Type a number.", "3|three", "", "I've won three tournaments now.", sk=RD),
      MC("What does the club hope to do next year?", "send a team to the national championships", ["build a new court", "close the sessions"], reason="The club hopes to send a team to the national championships next year."),
      C("Evidence (2 marks): did Bao always believe he could play sport? Type yes or no, then copy the words that show it.", EV, ["no", "/i thought i would never play sport again/i || I thought I would never play sport again"], "", "no – “I thought I would never play sport again”.", sk=RD),
      C("Evidence (2 marks): is the coach proud of the players? Type yes or no, then copy the words that show it.", EV, ["yes", "/they inspire me every week/i || They inspire me every week"], "", "yes – “They inspire me every week”.", sk=RD)]
GA = [F("Use of English: My brother is the team's goal___.", "keeper", "", "goalkeeper", sk=CN), F("Use of English: There are two tennis ___ on the court. (player)", "players", "", "players", sk=CN),
      F("Use of English: Weightlifters need ___. (strong)", "strength", "", "strength", sk=AB), F("Use of English: She has great ___. (confident)", "confidence", "", "confidence", sk=AB),
      F("Use of English: ___ was amazed. (all the people)", "Everyone|Everybody", "", "Everyone", sk=PR), F("Use of English: I've never seen ___ like it.", "anything", "", "anything", sk=PR),
      F("Use of English: 3–3 is three–___.", "all", "", "three–all", sk=MA), F("Use of English: The Games took place every four ___.", "years", "", "every four years", sk=PT),
      F("Use of English: Horses run ___ than camels. (fast)", "faster", "", "faster", sk=CA),
      MC("Use of English: Choose the correct sentence.", "Nothing stops them.", ["Nothing don't stop them.", "Anything stops them."], reason="nothing is already negative")]
GB = [F("Use of English: She plays table ___ at lunchtime.", "tennis", "", "table tennis", sk=CN), F("Use of English: The ___ jump is my best event. (not low)", "high", "", "high jump", sk=CN),
      F("Use of English: Gymnasts need ___. (agile)", "agility", "", "agility", sk=AB), F("Use of English: Runners need ___. (determined)", "determination", "", "determination", sk=AB),
      F("Use of English: We all had tickets, so ___ was disappointed.", "nobody|no one", "", "nobody", sk=PR), F("Use of English: Is there ___ who didn't enjoy it?", "anyone|anybody", "", "anyone", sk=PR),
      F("Use of English: 2–0 is two–___.", "nil", "", "two–nil", sk=MA), F("Use of English: The Games began in 776 BCE, about 2,800 years ___.", "ago", "", "ago", sk=PT),
      F("Use of English: Camels don't run as ___ as horses.", "fast", "", "not as fast as", sk=CA),
      MC("Use of English: Choose the correct sentence.", "Everyone is having a great time.", ["Everyone are having a great time.", "Everyone have a great time now."], reason="Singular verb after everyone")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about the qualities you need for a sport. Use two abstract nouns.",
            [("two abstract nouns", "(\\b(strength|stamina|agility|coordination|determination|confidence|courage|enthusiasm|speed|self-discipline|concentration)\\b[\\s\\S]*){2}"), ("names a sport", "football|tennis|swimming|running|basketball|badminton|gymnastics|volleyball|sport|athletics|cycling")],
            "To be a good swimmer, you need strength and stamina.", words=6, sent=(1, 1), o="O2", hint="To be good at …, you need … and …")
    q28 = W("Q28 (2 marks). Write TWO sentences about a match you watched: one with everyone or everybody, and one with nothing or nobody.",
            [("uses everyone / everybody", "\\bevery(one|body)\\b"), ("uses nothing / nobody / no one", "\\b(nothing|nobody|no one)\\b")],
            "Everyone in the stadium was cheering. Nobody wanted the match to end.", words=10, sent=(2, 2), o="O3", hint="Everyone was … · Nobody …")
    q29 = W("Q29 (6 marks). Write a profile (80–100 words) of a sportsperson you admire (real or invented). Include their sport, debut or achievements, what inspired them and a quote.",
            [("Content: name, nationality and sport", "[A-Z][a-z]+[\\s\\S]*(player|athlete|swimmer|runner|footballer|gymnast|cyclist|tennis|football|badminton|athletics|swimming)"), ("Content: debut or achievements", "debut|won|medal|champion|record|first"),
             ("Organisation: tells what inspired them", "inspired|took up|started|fell in love|coach"), ("Organisation: ends with a quote", "['‘\"“][^'’\"”]{8,}['’\"”][\\s\\S]{0,40}$"),
             ("Language: past simple for life events", "\\b(was born|started|took up|won|made|became|joined)\\b"), ("Language: who for extra information", ",\\s*who\\b")],
            "Hoang Nam is one of the best young badminton players in Vietnam. He made his international debut in 2022 and won a bronze medal at the Asian Youth Championships.\nNam, who was born in 2007, took up badminton when he was eight. His older sister inspired him, and he fell in love with the speed of the game. He now trains for four hours every day.\n'I dedicate my time to my sport because I love it,' he says. 'Whatever happens, I always try my best.'",
            words=70, sent=(5, 12), o="O7", hint="… is one of the best … · …, who was born in …, took up … · '…,' he says.")
    return [q27, q28, q29]


TESTS = {6: (paper((T41t, LA1), (T43t, LA2), TXA, RA, GA, writing_set()), paper((T44t, LB1), (T45t, LB2), TXB, RB, GB, writing_set()))}
