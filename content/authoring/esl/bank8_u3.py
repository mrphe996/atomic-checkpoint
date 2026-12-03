# -*- coding: utf-8 -*-
"""Camday ESL Stage 8 · Unit 3 Living together: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE8 recordings (Tracks 19–25); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

PE, PPP, SW, IG, FF, PCP = "Prepositions at the end of a clause", "Describing changes: the present perfect passive", "Second conditional with unless; I wish and If only", "-ing after verbs, adjectives and prepositions", "Facts and figures", "Present continuous passive"
FL, RS = "Writing a formal letter", "Repetition and the senses in poetry"

# ================================================================== 3.1 prepositions at the end (Track 20 + repeat parts)
T20 = L("Track 20 · Where we live", "Timor and Shasha describe the places where they live.", "cup:ge8/track20",
        [{"e": "🏙️", "t": "Timor's city"}, {"e": "🌳", "t": "Shasha's park"}, {"e": "🏢", "t": "Apartments"}])
L31 = lis([MC("Listen to Track 20. Where does Timor live?", "quite close to the city centre", ["in a village", "by the sea"], o="O1", skill=LI, reason="I live quite close to the city centre."),
           MC("Listen again. Why was it good for Timor to grow up there?", "there was always someone to play with", ["the school was very good", "it was very quiet"], o="O1", skill=PE, reason="there was always someone I could play with"),
           MC("Listen again. What do people complain about where Timor lives?", "pollution, traffic and not enough parks", ["the food and the shops", "the weather"], o="O1", skill=LI, reason="pollution, traffic congestion and not having enough parks"),
           MC("Listen again. What is special about the park near Shasha?", "it has a cloud forest and raised walkways", ["it has a beach", "it has a zoo"], o="O1", skill=LI, reason="raised walkways through the trees … a cloud forest"),
           MC("Listen again. What are the plans for Shasha's street?", "to make it car-free", ["to build a mall", "to make it wider"], o="O1", skill=LI, reason="There are plans to make my street car-free")], T20)
LR31 = REP("Track 20 again: listen to each part, say it the same way (record yourself and compare), then answer.",
           [seg("cup:ge8/track20-1", "It was good growing up here because there was always someone I could play with.", "Type the preposition at the end: someone I could play ___.", "with", "w…", "play with", ("🧒", "Playing")),
            seg("cup:ge8/track20-2", "There are restaurants with a wide range of food to choose from and with tables outside.", "Type the preposition: food to choose ___.", "from", "f…", "choose from", ("🍜", "Restaurants")),
            seg("cup:ge8/track20-3", "It's free to go in and there are benches you can sit on.", "Type the preposition: benches you can sit ___.", "on", "o…", "sit on", ("🪑", "Benches")),
            seg("cup:ge8/track20-4", "There's always someone she can talk to there.", "Type the preposition: someone she can talk ___.", "to", "t…", "talk to", ("👵", "Gran")),
            seg("cup:ge8/track20-5", "There are plans to make my street car-free, which would be great if it happened.", "What would be great? Her street would be car-___. Type one word.", "free", "f…", "car-free", ("🚫", "No cars"))], o="O1")
P31 = [F("Example: There are benches you can sit on.\nNow you: There was always someone I could play ___.", "with", "", "play with", sk=PE),
       F("There are lots of restaurants to choose ___.", "from", "", "choose from", sk=PE), F("It's the city I grew up ___.", "in", "", "grow up in", sk=PE),
       F("She needs someone to talk ___.", "to", "", "talk to", sk=PE), F("There aren't enough places to relax ___.", "in", "", "relax in", sk=PE),
       F("That's the bus I was waiting ___.", "for", "", "wait for", sk=PE),
       F("Type the word: full of traffic.", "congested", "c…", "congested", sk="Vocabulary"),
       # Practice
       F("It's a topic people complain ___ a lot.", "about", "", "complain about", sk=PE), F("This is the friend I told you ___.", "about", "", "tell about", sk=PE),
       F("Is this the book you were looking ___?", "for", "", "look for", sk=PE),
       F("Find the mistake. Type the whole sentence correctly: “There are benches you can sit.”", "There are benches you can sit on", "", "sit on", sk=PE, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She is someone I can talk.”", "She is someone I can talk to", "", "talk to", sk=PE, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “It's the town I live.”", "It's the town I live in|It is the town I live in", "", "live in", sk=PE, d="H"),
       F("Type the word: the area where you live.", "neighbourhood|neighborhood", "n…", "neighbourhood", sk="Vocabulary"),
       F("Type the word: full of energy and activity.", "lively", "l…", "lively", sk="Vocabulary"),
       C("Complete the description.", "Our neighbourhood has a small park with benches to sit {0}. There are lots of cafés to choose {1}, and there's always someone to talk {2}. It's the place I grew up {3}.",
         ["on", "from", "to", "in"], "prepositions at the end", "on / from / to / in", sk=PE, d="H"),
       F("Practice: There's nothing to be afraid ___.", "of", "", "afraid of", sk=PE),
       # Advanced
       F("Write one sentence about your neighbourhood with a preposition at the end.", "/\\b(on|in|to|with|from|for|about|at|of)\\.?\\s*$/i", "There are … to … on.", "There are lots of trees to sit under in our park.", sk=PE, d="H",
         ans="There are lots of trees to sit under in our park."),
       F("Write one sentence about a person you can talk to.", "/\\b(talk|chat|speak) to\\.?\\s*$/i", "My … is someone I can talk to.", "My older cousin is someone I can always talk to.", sk=PE, d="H",
         ans="My older cousin is someone I can always talk to."),
       W("Describe your neighbourhood in 3–4 sentences: what is good and what people complain about. Use at least two prepositions at the end of a clause.",
         [("uses a preposition at the end", "\\b(sit on|play with|talk to|choose from|relax in|live in|grew up in|complain about|look at|play in|walk to)\\b"),
          ("uses two", "(\\b(sit on|play with|talk to|choose from|relax in|live in|grew up in|complain about|look at|play in|walk to)\\b[\\s\\S]*){2}")],
         "I live in a busy street in Da Nang. There are lots of street-food stalls to choose from and a small park to play in. However, people often complain about the noise from the traffic.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: There aren't many places to play ___.", "in", "", "play in", sk=PE),
       MC("Review: which sentence is correct in everyday English?", "There are benches you can sit on.", ["There are benches on you can sit.", "There are benches you can sit."], o="O1", skill=PE, reason="preposition at the end."),
       ]
BANK_31 = {"r": L31[:2] + P31[0:5], "p": L31[2:] + [LR31] + P31[5:15], "a": P31[15:18], "m": P31[18:]}

# ================================================================== 3.2 present perfect passive (light, reading)
P32 = [F("More than 100 houses ___ been painted.", "have", "", "have been", sk=PPP), F("The village ___ been transformed.", "has", "", "has been", sk=PPP),
       F("A new car park has been ___. (build)", "built", "", "built", sk=PPP), F("Type the word: a large picture painted on a wall.", "mural|a mural", "m…", "mural", sk="Vocabulary"),
       MC("Which sentence describes a change with the present perfect passive?", "The walls have been painted.", ["The walls painted.", "The walls are painting."], o="O2", skill=PPP, reason="have been + past participle."),
       MC("Why have tourists started visiting the village?", "the houses have been painted with murals", ["a new airport has been built", "the beach has been cleaned"], o="O2", skill=RD, reason="murals on more than 100 houses"),
       F("Find the mistake. Type the whole sentence correctly: “Many photos has been taken.”", "Many photos have been taken", "", "photos → have", sk=PPP, d="H"),
       F("Write one sentence about a change in your town with the present perfect passive.", "/\\b(has|have) been \\w+(ed|en|t|n)\\b/i", "A new … has been built.", "A new library has been opened near my school.", sk=PPP, d="H",
         ans="A new library has been opened near my school.")]
BANK_32 = {"r": P32[:7], "p": P32[7:]}

# ================================================================== 3.3 second conditional with unless; I wish / If only
P33 = [F("Example: I wouldn't live there unless there was a bus.\nNow you: I wouldn't stay here ___ there was Wi-Fi. (if not)", "unless", "", "unless", sk=SW),
       F("If I had the choice, I ___ live by the sea.", "would|'d", "", "would", sk=SW), F("I wish I ___ nearer to school. (live)", "lived", "", "wish + past", sk=SW),
       F("If only there ___ more buses! (be)", "were|was", "", "if only + were", sk=SW), F("I wish I ___ a bike. (have)", "had", "", "had", sk=SW),
       F("I wish it ___ so noisy here. (not be)", "weren't|wasn't", "", "wish + weren't", sk=SW),
       F("Type the word: quiet and calm.", "peaceful", "p…", "peaceful", sk="Vocabulary"),
       # Practice
       F("If only I ___ get up so early! (not have to)", "didn't have to", "", "if only + past", sk=SW),
       F("I wouldn't go to the party ___ my friends were there. (if not)", "unless", "", "unless", sk=SW),
       F("I wish my school ___ a swimming pool. (have)", "had", "", "wish + had", sk=SW),
       F("Find the mistake. Type the whole sentence correctly: “I wish I live in the city.”", "I wish I lived in the city", "", "wish + past", sk=SW, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I wouldn't move unless my friends don't come.”", "I wouldn't move unless my friends came|I wouldn't move if my friends didn't come", "", "unless = if not", sk=SW, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “If only there are more parks!”", "If only there were more parks!|If only there were more parks|If only there was more parks", "", "if only + past", sk=SW, d="H"),
       F("Type the word: far from other people and places.", "isolated", "i…", "isolated", sk="Vocabulary"),
       F("Type the word: easy and useful for you.", "convenient", "c…", "convenient", sk="Vocabulary"),
       C("Complete the wishes.", "I live in a small village. I wish there {0} (be) a cinema. If only the bus {1} (come) more often! I {2} (not move) to the city unless I {3} (have) to.",
         ["were|was", "came", "wouldn't move|would not move", "had"], "wishes / unless", "were / came / wouldn't move / had", sk=SW, d="H"),
       F("Practice: If I ___ in the countryside, I'd have a dog. (live)", "lived", "", "lived", sk=SW),
       F("Practice: I wish I ___ speak Japanese. (can)", "could", "", "could", sk=SW),
       # Advanced
       F("Write one wish about where you live. Start: I wish …", "/^i wish (i|my|our|there|it|we|the)\\b[\\s\\S]*\\b(were|was|had|lived|could|\\w+ed|didn't|weren't|wasn't)\\b/i", "I wish there were …", "I wish there were more trees in my street.", sk=SW, d="H",
         ans="I wish there were more trees in my street."),
       F("Finish the sentence: I wouldn't live in the countryside unless …", "/^i wouldn'?t live in the countryside unless\\s+\\w+/i", "… unless I had …", "I wouldn't live in the countryside unless I had fast internet.", sk=SW, d="H",
         ans="I wouldn't live in the countryside unless I had fast internet."),
       W("Would you prefer to live in a town or in the country? Write 3–4 sentences. Use the second conditional, unless and I wish or If only.",
         [("uses if + past + would", "\\bif\\b[^.]*\\b(had|were|was|lived|\\w+ed)\\b[^.]*\\b(would|'d)\\b|\\b(would|'d)\\b[^.]*\\bif\\b"), ("uses unless", "\\bunless\\b"), ("uses I wish or If only", "\\b(i wish|if only)\\b")],
         "I live in the city, but I wish I lived near the sea. If I had the choice, I'd live in a small town by the beach. I wouldn't move to the countryside unless there was a good school.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I wish I ___ taller. (be)", "were|was", "", "were", sk=SW),
       F("Review: I wouldn't go ___ you came too. (if not)", "unless", "", "unless", sk=SW),
       MC("Review: which sentence is correct?", "I wish I had more free time.", ["I wish I have more free time.", "I wish I would have more free time."], o="O3", skill=SW, reason="wish + past simple."),
       ]
P33 += [F("Practice: If only it ___ so hot today! (not be)", "weren't|wasn't", "", "weren't", sk=SW), F("Practice: I'd go cycling every day if there ___ a park nearby. (be)", "were|was", "", "were", sk=SW)]
BANK_33 = {"r": P33[0:7], "p": P33[7:18] + P33[24:], "a": P33[18:21], "m": P33[21:24]}

# ================================================================== 3.4 -ing after verbs, adjectives, prepositions (Track 21)
T21 = L("Track 21 · Making a difference", "A group of students talk about ways to help their community.", "cup:ge8/track21",
        [{"e": "📚", "t": "Book sale"}, {"e": "🗑️", "t": "Litter"}, {"e": "🥬", "t": "Growing food"}])
L34 = lis([MC("Listen to Track 21. What did the teacher suggest?", "having a book sale", ["having a sports day", "cleaning the beach"], o="O4", skill=IG, reason="Our teacher suggested having a book sale to raise money."),
           MC("Listen again. What would Brandon like to do?", "walk to school instead of coming by car", ["buy a new bike", "take the bus"], o="O4", skill=IG, reason="I'd like to walk to school instead of coming to school by car"),
           MC("Listen again. Why did Sonia make a poster?", "she's fed up with seeing litter and plastic", ["for an art competition", "to sell her books"], o="O4", skill=IG, reason="I'm fed up with seeing so much litter"),
           MC("Listen again. What did George see a video about?", "growing your own food", ["making posters", "saving water"], o="O4", skill=LI, reason="I saw a video about growing your own food."),
           MC("Listen again. What are Sonia's group thinking of asking for?", "some space for a garden", ["a new library", "more computers"], o="O4", skill=IG, reason="We're thinking of asking the headteacher to let us have some space for a garden.")], T21)
P34 = [F("Example: Have you considered volunteering?\nNow you: Our teacher suggested ___ a book sale. (have)", "having", "", "suggest + -ing", sk=IG),
       F("I'm fed up with ___ litter everywhere. (see)", "seeing", "", "preposition + -ing", sk=IG),
       F("She's good at ___ people to help. (get)", "getting", "", "good at + -ing", sk=IG),
       F("Walk to school instead of ___ by car. (go)", "going", "", "instead of + -ing", sk=IG),
       F("You can save money by ___ your own vegetables. (grow)", "growing", "", "by + -ing", sk=IG),
       F("I've just finished ___ a poster. (make)", "making", "", "finish + -ing", sk=IG),
       F("Type the words: collect money for a good cause. (two words)", "raise money", "r… m…", "raise money", sk="Vocabulary"),
       # Practice
       F("Are you interested in ___ the elderly? (help)", "helping", "", "interested in + -ing", sk=IG),
       F("Have you considered ___ a club? (join)", "joining", "", "consider + -ing", sk=IG),
       F("Don't leave without ___ goodbye. (say)", "saying", "", "without + -ing", sk=IG),
       F("Find the mistake. Type the whole sentence correctly: “I'm good at organise events.”", "I'm good at organising events|I am good at organising events|I'm good at organizing events", "", "good at + -ing", sk=IG, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She suggested to have a cake sale.”", "She suggested having a cake sale", "", "suggest + -ing", sk=IG, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Instead of drive, we walked.”", "Instead of driving, we walked", "", "instead of + -ing", sk=IG, d="H"),
       F("Type the word: rubbish left in public places.", "litter", "l…", "litter", sk="Vocabulary"),
       F("Type the word: an organisation that helps people in need.", "charity|a charity", "c…", "charity", sk="Vocabulary"),
       C("Complete the leaflet.", "Are you interested in {0} (help) others? We're thinking of {1} (start) a homework club. If you're good at {2} (explain) things, why not join us instead of {3} (play) games after school?",
         ["helping", "starting", "explaining", "playing"], "-ing forms", "helping / starting / explaining / playing", sk=IG, d="H"),
       F("Practice: I'm tired of ___ for the bus. (wait)", "waiting", "", "tired of + -ing", sk=IG),
       # Advanced
       F("Write one sentence about something you are good at. Use good at + -ing.", "/\\bgood at \\w+ing\\b/i", "I'm good at …ing …", "I'm good at drawing posters.", sk=IG, d="H", ans="I'm good at drawing posters."),
       F("Write one sentence with 'instead of' + -ing about helping the environment.", "/\\binstead of \\w+ing\\b/i", "… instead of …ing …", "We can use cloth bags instead of buying plastic ones.", sk=IG, d="H",
         ans="We can use cloth bags instead of buying plastic ones."),
       W("Write a short leaflet (3–4 sentences) inviting students to help your community. Use -ing after a verb, after an adjective + preposition, and after a preposition.",
         [("-ing after a verb", "\\b(consider|considered|suggest|suggested|enjoy|finish|finished|avoid|start|keep|stop|like|love)\\s+\\w+ing\\b"), ("-ing after an adjective + preposition", "\\b(good at|interested in|fed up with|tired of|keen on|bad at|excited about)\\s+\\w+ing\\b"),
          ("-ing after a preposition", "\\b(by|instead of|without|before|after|for)\\s+\\w+ing\\b")],
         "Are you interested in making a difference? Join our litter-picking club on Saturdays! Have you considered helping at the library? You can also help by walking to school instead of going by car.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: Have you considered ___? (volunteer)", "volunteering", "", "volunteering", sk=IG),
       F("Review: I'm fed up with ___ in traffic. (sit)", "sitting", "", "sitting", sk=IG),
       MC("Review: which sentence is correct?", "We raised money by selling cakes.", ["We raised money by sell cakes.", "We raised money by to sell cakes."], o="O4", skill=IG, reason="by + -ing."),
       ]
BANK_34 = {"r": L34[:2] + P34[0:5], "p": L34[2:] + P34[5:16], "a": P34[16:19], "m": P34[19:]}

# ================================================================== 3.5 the happiest country (light, reading)
P35 = [F("Finland has ___ 5.6 million people. (not exact)", "about|around", "", "about", sk=FF), F("5,600,000 = 5.6 ___", "million", "", "million (no s)", sk=FF),
       F("Finland has been at the ___ of the list for several years.", "top", "", "at the top", sk=FF), F("Type the word: being healthy and happy.", "well-being|wellbeing", "w…", "well-being", sk="Vocabulary"),
       MC("According to experts, why are Finns happy?", "they trust each other and there is equality", ["they are very rich", "it is always sunny"], o="O5", skill=RD, reason="People trust each other … there is a lot of equality"),
       MC("Which sentence gives a number that is not exact?", "There are around 188,000 lakes.", ["There are exactly 188,000 lakes.", "There are 188,000 lakes only."], o="O5", skill=FF, reason="around = not exact"),
       F("Find the mistake. Type the whole phrase correctly: “five millions people”", "five million people", "", "million (no s)", sk=FF, d="H"),
       F("Write one sentence about what makes a country a good place to live.", "/\\b(because|safe|free|trust|nature|people|education|health|friendly|clean)\\b/i", "A good country is one where …", "A good country is one where people feel safe and education is free.", sk=FF, d="H",
         ans="A good country is one where people feel safe and education is free.")]
BANK_35 = {"r": P35[:7], "p": P35[7:]}

# ================================================================== 3.6 present continuous passive (Track 22)
T22 = L("Track 22 · New activities", "Students talk about the new after-school activities at their school.", "cup:ge8/track22",
        [{"e": "⚽", "t": "Football"}, {"e": "🥋", "t": "Self-defence"}, {"e": "🎸", "t": "Guitar"}])
L36 = lis([MC("Listen to Track 22. How many activities can each student choose?", "three", ["two", "five"], o="O6", skill=LI, reason="They can each choose three activities"),
           MC("Listen again. What is Aran learning?", "Spanish", ["French", "Chinese"], o="O6", skill=LI, reason="I'm learning Spanish"),
           MC("Listen again. What new course is being introduced this term?", "self-defence", ["cooking", "dance"], o="O6", skill=PCP, reason="A new course is being introduced this term. It's a course in self-defence"),
           MC("Listen again. Why is David doing a handwriting course?", "his handwriting is not very good", ["he wants to be an artist", "it's compulsory"], o="O6", skill=LI, reason="my handwriting, as my teachers tell me, is not very good"),
           MC("Listen again. What does Prija wish?", "that they could do more than three activities", ["that the day was shorter", "that there were exams"], o="O6", skill=LI, reason="I just wish we could do more than three activities!")], T22)
P36 = [F("Example: A new course is being introduced.\nNow you: Happiness lessons ___ being added to the timetable.", "are", "", "plural: are being", sk=PCP),
       F("A new course is being ___ next term. (introduce)", "introduced", "", "past participle", sk=PCP),
       F("A new science block ___ being built.", "is", "", "is being", sk=PCP),
       F("___ the school day being made longer?", "Is", "", "Is … being …?", sk=PCP),
       F("This term, cooking courses are being ___. (offer)", "offered", "", "offered", sk=PCP),
       F("We ___ being encouraged to play an instrument.", "are", "", "are being", sk=PCP),
       F("Type the words: paying calm attention to the present moment. (one word)", "mindfulness", "m…", "mindfulness", sk="Vocabulary"),
       # Practice
       F("The hall ___ being used for exams this year. (not)", "isn't|is not", "", "isn't being", sk=PCP),
       F("Students are ___ given more choice. (be)", "being", "", "are being given", sk=PCP),
       F("The music room is being ___. (extend)", "extended", "", "extended", sk=PCP),
       F("Find the mistake. Type the whole sentence correctly: “A new club is be started.”", "A new club is being started", "", "is being + past participle", sk=PCP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The courses is being offered next term.”", "The courses are being offered next term", "", "courses → are", sk=PCP, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “The garden is being plant this week.”", "The garden is being planted this week", "", "past participle", sk=PCP, d="H"),
       F("Type the word: a list of lessons and times.", "timetable|a timetable", "t…", "timetable", sk="Vocabulary"),
       F("Type the word: the art of folding paper.", "origami", "o…", "origami", sk="Vocabulary"),
       C("Complete the school news.", "Big changes {0} (make) at our school this year. A new library {1} (build), and more trees {2} (plant) in the playground. Students {3} (ask) for their ideas too!",
         ["are being made", "is being built", "are being planted", "are being asked"], "present continuous passive", "are being made / is being built / are being planted / are being asked", sk=PCP, d="H"),
       F("Practice: Is a new teacher ___ hired? (be)", "being", "", "being", sk=PCP),
       # Advanced
       F("Write one sentence about a change that is happening at your school now. Use the present continuous passive.", "/\\b(is|are) being \\w+(ed|en|t|n)\\b/i", "A new … is being …", "A new computer room is being built at my school.", sk=PCP, d="H",
         ans="A new computer room is being built at my school."),
       F("Write one question with 'Is … being …?' about your school.", "/^is [a-z ]+ being \\w+(ed|en|t|n)\\b[^?]*\\?$/i", "Is the … being …?", "Is the school canteen being repainted?", sk=PCP, d="H", ans="Is the school canteen being repainted?"),
       W("Write a short school news report (3–4 sentences) about changes that are happening now or soon. Use the present continuous passive at least twice.",
         [("uses the present continuous passive", "\\b(is|are) being \\w+(ed|en|t|n)\\b"), ("uses it twice", "(\\b(is|are) being \\w+(ed|en|t|n)\\b[\\s\\S]*){2}")],
         "This term, lots of changes are being made at our school. A new science lab is being built, and a reading club is being started on Fridays. Students are also being asked to plant trees in the playground.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: A new course ___ being introduced.", "is", "", "is", sk=PCP),
       F("Review: The classrooms are being ___. (paint)", "painted", "", "painted", sk=PCP),
       MC("Review: which sentence is correct?", "New lessons are being added to the timetable.", ["New lessons are being add to the timetable.", "New lessons is being added to the timetable."], o="O6", skill=PCP, reason="are being + past participle."),
       ]
BANK_36 = {"r": L36[:2] + P36[0:5], "p": L36[2:] + P36[5:16], "a": P36[16:19], "m": P36[19:]}

# ================================================================== 3.7 formal letter (light)
P37 = [F("___ Sir or Madam,", "Dear", "", "Dear", sk=FL), F("I am writing ___ request a new crossing.", "to", "", "writing to", sk=FL),
       F("I would be grateful if you ___ consider our ideas.", "could|would", "", "grateful if you could", sk=FL), F("Type the word: the people who make decisions for a town.", "council|the council", "c…", "council", sk="Vocabulary"),
       MC("How should you end a letter that starts 'Dear Sir or Madam'?", "Yours faithfully,", ["Best wishes,", "See you soon,"], o="O7", skill=FL, reason="Yours faithfully"),
       MC("Which sentence is best for a formal letter?", "I am writing to request a new crossing.", ["Hi! We want a crossing, OK?", "I'm writing cos we need a crossing."], o="O7", skill=FL, reason="formal and polite"),
       F("Find the mistake. Type the whole sentence correctly: “I look forward to hear from you.”", "I look forward to hearing from you", "", "to + -ing", sk=FL, d="H"),
       F("Write one polite request to the council. Start: I would be grateful if …", "/^i would be grateful if you could \\w+/i", "I would be grateful if you could …", "I would be grateful if you could put more bins in the park.", sk=FL, d="H",
         ans="I would be grateful if you could put more bins in the park.")]
BANK_37 = {"r": P37[:7], "p": P37[7:]}

# ================================================================== 3.9 poetry (Track 23, light)
T23 = L("Track 23 · A poem about memories", "You will hear a poem written by a student about the city she had to leave.", "cup:ge8/track23",
        [{"e": "🕊️", "t": "Doves"}, {"e": "🍇", "t": "Grapes"}, {"e": "🍂", "t": "Autumn"}])
L39 = lis([MC("Listen to Track 23. What is the poem about?", "memories of a city the poet left", ["a holiday by the sea", "a new school"], o="O9", skill=LI, reason="I lost my country and everything I had before"),
           MC("Listen again. Which smell does the poet think she remembers?", "jasmine", ["coffee", "rain"], o="O9", skill=RS, reason="the smell of jasmine as I walked down the street"),
           MC("Listen again. What grew in her grandmother's roof garden?", "vines with sweet red grapes, and mint", ["roses", "rice"], o="O9", skill=LI, reason="its vines, its sweet red grapes, the mint she grew in crates for tea")], T23)
P39 = [F("Poets ___ words to show what is important.", "repeat", "", "repeat", sk=RS), F("'I remember the ___ of jasmine' uses the sense of smell.", "smell|scent", "", "smell", sk=RS),
       F("'I remember the ___ of the bell' uses hearing.", "sound", "", "sound", sk=RS), F("Type the word: the time when you are a child.", "childhood", "c…", "childhood", sk="Vocabulary"),
       W("Write a short poem (5–8 lines) about a childhood memory. Start at least three lines with 'I remember' and use at least two senses.",
         [("repeats 'I remember'", "(i remember[\\s\\S]*){3}"), ("uses the senses", "smell|sound|taste|touch|see|saw|hear|heard|warm|cold|sweet|soft|loud|bright")],
         "I remember the sound of the school bell,\nI remember the smell of my mother's soup,\nI remember the warm sand under my feet,\nand my brother laughing in the waves.\nSome memories never fade.",
         words=25, sent=(1, 8), sk="Writing", d="VH")]
BANK_39 = {"r": L39 + P39[:4], "p": P39[4:]}

BANK = {"3.1": BANK_31, "3.2": BANK_32, "3.3": BANK_33, "3.4": BANK_34, "3.5": BANK_35, "3.6": BANK_36, "3.7": BANK_37, "3.9": BANK_39}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 8, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "3.1": R("Personal description", "Read about life in Hoi An and notice prepositions at the end of clauses.", "Lesson 3.1 (LB pp. 58–59)", "A student describes the town where she lives.",
             [["lantern", "a light in a paper or glass case"], ["chat", "talk in a friendly way"], ["flood", "be covered with water"], ["imagine", "picture in your mind"]],
             "As you read, find the good and bad things about the town.",
             MC("What is the description about?", "the good and bad sides of living in Hoi An", ["a holiday in Hue", "a new house"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("What can you see by the river in the evening?", "lanterns everywhere", ["boats racing", "a market"], o="O1", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes the problems?", 4, 5, "Paragraph 4."),
              ev(MC("Who does the writer chat with after school?", "the woman who sells banh mi", ["her teacher", "tourists"], o="O1", skill=PE, reason="Paragraph 3."), 3),
              ev(MC("How does the writer feel about Hoi An?", "she can't imagine living anywhere else", ["she wants to leave", "she is bored"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “There is always someone to talk ___.” Type one word.", "to", "", "talk to", sk=PE),
              F("Paragraph 5: “it's the town I grew up ___”. Type one word.", "in", "", "grew up in", sk=PE)],
             W2("Read to write: write two sentences about your town with prepositions at the end.", [("ends a clause with a preposition", "\\b(on|in|to|with|from|for|about|at)\\b[.!,]"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "There are lots of cafés to choose from. My grandmother is the person I talk to most.")),
    "3.2": R("Magazine article", "Read about a painted village and notice the present perfect passive.", "Lesson 3.2 (LB pp. 60–61)", "Art changed a fishing village.",
             [["coast", "land next to the sea"], ["brush", "a tool for painting"], ["daily life", "what people do every day"], ["proud", "pleased about something you did"]],
             "As you read, find how the village has changed.",
             MC("What is the article about?", "how murals changed a fishing village", ["how to catch fish", "a painting competition"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("When did the artists arrive?", "in 2016", ["in 2006", "last year"], o="O2", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes what the murals show?", 3, 5, "Paragraph 3."),
              ev(MC("What new jobs have young people found?", "jobs as guides", ["jobs as painters", "jobs in factories"], o="O2", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("How do the residents feel?", "proud", ["angry", "sad"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “The village ___ been completely transformed.” Type one word.", "has", "", "has been", sk=PPP),
              F("Paragraph 5: “Our walls have been ___ into a story about us.” Type the past participle.", "turned", "", "have been turned", sk=PPP)],
             W2("Read to write: write two sentences about how a place you know has changed. Use the present perfect passive.", [("uses the present perfect passive", "\\b(has|have) been \\w+(ed|en|t|n)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "A new park has been built near my house. Many trees have been planted along the river.")),
    "3.3": R("Two opinions", "Read two opinions about town and country life and notice wishes and unless.", "Lesson 3.3 (LB pp. 62–63)", "A city teenager and a village teenager compare their lives.",
             [["surrounded by", "with things all around"], ["rice field", "a field where rice grows"], ["commute", "the daily journey to school or work"], ["wherever", "in any place"]],
             "As you read, find what each teenager wishes.",
             MC("What are the two texts about?", "the good and bad sides of town and country life", ["a trip to Ninh Binh", "how to grow rice"], o="O3", skill=RD, reason="Both paragraphs."),
             [ev(MC("What does Nam wish?", "that there were more parks", ["that he lived in a village", "that there were more shops"], o="O3", skill=SW, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about the countryside?", 2, 3, "Paragraph 2."),
              ev(MC("Why does Mai have a long journey to school?", "there's only one bus a day", ["she walks", "the road is closed"], o="O3", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("What do Nam and Mai agree on?", "people make a place home", ["the city is better", "the country is boring"], o="O3", skill=RD, reason="Paragraph 3."), 3)],
             [F("Paragraph 1: “I wish there ___ more parks!” Type one word.", "were", "", "wish + were", sk=SW),
              F("Paragraph 1: “I wouldn't move to the countryside ___ my friends came too.” Type one word.", "unless", "", "unless", sk=SW)],
             W2("Read to write: write one wish and one sentence with unless about where you live.", [("uses I wish or If only", "\\b(i wish|if only)\\b"), ("uses unless", "\\bunless\\b")],
                "I wish there were more buses in my town. I wouldn't move unless my family came too.")),
    "3.4": R("School leaflet", "Read a leaflet about helping the community and notice -ing forms.", "Lesson 3.4 (LB pp. 64–65)", "Small actions can make a big difference.",
             [["count", "be important"], ["clean-up", "an event to remove rubbish"], ["cycle", "ride a bike"], ["environment", "the natural world around us"]],
             "As you read, find four ways to help.",
             MC("What is the purpose of the leaflet?", "to encourage students to help their community", ["to sell books", "to advertise a shop"], o="O4", skill=RD, reason="Paragraph 1."),
             [ev(MC("Who joined the beach clean-up last month?", "40 students", ["4 teachers", "200 parents"], o="O4", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about the library?", 3, 5, "Paragraph 3."),
              ev(MC("What can you do instead of going by car?", "walk or cycle", ["take a taxi", "stay at home"], o="O4", skill=IG, reason="Paragraph 4."), 4),
              ev(MC("Who enjoys talking to young people?", "elderly people", ["librarians", "teachers"], o="O4", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “Fed up with ___ litter on the beach?” Type the -ing form.", "seeing", "", "fed up with + -ing", sk=IG),
              F("Paragraph 5: “Have you considered ___ the elderly people …?” Type the -ing form.", "visiting", "", "consider + -ing", sk=IG)],
             W2("Read to write: add one more idea to the leaflet. Use an -ing form.", [("uses an -ing form", "\\b\\w+ing\\b"), ("gives an idea to help", "help|join|clean|plant|collect|visit|teach|read|walk")],
                "Good at drawing? Help us by painting a mural on the school wall!", words=8, sent=(1, 3))),
    "3.5": R("Information text", "Read about Finland and notice facts and figures.", "Lesson 3.5 (LB pp. 66–67)", "Why is Finland often called the happiest country?",
             [["in a row", "one after another"], ["expert", "someone who knows a lot about a subject"], ["government", "the people who control a country"], ["far north", "the part of a country nearest the North Pole"]],
             "As you read, underline all the numbers.",
             MC("What is the main question of the text?", "why Finland is so happy", ["how to visit Finland", "how big Finland is"], o="O5", skill=RD, reason="Paragraph 3."),
             [ev(MC("How many saunas are there in Finland?", "about three million", ["about 188,000", "about 140"], o="O5", skill=FF, reason="Paragraph 2."), 2),
              EVQ("Which paragraph explains why Finns are happy?", 3, 5, "Paragraph 3."),
              ev(MC("Where do most Finns live?", "close to forests or lakes", ["in big cities only", "by the sea"], o="O5", skill=RD, reason="Paragraph 4."), 4),
              ev(MC("What is the problem with Finnish winters?", "they are long and dark", ["they are too short", "they are too hot"], o="O5", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “with ___ 5.6 million people”. Type one word.", "about", "", "about", sk=FF),
              F("Paragraph 2: “and ___ 188,000 lakes”. Type one word.", "around", "", "around", sk=FF)],
             W2("Read to write: give two facts about your country with numbers.", [("uses a number", "\\d|million|thousand|hundred"), ("uses about or around", "\\b(about|around|more than|nearly)\\b")],
                "Viet Nam has about 100 million people. It has more than 3,000 kilometres of coastline.")),
    "3.6": R("School newsletter", "Read about a school's well-being hour and notice the present continuous passive.", "Lesson 3.6 (LB pp. 68–69)", "A school is trying to make students happier.",
             [["breathe", "take air in and out"], ["notice", "see or hear something"], ["calm", "relaxed and not worried"], ["set", "give (homework)"]],
             "As you read, find everything that is changing.",
             MC("What is the newsletter about?", "new changes to help students feel good", ["a sports competition", "exam results"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("What are students being taught?", "simple mindfulness exercises", ["a new language", "cooking"], o="O6", skill=PCP, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about homework?", 4, 5, "Paragraph 4."),
              ev(MC("Which club is being started?", "a gardening club", ["a chess club", "a film club"], o="O6", skill=PCP, reason="Paragraph 3."), 3),
              ev(MC("Why is the school making these changes?", "happy students learn better", ["to save money", "to have fewer lessons"], o="O6", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 1: “a 'well-being hour' is ___ added to the timetable”. Type one word.", "being", "", "is being added", sk=PCP),
              F("Paragraph 3: “an origami course is being ___”. Type the past participle.", "offered", "", "is being offered", sk=PCP)],
             W2("Read to write: write two sentences about changes that are being made at your school.", [("uses the present continuous passive", "\\b(is|are) being \\w+(ed|en|t|n)\\b"), ("writes at least two sentences", "[.!?][\\s\\S]*[.!?]")],
                "A new library is being built at my school. More trees are being planted in the playground.")),
    "3.7": R("Formal letter (model)", "Read a model letter to the council and see how it is organised.", "Lesson 3.7 Improve your writing (LB pp. 70–71)", "Students write to the council about the street outside their school.",
             [["on behalf of", "for another person or group"], ["gate", "a door in a wall or fence"], ["shade", "an area out of the sun"], ["representative", "a person who speaks for a group"]],
             "As you read, find each request.",
             MC("Why are the students writing?", "to ask for improvements to the street outside their school", ["to complain about a teacher", "to invite the council to a party"], o="O7", skill=FL, reason="Paragraph 2."),
             [ev(MC("What do they want to change about the traffic?", "reduce the speed limit", ["close the road", "add a bus stop"], o="O7", skill=FL, reason="Paragraph 3."), 3),
              EVQ("Which paragraph is about street lighting?", 4, 8, "Paragraph 4."),
              ev(MC("Why do they want trees?", "to give shade", ["to stop noise", "to hide the school"], o="O7", skill=RD, reason="Paragraph 5."), 5),
              ev(MC("Who wrote the letter?", "a Year 8 representative", ["a parent", "the head teacher"], o="O7", skill=RD, reason="The end."), 8)],
             [F("Paragraph 5: “We would be grateful if you could also ___ planting trees”. Type the verb.", "consider", "", "consider + -ing", sk=FL),
              F("Paragraph 7: “Yours ___,”. Type one word.", "faithfully", "", "Yours faithfully", sk=FL)],
             W2("Read to write: write the first two sentences of a formal letter to the council about a problem in your area.", [("starts formally", "dear sir or madam"), ("says why you are writing", "i am writing")],
                "Dear Sir or Madam, I am writing to request more street lights in Tran Phu Street. The street is very dark at night.")),
    "3.9": R("Poem (Camday)", "Read a poem about childhood memories and notice repetition and the senses.", "Lesson 3.9 Poetry (LB pp. 74–76)", "A poet remembers her grandmother's house.",
             [["creak", "a long high sound from wood"], ["heartbeat", "the sound your heart makes"], ["clay jar", "a pot made of baked earth"], ["rough", "not smooth"]],
             "As you read, find something for each sense.",
             MC("What is the poem about?", "memories of a grandmother and her house", ["a trip to the beach", "a school day"], o="O9", skill=RS, reason="The whole poem."),
             [ev(MC("What does the chair sound like?", "slow as a heartbeat", ["like thunder", "like a song"], o="O9", skill=RS, reason="Line 3."), 3),
              EVQ("Which line uses the sense of taste?", 4, 9, "Line 4."),
              ev(MC("What is compared to old photos?", "memories that fade", ["the house", "the mangoes"], o="O9", skill=RS, reason="Line 7."), 7),
              ev(MC("What were the grandmother's hands like?", "warm and rough", ["cold and soft", "small and white"], o="O9", skill=RD, reason="Line 8."), 8)],
             [F("Lines 1 and 4: which two words are repeated? Type them.", "I remember", "", "I remember", sk=RS),
              F("Line 6: the rain sounds like a thousand small ___. Type one word.", "drums", "", "drums", sk=RS)],
             W2("Read to write: write two lines that start 'I remember' about a place you loved as a small child.", [("starts with I remember", "^\\s*i remember"), ("uses a sense", "smell|sound|taste|warm|cold|sweet|soft|loud|bright|see|hear")],
                "I remember the smell of my grandfather's garden. I remember the sound of the river behind the house.")),
}

STOPS = {
    "3.1": [K("O1", "In the opening text, where does the writer live?", "Hoi An", "Hue", "Ha Noi", "I live in Hoi An."),
            K("O1", "Which word means “full of traffic”?", "congested", "lively", "historic", "congested."),
            K("O1", "In everyday English, the preposition often goes …", "at the end of the clause", "before the verb", "at the start of the sentence", "benches you can sit on."),
            K("O1", "There are benches you can sit ___.", "on", "in", "at", "sit on."),
            K("O1", "There was always someone I could play ___.", "with", "to", "for", "play with."),
            K("O1", "There are lots of restaurants to choose ___.", "from", "of", "between", "choose from."),
            K("O1", "Which sentence is correct?", "It's the town I grew up in.", "It's the town I grew up.", "It's the town in I grew up.", "grow up in.")],
    "3.2": [K("O2", "In the opening text, what was Tam Thanh before?", "a quiet fishing village", "a big city", "a farm", "a quiet fishing village."),
            K("O2", "Which word means “a large picture painted on a wall”?", "mural", "resident", "attraction", "mural."),
            K("O2", "We use the present perfect passive to describe …", "changes where the result matters now", "habits", "future plans", "The village has been transformed."),
            K("O2", "More than 100 houses ___ been painted.", "have", "has", "are", "have been."),
            K("O2", "The village ___ been transformed.", "has", "have", "is", "has been."),
            K("O2", "A new car park has been ___.", "built", "build", "builded", "built."),
            K("O2", "Which sentence is correct?", "Many photos have been taken.", "Many photos has been taken.", "Many photos have been took.", "have been taken.")],
    "3.3": [K("O3", "In the opening text, what does Nam wish?", "that there were more parks", "that he lived in a village", "that he had a bike", "I wish there were more parks!"),
            K("O3", "Which word means “far from other people and places”?", "isolated", "convenient", "peaceful", "isolated."),
            K("O3", "After I wish, for the present we use …", "the past simple", "the present simple", "will", "I wish I lived …"),
            K("O3", "I wouldn't live there ___ there was a bus.", "unless", "if", "when", "unless = if not."),
            K("O3", "I wish I ___ nearer to school.", "lived", "live", "would live", "wish + past."),
            K("O3", "If only there ___ more buses!", "were", "are", "is", "if only + were."),
            K("O3", "Which sentence is correct?", "I wish I had a bike.", "I wish I have a bike.", "I wish I would have a bike.", "wish + past.")],
    "3.4": [K("O4", "In the opening text, how much rubbish did students collect?", "more than 200 kilos", "40 kilos", "20 kilos", "more than 200 kilos."),
            K("O4", "Which word means “rubbish left in public places”?", "litter", "charity", "elderly", "litter."),
            K("O4", "After prepositions like instead of and by, we use …", "the -ing form", "to + verb", "the past simple", "instead of going."),
            K("O4", "Our teacher suggested ___ a book sale.", "having", "to have", "have", "suggest + -ing."),
            K("O4", "I'm fed up with ___ litter everywhere.", "seeing", "see", "to see", "fed up with + -ing."),
            K("O4", "She's good at ___ people to help.", "getting", "get", "to get", "good at + -ing."),
            K("O4", "Which sentence is correct?", "Walk to school instead of going by car.", "Walk to school instead of go by car.", "Walk to school instead to go by car.", "instead of + -ing.")],
    "3.5": [K("O5", "In the opening text, how many people live in Finland?", "about 5.6 million", "about 56 million", "about 188,000", "about 5.6 million."),
            K("O5", "Which word means “being healthy and happy”?", "well-being", "equality", "survey", "well-being."),
            K("O5", "We use about or around with numbers that are …", "not exact", "very small", "in the past", "about 5.6 million."),
            K("O5", "5,600,000 = 5.6 ___", "million", "millions", "milion", "million."),
            K("O5", "Finland has been at the ___ of the list.", "top", "head", "up", "at the top."),
            K("O5", "There are ___ 188,000 lakes.", "around", "exactly about", "round of", "around."),
            K("O5", "According to experts, why are Finns happy?", "trust and equality", "money", "sunshine", "trust and equality.")],
    "3.6": [K("O6", "In the opening text, what is being added to the timetable?", "a well-being hour", "a maths lesson", "a long lunch", "a 'well-being hour'."),
            K("O6", "Which word means “paying calm attention to the present moment”?", "mindfulness", "origami", "timetable", "mindfulness."),
            K("O6", "The present continuous passive is …", "is / are being + past participle", "has been + past participle", "will be + verb", "is being added."),
            K("O6", "Happiness lessons ___ being added.", "are", "is", "were", "are being."),
            K("O6", "A new course is being ___ next term.", "introduced", "introduce", "introducing", "past participle."),
            K("O6", "___ the school day being made longer?", "Is", "Are", "Does", "Is … being …?"),
            K("O6", "Which sentence is correct?", "A new club is being started.", "A new club is be started.", "A new club are being started.", "is being + past participle.")],
    "3.7": [K("O7", "In the model letter, what is the first problem?", "the traffic is very fast", "too much litter", "no buses", "the traffic is very fast."),
            K("O7", "Which word means “the people who make decisions for a town”?", "council", "pedestrian", "representative", "council."),
            K("O7", "A formal letter ends with …", "Yours faithfully", "Best wishes", "See you", "Yours faithfully."),
            K("O7", "___ Sir or Madam,", "Dear", "Hi", "Hello", "Dear."),
            K("O7", "I am writing ___ request a new crossing.", "to", "for", "so", "writing to."),
            K("O7", "I would be grateful if you ___ consider our ideas.", "could", "can", "will", "grateful if you could."),
            K("O7", "Which is formal?", "I am writing to request …", "I'm writing cos …", "Hi guys!", "no contractions.")],
    "3.9": [K("O9", "In the opening poem, where did the grandmother sit?", "on the verandah", "in the kitchen", "in the garden", "the verandah."),
            K("O9", "Which word means “something you remember”?", "memory", "repetition", "senses", "memory."),
            K("O9", "Poets repeat words to …", "show what is important and give rhythm", "make the poem longer", "confuse readers", "I remember …"),
            K("O9", "'I remember the ___ of jasmine' uses smell.", "smell", "sound", "sight", "smell."),
            K("O9", "'I remember the ___ of the bell' uses hearing.", "sound", "smell", "taste", "sound."),
            K("O9", "Some memories slowly ___.", "fade", "fades", "fading", "fade."),
            K("O9", "Which line uses touch?", "her hands, warm and rough", "the smell of jasmine", "the sound of rain", "warm and rough.")],
}

# ------------------------------------------------------------------ Unit Test
T19t = L("Track 19 · How would you describe your city?", "Two people describe the cities where they live.", "cup:ge8/track19", [{"e": "🏛️", "t": "Historic city"}, {"e": "🏭", "t": "Industrial city"}])
T22t = L("Track 22 · After-school activities", "Students describe the activities they are doing this term.", "cup:ge8/track22", [{"e": "🦢", "t": "Origami"}, {"e": "🔭", "t": "Astronomy"}])
T25t = L("Track 25 · A poem about going home", "You will hear a poem by a student who dreams of going back to her family.", "cup:ge8/track25", [{"e": "🧳", "t": "Suitcase"}, {"e": "🏠", "t": "Home"}])
T21t = L("Track 21 · Helping our community", "Students share ideas for helping their community.", "cup:ge8/track21", [{"e": "🌱", "t": "Garden"}, {"e": "🚶", "t": "Walking"}])
LA1 = [MC("What does the woman's city have in its historic centre?", "an elegant main square", ["a big port", "a new stadium"], reason="a historic centre with an elegant main square"),
       MC("Why can the woman's city get crowded?", "lots of tourists visit", ["there are many factories", "the streets are narrow"], reason="a lot of tourists come to visit it, so it can get quite crowded"),
       MC("What kind of city does the man live in?", "a busy industrial city", ["a quiet village", "a seaside town"], reason="It's a busy industrial city."),
       C("Complete the summary. (2 marks)", "The man's city is noisy and {0} because of traffic, so getting around is {1}.", ["congested", "difficult|quite difficult"], "", "congested / difficult", sk=LI)]
LA2 = [MC("What kind of activity is Aran's creative writing club?", "creative", ["sport", "cultural"], reason="I'm writing short stories in my creative writing club"),
       MC("What is Prija looking forward to?", "making unusual objects out of paper", ["swimming", "learning Spanish"], reason="I'm looking forward to making unusual objects out of paper."),
       MC("What can David now do on the guitar?", "play a few songs", ["play in a band", "write songs"], reason="I can now play a few songs."),
       C("Complete the summary. (2 marks)", "Prija is finding the {0} club really interesting. David is doing advanced {1} for his sport.", ["astronomy", "swimming"], "", "astronomy / swimming", sk=LI)]
LB1 = [MC("What will the poet put down on the floor?", "a suitcase full of gifts", ["a bag of books", "a box of flowers"], reason="I shall put the suitcase full of gifts … down on the floor"),
       MC("Who put flowers around her neck?", "her cousins, uncles and aunties", ["her teachers", "her friends from school"], reason="that my cousins, uncles, and aunties have put around my neck at the airport"),
       MC("Where will she sleep in the hot summer night?", "outside", ["in a hotel", "on a train"], reason="I shall sleep outside, in the hot summer night"),
       C("Complete the summary. (2 marks)", "In the morning, she will hear her mum cleaning with a carpet-{0}. At the end, she says she will feel at {1} once again.", ["sweeper", "home"], "", "sweeper / home", sk=LI)]
LB2 = [MC("Why does Brandon want to walk to school?", "instead of coming by car", ["because it's faster", "because he's late"], reason="I'd like to walk to school instead of coming to school by car"),
       MC("What has Sonia just finished making?", "a poster", ["a cake", "a video"], reason="I've just finished making a poster"),
       MC("According to George, how can you save money?", "by growing your own vegetables", ["by selling books", "by walking"], reason="you can save a lot of money by growing your own salad and vegetables"),
       C("Complete the summary. (2 marks)", "Sonia's poster encourages people to use less {0}. Chanelle hopes to get more pocket {1}.", ["plastic", "money"], "", "plastic / money", sk=LI)]
TXA = """The Street That Said No to Cars
Two years ago, Lan Ong Street in Ha Noi was one of the most congested streets in the old quarter. Motorbikes filled the road, and there was nowhere for children to play.
Then residents had an idea. Every Sunday morning, the street would be closed to traffic. Tables and chairs were brought out, and children painted pictures on the road with chalk.
At first, some shop owners were worried about losing customers. However, more people now walk along the street, and many shops have actually sold more.
'I wish every street had a car-free day,' says Hien, 12. 'It's the only time I can ride my bike without being afraid.' The city council is now considering trying the idea in other neighbourhoods."""
TXB = """A Library on a Boat
In the Mekong Delta, many children live in villages that can only be reached by river. There are few libraries to borrow books from.
That is why a group of teachers has turned an old fishing boat into a floating library. The boat has been painted bright yellow, and more than 1,500 books have been donated by people all over the country.
Every weekend, the boat stops at a different village. Children climb on board, choose a book and sit on cushions to read. Volunteers are being trained to run reading games too.
'If I didn't have this boat, I wouldn't have any books to read,' says Tuan, 10. 'Now I'm reading a new story every week.'"""
RA = [MC("Where is Lan Ong Street?", "in the old quarter of Ha Noi", ["in Hue", "in Ho Chi Minh City"], reason="one of the most congested streets in the old quarter"),
      MC("What was the problem two years ago?", "it was very congested", ["it was too quiet", "it was dirty"], reason="one of the most congested streets"),
      MC("When is the street closed to traffic?", "every Sunday morning", ["every evening", "once a month"], reason="Every Sunday morning, the street would be closed to traffic."),
      MC("What did children do on the road?", "painted pictures with chalk", ["played football", "sold food"], reason="children painted pictures on the road with chalk"),
      MC("What were some shop owners worried about?", "losing customers", ["the noise", "the chalk"], reason="worried about losing customers"),
      F("In paragraph 4, which word means 'thinking about'? Type it.", "considering", "", "The city council is now considering", sk=RD),
      C("Evidence (2 marks): did the shops lose business? Type yes or no, then copy the words that show it.", EV, ["no", "/many shops have actually sold more/i || many shops have actually sold more"], "", "no – “many shops have actually sold more”.", sk=RD),
      C("Evidence (2 marks): does Hien feel safe cycling on normal days? Type yes or no, then copy the words that show it.", EV, ["no", "/the only time i can ride my bike without being afraid/i || It's the only time I can ride my bike without being afraid"], "", "no – “the only time I can ride my bike without being afraid”.", sk=RD)]
RB = [MC("How can some villages in the Mekong Delta be reached?", "only by river", ["only by plane", "by train"], reason="villages that can only be reached by river"),
      MC("What did the teachers turn into a library?", "an old fishing boat", ["a bus", "a house"], reason="turned an old fishing boat into a floating library"),
      MC("What colour is the boat?", "bright yellow", ["blue", "white"], reason="The boat has been painted bright yellow"),
      F("How many books have been donated? More than ___. Type a number.", "1,500|1500", "", "more than 1,500 books", sk=RD),
      MC("Where do children sit to read?", "on cushions", ["on the river bank", "on chairs at school"], reason="sit on cushions to read"),
      MC("Who is being trained to run reading games?", "volunteers", ["children", "fishermen"], reason="Volunteers are being trained to run reading games too."),
      C("Evidence (2 marks): are there many libraries in these villages? Type yes or no, then copy the words that show it.", EV, ["no", "/there are few libraries to borrow books from/i || There are few libraries to borrow books from"], "", "no – “There are few libraries to borrow books from”.", sk=RD),
      C("Evidence (2 marks): does Tuan read more now? Type yes or no, then copy the words that show it.", EV, ["yes", "/now i'?m reading a new story every week/i || Now I'm reading a new story every week"], "", "yes – “Now I'm reading a new story every week”.", sk=RD)]
GA = [F("Use of English: There are benches you can sit ___.", "on", "", "on", sk=PE), F("Use of English: More than 100 houses ___ been painted.", "have", "", "have", sk=PPP),
      F("Use of English: I wish I ___ nearer to school. (live)", "lived", "", "lived", sk=SW), F("Use of English: I wouldn't go ___ you came too. (if not)", "unless", "", "unless", sk=SW),
      F("Use of English: Our teacher suggested ___ a book sale. (have)", "having", "", "having", sk=IG), F("Use of English: Finland has ___ 5.6 million people. (not exact)", "about|around", "", "about", sk=FF),
      F("Use of English: A new course is being ___. (introduce)", "introduced", "", "introduced", sk=PCP), F("Use of English: I am writing ___ request a new crossing.", "to", "", "to", sk=FL),
      F("Use of English: Poets ___ words to show what is important.", "repeat", "", "repeat", sk=RS),
      MC("Use of English: Choose the correct sentence.", "I wish I had a bike.", ["I wish I have a bike.", "I wish I would have a bike."], reason="wish + past")]
GB = [F("Use of English: There was always someone I could play ___.", "with", "", "with", sk=PE), F("Use of English: The village ___ been transformed.", "has", "", "has", sk=PPP),
      F("Use of English: If only there ___ more buses! (be)", "were|was", "", "were", sk=SW), F("Use of English: I'm fed up with ___ litter. (see)", "seeing", "", "seeing", sk=IG),
      F("Use of English: Walk instead of ___ by car. (go)", "going", "", "going", sk=IG), F("Use of English: 5,600,000 = 5.6 ___", "million", "", "million", sk=FF),
      F("Use of English: Happiness lessons ___ being added.", "are", "", "are", sk=PCP), F("Use of English: I look forward to ___ from you. (hear)", "hearing", "", "hearing", sk=FL),
      F("Use of English: Yours ___, (Dear Sir or Madam)", "faithfully", "", "faithfully", sk=FL),
      MC("Use of English: Choose the correct sentence.", "A new club is being started.", ["A new club is be started.", "A new club are being started."], reason="is being + past participle")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE wish about your town or neighbourhood. Start with I wish or If only.",
            [("starts with I wish or If only", "^\\s*(i wish|if only)\\b"), ("uses the past simple / were", "\\b(were|was|had|lived|could|\\w+ed|didn't|weren't)\\b")],
            "I wish there were more parks in my town.", words=6, sent=(1, 1), o="O3", hint="I wish there were …")
    q28 = W("Q28 (2 marks). Write TWO sentences about your school: one with the present continuous passive and one with -ing after a preposition.",
            [("the present continuous passive", "\\b(is|are) being \\w+(ed|en|t|n)\\b"), ("-ing after a preposition", "\\b(by|instead of|without|before|after|at|in|of|about|with)\\s+\\w+ing\\b")],
            "A new library is being built at my school. Students can help by collecting old books.", words=14, sent=(2, 2), o="O6", hint="… is being …ed · … by …ing …")
    q29 = W("Q29 (6 marks). Write a formal letter (80–100 words) to your town council asking for one or two improvements to your area. Give reasons and make polite requests.",
            [("Content: describes a problem", "traffic|litter|dark|park|noise|pollution|dangerous|crowded|bins|lights"), ("Content: asks for improvements", "request|would like|could you|grateful|consider"),
             ("Organisation: formal opening", "^\\s*dear sir or madam"), ("Organisation: formal closing", "yours faithfully"),
             ("Language: gives reasons in order", "\\b(firstly|secondly|finally|because)\\b"), ("Language: polite request", "would be grateful if you could|i would like|we would like")],
            "Dear Sir or Madam,\nI am writing to request two improvements to Hoa Binh Street.\nFirstly, there is no safe place for children to play. We would like the council to turn the empty land near the market into a small park.\nSecondly, there is a lot of litter because there are not enough bins. I would be grateful if you could put more bins along the street.\nI look forward to hearing from you.\nYours faithfully,\nMinh Nguyen",
            words=70, sent=(5, 12), o="O7", hint="Dear Sir or Madam · I am writing to … · Firstly … · I would be grateful if … · Yours faithfully,")
    return [q27, q28, q29]


TESTS = {3: (paper((T19t, LA1), (T22t, LA2), TXA, RA, GA, writing_set()), paper((T25t, LB1), (T21t, LB2), TXB, RB, GB, writing_set()))}
