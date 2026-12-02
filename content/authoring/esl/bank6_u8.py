# -*- coding: utf-8 -*-
"""Stage 6 Unit 8 (Entertainment): -ed / -ing adjectives (8.1), past simple passive (8.2), adverbs of time and frequency (8.3).
Listening: Global English 6 Tracks 57, 59 and 61 in practice, Tracks 60 and 64 in the Unit Test (licensed, cup:). Texts are Camday originals."""
from bank6 import F, C, W, paper, WR
from ekit import MC

EDING, PASS, FREQ, LIS = "-ed and -ing adjectives", "Past simple passive", "Adverbs of frequency and time", "Listening"
T57 = {"title": "Track 57 · Rory's favourite game", "set": "Auntie Rosie asks Rory about the video game he loves.", "audio": "cup:ge6/track57", "lines": [], "pics": [{"e": "🎮🤖", "t": "a video game"}, {"e": "👩🎁", "t": "Auntie Rosie"}]}
T59 = {"title": "Track 59 · How films began", "set": "A movie expert talks about the history of cinema.", "audio": "cup:ge6/track59", "lines": [], "pics": [{"e": "📽️", "t": "a projector"}, {"e": "🎹", "t": "a pianist"}, {"e": "🍿", "t": "popcorn"}]}
T61 = {"title": "Track 61 · Our screen-time schedule", "set": "A group plans how to use their screen time.", "audio": "cup:ge6/track61", "lines": [], "pics": [{"e": "📱⏱️", "t": "screen time"}, {"e": "📅", "t": "the week"}]}
T60 = {"title": "Track 60 · What is a screen-time schedule?", "set": "Mr Stern introduces the idea of a screen-time schedule.", "audio": "cup:ge6/track60", "lines": [], "pics": [{"e": "👨‍🏫", "t": "Mr Stern"}, {"e": "📱⏱️", "t": "screen time"}]}
T64 = {"title": "Track 64 · About Jurassic Park", "set": "Information about a famous film.", "audio": "cup:ge6/track64", "lines": [], "pics": [{"e": "🦖🏝️", "t": "the film's island"}, {"e": "🎬", "t": "the film"}]}

L81 = [F("Listen to Track 57. What is Rory's favourite game called? Mega Max ___.", "Zero", "the superhero's name", "Mega Max Zero", sk=LIS, listen=T57),
       MC("Listen again. What is the game about?", "a superhero who fights with robots against humans", ["a race between cars", "a football team"], skill=LIS, listen=T57, reason="a superhero … who fights with an army of robots against humans"),
       F("Listen again. Why was Rory's mum less worried? The graphics are like ___.", "cartoons|cartoon", "", "the animation and graphics are like cartoons", sk=LIS, listen=T57),
       F("Listen again. “There's no time to get ___!”", "bored", "an -ed adjective", "There's no time to get bored!", sk=LIS, listen=T57),
       F("“The film was really ___ (bore). I nearly fell asleep.”", "boring", "the thing that causes the feeling → -ing", "a boring film", (("bored", "-ed is how a person feels; the film causes it: boring."),), sk=EDING),
       F("“I was ___ (excite) about the new game.”", "excited", "how a person feels → -ed", "I was excited", (("exciting", "-ing describes the game; you feel excited."),), sk=EDING),
       F("“The ending was very ___ (surprise).”", "surprising", "the ending causes the feeling → -ing", "a surprising ending", (("surprised", "The ending causes the feeling: surprising."),), sk=EDING)]

L82 = [F("Listen to Track 59. In which year was the first film projector invented?", "1891", "", "In 1891, the first film projector was invented", sk=LIS, o="O2", listen=T59),
       F("Listen again. In silent films, the only sound came from a ___.", "pianist|piano", "", "The only sound came from a pianist", sk=LIS, o="O2", listen=T59),
       F("Listen again. Films with sound were called ___.", "talkies", "", "these films were called 'talkies'", sk=LIS, o="O2", listen=T59),
       F("Passive: “The first projector ___ (invent) by the Edison company.”", "was invented", "was / were + past participle", "was invented", (("invented", "The projector didn't invent anything: it was invented."), ("were invented", "The projector = it → was.")), sk=PASS, o="O2"),
       F("Passive: “Early films ___ (make) in black and white.”", "were made", "films → were + past participle", "were made", (("was made", "films = they → were."), ("were make", "make → made.")), sk=PASS, o="O2"),
       F("Passive: “Popcorn ___ (sell) in cinemas from 1912.”", "was sold", "was + past participle", "was sold", (("was selled", "sell → sold."),), sk=PASS, o="O2"),
       F("Passive: “The film ___ (not / show) in colour.”", "was not shown", "wasn't + past participle", "wasn't shown", (("didn't show", "Use the passive: wasn't shown."),), sk=PASS, o="O2")]
P82 = [F("“The tickets ___ (buy) online.”", "were bought", "tickets → were", "were bought", (("was bought", "tickets = they → were."),), sk=PASS, o="O2"),
       F("“The music ___ (write) by a famous composer.”", "was written", "write → wrote → written", "was written", (("was wrote", "Use the past participle: written."),), sk=PASS, o="O2"),
       F("Find the mistake. Type the whole sentence correctly: “The first cartoon was make in 1906.”", "The first cartoon was made in 1906", "was + past participle", "was made", sk=PASS, o="O2", d="H"),
       F("Rewrite in the passive: “Thousands of people watched the film.” → The film ___ by thousands of people.", "was watched", "was + past participle", "The film was watched by thousands of people.", sk=PASS, o="O2", d="H"),
       F("Make a passive question: when / the film / make?", "When was the film made", "When + was + subject + past participle", "When was the film made?", sk=PASS, o="O2", d="H"),
       C("Complete the film history.", "Sound {0} (add) to films in 1927. The first colour films {1} (show) in 1935, and many cartoons {2} (draw) by hand.", ["was added", "were shown", "were drawn"],
         "was / were + past participle", "was added / were shown / were drawn", sk=PASS, o="O2", d="VH"),
       W("Write three sentences about the history of something (a toy, a sport, a building). Use the past simple passive.",
         [("passive with was + past participle", "\\bwas\\s+\\w+(ed|en|wn|lt|ght|ne|un)\\b"), ("passive with were + past participle, or by + person", "\\bwere\\s+\\w+(ed|en|wn|lt|ght|ne|un)\\b|\\bby\\s+[A-Z]?\\w+")],
         "The first bicycles were made in the 1800s. They were called 'boneshakers'. The modern bike was designed by John Kemp Starley.", words=18, sent=(3, 4), sk=WR, o="O2", hint="was / were + past participle; by + who did it.")]

L83 = [F("Listen to Track 61. How many hours of screen time is that in total each week? Type a number.", "11|eleven", "", "that's 11 hours total", sk=LIS, o="O3", listen=T61),
       MC("Listen again. What does the girl think is better?", "more screen time at the weekend, less on school days", ["equal time every day", "no screen time at weekends"], o="O3", skill=LIS, listen=T61, reason="more screen time at the weekend and less on a school day"),
       F("Listen again. Does homework on a tablet count? Type yes or no.", "no", "", "No, that wouldn't count", sk=LIS, o="O3", listen=T61),
       F("Word order: “I ___ (always / do) my homework before dinner.”", "always do", "frequency adverb before the main verb", "I always do my homework", (("do always", "always goes before the main verb."),), sk=FREQ, o="O3"),
       F("Word order: “She is ___ late for school.” (never)", "never", "after be", "She is never late.", sk=FREQ, o="O3"),
       F("“How ___ do you play video games?” “Twice a week.”", "often", "How … ? asks about frequency", "How often …?", sk=FREQ, o="O3"),
       F("Find the mistake. Type the whole sentence correctly: “We watch usually a film on Fridays.”", "We usually watch a film on Fridays|On Fridays we usually watch a film", "frequency adverb before the main verb", "We usually watch a film on Fridays.", sk=FREQ, o="O3", d="H")]
P83 = [F("Word order: “My brother ___ (rarely / read) comics.”", "rarely reads", "adverb before the main verb; he → -s", "rarely reads", (("reads rarely", "rarely goes before the main verb."),), sk=FREQ, o="O3"),
       F("Word order: “They are ___ tired after football.” (usually)", "usually", "after be", "They are usually tired.", sk=FREQ, o="O3"),
       F("Find the mistake. Type the whole sentence correctly: “I am late never for my lessons.”", "I am never late for my lessons|I'm never late for my lessons", "After be: be + never + adjective.", "I am never late.", sk=FREQ, o="O3", d="H"),
       F("Put the time phrase at the end: “I play tennis (every Saturday).” Type the whole sentence.", "I play tennis every Saturday", "time phrases usually go at the end", "I play tennis every Saturday.", sk=FREQ, o="O3", d="H"),
       C("Complete the screen diary.", "I {0} (always) check my messages after school. I {1} (sometimes) play games, but I {2} (never) use my phone in bed.", ["always check", "sometimes play", "never use"],
         "adverb + verb", "always check / sometimes play / never use", sk=FREQ, o="O3", d="VH"),
       W("Write your own screen-time rules (3 sentences). Use always, sometimes / usually and never, plus one time phrase (every day, at weekends …).",
         [("always / usually + verb", "\\b(always|usually|often)\\s+\\w+"), ("never or rarely", "\\b(never|rarely|hardly ever)\\b"), ("a time phrase", "\\b(every|at weekends|on (mon|tues|wednes|thurs|fri|satur|sun)days?|after|before|once|twice)\\b")],
         "I always switch off my tablet at eight o'clock. I usually watch one film at weekends. I never use my phone during dinner.", words=18, sent=(3, 4), sk=WR, o="O3", hint="frequency adverb before the main verb, after be.")]

BANK = {"8.1": {"r": L81}, "8.2": {"r": L82, "p": P82}, "8.3": {"r": L83, "p": P83}}

# ------------------------------------------------------------------ Unit Test
LA1 = [F("According to experts, children shouldn't have more than one or ___ hours of screen time a day.", "two|2", "", "more than one or two hours"),
       F("A screen-time schedule is a ___ on the time you spend on devices.", "limit", "", "This is a limit on the amount of time"),
       MC("Who sets the schedule?", "parents or whoever looks after you at home", ["the teacher", "the children themselves"], reason="your parents or whoever looks after you at home"),
       C("Complete. (2 marks)", "We spend a lot longer than that, especially when we're not at {0}. The limit helps you {1} it all out.", ["school", "balance"], "", "school / balance")]
LB1 = [F("Who is the teacher? Mr ___.", "Stern", "", "Mr Stern"),
       F("The limit gives you more ___ to do other things.", "time", "", "so you can have more time to do other things"),
       MC("What does Mr Stern say about leaving devices alone?", "It can be hard to leave them alone.", ["It is very easy.", "It is not important."], reason="how hard it can be to leave our devices alone"),
       C("Complete. (2 marks)", "We have talked about what you do on your {0} and how much time you spend looking at your {1}.", ["devices", "screens"], "", "devices / screens")]
LA2 = [F("Jurassic Park is based on a ___ by Michael Crichton.", "novel|book", "", "based on a novel"),
       F("Where is the theme park? On an ___.", "island", "", "a theme park on an island"),
       MC("Why is the film famous in cinema history?", "It used clever special effects (CGI) to make life-like dinosaurs.", ["It was the first colour film.", "It was the longest film ever made."], reason="very clever special effects using Computer Generated Imagery"),
       C("Complete. (2 marks)", "The film was {0} in 1993. Someone breaks the security {1} and the dinosaurs escape.", ["made", "code"], "", "made / code")]
LB2 = [F("What kind of film is Jurassic Park? A science-___ film.", "fiction", "", "a science-fiction film"),
       F("Who visits the park? A group of ___.", "scientists", "", "a group of scientists"),
       MC("What happened after Jurassic Park?", "Many other films used the same CGI technology.", ["Cinemas closed.", "Dinosaur films were banned."], reason="many other films used the same CGI technology"),
       C("Complete. (2 marks)", "The park is inhabited by real {0}. Everyone on the island is in great {1}.", ["dinosaurs", "danger"], "", "dinosaurs / danger")]

TXA = """The Cinema in the Garage
When the Future City cinema closed for repairs, eleven-year-old Pablo decided to open his own. He cleaned out his grandfather's garage, painted the walls black and borrowed a projector from school.
The first show was a disaster. The film was shown upside down, and the popcorn was burnt. Only four people came, and two of them were his parents.
Pablo didn't give up. The next week, posters were put up in every shop on the street, and his sister sold lemonade at the door. Thirty people came, and they laughed so loudly at the comedy that the neighbours' dog started barking.
Now the garage cinema opens every Friday. 'The real cinema has bigger seats,' Pablo admits, 'but ours has better popcorn.'"""
TXB = """The Comic That Was Lost
In 1962, a twelve-year-old girl called Edith drew a comic about a flying cat. It was never published. She put it in a box under her bed and forgot about it.
Sixty years later, the box was found by her granddaughter, Zoe, while the family were moving house. Zoe usually reads comics on her tablet, but this one was different: the pages were yellow and the cat had a tiny crown.
Zoe scanned the pages and shared them online. Within a week, the comic had been read by thousands of people. A publisher called and asked if they could print it.
Edith, who is now seventy-two, was amazed. 'I always thought that cat was a bit silly,' she said."""
RA = [MC("Why did Pablo open his own cinema?", "The Future City cinema closed for repairs.", ["His school asked him to.", "He wanted to sell lemonade."], reason="When the Future City cinema closed for repairs"),
      F("Where did Pablo borrow the projector from? From ___.", "school", "", "borrowed a projector from school", sk="Reading"),
      F("What colour did he paint the walls?", "black", "", "painted the walls black", sk="Reading"),
      MC("What went wrong at the first show?", "The film was shown upside down.", ["The projector was stolen.", "It started to rain."], reason="The film was shown upside down"),
      F("How many people came to the second show? Type a number.", "30|thirty", "", "Thirty people came", sk="Reading"),
      MC("When does the garage cinema open now?", "every Friday", ["every day", "once a month"], reason="opens every Friday"),
      C("Inference with evidence (2 marks): Was the first show a success? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["no", "/(the first show was a disaster|was a disaster) || The first show was a disaster"], "", "no – “The first show was a disaster”", sk="Reading"),
      C("Inference with evidence (2 marks): Did people enjoy the comedy? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(laughed so loudly|the neighbours' dog started barking) || they laughed so loudly at the comedy"], "", "yes – they laughed so loudly", sk="Reading")]
RB = [MC("What was Edith's comic about?", "a flying cat", ["a talking dog", "a space girl"], reason="a comic about a flying cat"),
      F("In which year did Edith draw the comic?", "1962", "", "In 1962", sk="Reading"),
      F("Who found the box? Her granddaughter, ___.", "Zoe", "", "her granddaughter, Zoe", sk="Reading"),
      MC("When was the box found?", "while the family were moving house", ["on Edith's birthday", "at school"], reason="while the family were moving house"),
      F("What did the cat have? A tiny ___.", "crown", "", "the cat had a tiny crown", sk="Reading"),
      MC("Who called after the comic was shared?", "a publisher", ["a film director", "a teacher"], reason="A publisher called"),
      C("Inference with evidence (2 marks): Did Edith think the comic was important when she was young? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["no", "/(forgot about it|put it in a box under her bed) || She put it in a box under her bed and forgot about it"], "", "no – she forgot about it", sk="Reading"),
      C("Inference with evidence (2 marks): Was the comic popular online? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(read by thousands of people) || the comic had been read by thousands of people"], "", "yes – read by thousands", sk="Reading")]
GA = [F("“The show was ___ (amaze)!”", "amazing", "", "-ing for the thing", sk=EDING),
      F("“I felt ___ (tire) after the long film.”", "tired", "", "-ed for the person", sk=EDING),
      F("“The first cinema ___ (open) in 1895.” (passive: people opened it)", "was opened", "", "was + past participle", sk=PASS, o="O2"),
      F("“The cartoons ___ (draw) by hand.”", "were drawn", "", "were + past participle", sk=PASS, o="O2"),
      F("Type the whole sentence correctly: “The film was direct by a woman.”", "The film was directed by a woman", "", "was + past participle", sk=PASS, o="O2"),
      F("Word order: “I ___ (often / watch) cartoons.”", "often watch", "", "adverb + verb", sk=FREQ, o="O3"),
      F("Type the whole sentence correctly: “She plays always video games after school.”", "She always plays video games after school", "", "adverb before the main verb", sk=FREQ, o="O3"),
      F("“How ___ do you go to the cinema?”", "often", "", "How often", sk=FREQ, o="O3"),
      MC("Choose the correctly punctuated sentence.", "“Run!” shouted Leo.", ["“Run” shouted Leo!", "“Run! shouted Leo.”"], o="O4", reason="the exclamation mark inside the speech marks"),
      MC("Choose the review sentence with a recommendation.", "I would recommend it to anyone who likes adventure.", ["I recommend it to anyone who like adventure.", "I would recommending it."], o="O6", reason="I would recommend it")]
GB = [F("“The game was really ___ (excite).”", "exciting", "", "-ing", sk=EDING),
      F("“We were ___ (bore) during the long speech.”", "bored", "", "-ed", sk=EDING),
      F("“The photos ___ (take) by my brother.”", "were taken", "", "were + past participle", sk=PASS, o="O2"),
      F("“The song ___ (sing) by a famous band.”", "was sung", "", "was + past participle", sk=PASS, o="O2"),
      F("Type the whole sentence correctly: “The books was written in 1950.”", "The books were written in 1950", "", "books → were", sk=PASS, o="O2"),
      F("Word order: “He is ___ happy on Fridays.” (always)", "always", "", "after be", sk=FREQ, o="O3"),
      F("Type the whole sentence correctly: “We go sometimes to the park.”", "We sometimes go to the park|Sometimes we go to the park", "", "adverb before the main verb", sk=FREQ, o="O3"),
      F("Word order: “My dad ___ (never / watch) horror films.”", "never watches", "", "never + verb, he → -s", sk=FREQ, o="O3"),
      MC("Choose the correctly punctuated sentence.", "“Where are you?” asked Mia.", ["“Where are you” asked Mia?", "“Where are you?” Asked Mia."], o="O4", reason="question mark inside, asked in small letters"),
      MC("Choose the review sentence with a rating.", "I give it four stars out of five.", ["I give it four star out of five.", "I gave four stars it."], o="O6", reason="four stars out of five")]


def WS():
    return [W("Q27 (2 marks). Write ONE sentence about a film or game: how did it make you feel? Use an -ed or -ing adjective correctly.",
              [("an -ed adjective for a person or -ing for the thing", "\\b(i was|i felt|i'm|i am)\\s+\\w+ed\\b|\\b(was|is)\\s+(really |very |so )?\\w+ing\\b"), ("names a film or game", "\\b(film|movie|game|show|cartoon|series)\\b")],
              "The ending of the film was so surprising that I gasped.", words=6, sent=(1, 1), o="O1"),
            W("Q28 (2 marks). Write ONE sentence about the history of cinema. Use the past simple passive.",
              [("was / were + past participle", "\\b(was|were)\\s+\\w+(ed|en|wn|lt|ght|ne|un)\\b"), ("about films or cinema", "film|cinema|movie|cartoon|camera|projector|popcorn")],
              "The first talking films were made in the 1920s.", words=6, sent=(1, 1), o="O2"),
            W("Q29 (6 marks). Write a review of a film or game (70–90 words). Give it a title. Say what it is, give a short summary without the ending, what you liked and didn't like, and a recommendation.",
              [("Content: title, type and a short summary", "\\b(film|game|movie|story|about)\\b"), ("Content: likes, dislikes and a recommendation", "\\b(recommend|stars|liked|didn't like|did not like|should watch|should play)\\b"),
               ("Organisation: title and clear parts", "\\n|^\\s*[A-Z][^.!?\\n]{2,60}\\n"), ("Organisation: linking words (but, also, however, overall)", "\\b(but|also|however|overall|although)\\b"),
               ("Language: -ed / -ing adjectives", "\\b\\w+(ing|ed)\\b"), ("Language: a frequency adverb or a passive", "\\b(always|often|never|sometimes|usually|rarely)\\b|\\b(was|were)\\s+\\w+(ed|en|wn)\\b")],
              "Review: The Lost Robot\nThe Lost Robot is an animated adventure film. It tells the story of a small robot that is left behind on a planet and tries to find its way home. The animation is amazing and the music was written by a famous composer. Some parts are a bit frightening, but I was never bored. However, the middle is a little slow. Overall, I give it four stars and I would recommend it to anyone aged eight or older.",
              words=60, sent=(5, 10), o="O6")]


TESTS = {8: (paper((T60, LA1), (T64, LA2), TXA, RA, GA, WS()), paper((T60, LB1), (T64, LB2), TXB, RB, GB, WS()))}
