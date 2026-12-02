# -*- coding: utf-8 -*-
"""Stage 6 Unit 5 (Money): comparative and superlative adverbs (5.1), quantifiers (5.2), suggestions (5.3).
Listening: Global English 6 Tracks 34 and 35 in practice, Tracks 36 and 38 in the Unit Test (licensed, cup:). Texts are Camday originals."""
from bank6 import F, C, W, paper, WR
from ekit import MC

ADVC, QU, SUG, LIS = "Comparative and superlative adverbs", "Quantifiers", "Making suggestions", "Listening"
T34 = {"title": "Track 34 · The trainers question", "set": "Three friends discuss: expensive trainers, or cheap ones and save the rest?", "audio": "cup:ge6/track34", "lines": [],
       "pics": [{"e": "👟💰💰", "t": "a: expensive trainers"}, {"e": "👟🐷", "t": "b: cheap trainers and save"}]}
T35 = {"title": "Track 35 · How should we spend it?", "set": "A teacher asks the class how to spend the money they raised.", "audio": "cup:ge6/track35", "lines": [], "pics": [{"e": "🏃‍♀️🏃💵", "t": "the class Fun Run"}]}
T36 = {"title": "Track 36 · The class discussion", "set": "The class shares ideas for spending the money.", "audio": "cup:ge6/track36", "lines": [], "pics": [{"e": "💻", "t": "laptops"}, {"e": "🏓", "t": "table tennis"}, {"e": "🎉", "t": "a celebration"}, {"e": "🚌", "t": "a school trip"}]}
T38 = {"title": "Track 38 · Billionaire Boy", "set": "Part of a story about Joe, a boy whose father is extremely rich.", "audio": "cup:ge6/track38", "lines": [], "pics": [{"e": "🏰", "t": "Joe's house"}, {"e": "👦💷", "t": "Joe"}]}

L51 = [MC("Listen to Track 34. Which trainers would the second boy buy?", "expensive ones", ["cheap ones", "no trainers at all"], skill=LIS, listen=T34, reason="I'd buy expensive ones definitely"),
       F("Listen again. The girl says expensive trainers are a ___ of money.", "waste", "a word that means 'spending badly'", "It's a waste of money", sk=LIS, listen=T34),
       F("Listen again. The second boy says expensive brands are designed better, so they last ___.", "longer", "a comparative adverb", "so they last longer", sk=LIS, listen=T34),
       F("Listen again. The first boy's brother grows out of shoes less ___ than him.", "quickly", "an adverb", "he grows out of them less quickly than me", sk=LIS, listen=T34),
       F("Comparative adverb: “Ben runs ___ (fast) than me.”", "faster", "short adverb + -er", "faster", (("more fast|more faster", "fast is short: add -er."),), sk=ADVC),
       F("Comparative adverb: “Mia saves money ___ (carefully) than her brother.”", "more carefully", "long adverb → more + adverb", "more carefully", (("carefullier|carefuller", "Long adverbs use more: more carefully."),), sk=ADVC),
       F("Superlative adverb: “Of all the shops, this one sells trainers the ___ (cheaply).”", "most cheaply", "long adverb → the most + adverb", "the most cheaply", (("cheapest", "We need an adverb (how it sells): the most cheaply."),), sk=ADVC)]
P51 = [F("“My sister works ___ (hard) than anyone in our family.”", "harder", "hard → harder", "harder", (("more hard", "hard is short: harder."),), sk=ADVC),
       F("“Of the three friends, Ali spends his money the ___ (wisely).”", "most wisely", "the most + adverb", "the most wisely", sk=ADVC),
       F("“Good trainers last ___ (long) than cheap ones.”", "longer", "long → longer", "longer", sk=ADVC),
       F("Find the mistake. Type the whole sentence correctly: “She speaks more quick than her teacher.”", "She speaks more quickly than her teacher|She speaks faster than her teacher", "We need an adverb: quickly.", "She speaks more quickly than her teacher.", sk=ADVC, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “He did the test the most good of all.”", "He did the test the best of all", "good → well → better → best", "He did the test the best of all.", sk=ADVC, d="H"),
       C("Complete the market report.", "Stall A sold its cakes {0} (fast) than stall B, but stall C sold them the {1} (fast) of all. Stall B worked the {2} (carefully).", ["faster", "fastest", "most carefully"],
         "-er / the -est for short adverbs; the most + long adverb.", "faster / fastest / most carefully", sk=ADVC, d="VH"),
       W("Compare how two people you know do something (3 sentences). Use comparative and superlative adverbs.",
         [("a comparative adverb (-er than / more … than)", "\\b\\w+er than\\b|\\bmore \\w+ly than\\b|\\bless \\w+ly than\\b"), ("a superlative adverb (the -est / the most …ly)", "\\bthe (most|least) \\w+ly\\b|\\bthe \\w+est\\b|\\bthe best\\b")],
         "My brother runs faster than me. But I swim more confidently than him. Our dad cooks the most carefully of us all.", words=16, sent=(3, 4), sk=WR, hint="short adverb + -er / the -est; long adverb: more / the most.")]

Q1 = F("Countable or not? “We didn't sell ___ brownies on Monday.” (not a lot; question/negative)", "many", "countable plural, negative → many", "many brownies", (("much", "brownies are countable: many."),), sk=QU, o="O2")
Q2 = F("“How ___ flour do we need?”", "much", "flour is uncountable", "How much flour", (("many", "flour is uncountable: much."),), sk=QU, o="O2")
Q3 = F("“We have a ___ eggs left: three or four.”", "few", "a small number of countable things", "a few eggs", (("little", "eggs are countable: a few."),), sk=QU, o="O2")
Q4 = F("“Add a ___ sugar, not too much.”", "little", "a small amount of something uncountable", "a little sugar", (("few", "sugar is uncountable: a little."),), sk=QU, o="O2")
Q5 = F("“Do we have ___ money to buy a new oven?” (as much as we need)", "enough", "as much as we need → ?", "enough money", sk=QU, o="O2")
Q6 = F("Find the mistake. Type the whole sentence correctly: “There isn't many milk in the fridge.”", "There isn't much milk in the fridge|There is not much milk in the fridge", "milk is uncountable", "There isn't much milk …", sk=QU, o="O2", d="H")
Q7 = F("Find the mistake. Type the whole sentence correctly: “We sold a little cakes today.”", "We sold a few cakes today", "cakes are countable", "We sold a few cakes today.", sk=QU, o="O2", d="H")
Q8 = F("“Are there ___ customers waiting?” (question)", "any", "questions and negatives → any", "any customers", (("some", "In questions we usually use any."),), sk=QU, o="O2")
Q9 = F("“We made ___ profit: $40!” (a large amount)", "a lot of|lots of", "a large amount → a lot of", "a lot of profit", sk=QU, o="O2")
Q10 = F("Find the mistake. Type the whole sentence correctly: “How many money did you spend?”", "How much money did you spend", "money is uncountable", "How much money …?", sk=QU, o="O2", d="H")
Q11 = C("Complete the business plan.", "We need {0} butter (250 g) and a {1} eggs. We don't have {2} chocolate, so we must buy some. There isn't {3} time: the sale is tomorrow!", ["some|a little", "few", "any", "much"],
        "uncountable / countable, and any in negatives.", "some / few / any / much", sk=QU, o="O2", d="VH")
Q12 = F("Re-check: “There are too ___ people in the queue. We need more helpers!”", "many", "countable → many", "too many people", sk=QU, o="O2")
Q13 = W("Write a shopping list note for a cake sale (3 sentences). Use much, many, a few, a little or enough.",
        [("a quantifier with a countable noun (many / a few)", "\\b(many|a few|few)\\s+\\w+s\\b"), ("a quantifier with an uncountable noun (much / a little)", "\\b(much|a little|little)\\s+(sugar|flour|milk|butter|money|time|chocolate|water|salt|oil|juice)\\b"), ("uses enough or any", "\\b(enough|any)\\b")],
        "We need a few eggs and a little sugar. There isn't much flour left. Have we got enough paper cups?", words=16, sent=(3, 4), sk=WR, o="O2", hint="many / a few + countable; much / a little + uncountable.")

L53 = [F("Listen to Track 35. How much money did the class raise? $___", "825|eight hundred and twenty-five", "Listen for the number at the start.", "an amazing $825", sk=LIS, o="O3", listen=T35),
       F("Listen again. How did they raise the money? Through a Fun ___.", "Run", "an event where you run", "through our Fun Run last month", sk=LIS, o="O3", listen=T35),
       MC("Listen again. What does Nacho want to buy?", "new laptops", ["sports equipment", "books"], o="O3", skill=LIS, listen=T35, reason="new laptops for the computer room"),
       F("Listen again. How long do the groups have to talk? ___ minutes.", "five|5", "a number", "you have five minutes", sk=LIS, o="O3", listen=T35),
       F("Suggestion: “Why ___ we buy a new table tennis table?”", "don't", "Why don't we + verb?", "Why don't we buy …?", sk=SUG, o="O3"),
       F("Suggestion: “How about ___ (go) on a school trip?”", "going", "How about + -ing", "How about going …?", (("go|to go", "After How about use -ing."),), sk=SUG, o="O3"),
       F("Disagree politely: “That's a good idea, ___ I think we should help everyone.”", "but", "a word that shows contrast", "That's a good idea, but …", sk=SUG, o="O3")]

BANK = {"5.1": {"r": L51, "p": P51}, "5.2": {"r": [Q1, Q2, Q3, Q4, Q5, Q6, Q7], "p": [Q8, Q9, Q10, Q11, Q12, Q13]}, "5.3": {"r": L53}}

# ------------------------------------------------------------------ Unit Test
LA1 = [F("What does Marina want to buy? Equipment for the table ___ club.", "tennis", "", "equipment for the after-school table tennis club"),
       F("What happened last week? One of the tables ___.", "broke", "", "Last week one of the tables broke."),
       MC("Why doesn't Pablo agree with Marina?", "Only five of the class are in the club.", ["Table tennis is too dangerous.", "The club already has new tables."], reason="Only five of the class are members"),
       C("Complete. (2 marks)", "Daniel suggests spending the money on the end-of-{0} celebration. Luisa suggests a school {1}.", ["term", "trip"], "", "term / trip")]
LB1 = [F("How many laptops would $825 buy? About ___.", "three|3", "", "about three new laptops"),
       F("Who suggests the end-of-term celebration?", "Daniel", "", "Daniel: How about spending it on our end-of-term celebration?"),
       MC("What does the teacher think of Daniel's idea?", "It is too much money for a celebration.", ["It is the best idea.", "It is too expensive for a trip."], reason="I think it is too much money to spend on our end-of-term celebration"),
       C("Complete. (2 marks)", "Pablo says they should spend the money on something {0} likes doing. Luisa says a trip could help with next term's {1}.", ["everyone|everybody", "projects|project"], "", "everyone / projects")]
LA2 = [F("How many bedrooms did the house have? Type a number.", "47|forty-seven|forty seven", "", "forty-seven bedrooms"),
       F("What were the taps and door handles made of? Solid ___.", "gold", "", "solid gold"),
       MC("What does Joe want?", "to go to a normal school and make a friend", ["a speedboat", "solid gold sunglasses"], reason="I want to go to a normal school … I want to make a friend"),
       C("Complete. (2 marks)", "Joe doesn't have a single {0} at St Cuthbert's. He won't tell anyone who he {1}.", ["friend", "is"], "", "friend / is")]
LB2 = [F("How many kitchens did the house have? Type a number.", "seven|7", "", "seven kitchens"),
       F("What kind of animal was the butler Otis? An ___.", "orang-utan|orangutan|orang utan", "", "a butler called Otis who was also an orang-utan"),
       MC("Where does Mr Spud first want to send Joe?", "a school in Switzerland", ["the local comp", "a school in the back garden"], reason="this place in Switzerland. You ski in the morning"),
       C("Complete. (2 marks)", "Mr Spud thinks the kids will {0} Joe or want to be friends because he is {1}.", ["bully", "rich"], "", "bully / rich")]

TXA = """The Lemonade Lesson
Last summer, Sami and his cousin Eva set up a lemonade stall outside the Market Square library. They spent $12 on lemons, sugar and cups, and sold each glass for $1.
On the first morning they sold only a few glasses. 'Nobody can see us,' Eva said. So they moved the table into the shade by the bus stop, where many tired people waited.
By lunchtime they had sold forty glasses. But Sami noticed a problem: they had too much sugar and not enough cups. Eva ran to the shop while Sami kept smiling at the queue.
At the end of the week, they counted their money twice. They gave half of the profit to the animal shelter and spent the rest on a new football."""
TXB = """The Book Swap
Every month, the children in Class 6 bring books they have finished and swap them for books they haven't read. Nobody pays any money.
The idea came from Hana, who couldn't afford many new books. 'We have a lot of stories at home,' she told her teacher, 'but they are all read.'
At the first swap there were only a few books, and some were for very young children. Now there are more than two hundred, so the class uses three tables.
Last month, a boy who never read in class took home a book about pirates. The next day he brought it back and asked, quietly, if there was a second part."""
RA = [MC("Where did Sami and Eva set up their stall?", "outside the Market Square library", ["in the school playground", "inside a shop"], reason="outside the Market Square library"),
      F("How much did they spend on lemons, sugar and cups? $___", "12|twelve", "", "They spent $12", sk="Reading"),
      F("How much was one glass? $___", "1|one", "", "sold each glass for $1", sk="Reading"),
      MC("Why did they move the table?", "Nobody could see them.", ["It started to rain.", "The library was closing."], reason="'Nobody can see us,' Eva said."),
      F("How many glasses had they sold by lunchtime? Type a number.", "40|forty", "", "forty glasses", sk="Reading"),
      MC("What did they not have enough of?", "cups", ["sugar", "lemons"], reason="too much sugar and not enough cups"),
      C("Inference with evidence (2 marks): Were Sami and Eva careful with their money? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(counted their money twice) || they counted their money twice"], "", "yes – “they counted their money twice”", sk="Reading"),
      C("Inference with evidence (2 marks): Were they generous? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(gave half of the profit to the animal shelter|half of the profit) || They gave half of the profit to the animal shelter"], "", "yes – they gave half to the animal shelter", sk="Reading")]
RB = [MC("How often is the book swap?", "every month", ["every week", "once a year"], reason="Every month"),
      F("Who had the idea? Type the name.", "Hana", "", "The idea came from Hana", sk="Reading"),
      F("How much do the children pay? Type one word.", "nothing|no money", "", "Nobody pays any money.", sk="Reading"),
      MC("What was the problem at the first swap?", "There were only a few books.", ["There were too many books.", "Nobody came."], reason="there were only a few books"),
      F("How many tables does the class use now? Type a number.", "three|3", "", "the class uses three tables", sk="Reading"),
      MC("What was the boy's book about?", "pirates", ["football", "space"], reason="a book about pirates"),
      C("Inference with evidence (2 marks): Why did Hana start the swap? Type one word, then copy the words that show it.", "She couldn't afford {0} books. The words that show it: “{1}”",
        ["new", "/(couldn't afford many new books|could not afford many new books) || who couldn't afford many new books"], "", "new – “couldn't afford many new books”", sk="Reading"),
      C("Inference with evidence (2 marks): Did the boy enjoy the book? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(asked, quietly, if there was a second part|if there was a second part) || asked, quietly, if there was a second part"], "", "yes – he asked for a second part", sk="Reading")]
GA = [F("“She saves money ___ (carefully) than her brother.”", "more carefully", "", "more carefully", sk=ADVC),
      F("“Of all the runners, Leo ran the ___ (fast).”", "fastest", "", "the fastest", sk=ADVC),
      F("Type the whole sentence correctly: “He works more hard than me.”", "He works harder than me", "", "harder", sk=ADVC),
      F("“How ___ cakes did you sell?”", "many", "", "countable → many", sk=QU, o="O2"),
      F("“There isn't ___ juice left.”", "much", "", "uncountable → much", sk=QU, o="O2"),
      F("“Can I have a ___ milk in my tea?”", "little", "", "a little + uncountable", sk=QU, o="O2"),
      F("Type the whole sentence correctly: “We have a little apples.”", "We have a few apples", "", "a few + countable", sk=QU, o="O2"),
      F("Suggestion: “How about ___ (sell) cookies?”", "selling", "", "How about + -ing", sk=SUG, o="O3"),
      MC("Choose the reflexive pronoun: “She made the dress ___.”", "herself", ["himself", "itself"], o="O4", reason="she → herself"),
      MC("Choose the correct sentence.", "Do we have enough chairs?", ["Do we have chairs enough?", "Do we have enough of chairs?"], o="O2", reason="enough + noun")]
GB = [F("“Tom spends his money ___ (quickly) than his sister.”", "more quickly", "", "more quickly", sk=ADVC),
      F("“Of the three of us, Anna sang the ___ (loud).”", "loudest", "", "the loudest", sk=ADVC),
      F("Type the whole sentence correctly: “She plays more good than me.”", "She plays better than me", "", "well → better", sk=ADVC),
      F("“How ___ sugar do we need?”", "much", "", "uncountable → much", sk=QU, o="O2"),
      F("“There aren't ___ chairs for everyone.”", "enough", "", "enough + noun", sk=QU, o="O2"),
      F("“We have a ___ coins: three or four.”", "few", "", "a few + countable", sk=QU, o="O2"),
      F("Type the whole sentence correctly: “How many money have you got?”", "How much money have you got", "", "money is uncountable", sk=QU, o="O2"),
      F("Suggestion: “Why ___ we have a bake sale?”", "don't", "", "Why don't we + verb", sk=SUG, o="O3"),
      MC("Choose the reflexive pronoun: “They painted the room ___.”", "themselves", ["ourselves", "himself"], o="O4", reason="they → themselves"),
      MC("Choose the correct sentence.", "Are there any tickets left?", ["Are there much tickets left?", "Is there any tickets left?"], o="O2", reason="any + plural in questions")]


def WS():
    return [W("Q27 (2 marks). Write ONE suggestion for how your class could spend $100. Use Why don't we … ? or How about … -ing?",
              [("a suggestion form", "\\bwhy don['’]t we\\b|\\bhow about\\s+\\w+ing\\b|\\bwhat about\\s+\\w+ing\\b|\\blet['’]s\\b"), ("says what to spend it on", "buy|spend|go|trip|book|ball|plant|party|give|charity|club")],
              "Why don't we buy new books for the class library?", words=5, sent=(1, 1), o="O3"),
            W("Q28 (2 marks). Write ONE sentence comparing how two people spend money. Use a comparative adverb.",
              [("a comparative adverb", "\\b\\w+er than\\b|\\bmore \\w+ly than\\b|\\bless \\w+ly than\\b"), ("compares two people", "\\bthan\\b")],
              "My sister spends money more carefully than my brother.", words=6, sent=(1, 1), o="O1"),
            W("Q29 (6 marks). Should children get pocket money? Write a discussion paragraph (70–90 words). Give it a title. Give one point for, one point against, and your own opinion.",
              [("Content: a point for", "\\b(for|advantage|good|help|learn|save)\\b"), ("Content: a point against and an opinion", "\\b(against|however|but|disadvantage)\\b"),
               ("Organisation: title and a clear order", "\\n|title|^\\s*[A-Z][^.!?\\n]{2,40}\\n"), ("Organisation: linking words (On the one hand, On the other hand, In my opinion)", "\\b(on the one hand|on the other hand|in my opinion|to sum up|however|firstly)\\b"),
               ("Language: quantifiers (much / many / a few / a little / enough)", "\\b(much|many|a few|a little|enough|a lot of)\\b"), ("Language: a reflexive pronoun or a comparative", "\\b(myself|yourself|himself|herself|ourselves|themselves)\\b|\\b\\w+er than\\b|\\bmore \\w+ than\\b")],
              "Pocket Money: Yes or No?\nOn the one hand, pocket money helps children learn how to save. If you get a little money every week, you can plan how to spend it yourself. On the other hand, some families do not have enough money to give children much. Also, some children may spend it all on sweets. In my opinion, a small amount of pocket money is a good idea, because children learn to make choices themselves.",
              words=60, sent=(5, 10), o="O4")]


TESTS = {5: (paper((T36, LA1), (T38, LA2), TXA, RA, GA, WS()), paper((T36, LB1), (T38, LB2), TXB, RB, GB, WS()))}
