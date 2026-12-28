# -*- coding: utf-8 -*-
"""Cambridge Primary Science Stages 1 and 2, in the order of the Learner's Books (2nd edition): the same units and lessons,
with Camday's own teaching, pictures and questions. Stage 1: 6 units, 24 lessons. Stage 2: 6 units, 25 lessons.
Practice follows the Workbook's kinds of exercise (sort into groups, choose the right word, odd one out, is it right?).
Written by the Camday teaching team."""
from bookkit import *

CK = lambda f: ("check", f)
p_ = lambda q, a, w, **k: (lambda o: PIC(q, a, [(x, "") if isinstance(x, str) else x for x in w], o=o, **k))
ROWF = lambda *n: {"kind": "ctable", "rows": [[["@" + x] for x in n]], "rh": 84}   # drawings in a row
A = lambda *n: {x.split(":")[0]: "@" + x.split(":")[-1] for x in n}                    # answer pictures: "a dog:dog" or "dog"
an = lambda x: x[0].upper() + x[1:]


def pickq(items, cat, prompt, d="M"):
    """tap the one picture that belongs to the group"""
    def mk(o):
        def t(r):
            yes = [x for x in items if x[2] == cat]; no = [x for x in items if x[2] != cat]
            if not yes or len(no) < 2: return None
            a = pick(r, yes); w = r.sample(no, 2)
            return PIC(prompt, a[0], [(x[0], f"{an(x[0])} is {x[2]}.") for x in w], pics={x[0]: x[1] for x in [a] + w}, o=o, d=d, reason=f"{an(a[0])} is {cat}.")
        return t
    return mk


def groupq(items, ask="Which group does it belong to?"):
    """one picture: which group? (Workbook: draw a line to the right group)"""
    def mk(o):
        def t(r):
            x = pick(r, items); cats = list(dict.fromkeys(i[2] for i in items))
            return PIC(f"Look at {x[0]}. {ask}", x[2], [(c, f"{an(x[0])} is {x[2]}.") for c in cats if c != x[2]][:2], o=o, pic=x[1], reason=f"{an(x[0])} is {x[2]}.")
        return t
    return mk


def putq(items):
    """a child puts a picture in a group: right or not? (Workbook: cross out the wrong one)"""
    def mk(o):
        def t(r):
            x = pick(r, items); cats = list(dict.fromkeys(i[2] for i in items)); c = x[2] if r.random() < 0.5 else pick(r, [k for k in cats if k != x[2]]); nm = pick(r, NAMES); ok = c == x[2]
            return PIC(f"{nm} says: “{an(x[0])} is {c}.” Is {nm} right?", "Yes" if ok else "No", [("No" if ok else "Yes", f"{an(x[0])} is {x[2]}.")], pics=YN, o=o, d="H", pic=x[1], reason=f"{an(x[0])} is {x[2]}.")
        return t
    return mk


def oddq(items):
    def mk(o):
        def t(r):
            cats = sorted({x[2] for x in items}); c1 = pick(r, cats); same = [x for x in items if x[2] == c1]; diff = [x for x in items if x[2] != c1]
            if len(same) < 3 or not diff: return None
            s3 = r.sample(same, 3); odd = pick(r, diff)
            return PIC("Which one is the odd one out?", odd[0], [(x[0], f"{an(x[0])} belongs with the others: all three are {c1}.") for x in s3], pics={x[0]: x[1] for x in s3 + [odd]}, o=o, d="H",
                       hint="What is the same about three of them?", reason=f"Three of them are {c1}. {an(odd[0])} is {odd[2]}, so it is the odd one out.")
        return t
    return mk


def claimq(claims):
    """a child says something about the science: right or not? claims: (sentence, True/False, why)"""
    return lambda o: (lambda r: (lambda c, ok, why: say(pick(r, NAMES), c, ok, why)(o, r))(*pick(r, claims)))


def wordq(words):
    def mk(o):
        def t(r):
            w = pick(r, words); ws = r.sample([x for x in words if x[0] != w[0]], 2)
            return PIC(f"Which word means: {w[1]}?", w[0], [(x[0], f"{an(x[0])} means {x[1]}.") for x in ws], o=o, reason=f"{an(w[0])} means {w[1]}.")   # word buttons: the child reads the words
        return t
    return mk


def L(b, sid, title, objective, blocks, words, items, picks, claims, ask="Which group does it belong to?"):
    """one lesson: its blocks, word bank, the pictures to sort (name, drawing, group), a prompt for each group, and true/false sentences"""
    I = [(n, "@" + a, c) for n, a, c in items]
    T = [pickq(I, c, q) for c, q in picks] + [groupq(I, ask), wordq(words), claimq(claims)]
    deep = [oddq(I), putq(I), claimq(claims), pickq(I, picks[0][0], picks[0][1], d="H")]
    b.lesson(sid, title, objective, blocks, words, T, deep)


def stage1():
    U = []
    # ------------------------------------------------------------------ 1 Living things
    b = BUnit(1, "Living things", "Biology", "Things that are alive and things that have never been alive, the parts of a plant, and what plants need: light and water.", 1, "science")
    L(b, "1.1", "Animals and plants alive!", "Find living things and things that have never been alive.", [
        ("idea", "Alive", ["Animals and plants are **living things**. They are **alive**. Living things **grow**. They need **food** and **water**. They can have **young**."], ROWF("dog", "tree", "bird")),
        CK(p_("Which one is alive?", "a cat", ["a rock", "a car"], pics=A("a cat:cat", "a rock:rock", "a car:car"))),
        ("idea", "Never alive", ["A rock, a car and a toy do not grow. They do not need food. They have **never been alive**."], ROWF("rock", "car", "teddy")),
        ("mistake", "It moves, but is it alive?", ["A car moves, but it is **not alive**. It does not grow and it cannot have young."]),
        CK(p_("Which one has never been alive?", "a ball", ["a fish", "a flower"], pics=A("a ball:ball", "a fish:fish", "a flower:flower")))],
        [("alive", "living and growing", "@plant"), ("living thing", "an animal or a plant", "@dog"), ("grow", "get bigger", "@tree"), ("young", "the babies of a living thing", "@chick")],
        [("a dog", "dog", "alive"), ("a cat", "cat", "alive"), ("a bird", "bird", "alive"), ("a fish", "fish", "alive"), ("a tree", "tree", "alive"), ("a flower", "flower", "alive"), ("a frog", "frog", "alive"),
         ("a rock", "rock", "never alive"), ("a car", "car", "never alive"), ("a ball", "ball", "never alive"), ("a teddy", "teddy", "never alive"), ("a chair", "chair", "never alive"), ("a spoon", "spoon", "never alive")],
        [("alive", "Which one is ALIVE?"), ("never alive", "Which one has NEVER been alive?")],
        [("A tree is a living thing.", True, "A tree is a plant. Plants are alive: they grow."), ("A toy car is alive because it moves.", False, "A car moves, but it does not grow or need food. It has never been alive."),
         ("Living things grow.", True, "All living things grow."), ("A rock needs food and water.", False, "A rock is not alive. It does not need food or water.")])
    L(b, "1.2", "Parts of a plant", "Name the parts of a plant: roots, stem, leaves and flowers.", [
        ("idea", "The parts above the soil", ["A plant has parts. The **stem** holds the plant up. The **leaves** are green and flat. The **flower** is often bright."], ROWF("flowerstem", "leaf", "flower")),
        CK(p_("Which part of the plant is this?", "a leaf", ["a flower", "a root"], pic="@leaf")),
        ("idea", "The part under the soil", ["The **roots** grow down into the soil. We cannot see them. They hold the plant in the soil and take in **water**."], ROWF("root", "soil")),
        ("tip", "Seeds", ["A new plant grows from a **seed**. First a root grows down. Then a stem grows up."]),
        CK(p_("Which part of a plant grows under the soil?", "the roots", ["the flower", "the leaves"], pics=A("the roots:root", "the flower:flower", "the leaves:leaf")))],
        [("root", "the part that grows under the soil", "@root"), ("stem", "the part that holds the plant up", "@flowerstem"), ("leaf", "a flat green part of a plant", "@leaf"), ("flower", "the bright part of a plant", "@flower")],
        [("a leaf", "leaf", "a part of a plant"), ("a flower", "flower", "a part of a plant"), ("a root", "root", "a part of a plant"), ("a seed", "seed", "a part of a plant"),
         ("a wheel", "car", "not a part of a plant"), ("a wing", "bird", "not a part of a plant"), ("a tail", "dog", "not a part of a plant"), ("a fin", "fish", "not a part of a plant")],
        [("a part of a plant", "Which one is a part of a PLANT?"), ("not a part of a plant", "Which one is NOT a part of a plant?")],
        [("The roots grow under the soil.", True, "Roots grow down into the soil."), ("The leaves grow under the soil.", False, "Leaves grow above the soil, on the stem."),
         ("The stem holds the plant up.", True, "The stem holds up the leaves and flowers."), ("Roots take in water.", True, "Roots take in water from the soil.")])
    L(b, "1.3", "Plants and light", "Find out that plants need light to grow well.", [
        ("idea", "Plants need light", ["Plants need **light** to grow well. In the light, a plant is **green** and strong."], ROWF("sun", "potplant")),
        CK(p_("What does a plant need to grow well?", "light", ["a toy", "a shoe"], pics=A("light:sun", "a toy:teddy", "a shoe:shoes"))),
        ("idea", "In the dark", ["In the dark, a plant grows **thin** and **yellow**. It is not healthy. Plants get their light from the **Sun**."], {"kind": "scene", "h": 150, "boxes": [[20, 4, 190, 142, "rgb(37,50,90)"], [270, 4, 190, 142, "rgb(208,235,255)"], [91.4, 121.2, 47.1, 24.8, "rgb(201,138,43)"], [326.4, 121.2, 47.1, 24.8, "rgb(201,138,43)"]], "ovals": [[92.7, 43.1, 13.6, 6.8, "rgb(227,194,60)"], [137.3, 43.1, 13.6, 6.8, "rgb(227,194,60)"], [92.7, 66.6, 13.6, 6.8, "rgb(227,194,60)"], [137.3, 66.6, 13.6, 6.8, "rgb(227,194,60)"], [115.0, 30.7, 6.2, 9.9, "rgb(227,194,60)"], [327.7, 61.7, 13.6, 6.8, "rgb(47,158,68)"], [372.3, 61.7, 13.6, 6.8, "rgb(47,158,68)"], [327.7, 85.2, 13.6, 6.8, "rgb(47,158,68)"], [372.3, 85.2, 13.6, 6.8, "rgb(47,158,68)"], [350.0, 49.3, 6.2, 9.9, "rgb(47,158,68)"]], "lines": [[115.0, 121.2, 115.0, 34.4, "rgb(227,194,60)", 3.1], [115.0, 51.8, 102.6, 46.8, "rgb(227,194,60)", 3.1], [115.0, 51.8, 127.4, 46.8, "rgb(227,194,60)", 3.1], [115.0, 75.3, 102.6, 70.4, "rgb(227,194,60)", 3.1], [115.0, 75.3, 127.4, 70.4, "rgb(227,194,60)", 3.1], [350.0, 121.2, 350.0, 53.0, "rgb(47,158,68)", 5.0], [350.0, 70.4, 337.6, 65.4, "rgb(47,158,68)", 3.1], [350.0, 70.4, 362.4, 65.4, "rgb(47,158,68)", 3.1], [350.0, 93.9, 337.6, 89.0, "rgb(47,158,68)", 3.1], [350.0, 93.9, 362.4, 89.0, "rgb(47,158,68)", 3.1]], "art": [["@sun", 432, 32, 48]]}),
        ("tip", "A fair test", ["To find out, put one plant in the light and one in the dark. Say what you think will happen. That is a **prediction**."]),
        CK(p_("A plant is kept in a dark box. What will happen?", "It will go thin and yellow", ["It will grow big and green", "Nothing will change"]))],
        [("light", "it lets us see; plants need it", "@sun"), ("dark", "with no light", "@night"), ("healthy", "growing well", "@plant"), ("prediction", "what you think will happen", "@symask")],
        [("a sunny window", "window", "a good place for a plant"), ("a garden", "garden", "a good place for a plant"), ("a sunny field", "sunny", "a good place for a plant"),
         ("a dark box", "box", "a bad place for a plant"), ("under the bed", "bed", "a bad place for a plant"), ("a closed bag", "bag", "a bad place for a plant")],
        [("a good place for a plant", "Which is a GOOD place for a plant to grow?"), ("a bad place for a plant", "Which is a BAD place for a plant to grow?")],
        [("Plants need light to grow well.", True, "Plants use light to grow."), ("A plant grows best in a dark cupboard.", False, "In the dark a plant goes thin and yellow."),
         ("Plants get light from the Sun.", True, "The Sun gives plants light."), ("A prediction is what you think will happen.", True, "We predict first, then we test.")], ask="Is it a good place or a bad place for a plant?")
    L(b, "1.4", "Plants need water", "Find out that plants need water, and record what we see in a table.", [
        ("idea", "Plants need water", ["Plants need **water** to live. The **roots** take in water from the soil. The water goes up the stem to the leaves."], ROWF("water", "plant")),
        CK(p_("Which part of the plant takes in water?", "the roots", ["the flower", "the leaves"], pics=A("the roots:root", "the flower:flower", "the leaves:leaf"))),
        ("idea", "No water", ["With no water, a plant goes **dry**. Its leaves hang down. Then the plant **dies**."], ROWF("sun", "wilt")),
        ("tip", "A table", ["Look at your plant every day. Write what you see in a **table**: day 1, day 2, day 3."]),
        CK(p_("A plant gets no water for many days. What will happen?", "It will dry up and die", ["It will grow faster", "It will make more flowers"]))],
        [("water", "plants and animals need it to live", "@water"), ("dry", "with no water", "@desert"), ("table", "rows to write what we see", "@table"), ("observe", "look carefully", "@glasses")],
        [("water", "water", "something a plant needs"), ("light", "sun", "something a plant needs"), ("soil", "soil", "something a plant needs"),
         ("a toy", "teddy", "something a plant does not need"), ("a hat", "hat", "something a plant does not need"), ("a book", "book", "something a plant does not need"), ("shoes", "shoes", "something a plant does not need")],
        [("something a plant needs", "Which one does a plant NEED?"), ("something a plant does not need", "Which one does a plant NOT need?")],
        [("Plants need water to live.", True, "Without water a plant dries up and dies."), ("The flower takes in water from the soil.", False, "The roots take in water from the soil."),
         ("A plant with no water grows faster.", False, "A plant with no water dries up."), ("We can write what we see in a table.", True, "A table keeps our observations in order.")], ask="Does a plant need it?")
    U.append(b.u)
    # ------------------------------------------------------------------ 2 Sound
    b = BUnit(2, "Sound", "Physics", "Sources of sound, loud and quiet sounds, and how sound gets quieter as it moves away.", 1, "science")
    L(b, "2.1", "Sound sources", "Find sources of sound around us.", [
        ("idea", "What makes a sound?", ["A thing that makes a sound is a **sound source**. A drum, a bell and a dog are sound sources."], ROWF("drum", "bell", "dog")),
        CK(p_("Which one is a sound source?", "a drum", ["a rock", "a book"], pics=A("a drum:drum", "a rock:rock", "a book:book"))),
        ("idea", "We hear with our ears", ["Sound goes into our **ears**. Then we **hear** it. Some sounds are made by people. Some are made by animals or machines."], ROWF("ears", "phone", "bird")),
        ("tip", "Listen", ["Close your eyes and listen. How many sound sources can you hear?"]),
        CK(p_("Which part of the body do we hear with?", "ears", ["eyes", "nose"], pics=A("ears", "eyes", "nose")))],
        [("sound", "something we hear", "@loud"), ("source", "where something comes from", "@drum"), ("hear", "take in sound with the ears", "@ears"), ("listen", "try to hear", "@ears")],
        [("a drum", "drum", "a sound source"), ("a bell", "bell", "a sound source"), ("a phone", "phone", "a sound source"), ("a dog", "dog", "a sound source"), ("a bird", "bird", "a sound source"), ("a guitar", "guitar", "a sound source"),
         ("a rock", "rock", "not a sound source"), ("a book", "book", "not a sound source"), ("a hat", "hat", "not a sound source"), ("a spoon", "spoon", "not a sound source"), ("a leaf", "leaf", "not a sound source")],
        [("a sound source", "Which one is a SOUND SOURCE?"), ("not a sound source", "Which one does NOT make a sound by itself?")],
        [("A drum is a sound source.", True, "A drum makes a sound when we hit it."), ("We hear with our eyes.", False, "We hear with our ears. We see with our eyes."),
         ("A barking dog is a sound source.", True, "The dog makes the sound."), ("A book on a table makes a loud sound.", False, "A book makes no sound by itself.")], ask="Is it a sound source?")
    L(b, "2.2", "Loud and quiet", "Group sounds into loud and quiet sounds.", [
        ("idea", "Loud sounds", ["Some sounds are **loud**. A drum, a train and thunder are loud. Very loud sounds can **hurt our ears**."], ROWF("drum", "train", "thunder")),
        CK(p_("Which one makes a loud sound?", "a train", ["a mouse", "a leaf"], pics=A("a train:train", "a mouse:mouse", "a leaf:leaf"))),
        ("idea", "Quiet sounds", ["Some sounds are **quiet**. A whisper, a mouse and a falling leaf are quiet. We must listen carefully to hear them."], ROWF("whisper", "mouse", "leaf")),
        ("tip", "Keep safe", ["If a sound is too loud, cover your ears or move away."]),
        CK(p_("Which one makes a quiet sound?", "a whisper", ["a drum", "a plane"], pics=A("a whisper:whisper", "a drum:drum", "a plane:plane")))],
        [("loud", "easy to hear; a big sound", "@loud"), ("quiet", "hard to hear; a small sound", "@quiet"), ("whisper", "speak very quietly", "@whisper"), ("thunder", "the loud sound in a storm", "@thunder")],
        [("a drum", "drum", "loud"), ("a train", "train", "loud"), ("a plane", "plane", "loud"), ("thunder", "thunder", "loud"), ("fireworks", "fireworks", "loud"),
         ("a whisper", "whisper", "quiet"), ("a mouse", "mouse", "quiet"), ("a falling leaf", "leaf", "quiet"), ("a butterfly", "butterfly", "quiet"), ("a cat walking", "cat", "quiet")],
        [("loud", "Which one is LOUD?"), ("quiet", "Which one is QUIET?")],
        [("Thunder is a loud sound.", True, "Thunder is very loud."), ("A whisper is louder than a drum.", False, "A whisper is quiet. A drum is loud."),
         ("Very loud sounds can hurt our ears.", True, "We cover our ears or move away."), ("A falling leaf makes a loud sound.", False, "A falling leaf is very quiet.")], ask="Is the sound loud or quiet?")
    L(b, "2.3", "Sound moves", "Find out how a sound changes as we move away from it.", [
        ("idea", "Near and far", ["Sound **moves** from the source to our ears. When we are **near** the source, the sound is **louder**."], {"kind": "scene", "h": 110, "art": [["@drum", 105, 56, 100], ["@ears", 380, 54, 96, "flip"]], "arrows": [[180, 56, 300, 56]]}),
        CK(p_("You stand next to a ringing bell. How does it sound?", "loud", ["quiet"])),
        ("idea", "Further away", ["When we move **far** away, the sound gets **quieter**. Very far away, we cannot hear it at all."], ROWF("bell", "mountain")),
        ("tip", "Stay safe", ["In an investigation, do not put anything in your ears, and do not shout into someone's ear."]),
        CK(p_("You walk far away from a ringing bell. What happens to the sound?", "It gets quieter", ["It gets louder", "It stays the same"]))],
        [("near", "close to something", "@hands"), ("far", "a long way away", "@mountain"), ("louder", "more loud", "@loud"), ("quieter", "more quiet", "@quiet")],
        [("a bell next to you", "bell", "louder"), ("a drum in your hands", "drum", "louder"), ("a phone at your ear", "phone", "louder"), ("a dog at your feet", "dog", "louder"),
         ("a bell far away", "mountain", "quieter"), ("a plane high in the sky", "plane", "quieter"), ("a train far away", "train", "quieter"), ("a bird far away", "bird", "quieter")],
        [("louder", "Which sound is LOUDER to you?"), ("quieter", "Which sound is QUIETER to you?")],
        [("A sound gets quieter when we move away from it.", True, "The further we are, the quieter the sound."), ("A sound is loudest when we are far away.", False, "A sound is loudest when we are near the source."),
         ("Sound moves from the source to our ears.", True, "That is how we hear it."), ("It is safe to shout into a friend's ear.", False, "Loud sounds can hurt ears.")], ask="Does it sound louder or quieter?")
    U.append(b.u)
    # ------------------------------------------------------------------ 3 Materials in my world
    b = BUnit(3, "Materials in my world", "Chemistry", "The materials things are made of, their properties, sorting materials, and how some materials change shape.", 1, "science")
    L(b, "3.1", "Different materials", "Observe things to find out what materials they are made of.", [
        ("idea", "Made of materials", ["Everything is made of a **material**. A chair can be made of **wood**. A spoon can be made of **metal**. A bottle can be made of **plastic**."], ROWF("chair", "spoon", "plasticbottle")),
        CK(p_("What is a key made of?", "metal", ["wood", "paper"], pic="@key")),
        ("idea", "More materials", ["A window is made of **glass**. A book is made of **paper**. Socks are made of **fabric**."], ROWF("window", "book", "socks")),
        ("mistake", "Thing or material?", ["A **chair** is a thing. **Wood** is the material it is made of."]),
        CK(p_("What is a book made of?", "paper", ["glass", "metal"], pic="@book"))],
        [("material", "what a thing is made of", "@blocks"), ("wood", "a material from trees", "@log"), ("metal", "a hard, shiny material", "@key"), ("plastic", "a light material made in a factory", "@plasticbottle")],
        [("a key", "key", "made of metal"), ("a spoon", "spoon", "made of metal"), ("a coin", "coin", "made of metal"), ("a nail", "nail", "made of metal"),
         ("a log", "log", "made of wood"), ("a pencil", "pencil", "made of wood"), ("a stick", "stick", "made of wood"),
         ("a book", "book", "made of paper"), ("a sheet of paper", "paper", "made of paper"), ("a window", "window", "made of glass"), ("glasses", "glasses", "made of glass")],
        [("made of metal", "Which one is made of METAL?"), ("made of wood", "Which one is made of WOOD?"), ("made of paper", "Which one is made of PAPER?")],
        [("A key is made of metal.", True, "Keys are hard and shiny: metal."), ("A window is made of wood.", False, "A window is made of glass, so we can see through it."),
         ("Wood is a material.", True, "Wood comes from trees."), ("A chair is a material.", False, "A chair is a thing. It is made of a material, like wood.")], ask="What is it made of?")
    L(b, "3.2", "Properties of materials", "Find out about the properties of materials: hard, soft, rough, smooth, shiny.", [
        ("idea", "Hard and soft", ["A **property** tells us what a material is like. A rock is **hard**. A teddy is **soft**."], ROWF("rock", "teddy")),
        CK(p_("Which one is soft?", "a teddy", ["a rock", "a key"], pics=A("a teddy:teddy", "a rock:rock", "a key:key"))),
        ("idea", "Rough, smooth and shiny", ["A brick is **rough**. A mirror is **smooth**. A coin is **shiny**. Touch and look to find the properties."], ROWF("brick", "mirror", "coin")),
        ("tip", "More than one", ["A material can have more than one property. Metal is hard **and** shiny."]),
        CK(p_("Which one is hard?", "a brick", ["a sponge", "socks"], pics=A("a brick:brick", "a sponge:sponge", "socks")))],
        [("property", "what a material is like", "@glasses"), ("hard", "not easy to squash", "@rock"), ("soft", "easy to squash", "@teddy"), ("smooth", "flat, with no bumps", "@mirror")],
        [("a rock", "rock", "hard"), ("a key", "key", "hard"), ("a brick", "brick", "hard"), ("a coin", "coin", "hard"), ("a spoon", "spoon", "hard"),
         ("a teddy", "teddy", "soft"), ("a sponge", "sponge", "soft"), ("socks", "socks", "soft"), ("wool", "wool", "soft"), ("a pillow", "pillow", "soft")],
        [("hard", "Which one is HARD?"), ("soft", "Which one is SOFT?")],
        [("A rock is hard.", True, "We cannot squash a rock."), ("A sponge is hard.", False, "A sponge is soft: it is easy to squash."),
         ("A mirror is smooth.", True, "A mirror is flat with no bumps."), ("A material can have only one property.", False, "Metal is hard and shiny: two properties.")], ask="Is it hard or soft?")
    L(b, "3.3", "Sorting materials", "Sort materials into groups and think about recycling.", [
        ("idea", "Sorting", ["We can **sort** things by their material. Put all the metal things together. Put all the paper things together."], ROWF("key", "spoon", "coin")),
        CK(p_("Which one goes with the metal things?", "a spoon", ["a book", "a log"], pics=A("a spoon:spoon", "a book:book", "a log:log"))),
        ("idea", "Recycling", ["We sort our **waste** too. Paper goes in one bin. Plastic goes in another bin. Then it can be **recycled**: made into new things."], ROWF("paper", "plasticbottle", "recycle")),
        ("tip", "Look after our planet", ["Recycling makes less waste. That helps **planet Earth**."]),
        CK(p_("Which bin does an old newspaper go in?", "the paper bin", ["the plastic bin", "the metal bin"], pic="@paper"))],
        [("sort", "put into groups", "@blocks"), ("waste", "things we throw away", "@waste"), ("recycle", "make old things into new things", "@recycle"), ("group", "things that go together", "@box")],
        [("a plastic bottle", "plasticbottle", "plastic"), ("a ruler", "ruler", "plastic"), ("a toy brick", "blocks", "plastic"),
         ("a key", "key", "metal"), ("a spoon", "spoon", "metal"), ("a coin", "coin", "metal"), ("a paper clip", "paperclip", "metal"),
         ("a book", "book", "paper"), ("a sheet of paper", "paper", "paper"), ("an envelope", "envelope", "paper")],
        [("plastic", "Which one goes in the PLASTIC group?"), ("metal", "Which one goes in the METAL group?"), ("paper", "Which one goes in the PAPER group?")],
        [("We can sort things by their material.", True, "Metal with metal, paper with paper."), ("An old newspaper goes in the plastic bin.", False, "A newspaper is paper. It goes in the paper bin."),
         ("Recycling makes old things into new things.", True, "That makes less waste."), ("A coin goes with the paper things.", False, "A coin is metal.")], ask="Which group does it go in?")
    L(b, "3.4", "Changing materials", "Find out which materials we can stretch, squash, twist or bend.", [
        ("idea", "Squash and stretch", ["We can change the **shape** of some materials. We can **squash** clay. We can **stretch** a rubber band."], ROWF("clay", "rubberband")),
        CK(p_("Which one can you stretch?", "a rubber band", ["a rock", "a brick"], pics=A("a rubber band:rubberband", "a rock:rock", "a brick:brick"))),
        ("idea", "Bend and twist", ["We can **bend** a paper clip. We can **twist** a sock. But we cannot bend a rock with our hands!"], ROWF("paperclip", "socks", "rock")),
        ("tip", "Predict and measure", ["How far will a rubber band stretch? **Predict** first. Then **measure**. Was your prediction right?"]),
        CK(p_("Which one can you squash with your hands?", "a sponge", ["a coin", "a key"], pics=A("a sponge:sponge", "a coin:coin", "a key:key")))],
        [("squash", "push to make flatter", "@clay"), ("stretch", "pull to make longer", "@rubberband"), ("bend", "make a curve in it", "@paperclip"), ("twist", "turn the two ends different ways", "@socks")],
        [("clay", "clay", "easy to change in shape"), ("a rubber band", "rubberband", "easy to change in shape"), ("a sponge", "sponge", "easy to change in shape"), ("a sock", "socks", "easy to change in shape"), ("a balloon", "balloon", "easy to change in shape"),
         ("a rock", "rock", "hard to change in shape"), ("a brick", "brick", "hard to change in shape"), ("a key", "key", "hard to change in shape"), ("a coin", "coin", "hard to change in shape")],
        [("easy to change in shape", "Which one can you squash, stretch, bend or twist?"), ("hard to change in shape", "Which one can you NOT bend with your hands?")],
        [("We can stretch a rubber band.", True, "Pull it and it gets longer."), ("We can squash a rock with our hands.", False, "A rock is too hard to squash."),
         ("A prediction is what we think will happen.", True, "We predict, then we test."), ("Clay keeps the same shape when we squash it.", False, "Squashing changes the shape of clay.")], ask="Can you change its shape with your hands?")
    U.append(b.u)
    # ------------------------------------------------------------------ 4 The Earth
    b = BUnit(4, "The Earth", "Earth and space", "Planet Earth and the Sun, heat and light from the Sun, water, rocks and soil.", 1, "science")
    L(b, "4.1", "Planet Earth", "Find out about planet Earth and the Sun.", [
        ("idea", "Our planet", ["We live on **planet Earth**. From space, the Earth looks like a big **ball**. It is blue, green and white."], {"kind": "scene", "h": 150, "boxes": [[240, 0, 240, 150, "rgb(37,50,90)"]], "ovals": [[360, 75, 62, 62, "rgb(77,171,247)"], [338.3, 65.7, 23.6, 18.6, "rgb(47,158,68)"], [378.6, 96.7, 21.1, 15.5, "rgb(47,158,68)"], [377.4, 47.1, 18.6, 8.7, "rgb(255,255,255)"], [341.4, 106.0, 16.1, 7.4, "rgb(255,255,255)"]], "art": [["@globe", 120, 75, 130]]}),
        CK(p_("What shape is planet Earth?", "like a ball", ["like a box", "flat like a plate"], pic="@globe")),
        ("idea", "Land, water and air", ["The blue parts are **water**: the sea. The other parts are **land**. Earth is the only planet we know with **living things**."], ROWF("sea", "mountain", "tree")),
        ("tip", "The Sun", ["The **Sun** is far away in space. It gives the Earth light and heat."]),
        CK(p_("What are the blue parts of the Earth?", "water", ["land", "clouds"], pic="@globe"))],
        [("planet", "a very big ball in space", "@planet"), ("Earth", "the planet we live on", "@globe"), ("space", "where the Sun and stars are", "@star"), ("land", "the dry part of the Earth", "@mountain")],
        [("a tree", "tree", "found on Earth"), ("the sea", "sea", "found on Earth"), ("a mountain", "mountain", "found on Earth"), ("a river", "river", "found on Earth"), ("a desert", "desert", "found on Earth"),
         ("the Sun", "sun", "found in space"), ("the Moon", "moon", "found in space"), ("a star", "star", "found in space"), ("an astronaut's rocket", "rocket", "found in space")],
        [("found on Earth", "Which one is found ON Earth?"), ("found in space", "Which one is found in SPACE?")],
        [("We live on planet Earth.", True, "Earth is our home."), ("The Earth is flat like a plate.", False, "The Earth is round like a ball."),
         ("The blue parts of the Earth are water.", True, "Most of the Earth is covered in water."), ("The Sun is on the Earth.", False, "The Sun is far away in space.")], ask="Where is it found?")
    L(b, "4.2", "Heat and light from the Sun", "Know that the Sun is a star that gives us heat and light.", [
        ("idea", "The Sun is a star", ["The **Sun** is a **star**. It is very big and very hot. It looks small because it is far away."], ROWF("sun", "star")),
        CK(p_("What is the Sun?", "a star", ["a planet", "a moon"], pic="@sun")),
        ("idea", "Heat and light", ["The Sun gives us **light**, so we have **daytime**. It gives us **heat**, so we feel warm. Plants need the Sun's light to grow."], ROWF("sunny", "plant")),
        ("mistake", "Never look at the Sun", ["Never look straight at the Sun. It can **hurt your eyes**."]),
        CK(p_("What two things does the Sun give us?", "heat and light", ["rain and wind", "rocks and soil"]))],
        [("Sun", "the star that gives us heat and light", "@sun"), ("star", "a ball of hot gas in space", "@star"), ("heat", "it makes things warm", "@hot"), ("daytime", "when it is light", "@sunny")],
        [("drying wet clothes", "tshirt", "helped by the Sun"), ("growing plants", "plant", "helped by the Sun"), ("warming the sea", "sea", "helped by the Sun"), ("seeing in the day", "eyes", "helped by the Sun"),
         ("a torch in a cave", "torch", "not helped by the Sun"), ("a lamp at night", "lamp", "not helped by the Sun"), ("a fridge", "appliance", "not helped by the Sun")],
        [("helped by the Sun", "Which one does the SUN help with?"), ("not helped by the Sun", "Which one does NOT need the Sun?")],
        [("The Sun is a star.", True, "It is the star nearest to us."), ("The Sun gives us heat and light.", True, "It makes the day light and warm."),
         ("It is safe to look straight at the Sun.", False, "It can hurt your eyes."), ("The Sun is small.", False, "It is very big. It looks small because it is far away.")], ask="Does the Sun help with it?")
    L(b, "4.3", "Rocks", "Know that water covers most of the Earth and that land is made of rock and soil; sort rocks.", [
        ("idea", "Water and land", ["**Water** covers most of the Earth. The **land** is made of **rock** and **soil**."], ROWF("sea", "rock", "soil")),
        CK(p_("What covers most of the Earth?", "water", ["sand", "grass"], pics=A("water:sea", "sand", "grass"))),
        ("idea", "Rocks are different", ["Rocks can be big or small, **rough** or **smooth**, light or dark. Some rocks are **hard**. Some are softer: we can scratch them."], ROWF("rock", "mountain", "sand")),
        ("tip", "Sort the rocks", ["Look at your rocks and touch them. Sort them: rough or smooth? Big or small?"]),
        CK(p_("What is the land made of?", "rock and soil", ["water and air", "wood and paper"]))],
        [("rock", "the hard material of the land", "@rock"), ("soil", "what plants grow in", "@soil"), ("rough", "bumpy to touch", "@brick"), ("scratch", "make a mark with something sharp", "@nail")],
        [("a mountain", "mountain", "made of rock"), ("a cave", "cave", "made of rock"), ("a volcano", "volcano", "made of rock"), ("a pebble", "rock", "made of rock"),
         ("the sea", "sea", "made of water"), ("a river", "river", "made of water"), ("a pond", "pond", "made of water"), ("rain", "rainy", "made of water")],
        [("made of rock", "Which one is made of ROCK?"), ("made of water", "Which one is WATER?")],
        [("Water covers most of the Earth.", True, "The blue parts of the Earth are water."), ("The land is made of rock and soil.", True, "Under the soil there is rock."),
         ("All rocks are the same.", False, "Rocks can be rough or smooth, hard or soft, light or dark."), ("A mountain is made of water.", False, "A mountain is made of rock.")], ask="Is it rock or water?")
    L(b, "4.4", "Soil", "See that soil covers the land and contains living things.", [
        ("idea", "What is soil?", ["**Soil** covers much of the land. It is made of tiny bits of **rock** and bits of dead **plants**."], ROWF("soil", "leaf")),
        CK(p_("What do plants grow in?", "soil", ["glass", "metal"], pics=A("soil", "glass:window", "metal:key"))),
        ("idea", "Life in the soil", ["Soil has **living things** in it. **Worms**, **ants** and **snails** live in soil. Plant **roots** grow in soil."], ROWF("worm", "ant", "root")),
        ("tip", "Look closely", ["Put some soil on white paper. Look carefully. Draw what you find."]),
        CK(p_("Which animal lives in soil?", "a worm", ["a fish", "a bird"], pics=A("a worm:worm", "a fish:fish", "a bird:bird")))],
        [("soil", "what plants grow in", "@soil"), ("worm", "a long, soft animal that lives in soil", "@worm"), ("roots", "the plant parts in the soil", "@root"), ("observe", "look carefully", "@glasses")],
        [("a worm", "worm", "found in soil"), ("an ant", "ant", "found in soil"), ("a snail", "snail", "found in soil"), ("plant roots", "root", "found in soil"), ("a small stone", "rock", "found in soil"),
         ("a fish", "fish", "not found in soil"), ("a bird", "bird", "not found in soil"), ("a whale", "whale", "not found in soil"), ("a star", "star", "not found in soil")],
        [("found in soil", "Which one can you find IN SOIL?"), ("not found in soil", "Which one is NOT found in soil?")],
        [("Worms live in soil.", True, "Worms move through the soil."), ("Soil has living things in it.", True, "Worms, ants and roots are in soil."),
         ("Fish live in soil.", False, "Fish live in water."), ("Plants grow in soil.", True, "Their roots hold on to the soil and take in water.")], ask="Can you find it in soil?")
    U.append(b.u)
    # ------------------------------------------------------------------ 5 Humans
    b = BUnit(5, "Humans", "Biology", "The parts of the body, the five senses, how people are similar and different, and what we need to stay alive.", 1, "science")
    L(b, "5.1", "Our bodies", "Name the main parts of the body.", [
        ("idea", "Parts of the body", ["Our body has many parts. We have a **head**, two **arms**, two **legs**, two **hands** and two **feet**."], ROWF("head", "arm", "leg")),
        CK(p_("Which part of the body is this?", "an arm", ["a leg", "a head"], pic="@arm")),
        ("idea", "On the head", ["On our head we have two **eyes**, two **ears**, a **nose** and a **mouth**."], ROWF("eyes", "ears", "nose", "mouth")),
        ("tip", "Point and say", ["Point to a part of your body and say its name. Head, arm, hand, leg, foot!"]),
        CK(p_("Which part do we walk on?", "feet", ["hands", "ears"], pics=A("feet", "hands", "ears")))],
        [("head", "the top part of the body", "@head"), ("arm", "the part from the shoulder to the hand", "@arm"), ("leg", "the part we stand on", "@leg"), ("hand", "the part at the end of the arm", "@hands")],
        [("eyes", "eyes", "on the head"), ("ears", "ears", "on the head"), ("a nose", "nose", "on the head"), ("a mouth", "mouth", "on the head"),
         ("hands", "hands", "not on the head"), ("feet", "feet", "not on the head"), ("a leg", "leg", "not on the head"), ("an arm", "arm", "not on the head")],
        [("on the head", "Which one is ON THE HEAD?"), ("not on the head", "Which one is NOT on the head?")],
        [("We have two arms and two legs.", True, "Most people have two of each."), ("Our eyes are on our feet.", False, "Our eyes are on our head."),
         ("We walk on our feet.", True, "Our feet are at the end of our legs."), ("The hand is at the end of the leg.", False, "The hand is at the end of the arm.")], ask="Is it on the head?")
    L(b, "5.2", "Our amazing senses", "Name the five senses and the part of the body we use for each.", [
        ("idea", "Five senses", ["We have **five senses**. We **see** with our eyes. We **hear** with our ears. We **smell** with our nose."], ROWF("eyes", "ears", "nose")),
        CK(p_("Which part do we smell with?", "nose", ["ears", "eyes"], pics=A("nose", "ears", "eyes"))),
        ("idea", "Taste and touch", ["We **taste** with our tongue. We **touch** with our skin, like the skin on our hands."], ROWF("tongue", "hands")),
        ("tip", "Use your senses", ["Scientists use their senses to **observe**. But never taste things in science unless a teacher says it is safe."]),
        CK(p_("Which sense do we use to hear a drum?", "hearing", ["taste", "smell"], pic="@drum"))],
        [("sense", "a way the body finds out about the world", "@eyes"), ("see", "use the eyes", "@eyes"), ("smell", "use the nose", "@nose"), ("taste", "use the tongue", "@tongue")],
        [("a rainbow of colours", "crayon", "something we see"), ("a picture", "catdrawing", "something we see"), ("the stars", "star", "something we see"),
         ("a drum beat", "drum", "something we hear"), ("a bell ringing", "bell", "something we hear"), ("thunder", "thunder", "something we hear"), ("a bird singing", "bird", "something we hear")],
        [("something we see", "Which one do we SEE?"), ("something we hear", "Which one do we HEAR?")],
        [("We see with our eyes.", True, "The eyes are for seeing."), ("We hear with our nose.", False, "We hear with our ears. We smell with our nose."),
         ("We have five senses.", True, "Seeing, hearing, smelling, tasting and touching."), ("We taste with our ears.", False, "We taste with our tongue.")], ask="Do we see it or hear it?")
    L(b, "5.3", "Similar and different", "Find out how humans are similar and how they are different.", [
        ("idea", "Similar", ["All humans are **similar**. We all have a head, a body, arms and legs. We all need food and water."], ROWF("boy", "girl", "grandma")),
        CK(p_("How are all children similar?", "They all have a head and a body", ["They all have the same name", "They are all the same height"])),
        ("idea", "Different", ["We are **different** too. We can have different **hair**, different **eyes** and different **heights**. Nobody is just like you!"], ROWF("baby", "boy", "adult")),
        ("tip", "Compare", ["Look at a friend. What is the same? What is different? Draw what you see."]),
        CK(p_("Which thing can be different from one child to another?", "height", ["having a head", "needing food"]))],
        [("similar", "nearly the same", "@symboth"), ("different", "not the same", "@compare"), ("height", "how tall you are", "@tall"), ("compare", "look for what is the same and different", "@glasses")],
        [("needing food", "apple", "the same for everyone"), ("needing water", "water", "the same for everyone"), ("having a head", "head", "the same for everyone"), ("needing sleep", "sleep", "the same for everyone"),
         ("the colour of our eyes", "eyes", "different for different people"), ("how tall we are", "tall", "different for different people"), ("the size of our feet", "feet", "different for different people"), ("our name", "nickname", "different for different people")],
        [("the same for everyone", "Which one is THE SAME for all people?"), ("different for different people", "Which one can be DIFFERENT?")],
        [("All humans need food and water.", True, "Everyone needs them to stay alive."), ("All children are the same height.", False, "Children have different heights."),
         ("People can have different eye colours.", True, "Eyes can be brown, blue, green…"), ("Only some people have a head.", False, "All humans have a head.")], ask="Is it the same for everyone, or different?")
    L(b, "5.4", "Staying alive", "Find out what humans and animals need to stay alive, and which food is healthy.", [
        ("idea", "What we need", ["Humans and animals need **food**, **water** and **air** to stay alive. We also need **sleep**."], ROWF("apple", "water", "sleep")),
        CK(p_("Which one do we need to stay alive?", "water", ["a toy", "a hat"], pics=A("water", "a toy:teddy", "a hat:hat"))),
        ("idea", "Healthy food", ["Some food is **healthy**: fruit, vegetables, milk, eggs and rice. Sweets and chips are nice, but too many are **not healthy**."], ROWF("apple", "carrot", "milk")),
        ("tip", "Eat a mix", ["Eat lots of different healthy foods, and drink water every day."]),
        CK(p_("Which food is healthy?", "a carrot", ["sweets", "chips"], pics=A("a carrot:carrot", "sweets", "chips")))],
        [("healthy", "good for the body", "@healthy"), ("food", "what we eat", "@apple"), ("air", "what we breathe", "@windy"), ("stay alive", "keep living", "@strong")],
        [("an apple", "apple", "healthy"), ("a carrot", "carrot", "healthy"), ("milk", "milk", "healthy"), ("an egg", "egg", "healthy"), ("a banana", "banana", "healthy"), ("rice", "rice", "healthy"),
         ("sweets", "sweets", "not healthy if you eat a lot"), ("chips", "chips", "not healthy if you eat a lot"), ("cake", "cake", "not healthy if you eat a lot"), ("a burger", "burger", "not healthy if you eat a lot")],
        [("healthy", "Which food is HEALTHY?"), ("not healthy if you eat a lot", "Which food is NOT healthy if you eat a lot?")],
        [("We need water to stay alive.", True, "All humans and animals need water."), ("Sweets are the healthiest food.", False, "Too many sweets are bad for our teeth and body."),
         ("Animals need food and water, like us.", True, "All animals need them."), ("We do not need air.", False, "We breathe air all the time.")], ask="Is it healthy?")
    U.append(b.u)
    # ------------------------------------------------------------------ 6 Forces
    b = BUnit(6, "Forces", "Physics", "How things move, pushes and pulls, making things move, floating and sinking, and magnets.", 1, "science")
    L(b, "6.1", "Moving things", "Observe how things around us move.", [
        ("idea", "Things move", ["Things **move** in different ways. A car **rolls**. A bird **flies**. A fish **swims**. A ball **bounces**."], ROWF("car", "bird", "fish")),
        CK(p_("Which one moves by flying?", "a bird", ["a fish", "a snail"], pics=A("a bird:bird", "a fish:fish", "a snail:snail"))),
        ("idea", "Fast and slow", ["Some things move **fast**: a plane, a train. Some things move **slowly**: a snail, a tortoise."], ROWF("plane", "snail")),
        ("tip", "Watch", ["Look around you. What is moving? How does it move?"]),
        CK(p_("Which one moves slowly?", "a snail", ["a plane", "a train"], pics=A("a snail:snail", "a plane:plane", "a train:train")))],
        [("move", "go from one place to another", "@run"), ("fast", "moving quickly", "@plane"), ("slow", "moving not quickly", "@snail"), ("roll", "turn over and over", "@ball")],
        [("a plane", "plane", "fast"), ("a train", "train", "fast"), ("a car", "car", "fast"), ("a rocket", "rocket", "fast"), ("a horse running", "horse", "fast"),
         ("a snail", "snail", "slow"), ("a tortoise", "tortoise", "slow"), ("a worm", "worm", "slow"), ("a caterpillar", "caterpillar", "slow")],
        [("fast", "Which one moves FAST?"), ("slow", "Which one moves SLOWLY?")],
        [("A snail moves slowly.", True, "Snails are very slow."), ("A fish moves by flying.", False, "A fish swims."),
         ("Things can move in different ways.", True, "Rolling, flying, swimming, bouncing…"), ("A plane moves more slowly than a snail.", False, "A plane is very fast.")], ask="Does it move fast or slowly?")
    L(b, "6.2", "Push and pull forces", "Find out about pushing and pulling.", [
        ("idea", "Push", ["A **push** is a **force**. A push moves a thing **away** from you. We push a door to close it. We push a toy car."], ROWF("door", "car")),
        CK(p_("You kick a ball. Is that a push or a pull?", "a push", ["a pull"], pic="@ball")),
        ("idea", "Pull", ["A **pull** is a force too. A pull moves a thing **towards** you. We pull a rope. We pull our socks on."], ROWF("rope", "socks")),
        ("tip", "Push or pull?", ["Ask: does it move **away** from me (push) or **towards** me (pull)?"]),
        CK(p_("You pull a rope. Which way does it move?", "towards you", ["away from you"], pic="@rope"))],
        [("force", "a push or a pull", "@strong"), ("push", "move something away from you", "@door"), ("pull", "move something towards you", "@rope"), ("towards", "nearer to", "@symarrow")],
        [("kicking a ball", "ball", "a push"), ("closing a door", "door", "a push"), ("pushing a trolley", "trolley", "a push"), ("throwing a ball", "throw", "a push"),
         ("pulling a rope", "rope", "a pull"), ("pulling on socks", "socks", "a pull"), ("opening a bag", "bag", "a pull"), ("flying a kite on a string", "kite", "a pull")],
        [("a push", "Which one is a PUSH?"), ("a pull", "Which one is a PULL?")],
        [("A push is a force.", True, "Pushes and pulls are forces."), ("A pull moves a thing away from you.", False, "A pull moves it towards you."),
         ("Kicking a ball is a push.", True, "The ball moves away from your foot."), ("Forces cannot move things.", False, "Pushes and pulls make things move.")], ask="Is it a push or a pull?")
    L(b, "6.3", "Making things move", "Find out how forces make things start to move, go faster, slow down and stop.", [
        ("idea", "Start and stop", ["A force can make a thing **start** to move. A force can also make it **stop**. You push a swing to start it. You catch a ball to stop it."], ROWF("swing", "catch")),
        CK(p_("What do you need to make a toy car start to move?", "a push", ["a drink", "a sleep"], pic="@car")),
        ("idea", "Faster and slower", ["A **bigger** push makes a thing go **faster**. A small push makes it go slowly."], ROWF("car", "kick")),
        ("tip", "Try it", ["Push a toy car gently. Then push it hard. Which push makes it go further?"]),
        CK(p_("Which push makes a ball go faster?", "a big push", ["a small push"], pic="@ball"))],
        [("start", "begin to move", "@run"), ("stop", "end the moving", "@catch"), ("faster", "more quickly", "@plane"), ("gentle", "with a small force", "@gentle")],
        [("a hard kick", "kick", "a big force"), ("a strong push", "push", "a big force"), ("a big throw", "throw", "a big force"),
         ("a gentle tap", "pointhand", "a small force"), ("a soft blow of air", "breath", "a small force"), ("a little pat", "pat", "a small force")],
        [("a big force", "Which one is a BIG force?"), ("a small force", "Which one is a SMALL force?")],
        [("A push can make a thing start to move.", True, "Forces start things moving."), ("A bigger push makes a thing go slower.", False, "A bigger push makes it go faster."),
         ("A force can stop a moving thing.", True, "Catching a ball stops it."), ("A toy car starts to move by itself.", False, "It needs a push or a pull.")], ask="Is it a big force or a small force?")
    L(b, "6.4", "Floating and sinking", "Find out which things float and which things sink.", [
        ("idea", "Float", ["Some things **float**: they stay on top of the water. A ball, a duck and a boat float."], ROWF("ball", "toyduck", "boat")),
        CK(p_("Which one floats on water?", "a ball", ["a key", "a rock"], pics=A("a ball:ball", "a key:key", "a rock:rock"))),
        ("idea", "Sink", ["Some things **sink**: they go down to the bottom. A rock, a coin and a key sink."], ROWF("rock", "coin", "key")),
        ("tip", "Predict, then test", ["Say **float** or **sink** first. Then put the thing in water. Was your prediction right?"]),
        CK(p_("Which one sinks in water?", "a coin", ["a leaf", "a boat"], pics=A("a coin:coin", "a leaf:leaf", "a boat:boat")))],
        [("float", "stay on top of the water", "@boat"), ("sink", "go down to the bottom", "@rock"), ("water", "what we drink and swim in", "@water"), ("test", "try it to find out", "@check")],
        [("a ball", "ball", "something that floats"), ("a boat", "boat", "something that floats"), ("a duck", "duck", "something that floats"), ("a leaf", "leaf", "something that floats"), ("a plastic bottle", "plasticbottle", "something that floats"),
         ("a rock", "rock", "something that sinks"), ("a coin", "coin", "something that sinks"), ("a key", "key", "something that sinks"), ("a spoon", "spoon", "something that sinks"), ("a nail", "nail", "something that sinks")],
        [("something that floats", "Which one FLOATS?"), ("something that sinks", "Which one SINKS?")],
        [("A rock sinks in water.", True, "It goes down to the bottom."), ("A boat sinks in water.", False, "A boat floats."),
         ("Things that float stay on top of the water.", True, "That is what float means."), ("All small things float.", False, "A small coin sinks.")], ask="Does it float or sink?")
    L(b, "6.5", "Magnets can pull", "Find out that magnets pull some metal things.", [
        ("idea", "Magnets", ["A **magnet** can **pull** some things without touching them. It pulls things made of some **metals**, like a paper clip or a nail."], ROWF("magnet", "paperclip", "nail")),
        CK(p_("Which one will a magnet pull?", "a paper clip", ["a leaf", "a sock"], pics=A("a paper clip:paperclip", "a leaf:leaf", "a sock:socks"))),
        ("idea", "Not everything", ["A magnet does **not** pull wood, paper, plastic or fabric. The pull of a magnet is a **force**."], ROWF("pencil", "paper", "plasticbottle")),
        ("mistake", "Not every metal", ["A magnet pulls **some** metals, like iron and steel. It does not pull every metal."]),
        CK(p_("Which one will a magnet NOT pull?", "a pencil", ["a nail", "a paper clip"], pics=A("a pencil:pencil", "a nail:nail", "a paper clip:paperclip")))],
        [("magnet", "it pulls some metal things", "@magnet"), ("metal", "a hard, shiny material", "@key"), ("pull", "move something towards", "@rope"), ("force", "a push or a pull", "@strong")],
        [("a paper clip", "paperclip", "pulled by a magnet"), ("a nail", "nail", "pulled by a magnet"), ("scissors", "scissors", "pulled by a magnet"),
         ("a pencil", "pencil", "not pulled by a magnet"), ("a book", "book", "not pulled by a magnet"), ("a sock", "socks", "not pulled by a magnet"), ("a leaf", "leaf", "not pulled by a magnet"), ("a plastic bottle", "plasticbottle", "not pulled by a magnet")],
        [("pulled by a magnet", "Which one will a MAGNET pull?"), ("not pulled by a magnet", "Which one will a magnet NOT pull?")],
        [("A magnet pulls a paper clip.", True, "A paper clip is made of steel."), ("A magnet pulls paper.", False, "Paper is not a metal."),
         ("The pull of a magnet is a force.", True, "A pull is a force."), ("A magnet pulls everything.", False, "It only pulls some metals.")], ask="Will a magnet pull it?")
    U.append(b.u)
    return U


def stage2():
    U = []
    # ------------------------------------------------------------------ 1 Environments and habitats
    b = BUnit(1, "Environments and habitats", "Biology", "Habitats and the plants and animals that live in them, rocks in the environment, and how we can care for our environment.", 2, "science")
    L(b, "1.1", "Habitats", "Know that a habitat is the place where a living thing lives, and compare two habitats.", [
        ("idea", "A place to live", ["The place where a plant or an animal lives is its **habitat**. A pond is the habitat of a frog. A tree is the habitat of a bird."], ROWF("pond", "frog", "nest")),
        CK(p_("Which habitat does a fish live in?", "a pond", ["a desert", "a tree"], pics=A("a pond:pond", "a desert:desert", "a tree:tree"))),
        ("idea", "The right habitat", ["A habitat gives a living thing what it **needs**: food, water, air and a safe place. A fish cannot live in a desert!"], ROWF("fish", "desert")),
        ("tip", "Environment", ["Everything around a living thing is its **environment**: the land, the water, the air, and other living things."]),
        CK(p_("What does a habitat give a living thing?", "food, water and a safe place", ["toys and books", "nothing at all"]))],
        [("habitat", "the place where a living thing lives", "@nest"), ("environment", "everything around a living thing", "@tree"), ("pond", "a small area of still water", "@pond"), ("desert", "a very dry place", "@desert")],
        [("a fish", "fish", "found in water"), ("a frog", "frog", "found in water"), ("a whale", "whale", "found in water"), ("a duck", "duck", "found in water"),
         ("a camel", "camel", "found on dry land"), ("a monkey", "monkey", "found on dry land"), ("a horse", "horse", "found on dry land"), ("a lion", "lion", "found on dry land"), ("a snake", "snake", "found on dry land")],
        [("found in water", "Which animal has a WATER habitat?"), ("found on dry land", "Which animal lives on DRY LAND?")],
        [("A habitat is the place where a living thing lives.", True, "It gives the living thing what it needs."), ("A fish can live in a desert.", False, "A fish needs water. A desert is very dry."),
         ("A pond is a habitat.", True, "Frogs, fish and pond plants live there."), ("Every animal can live in every habitat.", False, "Each animal needs the right habitat.")], ask="Where is its habitat?")
    L(b, "1.2", "Plants in different habitats", "Describe and compare the plants in different habitats.", [
        ("idea", "Plants have habitats", ["Plants live in habitats too. A **cactus** lives in the dry **desert**. Pond plants live in **water**."], ROWF("cactus", "desert")),
        CK(p_("Which plant lives in a desert?", "a cactus", ["a pond plant", "seaweed"], pic="@desert")),
        ("idea", "What plants need", ["Every plant needs **light**, **water**, **air** and often **soil**. Different habitats give different amounts. A cactus needs only a little water."], ROWF("sun", "water", "soil")),
        ("tip", "Compare", ["Look at two places near you: a sunny place and a shady place. Are the plants the same?"]),
        CK(p_("What do all plants need?", "light and water", ["sweets and toys", "shoes and hats"]))],
        [("cactus", "a desert plant that needs little water", "@cactus"), ("shade", "a place out of the Sun", "@tree"), ("soil", "what plants grow in", "@soil"), ("compare", "look for what is the same and different", "@compare")],
        [("light", "sun", "needed by a plant"), ("water", "water", "needed by a plant"), ("soil", "soil", "needed by a plant"), ("air", "windy", "needed by a plant"),
         ("a blanket", "bed", "not needed by a plant"), ("a hat", "hat", "not needed by a plant"), ("a toy", "teddy", "not needed by a plant"), ("a lamp shade", "bag", "not needed by a plant")],
        [("needed by a plant", "Which one does a plant NEED?"), ("not needed by a plant", "Which one does a plant NOT need?")],
        [("A cactus lives in a dry habitat.", True, "It needs only a little water."), ("Plants do not need light.", False, "All plants need light to grow."),
         ("Different habitats have different plants.", True, "Desert plants and pond plants are not the same."), ("A cactus needs a lot of water every day.", False, "A cactus stores water and needs very little.")], ask="Does a plant need it?")
    L(b, "1.3", "Animals in different habitats", "Describe and compare the animals in different habitats.", [
        ("idea", "The right animal for the place", ["Animals live where they can find **food**, **water** and a **safe place**. A penguin lives in a cold habitat. A camel lives in a hot, dry habitat."], ROWF("penguin", "camel")),
        CK(p_("Which animal lives in a hot, dry desert?", "a camel", ["a penguin", "a fish"], pics=A("a camel:camel", "a penguin:penguin", "a fish:fish"))),
        ("idea", "Small habitats", ["Some habitats are small. Under a **stone** you can find worms and ants. In a **tree** you can find birds and insects."], ROWF("rock", "worm", "ant")),
        ("tip", "Look, do not touch", ["When you look for animals, be gentle. Do not hurt them. Put stones back where you found them."]),
        CK(p_("Which animal can you find under a stone?", "a worm", ["a whale", "a horse"], pics=A("a worm:worm", "a whale:whale", "a horse:horse")))],
        [("habitat", "the place where a living thing lives", "@nest"), ("insect", "a small animal with six legs", "@ant"), ("cold", "not warm", "@cold"), ("safe", "away from danger", "@shelter")],
        [("a penguin", "penguin", "found in a cold habitat"), ("a bear", "bear", "found in a cold habitat"), ("a whale", "whale", "found in a cold habitat"),
         ("a camel", "camel", "found in a hot habitat"), ("a lizard", "lizard", "found in a hot habitat"), ("a snake", "snake", "found in a hot habitat"), ("a lion", "lion", "found in a hot habitat"), ("a crocodile", "crocodile", "found in a hot habitat")],
        [("found in a cold habitat", "Which animal lives in a COLD habitat?"), ("found in a hot habitat", "Which animal lives in a HOT habitat?")],
        [("A camel lives in a desert.", True, "It can go a long time with little water."), ("A penguin lives in a hot desert.", False, "A penguin lives where it is cold."),
         ("Animals live where they can find food and water.", True, "A habitat gives them what they need."), ("We should hurt the animals we find.", False, "Be gentle and put them back.")], ask="Is its habitat hot or cold?")
    L(b, "1.4", "Rocks and the environment", "Describe and compare rocks, and know how digging up rocks changes the environment.", [
        ("idea", "Using rocks", ["People use **rocks** to build houses, walls and roads. Rocks are **dug up** from the ground."], ROWF("rock", "house", "stonewall", "road")),
        CK(p_("What do people build with rocks?", "walls and houses", ["clouds", "rivers"])),
        ("idea", "Digging changes the land", ["When people dig up rocks, they change the **environment**. Trees are cut down. Animals **lose their habitat**."], ROWF("tree", "nest")),
        ("tip", "Sorting rocks with water", ["Shake soil in a jar of water and leave it. The big, heavy bits of rock fall to the bottom first."]),
        CK(p_("When people dig up a lot of rock, what can happen to animals there?", "They lose their habitat", ["They get more food", "Nothing changes"]))],
        [("rock", "the hard material of the land", "@rock"), ("dig", "make a hole in the ground", "@soil"), ("environment", "everything around us", "@tree"), ("build", "make a house, wall or road", "@brick")],
        [("a wall", "brick", "made from rock"), ("a bridge", "bridge", "made from rock"), ("a tower", "tower", "made from rock"), ("a pavement", "pavement", "made from rock"),
         ("a book", "book", "not made from rock"), ("a sock", "socks", "not made from rock"), ("a plastic bottle", "plasticbottle", "not made from rock"), ("a paper bag", "bag", "not made from rock")],
        [("made from rock", "Which one is made from ROCK?"), ("not made from rock", "Which one is NOT made from rock?")],
        [("Rocks are dug up from the ground.", True, "Then they are used for building."), ("Digging up rocks never changes the environment.", False, "It changes the land, and animals can lose their habitat."),
         ("People build walls with rock.", True, "Rock is hard and strong."), ("In a jar of water, the heavy bits of rock float to the top.", False, "The heavy bits fall to the bottom.")], ask="Is it made from rock?")
    L(b, "1.5", "How can we care for our environment?", "Find out how people can change the environment, and how we can care for it.", [
        ("idea", "People change the environment", ["People can **harm** the environment. **Litter** and **pollution** make the land and water dirty. This hurts plants and animals."], ROWF("waste", "pollution")),
        CK(p_("Which one harms the environment?", "dropping litter", ["planting a tree", "saving water"], pics=A("dropping litter:waste", "planting a tree:tree", "saving water:water"))),
        ("idea", "We can help", ["We can **care** for the environment. Put litter in the bin. **Recycle**. **Plant** trees. Turn off the tap to save water."], ROWF("recycle", "plant", "water")),
        ("tip", "Small things count", ["One person can help a little. A whole class can help a lot!"]),
        CK(p_("Which one helps the environment?", "recycling", ["throwing bottles in a river", "cutting down all the trees"], pics=A("recycling:recycle", "throwing bottles in a river:plasticbottle", "cutting down all the trees:log")))],
        [("litter", "waste dropped on the ground", "@waste"), ("pollution", "dirty air, land or water", "@pollution"), ("recycle", "make old things into new things", "@recycle"), ("care", "look after", "@kind")],
        [("planting trees", "tree", "good for the environment"), ("recycling", "recycle", "good for the environment"), ("saving water", "water", "good for the environment"), ("riding a bike", "bike", "good for the environment"),
         ("dropping litter", "waste", "bad for the environment"), ("polluting a river", "pollution", "bad for the environment"), ("leaving the lights on", "lamp", "bad for the environment"), ("throwing bottles in the sea", "plasticbottle", "bad for the environment")],
        [("good for the environment", "Which one is GOOD for the environment?"), ("bad for the environment", "Which one is BAD for the environment?")],
        [("Litter can hurt animals.", True, "Animals can eat it or get stuck in it."), ("Recycling helps the environment.", True, "It makes less waste."),
         ("Dropping litter in a river keeps it clean.", False, "Litter pollutes the water."), ("Children cannot help the environment.", False, "Everyone can help: use the bin, recycle, save water.")], ask="Is it good or bad for the environment?")
    U.append(b.u)
    # ------------------------------------------------------------------ 2 Forces and movement
    b = BUnit(2, "Forces and movement", "Physics", "Forces around us, and how forces change the shape, the speed and the direction of things.", 2, "science")
    L(b, "2.1", "Forces around us", "Know that forces can make things move and make things stop.", [
        ("idea", "Pushes and pulls", ["A **force** is a **push** or a **pull**. Forces are all around us. A push or a pull can make a thing **start to move**."], ROWF("trolley", "rope")),
        CK(p_("What is a force?", "a push or a pull", ["a colour", "a sound"])),
        ("idea", "Stopping", ["A force can also make a moving thing **stop**. When you catch a ball, your hands push on it and it stops."], ROWF("catch", "ball")),
        ("tip", "Work safely", ["When you test pushes and pulls, do not push people. Keep things on the table."]),
        CK(p_("You catch a ball. What does the force of your hands do?", "It stops the ball", ["It makes the ball bigger", "It makes the ball fly away"], pic="@catch"))],
        [("force", "a push or a pull", "@strong"), ("push", "a force that moves a thing away", "@trolley"), ("pull", "a force that moves a thing towards you", "@rope"), ("stop", "end the moving", "@catch")],
        [("pushing a trolley", "trolley", "a push"), ("kicking a ball", "kick", "a push"), ("throwing a ball", "throw", "a push"), ("closing a door", "door", "a push"),
         ("pulling a rope", "rope", "a pull"), ("pulling on boots", "boots", "a pull"), ("pulling a kite string", "kite", "a pull"), ("opening a bag", "bag", "a pull")],
        [("a push", "Which one is a PUSH?"), ("a pull", "Which one is a PULL?")],
        [("A force is a push or a pull.", True, "Those are the two kinds of force."), ("A force can stop a moving ball.", True, "Catching the ball stops it."),
         ("Things start to move with no force at all.", False, "A push or a pull is needed."), ("A pull moves a thing away from you.", False, "A pull moves it towards you.")], ask="Is it a push or a pull?")
    L(b, "2.2", "Changing shape", "Know that forces can change the shape of some objects.", [
        ("idea", "Forces change shapes", ["A force can change the **shape** of a thing. **Squash** a sponge. **Stretch** a rubber band. **Bend** a paper clip. **Twist** a cloth."], ROWF("sponge", "rubberband", "paperclip")),
        CK(p_("You pull a rubber band. What happens?", "It stretches", ["It breaks into sand", "It turns to water"], pic="@rubberband")),
        ("idea", "Back again, or not", ["Some things go **back** to their shape: a sponge, a spring. Some things **stay** in the new shape: clay."], ROWF("spring", "clay")),
        ("tip", "Measure", ["Roll some clay. Measure how long it is with cubes. Look for a **pattern** in your results."]),
        CK(p_("You squash clay and let go. What happens?", "It stays squashed", ["It jumps back to a ball", "It gets heavier"], pic="@clay"))],
        [("squash", "push to make flatter", "@sponge"), ("stretch", "pull to make longer", "@rubberband"), ("bend", "make a curve in it", "@paperclip"), ("twist", "turn the two ends different ways", "@socks")],
        [("a sponge", "sponge", "something that goes back to its shape"), ("a spring", "spring", "something that goes back to its shape"), ("a rubber band", "rubberband", "something that goes back to its shape"), ("a ball", "ball", "something that goes back to its shape"),
         ("clay", "clay", "something that stays in the new shape"), ("a paper clip", "paperclip", "something that stays in the new shape"), ("a sheet of paper", "paper", "something that stays in the new shape")],
        [("something that goes back to its shape", "Which one GOES BACK to its shape when you let go?"), ("something that stays in the new shape", "Which one STAYS in its new shape?")],
        [("A force can change the shape of clay.", True, "A push squashes it."), ("A sponge stays flat for ever after you squash it.", False, "A sponge goes back to its shape."),
         ("Stretching is done with a pull.", True, "We pull to stretch."), ("Forces cannot change shapes.", False, "Pushes and pulls can squash, stretch, bend and twist.")], ask="What happens when you let go?")
    L(b, "2.3", "Changing speed", "Find out how forces make things go faster or slower.", [
        ("idea", "Faster", ["A force can make a thing go **faster**. Push a swing again and it goes faster. A bigger push gives more **speed**."], ROWF("swing", "kick")),
        CK(p_("You push a moving swing again. What happens?", "It goes faster", ["It goes slower", "It stops"], pic="@swing")),
        ("idea", "Slower", ["A force can make a thing go **slower**. A push **against** the way it moves slows it down. Rough ground slows a rolling ball."], ROWF("ball", "grass")),
        ("tip", "Ask and test", ["Ask a question: what makes my toy car go faster? Then test your idea and look for a **pattern**."]),
        CK(p_("A ball rolls from a smooth floor on to long grass. What happens?", "It slows down", ["It speeds up", "It flies"], pic="@grass"))],
        [("speed", "how fast a thing moves", "@plane"), ("faster", "with more speed", "@rocket"), ("slower", "with less speed", "@snail"), ("pattern", "something that happens again and again", "@pattern")],
        [("a push from behind", "trolley", "something that speeds a thing up"), ("a hard kick", "kick", "something that speeds a thing up"), ("the wind behind a kite", "kite", "something that speeds a thing up"),
         ("long grass", "grass", "something that slows a thing down"), ("a push from the front", "catch", "something that slows a thing down"), ("thick sand", "sand", "something that slows a thing down")],
        [("something that speeds a thing up", "Which one makes a moving thing go FASTER?"), ("something that slows a thing down", "Which one makes a moving thing go SLOWER?")],
        [("A bigger push makes a thing go faster.", True, "More force, more speed."), ("Long grass makes a rolling ball go faster.", False, "Grass slows the ball down."),
         ("A force can slow a thing down.", True, "A push against the movement slows it."), ("Speed is how fast a thing moves.", True, "Fast things have a lot of speed.")], ask="Does it speed a thing up or slow it down?")
    L(b, "2.4", "Changing direction", "Find out how forces make things change direction.", [
        ("idea", "A new direction", ["A force can make a moving thing change **direction**: go a different way. Hit a ball with a bat and it flies the other way."], ROWF("hit", "ball")),
        CK(p_("A ball rolls to you. You kick it back. What has changed?", "its direction", ["its colour", "its material"], pic="@kick")),
        ("idea", "Push from the side", ["A push from the **side** makes a thing turn. The **wind** can push a kite to the left or to the right."], ROWF("kite", "windy")),
        ("tip", "Predict", ["Where will the ball go? **Predict** first, then test. Say if your prediction was correct."]),
        CK(p_("The wind pushes a kite from the side. What happens?", "The kite changes direction", ["The kite stops for ever", "The kite gets smaller"], pic="@kite"))],
        [("direction", "the way a thing is moving", "@symarrow"), ("turn", "change direction", "@turn"), ("wind", "moving air", "@windy"), ("predict", "say what you think will happen", "@symask")],
        [("hitting a ball with a racket", "racket", "a change of direction"), ("kicking a ball back", "kick", "a change of direction"), ("the wind turning a kite", "kite", "a change of direction"), ("turning a bike", "bike", "a change of direction"),
         ("a car going straight on", "car", "no change of direction"), ("a train on a straight track", "train", "no change of direction"), ("a ball falling straight down", "ball", "no change of direction")],
        [("a change of direction", "Which one shows a CHANGE of direction?"), ("no change of direction", "Which one keeps going the SAME way?")],
        [("A force can change the direction of a ball.", True, "A kick or a hit sends it a new way."), ("A push from the side makes a thing turn.", True, "It changes direction."),
         ("Direction is the colour of a thing.", False, "Direction is the way it is moving."), ("Only cars can change direction.", False, "Any moving thing can, when a force acts on it.")], ask="Does its direction change?")
    U.append(b.u)
    # ------------------------------------------------------------------ 3 Getting materials right
    b = BUnit(3, "Getting materials right", "Chemistry", "Natural and made materials, their properties, choosing the right material, testing materials, and changing materials.", 2, "science")
    L(b, "3.1", "Natural and made materials", "Know where materials come from, and which are natural and which are made.", [
        ("idea", "Natural materials", ["**Natural** materials come from plants, animals or the ground. **Wood** comes from trees. **Wool** comes from sheep. **Rock** comes from the ground."], ROWF("log", "wool", "rock")),
        CK(p_("Where does wool come from?", "sheep", ["trees", "the sea"], pics=A("sheep", "trees:tree", "the sea:sea"))),
        ("idea", "Made materials", ["People **make** some materials in factories. **Plastic**, **glass** and **paper** are made materials. Paper is made from wood. Glass is made from sand."], ROWF("plasticbottle", "window", "paper")),
        ("tip", "From natural to made", ["Made materials start from natural ones: sand becomes glass, wood becomes paper."]),
        CK(p_("Which material is made by people?", "plastic", ["wood", "rock"], pics=A("plastic:plasticbottle", "wood:log", "rock")))],
        [("natural", "from plants, animals or the ground", "@tree"), ("made", "made by people in a factory", "@factory"), ("wool", "soft hair from sheep", "@wool"), ("glass", "a hard material we can see through", "@window")],
        [("wood", "log", "a natural material"), ("wool", "wool", "a natural material"), ("rock", "rock", "a natural material"), ("cotton", "cotton", "a natural material"), ("sand", "sand", "a natural material"),
         ("plastic", "plasticbottle", "a made material"), ("glass", "window", "a made material"), ("paper", "paper", "a made material"), ("brick", "brick", "a made material")],
        [("a natural material", "Which one is a NATURAL material?"), ("a made material", "Which one is MADE by people?")],
        [("Wood is a natural material.", True, "It comes from trees."), ("Plastic grows on trees.", False, "Plastic is made in factories."),
         ("Paper is made from wood.", True, "Wood is the natural material it starts from."), ("Wool comes from the ground.", False, "Wool comes from sheep.")], ask="Is it natural or made?")
    L(b, "3.2", "Properties of materials", "Know that materials have more than one property.", [
        ("idea", "Properties", ["A **property** tells us what a material is like. Glass is **hard** and **see-through**. Wool is **soft** and **warm**. Metal is **hard** and **shiny**."], ROWF("window", "wool", "key")),
        CK(p_("Which material is see-through?", "glass", ["wood", "metal"], pics=A("glass:window", "wood:log", "metal:key"))),
        ("idea", "More words", ["A material can be **waterproof**: water cannot go through it. It can be **bendy** or **stiff**, **rough** or **smooth**."], ROWF("raincoat", "boots")),
        ("tip", "Ask and observe", ["Ask a question about a material. Then look, touch and test to find the answer."]),
        CK(p_("Which one is waterproof?", "a raincoat", ["a paper bag", "a wool sock"], pics=A("a raincoat:raincoat", "a paper bag:paper", "a wool sock:socks")))],
        [("property", "what a material is like", "@glasses"), ("waterproof", "water cannot go through it", "@raincoat"), ("see-through", "you can see through it", "@window"), ("stiff", "not easy to bend", "@ruler")],
        [("a raincoat", "raincoat", "waterproof"), ("boots", "boots", "waterproof"), ("an umbrella", "umbrella", "waterproof"), ("a plastic bottle", "plasticbottle", "waterproof"),
         ("a paper bag", "paper", "not waterproof"), ("a wool sock", "socks", "not waterproof"), ("a sponge", "sponge", "not waterproof"), ("a book", "book", "not waterproof")],
        [("waterproof", "Which one is WATERPROOF?"), ("not waterproof", "Which one is NOT waterproof?")],
        [("Glass is hard and see-through.", True, "Two properties of one material."), ("Wool is hard and shiny.", False, "Wool is soft and warm."),
         ("A material can have more than one property.", True, "Metal is hard and shiny."), ("Paper is waterproof.", False, "Water goes into paper.")], ask="Is it waterproof?")
    L(b, "3.3", "Using the right material", "Find out why a material is good for making some objects.", [
        ("idea", "The right material for the job", ["We choose a material for its **properties**. A window is made of **glass** because glass is see-through. A coat is made of **fabric** because fabric is soft and bendy."], ROWF("window", "coat")),
        CK(p_("Why is a window made of glass?", "Glass is see-through", ["Glass is soft", "Glass is bendy"], pic="@window")),
        ("idea", "The wrong material", ["A chair made of paper would break. A window made of wood would be dark! The wrong material does not do the job."], ROWF("chair", "paper")),
        ("tip", "Record it", ["Write the object, its material and the useful property in a **table**."]),
        CK(p_("Which material is best for a raincoat?", "plastic", ["paper", "wool"], pics=A("plastic:raincoat", "paper", "wool")))],
        [("useful", "good for a job", "@useful"), ("fabric", "soft material for clothes", "@fabric"), ("strong", "not easy to break", "@strong"), ("choose", "pick the best one", "@sympoint")],
        [("a glass window", "window", "a good choice of material"), ("a metal key", "key", "a good choice of material"), ("a wooden chair", "chair", "a good choice of material"), ("a plastic raincoat", "raincoat", "a good choice of material"),
         ("a paper umbrella", "umbrella", "a bad choice of material"), ("a glass ball to kick", "ball", "a bad choice of material"), ("a paper boat for the sea", "boat", "a bad choice of material"), ("wool boots for the rain", "boots", "a bad choice of material")],
        [("a good choice of material", "Which one is a GOOD choice of material?"), ("a bad choice of material", "Which one is a BAD choice of material?")],
        [("Glass is good for windows because it is see-through.", True, "Light comes in and we can see out."), ("Paper is a good material for an umbrella.", False, "Paper is not waterproof."),
         ("We choose a material for its properties.", True, "The properties must fit the job."), ("A chair made of paper would be strong.", False, "Paper is not strong enough.")], ask="Is the material a good choice?")
    L(b, "3.4", "Testing materials", "Test materials to find out their properties, and make predictions.", [
        ("idea", "A test", ["We can **test** materials. Which one is the most waterproof? Which one is the strongest? First we **predict**. Then we test."], ROWF("water", "paper", "fabric")),
        CK(p_("What do we do before a test?", "predict what will happen", ["throw the things away", "go home"])),
        ("idea", "A fair test", ["In a **fair test** we change only **one** thing. To test materials, we use the same amount of water on each material."], ROWF("cup", "cup", "cup")),
        ("tip", "Measure and show", ["Measure with bricks or counters. Show the results in a **block graph**."]),
        CK(p_("Ben pours water on plastic and on paper. Which one lets the water through?", "paper", ["plastic"], pics=A("paper", "plastic:plasticbottle")))],
        [("test", "try it to find out", "@check"), ("predict", "say what you think will happen", "@symask"), ("fair", "the same for each one", "@fair"), ("result", "what you found out", "@result")],
        [("using the same amount of water each time", "water", "fair"), ("testing each material for the same time", "clock", "fair"), ("using pieces of the same size", "ruler", "fair"),
         ("using more water on one material", "water", "not fair"), ("testing one material for longer", "clock", "not fair"), ("using a big piece and a tiny piece", "big", "not fair")],
        [("fair", "Which one makes the test FAIR?"), ("not fair", "Which one makes the test NOT fair?")],
        [("We predict before we test.", True, "Then we see if we were right."), ("In a fair test we change everything at once.", False, "We change only one thing."),
         ("A block graph can show our results.", True, "It makes them easy to compare."), ("Water goes through plastic more easily than through paper.", False, "Plastic is waterproof. Paper is not.")], ask="Is that fair or not fair?")
    L(b, "3.5", "Changing materials", "Find out how to change some materials by heating, cooling, bending and squashing.", [
        ("idea", "Changing shape", ["We can change the **shape** of some materials by **bending**, **twisting**, **squashing** or **stretching** them."], ROWF("clay", "paperclip", "rubberband")),
        CK(p_("How can you change the shape of clay?", "squash it", ["look at it", "name it"], pic="@clay")),
        ("idea", "Heating and cooling", ["**Heating** can change a material. Ice **melts** into water. Chocolate melts too. **Cooling** changes it back: water **freezes** into ice."], ROWF("icecube", "water")),
        ("tip", "Solid and liquid", ["Ice is a **solid**: it keeps its shape. Water is a **liquid**: it flows and can be poured."]),
        CK(p_("What happens to ice when it gets warm?", "It melts", ["It freezes", "It gets harder"], pic="@icecube"))],
        [("melt", "change from solid to liquid when warm", "@icecube"), ("freeze", "change from liquid to solid when cold", "@freeze"), ("solid", "it keeps its shape", "@rock"), ("liquid", "it flows and can be poured", "@water")],
        [("ice", "icecube", "a solid"), ("a rock", "rock", "a solid"), ("a brick", "brick", "a solid"), ("a key", "key", "a solid"), ("a spoon", "spoon", "a solid"),
         ("water", "water", "a liquid"), ("milk", "milk", "a liquid"), ("soup", "soup", "a liquid")],
        [("a solid", "Which one is a SOLID?"), ("a liquid", "Which one is a LIQUID?")],
        [("Ice melts when it gets warm.", True, "It changes into water."), ("Water freezes when it gets very cold.", True, "It changes into ice."),
         ("A liquid keeps its own shape.", False, "A liquid flows and takes the shape of its cup."), ("We cannot change the shape of clay.", False, "We can squash, bend and twist clay.")], ask="Is it a solid or a liquid?")
    U.append(b.u)
    # ------------------------------------------------------------------ 4 Humans and animals grow
    b = BUnit(4, "Humans and animals grow", "Biology", "Comparing animals, how humans and animals change as they grow, inherited characteristics, keeping healthy, and teeth.", 2, "science")
    L(b, "4.1", "Comparing animals", "Find out how animals look similar and different.", [
        ("idea", "Similar and different", ["Animals can be **similar**. A bird and a duck both have **wings** and **feathers**. Animals can be **different**. A fish has **fins**. A dog has **legs** and **fur**."], ROWF("bird", "duck", "fish", "dog")),
        CK(p_("Which two animals both have wings?", "a bird and a duck", ["a fish and a dog", "a cat and a frog"])),
        ("idea", "Count and compare", ["We can compare animals by counting **legs**: a bird has 2, a dog has 4, an ant has 6, a spider has 8. We can show the numbers in a **block graph**."], ROWF("bird", "dog", "ant", "spider")),
        ("tip", "Tally first", ["Count with a **tally chart**. Then draw the block graph."]),
        CK(p_("How many legs does a spider have?", "8", ["4", "6"], pic="@spider"))],
        [("similar", "nearly the same", "@symboth"), ("different", "not the same", "@compare"), ("fur", "soft hair on an animal", "@fur"), ("wing", "the part a bird flies with", "@bird")],
        [("a dog", "dog", "an animal with four legs"), ("a cat", "cat", "an animal with four legs"), ("a horse", "horse", "an animal with four legs"), ("a cow", "cow", "an animal with four legs"), ("a sheep", "sheep", "an animal with four legs"),
         ("a bird", "bird", "an animal with two legs"), ("a duck", "duck", "an animal with two legs"), ("a hen", "hen", "an animal with two legs"), ("a penguin", "penguin", "an animal with two legs")],
        [("an animal with four legs", "Which animal has FOUR legs?"), ("an animal with two legs", "Which animal has TWO legs?")],
        [("A bird and a duck both have wings.", True, "They are similar in that way."), ("A fish has legs and fur.", False, "A fish has fins and scales."),
         ("A spider has 8 legs.", True, "Count them: eight."), ("All animals look the same.", False, "Animals are similar in some ways and different in others.")], ask="How many legs does it have?")
    L(b, "4.2", "Growing", "Know how humans and other animals change as they grow.", [
        ("idea", "Humans grow", ["Humans **grow** and **change**. A **baby** becomes a **toddler**, then a **child**, then a **teenager**, then an **adult**."], ROWF("baby", "toddler", "boy", "teenager", "adult")),
        CK(p_("What does a baby grow into first?", "a toddler", ["an adult", "an old person"], pics=A("a toddler:toddler", "an adult:adult", "an old person:elderly"))),
        ("idea", "Animals grow", ["Animals grow too. A **kitten** grows into a cat. A **chick** grows into a hen. A **tadpole** changes a lot: it grows into a frog."], ROWF("kitten", "cat", "tadpole", "frog")),
        ("tip", "Measure", ["We get **taller** as we grow. Measure your height and show the class results in a block graph."]),
        CK(p_("What does a tadpole grow into?", "a frog", ["a fish", "a duck"], pics=A("a frog:frog", "a fish:fish", "a duck:duck")))],
        [("grow", "get bigger", "@tall"), ("adult", "a grown-up", "@adult"), ("young", "a baby animal", "@chick"), ("change", "become different", "@butterfly")],
        [("a baby", "baby", "young"), ("a kitten", "kitten", "young"), ("a puppy", "puppy", "young"), ("a chick", "chick", "young"), ("a lamb", "lamb", "young"), ("a tadpole", "tadpole", "young"),
         ("a cat", "cat", "adult"), ("a dog", "dog", "adult"), ("a hen", "hen", "adult"), ("a sheep", "sheep", "adult"), ("a frog", "frog", "adult")],
        [("young", "Which one is a YOUNG animal?"), ("adult", "Which one is an ADULT animal?")],
        [("A kitten grows into a cat.", True, "The kitten is the young cat."), ("A tadpole grows into a fish.", False, "A tadpole grows into a frog."),
         ("Humans get taller as they grow.", True, "A child is taller than a baby."), ("A chick grows into a duck.", False, "A chick grows into a hen.")], ask="Is it young or adult?")
    L(b, "4.3", "Inheriting characteristics", "Find out why animals look similar to their parents.", [
        ("idea", "Like our parents", ["Children often **look like** their parents. They can have the same eye colour or the same hair. We **inherit** these things from our parents."], ROWF("mother", "father", "baby")),
        CK(p_("Chen has a round face like her dad. Where did she get it from?", "She inherited it from her dad", ["She bought it", "She learned it at school"])),
        ("idea", "Characteristics", ["Things like eye colour, hair colour and the shape of your nose are **characteristics**. Young animals inherit characteristics too: a kitten looks like its mother."], ROWF("cat", "kitten")),
        ("tip", "Not everything", ["We do not inherit everything. You **learn** to read and to ride a bike."]),
        CK(p_("Which one do we inherit from our parents?", "eye colour", ["our favourite game", "our school bag"], pics=A("eye colour:eyes", "our favourite game:ball", "our school bag:bag")))],
        [("inherit", "get from your parents when you are born", "@inherit"), ("characteristic", "something about how you look", "@eyes"), ("parent", "a mother or a father", "@mother"), ("similar", "nearly the same", "@symboth")],
        [("eye colour", "eyes", "something we inherit"), ("the shape of our nose", "nose", "something we inherit"), ("the shape of our ears", "ears", "something we inherit"), ("the size of our feet", "feet", "something we inherit"),
         ("riding a bike", "bike", "something we learn"), ("reading", "read", "something we learn"), ("writing", "write", "something we learn"), ("swimming", "swim", "something we learn")],
        [("something we inherit", "Which one do we INHERIT from our parents?"), ("something we learn", "Which one do we LEARN?")],
        [("We inherit eye colour from our parents.", True, "It is a characteristic."), ("We inherit how to read.", False, "We learn to read."),
         ("A kitten looks like its parents.", True, "It inherits their characteristics."), ("Children never look like their parents.", False, "Children often look like their parents.")], ask="Do we inherit it or learn it?")
    L(b, "4.4", "Keeping healthy", "Find out how to keep healthy, and why we sometimes get ill.", [
        ("idea", "Stay healthy", ["To stay **healthy** we need good **food**, clean **water**, **exercise** and **sleep**. We also keep **clean**."], ROWF("apple", "run", "sleep")),
        CK(p_("Which one helps you stay healthy?", "exercise", ["no sleep", "only sweets"], pics=A("exercise:run", "no sleep:night", "only sweets:sweets"))),
        ("idea", "Germs", ["Tiny **germs** can make us **ill**. We wash our hands with soap to wash germs away. When we are ill, we rest, and a doctor can help."], ROWF("germs", "hands", "water")),
        ("tip", "Food groups", ["Eat a mix: fruit and vegetables, bread and rice, milk, and a little meat, fish or beans."]),
        CK(p_("Why do we wash our hands?", "to wash germs away", ["to make them cold", "to grow taller"], pic="@hands"))],
        [("healthy", "well, not ill", "@healthy"), ("germs", "tiny things that can make us ill", "@germs"), ("exercise", "moving the body to keep fit", "@run"), ("ill", "not well", "@hospital")],
        [("eating fruit", "apple", "good for health"), ("drinking water", "water", "good for health"), ("running and playing", "run", "good for health"), ("sleeping well", "sleep", "good for health"), ("washing hands", "hands", "good for health"),
         ("eating only sweets", "sweets", "bad for health"), ("eating chips every day", "chips", "bad for health"), ("too much screen time", "screentime", "bad for health"), ("never sleeping", "night", "bad for health")],
        [("good for health", "Which one is GOOD for your health?"), ("bad for health", "Which one is BAD for your health?")],
        [("Exercise helps us stay healthy.", True, "Moving keeps the body strong."), ("Germs can make us ill.", True, "That is why we wash our hands."),
         ("Sweets are the best food for every meal.", False, "We need a mix of healthy foods."), ("We never need sleep.", False, "Sleep helps the body rest and grow.")], ask="Is it good or bad for your health?")
    L(b, "4.5", "Teeth", "Know the types of teeth and how to look after them.", [
        ("idea", "Types of teeth", ["We have different **teeth**. The flat front teeth **cut** food. The pointed teeth **tear** food. The big back teeth **chew** food."], {"kind": "scene", "h": 225, "boxes": [[10, 60, 460, 60, "#F08A8A"], [20, 112, 66, 58, "#FFFFFF", "#555555"], [92, 112, 66, 58, "#FFFFFF", "#555555"], [164, 100, 34, 30, "#FFFFFF"], [204, 100, 34, 70, "#FFFFFF", "#555555"], [242, 100, 34, 70, "#FFFFFF", "#555555"], [282, 100, 34, 30, "#FFFFFF"], [322, 112, 66, 58, "#FFFFFF", "#555555"], [394, 112, 66, 58, "#FFFFFF", "#555555"]], "lines": [[36.5, 113, 36.5, 104, "#FFFFFF", 18], [69.5, 113, 69.5, 104, "#FFFFFF", 18], [108.5, 113, 108.5, 104, "#FFFFFF", 18], [141.5, 113, 141.5, 104, "#FFFFFF", 18], [167, 128, 181.0, 182, "#FFFFFF", 6], [170, 128, 181.0, 182, "#FFFFFF", 6], [173, 128, 181.0, 182, "#FFFFFF", 6], [176, 128, 181.0, 182, "#FFFFFF", 6], [179, 128, 181.0, 182, "#FFFFFF", 6], [182, 128, 181.0, 182, "#FFFFFF", 6], [185, 128, 181.0, 182, "#FFFFFF", 6], [188, 128, 181.0, 182, "#FFFFFF", 6], [191, 128, 181.0, 182, "#FFFFFF", 6], [194, 128, 181.0, 182, "#FFFFFF", 6], [164, 101, 164, 128, "#555555", 3], [198, 101, 198, 128, "#555555", 3], [164, 128, 181.0, 184, "#555555", 3], [198, 128, 181.0, 184, "#555555", 3], [285, 128, 299.0, 182, "#FFFFFF", 6], [288, 128, 299.0, 182, "#FFFFFF", 6], [291, 128, 299.0, 182, "#FFFFFF", 6], [294, 128, 299.0, 182, "#FFFFFF", 6], [297, 128, 299.0, 182, "#FFFFFF", 6], [300, 128, 299.0, 182, "#FFFFFF", 6], [303, 128, 299.0, 182, "#FFFFFF", 6], [306, 128, 299.0, 182, "#FFFFFF", 6], [309, 128, 299.0, 182, "#FFFFFF", 6], [312, 128, 299.0, 182, "#FFFFFF", 6], [282, 101, 282, 128, "#555555", 3], [316, 101, 316, 128, "#555555", 3], [282, 128, 299.0, 184, "#555555", 3], [316, 128, 299.0, 184, "#555555", 3], [338.5, 113, 338.5, 104, "#FFFFFF", 18], [371.5, 113, 371.5, 104, "#FFFFFF", 18], [410.5, 113, 410.5, 104, "#FFFFFF", 18], [443.5, 113, 443.5, 104, "#FFFFFF", 18]], "text": [["chew", 89, 204, 19], ["tear", 181, 204, 19], ["cut", 240, 204, 19], ["tear", 299, 204, 19], ["chew", 391, 204, 19]]}),
        CK(p_("What do the big back teeth do?", "chew food", ["cut food", "smell food"], pic="@teeth")),
        ("idea", "Look after your teeth", ["**Brush** your teeth two times a day. Do not eat too many **sugary** foods. Sugar helps to make holes in teeth."], ROWF("toothbrush", "sweets")),
        ("tip", "Two sets", ["Children have **milk teeth**. They fall out, and **adult teeth** grow."]),
        CK(p_("Which one is bad for your teeth?", "lots of sweets", ["milk", "a carrot"], pics=A("lots of sweets:sweets", "milk", "a carrot:carrot")))],
        [("tooth", "one of the hard white things in the mouth", "@tooth"), ("brush", "clean with a toothbrush", "@toothbrush"), ("chew", "break up food with the teeth", "@teeth"), ("sugar", "what makes food sweet", "@sugar")],
        [("brushing teeth", "toothbrush", "good for teeth"), ("drinking milk", "milk", "good for teeth"), ("eating a carrot", "carrot", "good for teeth"), ("eating an apple", "apple", "good for teeth"), ("drinking water", "water", "good for teeth"),
         ("eating lots of sweets", "sweets", "bad for teeth"), ("eating cake every day", "cake", "bad for teeth"), ("lots of sugar", "sugar", "bad for teeth")],
        [("good for teeth", "Which one is GOOD for your teeth?"), ("bad for teeth", "Which one is BAD for your teeth?")],
        [("We should brush our teeth two times a day.", True, "In the morning and at night."), ("Sugar is good for teeth.", False, "Sugar helps to make holes in teeth."),
         ("The back teeth chew food.", True, "They are big and flat on top."), ("Milk teeth stay for ever.", False, "They fall out and adult teeth grow.")], ask="Is it good or bad for your teeth?")
    U.append(b.u)
    # ------------------------------------------------------------------ 5 Light
    b = BUnit(5, "Light", "Physics", "Light sources, darkness, and how shadows move as the Sun seems to move across the sky.", 2, "science")
    L(b, "5.1", "Light sources", "Find different light sources, including the Sun.", [
        ("idea", "What gives light?", ["A thing that gives out its own light is a **light source**. The **Sun** is a light source. A lamp, a torch and a candle are light sources too."], ROWF("sun", "lamp", "candle")),
        CK(p_("Which one is a light source?", "a torch", ["a book", "a rock"], pics=A("a torch:torch", "a book:book", "a rock:rock"))),
        ("idea", "Not light sources", ["A mirror and the Moon look bright, but they do **not** make light. They only send back light from a light source."], ROWF("mirror", "moon")),
        ("mistake", "The Moon", ["The Moon is **not** a light source. We see it because light from the Sun shines on it."]),
        CK(p_("Which one is NOT a light source?", "a mirror", ["a candle", "the Sun"], pics=A("a mirror:mirror", "a candle:candle", "the Sun:sun")))],
        [("light source", "a thing that gives out light", "@bulb"), ("Sun", "our biggest light source", "@sun"), ("torch", "a light you hold in your hand", "@torch"), ("shine", "give out light", "@sparkle")],
        [("the Sun", "sun", "a light source"), ("a lamp", "lamp", "a light source"), ("a torch", "torch", "a light source"), ("a candle", "candle", "a light source"), ("a fire", "fire", "a light source"), ("a star", "star", "a light source"),
         ("a mirror", "mirror", "not a light source"), ("the Moon", "moon", "not a light source"), ("a book", "book", "not a light source"), ("a rock", "rock", "not a light source"), ("a window", "window", "not a light source")],
        [("a light source", "Which one is a LIGHT SOURCE?"), ("not a light source", "Which one is NOT a light source?")],
        [("The Sun is a light source.", True, "It gives out its own light."), ("The Moon makes its own light.", False, "The Moon sends back light from the Sun."),
         ("A candle is a light source.", True, "The flame gives out light."), ("A mirror is a light source.", False, "A mirror only sends light back.")], ask="Is it a light source?")
    L(b, "5.2", "Darkness", "Know that with little or no light there is darkness.", [
        ("idea", "No light", ["When there is **no light**, it is **dark**. We call this **darkness**. In darkness we cannot see."], ROWF("night", "cave")),
        CK(p_("What is darkness?", "no light", ["a lot of light", "a kind of colour paint"])),
        ("idea", "We need light to see", ["We see things when **light** shines on them. At night there is little light, so we use a lamp or a torch."], ROWF("torch", "eyes")),
        ("tip", "Find the pattern", ["Look into a box through a small hole. Open the lid a little, then more. More light: you see more. Write it in a table."]),
        CK(p_("You are in a dark cave. What helps you to see?", "a torch", ["a hat", "a spoon"], pics=A("a torch:torch", "a hat:hat", "a spoon:spoon")))],
        [("darkness", "when there is no light", "@night"), ("dark", "with little or no light", "@cave"), ("light", "it lets us see", "@bulb"), ("see", "use the eyes", "@eyes")],
        [("a cave", "cave", "a dark place"), ("a closed box", "box", "a dark place"), ("a room at night with no lamp", "night", "a dark place"), ("under the bed covers", "bed", "a dark place"),
         ("a sunny garden", "garden", "a light place"), ("a room with the lamp on", "lamp", "a light place"), ("a sunny beach", "sunny", "a light place"), ("a playground in the day", "playground", "a light place")],
        [("a dark place", "Which one is a DARK place?"), ("a light place", "Which one is a LIGHT place?")],
        [("Darkness means there is no light.", True, "With no light, it is dark."), ("We can see well with no light at all.", False, "We need light to see."),
         ("A torch helps us see in the dark.", True, "It is a light source."), ("It is always dark in the daytime.", False, "In the daytime the Sun gives us light.")], ask="Is it a dark place or a light place?")
    L(b, "5.3", "Shadows on the move", "Find out how shadows change as the Sun seems to move during the day.", [
        ("idea", "Shadows", ["When a thing **blocks** the light, there is a dark shape behind it: a **shadow**. Your body blocks the Sun's light and makes a shadow."], ROWF("sun", "boy", "shadow")),
        CK(p_("What makes a shadow?", "a thing that blocks the light", ["a thing that is wet", "a thing that is loud"], pic="@shadow")),
        ("idea", "The Sun seems to move", ["In the morning the Sun is **low**, so shadows are **long**. At midday the Sun is **high**, so shadows are **short**. The Sun **seems** to move because the Earth turns."], ROWF("dawn", "sunny")),
        ("tip", "Draw a diagram", ["A **diagram** is a simple drawing with **labels**. Draw the Sun, the stick and its shadow, and label them."]),
        CK(p_("When are shadows shortest?", "at midday", ["in the early morning", "in the evening"]))],
        [("shadow", "a dark shape where light is blocked", "@shadow"), ("block", "stop from going through", "@door"), ("midday", "the middle of the day", "@sunny"), ("diagram", "a simple drawing with labels", "@sketch")],
        [("a tree", "tree", "something that makes a shadow"), ("a boy", "boy", "something that makes a shadow"), ("a wall", "brick", "something that makes a shadow"), ("a book", "book", "something that makes a shadow"), ("a ball", "ball", "something that makes a shadow"),
         ("a clean window", "window", "something light goes through"), ("clear water", "water", "something light goes through"), ("glasses", "glasses", "something light goes through")],
        [("something that makes a shadow", "Which one makes a dark SHADOW?"), ("something light goes through", "Which one does light go THROUGH?")],
        [("A shadow forms when a thing blocks the light.", True, "The light cannot go through it."), ("Shadows are longest at midday.", False, "At midday the Sun is high and shadows are short."),
         ("The Sun seems to move across the sky in a day.", True, "It seems to move because the Earth turns."), ("A clean window makes a very dark shadow.", False, "Light goes through glass.")], ask="Does it make a shadow, or does light go through it?")
    U.append(b.u)
    # ------------------------------------------------------------------ 6 Electricity
    b = BUnit(6, "Electricity", "Physics", "Where we use electricity, keeping safe with electricity, and making simple circuits.", 2, "science")
    L(b, "6.1", "Where do we use electricity?", "Find the different ways we use electricity.", [
        ("idea", "Electricity at home", ["Many things need **electricity** to work. A lamp, a TV, a fan and a computer use electricity."], ROWF("lamp", "tv", "computer")),
        CK(p_("Which one needs electricity to work?", "a TV", ["a book", "a ball"], pics=A("a TV:tv", "a book:book", "a ball:ball"))),
        ("idea", "Mains and batteries", ["Some things get electricity from a **plug** in the wall. This is **mains** electricity. Some things use a **battery**: a torch, a toy robot."], ROWF("plug", "battery", "torch")),
        ("tip", "Look around", ["Count the things in your classroom that use electricity."]),
        CK(p_("Which one works with a battery?", "a torch", ["a spoon", "a chair"], pics=A("a torch:torch", "a spoon:spoon", "a chair:chair")))],
        [("electricity", "it makes lamps and machines work", "@lightning"), ("battery", "a small store of electricity", "@battery"), ("plug", "it joins a machine to the wall socket", "@plug"), ("mains", "electricity from the wall socket", "@socket")],
        [("a lamp", "lamp", "something that uses electricity"), ("a TV", "tv", "something that uses electricity"), ("a computer", "computer", "something that uses electricity"), ("a fan", "fan", "something that uses electricity"), ("a phone", "phone", "something that uses electricity"), ("a torch", "torch", "something that uses electricity"),
         ("a book", "book", "something that does not use electricity"), ("a ball", "ball", "something that does not use electricity"), ("a spoon", "spoon", "something that does not use electricity"), ("a chair", "chair", "something that does not use electricity"), ("a kite", "kite", "something that does not use electricity")],
        [("something that uses electricity", "Which one USES electricity?"), ("something that does not use electricity", "Which one does NOT use electricity?")],
        [("A TV needs electricity to work.", True, "It plugs into the wall."), ("A book needs a battery.", False, "A book needs no electricity."),
         ("A torch uses a battery.", True, "The battery stores electricity."), ("Nothing in a house uses electricity.", False, "Lamps, TVs, fans and fridges all use it.")], ask="Does it use electricity?")
    L(b, "6.2", "Keep safe with electricity", "Find out how to keep safe with electricity.", [
        ("idea", "Mains electricity is dangerous", ["**Mains** electricity is strong. It can **hurt** you badly. Never put your fingers or any thing into a **socket**."], ROWF("socket", "plug")),
        CK(p_("Which one is dangerous?", "putting a fork in a socket", ["reading by a lamp", "watching TV"], pic="@socket")),
        ("idea", "Water and wires", ["Never touch a switch or a plug with **wet hands**. Do not touch broken **wires**. Ask an adult for help."], ROWF("water", "hands", "wire")),
        ("tip", "Batteries are safer", ["Small batteries are safe for our circuits. But never put a battery in your mouth."]),
        CK(p_("Your hands are wet. What should you do before you touch a switch?", "dry your hands", ["touch it quickly", "wet the switch too"], pic="@switchon"))],
        [("safe", "not dangerous", "@helmet"), ("dangerous", "it can hurt you", "@lightning"), ("socket", "where a plug goes in the wall", "@socket"), ("wire", "a long thin piece of metal for electricity", "@wire")],
        [("using a lamp to read", "lamp", "safe"), ("asking an adult to plug things in", "adult", "safe"), ("drying your hands first", "hands", "safe"), ("using a battery torch", "torch", "safe"),
         ("touching a socket with wet hands", "socket", "dangerous"), ("putting things into a socket", "plug", "dangerous"), ("touching a broken wire", "wire", "dangerous"), ("using a phone in the bath", "phone", "dangerous")],
        [("safe", "Which one is SAFE?"), ("dangerous", "Which one is DANGEROUS?")],
        [("Mains electricity can hurt you.", True, "It is very strong."), ("It is safe to touch a plug with wet hands.", False, "Water and electricity are dangerous together."),
         ("We should never put things into a socket.", True, "Only plugs go into sockets, and an adult can help."), ("A broken wire is safe to touch.", False, "Tell an adult. Do not touch it.")], ask="Is it safe or dangerous?")
    L(b, "6.3", "Making circuits", "Make simple circuits with cells, wires and lamps.", [
        ("idea", "A circuit", ["A **circuit** is a path for electricity. It needs a **cell** (a battery), **wires** and a **lamp**. The path must go all the way round."], ROWF("battery", "wire", "bulb")),
        CK(p_("What gives the electricity in a circuit?", "the cell", ["the wire", "the table"], pics=A("the cell:battery", "the wire:wire", "the table:table"))),
        ("idea", "No gaps", ["If there is a **gap** in the circuit, the lamp does **not** light. A **switch** opens and closes a gap. Close the switch: the lamp lights."], ROWF("switchon", "bulb")),
        ("tip", "Predict and test", ["Look at a circuit. Will the lamp light? **Predict**, then test. Look for a pattern in your results."]),
        CK(p_("There is a gap in the circuit. What happens to the lamp?", "It does not light", ["It gets brighter", "It lights and never stops"], pic="@bulb"))],
        [("circuit", "a path for electricity", "@wire"), ("cell", "a single battery", "@battery"), ("lamp", "it lights up in a circuit", "@bulb"), ("switch", "it opens and closes a circuit", "@switchon")],
        [("a cell", "battery", "a part of a circuit"), ("a wire", "wire", "a part of a circuit"), ("a lamp", "bulb", "a part of a circuit"), ("a switch", "switchon", "a part of a circuit"),
         ("a leaf", "leaf", "not a part of a circuit"), ("a sock", "socks", "not a part of a circuit"), ("a book", "book", "not a part of a circuit"), ("a cake", "cake", "not a part of a circuit")],
        [("a part of a circuit", "Which one is a PART of a circuit?"), ("not a part of a circuit", "Which one is NOT a part of a circuit?")],
        [("A circuit needs a cell, wires and a lamp.", True, "The cell gives the electricity."), ("The lamp lights when there is a gap in the circuit.", False, "The path must be complete, with no gaps."),
         ("A switch can turn a lamp on and off.", True, "It closes and opens the circuit."), ("A circuit works with no cell.", False, "With no cell there is no electricity.")], ask="Is it a part of a circuit?")
    U.append(b.u)
    return U


TITLES = {1: ["Living things", "Sound", "Materials in my world", "The Earth", "Humans", "Forces"],
          2: ["Environments and habitats", "Forces and movement", "Getting materials right", "Humans and animals grow", "Light", "Electricity"]}
