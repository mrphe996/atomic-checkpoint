# -*- coding: utf-8 -*-
"""Camday ESL Stage 5: typed practice in rounds and four-section Unit Tests, built from each lesson's own lines (stage5_uNN.py)
so the practice always matches the lesson. Grammar items g[0..4] go to practice; g[5..6] are kept for the Unit Test.
Per lesson: 10 typed grammar tasks (fill the gap, fix the mistake), 6 typed words, 3 typed sentences, 5 reading + 3 true/false choices.
Listening: licensed Global English 5 recordings (two per unit, sealed, for signed-in learners only) in Units 1–4, 6, 7 and 9, and Camday recordings
read by Comet in Units 5 and 8 (bank5_listen.py); every question is Camday's own."""
import importlib, random
from ekit import MC, parse
from bank6 import F, W, A, P, LIS, REA, USE, WRI
from bank5_tests import R
from bank3 import gap, fix, whole, word, order, read, tf, CLEAN, LQ

UNITS = [importlib.import_module(f"stage5_u{n:02d}").UNIT for n in range(1, 10)]
LESSONS = {n: parse(u[3]) for n, u in enumerate(UNITS, 1)}


# ------------------------------------------------------------------ the licensed recordings (cup:ge5/trackNN; sealed, served to signed-in learners only)
def T(n, title, set_, pics): return {"title": f"Track {n:02d} · {title}", "set": set_, "audio": f"cup:ge5/track{n:02d}", "lines": [], "pics": [{"e": e, "t": t} for e, t in pics]}
TR = {13: T(13, "Three interviews", "Three children answer questions about themselves.", [("@violin", "hobbies"), ("@interview", "an interview")]),
      3: T(3, "All about Santiago", "A boy from Argentina talks about himself.", [("@dog", "his pets"), ("@goal", "sport")]),
      9: T(9, "A day in bed", "A child describes one day of being ill.", [("@nurse", "feeling ill"), ("@water", "water")]),
      10: T(10, "Eating well", "A pupil gives a talk about healthy food.", [("@balanceddiet", "a balanced diet"), ("@protein", "protein")]),
      59: T(59, "My city, then and now", "A boy compares his city a hundred years ago and today.", [("@bicycle", "bicycles"), ("@apartmentblock", "apartments")]),
      15: T(15, "Two photos of a city", "A speaker compares an old photo and a new photo of London.", [("@doubledecker", "a bus"), ("@trafficlight", "traffic lights")]),
      20: T(20, "Two festivals", "A description of a festival in India and a festival in Egypt.", [("@lantern", "lights"), ("@egg", "festival food")]),
      21: T(21, "Coming of age", "Three girls talk about a special birthday in their country.", [("@cake", "a birthday cake"), ("@dress", "special clothes")]),
      34: T(34, "Something in the trees", "A speaker tells a true story about a camping trip.", [("@campsite", "camping"), ("@bear", "a wild animal")]),
      33: T(33, "Two stories with a lesson", "Listen to two short stories. Each one teaches a lesson.", [("@sheep", "sheep"), ("@turtle", "turtles")]),
      50: T(50, "A museum tour", "A guide shows visitors objects from Ancient Rome and Egypt.", [("@museum", "a museum"), ("@pharaoh", "Ancient Egypt")]),
      40: T(40, "Life in Ancient Rome", "A pupil gives a talk about everyday life in Ancient Rome.", [("@market", "the city"), ("@temple", "Rome")]),
      51: T(51, "Seven animals, seven homes", "Short descriptions of animals and their habitats.", [("@snake", "a snake"), ("@desert", "the desert")]),
      70: T(70, "My pet hamster", "A boy explains how he looks after his hamster.", [("@hamster", "a hamster"), ("@cage", "a cage")])}

LISTEN = {
    "1.1": [LQ("Listen. Pang quite likes skating, but she prefers playing the ___.", "violin", "It has strings and you play it with a bow.", "I prefer playing the violin.", TR[13], "O1"),
            MC("Listen again. What is Pang like?", "shy", ["outgoing", "lazy"], o="O1", skill="Listening", listen=TR[13], reason="I'm really shy, though."),
            LQ("Listen again. Which country is Maria from? Type the country.", "Mexico", "It is in North America, south of the USA.", "I am from Mexico.", TR[13], "O1"),
            MC("Listen again. What is Brad crazy about?", "surfing", ["skating", "basketball"], o="O1", skill="Listening", listen=TR[13], reason="I'm crazy about surfing.")],
    "1.3": [LQ("Listen. Which country is Santiago from? Type the country.", "Argentina", "It is in South America.", "I'm from Argentina.", TR[3], "O3"),
            LQ("Listen again. How many pets has Santiago got? Type a number.", "two|2", "a hamster and a dog", "I've got two pets.", TR[3], "O3"),
            MC("Listen again. What does Santiago hate?", "a messy bedroom", ["playing football", "his cousin"], o="O3", skill="Listening", listen=TR[3], reason="I hate it if my bedroom gets messy."),
            MC("Listen again. What does his family say about him?", "He is bad-tempered in the morning.", ["He is very lazy.", "He talks too much."], o="O3", skill="Listening", listen=TR[3], reason="I am very bad-tempered when I get up in the morning.")],
    "2.1": [LQ("Listen. What was the child's temperature in the evening? ___ degrees. Type the number.", "thirty-seven|thirty seven|37", "It was normal.", "it was normal: thirty-seven degrees", TR[9], "O1"),
            MC("Listen again. When did Mum call the doctor?", "at eleven in the morning", ["at seven in the morning", "at two in the afternoon"], o="O1", skill="Listening", listen=TR[9], reason="At eleven a.m., Mum called the doctor."),
            LQ("Listen again. The doctor said the child should drink a lot of ___.", "water", "a clear drink", "I should drink a lot of water", TR[9], "O1"),
            MC("Listen again. How did the child feel at the end?", "a bit better", ["much worse", "very hungry"], o="O1", skill="Listening", listen=TR[9], reason="Then I started to feel a bit better.")],
    "2.2": [MC("Listen. Why should we eat fruit and vegetables every day?", "They give us vitamins and minerals.", ["They give us calcium.", "They are sweet."], o="O2", skill="Listening", listen=TR[10], reason="They give us vitamins and minerals."),
            LQ("Listen again. What do carbohydrates give us? Type one word.", "energy", "You need it to run and play.", "carbohydrates, which give us energy", TR[10], "O2"),
            LQ("Listen again. Calcium makes our bones and ___ strong.", "teeth", "You brush them every day.", "this makes our bones and teeth strong", TR[10], "O2"),
            MC("Listen again. What does the speaker have for dessert?", "a yoghurt and a piece of fruit", ["chocolate cake", "ice cream"], o="O2", skill="Listening", listen=TR[10], reason="For dessert I have a yoghurt and a piece of fruit.")],
    "3.1": [LQ("Listen. Which city does the speaker live in? Type the city.", "Beijing", "the capital of China", "I live in Beijing.", TR[59], "O1"),
            MC("Listen again. Where did families live a hundred years ago?", "around a courtyard", ["in tall towers", "on boats"], o="O1", skill="Listening", listen=TR[59], reason="Entire families lived together around a courtyard."),
            LQ("Listen again. A hundred years ago, people walked or rode their ___ to get around.", "bicycles|bikes", "They have two wheels.", "People walked or rode their bicycles.", TR[59], "O1"),
            MC("Listen again. Why does the speaker think people should ride bikes more?", "The air in the city is very polluted.", ["Cars are too slow.", "Bikes are cheaper."], o="O1", skill="Listening", listen=TR[59], reason="We should ride our bikes more because the air in the city is very polluted.")],
    "3.3": [LQ("Listen. Which city is the speaker talking about? Type the city.", "London", "the capital of the United Kingdom", "I'm going to talk about my city, London.", TR[15], "O3"),
            LQ("Listen again. What year is the old photo from? Type the year.", "1910|nineteen ten", "more than a hundred years ago", "a photo from the year nineteen ten", TR[15], "O3"),
            MC("Listen again. What is special about the old bus?", "The top deck has no roof.", ["It has three floors.", "It has no wheels."], o="O3", skill="Listening", listen=TR[15], reason="The top deck has no roof."),
            LQ("Listen again. What colour are the big taxis in the new photo?", "black", "the colour of the night", "some big black taxis", TR[15], "O3")],
    "4.1": [LQ("Listen. Diwali is the festival of ___.", "light|lights", "the opposite of dark", "It is the Hindu festival of light.", TR[20], "O1"),
            LQ("Listen again. How many days does Diwali last? Type a number.", "five|5", "more than four, fewer than six", "It lasts for five days.", TR[20], "O1"),
            LQ("Listen again. In which country is the spring festival celebrated? Type the country.", "Egypt", "The pyramids are there.", "at the beginning of spring in Egypt", TR[20], "O1"),
            MC("Listen again. What food do people take to the parks?", "coloured eggs and onions", ["round cakes", "noodle soup"], o="O1", skill="Listening", listen=TR[20], reason="salted fish, coloured eggs and onions")],
    "4.3": [LQ("Listen. How old is the Mexican girl at her special celebration? Type a number.", "fifteen|15", "ten plus five", "when I am fifteen years old", TR[21], "O3"),
            MC("Listen again. What will she wear on her head?", "a tiara", ["a hat", "a flower"], o="O3", skill="Listening", listen=TR[21], reason="a beautiful dress and a tiara"),
            LQ("Listen again. The English speaker will probably have a party in the ___.", "garden", "a place with grass and flowers", "I'll probably have a party in the garden.", TR[21], "O3"),
            LQ("Listen again. On her special day in Japan, the girl will receive her first ___.", "kimono", "a traditional Japanese dress", "I'll receive my first kimono.", TR[21], "O3")],
    "6.3": [LQ("Listen. How old was the speaker on the camping trip? Type a number.", "seven|7", "one more than six", "When I was seven, I went camping.", TR[34], "O3"),
            MC("Listen again. What did they hear in the trees?", "a strange noise", ["a loud song", "a phone"], o="O3", skill="Listening", listen=TR[34], reason="we heard a strange noise in the trees"),
            LQ("Listen again. Who was the speaker walking with? Type one word.", "dad|father", "a parent", "I was walking in the mountains with my dad", TR[34], "O3"),
            MC("Listen again. What did the creature do?", "It ran off into the forest.", ["It followed them.", "It climbed a tree."], o="O3", skill="Listening", listen=TR[34], reason="the creature ran off into the forest")],
    "6.4": [LQ("Listen to the first story. Which animals did the boy look after? Type one word.", "sheep", "They give us wool.", "a young shepherd boy who looked after his sheep", TR[33], "O4"),
            LQ("Listen again. What did the boy shout? Type one word.", "wolf", "a wild animal like a big dog", "shouting, 'Wolf! Wolf!'", TR[33], "O4"),
            MC("Listen again. Why didn't the villagers come the last time?", "They thought he was not telling the truth.", ["They were asleep.", "They were afraid of the wolf."], o="O4", skill="Listening", listen=TR[33], reason="They thought the boy wasn't telling the truth again."),
            MC("Listen again. What is the lesson of the first story?", "People do not believe a liar.", ["Wolves are friendly.", "Sheep are clever."], o="O4", skill="Listening", listen=TR[33], reason="A liar will not be believed, even when he speaks the truth.")],
    "7.1": [MC("Listen. Where are the visitors?", "in a museum", ["in a school", "at a market"], o="O1", skill="Listening", listen=TR[50], reason="the ancient civilisation part of the museum"),
            LQ("Listen again. What did a Roman aqueduct carry into the cities? Fresh ___.", "water", "You drink it.", "how fresh water was transported into the big cities", TR[50], "O1"),
            LQ("Listen again. The Romans loved chariot ___.", "races|racing", "competitions to see who is fastest", "Romans loved chariot races", TR[50], "O1"),
            MC("Listen again. What are hieroglyphics?", "pictures used for writing", ["Roman clothes", "stone buildings"], o="O1", skill="Listening", listen=TR[50], reason="Egyptians used these pictures to represent objects, actions and sounds.")],
    "7.3": [MC("Listen. Where did most people live in Ancient Rome?", "in apartment buildings", ["in big, beautiful homes", "on farms"], o="O3", skill="Listening", listen=TR[40], reason="Most people lived in apartment buildings in noisy, narrow streets."),
            LQ("Listen again. The Romans didn't like togas because they were difficult to wear and ___.", "cold", "the opposite of warm", "they were difficult to wear, and they were cold", TR[40], "O3"),
            LQ("Listen again. Roman boys wore a tunic down to their ___.", "knees", "the middle of your legs", "Roman boys wore a tunic down to their knees.", TR[40], "O3"),
            MC("Listen again. Which strange things did the Romans eat?", "mice and snails", ["frogs and spiders", "grass and leaves"], o="O3", skill="Listening", listen=TR[40], reason="such as mice and snails")],
    "9.1": [LQ("Listen. Where does the horned viper live? In the Sahara ___.", "desert", "a very dry place with sand", "It lives in the Sahara desert in Africa.", TR[51], "O1"),
            MC("Listen again. What does the stick insect look like?", "twigs and branches", ["a flower", "a stone"], o="O1", skill="Listening", listen=TR[51], reason="It looks like the twigs and branches of the trees it lives on."),
            LQ("Listen again. The elephant seal has a lot of ___ on its body to keep it warm.", "fat", "the opposite of thin", "a lot of fat on its body to help to keep it warm", TR[51], "O1"),
            MC("Listen again. Why is the clownfish called a clownfish?", "It is colourful and active.", ["It is very big.", "It lives in a circus."], o="O1", skill="Listening", listen=TR[51], reason="because it's very colourful and active")],
    "9.5": [LQ("Listen. What is the hamster's name? Type the name.", "Cheeks", "the sides of your face", "my pet hamster, Cheeks", TR[70], "O5"),
            LQ("Listen again. How often does the boy fill the bowl with food? ___ a day.", "twice|two times", "two times", "I fill his bowl with food twice a day", TR[70], "O5"),
            MC("Listen again. What is in the cage for exercise?", "a wheel", ["a ball", "a swing"], o="O5", skill="Listening", listen=TR[70], reason="buy an exercise wheel for their cage"),
            LQ("Listen again. How often does he clean the cage? Once a ___.", "week", "seven days", "I clean out Cheeks's cage once a week.", TR[70], "O5")]}

TRACKS = {1: (13, 3), 2: (9, 10), 3: (15, 59), 4: (20, 21), 6: (34, 33), 7: (50, 40), 9: (51, 70)}
# Unit Test Listening: the same two recordings as the lessons, with different questions (A uses the first, B the second)
TQ = {1: ([("How old is Pang? Type a number.", "eleven|11"), ("Pang's sister is more ___ than Pang. Type one word.", "confident"),
           ("Where does Maria play basketball? In the local ___. Type one word.", "park"), ("What is the name of Brad's little brother? Type the name.", "Tom")],
          [("How old is Santiago? Type a number.", "eleven|11"), ("Which city does he live in? Buenos ___. Type one word.", "Aires"),
           ("Santiago is patient, especially with his little ___. Type one word.", "brother"), ("When is Santiago bad-tempered? In the ___. Type one word.", "morning")]),
      2: ([("When did the child start to feel ill? In the ___. Type one word.", "evening"), ("What was the highest temperature? Type the number.", "39.5|thirty-nine point five|thirty nine point five"),
           ("The doctor said the child should get some ___. Type one word.", "rest"), ("The child should have plenty of fresh ___ in the room. Type one word.", "air")],
          [("Fruit is a better snack than chocolate, sweets and ___. Type one word.", "cakes|cake"), ("Name one dairy product in the talk. Type one word.", "milk|yoghurt|yogurt|cheese"),
           ("Meat, fish and eggs have a lot of ___. Type one word.", "protein"), ("What does the speaker's lunch start with? Vegetable ___. Type one word.", "soup")]),
      3: ([("How many photos does the speaker show? Type a number.", "two|2"), ("Passengers climbed spiral ___ to the top deck. Type one word.", "stairs"),
           ("Which kind of station is in the new photo? An ___ station. Type one word.", "underground"), ("Traffic ___ make it easier to control the traffic. Type one word.", "lights")],
          [("How many years ago was the city very different? One ___ years. Type one word.", "hundred"), ("The old houses didn't have proper kitchens, bathrooms or ___. Type one word.", "toilets"),
           ("Today many families live in high-rise apartment ___. Type one word.", "blocks"), ("Name one machine in the speaker's apartment. Type one word.", "fridge|microwave|dishwasher|television|TV")]),
      4: ([("Diwali is between mid-October and mid-___. Type the month.", "November"), ("People light lots of oil ___. Type one word.", "lamps"),
           ("The Egyptian festival is at the beginning of ___. Type the season.", "spring"), ("How long does the Egyptian festival last? ___ day. Type a number.", "one|1")],
          [("The tiara is a ___ from the girl's family. Type one word.", "present|gift"), ("Who will make the birthday cake in England? Her ___. Type one word.", "mum|mother|mom"),
           ("In Japan, the special day is the second Monday of ___. Type the month.", "January"), ("Name one food the Japanese girl will eat in the restaurant. Type one word.", "sushi|noodles|rice")]),
      6: ([("The family drove from Florida to ___. Type the name.", "Georgia"), ("Name one thing the family did on the trip. Type one word.", "hiking|fishing|biking|camping"),
           ("They saw something behind a ___. Type one word.", "tree"), ("The speaker tried to get a ___, but it was too late. Type one word.", "camera")],
          [("In the second story, what was the man doing when the wave hit his boat? Type one word.", "fishing"), ("Which animals helped him? Type one word.", "turtles|turtle"),
           ("The turtles had come from the Indian ___. Type one word.", "Ocean"), ("Where did the turtles lay their eggs? In holes in the ___. Type one word.", "sand")]),
      7: ([("The model of the aqueduct is on the ___. Type left or right.", "left"), ("What did all Roman men wear? A ___. Type one word.", "tunic"),
           ("A toga was worn around the body and over one ___. Type one word.", "arm"), ("A sphinx was built to guard a ___. Type one word.", "tomb")],
          [("Rich people lived in big, beautiful ___. Type one word.", "homes|houses"), ("People who lived in the country were usually ___. Type one word.", "farmers"),
           ("How often did Romans usually visit the public baths? Once a ___. Type one word.", "day"), ("About how many public baths were there? Type the number.", "900|nine hundred")]),
      9: ([("The horned viper likes to bury itself in the ___. Type one word.", "sand"), ("The stick insect keeps very still during the ___. Type one word.", "day"),
           ("The dwarf frog lives in rivers and ponds in ___. Type the continent.", "Africa"), ("The golden eagle makes its nest high up in the mountain ___. Type one word.", "rocks|rock")],
          [("What is the hamster's favourite food? Seeds and ___. Type one word.", "grains|grain"), ("The hamster must always have fresh ___ in its bottle. Type one word.", "water"),
           ("Cheeks has a ladder because he is a great ___. Type one word.", "climber"), ("A hamster's ___ never stop growing. Type one word.", "teeth")])}
TLIS = {n: ((TR[a], TR[b]), [(p, ans, TR[a]) for p, ans in TQ[n][0]], [(p, ans, TR[b]) for p, ans in TQ[n][1]]) for n, (a, b) in TRACKS.items()}

# Units 5 and 8: Camday recordings read by Comet (bank5_listen.py). Track A: practice in lesson x.2 and paper A; track B: lesson x.5 and paper B.
from bank5_listen import L as OWN
OWNT = {}
for _n, _v in OWN.items():
    for _k, (_t, _set, _pics, _txt, _prac, _test) in _v.items():
        OWNT[(_n, _k)] = {"title": f"Comet · {_t}", "set": _set, "audio": f"media/practice/s25/listen-u{_n:02d}-{_k.lower()}.mp3", "lines": [], "pics": [{"e": e, "t": t} for e, t in _pics]}
        LISTEN[f"{_n}.{2 if _k == 'A' else 5}"] = [LQ(("Listen. " if i == 0 else "Listen again. ") + p, a, "Listen to the recording again.", w, OWNT[(_n, _k)], f"O{2 if _k == 'A' else 5}") for i, (p, a, w) in enumerate(_prac)]
for _n in OWN: TLIS[_n] = ((OWNT[(_n, "A")], OWNT[(_n, "B")]), [(p, a, OWNT[(_n, "A")]) for p, a, _ in OWN[_n]["A"][5]], [(p, a, OWNT[(_n, "B")]) for p, a, _ in OWN[_n]["B"][5]])

BANK, BANK_KEEP_WRITING = {}, {}
for n, Ls in LESSONS.items():
    for L in Ls:
        lid, o = L["id"], "O" + L["id"].split(".")[1]; rng = random.Random("s5" + lid)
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


def paper5(n, which):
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


TESTS = {n: (paper5(n, "A"), paper5(n, "B")) for n in LESSONS}
