# -*- coding: utf-8 -*-
"""Stage 6 Unit 2 (Sport): first conditional with if / unless (2.2), need / should / mustn't for advice (2.3).
Listening: Global English 6 Tracks 11 and 13 in practice, Tracks 12 and 15 in the Unit Test (licensed, cup:). Texts are Camday originals."""
from bank6 import F, C, W, paper, WR
from ekit import MC, PIC

IF, ADV, BIO, LIS = "First conditional (if / unless)", "Advice: need / should / mustn't", "Past simple or present perfect", "Listening"
T11 = {"title": "Track 11 · Why I love my sport", "set": "Four young people talk about a sport they love.", "audio": "cup:ge6/track11", "lines": [],
       "pics": [{"e": "⚽", "t": "football"}, {"e": "🏑", "t": "hockey"}, {"e": "🏊", "t": "swimming"}, {"e": "🏸", "t": "badminton"}]}
T12 = {"title": "Track 12 · Tips for health and energy", "set": "A talk about what to eat and drink when you do sport.", "audio": "cup:ge6/track12", "lines": []}
T13 = {"title": "Track 13 · Warm-up", "set": "A coach leads a warm-up in three parts.", "audio": "cup:ge6/track13", "lines": [],
       "pics": [{"e": "🤸", "t": "Part 1"}, {"e": "🏃", "t": "Part 2"}, {"e": "🙆", "t": "Part 3"}]}
T15 = {"title": "Track 15 · The second half", "set": "Danny tells his dad, who cannot see, what is happening in a football match.", "audio": "cup:ge6/track15", "lines": [],
       "pics": [{"e": "🏟️", "t": "City v United"}, {"e": "👦🎧👨", "t": "Danny and his dad"}]}
SP = {"football": "⚽", "hockey": "🏑", "swimming": "🏊", "badminton": "🏸"}

L21 = [PIC("Listen to Track 11. Which sport does speaker 1 talk about?", "football", [("hockey", "Speaker 1 uses jackets as goalposts and only needs a ball."), ("badminton", "Speaker 1 only needs a ball.")], pics=SP, o="O1", skill=LIS, listen=T11, reason="You just need a ball, and jackets make the goalposts."),
       PIC("Listen again. Which sport does speaker 2 talk about?", "hockey", [("football", "Listen for the stick and the shin pads."), ("swimming", "Listen for the stick and the shin pads.")], pics=SP, o="O1", skill=LIS, listen=T11, reason="Someone hit me with their stick; old shin pads."),
       F("Listen again. Speaker 3 wears goggles to protect her eyes from the ___.", "chlorine", "It is in the water of a swimming pool.", "goggles to protect your eyes from the chlorine", sk=LIS, listen=T11),
       F("Listen again. Where can speaker 4 borrow the shuttlecocks? From the sports ___.", "centre|center", "Where is the court?", "we can borrow the shuttlecocks from the sports centre", sk=LIS, listen=T11),
       F("Giving reasons: “I love football ___ you can play it anywhere.” (one word)", "because|as", "Which word gives a reason?", "because / as + reason.", sk="Giving reasons"),
       F("Giving reasons: “You can play anywhere, ___ long as there is enough space.”", "as", "as … as", "as long as = only if.", sk="Giving reasons"),
       F("Giving reasons: “Swimming exercises all your body, ___ you feel energetic afterwards.” (a result)", "so", "Which word introduces a result?", "so + result.", (("because", "because gives a reason; here we need the result."),), sk="Giving reasons")]

I1 = C("Example: If you train, you'll win. Now you:", "If you {0} (eat) well, you {1} (have) more energy.", ["eat", "will have"],
       "if + present simple, then will + verb.", "If you eat well, you will (you'll) have more energy.", (("will eat", "After if we use the present simple, not will."), ("have", "The result needs will: you will have.")), sk=IF, o="O2")
I2 = F("If it ___ (rain), the match will stop.", "rains", "it → present simple with -s.", "If it rains, … : if + present simple.", (("will rain", "After if we use the present simple, not will."), ("rain", "it rains: he/she/it + s.")), sk=IF, o="O2")
I3 = F("You ___ (not / win) unless you practise.", "will not win", "The result is negative: will not / won't + verb.", "You won't win unless you practise.", (("do not win|don't win", "This is the result in the future: won't + verb."),), sk=IF, o="O2")
I4 = F("___ you drink water, you'll get tired. (= if you don't)", "unless", "Which word means 'if … not'?", "Unless you drink water, you'll get tired.", (("if", "With if the sentence says water makes you tired! Which word means if not?"),), sk=IF, o="O2")
I5 = C("Complete.", "If Leo {0} (miss) the bus, he {1} (be) late for the race.", ["misses", "will be"], "if + present simple (he → -es); result: will + verb.", "If Leo misses the bus, he will be late.", (("will miss", "After if use the present simple."),), sk=IF, o="O2")
I6 = F("Find the mistake. Type the whole sentence correctly: “If she will train hard, she will win.”", "If she trains hard, she will win|If she trains hard she will win", "Look at the verb after if.", "If she trains hard, she will win.", sk=IF, o="O2", d="H")
I7 = F("Join the sentences with unless: “You won't get stronger. You don't eat protein.”", "You won't get stronger unless you eat protein|Unless you eat protein, you won't get stronger|Unless you eat protein you won't get stronger",
       "unless = if not, so drop don't.", "You won't get stronger unless you eat protein.", (("You won't get stronger unless you don't eat protein", "unless already means if not: drop don't."),), sk=IF, o="O2", d="H")
I8 = F("Unless you ___ (warm up), you will hurt your muscles.", "warm up", "unless + present simple, no not.", "Unless you warm up, …", (("don't warm up|do not warm up", "unless already means if not."), ("will warm up", "After unless use the present simple.")), sk=IF, o="O2")
I9 = F("Find the mistake. Type the whole sentence correctly: “Unless you don't eat breakfast, you'll feel hungry.”", "Unless you eat breakfast, you'll feel hungry|If you don't eat breakfast, you'll feel hungry|Unless you eat breakfast you'll feel hungry",
       "unless = if not: two 'not's make it wrong.", "Unless you eat breakfast, you'll feel hungry.", sk=IF, o="O2", d="H")
I10 = F("Find the mistake. Type the whole sentence correctly: “You will feel good if you will exercise.”", "You will feel good if you exercise|You'll feel good if you exercise", "Which clause has if?", "… if you exercise.", sk=IF, o="O2", d="H")
I11 = F("Rewrite with if … not: “Unless we hurry, we'll miss the start.”", "If we don't hurry, we'll miss the start|If we do not hurry, we will miss the start|If we don't hurry we'll miss the start", "unless → if + don't.", "If we don't hurry, we'll miss the start.", sk=IF, o="O2", d="H")
I12 = C("Complete the dialogue.", "Noor: What {0} you do if it {1} on sports day?\nLeo: If it rains, we {2} play in the hall.\nNoor: And if the hall {3} (be) busy?", ["will", "rains", "will", "is"],
        "Questions about the result: What will you do …? After if: present simple.", "What will you do if it rains? / we will play / if the hall is busy", sk=IF, o="O2", d="H")
I13 = F("Re-check: If you ___ (have) a big meal before exercise, you'll get a stomach-ache.", "have", "if + present simple.", "If you have a big meal, …", (("will have", "After if use the present simple."),), sk=IF, o="O2")
I14 = W("Write two tips for a friend before a race: one with if and one with unless.",
        [("a tip with if + present simple and will / won't", "\\bif\\b[^.]*\\b(will|won['’]t|'ll)\\b|\\b(will|won['’]t|'ll)\\b[^.]*\\bif\\b"), ("a tip with unless", "\\bunless\\b")],
        "If you sleep well tonight, you'll run faster. Unless you drink some water, you'll feel tired.", words=14, sent=(2, 3), sk=WR, o="O2", hint="if + present simple, result with will; unless = if not.")

T13Q = [F("Listen to Track 13. How many jumping jacks do you do without stopping?", "20|twenty", "Listen to the end of part 1.", "Do 20 without stopping.", sk=LIS, listen=T13, o="O3"),
        F("Listen again. “You mustn't start running without warming up your leg ___.”", "muscles", "Part 2 begins with this rule.", "warming up your leg muscles", sk=LIS, listen=T13, o="O3"),
        MC("Listen again. Why mustn't you rotate your shoulders too fast?", "You'll hurt your muscles.", ["You'll get dizzy.", "You'll fall over."], o="O3", skill=LIS, listen=T13, reason="You mustn't rotate them too fast or you'll hurt your muscles.")]
A1 = F("Complete with need, should or mustn't: “You ___ to train hard to win the race.”", "need", "Look at the word after the gap: to. Which one takes to?", "need + to + verb: something necessary.",
       (("should", "should is followed by a verb without to."), ("mustn't|must not", "mustn't is followed by a verb without to.")), sk=ADV, o="O3")
A2 = F("“You ___ stretch your muscles after exercise.” (it's a good idea)", "should", "good idea → ?", "should + verb = advice.", (("need", "need needs to: need to stretch. Which word gives advice with no to?"),), sk=ADV, o="O3")
A3 = F("“You ___ eat just before you swim.” (strong advice: don't do it!)", "mustn't|must not", "strong advice against something → ?", "mustn't + verb = don't do it.", (("shouldn't|should not", "That is possible, but the task asks for strong advice against it."),), sk=ADV, o="O3")
A4 = F("Find the mistake. Type the whole sentence correctly: “You need wear good trainers.”", "You need to wear good trainers", "need + ? + verb", "You need to wear good trainers.", sk=ADV, o="O3", d="H")
A5 = F("You should ___ (drink) water before you run.", "drink", "should + verb without to.", "You should drink water.", (("to drink", "should is followed by the verb without to."),), sk=ADV, o="O3")
A6 = F("Find the mistake. Type the whole sentence correctly: “You mustn't to run without warming up.”", "You mustn't run without warming up|You must not run without warming up", "mustn't + verb without to.", "You mustn't run without warming up.", sk=ADV, o="O3", d="H")
A7 = F("Find the mistake. Type the whole sentence correctly: “You should to rest after a match.”", "You should rest after a match", "should + verb without to.", "You should rest after a match.", sk=ADV, o="O3", d="H")
A8 = F("Give Leo advice with should. He always forgets his water bottle. Write one sentence.", "/\\b(you|he|leo)\\s+should\\s+(take|bring|remember|pack|put|carry|check)\\b/i || You should pack your water bottle the night before",
       "You should + verb …", "You should pack your water bottle the night before.", sk=ADV, o="O3", d="H")
A9 = C("Complete the dialogue with need, should or mustn't.", "Coach: You {0} to warm up first.\nLeo: {1} I stretch too?\nCoach: Yes, but you {2} force your muscles or you'll hurt yourself.", ["need", "should", "mustn't|must not"],
       "need + to; a question asking for advice; strong advice against something.", "need to / Should I … ? / mustn't force", sk=ADV, o="O3", d="H")
A10 = W("Write three rules for the Sports Dome track: one with need to, one with should and one with mustn't.",
        [("a rule with need to + verb", "\\bneed(s)?\\s+to\\s+\\w+"), ("advice with should + verb", "\\bshould\\s+(?!to\\b)\\w+"), ("a rule with mustn't + verb", "\\b(mustn['’]t|must not)\\s+(?!to\\b)\\w+")],
        "You need to wear running shoes on the track. You should drink water before your race. You mustn't push other runners.", words=18, sent=(3, 4), sk=WR, o="O3", hint="need TO + verb; should and mustn't + verb with no to.")

BANK = {"2.1": {"r": L21},
        "2.2": {"r": [I1, I2, I3, I4, I5, I6, I7], "p": [I8, I9, I10, I11, I12, I13, I14]},
        "2.3": {"r": T13Q + [A1, A2, A3, A4], "p": [A5, A6, A7, A8, A9, A10]}}

# ------------------------------------------------------------------ Unit Test
LA1 = [F("If you eat healthy carbohydrates, you will feel ___ for longer.", "fuller|full", "", "you will feel fuller for longer"),
       MC("What happens if you eat a lot of sugary food?", "You get quick energy, but later you feel tired.", ["You get strong bones.", "You stay cool and hydrated."], reason="a quick energy lift, but later you'll feel tired more quickly"),
       F("Which fruit does the speaker suggest before sport? Type one.", "banana|a banana|bananas", "", "Have a banana or some fruit."),
       C("Complete. (2 marks)", "Protein {0} your muscles after exercise. Milk and yoghurt contain {1} for strong bones.", ["repairs|helps", "calcium"], "", "repairs / calcium")]
LB1 = [F("If you have a lot of food before exercise, you'll probably get a ___.", "stomach-ache|stomach ache|stomachache", "", "you'll probably get a stomach-ache"),
       MC("Why should you drink lots of water?", "to stay cool and hydrated", ["to get calcium", "to repair your muscles"], reason="you'll stay cool and hydrated"),
       F("Type one protein food from the talk.", "chicken|beef|fish|eggs|egg|milk|lentils|green vegetables", "", "chicken, beef, fish, eggs, milk, green vegetables, lentils"),
       C("Complete. (2 marks)", "White bread gives you a {0} energy lift, but later you'll feel {1} more quickly.", ["quick", "tired"], "", "quick / tired")]
LA2 = [F("Who scored the goal? Type his surname.", "Owusu", "", "Owusu"),
       F("Owusu controlled the ball on his ___.", "knee", "", "controlled it on his knee"),
       MC("What was the score after the goal?", "one-nil", ["two-nil", "one-one"], reason="One-nil. An awesome strike."),
       C("Complete. (2 marks)", "Danny and his dad {0} into each other's arms as the crowd {1}.", ["leapt|leaped|jumped", "exploded|cheered"], "", "leapt / exploded")]
LB2 = [F("Which country does Owusu play for? Type the country.", "Ghana", "", "Ghanaian international Anthony Owusu"),
       F("Who is England's leading scorer? Type his name.", "Sam Roberts|Roberts", "", "Sam Roberts, England's leading scorer"),
       MC("How did the defenders do against City's strikers?", "They struggled to keep up.", ["They stopped every attack.", "They scored a goal."], reason="the United defenders struggled to keep up with City's strikers"),
       C("Complete. (2 marks)", "Dad asked, '{0} happened?' Danny said Owusu just {1} it in.", ["what", "blasted"], "", "What / blasted")]

TXA = """First Race at the Sports Dome
Mia has run for her school team since September, but on Saturday she ran her first race at the Sports Dome. Her coach, Mr Diaz, had given the team three rules: arrive early, warm up properly and never look behind you.
Mia arrived early, but when she saw the other runners she felt her legs go weak. 'If you think about them, you'll run their race, not yours,' Mr Diaz said. So she closed her eyes and did her stretches slowly.
The race started badly. Mia was last after the first bend. Then she remembered her plan: steady for two laps, fast for the last one. With 200 metres to go, she passed four runners. She finished third.
Afterwards she found her medal in her bag three times, just to check it was still there."""
TXB = """The Early Swimmers
Every Tuesday at six in the morning, Omar and his sister Lina go to the pool before school. Omar has swum there for two years; Lina joined the club last month.
On her first morning, Lina stood at the edge for ages. 'You mustn't jump in until the coach blows the whistle,' Omar told her, 'and you should put your goggles on first.' The water looked dark and very deep.
When the whistle blew, Lina slid in slowly and held the side. Then she saw a small boy swim past her, laughing. She let go. By the end of the hour she had swum four lengths without stopping.
On the way home she asked Omar to wake her up early next Tuesday too, 'in case the alarm forgets'."""
RA = [MC("How long has Mia run for her school team?", "since September", ["for two years", "since Saturday"], reason="since September"),
      F("Where did Mia run her first race? At the Sports ___.", "Dome", "", "at the Sports Dome", sk="Reading"),
      F("How many rules did Mr Diaz give? Type a number.", "three|3", "", "three rules", sk="Reading"),
      MC("What was Mia's plan?", "steady for two laps, fast for the last one", ["fast at the start, then slow", "stay behind the leader"], reason="steady for two laps, fast for the last one"),
      F("In which position did Mia finish? Type one word.", "third|3rd", "", "She finished third.", sk="Reading"),
      MC("What did Mr Diaz mean?", "Think about your own race, not the other runners.", ["Run behind the others.", "Close your eyes when you run."], reason="If you think about them, you'll run their race, not yours."),
      C("Inference with evidence (2 marks): How did Mia feel before the race? Type one feeling, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["/^\\s*(nervous|scared|worried|afraid|frightened)\\s*$/i || nervous", "/(felt her legs go weak|her legs go weak) || she felt her legs go weak"], "", "nervous – “she felt her legs go weak”", sk="Reading"),
      C("Inference with evidence (2 marks): How did Mia feel about her medal? Type one feeling, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["/^\\s*(proud|happy|pleased|delighted|excited)\\s*$/i || proud", "/(found her medal in her bag three times|just to check it was still there) || she found her medal in her bag three times"], "", "proud – she checked her medal three times", sk="Reading")]
RB = [MC("When do Omar and Lina go swimming?", "on Tuesdays at six in the morning", ["every day after school", "on Saturdays at noon"], reason="Every Tuesday at six in the morning"),
      F("How long has Omar swum at the pool? For two ___.", "years", "", "for two years", sk="Reading"),
      F("When did Lina join the club? Type two words.", "last month", "", "Lina joined the club last month.", sk="Reading"),
      MC("When can swimmers jump in?", "when the coach blows the whistle", ["when the water is warm", "when Omar says so"], reason="until the coach blows the whistle"),
      F("How many lengths did Lina swim without stopping? Type a number.", "four|4", "", "four lengths", sk="Reading"),
      MC("Why did Lina let go of the side?", "She saw a small boy swimming happily.", ["The coach told her to.", "Omar pulled her."], reason="she saw a small boy swim past her, laughing. She let go."),
      C("Inference with evidence (2 marks): How did Lina feel at the edge of the pool? Type one feeling, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["/^\\s*(nervous|scared|afraid|worried|frightened)\\s*$/i || nervous", "/(stood at the edge for ages|looked dark and very deep) || Lina stood at the edge for ages"], "", "nervous – “stood at the edge for ages”", sk="Reading"),
      C("Inference with evidence (2 marks): How does Lina feel about the club at the end? Type one feeling, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["/^\\s*(excited|happy|keen|enthusiastic|confident)\\s*$/i || excited", "/(wake her up early next tuesday|in case the alarm forgets) || asked Omar to wake her up early next Tuesday"], "", "excited – she wants to go again next Tuesday", sk="Reading")]
GA = [F("If you ___ (train) every day, you'll get faster.", "train", "", "if + present simple", sk=IF, o="O2"),
      F("Unless she ___ (eat) breakfast, she'll feel weak.", "eats", "", "unless + present simple", sk=IF, o="O2"),
      F("If it snows, the race ___ (not / start) on time.", "will not start", "", "won't start", sk=IF, o="O2"),
      F("Type the whole sentence correctly: “If you will practise, you will win.”", "If you practise, you will win|If you practise you will win|If you practise, you'll win", "", "If you practise, you will win.", sk=IF, o="O2"),
      F("You ___ to wear a helmet on your bike. (it is necessary)", "need", "", "need to", sk=ADV, o="O3"),
      F("You ___ eat a big meal before you swim. (strong advice: don't!)", "mustn't|must not", "", "mustn't", sk=ADV, o="O3"),
      F("Type the whole sentence correctly: “You should to drink water.”", "You should drink water", "", "should + verb", sk=ADV, o="O3"),
      C("Biography: complete.", "She {0} (win) her first race in 2019. Since then she {1} (win) ten more.", ["won", "has won"], "", "won (2019) / has won (since then)", sk=BIO, o="O4"),
      MC("Choose the correct sentence.", "He has played for City since 2020.", ["He played for City since 2020.", "He has played for City in 2020."], o="O4", reason="since + present perfect"),
      MC("Choose the correct sentence.", "Unless you hurry, you'll miss the bus.", ["Unless you don't hurry, you'll miss the bus.", "Unless you will hurry, you miss the bus."], o="O2", reason="unless = if not")]
GB = [F("If you ___ (stretch) after exercise, your muscles won't hurt.", "stretch", "", "if + present simple", sk=IF, o="O2"),
      F("Unless he ___ (practise), he won't get into the team.", "practises|practices", "", "unless + present simple, he + -s", sk=IF, o="O2"),
      F("If we win today, we ___ (play) in the final.", "will play", "", "will + verb", sk=IF, o="O2"),
      F("Type the whole sentence correctly: “You won't win unless you don't train.”", "You won't win unless you train|You will not win unless you train", "", "unless = if not", sk=IF, o="O2"),
      F("You ___ bring a water bottle. (it's a good idea)", "should", "", "should", sk=ADV, o="O3"),
      F("You ___ to arrive by nine. (it is necessary)", "need", "", "need to", sk=ADV, o="O3"),
      F("Type the whole sentence correctly: “You mustn't to swim alone.”", "You mustn't swim alone|You must not swim alone", "", "mustn't + verb", sk=ADV, o="O3"),
      C("Biography: complete.", "He {0} (start) skating when he was six. He {1} (be) the champion for three years now.", ["started", "has been"], "", "started (finished time) / has been (still true)", sk=BIO, o="O4"),
      MC("Choose the correct sentence.", "She won a gold medal last year.", ["She has won a gold medal last year.", "She has win a gold medal last year."], o="O4", reason="last year → past simple"),
      MC("Choose the correct sentence.", "If it rains, we'll play inside.", ["If it will rain, we'll play inside.", "If it rains, we play inside tomorrow."], o="O2", reason="if + present simple, will in the result")]


def WS():
    return [W("Q27 (2 marks). Give a friend advice before a big match: write ONE sentence with should or need to.",
              [("advice with should + verb or need to + verb", "\\bshould\\s+(?!to\\b)\\w+|\\bneed(s)?\\s+to\\s+\\w+"), ("the advice makes sense for a match", "sleep|eat|drink|warm|stretch|train|practise|practice|rest|water|early|kit|boots|shoes|ball")],
              "You should go to bed early the night before the match.", words=5, sent=(1, 1), o="O3"),
            W("Q28 (2 marks). Write ONE sentence about training with unless.",
              [("uses unless + present simple", "\\bunless\\s+\\w+\\s+(?!will\\b)\\w+"), ("the result uses will / won't", "\\b(will|won['’]t|'ll)\\b")],
              "Unless you train every week, you won't get faster.", words=6, sent=(1, 1), o="O2"),
            W("Q29 (6 marks). Write a short report about a sports event you watched or took part in (70–90 words). Give it a title. Say what, where and when, describe the events in order, and end with the result and how people felt.",
              [("Content: says what, where and when", "\\b(on|in|at|last|yesterday)\\b"), ("Content: gives the result and how people felt", "won|lost|draw|result|score|felt|happy|proud|disappointed|excited"),
               ("Organisation: title and a clear beginning, middle and end", "\\n|title|^\\s*[A-Z][^.!?\\n]{2,40}\\n"), ("Organisation: events in order (first, then, after that, finally)", "\\b(first|then|after that|next|finally|in the end|later)\\b"),
               ("Language: past simple for the events", "\\b(was|were|went|won|lost|scored|ran|played|started|finished|got)\\b"), ("Language: one conditional or advice sentence (if / unless / should)", "\\b(if|unless|should|need to)\\b")],
              "Sports Day at Green Park School\nLast Friday our school held its sports day on the field. First, the younger children ran the egg-and-spoon race. Then my class did the relay. I ran the last lap and we were in second place, but I passed a runner just before the line! In the end, the Blue team won the cup. Everybody was tired but happy. If we train together again, we'll win next year too.",
              words=60, sent=(5, 10), o="O4")]


TESTS = {2: (paper((T12, LA1), (T15, LA2), TXA, RA, GA, WS()), paper((T12, LB1), (T15, LB2), TXB, RB, GB, WS()))}
