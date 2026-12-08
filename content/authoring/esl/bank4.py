# -*- coding: utf-8 -*-
"""Camday ESL Stage 4: typed practice in rounds and four-section Unit Tests, built from each lesson's own lines (stage4_uNN.py)
so the practice always matches the lesson. Grammar items g[0..4] go to practice; g[5..6] are kept for the Unit Test.
Per lesson: 10 typed grammar tasks (fill the gap, fix the mistake), 6 typed words, 3 typed sentences, 5 reading + 3 true/false choices.
Listening: the licensed Global English 4 recordings (two tracks per unit, sealed, for signed-in learners only); the questions are Camday's own."""
import importlib, random
from ekit import MC, parse
from bank6 import F, W, A, P, LIS, REA, USE, WRI
from bank4_tests import R
from bank3 import gap, fix, whole, word, order, read, tf, CLEAN, LQ

UNITS = [importlib.import_module(f"stage4_u{n:02d}").UNIT for n in range(1, 10)]
LESSONS = {n: parse(u[3]) for n, u in enumerate(UNITS, 1)}


# ------------------------------------------------------------------ the licensed recordings (cup:ge4/trackNN; sealed, served to signed-in learners only)
def T(n, title, set_, pics): return {"title": f"Track {n:02d} · {title}", "set": set_, "audio": f"cup:ge4/track{n:02d}", "lines": [], "pics": [{"e": e, "t": t} for e, t in pics]}
TR = {1: T(1, "Special families", "Four children talk about what makes their families special.", [("@violin", "music"), ("@cow", "a farm")]),
      3: T(3, "School helpers", "Three people talk about their jobs at a school.", [("@gate", "the school gates"), ("@chef", "the kitchen")]),
      6: T(6, "Amazing places", "Facts about a river, three deserts and two volcanoes.", [("@desert", "deserts"), ("@volcano", "volcanoes")]),
      9: T(9, "Lights in the sky", "A girl describes a special night with her family in Iceland.", [("@sky", "the night sky"), ("@star", "lights")]),
      12: T(12, "Places to live", "Children talk about six different homes.", [("@house", "a house"), ("@apartmentblock", "an apartment")]),
      14: T(14, "An eco-house", "A description of a house built into the ground.", [("@solarpanel", "solar panels"), ("@recycle", "recycled things")]),
      18: T(18, "Breakfast time", "Three children from Brazil, Turkey and Viet Nam talk about breakfast.", [("@bread", "bread"), ("@noodles", "noodle soup")]),
      19: T(19, "From bean to bar", "How chocolate is grown and made.", [("@bean", "cacao beans"), ("@factory", "a factory")]),
      28: T(28, "How to draw a superhero", "Instructions for drawing a cartoon hero.", [("@pencil", "a pencil"), ("@hero", "a hero")]),
      30: T(30, "A shape on the road", "Two brothers see something big near their campsite.", [("@campsite", "a campsite"), ("@bear", "a wild animal")]),
      36: T(36, "Going to school", "Five children describe how they get to school.", [("@motorbike", "a motorbike"), ("@tram", "a tram")]),
      37: T(37, "Safe on the road", "Children talk about how they stay safe near roads.", [("@helmet", "a helmet"), ("@trafficlight", "roads")]),
      41: T(41, "Storm report", "A reporter describes the weather on the coast of Australia.", [("@windy", "strong wind"), ("@sea", "the sea")]),
      42: T(42, "Fact file: Australia", "Facts and numbers about Australia.", [("@kangaroo", "Australia"), ("@desert", "the desert")]),
      46: T(46, "Our changing planet", "Facts about pollution and the sea.", [("@pollution", "pollution"), ("@sea", "the sea")]),
      47: T(47, "Plastic in the ocean", "The good and bad sides of plastic.", [("@plastic", "plastic"), ("@bag", "bags")]),
      52: T(52, "The holiday challenge", "A teacher explains the class holiday challenge.", [("@climb", "something new"), ("@cake", "baking")]),
      55: T(55, "Packing for camp", "Two friends decide what to take to camp.", [("@backpack", "one backpack"), ("@torch", "a torch")])}

LISTEN = {
    "1.1": [LQ("Listen. Family A plays music together. Which instrument does the girl play?", "violin|the violin", "It has strings and you play it with a bow.", "I play the violin.", TR[1], "O1"),
            LQ("Listen again. Family B loves sport. Which sport are the girl and her sister keen on?", "tennis", "You play it with a racket.", "My sister and I are keen on tennis.", TR[1], "O1"),
            MC("Listen again. What did girl C get for her birthday?", "a mobile phone", ["a guitar", "a bike"], o="O1", skill="Listening", listen=TR[1], reason="I got a mobile phone for my birthday."),
            LQ("Listen again. Family D lives on a farm. When does the child help with the animals? At the ___.", "weekends|weekend", "Saturday and Sunday", "I help at the weekends.", TR[1], "O1")],
    "1.3": [MC("Listen. What does the first helper do early in the morning?", "opens the school gates", ["cooks lunch", "teaches sport"], o="O3", skill="Listening", listen=TR[3], reason="I always get up very early in the morning to open the school gates."),
            LQ("Listen again. How does the second helper get to school? By ___.", "bike|bicycle", "It has two wheels.", "it only takes me ten minutes to ride my bike to school", TR[3], "O3"),
            LQ("Listen again. What does the second helper teach? Type one word.", "sport|sports|PE", "football, running, swimming …", "I teach the children how to play all kinds of different sports.", TR[3], "O3"),
            MC("Listen again. What is the worst part of the cook's job?", "washing the pans and dishes", ["cutting vegetables", "talking to children"], o="O3", skill="Listening", listen=TR[3], reason="The worst part of my job is washing up all the pans and dishes.")],
    "2.1": [LQ("Listen. Which river is the longest in the world? The ___.", "Nile", "It is in Africa.", "The River Nile is the longest river in the world.", TR[6], "O1"),
            MC("Listen again. What is special about the Amazon?", "It is the widest river.", ["It is the longest river.", "It is the coldest river."], o="O1", skill="Listening", listen=TR[6], reason="But the Amazon is the widest."),
            LQ("Listen again. Which desert is the hottest and driest? The ___.", "Sahara", "It is the biggest desert in Africa.", "The Sahara is hotter and drier than the Namib and Kalahari.", TR[6], "O1"),
            MC("Listen again. Which volcano is bigger?", "Mauna Loa", ["Kilauea", "They are the same size."], o="O1", skill="Listening", listen=TR[6], reason="Mauna Loa is much bigger than Kilauea.")],
    "2.3": [LQ("Listen. Which country is the family in? Type the country.", "Iceland", "It is in the far north.", "Here we are in Iceland.", TR[9], "O3"),
            MC("Listen again. What time is it?", "nearly midnight", ["early morning", "lunchtime"], o="O3", skill="Listening", listen=TR[9], reason="It is very late. Nearly midnight."),
            LQ("Listen again. What colour are the first lights? Type one word.", "green", "the colour of grass", "I can see bright green lights rising in the sky.", TR[9], "O3"),
            LQ("Listen again. What is Ben doing? He is jumping ___ and down.", "up", "the opposite of down", "Ben's jumping up and down.", TR[9], "O3")],
    "3.1": [MC("Listen. The first house has only one floor. Where are the bedrooms?", "on the same floor as the kitchen", ["upstairs", "in the garden"], o="O1", skill="Listening", listen=TR[12], reason="The bedrooms are on the same floor as the kitchen."),
            LQ("Listen again. The second home is round. What is it called? A ___.", "yurt", "a traditional home in Central Asia", "It's a yurt. It's a traditional home in Central Asia.", TR[12], "O1"),
            LQ("Listen again. What is on the roof of the third house? Solar ___.", "panels", "They use energy from the sun.", "There are solar panels.", TR[12], "O1"),
            MC("Listen again. Why doesn't the child like the house next to the water?", "Her little brother can't swim.", ["It is too small.", "It has no garden."], o="O1", skill="Listening", listen=TR[12], reason="My little brother can't swim.")],
    "3.2": [MC("Listen. Where is the eco-house built?", "into the ground", ["on a lake", "in a tree"], o="O2", skill="Listening", listen=TR[14], reason="This earth shelter house is built into the ground."),
            LQ("Listen again. What did they use to make the roof? Type one word.", "wood", "It comes from trees.", "They used wood to make the roof.", TR[14], "O2"),
            MC("Listen again. Why does the house have big windows?", "to let in natural light", ["to see the sea", "to keep it cool"], o="O2", skill="Listening", listen=TR[14], reason="big windows to let in natural light"),
            LQ("Listen again. What do they collect in the large tub outside? Type one word.", "water|rainwater|rain", "It falls from the clouds.", "a large tub to collect water when it rains", TR[14], "O2")],
    "4.1": [LQ("Listen. Lucas is from ___. Type the country.", "Brazil", "a big country in South America", "My name's Lucas and I'm from Brazil.", TR[18], "O1"),
            MC("Listen again. What does Lucas's favourite breakfast look like?", "a type of sweet bread", ["a bowl of soup", "a fried egg"], o="O1", skill="Listening", listen=TR[18], reason="It's a type of sweet bread."),
            LQ("Listen again. What is Nahir's favourite food? Type one word.", "cheese", "It is made from milk.", "My favourite food is cheese.", TR[18], "O1"),
            MC("Listen again. What does the boy from Viet Nam eat for breakfast?", "pho, a noodle soup", ["rice and fish", "toast and jam"], o="O1", skill="Listening", listen=TR[18], reason="I often eat pho for breakfast. It's a type of soup that we eat with noodles.")],
    "4.2": [LQ("Listen. In what year was the first chocolate bar made? Type the number.", "1847", "It was in the 1800s.", "The first chocolate bar was invented by Joseph Fry in 1847.", TR[19], "O2"),
            MC("Listen again. How often are the beans harvested?", "twice a year", ["every week", "once every ten years"], o="O2", skill="Listening", listen=TR[19], reason="The beans are usually harvested twice a year."),
            LQ("Listen again. The containers are covered with ___ leaves. Type one word.", "banana", "a long yellow fruit", "The containers are covered with banana leaves.", TR[19], "O2"),
            MC("Listen again. Why are most chocolate factories in cooler countries?", "Making chocolate is difficult in hot countries.", ["Cooler countries have more cacao trees.", "The beans grow there."], o="O2", skill="Listening", listen=TR[19], reason="Making the chocolate is difficult in hot countries.")],
    "5.2": [MC("Listen. What do you draw first?", "a stick person with a circle for a head", ["the cape", "the face"], o="O2", skill="Listening", listen=TR[28], reason="Draw a simple stick person with a circle for a head."),
            LQ("Listen again. Don't press too hard on your ___.", "pencil", "you draw with it", "Don't press too hard on your pencil.", TR[28], "O2"),
            MC("Listen again. Why should you use a light pencil line?", "so you can rub out the guidelines later", ["so the picture is dark", "so you can draw faster"], o="O2", skill="Listening", listen=TR[28], reason="Then you can rub out the guidelines later."),
            LQ("Listen again. At the end, rub out the guidelines and add some ___.", "colour|color", "red, blue, green …", "Rub out the guidelines and add some colour.", TR[28], "O2")],
    "5.3": [MC("Listen. When did the brothers see the shape?", "one evening", ["one morning", "at lunchtime"], o="O3", skill="Listening", listen=TR[30], reason="One evening, my big brother Jack and I were walking back to the campsite."),
            LQ("Listen again. What colour was the shape on the road? Type one word.", "black", "the colour of the night", "a strange black shape on the road", TR[30], "O3"),
            LQ("Listen again. What was the shape? A ___.", "bear", "a big wild animal with thick fur", "Tom, it's a bear!", TR[30], "O3"),
            MC("Listen again. Where did the brothers hide?", "behind a bush", ["in the tent", "in the car"], o="O3", skill="Listening", listen=TR[30], reason="Get behind that bush.")],
    "6.1": [LQ("Listen. The first child lives in Bangkok. How does he get to school? By ___.", "tuk-tuk|tuk tuk|tuktuk", "a small open car with three wheels", "I go to school by tuk-tuk.", TR[36], "O1"),
            MC("Listen again. Why does the girl in Spain like going by car?", "She doesn't get wet when it rains.", ["It is faster than the bus.", "She can sleep in the car."], o="O1", skill="Listening", listen=TR[36], reason="you don't get wet when it rains"),
            LQ("Listen again. In Ho Chi Minh City, the child goes to school on his dad's ___.", "motorbike|motorcycle", "a bike with an engine", "My dad takes me to school on his motorbike.", TR[36], "O1"),
            MC("Listen again. What is the problem with the tram in Hiroshima?", "It often gets very crowded.", ["It is very slow.", "It stops far from school."], o="O1", skill="Listening", listen=TR[36], reason="it often gets really crowded, and sometimes I don't get a seat")],
    "6.2": [LQ("Listen. What does the first child always wear on her bike? A ___.", "helmet", "a hard hat", "I ride my bike to school and I always wear a helmet.", TR[37], "O2"),
            MC("Listen again. Why do children wear reflective armbands?", "so drivers can see them", ["to look nice", "to keep warm"], o="O2", skill="Listening", listen=TR[37], reason="so drivers can see me clearly"),
            MC("Listen again. Why shouldn't you stand near big lorries?", "The drivers often can't see behind them.", ["They are very loud.", "They are dirty."], o="O2", skill="Listening", listen=TR[37], reason="The drivers often can't see things behind them."),
            LQ("Listen again. Mum always tells the children to wear ___ in the car.", "seatbelts|seat belts|a seatbelt", "They keep you in your seat.", "Our mum always tells us to wear seatbelts in the car.", TR[37], "O2")],
    "7.1": [LQ("Listen. The reporter is on the coast of which country? Type the country.", "Australia", "kangaroos live there", "reporting from the south-western coast of Australia", TR[41], "O1"),
            MC("Listen again. What is the wind like?", "It is getting stronger and stronger.", ["It is stopping.", "There is no wind."], o="O1", skill="Listening", listen=TR[41], reason="they're getting stronger and stronger"),
            MC("Listen again. Where are most boats now?", "in port", ["out at sea", "on the beach"], o="O1", skill="Listening", listen=TR[41], reason="Most boats and ships are now in port."),
            LQ("Listen again. Where is the reporter going now? Back to the ___.", "studio", "a room where TV programmes are made", "I'm going back to the studio.", TR[41], "O1")],
    "7.2": [MC("Listen. How many people live in Australia?", "25 million", ["5 million", "250 million"], o="O2", skill="Listening", listen=TR[42], reason="The population of Australia is 25 million."),
            LQ("Listen again. What is the main language? Type one word.", "English", "the language you are learning", "the main language is English", TR[42], "O2"),
            MC("Listen again. How much of Australia is desert?", "almost twenty per cent", ["almost half", "almost all"], o="O2", skill="Listening", listen=TR[42], reason="Almost twenty per cent of Australia is desert."),
            LQ("Listen again. How many hours does it take to fly from Brisbane to Perth? Type a number.", "five|5", "more than four, less than six", "It takes five hours to fly from Brisbane to Perth.", TR[42], "O2")],
    "8.1": [MC("Listen. What is dangerous for our environment?", "air pollution from cars and factories", ["trees and plants", "rain and snow"], o="O1", skill="Listening", listen=TR[46], reason="air pollution from cars and factories is dangerous for our environment"),
            MC("Listen again. What happens when sea levels rise?", "There is more flooding.", ["There is less rain.", "The sea gets colder."], o="O1", skill="Listening", listen=TR[46], reason="This means there will be more flooding."),
            LQ("Listen again. Which city could disappear? Type the name.", "Venice", "a city in Italy with lots of water", "cities like Venice will eventually disappear", TR[46], "O1"),
            LQ("Listen again. A person who tries to protect nature is an ___.", "environmentalist", "a long word that starts with env", "you could become an environmentalist", TR[46], "O1")],
    "8.2": [MC("Listen. What can plastic be used to make?", "bicycle helmets", ["bread", "trees"], o="O2", skill="Listening", listen=TR[47], reason="It is used to make airbags, bicycle helmets and medical products."),
            LQ("Listen again. How many tonnes of plastic go into our seas every year? About 8.8 ___.", "million", "a very big number", "8.8 million tonnes of plastic waste goes into our seas every year", TR[47], "O2"),
            MC("Listen again. What might happen by 2050?", "There will be more plastic than fish in the oceans.", ["There will be no plastic.", "The oceans will be clean."], o="O2", skill="Listening", listen=TR[47], reason="by 2050 there will be more plastic in the oceans than fish"),
            LQ("Listen again. We should use ___ bags instead of plastic bags. Type one word.", "cloth", "material for clothes", "We need to use cloth bags instead of plastic bags.", TR[47], "O2")],
    "9.1": [MC("Listen. When do the holidays start?", "next week", ["tomorrow", "next month"], o="O1", skill="Listening", listen=TR[52], reason="holidays start next week"),
            MC("Listen again. What is the big challenge?", "to try something new", ["to read ten books", "to win a race"], o="O1", skill="Listening", listen=TR[52], reason="Your big challenge is to try something new."),
            LQ("Listen again. One idea is baking a ___.", "cake", "a sweet food for birthdays", "baking a cake", TR[52], "O1"),
            MC("Listen again. Does the challenge have to be expensive?", "No, it doesn't.", ["Yes, it does.", "Only for older children."], o="O1", skill="Listening", listen=TR[52], reason="It doesn't have to be something expensive or very difficult.")],
    "9.3": [MC("Listen. How long is the camping trip?", "two days and one night", ["one week", "one day"], o="O3", skill="Listening", listen=TR[55], reason="we're camping for two days and one night"),
            MC("Listen again. Why don't they want to take jeans?", "They are too hot and slow to dry.", ["They are too expensive.", "They are too small."], o="O3", skill="Listening", listen=TR[55], reason="They're too hot … and take ages to dry"),
            LQ("Listen again. Why do they need a torch? There isn't any electric ___ at night.", "light", "you need it to see in the dark", "I don't think there is any electric light at night", TR[55], "O3"),
            LQ("Listen again. How many backpacks can they take? Type a number or a word.", "one|1", "only a single backpack", "We're only allowed to take one backpack.", TR[55], "O3")]}

TRACKS = {1: (1, 3), 2: (6, 9), 3: (12, 14), 4: (18, 19), 5: (28, 30), 6: (36, 37), 7: (41, 42), 8: (46, 47), 9: (52, 55)}
# Unit Test Listening: the same two recordings as the lessons, with different questions (A uses the first, B the second)
TQ = {1: ([("Which instrument does the boy in Family A play? Type one word.", "clarinet"), ("In Family B, who was a local champion when he was younger? Type one word.", "grandpa|grandfather|her grandpa"),
           ("Girl C's grandma wants to learn how to take ___. Type one word.", "selfies|selfie"), ("Family D has got cows, sheep and ___. Type one word.", "horses")],
          [("What time does the second helper get up? Type the time.", "seven|7|seven o'clock|7 o'clock|7:00"), ("What time do classes start? Type the time.", "nine|9|nine o'clock|9 o'clock|9:00"),
           ("On Saturday mornings, the second helper trains the school's ___ teams. Type one word.", "sports|sport"), ("Where can you always find the cook? In the ___. Type one word.", "kitchen")]),
      2: ([("How wide is the Amazon in some places? Type the number of kilometres.", "eleven|11"), ("How many species of bats live in the Amazon? Type the number.", "950|nine hundred and fifty"),
           ("Which desert is the oldest? The ___ Desert. Type one word.", "Namib"), ("How many times has Kilauea erupted since 1843? Type the number.", "33|thirty-three|thirty three")],
          [("What is the capital city of Iceland? Type the name.", "Reykjavik|Reykjavík"), ("What is the name of the little brother? Type the name.", "Ben"),
           ("What other colours can the girl see? Blue and ___. Type one word.", "purple|pink|red"), ("The lights only happen in places that are very far ___. Type one word.", "north")]),
      3: ([("The first house has only one ___. Type one word.", "floor"), ("In the middle of the yurt's roof, there is a hole for a ___. Type one word.", "chimney"),
           ("How many bedrooms does the apartment have? Type a number.", "three|3"), ("What does the last child love doing with her parents at the weekend? Type one word.", "fishing")],
          [("The eco-house is made from ___ materials. Type one word.", "recycled"), ("What are the walls made of? Stone and ___. Type one word.", "mud"),
           ("What heats the house? A wood ___. Type one word.", "burner"), ("What is on top of the roof to keep the house warm? Earth and ___. Type one word.", "grass")]),
      4: ([("Which tropical fruits does Lucas put in his smoothie? Banana or ___. Type one word.", "papaya"), ("Who prepares orange juice for Nahir? Her ___. Type one word.", "mum|mother|mom"),
           ("Which country is Nahir from? Type the country.", "Turkey|Türkiye"), ("What can people add to pho? Lemon, chilli and ___. Type one word.", "herbs")],
          [("Who invented the first chocolate bar? Joseph ___. Type the surname.", "Fry"), ("What do workers use to cut down the pods? Big ___. Type one word.", "knives|machetes"),
           ("Where are the beans roasted? In big ___. Type one word.", "ovens"), ("How many varieties of chocolate are there? Over ___. Type the number.", "500|five hundred")]),
      5: ([("Decide if your superhero is a boy or a ___. Type one word.", "girl"), ("Is your superhero wearing a ___? Type one word.", "mask"),
           ("Use the ___ to draw the arms and legs. Type one word.", "guidelines|guide lines"), ("Does your hero have a special symbol or ___? Type one word.", "logo")],
          [("Who was walking back to the campsite with Tom? His big brother ___. Type the name.", "Jack"), ("It was getting ___. Type one word.", "dark"),
           ("What did the bear do with its nose? It ___ the air. Type one word.", "sniffed"), ("The shape moved towards them and got bigger and ___. Type one word.", "bigger")]),
      6: ([("What problem is there with tuk-tuks? You breathe in the traffic ___. Type one word.", "fumes"), ("In Spain, who drives the girls to school? The parents of her best ___. Type one word.", "friend"),
           ("How does the child near Hong Kong get to school? By ___. Type one word.", "ferry|boat"), ("In which city does the child go to school by tram? Type the name.", "Hiroshima")],
          [("Where is the first child's school? On a main road in the town ___. Type one word.", "centre|center"), ("When does it get dark early? In the ___. Type one word.", "winter"),
           ("You should always use pedestrian ___ to cross busy roads. Type one word.", "crossings|crossing"), ("Who hates wearing his seatbelt? The little ___. Type one word.", "brother")]),
      7: ([("What is the weather like in the sky? There are ___ skies. Type one word.", "thunderous|stormy"), ("The sea is really ___. Type one word.", "turbulent|rough"),
           ("What are the waves doing? Crashing onto the ___. Type one word.", "shore|beach"), ("Why is the reporter going back? To shelter until the ___ passes. Type one word.", "storm")],
          [("Which people are native to Australia? The ___ people. Type one word.", "Aboriginal"), ("What is the currency of Australia? The Australian ___. Type one word.", "dollar"),
           ("How long is the Great Barrier Reef? About ___ kilometres. Type the number.", "2000|2,000|two thousand"), ("What is Uluru made of? Type one word.", "sandstone|rock|stone")]),
      8: ([("Where does the heat from the dangerous gases go? Into the ___. Type one word.", "sea|ocean"), ("The Earth's ice ___ are melting faster than usual. Type one word.", "caps"),
           ("Plastic is very dangerous for marine ___. Type one word.", "life|animals"), ("We should be more eco-friendly by ___ plastic products. Type one word.", "recycling")],
          [("Is plastic biodegradable? Type yes or no.", "no"), ("What does the sea break plastic into? Micro-___. Type one word.", "particles"),
           ("How many plastic bottles are bought every minute? One ___. Type one word.", "million"), ("Governments need to build better facilities to ___ plastic. Type one word.", "recycle")]),
      9: ([("Name one idea for a challenge: having a go on a zip ___. Type one word.", "wire"), ("Another idea is making a ___. Type one word.", "den"),
           ("The challenge should be fun and help you ___ something new. Type one word.", "learn|experience"), ("What should the children do in groups? ___ ideas. Type one word.", "brainstorm")],
          [("Who is bringing the tents? The camp ___. Type one word.", "leaders"), ("What should they wear in case it rains? A waterproof ___. Type one word.", "jacket"),
           ("Why do they take spare socks? In case their feet get ___. Type one word.", "wet"), ("What will one friend put in the backpack? Some ___ of the dog. Type one word.", "photos|pictures")])}
TLIS = {n: ((TR[a], TR[b]), [(p, ans, TR[a]) for p, ans in TQ[n][0]], [(p, ans, TR[b]) for p, ans in TQ[n][1]]) for n, (a, b) in TRACKS.items()}

BANK, BANK_KEEP_WRITING = {}, {}
for n, Ls in LESSONS.items():
    for L in Ls:
        lid, o = L["id"], "O" + L["id"].split(".")[1]; rng = random.Random("s4" + lid)
        g = L["g"][:5]
        gaps = [gap(x, o) for x in g]; fixes = [fix(x, o) for x in g if CLEAN(x[0])] or [fix(g[0], o)]
        words = [word(x, o) for x in L["W"]]; orders = [order(s, o, rng) for s in L["o"][:3]]
        reads = [read(L, q, o) for q in L["q"]]; tfs = [tf(L, t, o) for t in L["t"][:3]]
        core = (LISTEN[lid] + words[:1] + gaps[:2]) if lid in LISTEN else (words[:2] + gaps[:3] + reads[:1] + tfs[:1])   # 7 in Core, plus the kept text question
        rest = [q for q in words[:2] + gaps[:3] + reads[:1] + tfs[:1] if q not in core]
        BANK[lid] = {"r": core,
                     "p": rest + words[2:4] + gaps[3:] + fixes[:2] + orders[:2] + reads[1:4] + tfs[1:2],
                     "a": fixes[2:] + orders[2:] + reads[4:] + tfs[2:],
                     "m": words[4:] + [whole(x, o) for x in g[:4]]}
        if L["P"]: BANK_KEEP_WRITING[lid] = "a"


# ------------------------------------------------------------------ Unit Tests: A Listening · B Reading · C Use of English · D Writing (40 marks)
def rq(x, text):
    if x[0] == "mc": q = MC(x[1], x[2], [x[3], x[4]], skill=RD, reason="")
    else: q = F(x[1], x[2], "", x[3], sk=RD); q.pop("strict", None)   # reading answers forgive a small spelling slip
    q["ctx"] = text; return q


RD = "Reading"


def paper4(n, which):
    out = []
    for p, a, L in TLIS[n][1 if which == "A" else 2]:
        q = F(p, a, "", a.split("|")[0], sk="Listening"); q.pop("strict", None); q["listen"] = L; out.append(P(q, LIS, 2))
    text, qs = R[n][which]
    out += [P(rq(x, text), REA, 2) for x in qs]
    Ls = LESSONS[n]; k = 5 if which == "A" else 6
    gs = [L["g"][k] for L in Ls]
    out += [P(gap(x, "O" + L["id"].split(".")[1]), USE, 1) for x, L in zip(gs, Ls)]
    other = [L["g"][11 - k] for L in Ls]   # the other reserved item, as a fix-the-mistake task
    fx = [(x, L) for x, L in zip(other, Ls) if CLEAN(x[0])][:2]
    out += [P(fix(x, "O" + L["id"].split(".")[1]), USE, 1) for x, L in fx]
    (t1, p1, m1), (t2, p2, m2) = R[n]["W"]
    p1 = p1 + [("starts with a capital letter and ends with . or ?", "^\\s*[A-Z].*[.?!]\\s*$")]
    out += [P(W(f"(4 marks) {t1}", p1, m1, words=6, sent=(1, 2), hint="One or two sentences. Check the capital letter and the full stop."), WRI, 4, teacher=True),
            P(W(f"(8 marks) {t2}", p2, m2, words=30, sent=(4, 7), hint="Plan your sentences first. Then check capital letters, full stops and verbs."), WRI, 8, teacher=True)]
    assert sum(q["pts"] for q in out) == 40, (n, which, sum(q["pts"] for q in out))
    assert sum(q["sec"] == USE for q in out) >= 7, (n, which)
    return out


TESTS = {n: (paper4(n, "A"), paper4(n, "B")) for n in LESSONS}
