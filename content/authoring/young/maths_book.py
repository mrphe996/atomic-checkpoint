# -*- coding: utf-8 -*-
"""Cambridge Primary Mathematics Stages 1 and 2, in the order of the Learner's Books (2nd edition): the same units and lessons,
with Camday's own teaching, pictures and questions. Stage 1: 16 units, 31 lessons. Written by the Camday teaching team."""
from bookkit import *

E = lambda e, n, **k: dict({"kind": "emojis", "groups": [[e, n]]}, **k)
TF = lambda n, of=10: {"kind": "tenframe", "n": n, "of": of}
NL = lambda mark, hi=10, lo=0: {"kind": "numline", "min": lo, "max": hi, "mark": mark}
CK = lambda f: ("check", f)
n_ = lambda q, a, w, **k: (lambda o: NUMS(q, a, w, o=o, **k))
p_ = lambda q, a, w, **k: (lambda o: PIC(q, a, [(x, "") if isinstance(x, str) else x for x in w], o=o, **k))
T2 = {"kind": "ctable"}


def stage1():
    U = []
    # ------------------------------------------------------------------ 1 Numbers to 10
    b = BUnit(1, "Numbers to 10", "Number", "Counting sets of objects, saying, reading and writing numbers to 10, comparing numbers, number words, and odd and even numbers.", 1)
    b.lesson("1.1", "Counting sets of objects", "Count up to 10 objects, touching each one once.", [
        ("idea", "Count each one once", ["When we **count**, we touch each thing **once** and say one number for each: one, two, three… The **last number** we say tells us **how many** are in the set."], E("@apple", 5)),
        CK(n_("How many apples are there?", 5, [4, 6], fig=E("@apple", 5))),
        ("idea", "The ten frame", ["A **ten frame** has two rows of 5. A full row is **5**. A full frame is **10**. We can see how many without counting every dot."], TF(7)),
        ("tip", "Line them up", ["If the things are muddled, move each one into a line as you count it. Then you do not count it twice."]),
        CK(n_("How many dots are in the ten frame?", 7, [6, 8], fig=TF(7)))],
        [("count", "say one number for each thing", "@one"), ("set", "a group of things", "@blocks"), ("ten", "the number after nine", "@ten"), ("how many", "the number of things in a set", "@hands")],
        [W(t_count), W(t_frame), W(t_count, 3, 10, per=10), q_next(0, 10)],
        [W(t_missing), q_estimate(), claim(lambda r: (lambda n, off: (f"There are {n + off} stars.", off == 0, f"There are {n}. Touch each star once as you count." if off else f"Yes, there are {n}.", E("@star", n)))(r.randint(3, 9), r.choice([0, 1, -1])))])
    b.lesson("1.2", "Say, read and write numbers to 10", "Say, read and write the numbers from 0 to 10 in order.", [
        ("idea", "Numbers in order", ["We say the numbers in the same **order** every time: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10. Each number is **one more** than the number before it."], NL(4)),
        CK(n_("Which number comes just after 6?", 7, [5, 8], fig=NL(6))),
        ("idea", "Zero", ["**Zero** means **none**. If there are no apples on the plate, we write **0**."], None),
        ("mistake", "6 and 9", ["6 and 9 look alike. **6** has its circle at the bottom. **9** has its circle at the top."]),
        CK(n_("Which number is missing? 3, 4, ?, 6", 5, [7, 2]))],
        [("number", "it tells us how many", "@one"), ("zero", "none at all", "@box"), ("after", "the next one when we count", "@symarrow"), ("before", "the one just behind", "@left")],
        [q_next(0, 10), W(t_missing), W(t_numline), W(t_count, 0, 10)],
        [W(t_missing, 0, 10), q_seq(1, 10), claim(lambda r: (lambda n: (f"{n + 1} comes just before {n}.", False, f"{n + 1} comes just after {n}. {n - 1} comes just before {n}.", NL(n)) if r.random() < 0.5 else (f"{n + 1} comes just after {n}.", True, f"Count on one from {n}: {n + 1}.", NL(n)))(r.randint(1, 8)))])
    b.lesson("1.3", "Comparing numbers", "Compare two sets or two numbers using more, fewer and the same.", [
        ("idea", "More and fewer", ["Match the things **one to one**. The set with some left over has **more**. The other set has **fewer**. If none are left over, the sets are **the same**."], {"kind": "emojis", "groups": [["@dog", 6], ["@ball", 4]], "per": 10}),
        CK(p_("Are there more dogs or more balls?", "dogs", ["balls"], pics={"dogs": "@dog", "balls": "@ball"}, fig={"kind": "emojis", "groups": [["@dog", 6], ["@ball", 4]], "per": 10})),
        ("idea", "On the number line", ["On a number line, the number further to the **right** is **larger**. 8 is larger than 3."], NL(8)),
        ("mistake", "Big things are not more", ["Three elephants are not 'more' than five mice. Count the things. Do not look at how big they are."]),
        CK(p_("Which number is larger: 3 or 8?", "8", [("3", "3 comes before 8 when we count.")]))],
        [("more", "a bigger number of things", "@big"), ("fewer", "a smaller number of things", "@small"), ("the same", "equal, not more and not fewer", "@balance"), ("compare", "look at two sets to see which has more", "@glasses")],
        [W(t_compare_groups), W(t_bigger), q_equal(), W(t_more_less), W(t_numline)],
        [W(t_difference, 8), claim(lambda r: (lambda a, c: (f"{a} is more than {c}.", a > c, f"{max(a, c)} is more, because it comes after {min(a, c)} when we count.", None))(*r.sample(range(0, 11), 2))), W(t_missing)])
    b.lesson("1.4", "Number words", "Read the number words from zero to ten and match them to numbers.", [
        ("idea", "Numbers have names", ["Every number has a **word**: 1 is **one**, 2 is **two**, 3 is **three**, 4 is **four**, 5 is **five**."], E("@star", 3)),
        CK(p_("Which word says 3?", "three", ["two", "five"], fig=E("@star", 3))),
        ("idea", "Six to ten", ["6 is **six**, 7 is **seven**, 8 is **eight**, 9 is **nine**, 10 is **ten**. And 0 is **zero**."], TF(8)),
        ("tip", "Say it, then find it", ["Say the number out loud. Listen to the first sound. **S**even starts with **s**. **T**en starts with **t**."]),
        CK(n_("Which number is eight?", 8, [6, 9]))],
        [("one", "the number 1", "@one"), ("two", "the number 2", "@two"), ("three", "the number 3", "@three"), ("ten", "the number 10", "@ten")],
        [q_numword(0, 10), q_numword(1, 10), W(t_count), W(t_frame)],
        [q_next(0, 10), W(t_missing), claim(lambda r: (lambda n, m: (f"The word “{WORDS[m]}” says {n}.", n == m, f"“{WORDS[m].capitalize()}” says {m}.", None))(*(lambda n: (n, n if r.random() < 0.5 else (n % 10) + 1))(r.randint(1, 10))))])
    b.lesson("1.5", "Odd and even numbers", "Sort numbers to 10 into odd and even by making pairs.", [
        ("idea", "Make pairs", ["Put the things in **twos**. If every one has a partner, the number is **even**. 2, 4, 6, 8 and 10 are even."], E("@duck", 6, per=2, size=30)),
        CK(p_("6 ducks are in twos. Is 6 odd or even?", "even", ["odd"], fig=E("@duck", 6, per=2, size=30))),
        ("idea", "One left over", ["If **one is left** without a partner, the number is **odd**. 1, 3, 5, 7 and 9 are odd."], E("@duck", 5, per=2, size=30)),
        ("tip", "Odd, even, odd, even", ["When we count, the numbers take turns: 1 is odd, 2 is even, 3 is odd, 4 is even…"]),
        CK(n_("Which number is odd?", 7, [4, 8]))],
        [("pair", "two things together", "@socks"), ("even", "makes pairs with none left over", "@two"), ("odd", "one is left over", "@one"), ("left over", "the one with no partner", "@small")],
        [q_oddeven(10), q_oddeven(10), q_seq(2, 10), W(t_count)],
        [q_seq(2, 10), claim(lambda r: (lambda n: (f"{n} is an even number.", n % 2 == 0, f"{n} makes pairs with {'none' if n % 2 == 0 else 'one'} left over, so it is {'even' if n % 2 == 0 else 'odd'}.", E("@dotblue", n, per=2, size=26)))(r.randint(1, 10))), q_next(0, 10)])
    U.append(b.u)
    # ------------------------------------------------------------------ 2 Geometry
    b = BUnit(2, "Geometry", "Geometry and measure", "Naming 3D shapes and 2D shapes and talking about how they look and move.", 1)
    b.lesson("2.1", "3D shapes", "Name spheres, cubes, cylinders and cones and say which roll, slide and stack.", [
        ("idea", "Shapes you can hold", ["A **3D shape** is solid: you can hold it. A ball is a **sphere**. A box can be a **cube**. A drum is a **cylinder**. A party hat is a **cone**."], None),
        CK(p_("What shape is a ball?", "sphere", ["cube", "cone"], pics={"sphere": "@sphere", "cube": "@cube", "cone": "@cone"}, pic="@ball")),
        ("idea", "Roll, slide, stack", ["Shapes with a **curved** surface can **roll**. Shapes with **flat** faces can **slide** and **stack**. A cylinder can do both!"], None),
        ("tip", "Try it", ["Push a ball and push a box. Which one keeps going? The ball rolls. The box only slides."]),
        CK(p_("Which shape can roll?", "sphere", [("cube", "A cube has only flat faces, so it slides.")], pics={"sphere": "@sphere", "cube": "@cube"}))],
        [("sphere", "a round ball shape", "@sphere"), ("cube", "a box with square faces", "@cube"), ("cylinder", "a tube shape with two flat circles", "@cylinder"), ("cone", "a shape with a point and a flat circle", "@cone")],
        [q_3d(), q_3d(), q_3d(), q_3d()],
        [q_3d(), claim(lambda r: (lambda n: (f"A {n} can roll.", "roll" in PROP[n][0], f"A {n} {PROP[n][0]}.", None))(pick(r, ["sphere", "cube", "cylinder", "cone"]))), q_set()])
    b.lesson("2.2", "2D shapes", "Name circles, triangles, squares and rectangles and count their sides.", [
        ("idea", "Flat shapes", ["A **2D shape** is flat. A **circle** is round. A **triangle** has **3** straight sides. A **square** and a **rectangle** have **4** straight sides."], shp("triangle")),
        CK(n_("How many sides does this shape have?", 3, [4, 2], fig=shp("triangle"))),
        ("idea", "Square or rectangle?", ["All 4 sides of a **square** are the **same length**. A **rectangle** has 2 long sides and 2 short sides."], shp("rectangle")),
        ("mistake", "Turned shapes", ["A triangle is still a triangle when it is turned or upside down. Count the sides to be sure."]),
        CK(p_("What is the name of this shape?", "rectangle", ["triangle", "circle"], fig=shp("rectangle")))],
        [("circle", "a round flat shape", "@circle"), ("triangle", "a flat shape with 3 sides", "@triangle"), ("square", "4 sides, all the same length", "@square"), ("rectangle", "4 sides, 2 long and 2 short", "@rectangle")],
        [q_2d(), q_2d(), q_2d(), q_2d()],
        [q_2d(), claim(lambda r: (lambda n, k: (f"A {n} has {k} sides.", SIDES[n] == k, f"A {n} has {SIDES[n]} sides.", shp(n)))(*(lambda n: (n, SIDES[n] + r.choice([0, 0, 1, -1])))(pick(r, ["triangle", "square", "rectangle"])))), W(t_pattern)])
    U.append(b.u)
    # ------------------------------------------------------------------ 3 Fractions
    b = BUnit(3, "Fractions", "Number", "Seeing a half as one of two equal parts of a shape or a thing.", 1)
    b.lesson("3.1", "Fractions", "Say when a shape is cut into two equal parts and name each part a half.", [
        ("idea", "Two equal parts", ["Cut a shape into **two equal parts**. Each part is **a half**. The two halves are the **same size**."], {"kind": "pie", "values": [1, 1], "shade": [0], "labels": ["", ""]}),
        CK(p_("Does the shaded part show a half?", "Yes", ["No"], pics=YN, fig={"kind": "pie", "values": [1, 1], "shade": [0], "labels": ["", ""]})),
        ("idea", "Not equal, not halves", ["If one part is **bigger** than the other, the parts are **not halves**."], {"kind": "pie", "values": [3, 1], "shade": [0], "labels": ["", ""]}),
        ("tip", "Fold it", ["Fold a paper shape so the two parts sit exactly on top of each other. Then each part is a half."]),
        CK(p_("Does the shaded part show a half?", "No", ["Yes"], pics=YN, fig={"kind": "pie", "values": [3, 1], "shade": [0], "labels": ["", ""]}))],
        [("half", "one of two equal parts", "@cake"), ("equal", "the same size", "@balance"), ("part", "a piece of something", "@blocks"), ("whole", "all of it", "@circle")],
        [q_half(), q_half(), q_half(True, 8), q_half(True, 10)],
        [q_half(True, 10), claim(lambda r: (lambda a, c: (f"I cut my cake into 2 parts: one big and one small. Each part is a half.", False, "Halves must be equal parts.", None) if r.random() < 0.5 else (f"I cut my cake into 2 equal parts. Each part is a half.", True, "Two equal parts are two halves.", None))(0, 0)), q_oddeven(10)])
    U.append(b.u)
    # ------------------------------------------------------------------ 4 Measures
    b = BUnit(4, "Measures", "Geometry and measure", "Comparing lengths and measuring how long things are with cubes.", 1)
    b.lesson("4.1", "Length", "Compare lengths with longer and shorter, and measure length by counting cubes.", [
        ("idea", "Longer and shorter", ["Put two things side by side with one end **lined up**. The one that goes further is **longer**. The other one is **shorter**."], {"kind": "ctable", "side": True, "rows": [["Pencil", ["@sqblue"] * 6], ["Worm", ["@sqblue"] * 3]], "rh": 50}),
        CK(p_("Which is longer?", "pencil", ["worm"], pics={"pencil": "@pencil", "worm": "@worm"}, fig={"kind": "ctable", "side": True, "rows": [["Pencil", ["@sqblue"] * 6], ["Worm", ["@sqblue"] * 3]], "rh": 50})),
        ("idea", "Measure with cubes", ["We can **measure** with cubes. Put the cubes in a line with **no gaps**. Count them. The pencil is **6 cubes long**."], None),
        ("mistake", "Line up the ends", ["If the ends are not lined up, you cannot tell which is longer. Always start at the same place."]),
        CK(n_("Each cube is one unit. How many cubes long is the worm?", 3, [2, 6], fig={"kind": "ctable", "side": True, "rows": [["Pencil", ["@sqblue"] * 6], ["Worm", ["@sqblue"] * 3]], "rh": 50}))],
        [("long", "it goes a long way from end to end", "@snake"), ("short", "not long", "@short"), ("tall", "a long way from bottom to top", "@tall"), ("measure", "find out how long something is", "@ruler")],
        [q_length(), q_length(), W(t_cubes), W(t_compare_size, TALL, "tallest", "shortest")],
        [q_length(), W(t_compare_size, TALL, "tallest", "shortest"), claim(lambda r: (lambda a, c: (f"My ribbon is {a} cubes long and my pencil is {c} cubes long, so my ribbon is longer.", a > c, f"{max(a, c)} cubes is longer than {min(a, c)} cubes.", None))(*r.sample(range(2, 10), 2)))])
    U.append(b.u)
    # ------------------------------------------------------------------ 5 Working with numbers to 10
    b = BUnit(5, "Working with numbers to 10", "Number", "Adding by putting two sets together and subtracting by taking some away, with numbers to 10.", 1)
    b.lesson("5.1", "Addition as combining", "Add two sets by putting them together and counting them all.", [
        ("idea", "Put them together", ["To **add**, put two sets **together** and count them all. 3 apples and 2 apples make **5** apples. We write **3 + 2 = 5**."], {"kind": "emojis", "groups": [["@apple", 3], ["@apple", 2]], "plus": True, "per": 10}),
        CK(n_("3 apples and 2 more apples. How many apples altogether?", 5, [4, 6], fig={"kind": "emojis", "groups": [["@apple", 3], ["@apple", 2]], "plus": True, "per": 10})),
        ("idea", "Number bonds to 10", ["Two numbers that make 10 are a **number bond**: 7 and 3, 6 and 4, 5 and 5. The ten frame shows them."], TF(7)),
        ("tip", "Any order", ["3 + 2 and 2 + 3 are both 5. You can add in any order."]),
        CK(n_("7 + ? = 10", 3, [2, 4], fig=TF(7)))],
        [("add", "put together to find how many altogether", "@blocks"), ("altogether", "all of them, counted as one set", "@hands"), ("equals", "is the same as", "@balance"), ("total", "the answer when you add", "@ten")],
        [W(t_add_pics), W(t_add), W(t_bond), q_partwhole(10), q_story(10)],
        [W(t_missing_add), W(t_fact_claim), W(t_double, 5)])
    b.lesson("5.2", "Subtraction as take away", "Subtract by taking some away from a set and counting how many are left.", [
        ("idea", "Take away", ["To **subtract**, start with a set and **take some away**. 6 birds, 2 fly away: **4** are left. We write **6 − 2 = 4**."], E("@bird", 6, per=10)),
        CK(n_("There are 6 birds. 2 fly away. How many are left?", 4, [3, 8], fig=E("@bird", 6, per=10))),
        ("idea", "Count back", ["You can **count back**. Start at 6. Count back 2: five, four. The answer is 4."], NL(6)),
        ("mistake", "Start with the bigger number", ["When we take away, we start with the **whole set**. 6 − 2 is not the same as 2 − 6."]),
        CK(n_("8 − 3 = ?", 5, [4, 6]))],
        [("subtract", "take away", "@small"), ("take away", "remove some from a set", "@left"), ("left", "what stays after some go", "@one"), ("count back", "say the numbers backwards", "@down")],
        [W(t_sub_pics), W(t_sub), q_jump(10, back=True), q_partwhole(10), q_story(10)],
        [W(t_difference), W(t_fact_claim), W(t_missing_add)])
    U.append(b.u)
    # ------------------------------------------------------------------ 6 Position
    b = BUnit(6, "Position", "Geometry and measure", "Saying where things are: first, last, next to, between, left, right, above and below.", 1)
    b.lesson("6.1", "Position", "Use position words to say where something is.", [
        ("idea", "In a line", ["In a line, one thing is **first** and one is **last**. A thing can be **next to** another thing, or **between** two things."], {"kind": "ctable", "rows": [[["@dog"], ["@cat"], ["@rabbit"], ["@frog"]]], "rh": 84}),
        CK(p_("Which animal is between the dog and the rabbit?", "cat", ["frog"], pics={"cat": "@cat", "frog": "@frog"}, fig={"kind": "ctable", "rows": [[["@dog"], ["@cat"], ["@rabbit"], ["@frog"]]], "rh": 84})),
        ("idea", "Above and below", ["Something higher up is **above**. Something lower down is **below**. The one at the very **top** is the highest."], {"kind": "ctable", "rows": [[["@book"]], [["@cup"]], [["@ball"]]], "rh": 70}),
        ("tip", "Left and right", ["Hold up your hands. The hand you write with helps you remember **left** and **right**."]),
        CK(p_("Which thing is at the top?", "book", ["cup", "ball"], pics={"book": "@book", "cup": "@cup", "ball": "@ball"}, fig={"kind": "ctable", "rows": [[["@book"]], [["@cup"]], [["@ball"]]], "rh": 70}))],
        [("between", "in the middle of two things", "@between"), ("next to", "at the side of", "@nextto"), ("above", "higher than", "@on"), ("below", "lower than", "@under")],
        [q_row(), q_stack(), q_ordinal(), q_row(("between", "next")), q_row(("left", "right"))],
        [q_row(("next", "left", "right")), q_stack(), q_row(("first", "last", "between"))])
    U.append(b.u)
    # ------------------------------------------------------------------ 7 Statistics
    b = BUnit(7, "Statistics", "Statistics and probability", "Sorting things into sets and showing sets in a Venn diagram.", 1)
    b.lesson("7.1", "Sets", "Sort things into sets and say what is the same about a set.", [
        ("idea", "A set", ["A **set** is a group of things that **belong together**. A dog, a cat and a fish are a set of **animals**."], {"kind": "ctable", "rows": [[["@dog"], ["@cat"], ["@fish"]]], "rh": 84}),
        CK(p_("Which one belongs in the set of animals?", "frog", ["car", "hat"], pics={"frog": "@frog", "car": "@car", "hat": "@hat"})),
        ("idea", "Sorting", ["To **sort**, look at each thing and ask: does it belong? An apple is fruit. A car is not fruit."], None),
        ("tip", "Ask one question", ["Choose one question, such as 'Is it an animal?' Answer yes or no for every thing."]),
        CK(p_("Three of these are a set. Which one does NOT belong?", "bus", ["apple", "pear", "banana"], pics={"bus": "@bus", "apple": "@apple", "pear": "@pear", "banana": "@banana"}))],
        [("set", "a group of things that belong together", "@blocks"), ("sort", "put things into sets", "@box"), ("belong", "be part of a set", "@house"), ("same", "alike in some way", "@balance")],
        [q_set(), q_property(), q_set(), q_property()],
        [q_set(), q_carroll(), q_property()])
    b.lesson("7.2", "Venn diagrams", "Read a Venn diagram: say which circle something is in and count a set.", [
        ("idea", "A circle for each set", ["A **Venn diagram** uses a **circle** for a set. Everything **inside** the circle belongs to the set."], {"kind": "venn", "sets": ["Has wings", "Lives in water"], "a": ["bird", "bee"], "b": ["fish", "frog"], "ab": []}),
        CK(p_("Look at the Venn diagram. Which circle is the bee in?", "Has wings", ["Lives in water"], fig={"kind": "venn", "sets": ["Has wings", "Lives in water"], "a": ["bird", "bee"], "b": ["fish", "frog"], "ab": []})),
        ("idea", "Count the set", ["Count the names inside one circle to find **how many** are in that set."], None),
        ("mistake", "Read the label", ["Always read the **label** of the circle first. It tells you what the set is."]),
        CK(n_("How many are in the circle “Lives in water”?", 2, [1, 4], fig={"kind": "venn", "sets": ["Has wings", "Lives in water"], "a": ["bird", "bee"], "b": ["fish", "frog"], "ab": []}))],
        [("Venn diagram", "circles that show sets", "@circle"), ("inside", "in the circle", "@in"), ("label", "the name of a set", "@book"), ("circle", "a round shape", "@circle")],
        [q_venn(), q_venn(), q_property(), q_set()],
        [q_venn(), q_set(), q_carroll()])
    U.append(b.u)
    # ------------------------------------------------------------------ 8 Time
    b = BUnit(8, "Time", "Geometry and measure", "The days of the week, the parts of a day, and telling the time to the hour.", 1)
    b.lesson("8.1", "Time", "Order the days of the week and the parts of a day, and read o'clock times.", [
        ("idea", "Days of the week", ["There are **7 days** in a week: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday. Then the week starts again."], None),
        CK(p_("Which day comes after Tuesday?", "Wednesday", ["Monday", "Friday"])),
        ("idea", "O'clock", ["A clock has a **short hand** for the hour and a **long hand** for the minutes. When the long hand points to **12**, it is **o'clock**."], {"kind": "clock", "h": 4, "m": 0}),
        ("tip", "Morning, afternoon, evening, night", ["A day has parts: we wake up in the **morning** and go to bed at **night**."]),
        CK(p_("What time does the clock show?", "4 o'clock", ["12 o'clock", "5 o'clock"], fig={"kind": "clock", "h": 4, "m": 0}))],
        [("day", "Monday is a day", "@calendar"), ("week", "seven days", "@calendar"), ("o'clock", "the long hand points to 12", "@clock"), ("morning", "the start of the day", "@morning")],
        [q_days(), W(t_clock, (0,)), q_daytime(), W(t_clock, (0, 30))],
        [q_days(), q_daytime(), claim(lambda r: (lambda h, k: (f"The short hand points to {h} and the long hand points to 12. It is {k} o'clock.", h == k, f"The short hand shows the hour: it is {h} o'clock.", {"kind": "clock", "h": h, "m": 0}))(*(lambda h: (h, h if r.random() < 0.5 else h % 12 + 1))(r.randint(1, 12))))])
    U.append(b.u)
    # ------------------------------------------------------------------ 9 Numbers to 20
    b = BUnit(9, "Numbers to 20", "Number", "Counting to 20, comparing, ordering and estimating, and number patterns.", 1)
    b.lesson("9.1", "Counting to 20", "Count, read and show numbers from 11 to 20 as ten and some more.", [
        ("idea", "Ten and some more", ["Numbers after 10 are **ten and some more**. 13 is ten and three. 17 is ten and seven. A full ten frame shows the ten."], TF(13, 20)),
        CK(n_("How many dots? One frame is full.", 13, [12, 14], fig=TF(13, 20))),
        ("idea", "Twenty", ["Two full ten frames make **20**: ten and ten more."], TF(20, 20)),
        ("tip", "Read the teens", ["The 1 in 14 means one ten. The 4 means four ones. Fourteen is ten and four."]),
        CK(n_("Ten and six more is…", 16, [15, 17]))],
        [("ten", "a full ten frame", "@ten"), ("ones", "the single things left over", "@one"), ("teen", "a number from 13 to 19", "@three"), ("twenty", "two tens", "@two")],
        [W(t_frame, 11, 20), W(t_count, 11, 20, per=10), q_numword(10, 20), q_next(10, 20), q_partwhole(20)],
        [W(t_missing, 8, 20), claim(lambda r: (lambda n: (f"{n} is ten and {n - 10}.", True, f"{n} = 10 + {n - 10}.", TF(n, 20)) if r.random() < 0.5 else (f"{n} is ten and {n - 9}.", False, f"{n} = 10 + {n - 10}.", TF(n, 20)))(r.randint(11, 19))), q_estimate()])
    b.lesson("9.2", "Counting, comparing, ordering and estimating", "Compare and order numbers to 20 and make a sensible estimate.", [
        ("idea", "Which is more?", ["On the number line to 20, the number further **right** is **larger**. 15 is larger than 12."], NL(15, 20)),
        CK(p_("Which number is larger: 12 or 15?", "15", ["12"])),
        ("idea", "Estimate", ["An **estimate** is a good guess. Look quickly: is it about 5, about 10 or about 20? Then count to check."], E("@star", 11, per=7, size=26)),
        ("tip", "Use ten", ["Ten is a good number to remember. Is the set smaller than ten, or bigger?"]),
        CK(n_("Do not count. About how many stars are there?", 10, [5, 20], fig=E("@star", 11, per=7, size=26)))],
        [("estimate", "a good guess of how many", "@glasses"), ("larger", "more", "@big"), ("smaller", "less", "@small"), ("order", "put from smallest to largest", "@blocks")],
        [W(t_bigger, 5, 20), W(t_more_less, 0, 20), q_estimate(), W(t_numline, 0, 20)],
        [W(t_missing, 5, 20), q_next(5, 20), claim(lambda r: (lambda a, c: (f"{a} is less than {c}.", a < c, f"{min(a, c)} is less: it comes first when we count.", None))(*r.sample(range(8, 21), 2)))])
    b.lesson("9.3", "Number patterns", "Count in twos and tens and find what comes next in a pattern.", [
        ("idea", "Count in twos", ["Count in **twos**: 2, 4, 6, 8, 10. We miss out one number each time. All these numbers are **even**."], E("@socks", 5, per=5)),
        CK(n_("What comes next? 2, 4, 6, 8, …", 10, [9, 12])),
        ("idea", "A pattern repeats", ["A **pattern** follows a rule. Find the rule, then you know what comes next."], None),
        ("tip", "How many more?", ["Ask: how many more each time? If it is always 2 more, you are counting in twos."]),
        CK(n_("Which number is missing? 10, 12, ?, 16", 14, [13, 15]))],
        [("pattern", "something that follows a rule", "@pattern"), ("twos", "2, 4, 6, 8…", "@two"), ("next", "the one that comes after", "@symarrow"), ("rule", "what you do each time", "@repeat")],
        [q_seq(2, 20), W(t_missing, 0, 20, 2), q_oddeven(20), q_groups2(2, 10), W(t_pattern)],
        [q_seq(2, 20), W(t_pattern, True), q_seq(1, 20)])
    U.append(b.u)
    # ------------------------------------------------------------------ 10 Geometry (2)
    b = BUnit(10, "Geometry (2)", "Geometry and measure", "More about 3D shapes and their faces, and 2D shapes and their sides and corners.", 1)
    b.lesson("10.1", "3D shapes", "Describe 3D shapes by their faces and find them in everyday things.", [
        ("idea", "Faces", ["The flat parts of a 3D shape are its **faces**. A **cube** has **6** flat faces. A **cylinder** has **2** flat faces and one curved surface."], None),
        CK(n_("How many flat faces does a cube have?", 6, [4, 2], pic="@cube")),
        ("idea", "Shapes around us", ["Look around: a drum is a cylinder, a globe is a sphere, a gift box is a cube."], None),
        ("tip", "Flat or curved?", ["Put the shape on the table. If it sits still on a face, that face is flat."]),
        CK(p_("What shape is a drum?", "cylinder", ["cone", "cube"], pics={"cylinder": "@cylinder", "cone": "@cone", "cube": "@cube"}, pic="@drum"))],
        [("face", "a flat part of a 3D shape", "@cube"), ("curved", "bent round, not flat", "@sphere"), ("flat", "level, with no bumps", "@square"), ("pyramid", "a shape with a point and flat faces", "@pyramid")],
        [q_3d(faces=True), q_3d(("sphere", "cube", "cylinder", "cone", "pyramid"), True), q_3d(faces=True), q_3d(("sphere", "cube", "cylinder", "cone", "pyramid"))],
        [q_3d(("sphere", "cube", "cylinder", "cone", "pyramid"), True), claim(lambda r: (lambda n, k: (f"A {n} has {k} flat faces.", PROP[n][2] == k, f"A {n} has {PROP[n][2]} flat face{'s' if PROP[n][2] != 1 else ''}.", None))(*(lambda n: (n, PROP[n][2] if r.random() < 0.5 else PROP[n][2] + 1))(pick(r, ["cube", "cylinder", "cone"])))), q_set()])
    b.lesson("10.2", "2D shapes", "Count sides and corners of 2D shapes, including pentagons and hexagons.", [
        ("idea", "Sides and corners", ["A **corner** is where two sides meet. A triangle has **3 sides** and **3 corners**. A square has **4 sides** and **4 corners**."], shp("square")),
        CK(n_("How many corners does this shape have?", 4, [3, 5], fig=shp("square"))),
        ("idea", "More sides", ["A **pentagon** has **5** sides. A **hexagon** has **6** sides."], shp("hexagon")),
        ("tip", "Mark where you start", ["Put a finger on one corner. Count round until you come back to it."]),
        CK(p_("What is the name of this shape?", "hexagon", ["pentagon", "square"], fig=shp("hexagon")))],
        [("side", "a straight edge of a flat shape", "@rectangle"), ("corner", "where two sides meet", "@corner"), ("pentagon", "a shape with 5 sides", "@house"), ("hexagon", "a shape with 6 sides", "@bee")],
        [q_2d(("circle", "triangle", "square", "rectangle", "pentagon", "hexagon")), q_2d(("triangle", "square", "pentagon", "hexagon")), q_2d(("circle", "triangle", "rectangle", "pentagon", "hexagon")), q_2d(("triangle", "square", "rectangle", "hexagon"))],
        [q_2d(("triangle", "square", "pentagon", "hexagon")), claim(lambda r: (lambda n: (f"A {n} has the same number of sides and corners.", True, f"A {n} has {SIDES[n]} sides and {SIDES[n]} corners.", shp(n)))(pick(r, ["triangle", "square", "pentagon", "hexagon"]))), W(t_pattern, True)])
    U.append(b.u)
    # ------------------------------------------------------------------ 11 Fractions (2)
    b = BUnit(11, "Fractions (2)", "Number", "Finding half of a set of things by sharing it into two equal groups.", 1)
    b.lesson("11.1", "Halves", "Find half of a set by sharing it into two equal groups.", [
        ("idea", "Half of a set", ["To find **half** of a set, **share** it into **2 equal groups**. Half of 8 is 4, because 4 and 4 make 8."], {"kind": "emojis", "groups": [["@strawberry", 4], ["@strawberry", 4]], "per": 4, "size": 32}),
        CK(n_("What is half of 8 strawberries?", 4, [2, 8], fig={"kind": "emojis", "groups": [["@strawberry", 4], ["@strawberry", 4]], "per": 4, "size": 32})),
        ("idea", "Double and half", ["**Double** 3 is 6. So **half** of 6 is 3. Doubling and halving undo each other."], None),
        ("mistake", "Fair shares", ["If one group has more, it is not a half. Both groups must have the same number."]),
        CK(n_("What is half of 10?", 5, [2, 20]))],
        [("half", "one of two equal groups", "@cake"), ("share", "give out so each gets the same", "@hands"), ("equal", "the same number", "@balance"), ("double", "two lots of the same number", "@two")],
        [q_half(True, 10), q_half(True, 12), W(t_double, 6), q_half()],
        [q_half(True, 12), W(t_double, 6), q_oddeven(12)])
    U.append(b.u)
    # ------------------------------------------------------------------ 12 Measures (2)
    b = BUnit(12, "Measures (2)", "Geometry and measure", "Comparing how heavy things are and how much containers hold, and choosing how to measure.", 1)
    b.lesson("12.1", "Mass and capacity", "Compare mass with heavier and lighter, and capacity with holds more and holds less.", [
        ("idea", "Heavier and lighter", ["A **balance** compares two things. The **heavier** side goes **down**. The **lighter** side goes **up**."], None),
        CK(p_("A book is on one side of the balance and a leaf is on the other. Which side goes down?", "the book", [("the leaf", "The leaf is lighter, so its side goes up.")], pics={"the book": "@book", "the leaf": "@leaf"}, pic="@balance")),
        ("idea", "Full and empty", ["**Capacity** is how much a container **holds**. A cup can be **full**, **half full** or **empty**. A big bottle holds more than a small cup."], None),
        ("mistake", "Big is not always heavy", ["A big balloon is light. A small stone is heavy. Hold them or use a balance to find out."]),
        CK(p_("Which holds more?", "plastic bottle", ["spoon"], pics={"plastic bottle": "@plasticbottle", "spoon": "@spoon"}))],
        [("heavy", "hard to lift", "@heavy"), ("balance", "it shows which side is heavier", "@balance"), ("full", "no room for more", "@cup"), ("holds", "how much fits inside", "@plasticbottle")],
        [q_mass(), q_capacity(), q_mass(), q_capacity()],
        [q_mass(), q_capacity(), W(t_compare_size, HEAVY, "heaviest", "lightest")])
    b.lesson("12.2", "How do we measure?", "Choose what to measure with, and measure by counting equal units.", [
        ("idea", "The right tool", ["We use a **ruler** or cubes to measure **how long**. We use a **balance** or scales to measure **how heavy**. We use cups to measure **how much** a pot holds."], None),
        CK(p_("What do we use to find out how heavy an apple is?", "scales", ["ruler", "clock"], pics={"scales": "@scales", "ruler": "@ruler", "clock": "@clock"})),
        ("idea", "Equal units", ["Measure with things that are **all the same size**: cubes, cups or steps. Count how many you use."], {"kind": "ctable", "side": True, "rows": [["Ribbon", ["@sqblue"] * 7]], "rh": 50}),
        ("tip", "No gaps", ["Put the cubes end to end with no gaps and no overlaps. Then count them."]),
        CK(n_("Each cube is one unit. How many cubes long is the ribbon?", 7, [6, 8], fig={"kind": "ctable", "side": True, "rows": [["Ribbon", ["@sqblue"] * 7]], "rh": 50}))],
        [("ruler", "we measure length with it", "@ruler"), ("scales", "we measure how heavy with them", "@scales"), ("unit", "one of the equal things we count", "@cube"), ("measure", "find out how long, heavy or full", "@ruler")],
        [q_tool(), q_length(), q_hotcold(), W(t_cubes), q_mass()],
        [q_length(), q_capacity(), q_tool()])
    U.append(b.u)
    # ------------------------------------------------------------------ 13 Working with numbers to 20
    b = BUnit(13, "Working with numbers to 20", "Number", "Adding by counting on, subtracting by counting back, using the number line, and money.", 1)
    b.lesson("13.1", "Addition by counting on", "Add within 20 by starting at the bigger number and counting on.", [
        ("idea", "Count on", ["To add 8 + 3, **start at 8** and **count on** 3: nine, ten, eleven. 8 + 3 = **11**."], NL(8, 20)),
        CK(n_("8 + 3 = ?", 11, [10, 12], fig=NL(8, 20))),
        ("idea", "Start with the bigger number", ["2 + 9 is the same as 9 + 2. Start at **9** and count on 2. It is quicker."], None),
        ("mistake", "Do not count the start", ["When you count on from 8, the first number you say is **9**, not 8."]),
        CK(n_("2 + 9 = ?", 11, [10, 12]))],
        [("count on", "say the next numbers", "@symarrow"), ("add", "put together", "@blocks"), ("total", "the answer when you add", "@ten"), ("bigger", "more", "@big")],
        [W(t_add, 20, 8), q_jump(20), q_bridge(), W(t_add_pics, 20), W(t_bond, 20)],
        [W(t_missing_add, 20), W(t_fact_claim, 20), W(t_double, 10)])
    b.lesson("13.2", "Subtraction by counting back", "Subtract within 20 by counting back.", [
        ("idea", "Count back", ["To work out 12 − 3, **start at 12** and **count back** 3: eleven, ten, nine. 12 − 3 = **9**."], NL(12, 20)),
        CK(n_("12 − 3 = ?", 9, [8, 10], fig=NL(12, 20))),
        ("idea", "How many more?", ["To find how many **more**, match the two sets and count the ones with no partner."], {"kind": "emojis", "groups": [["@car", 5], ["@car", 8]], "per": 10}),
        ("tip", "Check by adding", ["If 12 − 3 = 9, then 9 + 3 = 12. Add to check your answer."]),
        CK(n_("15 − 4 = ?", 11, [10, 12]))],
        [("count back", "say the numbers backwards", "@down"), ("subtract", "take away", "@small"), ("left", "what stays", "@one"), ("difference", "how many more one set has", "@balance")],
        [W(t_sub, 20), q_jump(20, back=True), W(t_sub_pics, 15), W(t_difference, 15)],
        [W(t_missing_add, 20), W(t_fact_claim, 20), W(t_difference, 20)])
    b.lesson("13.3", "Using the number line", "Use a number line to add and subtract within 20.", [
        ("idea", "Jump on to add", ["On a number line, **jump on** (to the right) to **add**. Start at 7, make 4 jumps: you land on **11**."], NL(7, 20)),
        CK(n_("The frog starts at 7. It jumps on 4. Where does it land?", 11, [10, 3], fig=NL(7, 20))),
        ("idea", "Jump back to subtract", ["**Jump back** (to the left) to **subtract**. Start at 14, make 5 jumps back: you land on **9**."], NL(14, 20)),
        ("tip", "Count the jumps", ["Count the **jumps**, not the numbers you touch. The first jump takes you to the next number."]),
        CK(n_("The frog starts at 14. It jumps back 5. Where does it land?", 9, [10, 19], fig=NL(14, 20)))],
        [("number line", "numbers in order on a line", "@ruler"), ("jump", "a move from one number to the next", "@frog"), ("on", "to bigger numbers", "@right"), ("back", "to smaller numbers", "@left")],
        [q_jump(20), q_jump(20, back=True), q_story(20), q_jump(20, both=True), W(t_numline, 0, 20)],
        [q_jump(20, both=True), W(t_more_less, 0, 20, 2), W(t_missing, 0, 20)])
    b.lesson("13.4", "Money", "Know that coins have different values and add small amounts of money.", [
        ("idea", "Coins", ["We use **coins** to buy things. Each coin has a **value**: 1c, 2c, 5c or 10c. A 10c coin is worth more than a 5c coin."], E("@coin", 3, size=44)),
        CK(p_("Which coin is worth more?", "10c", ["5c"])),
        ("idea", "Add the coins", ["To find how much money you have, **add** the values. A 5c coin and a 2c coin make **7c**."], None),
        ("mistake", "Count the value, not the coins", ["Two coins are not always 2c. Look at the **number** on each coin."]),
        CK(n_("Mia has these coins: 5c and 2c. How much money is that?", 7, [2, 6]))],
        [("coin", "a round piece of money", "@coin"), ("cost", "how much money you need to buy it", "@shop"), ("buy", "give money and get a thing", "@bag"), ("value", "how much a coin is worth", "@ten")],
        [q_money(), q_money(), q_money(), q_money()],
        [q_money(), W(t_add, 20, 5), q_jump(20)])
    U.append(b.u)
    # ------------------------------------------------------------------ 14 Statistics (2)
    b = BUnit(14, "Statistics (2)", "Statistics and probability", "Sorting with Venn and Carroll diagrams, and reading pictograms, lists, tables and block graphs.", 1)
    b.lesson("14.1", "Venn diagrams, Carroll diagrams and pictograms", "Sort with Venn and Carroll diagrams and read a pictogram.", [
        ("idea", "Two circles", ["A Venn diagram can have **two circles**. Where the circles **cross**, the thing belongs to **both** sets."], {"kind": "venn", "sets": ["Fruit", "Red"], "a": ["banana", "pear"], "b": ["tomato"], "ab": ["apple"]}),
        CK(p_("The apple is in the middle, where the circles cross. What does that tell us?", "It is in both sets", ["It is only in “Fruit”", "It is in no set"], fig={"kind": "venn", "sets": ["Fruit", "Red"], "a": ["banana", "pear"], "b": ["tomato"], "ab": ["apple"]})),
        ("idea", "Carroll diagram", ["A **Carroll diagram** has two boxes: things that **are** something, and things that are **not**."], {"kind": "ctable", "cols": ["An animal", "Not an animal"], "rows": [[["@dog", "@cat"], ["@car"]]], "rh": 84}),
        ("idea", "Pictogram", ["A **pictogram** uses pictures to show how many. Count the pictures in each row."], {"kind": "emojis", "groups": [["@apple", 4], ["@banana", 2]], "per": 10, "size": 32}),
        CK(n_("Look at the Carroll diagram. How many are in the box “An animal”?", 2, [1, 3], fig={"kind": "ctable", "cols": ["An animal", "Not an animal"], "rows": [[["@dog", "@cat"], ["@car"]]], "rh": 84}))],
        [("Venn diagram", "circles that show sets", "@circle"), ("Carroll diagram", "boxes for 'is' and 'is not'", "@table"), ("pictogram", "pictures that show how many", "@apple"), ("both", "the two of them", "@two")],
        [q_venn(True), q_carroll(), W(t_pictogram), q_venn()],
        [q_venn(True), q_carroll(), W(t_pictogram, 8, 4)])
    b.lesson("14.2", "Lists, tables and block graphs", "Read a list or table and a block graph to answer questions.", [
        ("idea", "A table", ["A **table** puts numbers in **rows**. Find the row you need, then read the number."], {"kind": "ctable", "cols": ["", "How many"], "rows": [["Dogs", "4"], ["Cats", "6"], ["Fish", "2"]], "rh": 46}),
        CK(n_("Look at the table. How many cats?", 6, [4, 2], fig={"kind": "ctable", "cols": ["", "How many"], "rows": [["Dogs", "4"], ["Cats", "6"], ["Fish", "2"]], "rh": 46})),
        ("idea", "A block graph", ["In a **block graph**, each block is **one**. The tallest column has the **most**."], {"kind": "barchart", "labels": ["dogs", "cats", "fish"], "values": [4, 6, 2], "ymax": 8, "step": 1, "ylabel": "Number of children"}),
        ("tip", "Read across", ["Put your finger on the top of a column and read across to the number."]),
        CK(p_("The block graph shows children's favourite pets. Which pet is the most popular?", "cats", ["dogs", "fish"], pics={"cats": "@cat", "dogs": "@dog", "fish": "@fish"}, fig={"kind": "barchart", "labels": ["dogs", "cats", "fish"], "values": [4, 6, 2], "ymax": 8, "step": 1, "ylabel": "Number of children"}))],
        [("table", "rows of words and numbers", "@table"), ("list", "things written one under another", "@book"), ("block graph", "columns of blocks that show how many", "@blocks"), ("most", "the biggest number", "@big")],
        [q_table(), W(t_barchart, 8), q_table(), W(t_barchart, 10)],
        [q_table(), W(t_barchart, 10, 4), W(t_pictogram, 8, 4)])
    U.append(b.u)
    # ------------------------------------------------------------------ 15 Time (2)
    b = BUnit(15, "Time (2)", "Geometry and measure", "Telling the time to the hour and the half hour, and ordering the days and the parts of a day.", 1)
    b.lesson("15.1", "Time", "Read o'clock and half past times on a clock.", [
        ("idea", "Half past", ["When the long hand points to **6**, it has gone **half way** round. It is **half past**. The short hand is half way to the next number."], {"kind": "clock", "h": 3, "m": 30}),
        CK(p_("What time does the clock show?", "half past 3", ["3 o'clock", "half past 4"], fig={"kind": "clock", "h": 3, "m": 30})),
        ("idea", "O'clock again", ["When the long hand points to **12**, it is **o'clock**."], {"kind": "clock", "h": 9, "m": 0}),
        ("mistake", "Which hand?", ["The **short** hand tells the **hour**. Do not read the hour from the long hand."]),
        CK(p_("What time does the clock show?", "9 o'clock", ["12 o'clock", "half past 9"], fig={"kind": "clock", "h": 9, "m": 0}))],
        [("half past", "the long hand points to 6", "@clock"), ("hour", "the short hand shows it", "@clock"), ("clock", "it shows the time", "@clock"), ("night", "when it is dark", "@night")],
        [W(t_clock), W(t_clock, (30,)), q_days(), q_months(), q_days2()],
        [W(t_clock), q_days(), claim(lambda r: (lambda h: (f"The long hand points to 6. It is {h} o'clock.", False, f"When the long hand points to 6, it is half past: half past {h}.", {"kind": "clock", "h": h, "m": 30}) if r.random() < 0.5 else (f"The long hand points to 6. It is half past {h}.", True, "The long hand at 6 means half past.", {"kind": "clock", "h": h, "m": 30}))(r.randint(1, 12)))])
    U.append(b.u)
    # ------------------------------------------------------------------ 16 Position, direction and patterns
    b = BUnit(16, "Position, direction and patterns", "Geometry and measure", "Moving forwards and backwards, turning left and right, whole and half turns, and repeating patterns.", 1)
    b.lesson("16.1", "Position, direction and patterns", "Follow directions and turns, and continue a repeating pattern.", [
        ("idea", "Forwards and backwards", ["On a path, moving **forwards** takes you to bigger numbers. Moving **backwards** takes you to smaller numbers."], NL(4)),
        CK(n_("The robot is on square 4. It moves 2 squares forwards. Which square is it on now?", 6, [2, 4], fig=NL(4))),
        ("idea", "Turns", ["A **whole turn** takes you all the way round: you face the same way again. A **half turn** makes you face the **opposite** way."], None),
        ("idea", "Patterns", ["A **repeating pattern** says the same part again and again: red, blue, red, blue… Find the part that repeats."], E("@dotred", 1)),
        CK(p_("What comes next in the pattern?  @dotred @dotblue @dotred @dotblue  ?", "@dotred", ["@dotblue", "@dotgreen"], pics={"@dotred": "@dotred", "@dotblue": "@dotblue", "@dotgreen": "@dotgreen"}))],
        [("forwards", "the way you are facing", "@right"), ("backwards", "the way behind you", "@left"), ("turn", "move round to face a new way", "@turn"), ("pattern", "something that repeats", "@pattern")],
        [q_track(), q_turn(), W(t_pattern), q_row(("left", "right", "between"))],
        [q_turn(), W(t_pattern, True), q_track()])
    U.append(b.u)
    return U


TITLES = {1: ["Numbers to 10", "Geometry", "Fractions", "Measures", "Working with numbers to 10", "Position", "Statistics", "Time", "Numbers to 20", "Geometry (2)", "Fractions (2)", "Measures (2)", "Working with numbers to 20",
              "Statistics (2)", "Time (2)", "Position, direction and patterns"]}
