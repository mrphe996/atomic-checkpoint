# -*- coding: utf-8 -*-
"""Stage 6 Unit 4 (Technology): past simple review (4.2), will for predictions (4.3); advantages and disadvantages (4.1).
Listening: Global English 6 Tracks 26, 27 and 29 in practice, Tracks 30 and 31 in the Unit Test (licensed, cup:). Texts are Camday originals."""
from bank6 import F, C, W, paper, WR
from ekit import MC

PS, WILL, AD, LIS = "Past simple", "will for predictions", "Advantages and disadvantages", "Listening"
T26 = {"title": "Track 26 · What can't you live without?", "set": "Ben and Lucia talk about the thing they can't live without.", "audio": "cup:ge6/track26", "lines": [],
       "pics": [{"e": "📱", "t": "Lucia's choice"}, {"e": "🚵", "t": "Ben's choice"}]}
T27 = {"title": "Track 27 · Meet Asimo", "set": "A report about a famous robot and its history.", "audio": "cup:ge6/track27", "lines": [], "pics": [{"e": "🤖", "t": "Asimo"}]}
T29 = {"title": "Track 29 · Kim's invention", "set": "Kim presents her invention to a group of judges.", "audio": "cup:ge6/track29", "lines": [], "pics": [{"e": "👢🔥", "t": "Kim's picture of her idea"}]}
T30 = {"title": "Track 30 · The judges' questions", "set": "After Kim's presentation, the judges ask her questions.", "audio": "cup:ge6/track30", "lines": [], "pics": [{"e": "👩‍⚖️👨‍⚖️", "t": "the judges"}, {"e": "👧👢", "t": "Kim"}]}
T31 = {"title": "Track 31 · Start Small, Think Big", "set": "The start of a story about a boy called Garth and his new invention.", "audio": "cup:ge6/track31", "lines": [], "pics": [{"e": "🌧️🌬️", "t": "an October afternoon"}, {"e": "🧒☂️", "t": "Garth"}]}

L41 = [F("Listen to Track 26. What can't Lucia live without? Her ___.", "tablet", "Look at the first picture.", "It's got to be my tablet.", sk=LIS, listen=T26),
       F("Listen again. Ben's favourite thing is his mountain ___.", "bike", "Look at the second picture.", "my mountain bike", sk=LIS, listen=T26),
       MC("Listen again. Why does Ben prefer his bike?", "He likes being outside.", ["It is cheaper than a tablet.", "He can watch films on it."], skill=LIS, listen=T26, reason="If you like being outside a lot, a mountain bike is better."),
       F("Listen again. Ben's bike has got big ___, so he can race over grass.", "tyres|tires", "the round rubber parts of a wheel", "my mountain bike's got big tyres", sk=LIS, listen=T26),
       F("Complete: “One ___ of a tablet is that you can do many things with it.” (a good point)", "advantage", "the opposite of disadvantage", "One advantage is that …", sk=AD),
       F("Complete: “The ___ is that you have to stay inside.” (a bad point; one word)", "problem|disadvantage", "a word for a bad point", "The problem is that …", sk=AD),
       F("Complete: “It ___ me message my friends.” (let)", "lets", "it → -s", "It lets me + verb", (("let", "it → lets."),), sk=AD)]

L42 = [F("Listen to Track 27. Which country is Honda from?", "Japan", "the Japanese company", "Honda, the Japanese company", sk=LIS, o="O2", listen=T27),
       F("Listen again. In which year did Honda present Asimo to the world?", "2000", "a year", "presented it to the world in 2000", sk=LIS, o="O2", listen=T27),
       MC("Listen again. Who did Asimo play football with in 2014?", "Barack Obama", ["Mickey Mouse", "a TV presenter"], o="O2", skill=LIS, listen=T27, reason="it played football with the former US president, Barack Obama"),
       F("Scientists ___ (start) developing Asimo in the 1980s.", "started", "regular verb + -ed", "Scientists started …", (("start", "This is finished: past simple."), ("have started", "in the 1980s is a finished time: past simple.")), sk=PS, o="O2"),
       F("In 2005, Mickey Mouse ___ (meet) Asimo at Disneyland.", "met", "irregular: meet → ?", "Mickey Mouse met Asimo.", (("meeted", "meet is irregular: met."),), sk=PS, o="O2"),
       F("Asimo ___ (not / play) tennis on TV.", "did not play", "did not + verb", "Asimo didn't play tennis.", (("didn't played|did not played", "After didn't use the verb without -ed."), ("not played", "Use didn't + verb.")), sk=PS, o="O2"),
       F("___ Asimo dance on a quiz show? (question)", "Did", "past simple question → ?", "Did Asimo dance …?", (("Does|Do", "It happened in 2011: past simple."),), sk=PS, o="O2")]
P42 = [F("The robot ___ (pour) the presenter a drink.", "poured", "regular + -ed", "poured", sk=PS, o="O2"),
       F("The engineers ___ (build) a new battery last year.", "built", "irregular: build → ?", "built", (("builded", "build → built."),), sk=PS, o="O2"),
       F("Find the mistake. Type the whole sentence correctly: “Honda didn't stopped the project in 2010.”", "Honda didn't stop the project in 2010|Honda did not stop the project in 2010", "didn't + verb", "Honda didn't stop …", sk=PS, o="O2", d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Asimo has appeared on TV in 2011.”", "Asimo appeared on TV in 2011", "in 2011 → past simple", "Asimo appeared on TV in 2011.", sk=PS, o="O2", d="H"),
       F("Make a question: when / Honda / stop / making Asimo?", "When did Honda stop making Asimo", "When + did + Honda + verb", "When did Honda stop making Asimo?", (("When Honda stopped making Asimo", "Questions need did: When did Honda stop …?"),), sk=PS, o="O2", d="H"),
       C("Complete the robot's diary.", "Yesterday I {0} (wake) up at six. I {1} (clean) the kitchen, but I {2} (not / make) breakfast because the eggs {3} (be) gone.", ["woke", "cleaned", "did not make", "were"],
         "wake → woke; clean → cleaned; didn't + verb; the eggs → were.", "woke / cleaned / didn't make / were", sk=PS, o="O2", d="VH"),
       W("Write three sentences about a gadget's history: when it was invented and two things it did or people did with it. Use the past simple.",
         [("a sentence with a finished time (in 19.. / … years ago)", "\\b(in (1|2)\\d{3}|ago|last)\\b"), ("past simple verbs", "\\b\\w+ed\\b|\\b(was|were|made|built|sold|came|became|took|went|had)\\b")],
         "The first mobile phone call happened in 1973. The phone was very big and heavy. People called it 'the brick'.", words=18, sent=(3, 4), sk=WR, o="O2", hint="Past simple: regular -ed, irregular forms, didn't + verb.")]

L43 = [F("Listen to Track 29. What is Kim's invention called? Uber Jet ___.", "Boots", "Look at the picture.", "These are Uber Jet Boots.", sk=LIS, o="O3", listen=T29),
       F("Listen again. How do you control the jets? With ___ on the side of the boot.", "buttons", "You press them.", "You control these jets with buttons on the side of the boot.", sk=LIS, o="O3", listen=T29),
       MC("Listen again. Why will the boots solve traffic problems?", "People won't need to travel by car.", ["Cars will be faster.", "Roads will be wider."], o="O3", skill=LIS, listen=T29, reason="people won't need to travel by car anymore"),
       F("The boots ___ (change) the way people travel. (prediction)", "will change", "will + verb", "This invention will change …", (("will changes|will to change", "will + verb, no -s and no to."),), sk=WILL, o="O3"),
       F("People ___ (not / crash) into each other. (prediction)", "will not crash", "won't + verb", "People won't crash.", (("don't crash|do not crash", "This is a prediction: won't + verb."),), sk=WILL, o="O3"),
       F("___ the boots be expensive? (question)", "Will", "Will + subject + verb?", "Will the boots be expensive?", sk=WILL, o="O3"),
       F("Find the mistake. Type the whole sentence correctly: “I think this will to be an amazing invention.”", "I think this will be an amazing invention", "will + verb without to", "… will be an amazing invention.", sk=WILL, o="O3", d="H")]
P43 = [F("In 2050, people ___ (probably / live) on the Moon.", "will probably live", "will + probably + verb", "people will probably live …", (("probably will live", "probably goes after will in a positive sentence."),), sk=WILL, o="O3"),
       F("Cars ___ (definitely / not / need) drivers.", "definitely will not need|definitely won't need|will definitely not need", "In negatives, definitely goes before won't.", "Cars definitely won't need drivers.", sk=WILL, o="O3", d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Robots will cooks our dinner.”", "Robots will cook our dinner", "will + verb, no -s", "Robots will cook our dinner.", sk=WILL, o="O3", d="H"),
       F("Make a question: what / your invention / change?", "What will your invention change", "What + will + subject + verb", "What will your invention change?", sk=WILL, o="O3", d="H"),
       C("Complete the judge's notes.", "I think the boots {0} (be) popular. People {1} (not / need) petrol. But {2} (they / be) safe in the rain?", ["will be", "will not need", "will they be"], "will + verb; won't + verb; Will + subject + verb?", "will be / won't need / will they be", sk=WILL, o="O3", d="VH"),
       W("Make three predictions about schools in 2050: one with will, one with won't, one with probably or definitely.",
         [("a prediction with will + verb", "\\bwill\\s+(?!to\\b)\\w+"), ("a prediction with won't + verb", "\\b(won['’]t|will not)\\s+\\w+"), ("uses probably or definitely", "\\b(probably|definitely)\\b")],
         "In 2050, robots will help teachers. Children won't carry heavy bags. Lessons will probably happen outside more often.", words=18, sent=(3, 4), sk=WR, o="O3", hint="will / won't + verb; probably after will, before won't.")]

BANK = {"4.1": {"r": L41}, "4.2": {"r": L42, "p": P42}, "4.3": {"r": L43, "p": P43}}

# ------------------------------------------------------------------ Unit Test
LA1 = [F("What does the first judge ask about? How do you keep your ___ on the boots?", "balance", "", "how do you keep your balance"),
       MC("What is Kim's answer to the first question?", "The jet will be powerful, so you can stand up straight.", ["You hold on to a rail.", "You sit down."], reason="The jet will be so powerful that you can stand up straight."),
       F("Where does the power for the boots come from?", "electricity", "", "The power for the boots comes from electricity."),
       C("Complete. (2 marks)", "You will be able to {0} them in and charge them up at {1}.", ["plug", "home"], "", "plug / home")]
LB1 = [F("What does the second judge ask about? Where will you put the jet ___?", "fuel", "", "where will you put the jet fuel"),
       MC("Will you need to put fuel into the boots?", "No, because they run on electricity.", ["Yes, every morning.", "Yes, but only once a year."], reason="so you won't need to put fuel into them"),
       F("Who says there are lots of good ideas in the competition?", "the teacher|teacher", "", "Teacher: … there are lots of good ideas"),
       C("Complete. (2 marks)", "Which idea {0} the judges choose? We'll have to {1} and see.", ["will", "wait"], "", "will / wait")]
LA2 = [F("What is Garth's invention called?", "Bodybrella|the Bodybrella", "", "his Bodybrella"),
       F("In which month does the story happen?", "October", "", "the rainy, windy October afternoon"),
       MC("What is different about the Bodybrella?", "It covers half your body and leaves your hands free.", ["It folds into a tiny bag.", "It changes colour in the rain."], reason="covered his head and half his body … left his hands free"),
       C("Complete. (2 marks)", "Garth passed a man with an umbrella, a bag of {0} and a yapping {1}.", ["shopping", "dog"], "", "shopping / dog")]
LB2 = [F("How did Garth feel about the weather? He was ___. (one word from the story)", "thrilled|excited|happy", "", "He was thrilled at the rainy, windy October afternoon."),
       F("What kept the Bodybrella in place? A head ___.", "strap", "", "the head strap kept it in place"),
       MC("What did Garth think the man was feeling?", "admiration", ["anger", "fear"], reason="full of admiration at this amazing new device"),
       C("Complete. (2 marks)", "Ordinary umbrellas only keep the {0} dry. Garth's design was a {1} dome.", ["head", "transparent|clear"], "", "head / transparent")]

TXA = """The Robot That Learned to Wait
Last spring, the Tech Tower gave a small robot called Dot to a primary school. Dot could read stories aloud, count, and answer questions in six languages.
At first, the children loved it. But after a week, a teacher noticed a problem: Dot always answered too quickly. When a child paused to think, Dot gave the answer.
The engineers changed one line of Dot's program. Now it waited ten seconds before it said anything. 'Ten seconds is a long time in a classroom,' laughed Ms Okafor, 'but the children started to find the answers themselves.'
Next year, the Tech Tower will send twenty more robots to schools. Every one will wait."""
TXB = """The Shoes That Charge Your Phone
Two years ago, a twelve-year-old girl called Rina noticed that her phone always died on the long walk home from school.
She took apart an old radio and a pair of trainers. After three months and eleven failed tries, she made shoes with small generators in the heels. Every step made a little electricity, and a thin wire carried it to her phone.
The first pair was heavy and it squeaked. 'My brother called them the noisy ducks,' she said. But they worked: a forty-minute walk charged her phone by ten per cent.
Rina thinks that one day everybody will wear shoes like hers. 'They won't look like ducks, though,' she promises."""
RA = [MC("Who gave Dot to the school?", "the Tech Tower", ["the children", "Ms Okafor"], reason="the Tech Tower gave a small robot called Dot"),
      F("In how many languages could Dot answer questions? Type a number.", "six|6", "", "in six languages", sk="Reading"),
      F("What was Dot's problem? It always answered too ___.", "quickly", "", "Dot always answered too quickly", sk="Reading"),
      MC("What did the engineers change?", "one line of Dot's program", ["Dot's voice", "the classroom"], reason="changed one line of Dot's program"),
      F("How many seconds does Dot wait now? Type a number.", "ten|10", "", "it waited ten seconds", sk="Reading"),
      MC("What will happen next year?", "Twenty more robots will go to schools.", ["Dot will stop working.", "Dot will learn a new language."], reason="will send twenty more robots"),
      C("Inference with evidence (2 marks): Did the change help the children? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(started to find the answers themselves) || the children started to find the answers themselves"], "", "yes – “the children started to find the answers themselves”", sk="Reading"),
      C("Inference with evidence (2 marks): How did Ms Okafor feel about the change? Type one feeling, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["/^\\s*(happy|pleased|amused|glad)\\s*$/i || happy", "/(laughed ms okafor|laughed) || laughed Ms Okafor"], "", "happy – she laughed", sk="Reading")]
RB = [MC("What was Rina's problem?", "Her phone died on the walk home.", ["Her shoes were too small.", "Her radio was broken."], reason="her phone always died on the long walk home"),
      F("How old was Rina? Type a number.", "twelve|12", "", "a twelve-year-old girl", sk="Reading"),
      F("How many failed tries did she have? Type a number.", "eleven|11", "", "eleven failed tries", sk="Reading"),
      MC("Where were the generators?", "in the heels", ["in the laces", "in the phone"], reason="small generators in the heels"),
      F("What did her brother call the shoes? The noisy ___.", "ducks", "", "the noisy ducks", sk="Reading"),
      MC("How much did a forty-minute walk charge the phone?", "by ten per cent", ["completely", "by half"], reason="charged her phone by ten per cent"),
      C("Inference with evidence (2 marks): Did Rina give up easily? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["no", "/(after three months and eleven failed tries|eleven failed tries) || After three months and eleven failed tries"], "", "no – “after three months and eleven failed tries”", sk="Reading"),
      C("Inference with evidence (2 marks): Will Rina improve the design? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(they won't look like ducks|won't look like ducks) || They won't look like ducks, though"], "", "yes – “They won't look like ducks, though”", sk="Reading")]
GA = [F("Last year we ___ (visit) a robot museum.", "visited", "", "visited", sk=PS, o="O2"),
      F("The inventor ___ (think) of the idea in the bath.", "thought", "", "think → thought", sk=PS, o="O2"),
      F("The first computers ___ (not / fit) on a desk.", "did not fit", "", "didn't fit", sk=PS, o="O2"),
      F("Type the whole sentence correctly: “Did you saw the new robot?”", "Did you see the new robot", "", "Did + verb", sk=PS, o="O2"),
      F("I think phones ___ (be) smaller in the future.", "will be", "", "will + verb", sk=WILL, o="O3"),
      F("Robots ___ (not / replace) teachers.", "will not replace", "", "won't + verb", sk=WILL, o="O3"),
      F("Type the whole sentence correctly: “Cars will to fly one day.”", "Cars will fly one day", "", "will + verb", sk=WILL, o="O3"),
      MC("Choose the correct sentence.", "People will probably work from home.", ["People probably will to work from home.", "People will probably works from home."], o="O3", reason="will + probably + verb"),
      F("Complete: “One ___ of e-books is that they are light.” (a good point)", "advantage", "", "advantage", sk=AD),
      MC("Choose the multi-word verb that means 'stop trying'.", "give up", ["find out", "set up"], o="O5", reason="give up = stop trying")]
GB = [F("Yesterday the robot ___ (clean) the whole house.", "cleaned", "", "cleaned", sk=PS, o="O2"),
      F("My grandad ___ (buy) his first computer in 1995.", "bought", "", "buy → bought", sk=PS, o="O2"),
      F("We ___ (not / have) phones at school last year.", "did not have", "", "didn't have", sk=PS, o="O2"),
      F("Type the whole sentence correctly: “She didn't went to the science fair.”", "She didn't go to the science fair|She did not go to the science fair", "", "didn't + verb", sk=PS, o="O2"),
      F("In the future, people ___ (travel) by drone.", "will travel", "", "will + verb", sk=WILL, o="O3"),
      F("Books ___ (not / disappear).", "will not disappear", "", "won't + verb", sk=WILL, o="O3"),
      F("Type the whole sentence correctly: “Will robots cooks for us?”", "Will robots cook for us", "", "will + verb", sk=WILL, o="O3"),
      MC("Choose the correct sentence.", "Schools definitely won't close.", ["Schools won't definitely close.", "Schools definitely won't closing."], o="O3", reason="definitely before won't"),
      F("Complete: “One ___ of tablets is that they can hurt your eyes.” (a bad point)", "disadvantage", "", "disadvantage", sk=AD),
      MC("Choose the multi-word verb that means 'discover'.", "find out", ["give up", "put on"], o="O5", reason="find out = discover")]


def WS():
    return [W("Q27 (2 marks). Write ONE prediction about phones in the future. Use will or won't.",
              [("will / won't + verb", "\\b(will|won['’]t)\\s+(?!to\\b)\\w+"), ("about phones in the future", "phone|future|years|20\\d\\d|one day")],
              "In the future, phones will be as thin as paper.", words=6, sent=(1, 1), o="O3"),
            W("Q28 (2 marks). Write ONE sentence about something you did with a gadget last week. Use the past simple.",
              [("a past simple verb", "\\b\\w+ed\\b|\\b(was|were|made|took|went|had|saw|got|played|watched|read|wrote)\\b"), ("a finished time or a gadget", "last|yesterday|ago|phone|tablet|computer|camera|watch|console|robot")],
              "Last week I used my tablet to video-call my grandmother.", words=6, sent=(1, 1), o="O2"),
            W("Q29 (6 marks). Write a persuasive paragraph (70–90 words): which invention is the most important, and why? Give it a title. Start with your opinion, give two reasons in order, and finish with a prediction.",
              [("Content: names an invention and gives an opinion", "\\b(in my opinion|i (strongly )?(think|believe))\\b|most important"), ("Content: two clear reasons", "\\b(because|firstly|secondly|also|furthermore)\\b"),
               ("Organisation: title and a clear order", "\\n|title|^\\s*[A-Z][^.!?\\n]{2,40}\\n"), ("Organisation: sequencing words (Firstly, Secondly, Finally / To sum up)", "\\b(firstly|secondly|finally|to sum up|in conclusion)\\b"),
               ("Language: past simple about its history", "\\b\\w+ed\\b|\\b(was|were|made|came|began)\\b"), ("Language: a prediction with will / won't", "\\b(will|won['’]t)\\s+\\w+")],
              "The Wheel Changed Everything\nIn my opinion, the wheel is the most important invention. Firstly, people used wheels to move heavy things thousands of years ago, so they could build towns. Secondly, almost every machine needs wheels or something round that turns, from cars to clocks. Without them, we would walk everywhere. To sum up, the wheel changed how we live, and I think it will still be important in a thousand years.",
              words=60, sent=(5, 10), o="O4")]


TESTS = {4: (paper((T30, LA1), (T31, LA2), TXA, RA, GA, WS()), paper((T30, LB1), (T31, LB2), TXB, RB, GB, WS()))}
