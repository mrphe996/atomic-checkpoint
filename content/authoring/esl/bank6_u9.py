# -*- coding: utf-8 -*-
"""Stage 6 Unit 9 (Art and Creativity): present perfect with for and since (9.1), present tenses with a future meaning (9.3).
Listening: Global English 6 Tracks 68 and 70 in practice, Tracks 69 and 71 in the Unit Test (licensed, cup:). Texts are Camday originals."""
from bank6 import F, C, W, paper, WR
from ekit import MC

FS, FUT, LIS = "Present perfect with for and since", "Present tenses for the future", "Listening"
T68 = {"title": "Track 68 · Art around us", "set": "A guide describes five works of public art.", "audio": "cup:ge6/track68", "lines": [],
       "pics": [{"e": "🐟🐚", "t": "1"}, {"e": "🚪🟦", "t": "2"}, {"e": "🔴🔤", "t": "3"}, {"e": "🎏", "t": "4"}, {"e": "🎨🏢", "t": "5"}]}
T70 = {"title": "Track 70 · Dom's plans", "set": "Dom tells a friend about his plans for his visitors.", "audio": "cup:ge6/track70", "lines": [], "pics": [{"e": "🗺️🦁", "t": "Art Safari"}, {"e": "🚆", "t": "the visitors' train"}]}
T69 = {"title": "Track 69 · From trash to treasure", "set": "A report about the Recycled Orchestra.", "audio": "cup:ge6/track69", "lines": [], "pics": [{"e": "🥫🎻", "t": "instruments from rubbish"}, {"e": "👧🎶", "t": "young musicians"}]}
T71 = {"title": "Track 71 · The rest of the day", "set": "Dom and his friend talk about the rest of the plan.", "audio": "cup:ge6/track71", "lines": [], "pics": [{"e": "☕", "t": "Nova Café"}, {"e": "🥽🎞️", "t": "the museum"}]}

L91 = [F("Listen to Track 68. Artwork 1 is a fish made of shells and ___ from the beach.", "rubbish", "", "shells, but also rubbish collected on the beach", sk=LIS, listen=T68),
       F("Listen again. Artwork 2: the doorway is decorated with blue ___.", "tiles", "", "blue tiles arranged in a mosaic pattern", sk=LIS, listen=T68),
       MC("Listen again. What do the paper flags in Mexico tell everyone?", "that it is a special day", ["that it will rain", "where the market is"], skill=LIS, listen=T68, reason="tell everyone that it is a special day"),
       F("Listen again. The mural is on the walls of the World Trade Center in which city?", "New York", "", "in New York, USA", sk=LIS, listen=T68),
       F("“The mural has been on this wall ___ 2015.”", "since", "a starting point → since", "since 2015", (("for", "2015 is a point in time: since."),), sk=FS),
       F("“The sculpture has stood here ___ ten years.”", "for", "a length of time → for", "for ten years", (("since", "ten years is a length of time: for."),), sk=FS),
       F("“Ada ___ (play) in the orchestra for many years.”", "has played", "has + past participle", "Ada has played …", (("played|plays", "It started in the past and is still true: has played."), ("have played", "Ada = she → has.")), sk=FS)]
P91 = [F("“We ___ (know) each other since we were five.”", "have known", "have + past participle (know → known)", "We have known each other …", (("know|knew", "Still true now: have known."), ("have knew", "know → known.")), sk=FS),
       F("“How ___ have you lived in this city?”", "long", "How long … ? for a length of time", "How long have you lived …?", sk=FS),
       F("Find the mistake. Type the whole sentence correctly: “I have lived here since three years.”", "I have lived here for three years", "a length of time → for", "for three years", sk=FS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “She is an artist since 2010.”", "She has been an artist since 2010", "still true → has been", "She has been an artist since 2010.", sk=FS, d="H"),
       F("Answer with for: “How long has the gallery been open?” (six months)", "It has been open for six months|It's been open for six months|For six months", "for + a length of time", "It has been open for six months.", sk=FS, d="H"),
       C("Complete the artist's profile.", "Mira {0} (paint) murals since she was twelve. She {1} (live) in the Art Quarter for five years, and her work {2} (be) in three exhibitions since January.", ["has painted", "has lived", "has been"],
         "has + past participle for things that started in the past and continue.", "has painted / has lived / has been", sk=FS, d="VH"),
       W("Write three sentences about yourself with for and since (a hobby, a friend, a place).",
         [("present perfect + for", "\\b(have|has|['’]ve|['’]s)\\s+\\w+\\b.*\\bfor\\b"), ("present perfect + since", "\\b(have|has|['’]ve|['’]s)\\s+\\w+\\b.*\\bsince\\b")],
         "I have played the guitar for two years. I have known my best friend since Year 1. We have lived in this flat since 2020.", words=18, sent=(3, 4), sk=WR, hint="for + a length of time; since + a starting point.")]

L93 = [F("Listen to Track 70. When are Dom's friends arriving? On ___.", "Sunday", "", "They're arriving on Sunday", sk=LIS, o="O3", listen=T70),
       F("Listen again. Which day does their train leave?", "Wednesday", "", "Their train leaves early on Wednesday morning", sk=LIS, o="O3", listen=T70),
       MC("Listen again. What do you get for the Art Safari?", "a map and some clues", ["a camera and a ticket", "a paintbrush and paper"], o="O3", skill=LIS, listen=T70, reason="You get a map and a bunch of clues"),
       F("Fixed plan: “We ___ (meet) the artist at one o'clock tomorrow.” (an arrangement)", "are meeting", "present continuous for an arrangement", "We're meeting …", (("meet|will meet", "A fixed personal arrangement: present continuous."),), sk=FUT, o="O3"),
       F("Timetable: “The train ___ (leave) at 7.15 on Wednesday.”", "leaves", "present simple for timetables", "The train leaves at 7.15.", (("is leaving", "For timetables we use the present simple."),), sk=FUT, o="O3"),
       F("Timetable: “The Virtual Experience ___ (start) at 4 p.m.”", "starts", "timetable → present simple", "starts at 4 p.m.", sk=FUT, o="O3"),
       F("“What ___ you doing on Saturday?” (asking about plans)", "are", "present continuous question", "What are you doing on Saturday?", sk=FUT, o="O3")]
P93 = [F("“My cousins ___ (arrive) on Friday. Mum has bought the tickets.”", "are arriving", "arrangement → present continuous", "are arriving", sk=FUT, o="O3"),
       F("“The museum ___ (open) at nine tomorrow.”", "opens", "timetable → present simple", "opens", sk=FUT, o="O3"),
       F("Find the mistake. Type the whole sentence correctly: “The concert is starting at 7 p.m. every Friday.”", "The concert starts at 7 p.m. every Friday", "a regular timetable → present simple", "The concert starts at 7 p.m.", sk=FUT, o="O3", d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I visit my grandma tomorrow. It's all arranged.”", "I'm visiting my grandma tomorrow|I am visiting my grandma tomorrow", "arrangement → present continuous", "I'm visiting my grandma tomorrow.", sk=FUT, o="O3", d="H"),
       C("Complete Dom's plan.", "On Monday we {0} (do) the Art Safari. The café {1} (close) at three, so we {2} (have) lunch at one.", ["are doing", "closes", "are having"],
         "arrangements → present continuous; timetables → present simple.", "are doing / closes / are having", sk=FUT, o="O3", d="VH"),
       W("Write a message to a friend about your plans for next weekend (3 sentences). Use the present continuous for arrangements and the present simple for one timetable.",
         [("present continuous for an arrangement", "\\b(am|is|are|['’]m|['’]s|['’]re)\\s+\\w+ing\\b"), ("present simple for a timetable (starts / leaves / opens / closes at …)", "\\b(starts|leaves|opens|closes|begins|arrives|finishes)\\b")],
         "On Saturday I'm going to the art fair with my dad. The bus leaves at ten. We're meeting Lina at the gallery café.", words=18, sent=(3, 4), sk=WR, o="O3", hint="I'm …-ing for plans; it starts / leaves at … for timetables.")]

BANK = {"9.1": {"r": L91, "p": P91}, "9.3": {"r": L93, "p": P93}}

# ------------------------------------------------------------------ Unit Test
LA1 = [F("Where are the young musicians from? Cateura in ___.", "Paraguay", "", "Cateura in Paraguay"),
       F("Ada Rios plays the ___.", "violin", "", "When I play the violin"),
       MC("Who started the music school?", "Favio Chavez", ["Ada Rios", "Cola Gomez"], reason="The music school was started by a man called Favio Chavez"),
       C("Complete. (2 marks)", "Cola has made saxophones and trumpets from old {0}, keys and bottle tops. The orchestra has performed all over South {1}.", ["pipes", "America"], "", "pipes / America")]
LB1 = [F("The instruments are made entirely from ___.", "rubbish|trash", "", "all made entirely from rubbish"),
       F("What was Cola Gomez's job? A local ___.", "carpenter", "", "a local carpenter"),
       MC("Why did the school need new instruments?", "There weren't enough for everyone.", ["The old ones were stolen.", "The children wanted louder ones."], reason="there weren't enough instruments for everyone"),
       C("Complete. (2 marks)", "Music education helps children develop creativity, {0} and teamwork. The orchestra is the {1} of its community.", ["concentration", "pride"], "", "concentration / pride")]
LA2 = [F("Is the Art Safari all day? Type yes or no.", "no", "", "No, we're just doing it in the morning"),
       F("Where are they meeting the artist? The ___ Café.", "Nova", "", "at the Nova Café"),
       MC("Where are they going after lunch?", "the Film and Photography Museum", ["the Art Safari", "the station"], reason="we're going to the Film and Photography Museum"),
       C("Complete. (2 marks)", "The Virtual Experience {0} at 4 p.m. The friend's {1} is visiting next week.", ["starts", "cousin"], "", "starts / cousin")]
LB2 = [F("When are they doing the Art Safari? In the ___.", "morning", "", "we're just doing it in the morning"),
       F("Who are they meeting for something to eat? Mum's friend, the ___.", "artist", "", "my mum's friend – the artist one"),
       MC("What does the museum have?", "virtual reality film sets", ["a cinema for dogs", "a giant aquarium"], reason="It has virtual reality film sets!"),
       C("Complete. (2 marks)", "Dom asks, 'Do you want to {0}?' His friend says, 'Yes, {1}.'", ["come", "please"], "", "come / please")]

TXA = """The Paint-by-Night Wall
For three years, the long grey wall beside the Art Quarter station has been the most popular place in the city at night. Every Friday at eight o'clock, the lights come on and anyone can paint a section of it.
The idea came from Mr Adeyemi, a bus driver who has lived opposite the station since 1998. 'The wall was so sad,' he says. 'I wanted people to stop and smile.'
There is only one rule: you can paint over someone else's picture, but you must leave one small thing from it. So the wall is like a story with no end. Under a new rocket, you can still see the tail of a cat from 2022.
Next Friday, the wall is celebrating its birthday. The mayor is coming, and so is Mr Adeyemi's mother, who is ninety."""
TXB = """The Glass Bird
Lina has made glass birds for six years. She works in a tiny studio above a bakery, where the oven keeps the stairs warm in winter.
Each bird takes two days. First she melts the glass until it glows like honey, then she shapes the wings with metal tongs. One wrong move and the bird breaks. 'I have broken more birds than I have finished,' she laughs.
Last spring, a hospital asked her to make a hundred birds for its children's ward. Lina was nervous: she had never made so many. She worked every evening for four months.
The birds are hanging from the ceiling now. When the sun comes through the window, small rainbows move across the beds. The children call them the flying lights."""
RA = [MC("How long has the wall been popular at night?", "for three years", ["since last Friday", "for thirty years"], reason="For three years"),
      F("When do the lights come on? At ___ o'clock on Fridays.", "eight|8", "", "Every Friday at eight o'clock", sk="Reading"),
      F("What is Mr Adeyemi's job? A bus ___.", "driver", "", "a bus driver", sk="Reading"),
      MC("Since when has Mr Adeyemi lived opposite the station?", "since 1998", ["for 1998 years", "since 2022"], reason="has lived opposite the station since 1998"),
      F("Under the new rocket you can still see the tail of a ___.", "cat", "", "the tail of a cat from 2022", sk="Reading"),
      MC("What is happening next Friday?", "The wall is celebrating its birthday.", ["The wall is closing.", "The wall is being painted grey."], reason="Next Friday, the wall is celebrating its birthday."),
      C("Inference with evidence (2 marks): Did Mr Adeyemi like the wall before? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["no", "/(the wall was so sad|so sad) || The wall was so sad"], "", "no – “The wall was so sad”", sk="Reading"),
      C("Inference with evidence (2 marks): Why is the wall 'like a story with no end'? Type one word, then copy the words that show it.", "Every picture leaves a {0}. The words that show it: “{1}”",
        ["/^\\s*(part|piece|thing|trace|bit)\\s*$/i || part", "/(you must leave one small thing from it|leave one small thing) || you must leave one small thing from it"], "", "part – “you must leave one small thing from it”", sk="Reading")]
RB = [MC("How long has Lina made glass birds?", "for six years", ["since six o'clock", "for six months"], reason="Lina has made glass birds for six years."),
      F("Where is her studio? Above a ___.", "bakery", "", "a tiny studio above a bakery", sk="Reading"),
      F("How long does each bird take? Two ___.", "days", "", "Each bird takes two days.", sk="Reading"),
      MC("What does she use to shape the wings?", "metal tongs", ["her hands", "a brush"], reason="shapes the wings with metal tongs"),
      F("How many birds did the hospital ask for? Type a number.", "100|a hundred|one hundred", "", "a hundred birds", sk="Reading"),
      MC("What do the children call the birds?", "the flying lights", ["the glass rainbows", "the honey birds"], reason="The children call them the flying lights."),
      C("Inference with evidence (2 marks): Is Lina's work difficult? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(one wrong move and the bird breaks|i have broken more birds than i have finished) || One wrong move and the bird breaks"], "", "yes – “One wrong move and the bird breaks”", sk="Reading"),
      C("Inference with evidence (2 marks): Do the children like the birds? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(call them the flying lights|the flying lights) || The children call them the flying lights"], "", "yes – they have given them a name", sk="Reading")]
GA = [F("“I have lived here ___ 2019.”", "since", "", "since + point in time", sk=FS),
      F("“She has painted ___ two hours.”", "for", "", "for + length of time", sk=FS),
      F("“They ___ (be) friends since Year 2.”", "have been", "", "have been", sk=FS),
      F("Type the whole sentence correctly: “He has worked here since five years.”", "He has worked here for five years", "", "for + length of time", sk=FS),
      F("“The gallery ___ (open) at ten tomorrow.” (timetable)", "opens", "", "present simple for timetables", sk=FUT, o="O3"),
      F("“We ___ (visit) the museum on Saturday. We've booked tickets.”", "are visiting", "", "present continuous for arrangements", sk=FUT, o="O3"),
      F("Type the whole sentence correctly: “The film is starting at 6 p.m. every day.”", "The film starts at 6 p.m. every day", "", "timetable → present simple", sk=FUT, o="O3"),
      F("“What time ___ the bus leave?” (timetable question)", "does", "", "does + leave", sk=FUT, o="O3"),
      MC("Choose the simile.", "The tower is as tall as a mountain.", ["The tower is tall a mountain.", "The tower is taller mountain."], o="O4", reason="as + adjective + as"),
      MC("Choose the correct order of adjectives.", "a beautiful old wooden box", ["a wooden old beautiful box", "an old beautiful wooden box"], o="O5", reason="opinion – age – material")]
GB = [F("“We have known her ___ ages.”", "for", "", "for + length of time", sk=FS),
      F("“He has played the drums ___ he was six.”", "since", "", "since + starting point", sk=FS),
      F("“She ___ (live) in Paris for ten years.”", "has lived", "", "has + past participle", sk=FS),
      F("Type the whole sentence correctly: “I am in this class since September.”", "I have been in this class since September|I've been in this class since September", "", "have been + since", sk=FS),
      F("“The concert ___ (begin) at 7.30 tonight.” (timetable)", "begins", "", "present simple for timetables", sk=FUT, o="O3"),
      F("“I ___ (meet) Lina at the café at four.” (arrangement)", "am meeting", "", "present continuous for arrangements", sk=FUT, o="O3"),
      F("Type the whole sentence correctly: “We fly to Rome tomorrow. Mum is booking it last week.”", "We are flying to Rome tomorrow. Mum booked it last week|We're flying to Rome tomorrow. Mum booked it last week", "", "arrangement + past simple", sk=FUT, o="O3"),
      F("“When ___ the exhibition close?”", "does", "", "does + close", sk=FUT, o="O3"),
      MC("Choose the simile.", "The roof shines like the sun.", ["The roof shines the sun.", "The roof shines as sun."], o="O4", reason="like + noun"),
      MC("Choose the correct order of adjectives.", "a small round red ball", ["a red round small ball", "a round small red ball"], o="O5", reason="size – shape – colour")]


def WS():
    return [W("Q27 (2 marks). Write ONE sentence about a hobby you have had for a long time. Use the present perfect with for or since.",
              [("present perfect (have / has + past participle)", "\\b(have|has|['’]ve|['’]s)\\s+\\w+(ed|en|wn|ne|un|own|ung)\\b|\\b(have|has|['’]ve)\\s+(been|had|done|made|known|played|drawn)\\b"), ("for or since", "\\b(for|since)\\b")],
              "I have collected stamps since I was seven.", words=6, sent=(1, 1), o="O1"),
            W("Q28 (2 marks). Write ONE sentence about a plan for next weekend. Use the present continuous.",
              [("present continuous", "\\b(am|is|are|['’]m|['’]s|['’]re)\\s+\\w+ing\\b"), ("a future time", "\\b(next|tomorrow|on (saturday|sunday|friday)|this weekend|at the weekend|tonight)\\b")],
              "I'm visiting my grandparents next Saturday.", words=5, sent=(1, 1), o="O3"),
            W("Q29 (6 marks). Write a reflective letter to Professor Quill about your journey through the Future City (70–90 words). Say what you have learned, one special moment, and your plans for next year.",
              [("Content: what you have learned", "\\b(learned|learnt|learn|better at|improved)\\b"), ("Content: a special moment and a plan", "\\b(moment|remember|favourite|best)\\b"),
               ("Organisation: Dear … and an ending", "\\bdear\\b"), ("Organisation: clear order (First, Also, Finally / Next year)", "\\b(first|also|finally|next year|in the future)\\b"),
               ("Language: present perfect (+ for / since)", "\\b(have|has|['’]ve)\\s+\\w+(ed|en|wn|ne|un)\\b"), ("Language: past simple for the moment and present tenses for plans", "\\b(was|were|\\w+ed)\\b.*\\b(am|are|is|['’]m)\\s+\\w+ing\\b|\\b(am|are|is|['’]m)\\s+\\w+ing\\b")],
              "Dear Professor Quill,\nI have travelled through the Future City since September and I have learned so much. I have become better at writing stories, and I have read twelve books. My favourite moment was the night we found the clue in the lighthouse. I was terrified, but Leo held the torch. Next year I'm starting a new school and I'm joining the art club. Thank you for the treasure hunt!\nBest wishes,\nNoor",
              words=60, sent=(5, 10), o="O6")]


TESTS = {9: (paper((T69, LA1), (T71, LA2), TXA, RA, GA, WS()), paper((T69, LB1), (T71, LB2), TXB, RB, GB, WS()))}
