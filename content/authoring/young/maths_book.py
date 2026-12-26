# -*- coding: utf-8 -*-
"""Cambridge Primary Mathematics Stages 1 and 2, in the order of the Learner's Books (2nd edition): the same units and lessons,
with Camday's own teaching, pictures and questions. Stage 1: 16 units, 31 lessons. Stage 2: 15 units, 30 lessons. Written by the Camday teaching team."""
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
        CK(p_("The duck goes away. How many are in the circle “Lives in water”?", "2", [("1", "Look again. There is more than one name in this circle."), ("4", "That is both circles. Count only the circle “Lives in water”.")], fig={"kind": "venn", "sets": ["Has wings", "Lives in water"], "a": ["bird", "bee"], "b": ["fish", "frog"], "ab": []}))],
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
        ("idea", "Coins", ["We use **coins** to buy things. Each coin has a **value**: 1c, 2c, 5c or 10c. A 10c coin is worth more than a 5c coin."], COINFIG([1, 2, 5, 10])),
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


# ============================================================== STAGE 2 (Learner's Book 2: 15 units, 30 lessons)
def Q(fn): return lambda o: (lambda r: fn(o, r))   # a Stage 2 question maker: fn(objective, random) -> one question, or None to try again


def N(o, prompt, a, wrongs, **k):   # choose a number; wrong answers are cleaned (different, not negative)
    ws = [w for w in dict.fromkeys(wrongs) if w != a and w >= 0][:2]
    return NUMS(prompt, a, ws, o=o, **k) if len(ws) == 2 else None


def P(o, prompt, a, wrongs, **k):   # choose a word or a sentence
    ws = [w for w in dict.fromkeys(wrongs) if w != a][:2]
    return PIC(prompt, a, [(w, "") for w in ws], o=o, **k) if ws else None


TENS = ["", "ten", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
def nw(n): return WORDS[n] if n <= 20 else "one hundred" if n == 100 else TENS[n // 10] + ("-" + WORDS[n % 10] if n % 10 else "")
def ordl(n): return f"{n}{'th' if 10 < n % 100 < 14 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
TO = lambda n, size=28: {"kind": "emojis", "groups": [g for g in [["@tenrod", n // 10], ["@dotyellow", n % 10]] if g[1]], "per": 10, "size": size}
ARR = lambda rows, cols, e="@dotblue": {"kind": "emojis", "groups": [[e, cols] for _ in range(rows)], "per": cols, "size": 26}
RUL = lambda mark, hi=20: {"kind": "numline", "min": 0, "max": hi, "mark": mark}
tally = lambda n: ("卌 " * (n // 5) + "|" * (n % 5)).strip()
N2 = ["triangle", "square", "rectangle", "pentagon", "hexagon", "octagon"]
FR = (("a half", 2, 1), ("a quarter", 4, 1), ("three quarters", 4, 3))
PIE = lambda k, vals=(1, 1, 1, 1): {"kind": "pie", "values": list(vals), "shade": list(range(k)), "labels": [""] * len(vals)}


# ---- 1 Numbers to 100
def s2_square(o, r):
    n = r.randint(12, 88); k = r.randint(0, 3); a = [n + 10, n - 10, n + 1, n - 1][k]
    if n % 10 in (0, 1) and k >= 2: return None
    return N(o, f"On a 100 square, which number is just {['below', 'above', 'after', 'before'][k]} {n}?", a, [n + 10, n - 10, n + 1, n - 1, n + 11], reason=f"Moving down a row adds 10. Moving up a row takes away 10. The answer is {a}.", hint="Each row of the 100 square has ten numbers.")


def s2_make(o, r):
    n = r.choice([x for x in range(21, 99) if x % 10 and x % 10 != x // 10]); t, u = divmod(n, 10)
    return N(o, f"Which number has {t} tens and {u} one{'s' if u > 1 else ''}?", n, [10 * u + t, t + u, n + 10], d="H", reason=f"{t} tens is {10 * t}. Add {u} ones: {n}.")


def s2_tens_count(o, r):
    a = r.randint(11, 59); up = r.random() < 0.6; s = [a + 10 * i if up else a + 30 - 10 * i for i in range(4)]
    return N(o, f"Count {'on' if up else 'back'} in tens: {s[0]}, {s[1]}, {s[2]}, ?", s[3], [s[2] + 1, s[2] - 1, s[3] + 10, s[3] - 10], d="H", reason=f"Only the tens digit changes each time: {s[3]}.")


def s2_bags(o, r):
    t, u = r.randint(2, 9), r.randint(0, 9); nm, e = thing(r); n = 10 * t + u
    return N(o, f"There are {t} bags with 10 {nm}s in each bag" + (f", and {u} more {nm}s" if u else "") + f". How many {nm}s are there?", n, [10 * u + t, n + 10, n - 10, t + u], fig=TO(n), reason=f"{t} tens are {10 * t}" + (f", and {u} more make {n}." if u else "."), hint="Count the tens first: 10, 20, 30…")


def s2_estimate(o, r):
    right = r.choice([20, 30, 40, 50]); n = right + r.choice([-2, -1, 1, 2])
    return N(o, "Do not count one by one. About how many dots are there?", right, [x for x in (10, 20, 30, 40, 50, 60) if abs(x - right) >= 20][:2], fig={"kind": "emojis", "groups": [["@dotblue", n]], "per": 10, "size": 20},
             reason=f"There are {n} dots: {n // 10} full rows of ten and {n % 10} more. That is close to {right}.", hint="Each full row is ten.")


def s2_tens_more(o, r):
    t = r.randint(2, 8); more = r.random() < 0.5; a = 10 * (t + 1 if more else t - 1)
    return N(o, f"Which tens number is 1 ten {'more' if more else 'fewer'} than {t} tens?", a, [10 * t, 10 * (t - 1 if more else t + 1), t + 1 if more else t - 1], d="H", reason=f"{t} tens is {10 * t}. One ten {'more' if more else 'fewer'} is {a}.")


def s2_order(o, r):
    ns = sorted(r.sample(range(10, 100), 3)); big = r.random() < 0.5; a = ns[::-1] if big else ns; w1 = [a[1], a[0], a[2]]; w2 = [a[0], a[2], a[1]]
    f = lambda x: ", ".join(map(str, x))
    return P(o, f"Which list goes from {'largest to smallest' if big else 'smallest to largest'}?", f(a), [f(w1), f(w2)], reason=f"Compare the tens first, then the ones: {f(a)}.", hint="Look at the tens digit first.")


def s2_seq(o, r):
    st = r.choice([2, 5, 10]); a = r.randint(1, 40); up = r.random() < 0.7; s = [a + st * i for i in range(5)]
    if not up: s = s[::-1]
    return N(o, f"What comes next? {s[0]}, {s[1]}, {s[2]}, {s[3]}, ?", s[4], [s[3] + 1 if up else s[3] - 1, s[4] + st, s[4] - st, s[4] + 1], reason=f"The numbers go {'up' if up else 'down'} in steps of {st}: {s[4]}.", hint="How big is each jump?")


def s2_queue(o, r):
    n = r.randint(12, 49); nm = pick(r, NAMES); k = r.randint(0, 1)
    if k == 0: return P(o, f"{nm} is last in a queue of {n} people. What is {nm}'s place in the queue?", ordl(n), [ordl(n - 1), ordl(n + 1)], d="H", reason=f"There are {n} people, so the last one is {ordl(n)}.")
    return P(o, f"{nm} is {ordl(n)} in a queue. One person in front goes away. What is {nm}'s place now?", ordl(n - 1), [ordl(n), ordl(n + 1)], d="H", reason=f"Everyone behind moves up one place: {ordl(n - 1)}.")


# ---- 2 Geometry
FEV = {"cube": (6, 12, 8), "cuboid": (6, 12, 8), "square-based pyramid": (5, 8, 5)}
def s2_fev(o, r):
    s = pick(r, list(FEV)); k = r.randint(0, 2); a = FEV[s][k]; w = ["faces", "edges", "vertices"][k]
    return N(o, f"How many {w} does a {s} have?", a, [x for x in (4, 5, 6, 8, 12) if x != a][r.randrange(2):], reason=f"A {s} has {FEV[s][0]} faces, {FEV[s][1]} edges and {FEV[s][2]} vertices.", hint="A face is flat. An edge is where two faces meet. A vertex is a corner.")


def s2_curved(o, r):
    k = r.randint(0, 2)
    if k == 0: return P(o, "Which shape has a curved surface?", pick(r, ["sphere", "cylinder", "cone"]), r.sample(["cube", "cuboid", "pyramid"], 2), reason="Spheres, cylinders and cones have a curved surface. Cubes, cuboids and pyramids have only flat faces.")
    if k == 1: return P(o, "Which shape has only flat faces?", pick(r, ["cube", "cuboid", "pyramid"]), r.sample(["sphere", "cylinder", "cone"], 2), reason="Cubes, cuboids and pyramids have only flat faces.")
    return P(o, "Which shape has no edges and no vertices?", "sphere", r.sample(["cube", "cone", "cylinder", "cuboid"], 2), d="H", reason="A sphere is curved all over: no edges, no vertices.")


SYML, NOSYM = list("AHMOTUVWXY"), list("FGJLNPRSZ")
def s2_letters(o, r):
    if r.random() < 0.5: return P(o, "Which letter has a line of symmetry?", pick(r, SYML), r.sample(NOSYM, 2), reason="Fold it in half: the two halves match exactly.", hint="Think of folding the letter down the middle.")
    return P(o, "Which letter has NO line of symmetry?", pick(r, NOSYM), r.sample(SYML, 2), d="H", reason="However you fold it, the two halves do not match.")


FACES = [("clock", "circle"), ("coin", "circle"), ("ball", "circle"), ("book", "rectangle"), ("door", "rectangle"), ("window", "square"), ("box", "square")]
def s2_seen(o, r):
    x, s = pick(r, FACES)
    return P(o, f"What 2D shape can you see on the front of a {x}?", s, [y for y in ("circle", "rectangle", "square", "triangle") if y != s and {y, s} != {"square", "rectangle"}], pic="@" + x, reason=f"The front of a {x} is a {s}.")


def s2_symline(o, r):
    k = r.randint(0, 2)
    if k == 0: return P(o, "A line of symmetry goes from the top to the bottom. What kind of line is it?", "vertical", ["horizontal"], reason="A vertical line goes up and down. A horizontal line goes from side to side.")
    if k == 1: return P(o, "A line of symmetry goes from side to side. What kind of line is it?", "horizontal", ["vertical"], reason="A horizontal line goes from side to side, like the horizon.")
    s, n = pick(r, [("square", 4), ("rectangle", 2)])
    return N(o, f"How many lines of symmetry does a {s} have?", n, [1, 2, 4, 6], d="H", fig=shp(s), reason=f"A {s} has {n} lines of symmetry.")


def s2_pie(o, r):
    k = r.randint(1, 3); nm = {1: "a quarter", 2: "a half", 3: "three quarters"}
    return P(o, "What fraction of the circle is shaded?", nm[k], [nm[x] for x in (1, 2, 3) if x != k], fig=PIE(k), reason=f"{k} of the 4 equal parts {'is' if k == 1 else 'are'} shaded.")


def s2_parts(o, r):
    k = r.randint(0, 3)
    if k == 0: return N(o, "How many quarters make one whole?", 4, [2, 3], reason="A whole cut into 4 equal parts gives 4 quarters.", fig=PIE(4))
    if k == 1: return N(o, "How many halves make one whole?", 2, [1, 4], reason="Two halves make one whole.", fig=PIE(2, (1, 1)))
    if k == 2: return N(o, "How many quarters make one half?", 2, [1, 4], d="H", reason="Two quarters are the same as one half.", fig=PIE(2))
    return P(o, "A shape is cut into 4 parts, but the parts are not the same size. Are the parts quarters?", "No", ["Yes"], pics=YN, reason="Quarters must be 4 EQUAL parts.", fig=PIE(1, (3, 1, 1, 1)))


def s2_fracname(o, r):
    x = pick(r, ["pizza", "cake", "flag", "sandwich", "paper square", "pie"]); n = r.choice([2, 4]); k = r.randint(1, n - 1) if n == 4 else 1; nm = {(2, 1): "a half", (4, 1): "a quarter", (4, 2): "a half", (4, 3): "three quarters"}[(n, k)]
    return P(o, f"A {x} is cut into {n} equal parts. {pick(r, NAMES)} takes {k} part{'s' if k > 1 else ''}. What fraction of the {x} is that?", nm, [y for y in ("a half", "a quarter", "three quarters", "a whole") if y != nm][r.randrange(2):],
             fig=PIE(k, (1,) * n), reason=f"{k} of {n} equal parts is {nm}.")


def s2_fracsum(o, r):
    a, b_, why = pick(r, [("one half + one half", "one whole", "Two halves make a whole."), ("one quarter + one quarter", "one half", "Two quarters make a half."),
                          ("one half + one quarter", "three quarters", "A half is two quarters. One more quarter makes three quarters."), ("three quarters + one quarter", "one whole", "Four quarters make a whole.")])
    return P(o, f"{a.capitalize()} = ?", b_, [x for x in ("one whole", "one half", "three quarters", "one quarter") if x != b_][r.randrange(2):], d="H", reason=why)


# ---- 3 Measures
LEN = [("pencil", "cm"), ("book", "cm"), ("spoon", "cm"), ("leaf", "cm"), ("crayon", "cm"), ("bus", "m"), ("train", "m"), ("tree", "m"), ("bridge", "m"), ("playground", "m")]
def s2_cm_m(o, r):
    x, u = pick(r, LEN); full = {"cm": "centimetres", "m": "metres"}
    return P(o, f"Would you measure a {x} in centimetres or metres?", full[u], [full["m" if u == "cm" else "cm"]], pic="@" + x, reason=f"A {x} is {'short, so we use centimetres' if u == 'cm' else 'long, so we use metres'}.")


def s2_ruler(o, r):
    n = r.randint(3, 19); x = pick(r, ["pencil", "crayon", "ribbon", "leaf", "straw"])
    return N(o, f"The {x} starts at 0 and ends at the arrow. How long is it, in centimetres?", n, near(r, n, 1, 20), fig=RUL(n), reason=f"It ends at {n}, so it is {n} cm long.", hint="Read the number under the arrow.")


def s2_lendiff(o, r):
    a, b_ = r.sample(range(5, 60), 2); c1, c2 = r.sample(["red", "blue", "green", "yellow"], 2)
    return N(o, f"The {c1} ribbon is {a} cm long. The {c2} ribbon is {b_} cm long. What is the difference between the two lengths, in cm?", abs(a - b_), [a + b_, abs(a - b_) + 1, abs(a - b_) - 1, abs(a - b_) + 10], d="H",
             reason=f"{max(a, b_)} − {min(a, b_)} = {abs(a - b_)} cm.", hint="Take the shorter length away from the longer length.")


def s2_shortest(o, r):
    ns = r.sample(range(11, 99), 3); short = r.random() < 0.5; a = min(ns) if short else max(ns); u = pick(r, ["cm", "m"])
    return P(o, f"Which is the {'shortest' if short else 'longest'} length?", f"{a} {u}", [f"{x} {u}" for x in ns if x != a], reason=f"{a} is the {'smallest' if short else 'largest'} number, so {a} {u} is the {'shortest' if short else 'longest'}.")


def s2_about(o, r):
    x, a, ws = pick(r, [("a door", "2 metres", ["2 centimetres", "20 metres"]), ("a pencil", "15 centimetres", ["15 metres", "1 centimetre"]), ("a bus", "12 metres", ["12 centimetres", "1 metre"]),
                        ("your hand", "12 centimetres", ["12 metres", "1 metre"]), ("a bed", "2 metres", ["20 metres", "2 centimetres"]), ("a table", "1 metre", ["1 centimetre", "10 metres"])])
    return P(o, f"About how long is {x}?", a, ws, d="H", reason=f"{x.capitalize()} is about {a} long.")


def s2_line(o, r):
    a = r.randint(1, 8); n = r.randint(3, 11)
    return N(o, f"A line starts at {a} cm on the ruler and ends at {a + n} cm. How long is the line, in cm?", n, [a + n, n + 1, n - 1, a], fig=RUL(a + n), reason=f"Count the jumps from {a} to {a + n}: {n}. The line is {n} cm long.", hint="A ruler is like a number line. Count the spaces, not the marks.")


def s2_longer(o, r):
    a, b_ = r.sample(range(4, 30), 2); want = pick(r, ["longer", "shorter"]); ans = "Line A" if (a > b_) == (want == "longer") else "Line B"
    return P(o, f"Line A is {a} cm long. Line B is {b_} cm long. Which line is {want}?", ans, ["Line A" if ans == "Line B" else "Line B"], reason=f"{max(a, b_)} cm is longer than {min(a, b_)} cm.")


def s2_metre(o, r):
    a = 10 * r.randint(1, 9)
    return N(o, f"A metre ruler is 100 cm long. An ant walks along it from 0 to {a} cm. How many more centimetres to the end?", 100 - a, [110 - a, 90 - a, a], d="H", reason=f"{a} + {100 - a} = 100.", hint="Which tens number makes 100?")


def s2_draw(o, r):
    a, b_ = r.randint(3, 12), r.randint(2, 8)
    return N(o, f"{pick(r, NAMES)} draws a line {a} cm long. Then the line is made {b_} cm longer. How long is the line now, in cm?", a + b_, near(r, a + b_, 1, 30), reason=f"{a} + {b_} = {a + b_} cm.", fig=RUL(a))


# ---- 4 Statistics
def s2_tally(o, r):
    cats = r.sample(PETS if r.random() < 0.5 else FRUITS, 3); vals = r.sample(range(2, 15), 3); k = r.randint(0, 3)
    fig = {"kind": "ctable", "cols": ["", "Tally"], "rows": [[c.capitalize(), tally(v)] for (c, _), v in zip(cats, vals)], "rh": 46}; pc = {c: e for c, e in cats}
    if k == 0:
        i = r.randrange(3); return N(o, f"Look at the tally chart. How many {cats[i][0]}?", vals[i], near(r, vals[i], 0, 16) + [vals[i] + 5], fig=fig, reason=f"Each 卌 is 5. Count in fives, then count on the ones: {vals[i]}.", hint="A gate of marks, 卌, is 5.")
    if k in (1, 2):
        j = max(range(3), key=lambda x: vals[x]) if k == 1 else min(range(3), key=lambda x: vals[x])
        return PIC(f"Look at the tally chart. Which has the {'most' if k == 1 else 'fewest'}?", cats[j][0], [(c, "") for c, _ in cats if c != cats[j][0]], pics=pc, o=o, fig=fig, reason=f"{cats[j][0].capitalize()} has {vals[j]}, the {'largest' if k == 1 else 'smallest'} number.")
    i, j = r.sample(range(3), 2)
    return N(o, f"Look at the tally chart. How many {cats[i][0]} and {cats[j][0]} altogether?", vals[i] + vals[j], near(r, vals[i] + vals[j], 0, 30), d="H", fig=fig, reason=f"{vals[i]} + {vals[j]} = {vals[i] + vals[j]}.")


def s2_tallymark(o, r):
    n = r.randint(3, 19)
    if r.random() < 0.5: return N(o, f"How many does this tally show?   {tally(n)}", n, near(r, n, 1, 21) + [n + 5], reason=f"Each 卌 is 5: {n // 5} lots of five and {n % 5} more make {n}.")
    return P(o, f"Which tally shows {n}?", tally(n), [tally(n + 1), tally(n - 1 if n % 5 else n + 5)], d="H", reason=f"{n} is {n // 5} lots of five and {n % 5} more.")


# ---- 5 Working with numbers to 100
def s2_add_ones(o, r):
    a, b_ = r.randint(11, 89), r.randint(2, 9)
    return N(o, f"{a} + {b_} = ?", a + b_, near(r, a + b_, 0, 100, far=True), fig={"kind": "numline", "min": a // 10 * 10, "max": a // 10 * 10 + 20, "mark": a} if r.random() < 0.5 else None,
             reason=f"Start at {a} and count on {b_}: {a + b_}.", hint="Count on in ones from the bigger number.")


def s2_add_tens(o, r):
    a, t = r.randint(5, 69), r.randint(1, 3)
    if a + 10 * t > 99: return None
    return N(o, f"{a} + {10 * t} = ?", a + 10 * t, [a + t, a + 10 * t + 10, a + 10 * t - 10, a + 10 * t + 1], fig=TO(a), reason=f"Adding tens changes only the tens digit: {a} + {10 * t} = {a + 10 * t}.")


def s2_three(o, r):
    a = r.randint(1, 9); c = r.randint(1, 9); ns = [a, 10 - a, c]; r.shuffle(ns)
    return N(o, f"{ns[0]} + {ns[1]} + {ns[2]} = ?", 10 + c, near(r, 10 + c, 0, 30), reason=f"Look for a pair that makes 10: {a} + {10 - a} = 10. Then 10 + {c} = {10 + c}.", hint="Find two numbers that make 10 first.")


def s2_tens100(o, r):
    a = 10 * r.randint(1, 9); k = r.randint(0, 1)
    if k == 0: return N(o, f"{a} + ? = 100", 100 - a, [110 - a, 90 - a, a], reason=f"{a // 10} + {10 - a // 10} = 10, so {a} + {100 - a} = 100.", hint="Use the number bonds to 10.")
    b_ = 10 * r.randint(1, 9 - a // 10) if a < 90 else None
    if not b_: return None
    return N(o, f"{a} + {b_} = ?", a + b_, [a + b_ + 10, a + b_ - 10, a // 10 + b_ // 10], reason=f"{a // 10} tens + {b_ // 10} tens = {(a + b_) // 10} tens = {a + b_}.")


def s2_addstory(o, r):
    a, b_ = r.randint(21, 70), r.choice([2, 3, 4, 5, 6, 10, 20]); nm = pick(r, NAMES); x, _ = thing(r)
    return N(o, f"{nm} has {a} {x}s and gets {b_} more. How many {x}s does {nm} have now?", a + b_, near(r, a + b_, 0, 100, far=True), d="H", reason=f"{a} + {b_} = {a + b_}.")


def s2_sub_ones(o, r):
    a, b_ = r.randint(21, 99), r.randint(2, 9)
    return N(o, f"{a} − {b_} = ?", a - b_, near(r, a - b_, 0, 100, far=True), fig={"kind": "numline", "min": (a - b_) // 10 * 10, "max": (a - b_) // 10 * 10 + 20, "mark": a} if r.random() < 0.5 else None,
             reason=f"Start at {a} and count back {b_}: {a - b_}.", hint="Count back in ones.")


def s2_sub_tens(o, r):
    a, t = r.randint(31, 99), r.randint(1, 3)
    return N(o, f"{a} − {10 * t} = ?", a - 10 * t, [a - t, a - 10 * t + 10, a - 10 * t - 10, a - 10 * t - 1], fig=TO(a), reason=f"Taking away tens changes only the tens digit: {a} − {10 * t} = {a - 10 * t}.")


def s2_operation(o, r):
    a, b_ = r.randint(20, 80), r.choice([3, 4, 5, 6, 10, 20]); nm = pick(r, NAMES); add = r.random() < 0.5
    story = f"{nm} has {a} stickers and is given {b_} more. How many now?" if add else f"There are {a} birds on a wall. {b_} fly away. How many are left?"
    return P(o, f"{story} Which calculation solves the problem?", f"{a} {'+' if add else '−'} {b_}", [f"{a} {'−' if add else '+'} {b_}"], reason="‘More’ and ‘altogether’ tell us to add. ‘Fly away’, ‘left’ and ‘fewer’ tell us to subtract.", hint="Does the number get bigger or smaller?")


def s2_substory(o, r):
    a, b_ = r.randint(30, 95), r.choice([2, 3, 5, 6, 10, 20, 30]); k = r.randint(0, 1)
    story = f"A shop has {a} apples. It sells {b_}. How many apples are left?" if k else f"A bus has {a} people on it. {b_} people get off. How many people are on the bus now?"
    return N(o, story, a - b_, near(r, a - b_, 0, 100, far=True) + [a + b_], d="H", reason=f"{a} − {b_} = {a - b_}.")


def s2_oddcalc(o, r):
    n = r.randint(25, 70); good = [f"{n + 10} − 10", f"{n + 3} − 3", f"{n - 10} + 10", f"{n - 2} + 2"]; bad = [f"{n + 10} − 1", f"{n - 10} + 1", f"{n + 1} + 1"]
    a = pick(r, bad)
    return P(o, f"Which calculation does NOT make {n}?", a, r.sample(good, 2), d="H", reason=f"The other two calculations both make {n}.")


def s2_repeat(o, r):
    k = r.choice([2, 5, 10]); n = r.randint(2, 5); add = " + ".join([str(k)] * n)
    if r.random() < 0.5: return P(o, f"{add} is the same as…", f"{n} × {k}", [f"{n} + {k}", f"{n + 1} × {k}"], reason=f"There are {n} lots of {k}: {n} × {k} = {n * k}.", fig=ARR(n, k) if k <= 5 else None)
    return N(o, f"{add} = ?", n * k, [n * k + k, n * k - k, n + k], reason=f"{n} lots of {k} is {n * k}.", fig=ARR(n, k) if k <= 5 else None)


def s2_array(o, r):
    rows, cols = r.randint(2, 5), r.choice([2, 5]) if r.random() < 0.7 else r.randint(2, 5)
    if rows == cols: return None
    if r.random() < 0.5: return P(o, f"The array has {rows} rows with {cols} in each row. Which multiplication matches it?", f"{rows} × {cols}", [f"{rows} + {cols}", f"{rows} × {cols + 1}"], fig=ARR(rows, cols), reason=f"{rows} rows of {cols} is {rows} × {cols} = {rows * cols}.")
    return N(o, f"The array has {rows} rows with {cols} in each row. How many dots are there altogether?", rows * cols, [rows + cols, rows * cols + cols, rows * cols - rows], fig=ARR(rows, cols), reason=f"{rows} × {cols} = {rows * cols}.")


LEGS = [("duck", 2), ("hen", 2), ("bird", 2)]
def s2_legs(o, r):
    k = r.randint(0, 2); n = r.randint(2, 9)
    if k == 0:
        x, _ = pick(r, LEGS); return N(o, f"A {x} has 2 legs. How many legs do {n} {x}s have?", 2 * n, [2 * n + 2, 2 * n - 2, n + 2], d="H", reason=f"{n} × 2 = {2 * n}.", fig={"kind": "emojis", "groups": [["@" + x, n]], "per": 5, "size": 30})
    if k == 1: return N(o, f"Each hand has 5 fingers. How many fingers are on {n} hands?", 5 * n, [5 * n + 5, 5 * n - 5, n + 5], d="H", reason=f"{n} × 5 = {5 * n}.")
    return N(o, f"There are 10 crayons in a box. How many crayons are in {n} boxes?", 10 * n, [10 * n + 10, 10 * n - 10, n + 10], d="H", reason=f"{n} × 10 = {10 * n}.")


def s2_table(o, r):
    k = r.choice([2, 5, 10]); a = k * r.randint(1, 10); ws = [x for x in (a + 1, a - 1, a + 3) if x % k]
    return N(o, f"Which number is in the multiplication table for {k}?", a, ws, d="H", reason=f"The table for {k}: " + ", ".join(str(k * i) for i in range(1, 11)) + ".")


def s2_grouping(o, r):
    k = r.choice([2, 5, 10]); n = r.randint(2, 9); x, e = thing(r)
    return N(o, f"{n * k} {x}s are put into bags of {k}. How many bags are needed?", n, near(r, n, 0, 12) + [k], fig={"kind": "emojis", "groups": [[e, k] for _ in range(n)], "per": k, "size": 24} if n * k <= 30 else None,
             reason=f"{n * k} ÷ {k} = {n}, because {n} groups of {k} make {n * k}.", hint=f"Count in {k}s until you reach {n * k}.")


def s2_jumps(o, r):
    k = r.choice([2, 5, 10]); n = r.randint(2, 6 if k != 2 else 9)
    return N(o, f"Start at {n * k} on the number line. Jump back in {k}s to 0. How many jumps is that?", n, near(r, n, 0, 12) + [k], reason=f"Take away {k} again and again: {n} jumps. So {n * k} ÷ {k} = {n}.", hint=f"Count the jumps: {n * k}, {n * k - k}, …")


def s2_div(o, r):
    k = r.choice([2, 5, 10]); n = r.randint(1, 10)
    return N(o, f"{n * k} ÷ {k} = ?", n, near(r, n, 0, 12) + [n * k - k], reason=f"{n} × {k} = {n * k}, so {n * k} ÷ {k} = {n}.")


def s2_arraydiv(o, r):
    rows, cols = r.randint(2, 5), r.choice([2, 5])
    return N(o, f"There are {rows * cols} dots in {rows} equal rows. How many dots are in each row?", cols, [rows, cols + 1, cols - 1, rows * cols], fig=ARR(rows, cols), reason=f"{rows * cols} ÷ {rows} = {cols}.")


def s2_teams(o, r):
    k = r.choice([2, 5, 10]); n = r.randint(2, 10)
    return N(o, f"{n * k} children get into teams of {k}. How many teams are there?", n, near(r, n, 0, 12) + [k], d="H", reason=f"{n * k} ÷ {k} = {n}.")


def s2_muldiv(o, r):
    k = r.choice([2, 5, 10]); n = r.randint(2, 9); mul = r.random() < 0.5
    story = f"There are {n} plates with {k} cakes on each plate. How many cakes altogether?" if mul else f"{n * k} cakes are shared equally between {k} plates. How many cakes on each plate?"
    return P(o, f"{story} Which calculation solves the problem?", f"{n} × {k}" if mul else f"{n * k} ÷ {k}", [f"{n * k} ÷ {k}" if mul else f"{n * k} × {k}", f"{n} + {k}" if mul else f"{n * k} − {k}"], d="H",
             reason="Equal groups put together: multiply. A whole shared into equal groups: divide.")


# ---- 6 Money
US = [("penny", 1), ("nickel", 5), ("dime", 10), ("quarter", 25)]
def s2_coins(o, r):
    c = r.choice([5, 10]); n = r.randint(2, 9)
    return N(o, f"Count in {'fives' if c == 5 else 'tens'}. What is the total value of {n} coins of {c}c each?", n * c, [n * c + c, n * c - c, n + c], fig={"kind": "emojis", "groups": [["@coin%d" % c, n]], "per": 5, "size": 40}, reason=f"{n} × {c} = {n * c}. That is {n * c} cents.")


def s2_coinname(o, r):
    nm, v = pick(r, US)
    if r.random() < 0.5: return N(o, f"In US money, how many cents is a {nm} worth?", v, [x for _, x in US if x != v][r.randrange(2):], pic="@coin%d" % v, reason=f"A {nm} is worth {v} cent{'s' if v > 1 else ''}.")
    return P(o, f"Which US coin is worth {v} cent{'s' if v > 1 else ''}?", nm, [x for x, _ in US if x != nm][r.randrange(2):], pic="@coin%d" % v, reason=f"A {nm} is worth {v} cent{'s' if v > 1 else ''}.")


def s2_mix(o, r):
    cs = sorted([pick(r, [5, 10, 10, 25, 1]) for _ in range(r.choice([2, 3]))], reverse=True); s = sum(cs)
    return N(o, f"{pick(r, NAMES)} has these coins: {' and '.join(f'{c}c' for c in cs)}. How much money is that, in cents?", s, [s + 5, s - 5, s + 10, s + 1], fig=COINFIG(cs),
             reason=f"{' + '.join(map(str, cs))} = {s} cents.", hint="Start with the coin that is worth the most.")


def s2_dollar(o, r):
    k = r.randint(0, 2)
    if k == 0:
        c = r.choice([50, 75, 90, 99, 110, 150]); a = "1 dollar" if c < 100 else f"{c} cents"
        return P(o, f"Which is worth more: 1 dollar or {c} cents?", a, [f"{c} cents" if c < 100 else "1 dollar"], reason="1 dollar is the same as 100 cents.")
    if k == 1: return N(o, "How many cents are the same as 1 dollar?", 100, [10, 50], reason="100 cents = 1 dollar.")
    d = r.randint(2, 9); return N(o, f"{pick(r, NAMES)} has {d} banknotes of 10 dollars each. How many dollars is that?", 10 * d, [10 * d + 10, 10 * d - 10, d + 10], reason=f"{d} × 10 = {10 * d} dollars.")


def s2_makeamount(o, r):
    amt, good, bad = pick(r, [(30, "10c + 10c + 10c", ["25c + 10c", "5c + 5c + 10c"]), (35, "25c + 10c", ["10c + 10c + 10c", "25c + 5c"]), (20, "10c + 5c + 5c", ["10c + 5c", "25c + 5c"]), (50, "25c + 25c", ["25c + 10c + 10c", "10c + 10c + 10c + 10c"]),
                              (15, "10c + 5c", ["5c + 5c", "10c + 10c"]), (40, "25c + 10c + 5c", ["25c + 10c", "10c + 10c + 10c"]), (60, "25c + 25c + 10c", ["25c + 25c", "25c + 10c + 10c + 10c + 10c"])])
    return P(o, f"Which coins make exactly {amt} cents?", good, bad, d="H", reason=f"{good.replace('c', '')} = {amt}.", hint="Add the coin values.")


def s2_spend(o, r):
    a, b_ = 10 * r.randint(4, 9), 10 * r.randint(1, 3); nm = pick(r, NAMES)
    return N(o, f"{nm} has {a} dollars and spends {b_} dollars on books. How many dollars does {nm} have left?", a - b_, [a + b_, a - b_ + 10, a - b_ - 10], d="H", reason=f"{a} − {b_} = {a - b_} dollars.")


# ---- 7 Time
UNITS_T = ["second", "minute", "hour", "day", "week", "month", "year"]
def s2_units(o, r):
    xs = sorted(r.sample(range(7), 3)); short = r.random() < 0.5; a = UNITS_T[xs[0] if short else xs[2]]
    return P(o, f"Which is the {'shortest' if short else 'longest'} time?", "1 " + a, ["1 " + UNITS_T[i] for i in xs if UNITS_T[i] != a], reason="From shortest to longest: second, minute, hour, day, week, month, year.")


def s2_timefact(o, r):
    q, a, ws, why = pick(r, [("How many days are in a week?", 7, [5, 10], "A week has 7 days."), ("How many months are in a year?", 12, [10, 7], "A year has 12 months."), ("How many hours are in a day?", 24, [12, 60], "A day has 24 hours."),
                             ("How many minutes are in an hour?", 60, [24, 100], "An hour has 60 minutes."), ("How many seconds are in a minute?", 60, [10, 100], "A minute has 60 seconds.")])
    return N(o, q, a, ws, reason=why, pic="@calendar")


def s2_monthnum(o, r):
    i = r.randrange(12)
    if r.random() < 0.5: return P(o, f"Which month is the {ordl(i + 1)} month of the year?", MONTHS[i], [MONTHS[(i + 1) % 12], MONTHS[(i - 1) % 12]], pic="@calendar", reason=f"Count the months from January: {MONTHS[i]} is the {ordl(i + 1)}.")
    return N(o, f"We can write a month as a number. Which number is {MONTHS[i]}?", i + 1, near(r, i + 1, 1, 12), pic="@calendar", reason=f"{MONTHS[i]} is the {ordl(i + 1)} month, so its number is {i + 1}.")


def s2_date(o, r):
    d, i = r.randint(13, 28), r.randrange(12)
    if r.random() < 0.5: return P(o, f"Which shows the date {ordl(d)} {MONTHS[i]} in numbers (day, then month)?", f"{d}/{i + 1}", [f"{i + 1}/{d}", f"{d}/{(i + 1) % 12 + 1}"], d="H", reason=f"The day is {d} and {MONTHS[i]} is month {i + 1}: {d}/{i + 1}.")
    return P(o, f"A date is written as {d}/{i + 1} (day, then month). Which date is it?", f"{ordl(d)} {MONTHS[i]}", [f"{ordl(d)} {MONTHS[(i + 1) % 12]}", f"{ordl(d - 1)} {MONTHS[i]}"], d="H", reason=f"Month {i + 1} is {MONTHS[i]}.")


def s2_week(o, r):
    d = r.randint(1, 20); i, j = r.randrange(7), r.randrange(12); back = r.random() < 0.3 and d > 7
    return P(o, f"Today is {DAYS[i]} {ordl(d)} {MONTHS[j]}. What {'was the date last' if back else 'is the date next'} {DAYS[i]}?", f"{ordl(d - 7 if back else d + 7)} {MONTHS[j]}", [f"{ordl(d + 1)} {MONTHS[j]}", f"{ordl(d + 5)} {MONTHS[j]}"], d="H",
             pic="@calendar", reason=f"A week is 7 days: {d} {'−' if back else '+'} 7 = {d - 7 if back else d + 7}.")


# ---- 8 Numbers to 100 (2)
def s2_words(o, r):
    n = r.randint(21, 99)
    if r.random() < 0.5: return N(o, f"Which number is {nw(n)}?", n, [10 * (n % 10) + n // 10, n + 10, n - 10, n + 1], reason=f"{nw(n).capitalize()} is {n // 10} tens and {n % 10} ones: {n}.")
    w = [x for x in (10 * (n % 10) + n // 10, n + 10 if n < 90 else n - 10, n + 1) if 20 < x < 100 and x != n]
    return P(o, f"Which words say {n}?", nw(n), [nw(x) for x in w], reason=f"{n} is {n // 10} tens and {n % 10} ones: {nw(n)}.")


def s2_round(o, r):
    n = r.choice([x for x in range(11, 99) if x % 10]); a = (n + 5) // 10 * 10; lo = n // 10 * 10
    return N(o, f"Round {n} to the nearest 10.", a, [lo if a != lo else lo + 10, a + 10, a - 10], fig={"kind": "numline", "min": lo, "max": lo + 10, "mark": n},
             reason=f"{n} is between {lo} and {lo + 10}. The ones digit is {n % 10}, so it is nearer to {a}." if n % 10 != 5 else f"{n} is exactly half way. When the ones digit is 5 we round up: {a}.", hint="Is the ones digit 5 or more? Then round up.")


def s2_regroup(o, r):
    n = r.choice([x for x in range(31, 99) if x % 10]); t, u = divmod(n, 10)
    return N(o, f"{n} is {t} tens and {u} ones. It is also {t - 1} tens and how many ones?", u + 10, [u, u + 1, 10], d="H", reason=f"Change one ten for 10 ones: {t - 1} tens and {u + 10} ones is still {n}.", fig=TO(n))


def s2_roundlen(o, r):
    n = r.choice([x for x in range(21, 99) if x % 10]); u, x = pick(r, [("centimetres", "ribbon"), ("metres", "path"), ("centimetres", "stick"), ("metres", "fence")]); a = (n + 5) // 10 * 10
    return N(o, f"A {x} is {n} {u} long. Round the length to the nearest 10 {u}.", a, [a + 10, a - 10, n // 10 * 10 if a != n // 10 * 10 else a + 20], d="H", reason=f"{n} is nearest to {a}.")


def s2_wordcalc(o, r):
    a, b_ = r.randint(21, 79), r.choice([10, 10, 20]); up = r.random() < 0.6 or a - b_ < 21; c = a + b_ if up else a - b_
    return P(o, f"{nw(a).capitalize()} {'add' if up else 'take away'} {nw(b_)} is…", nw(c), [nw(c + 10 if c < 90 else c - 20), nw(c + 1)], d="H", reason=f"{a} {'+' if up else '−'} {b_} = {c}: {nw(c)}.")


def s2_halfback(o, r):
    n = r.randint(1, 10); q = r.random() < 0.4 and n <= 5
    return N(o, f"{'A quarter' if q else 'Half'} of a number is {n}. What is the number?", (4 if q else 2) * n, [n, 2 * n if q else 4 * n, n + 2, 2 * n + 2], d="H", reason=f"{'Four quarters' if q else 'Two halves'} make the whole: {n} × {4 if q else 2} = {(4 if q else 2) * n}.")


def s2_numden(o, r):
    k = r.randint(0, 3)
    if k == 0: return P(o, "In a fraction, what do we call the number below the line?", "denominator", ["numerator"], reason="The denominator, below the line, tells us how many equal parts the whole has.")
    if k == 1: return P(o, "In a fraction, what do we call the number above the line?", "numerator", ["denominator"], reason="The numerator, above the line, tells us how many parts we have.")
    f, d = pick(r, [("one half", 2), ("one quarter", 4), ("three quarters", 4)])
    if k == 2: return N(o, f"In {f}, how many equal parts is the whole cut into?", d, [1, 3, 2 if d == 4 else 4], reason=f"{f.capitalize()}: the whole has {d} equal parts.")
    return N(o, f"Three quarters of a pizza are left. How many quarters is that?", 3, [1, 4], reason="Three quarters means 3 of the 4 equal parts.", fig=PIE(3))


def s2_fracstory(o, r):
    n = 2 * r.randint(2, 10); a, b_ = r.sample(NAMES, 2); x, e = thing(r)
    if n % 4 == 0 and r.random() < 0.4: return N(o, f"4 children share {n} {x}s equally. How many {x}s does each child get?", n // 4, [n // 2, n // 4 + 1, n // 4 - 1], d="H", reason=f"A quarter of {n} is {n // 4}.")
    return N(o, f"{a} and {b_} share {n} {x}s equally. How many {x}s does each child get?", n // 2, [n, n // 2 + 1, n // 2 - 1], d="H", reason=f"Half of {n} is {n // 2}.")


def s2_fracmore(o, r):
    n = 4 * r.randint(1, 5)
    return P(o, f"Which is more: half of {n} or a quarter of {n}?", f"half of {n}", [f"a quarter of {n}"], d="H", reason=f"Half of {n} is {n // 2}. A quarter of {n} is {n // 4}.")


# ---- 9 Statistics (2)
def s2_key(o, r):
    cats = r.sample(FRUITS, 3); vals = r.sample(range(1, 6), 3); i = r.randrange(3); k = r.randint(0, 1)
    fig = {"kind": "emojis", "groups": [[e, v] for (_, e), v in zip(cats, vals)], "per": 10, "size": 32}
    if k == 0: return N(o, f"In this pictogram, each picture stands for 2 children. How many children chose {cats[i][0]}?", 2 * vals[i], [vals[i], 2 * vals[i] + 2, 2 * vals[i] - 1], d="H", fig=fig, reason=f"There are {vals[i]} pictures. {vals[i]} × 2 = {2 * vals[i]} children.", hint="Count in twos.")
    return N(o, "In this pictogram, each picture stands for 2 children. How many children are there altogether?", 2 * sum(vals), [sum(vals), 2 * sum(vals) + 2, 2 * sum(vals) - 2], d="H", fig=fig, reason=f"There are {sum(vals)} pictures. {sum(vals)} × 2 = {2 * sum(vals)} children.")


def s2_numvenn(o, r):
    odd = r.sample([1, 3, 5, 7, 9], 2); big = r.sample([12, 14, 16, 18, 20], 2); both = r.sample([11, 13, 15, 17, 19], 2); k = r.randint(0, 2)
    fig = {"kind": "venn", "sets": ["Odd numbers", "More than 10"], "a": [str(x) for x in odd], "b": [str(x) for x in big], "ab": [str(x) for x in both]}
    if k == 0: return P(o, "Look at the Venn diagram. Where does the number " + str(r.choice([21, 23, 25])) + " go?", "In the middle", ["Only in “Odd numbers”", "Only in “More than 10”"], d="H", fig=fig, reason="It is odd AND it is more than 10, so it belongs to both sets.")
    if k == 1: return N(o, "Look at the Venn diagram. Which number is odd and also more than 10?", both[0], [odd[0], big[0]], fig=fig, reason="Numbers in the middle belong to both sets.")
    return N(o, "Look at the Venn diagram. How many numbers are in the set “More than 10”? Count the middle part too.", 4, [2, 6], fig=fig, reason=f"{', '.join(map(str, big + both))}: that is 4 numbers.")


# ---- 10 Calculating
def s2_diff2(o, r):
    a, b_ = r.sample(range(21, 99), 2)
    if abs(a - b_) < 11: return None
    return N(o, f"What is the difference between {max(a, b_)} and {min(a, b_)}?", abs(a - b_), near(r, abs(a - b_), 0, 100, far=True), fig=TO(max(a, b_)), reason=f"{max(a, b_)} − {min(a, b_)} = {abs(a - b_)}.", hint="Take away the tens, then the ones.")


def s2_est(o, r):
    a, b_ = r.choice([x for x in range(21, 49) if x % 10 not in (0, 5)]), r.choice([x for x in range(21, 49) if x % 10 not in (0, 5)]); ra, rb = (a + 5) // 10 * 10, (b_ + 5) // 10 * 10
    return N(o, f"Round each number to the nearest 10 to estimate {a} + {b_}.", ra + rb, [ra + rb + 10, ra + rb - 10, ra + rb + 20], d="H", reason=f"{a} is about {ra} and {b_} is about {rb}. {ra} + {rb} = {ra + rb}. (The exact answer is {a + b_}.)")


def s2_wrong(r):
    a, b_ = r.randint(21, 60), r.randint(12, 38); ok = r.random() < 0.5; c = a + b_ if ok else a + b_ + r.choice([10, -10, 1])
    return (f"{a} + {b_} = {c}.", ok, f"Add the tens, then the ones: {a} + {b_} = {a + b_}.", None)


def s2_inverse(o, r):
    a, b_ = r.randint(12, 60), r.randint(11, 38); c = a + b_
    if r.random() < 0.5: return P(o, f"{a} + {b_} = {c}. Which subtraction checks it?", f"{c} − {b_} = {a}", [f"{a} − {b_} = {c}", f"{c} − {a} = {c}"], reason="Subtraction undoes addition: take one part away from the total and you get the other part.")
    return P(o, f"{c} − {b_} = {a}. Which addition checks it?", f"{a} + {b_} = {c}", [f"{c} + {b_} = {a}", f"{c} + {a} = {b_}"], reason="Addition undoes subtraction: the answer plus what you took away gives the start number.")


def s2_family(o, r):
    a, b_ = r.sample(range(3, 30), 2); c = a + b_; good = [f"{a} + {b_} = {c}", f"{b_} + {a} = {c}", f"{c} − {a} = {b_}", f"{c} − {b_} = {a}"]; bad = [f"{c} + {a} = {b_}", f"{a} − {b_} = {c}", f"{c} − {a} = {a}", f"{b_} − {a} = {c}"]
    if r.random() < 0.5: return P(o, f"Which fact belongs to the fact family of {a}, {b_} and {c}?", pick(r, good), r.sample(bad, 2), reason=f"The family: {'; '.join(good)}.")
    return P(o, f"Which fact does NOT belong to the fact family of {a}, {b_} and {c}?", pick(r, bad), r.sample(good, 2), d="H", reason=f"The family: {'; '.join(good)}.")


def s2_missing(o, r):
    a, b_ = r.randint(5, 40), r.randint(5, 40); c = a + b_; k = r.randint(0, 1)
    if k == 0: return N(o, f"? + {b_} = {c}", a, near(r, a, 0, 100, far=True), fig=TO(c), reason=f"Use the inverse: {c} − {b_} = {a}.", hint="Take the number you know away from the total.")
    return N(o, f"{c} − ? = {a}", b_, near(r, b_, 0, 100, far=True), d="H", reason=f"{c} − {a} = {b_}, so {c} − {b_} = {a}.")


def s2_comp(o, r):
    a, b_ = 10 * r.randint(1, 5), 10 * r.randint(1, 4); c = a + b_
    return N(o, f"{a} + {b_} = {c}. So {c} − {b_} = ?", a, [b_, c, a + 10, a - 10], fig=TO(c), reason=f"{a} and {b_} are the two parts of {c}. Take one part away and the other is left.")


def s2_double(o, r):
    n = r.randint(2, 10)
    if r.random() < 0.5: return N(o, f"Double {n} is the same as {n} × 2. What is double {n}?", 2 * n, [2 * n + 2, 2 * n - 2, n + 2], reason=f"{n} + {n} = {2 * n}.", fig=ARR(2, n))
    return P(o, f"Which is the same as double {n}?", f"{n} × 2", [f"{n} + 2", f"{n} × 10"], reason=f"Doubling is multiplying by 2: {n} × 2 = {2 * n}.")


def s2_swap(o, r):
    a, b_ = r.sample([1, 2, 5, 10, 3, 4], 2)
    return N(o, f"{a} × {b_} = {b_} × ?", a, [b_, a * b_, a + 1], reason=f"We can multiply in any order: {a} × {b_} = {b_} × {a} = {a * b_}.", fig=ARR(min(a, 5), min(b_, 5)) if a <= 5 and b_ <= 5 else TF(10))


def s2_ten_five(o, r):
    n = r.randint(1, 10)
    if r.random() < 0.5: return N(o, f"5 × {n} = {5 * n}. So 10 × {n} = ?", 10 * n, [5 * n + 10, 5 * n, 10 * n + 10, 10 + n], reason=f"10 is double 5, so the answer is double: {10 * n}.")
    return N(o, f"1 × {n} = {n}. So 2 × {n} = ?", 2 * n, [n, 2 * n + 2, n + 2, 2 * n - 1], reason=f"2 is double 1, so the answer is double: {2 * n}.")


def s2_value(o, r):
    (a, b_), (c, d) = r.sample([(2, 10), (5, 5), (5, 4), (2, 5), (10, 3), (5, 6), (2, 9), (10, 4), (5, 3), (2, 8), (1, 9), (5, 8)], 2)
    if a * b_ == c * d: return None
    big = r.random() < 0.5; x = (a, b_) if (a * b_ > c * d) == big else (c, d)
    return P(o, f"Which has the {'greater' if big else 'smaller'} value?", f"{x[0]} × {x[1]}", [f"{y[0]} × {y[1]}" for y in ((a, b_), (c, d)) if y != x], d="H", reason=f"{a} × {b_} = {a * b_} and {c} × {d} = {c * d}.")


def s2_equiv(o, r):
    q, a, ws = pick(r, [("2 × 10", "5 × 4", ["2 × 5", "5 × 5"]), ("10 × 1", "5 × 2", ["2 × 2", "5 × 1"]), ("5 × 6", "10 × 3", ["10 × 6", "5 × 3"]), ("2 × 5", "1 × 10", ["1 × 5", "2 × 10"]), ("10 × 4", "5 × 8", ["5 × 4", "10 × 8"]), ("5 × 2", "2 × 5", ["2 × 2", "5 × 5"]),
                        ("10 × 2", "2 × 10", ["2 × 2", "10 × 10"]), ("5 × 10", "10 × 5", ["5 × 5", "10 × 10"])])
    return P(o, f"Which multiplication has the same value as {q}?", a, ws, d="H", reason=f"Both make the same product.")


def s2_cost(o, r):
    c = r.choice([2, 5, 10]); n = r.randint(2, 9); x, _ = thing(r)
    return N(o, f"One {x} costs {c}c. How much do {n} {x}s cost, in cents?", n * c, [n * c + c, n * c - c, n + c], d="H", reason=f"{n} × {c} = {n * c} cents.")


def s2_invdiv(o, r):
    k = r.choice([2, 5, 10]); n = r.randint(2, 10)
    if r.random() < 0.5: return N(o, f"{n} × {k} = {n * k}. So {n * k} ÷ {k} = ?", n, [k, n + 1, n - 1, n * k] if n != k else [n + 1, n - 1], reason=f"Division undoes multiplication: {n * k} ÷ {k} = {n}.")
    return P(o, f"Which division fact goes with {n} × {k} = {n * k}?", f"{n * k} ÷ {k} = {n}", [f"{n} ÷ {k} = {n * k}", f"{n * k} ÷ {n * k} = {k}"], reason=f"The product, {n * k}, is the number we divide.")


def s2_halve(o, r):
    n = r.randint(1, 10)
    if r.random() < 0.5: return N(o, f"Halving is the same as dividing by 2. What is half of {2 * n}?", n, [2 * n, n + 1, n - 1, 4 * n], reason=f"{2 * n} ÷ 2 = {n}.", fig=ARR(2, n))
    return N(o, f"{2 * n} ÷ 2 = ?", n, [2 * n, n + 1, n - 1, n + 2], reason=f"Half of {2 * n} is {n}.")


def s2_quarter(o, r):
    n = r.randint(1, 5)
    return N(o, f"To find a quarter, halve and halve again. Half of {4 * n} is {2 * n}. What is a quarter of {4 * n}?", n, [2 * n, n + 1, 4 * n, n + 2], d="H", fig=ARR(4, n), reason=f"Half of {4 * n} is {2 * n}. Half of {2 * n} is {n}.")


def s2_snake(o, r):
    n = 2 * r.randint(3, 10); x = pick(r, ["cubes", "beads", "bricks"])
    return N(o, f"{pick(r, NAMES)} makes a snake of {n} {x}, then breaks it into 2 equal parts. How many {x} are in each part?", n // 2, [n, n // 2 + 1, n // 2 - 1, n // 2 + 2], d="H", reason=f"{n} ÷ 2 = {n // 2}.")


# ---- 11 Geometry (2)
HAND = {"a quarter turn": 1, "a half turn": 2, "a three-quarter turn": 3, "a whole turn": 4}
def s2_hand(o, r, anti=None):
    t = pick(r, list(HAND)); acw = (r.random() < 0.35) if anti is None else anti; st = r.choice([12, 12, 3, 6, 9]); a = ((st % 12) // 3 + (-HAND[t] if acw else HAND[t])) % 4 * 3 or 12
    return N(o, f"The minute hand starts at {st}. It makes {t} {'anticlockwise' if acw else 'clockwise'}. Which number does it point to now?", a, [x for x in (3, 6, 9, 12) if x != a][r.randrange(2):], d="H" if acw or st != 12 else "M",
             fig={"kind": "clock", "h": 12, "m": st * 5 % 60}, reason=f"Each quarter turn moves the hand past three numbers. It now points to {a}.", hint="Clockwise is the way the hands of a clock move.")


def s2_turnword(o, r):
    q, a, ws, why = pick(r, [("The hands of a clock move round to the right. What do we call this direction?", "clockwise", ["anticlockwise"], "Clockwise is the way clock hands move."),
                             ("A turn the opposite way to the hands of a clock is…", "anticlockwise", ["clockwise"], "Anticlockwise is the opposite of clockwise."),
                             ("How many quarter turns make a whole turn?", "4", ["2", "3"], "Four quarter turns take you all the way round."), ("How many quarter turns make a half turn?", "2", ["1", "4"], "Two quarter turns make a half turn."),
                             ("A quarter turn makes a square corner. What do we call this angle?", "a right angle", ["a whole turn", "a straight line"], "A quarter turn is a right angle."),
                             ("How many half turns make a whole turn?", "2", ["1", "4"], "Two half turns take you all the way round.")])
    return P(o, q, a, ws, reason=why)


def s2_rightangles(o, r):
    s, n = pick(r, [("square", 4), ("rectangle", 4)]); k = r.randint(0, 1)
    if k == 0: return N(o, f"How many right angles does a {s} have?", n, [2, 3], fig=shp(s), reason=f"Each of the 4 corners of a {s} is a right angle: a quarter turn.")
    x = pick(r, ["book", "door", "window", "table"]); return P(o, f"Look at a corner of a {x}. What kind of angle is it?", "a right angle", ["a half turn", "a whole turn"], pic="@" + x, reason="A square corner is a right angle: a quarter turn.")


def s2_same(o, r):
    s, n = pick(r, [("square", 4), ("rectangle", 2)])
    return N(o, f"Turn a {s} through one whole turn. How many times does it look the same as at the start?", n, [1, 2, 3, 4], d="H", fig=shp(s), reason=f"A {s} looks the same {n} times in one whole turn.")


def s2_twoturns(o, r):
    a, b_, c = pick(r, [("a quarter turn", "a quarter turn", "a half turn"), ("a half turn", "a half turn", "a whole turn"), ("a half turn", "a quarter turn", "a three-quarter turn"), ("a quarter turn", "a three-quarter turn", "a whole turn")])
    return P(o, f"{pick(r, NAMES)} makes {a} clockwise, then {b_} clockwise. What turn is that altogether?", c, [x for x in ("a quarter turn", "a half turn", "a three-quarter turn", "a whole turn") if x != c][r.randrange(2):], d="H", reason=f"{a.capitalize()} and {b_} make {c}.")


def s2_circle(o, r):
    q, a, ws, why = pick(r, [("What do we call the point in the middle of a circle?", "the centre", ["the edge", "the corner"], "The centre is the middle point of a circle."),
                             ("Fold a paper circle in half. What shape do you see?", "half a circle", ["a square", "a triangle"], "Folding in half gives a semicircle: half a circle."),
                             ("Fold a paper circle in half, then in half again. Open it. Where do the two fold lines cross?", "at the centre", ["at the edge", "they do not cross"], "The folds cross at the centre of the circle."),
                             ("How many sides and corners does a circle have?", "one curved side and no corners", ["four sides and four corners", "three sides and three corners"], "A circle has one curved side and no corners."),
                             ("You fold a circle in half and in half again. What angle is at the pointed corner?", "a right angle", ["a half turn", "a whole turn"], "A quarter of a circle has a right angle at the centre.")])
    return P(o, q, a, ws, reason=why, pic="@circle")


def s2_folds(o, r):
    k = r.randint(0, 2)
    if k == 0: return N(o, "Fold a paper circle in half and open it. How many equal parts can you see?", 2, [1, 4], reason="One fold through the centre makes 2 halves.", fig=PIE(0, (1, 1)))
    if k == 1: return N(o, "Fold a paper circle in half, then in half again, and open it. How many equal parts can you see?", 4, [2, 3], reason="Two folds through the centre make 4 quarters.", fig=PIE(0))
    return N(o, "A circle is folded into quarters. How many quarter turns take you all the way round the centre?", 4, [2, 3], d="H", reason="Four quarter turns make a whole turn.", fig=PIE(1))


def s2_across(o, r):
    n = r.randint(4, 20); x = pick(r, ["plate", "clock", "wheel", "paper circle", "drum"])
    if r.random() < 0.6: return N(o, f"A {x} measures {n} cm from edge to edge through the centre. {pick(r, NAMES)} measures through the centre again, in another direction. How many centimetres is it?", n, [n + 2, n - 2, 2 * n], fig=PIE(0, (1, 1)), reason="Every line across a circle through its centre is the same length.")
    return N(o, f"From the centre of a {x} to its edge is {n} cm. How far is it across the {x}, through the centre, in cm?", 2 * n, [n, n + 2, 2 * n + 2], d="H", fig=PIE(0, (1, 1)), reason=f"Across is two lots of centre-to-edge: {n} + {n} = {2 * n} cm.")


ROUND = [("coin", "@coin", True), ("clock", "@clock", True), ("ball", "@ball", True), ("book", "@book", False), ("box", "@box", False), ("door", "@door", False), ("window", "@window", False)]
def s2_round_things(o, r):
    y = pick(r, [x for x in ROUND if x[2]]); ns = r.sample([x for x in ROUND if not x[2]], 2)
    return PIC("Which of these has a circle shape?", y[0], [(n[0], f"A {n[0]} has straight sides.") for n in ns], pics={x[0]: x[1] for x in [y] + ns}, o=o, reason=f"The {y[0]} is round like a circle.")


# ---- 12 Telling the time
def s2_five(o, r):
    h = r.randint(1, 12); m = 5 * r.randint(1, 11); f = lambda hh, mm: f"{hh}:{mm:02d}"
    return P(o, "What time does the clock show?", f(h, m), [f(h, (m + 5) % 60 or 5), f(h % 12 + 1, m), f(m // 5, h * 5 % 60)], fig={"kind": "clock", "h": h, "m": m},
             reason=f"The minute hand points to {m // 5}. Count in fives: {m} minutes. The hour is {h}. The time is {f(h, m)}.", hint="Count in fives round the clock for the minutes.")


def s2_minutes(o, r):
    q, a, ws, why = pick(r, [("How many minutes are in a quarter of an hour?", 15, [5, 30], "A quarter of 60 minutes is 15 minutes."), ("How many minutes are in half an hour?", 30, [15, 45], "Half of 60 minutes is 30 minutes."),
                             ("How many minutes are in one hour?", 60, [30, 100], "One hour is 60 minutes."), ("The minute hand moves from one number to the next. How many minutes is that?", 5, [1, 10], "Each number on the clock is 5 minutes."),
                             ("How many minutes are in three quarters of an hour?", 45, [30, 15], "15 + 15 + 15 = 45 minutes.")])
    return N(o, q, a, ws, reason=why, pic="@clock")


def s2_digital(o, r):
    h = r.randint(1, 11); m = r.choice([0, 15, 30, 45]); d = f"{h}:{m:02d}"
    if r.random() < 0.5: return P(o, f"A digital clock shows {d}. Which words say the same time?", oclock(h, m), [oclock(h, (m + 30) % 60), oclock(h % 12 + 1, m), oclock(h, (m + 15) % 60)], reason=f"{d} is {oclock(h, m)}.")
    return P(o, f"Which digital clock shows {oclock(h, m)}?", d, [f"{h}:{(m + 30) % 60:02d}", f"{h % 12 + 1}:{m:02d}"] if m != 45 else [f"{h + 1}:45", f"{h}:15"], d="H", reason=f"{oclock(h, m).capitalize()} is {d}." if m != 45 else f"Quarter to {h + 1} is 45 minutes past {h}: {d}.")


def s2_later(o, r):
    h = r.randint(1, 10); a, ws, q = pick(r, [(f"half past {h}", [f"quarter to {h + 1}", f"{h + 1} o'clock"], f"It is quarter past {h}. What time will it be in 15 minutes?"), (f"{h + 1} o'clock", [f"quarter to {h + 1}", f"half past {h + 1}"], f"It is half past {h}. What time will it be in 30 minutes?"),
                                              (f"quarter to {h + 1}", [f"quarter past {h + 1}", f"{h + 1} o'clock"], f"It is half past {h}. What time will it be in 15 minutes?"), (f"{h + 1} o'clock", [f"quarter past {h}", f"half past {h + 1}"], f"It is quarter to {h + 1}. What time will it be in 15 minutes?")])
    return P(o, q, a, ws, d="H", reason="A quarter of an hour is 15 minutes. Half an hour is 30 minutes.")


# ---- 13 Measures (2)
MASSU = [("apple", "g"), ("pencil", "g"), ("leaf", "g"), ("egg", "g"), ("spoon", "g"), ("dog", "kg"), ("boy", "kg"), ("chair", "kg"), ("table", "kg"), ("horse", "kg")]
def s2_g_kg(o, r):
    x, u = pick(r, MASSU); full = {"g": "grams", "kg": "kilograms"}
    return P(o, f"Would you measure the mass of a {x} in grams or kilograms?", full[u], [full["kg" if u == "g" else "g"]], pic="@" + x, reason=f"A {x} is {'light, so we use grams' if u == 'g' else 'heavy, so we use kilograms'}.")


def s2_scale(o, r, unit="kilograms", what="mass"):
    n = r.randint(1, 9); x = pick(r, ["parcel", "bag of rice", "melon", "box"]) if what == "mass" else pick(r, ["bucket", "jug", "bowl", "tank"])
    return N(o, f"The arrow shows the mass of the {x}, in {unit}. What does the scale read?" if what == "mass" else f"The arrow shows how much water is in the {x}, in {unit}. What does the scale read?", n, near(r, n, 0, 10), fig={"kind": "numline", "min": 0, "max": 10, "mark": n}, reason=f"The arrow points to {n}: {n} {unit}.", hint="Read the number under the arrow.")


def s2_temp(o, r):
    v = 5 * r.randint(1, 7)
    return N(o, "What temperature does the thermometer show, in degrees Celsius?", v, [v + 5, v - 5, v + 10], fig={"kind": "thermometer", "min": 0, "max": 40, "value": v, "minor": 5, "major": 10}, reason=f"The red line stops at {v}: {v} °C.", hint="Each small mark is 5 degrees.")


def s2_light(o, r):
    ns = r.sample(range(15, 99), 3); light = r.random() < 0.5; a = min(ns) if light else max(ns); u = pick(r, ["g", "kg"])
    return P(o, f"Which is the {'lightest' if light else 'heaviest'}?", f"{a} {u}", [f"{x} {u}" for x in ns if x != a], reason=f"{a} is the {'smallest' if light else 'largest'} number of {'grams' if u == 'g' else 'kilograms'}.")


def s2_recipe(o, r):
    n = 10 * r.randint(2, 9); x = pick(r, ["flour", "sugar", "butter", "rice"])
    if r.random() < 0.5: return N(o, f"A recipe for 4 people uses {2 * n} grams of {x}. How many grams are needed for 2 people?", n, [2 * n, n + 10, n - 10, 4 * n], d="H", reason=f"2 people is half of 4 people. Half of {2 * n} is {n} grams.")
    return N(o, f"A recipe for 2 people uses {n} grams of {x}. How many grams are needed for 4 people?", 2 * n, [n, 2 * n + 10, 2 * n - 10], d="H", reason=f"4 people is double 2 people, so double the amount: {2 * n} grams.")


def s2_weights(o, r):
    a, b_ = r.sample([1, 2, 5, 10], 2); k = r.randint(0, 1)
    if k == 0: return N(o, f"A box balances a {a} kg weight and a {b_} kg weight together. What is the mass of the box, in kg?", a + b_, [abs(a - b_), a + b_ + 1, a + b_ - 1, max(a, b_)], d="H", reason=f"{a} + {b_} = {a + b_} kg.")
    x, kg, ws = pick(r, [("a bag of sugar", "1 kilogram", ["1 gram", "100 kilograms"]), ("an egg", "60 grams", ["60 kilograms", "6 kilograms"]), ("a child", "25 kilograms", ["25 grams", "250 kilograms"]), ("a pencil", "10 grams", ["10 kilograms", "1 kilogram"])])
    return P(o, f"Which is the best estimate for the mass of {x}?", kg, ws, d="H", reason=f"{x.capitalize()} has a mass of about {kg}.")


CAPU = [("cup", "ml"), ("spoon", "ml"), ("egg cup", "ml"), ("small glass", "ml"), ("bucket", "l"), ("bath", "l"), ("fish tank", "l"), ("paddling pool", "l")]
def s2_ml_l(o, r):
    x, u = pick(r, CAPU); full = {"ml": "millilitres", "l": "litres"}
    return P(o, f"Would you measure how much a {x} holds in millilitres or litres?", full[u], [full["l" if u == "ml" else "ml"]], reason=f"A {x} holds {'a small amount, so we use millilitres' if u == 'ml' else 'a large amount, so we use litres'}.")


def s2_fill(o, r):
    n = r.randint(2, 9); k = r.randint(0, 1)
    if k == 0: return N(o, f"A bottle holds 1 litre. How many bottles of water fill a {n}-litre bucket?", n, near(r, n, 1, 12), reason=f"{n} lots of 1 litre make {n} litres.")
    c = r.choice([2, 5]); return N(o, f"A jug holds {c} litres. How many jugs of water fill a {n * c}-litre tank?", n, near(r, n, 1, 12) + [c], d="H", reason=f"{n * c} ÷ {c} = {n}.")


def s2_capest(o, r):
    x, a, ws = pick(r, [("a cup", "200 millilitres", ["200 litres", "2 millilitres"]), ("a teaspoon", "5 millilitres", ["5 litres", "500 millilitres"]), ("a bath", "100 litres", ["100 millilitres", "1 litre"]), ("a large bottle of water", "1 litre", ["1 millilitre", "100 litres"]),
                        ("a bucket", "10 litres", ["10 millilitres", "1000 litres"])])
    return P(o, f"Which is the best estimate for how much {x} holds?", a, ws, reason=f"{x.capitalize()} holds about {a}.")


def s2_pour(o, r):
    n = r.randint(2, 9); nm = pick(r, NAMES); k = r.randint(0, 1)
    if k == 0: return N(o, f"{nm} pours {n} litres of water from a wide jar into a tall, thin jar. None is spilt. How many litres are in the tall jar?", n, [n + 1, n - 1, 2 * n], d="H", reason="The amount of water does not change when it is poured. Only the shape changes.")
    a = r.randint(1, n - 1); return N(o, f"A bucket holds {n} litres when it is full. It has {a} litre{'s' if a > 1 else ''} of rain water in it. How many more litres will fill it?", n - a, near(r, n - a, 0, 10) + [n + a], d="H", reason=f"{n} − {a} = {n - a} litres.")


# ---- 14 Pattern and probability
COL = ["red", "blue", "green", "yellow"]
def s2_spinner(o, r):
    a, b_ = r.sample(COL, 2); na = r.choice([3, 4, 5]); nb = 6 - na if na != 3 else r.choice([1, 2]); labs = [a] * na + [b_] * nb; k = r.randint(0, 1)
    if na == nb: return None
    fig = {"kind": "spinner", "labels": labs, "colours": [{"red": "#F6C9CC", "blue": "#CFE0FB", "green": "#CFEBD8", "yellow": "#FFF1B8"}[x] for x in labs]}
    if k == 0: return P(o, "Which colour is the spinner more likely to land on?", a if na > nb else b_, [b_ if na > nb else a], fig=fig, reason=f"There are more {a if na > nb else b_} parts, so that colour is more likely.")
    c = [x for x in COL if x not in (a, b_)][0]
    return P(o, f"This spinner landing on {c} is…", "impossible", ["certain", "likely"], d="H", fig=fig, reason=f"There is no {c} part on the spinner, so it cannot happen.")


def s2_jar(o, r):
    a, b_ = r.sample(COL, 2); na, nb = r.sample(range(1, 9), 2); nm = pick(r, NAMES); k = r.randint(0, 2)
    fig = {"kind": "emojis", "groups": [["@dot" + a, na], ["@dot" + b_, nb]], "per": 8, "size": 30}
    if k == 0: return P(o, f"A jar has {na} {a} beads and {nb} {b_} beads. {nm} picks one bead without looking. Which colour is {nm} more likely to pick?", a if na > nb else b_, [b_ if na > nb else a], fig=fig, reason=f"There are more {a if na > nb else b_} beads, so that colour is more likely.")
    if k == 1: return P(o, f"A jar has only {a} beads. {nm} picks one bead without looking. Picking a {a} bead is…", "certain", ["impossible", "unlikely"], fig={"kind": "emojis", "groups": [["@dot" + a, na + 2]], "per": 8, "size": 30}, reason=f"Every bead is {a}, so the bead must be {a}.")
    return P(o, f"A jar has {na} {a} beads and {nb} {b_} beads. Can {nm} be sure which colour will come out?", "No", ["Yes"], pics=YN, d="H", fig=fig, reason="Both colours are in the jar, so either could come out. We cannot be sure.")


def s2_regular(o, r):
    a, b_, c = r.sample(COL, 3); reg = r.random() < 0.5; seq = [a, b_] * 4 if reg else r.sample([a, a, b_, c, a, c, b_, b_], 8)
    if not reg and all(seq[i] == seq[i % 2] for i in range(8)): return None
    return P(o, "Is this pattern regular or random?   " + " ".join("@dot" + x for x in seq), "regular" if reg else "random", ["random" if reg else "regular"], reason="A regular pattern repeats in the same way each time, so we can say what comes next. A random pattern has no rule." )


def s2_seqrule(o, r):
    st = r.choice([2, 3, 5, 10]); a = r.randint(1, 20); up = r.random() < 0.6; s = [a + st * i for i in range(5)]
    if not up: s = s[::-1]
    return P(o, f"Describe the sequence: {', '.join(map(str, s))}.", f"It goes {'up' if up else 'down'} in steps of {st}", [f"It goes {'down' if up else 'up'} in steps of {st}", f"It goes {'up' if up else 'down'} in steps of {st + 1}"], d="H", reason=f"Each number is {st} {'more' if up else 'less'} than the one before.")


def s2_fair(r):
    n = r.choice([2, 4]); ok = r.random() < 0.5
    return (f"A spinner has {n} equal parts, each a different colour. " + ("Each colour has the same chance." if ok else "The first colour will always win."), ok, "The parts are equal, so each colour has the same chance. We cannot know which will come up.", None)


# ---- 15 Symmetry, position and movement
def s2_mirror(o, r):
    n = r.randint(1, 6); k = r.randint(0, 2)
    if k == 0: return N(o, f"A shape is {n} square{'s' if n > 1 else ''} away from the mirror line. How many squares away from the mirror line is its reflection?", n, [n + 1, 2 * n, 0] if n > 1 else [2, 0], reason="A reflection is the same distance from the mirror line, on the other side.")
    if k == 1: return P(o, "You look in a mirror and lift your right hand. Which hand does your reflection seem to lift?", "its left hand", ["its right hand"], reason="A reflection is flipped: left and right swap over.")
    return P(o, "A shape is reflected in a mirror line. What stays the same?", "its size and shape", ["the way it faces", "nothing"], d="H", reason="A reflection has the same size and shape, but it is flipped over.")


def s2_mirrorline(o, r):
    s, v = pick(r, [("butterfly", "vertical"), ("letter A", "vertical"), ("letter T", "vertical"), ("letter M", "vertical"), ("letter B", "horizontal"), ("letter E", "horizontal"), ("letter D", "horizontal"), ("letter C", "horizontal")])
    return P(o, f"The mirror line of the {s} is…", v, ["horizontal" if v == "vertical" else "vertical"], reason=f"Fold the {s} along a {v} line and the two halves match.", hint="Vertical goes up and down. Horizontal goes from side to side.")


def s2_shapeturn(o, r):
    q, a, ws, why = pick(r, [("An arrow points up. It makes a quarter turn clockwise. Where does it point now?", "to the right", ["to the left", "down"], "A quarter turn clockwise takes ‘up’ to ‘right’."),
                             ("An arrow points up. It makes a half turn. Where does it point now?", "down", ["to the right", "up"], "A half turn makes it point the opposite way."),
                             ("An arrow points up. It makes a quarter turn anticlockwise. Where does it point now?", "to the left", ["to the right", "down"], "A quarter turn anticlockwise takes ‘up’ to ‘left’."),
                             ("An arrow points to the right. It makes a quarter turn clockwise. Where does it point now?", "down", ["up", "to the left"], "A quarter turn clockwise takes ‘right’ to ‘down’."),
                             ("An arrow points to the right. It makes a half turn. Where does it point now?", "to the left", ["up", "to the right"], "A half turn makes it point the opposite way."),
                             ("An arrow points down. It makes a whole turn. Where does it point now?", "down", ["up", "to the left"], "A whole turn brings it back to where it started.")])
    return P(o, q, a, ws, d="H", reason=why)


def stage2():
    U = []
    # ------------------------------------------------------------------ 1 Numbers to 100
    b = BUnit(1, "Numbers to 100", "Number", "Saying, reading and writing numbers to 100, tens and ones, counting up to 100 objects, and comparing and ordering numbers.", 2)
    b.lesson("1.1", "Numbers to 100", "Say, read and write numbers to 100 and know what each digit is worth.", [
        ("idea", "Tens and ones", ["A 2-digit number has **tens** and **ones**. In **34** the 3 means **3 tens** (30) and the 4 means **4 ones**. 34 = 30 + 4."], TO(34, 30)),
        CK(n_("Each @tenrod is ten and each @dotyellow is one. What number is shown?", 34, [43, 35], fig=TO(34, 30))),
        ("mistake", "Which digit is first?", ["4 tens and 3 ones is 43, not 34. The **tens digit** is written first."]),
        ("idea", "The 100 square", ["On a **100 square** each **row** has ten numbers. Go **along** a row and the numbers go up in **ones**. Go **down** a column and they go up in **tens**: 46, 56, 66."], NL(46, 50, 40)),
        CK(n_("What is 10 more than 52?", 62, [53, 42]))],
        [("digit", "one of the signs 0 to 9", "@one"), ("tens", "groups of ten", "@tenrod"), ("ones", "single things", "@dotyellow"), ("row", "a line that goes across", "@right")],
        [W(t_tens_ones), W(t_pv), W(t_add10), Q(s2_square), q_next(10, 99)],
        [Q(s2_make), Q(s2_tens_count), claim(lambda r: (lambda n: pick(r, [(f"{n} has {n % 10} tens.", n % 10 == n // 10, f"{n} has {n // 10} tens and {n % 10} ones.", TO(n)), (f"{n} is the same as {10 * (n // 10)} + {n % 10}.", True, f"{n} is {n // 10} tens and {n % 10} ones.", TO(n))]))(r.randint(21, 98)))])
    b.lesson("1.2", "Counting up to 100 objects", "Show 2-digit numbers as tens and ones, estimate how many, and count in ones, twos and tens.", [
        ("idea", "Make tens to count", ["To count a lot of things, put them into **groups of ten**. Count the tens first: 10, 20, 30. Then count on the ones that are left."], TO(32, 30)),
        CK(n_("There are 4 bags with 10 apples in each bag, and 3 more apples. How many apples are there?", 43, [34, 7], fig=TO(43, 30))),
        ("idea", "Estimate, then count", ["An **estimate** is a sensible guess. Look at how many full rows of ten there are. Then **count** to check your estimate."], {"kind": "emojis", "groups": [["@dotblue", 28]], "per": 10, "size": 20}),
        ("tip", "Count in twos", ["Counting in **twos** is quick: 2, 4, 6, 8, 10… Touch two things each time."]),
        CK(n_("What comes next? 20, 30, 40, 50, ?", 60, [51, 70]))],
        [("estimate", "a sensible guess of how many", "@glasses"), ("collection", "a group of things", "@blocks"), ("count on", "carry on counting forwards", "@symarrow"), ("accurate", "exactly right", "@symtick")],
        [Q(s2_bags), W(t_tens_ones), Q(s2_estimate), W(t_missing, 0, 40, step=2), W(t_missing, 0, 100, step=10)],
        [Q(s2_tens_count), Q(s2_tens_more), claim(lambda r: (lambda t, u: (f"{t} tens and {u} ones make {10 * u + t}.", False, f"{t} tens and {u} ones make {10 * t + u}. The tens come first.", TO(10 * t + u)) if r.random() < 0.5 else (f"{t} tens and {u} ones make {10 * t + u}.", True, f"{t} tens is {10 * t}, and {u} more is {10 * t + u}.", TO(10 * t + u)))(*r.sample(range(1, 10), 2)))])
    b.lesson("1.3", "Comparing and ordering numbers", "Compare and order numbers to 100, make number sequences and use ordinal numbers.", [
        ("idea", "Tens first", ["To **compare** two numbers, look at the **tens** first. 52 is greater than 48, because 5 tens is more than 4 tens. If the tens are the same, look at the ones."], NL(52, 60, 40)),
        CK(p_("Which number is greater: 48 or 52?", "52", [("48", "4 tens is fewer than 5 tens.")])),
        ("idea", "Sequences", ["A **sequence** is a list of numbers that follows a rule. 5, 10, 15, 20 goes up in **steps of 5**."], None),
        ("idea", "Ordinal numbers", ["**Ordinal numbers** tell us the place in a line: 1st, 2nd, 3rd, 4th… The 21st comes after the 20th."], None),
        CK(n_("What comes next? 5, 10, 15, 20, ?", 25, [21, 30]))],
        [("greater", "more than", "@big"), ("order", "put from smallest to largest", "@symarrow"), ("sequence", "numbers that follow a rule", "@pattern"), ("ordinal", "a number that tells the place: 1st, 2nd", "@first")],
        [W(t_bigger, 10, 99), Q(s2_order), Q(s2_seq), q_ordinal(), W(t_missing, 0, 100, step=5)],
        [Q(s2_queue), claim(lambda r: (lambda a, c: (f"{a} is greater than {c}.", a > c, f"Compare the tens first: {max(a, c)} is greater.", None))(*r.sample(range(10, 100), 2))), Q(s2_order)])
    U.append(b.u)
    # ------------------------------------------------------------------ 2 Geometry
    b = BUnit(2, "Geometry", "Geometry and measure", "Naming and sorting 3D shapes, 2D shapes and lines of symmetry, and halves and quarters of shapes.", 2)
    b.lesson("2.1", "3D shapes", "Name, describe and sort 3D shapes by their faces, edges and vertices.", [
        ("idea", "Faces, edges, vertices", ["A **face** is a flat side. An **edge** is where two faces meet. A **vertex** is a corner. A **cube** has 6 faces, 12 edges and 8 vertices."], None),
        CK(n_("How many faces does a cube have?", 6, [4, 8], pic="@box")),
        ("idea", "Curved surfaces", ["A **sphere**, a **cylinder** and a **cone** have a **curved surface**, so they can roll. A cube, a cuboid and a pyramid have only flat faces."], E("@ball", 1)),
        ("tip", "One vertex, many vertices", ["We say one **vertex** and two **vertices**."]),
        CK(p_("Which shape has a curved surface?", "cylinder", ["cube", "cuboid"]))],
        [("face", "a flat side of a 3D shape", "@box"), ("edge", "where two faces meet", "@line"), ("vertex", "a corner of a shape", "@corner"), ("curved surface", "a side that is not flat", "@ball")],
        [q_3d(), q_3d(("sphere", "cube", "cuboid", "cylinder", "cone"), True), Q(s2_fev), Q(s2_curved), q_property()],
        [Q(s2_fev), Q(s2_curved), claim(lambda r: (lambda s, ok: (f"A {s} has {FEV[s][1] if ok else FEV[s][0]} edges.", ok, f"A {s} has {FEV[s][1]} edges and {FEV[s][0]} faces.", None))(pick(r, list(FEV)), r.random() < 0.5))])
    b.lesson("2.2", "2D shape and symmetry", "Name and describe 2D shapes and find lines of symmetry.", [
        ("idea", "Sides and vertices", ["A **pentagon** has 5 sides and 5 vertices. A **hexagon** has 6. An **octagon** has 8. Count round the shape until you are back at the start."], shp("hexagon")),
        CK(n_("How many sides does this shape have?", 6, [5, 8], fig=shp("hexagon"))),
        ("idea", "Line of symmetry", ["A shape is **symmetrical** if you can fold it so the two halves match exactly. The fold is the **line of symmetry**. It can be **vertical** (up and down) or **horizontal** (side to side)."], shp("square")),
        ("mistake", "Not every fold works", ["Fold the letter F any way you like: the halves never match. F has no line of symmetry."]),
        CK(p_("Which letter has a line of symmetry?", "A", ["F", "G"]))],
        [("pentagon", "a shape with 5 sides", "@star"), ("hexagon", "a shape with 6 sides", "@pattern"), ("symmetry", "two halves that match", "@balance"), ("vertical", "going up and down", "@tall")],
        [W(t_shape_name, N2), W(t_sides, N2), Q(s2_letters), Q(s2_seen), W(t_sides, N2, "vertices"), Q(s2_symline)],
        [Q(s2_letters), Q(s2_symline), claim(lambda r: (lambda n, ok: (f"A {n} has {SIDES[n] if ok else SIDES[n] + 1} vertices.", ok, f"A {n} has {SIDES[n]} sides and {SIDES[n]} vertices.", shp(n)))(pick(r, N2), r.random() < 0.5))])
    b.lesson("2.3", "Fractions of shapes", "Divide a shape into equal parts and find halves, quarters and three quarters.", [
        ("idea", "Equal parts", ["A **half** is 1 of 2 equal parts. A **quarter** is 1 of 4 equal parts. **Three quarters** is 3 of 4 equal parts."], PIE(3)),
        CK(p_("What fraction of the circle is shaded?", "three quarters", [("a quarter", "Three parts are shaded, not one."), ("a half", "Count the shaded parts: 3 of 4.")], fig=PIE(3))),
        ("mistake", "The parts must be equal", ["A shape cut into 4 parts of different sizes is **not** cut into quarters."]),
        ("idea", "Fractions and dividing", ["Cutting a whole into 2 equal parts is **dividing by 2**. Cutting it into 4 equal parts is **dividing by 4**. Two quarters are the same as one half."], PIE(2)),
        CK(n_("How many quarters make one whole?", 4, [2, 3], fig=PIE(4)))],
        [("fraction", "an equal part of a whole", "@slice"), ("half", "1 of 2 equal parts", "@two"), ("quarter", "1 of 4 equal parts", "@slice"), ("whole", "all of it", "@circle")],
        [W(t_half_shape, FR), Q(s2_pie), Q(s2_fracname), Q(s2_parts), W(t_half_shape, FR[1:]), Q(s2_fracsum)],
        [Q(s2_fracname), Q(s2_fracsum), claim(lambda r: pick(r, [("Two quarters are the same as one half.", True, "2 of 4 equal parts is the same as 1 of 2.", PIE(2)), ("A quarter is bigger than a half.", False, "Cutting into 4 makes smaller parts than cutting into 2.", PIE(1)),
                                                               ("Four quarters make one whole.", True, "4 of 4 equal parts is all of it.", PIE(4)), ("Three quarters is less than a half.", False, "Three quarters is more than a half: a half is only two quarters.", PIE(3))]))])
    U.append(b.u)
    # ------------------------------------------------------------------ 3 Measures
    b = BUnit(3, "Measures", "Geometry and measure", "Estimating and measuring length in centimetres and metres, and drawing and measuring lines with a ruler.", 2)
    b.lesson("3.1", "Length", "Estimate and measure lengths in centimetres and metres and find the difference between two lengths.", [
        ("idea", "Centimetres and metres", ["We measure short things in **centimetres** (cm). A pencil is about 15 cm long. We measure long things in **metres** (m). A bus is about 12 m long. **1 metre = 100 centimetres**."], E("@pencil", 1)),
        CK(p_("Would you measure a bus in centimetres or metres?", "metres", [("centimetres", "A bus is long, so we use metres.")])),
        ("idea", "Use a ruler", ["Put one end of the thing at **0**. Read the number at the other end."], RUL(9)),
        ("idea", "The difference", ["To find the **difference** between two lengths, take the shorter one away from the longer one."], None),
        CK(n_("The crayon starts at 0 and ends at the arrow. How long is it, in centimetres?", 9, [8, 10], fig=RUL(9)))],
        [("centimetre", "a small unit of length (cm)", "@ruler"), ("metre", "100 centimetres (m)", "@tall"), ("length", "how long something is", "@line"), ("difference", "how much longer one is than the other", "@compare")],
        [Q(s2_cm_m), Q(s2_ruler), Q(s2_shortest), Q(s2_lendiff), q_length()],
        [Q(s2_about), Q(s2_lendiff), claim(lambda r: pick(r, [("1 metre is the same as 100 centimetres.", True, "1 m = 100 cm.", None), ("A pencil is about 15 metres long.", False, "A pencil is about 15 centimetres long.", None), ("We start measuring from 0 on the ruler.", True, "Line the end up with 0.", RUL(0)),
                                                              ("A metre is shorter than a centimetre.", False, "A metre is much longer: it is 100 centimetres.", None)]))])
    b.lesson("3.2", "Drawing and measuring lines", "Draw and measure lines in centimetres and use a ruler as a number line.", [
        ("idea", "A ruler is a number line", ["The marks on a ruler are like a **number line**. Each space is **1 centimetre**. To measure a line, count the **spaces** from one end to the other."], RUL(6)),
        CK(n_("A line starts at 0 and ends at 6. How long is it, in centimetres?", 6, [5, 7], fig=RUL(6))),
        ("mistake", "Not starting at 0", ["A line from 3 to 9 is **not** 9 cm long. Count the spaces from 3 to 9: it is **6 cm**."]),
        ("tip", "Drawing a line", ["Hold the ruler still. Start your pencil at 0. Stop at the number you need."]),
        CK(n_("A line starts at 2 cm on the ruler and ends at 7 cm. How long is the line, in cm?", 5, [7, 9], fig=RUL(7)))],
        [("ruler", "it measures length", "@ruler"), ("line", "a long thin mark", "@line"), ("measure", "find how long something is", "@ruler"), ("longer", "more length", "@big")],
        [Q(s2_ruler), Q(s2_line), Q(s2_longer), Q(s2_draw), Q(s2_metre)],
        [Q(s2_line), Q(s2_metre), claim(lambda r: (lambda a, n, ok: (f"A line from {a} cm to {a + n} cm on the ruler is {n if ok else a + n} cm long.", ok, f"Count the spaces from {a} to {a + n}: {n} cm.", RUL(a + n)))(r.randint(1, 6), r.randint(3, 9), r.random() < 0.5))])
    U.append(b.u)
    # ------------------------------------------------------------------ 4 Statistics
    b = BUnit(4, "Statistics", "Statistics and probability", "Asking a question, collecting data, and recording it in Carroll diagrams and tally charts.", 2)
    b.lesson("4.1", "Carroll diagrams and tally charts", "Sort with a Carroll diagram and record and read data in a tally chart.", [
        ("idea", "Tally marks", ["A **tally** is a quick way to count. Draw one mark for each thing: | || ||| ||||. The **fifth** mark goes across the other four: 卌. Then count in **fives**."], None),
        CK(n_("How many does this tally show?   卌 |||", 8, [4, 13])),
        ("idea", "A tally chart", ["A **tally chart** has a row for each group. Read along the row and count the marks."], {"kind": "ctable", "cols": ["", "Tally"], "rows": [["Dogs", tally(7)], ["Cats", tally(4)]], "rh": 46}),
        ("idea", "Carroll diagram", ["A **Carroll diagram** sorts things into boxes: things that **are** something, and things that are **not**."], {"kind": "ctable", "cols": ["An animal", "Not an animal"], "rows": [[["@dog", "@cat"], ["@car"]]], "rh": 84}),
        CK(n_("Look at the tally chart. How many dogs?", 7, [5, 6], fig={"kind": "ctable", "cols": ["", "Tally"], "rows": [["Dogs", tally(7)], ["Cats", tally(4)]], "rh": 46}))],
        [("tally", "marks that count in fives", "@record"), ("data", "facts we collect", "@data"), ("Carroll diagram", "boxes for 'is' and 'is not'", "@table"), ("sort", "put into groups", "@blocks")],
        [Q(s2_tally), Q(s2_tallymark), q_carroll(), Q(s2_tally), q_carroll()],
        [Q(s2_tally), Q(s2_tallymark), q_carroll()])
    U.append(b.u)
    # ------------------------------------------------------------------ 5 Working with numbers to 100
    b = BUnit(5, "Working with numbers to 100", "Number", "Adding and subtracting ones and tens, adding three small numbers, and starting to multiply and divide.", 2)
    b.lesson("5.1", "Addition", "Add ones or tens to a 2-digit number, add three small numbers and use number bonds.", [
        ("idea", "Add ones, add tens", ["To add **ones**, count on in ones: 34 + 5 = 39. To add **tens**, only the tens digit changes: 34 + 20 = 54."], TO(34, 28)),
        CK(n_("34 + 20 = ?", 54, [36, 56], fig=TO(34, 28))),
        ("idea", "Three numbers", ["To add three small numbers, look for a pair that makes **10**. For 7 + 5 + 3: 7 + 3 = 10, then 10 + 5 = **15**."], TF(10)),
        ("tip", "Bonds to 10 help with 100", ["4 + 6 = 10, so 14 + 6 = 20 and **40 + 60 = 100**."]),
        CK(n_("60 + ? = 100", 40, [30, 50]))],
        [("add", "put together", "@total"), ("total", "the answer when we add", "@total"), ("tens number", "10, 20, 30…", "@tenrod"), ("number bond", "two numbers that make a total", "@balance")],
        [Q(s2_add_ones), Q(s2_add_tens), Q(s2_three), W(t_bond, 20), Q(s2_tens100)],
        [Q(s2_addstory), Q(s2_three), claim(lambda r: (lambda a: (f"{a} + {10 - a} = 10, so {10 * a} + {10 * (10 - a)} = 100.", True, f"{a} tens and {10 - a} tens make 10 tens: 100.", None) if r.random() < 0.5 else (f"{a} + {10 - a} = 10, so {10 * a} + {10 * (10 - a)} = 110.", False, f"{a} tens and {10 - a} tens make 10 tens: 100.", None))(r.randint(1, 9)))])
    b.lesson("5.2", "Subtraction", "Subtract ones or tens from a 2-digit number and choose whether to add or subtract.", [
        ("idea", "Take away ones, take away tens", ["To subtract **ones**, count back in ones: 48 − 5 = 43. To subtract **tens**, only the tens digit changes: 48 − 20 = 28."], TO(48, 28)),
        CK(n_("48 − 20 = ?", 28, [46, 38], fig=TO(48, 28))),
        ("idea", "Add or subtract?", ["Read the story. If the number gets **bigger** (more, altogether), **add**. If it gets **smaller** (left, fewer, fly away), **subtract**."], None),
        ("tip", "Use the number line", ["Jump back along the number line to subtract. Jump forwards to add."]),
        CK(p_("There are 35 birds on a wall. 10 fly away. Which calculation tells us how many are left?", "35 − 10", [("35 + 10", "The number of birds gets smaller, so we subtract.")]))],
        [("subtract", "take away", "@small"), ("operation", "adding or subtracting", "@symask"), ("left", "what stays after some go", "@left"), ("count back", "count to smaller numbers", "@symarrow")],
        [Q(s2_sub_ones), Q(s2_sub_tens), Q(s2_operation), W(t_sub2), Q(s2_substory)],
        [Q(s2_substory), Q(s2_oddcalc), claim(lambda r: (lambda a, t, ok: (f"{a} − {10 * t} = {a - 10 * t if ok else a - t}.", ok, f"Taking away {t} tens changes the tens digit: {a} − {10 * t} = {a - 10 * t}.", None))(r.randint(41, 99), r.randint(1, 3), r.random() < 0.5))])
    b.lesson("5.3", "Multiplication", "Add equal groups, see multiplication as an array and build the tables for 1, 2, 5 and 10.", [
        ("idea", "Equal groups", ["**3 groups of 5** is 5 + 5 + 5 = 15. We write **3 × 5 = 15**. The groups must be **equal**."], ARR(3, 5, "@apple")),
        CK(n_("4 groups of 2 is…", 8, [6, 10], fig=ARR(4, 2, "@socks"))),
        ("idea", "Arrays", ["An **array** has equal rows. 2 rows of 5 is **2 × 5 = 10**. Turn it round and it is 5 rows of 2: **5 × 2 = 10**."], ARR(2, 5)),
        ("tip", "Count in steps", ["To find 6 × 5, count in fives six times: 5, 10, 15, 20, 25, **30**."]),
        CK(n_("7 × 10 = ?", 70, [17, 60]))],
        [("multiply", "add equal groups", "@blocks"), ("array", "equal rows of things", "@pattern"), ("equal groups", "groups of the same size", "@balance"), ("times", "lots of", "@total")],
        [W(t_groups), W(t_times), Q(s2_repeat), Q(s2_array), W(t_times, (1, 2))],
        [Q(s2_legs), Q(s2_table), claim(lambda r: (lambda a, k: (f"{a} × {k} is the same as {k} × {a}.", True, "We can multiply in any order.", None) if r.random() < 0.5 else (f"{a} × {k} = {a + k}.", a * k == a + k, f"{a} × {k} = {a * k}: {a} lots of {k}.", None))(r.randint(3, 9), r.choice([2, 5, 10])))])
    b.lesson("5.4", "Division", "Divide by sharing, by grouping and by repeated subtraction.", [
        ("idea", "Sharing", ["**Division** can mean **sharing equally**. 12 apples shared between 2 children: each child gets 6. We write **12 ÷ 2 = 6**."], ARR(2, 6, "@apple")),
        CK(n_("Share 10 cakes equally between 2 plates. How many cakes on each plate?", 5, [4, 8], fig=ARR(2, 5, "@cake"))),
        ("idea", "Grouping", ["Division can also mean making **equal groups**. 15 apples put into bags of 5 fill **3 bags**: 15 ÷ 5 = 3."], ARR(3, 5, "@apple")),
        ("idea", "Taking away again and again", ["On a number line, start at 20 and jump back in fives: 15, 10, 5, 0. That is **4 jumps**, so 20 ÷ 5 = 4."], NL(20, 20)),
        CK(n_("20 ÷ 5 = ?", 4, [5, 15]))],
        [("divide", "share or group equally", "@slice"), ("share", "give the same to each", "@friend"), ("group", "put into equal sets", "@blocks"), ("equal", "the same amount", "@balance")],
        [W(t_share), Q(s2_grouping), Q(s2_jumps), Q(s2_div), Q(s2_arraydiv)],
        [Q(s2_teams), Q(s2_muldiv), claim(lambda r: (lambda k, n, ok: (f"{n * k} ÷ {k} = {n if ok else n + 1}.", ok, f"{n} × {k} = {n * k}, so {n * k} ÷ {k} = {n}.", None))(r.choice([2, 5, 10]), r.randint(2, 9), r.random() < 0.5))])
    U.append(b.u)
    # ------------------------------------------------------------------ 6 Money
    b = BUnit(6, "Money", "Number", "Coins and banknotes, dollars and cents, and making an amount in different ways.", 2)
    b.lesson("6.1", "Money", "Know that money has a value, use dollars and cents, and make an amount with coins and banknotes.", [
        ("idea", "Every country has money", ["Coins and banknotes have their **value** written on them. Countries use different money: **dollars**, **euros**, **pounds**, **yen**, **dong**. We call a country's money its **currency**."], COINFIG([1, 5, 10, 25])),
        ("idea", "Dollars and cents", ["In US money, **100 cents = 1 dollar**. A **penny** is 1 cent, a **nickel** is 5 cents, a **dime** is 10 cents and a **quarter** is 25 cents."], COINFIG([1, 5, 10, 25])),
        CK(n_("In US money, how many cents is a dime worth?", 10, [5, 25])),
        ("tip", "Count the big coins first", ["Start with the coin that is worth the most. Then count on the smaller coins."]),
        CK(n_("Count in tens. What is the total value of 4 coins of 10c each?", 40, [14, 30], fig=E("@coin10", 4, size=40)))],
        [("currency", "the money a country uses", "@currency"), ("value", "how much something is worth", "@value"), ("cent", "a small unit of money", "@coin"), ("price", "how much you pay", "@price")],
        [Q(s2_coins), Q(s2_coinname), Q(s2_mix), Q(s2_dollar), q_money(40)],
        [Q(s2_makeamount), Q(s2_spend), claim(lambda r: pick(r, [("A 1-dollar banknote is worth the same as 100 one-cent coins.", True, "100 cents = 1 dollar.", None), ("A big coin is always worth more than a small coin.", False, "Look at the number on the coin, not its size.", None),
                                                                 ("Two quarters are worth 50 cents.", True, "25 + 25 = 50.", None), ("Three dimes are worth 15 cents.", False, "A dime is 10 cents: 10 + 10 + 10 = 30 cents.", None)]))])
    U.append(b.u)
    # ------------------------------------------------------------------ 7 Time
    b = BUnit(7, "Time", "Geometry and measure", "Seconds, minutes, hours, days, weeks, months and years, and reading and writing dates from a calendar.", 2)
    b.lesson("7.1", "Units of time and the calendar", "Order and compare units of time and read and write dates.", [
        ("idea", "Units of time", ["From shortest to longest: **second**, **minute**, **hour**, **day**, **week**, **month**, **year**. 60 seconds = 1 minute. 60 minutes = 1 hour. 24 hours = 1 day. 7 days = 1 week. 12 months = 1 year."], E("@clock", 1)),
        CK(n_("How many days are in a week?", 7, [5, 10])),
        ("idea", "The calendar", ["A **calendar** shows the days of each month. The **date** tells us the day, the month and the year: **Friday 15th May**."], E("@calendar", 1)),
        ("idea", "Dates in numbers", ["We can write the month as a number. May is the **5th** month, so 15th May is **15/5**."], None),
        CK(p_("Which month comes just after March?", "April", [("February", "February comes before March."), ("May", "May comes after April.")]))],
        [("calendar", "it shows the days and months", "@calendar"), ("date", "the day, month and year", "@calendar"), ("month", "one of the 12 parts of a year", "@moon"), ("second", "a very short time", "@clock")],
        [Q(s2_units), Q(s2_timefact), q_months(), Q(s2_monthnum), q_days2()],
        [Q(s2_date), Q(s2_week), claim(lambda r: pick(r, [("A week is longer than a month.", False, "A month is about 4 weeks.", None), ("A minute is longer than a second.", True, "A minute is 60 seconds.", None), ("There are 12 months in a year.", True, "January to December: 12 months.", None),
                                                          ("An hour is shorter than a minute.", False, "An hour is 60 minutes.", None)]))])
    U.append(b.u)
    # ------------------------------------------------------------------ 8 Numbers to 100 (2)
    b = BUnit(8, "Numbers to 100 (2)", "Number", "Writing numbers in words, rounding to the nearest 10, regrouping, and finding halves and quarters of numbers.", 2)
    b.lesson("8.1", "Numbers in words, rounding and regrouping", "Read and write 2-digit numbers in words, round to the nearest 10 and regroup tens and ones.", [
        ("idea", "Numbers in words", ["Say the **tens** word, then the **ones** word: 47 is **forty-seven**. 60 is **sixty**. We join the two words with a small line."], TO(47, 28)),
        CK(n_("Which number is sixty-three?", 63, [36, 73])),
        ("idea", "Rounding", ["To **round** to the nearest 10, find the tens number that is closest. 43 is nearer to **40**. 47 is nearer to **50**. If the ones digit is **5 or more**, round **up**."], NL(47, 50, 40)),
        ("idea", "Regrouping", ["We can swap **one ten** for **ten ones**. 34 is 3 tens and 4 ones. It is also **2 tens and 14 ones**."], TO(34, 28)),
        CK(n_("Round 47 to the nearest 10.", 50, [40, 60], fig=NL(47, 50, 40)))],
        [("round", "change to the nearest tens number", "@circle"), ("nearest", "the closest one", "@sympoint"), ("regroup", "swap a ten for ten ones", "@tenrod"), ("word", "letters that say a number", "@write")],
        [Q(s2_words), Q(s2_round), Q(s2_words), Q(s2_regroup), Q(s2_roundlen)],
        [Q(s2_wordcalc), Q(s2_roundlen), claim(lambda r: (lambda n: (f"{n} rounds to {n + 10} when we round to the nearest 10.", False, f"{n} is already a tens number, so it stays {n}.", None) if r.random() < 0.4 else (lambda m: (f"{m} rounds to {(m + 5) // 10 * 10} when we round to the nearest 10.", True, f"{m} is nearest to {(m + 5) // 10 * 10}.", None))(n + r.choice([1, 2, 3, 6, 7, 8])))(10 * r.randint(2, 8)))])
    b.lesson("8.2", "Fractions of numbers", "Find half of an even number to 20, a quarter of 4, 8, 12, 16 and 20, and add simple fractions.", [
        ("idea", "Half of a number", ["To find **half**, share into **2 equal groups**. Half of 14 is 7, because 7 + 7 = 14."], ARR(2, 7, "@apple")),
        CK(n_("What is half of 14?", 7, [6, 12], fig=ARR(2, 7, "@apple"))),
        ("idea", "A quarter of a number", ["To find a **quarter**, share into **4 equal groups**. A quarter of 12 is 3. You can also **halve and halve again**: half of 12 is 6, half of 6 is 3."], ARR(4, 3, "@apple")),
        ("idea", "Top and bottom", ["In a fraction, the number **below** the line is the **denominator**: how many equal parts. The number **above** the line is the **numerator**: how many parts we have."], None),
        CK(n_("What is a quarter of 8?", 2, [4, 6], fig=ARR(4, 2, "@apple")))],
        [("half", "1 of 2 equal parts", "@two"), ("quarter", "1 of 4 equal parts", "@slice"), ("numerator", "the top number of a fraction", "@one"), ("denominator", "the bottom number of a fraction", "@two")],
        [W(t_frac_amount, ((2, 1),), 20), W(t_frac_amount, ((4, 1),), 20), Q(s2_numden), Q(s2_halfback), Q(s2_fracsum)],
        [Q(s2_fracstory), Q(s2_fracmore), claim(lambda r: (lambda n: (f"A quarter of {4 * n} is {n}.", True, f"{4 * n} shared into 4 equal groups is {n} in each.", ARR(4, n)) if r.random() < 0.5 else (f"A quarter of {4 * n} is {2 * n}.", False, f"{2 * n} is half. A quarter is {n}.", ARR(4, n)))(r.randint(1, 5)))])
    U.append(b.u)
    # ------------------------------------------------------------------ 9 Statistics (2)
    b = BUnit(9, "Statistics (2)", "Statistics and probability", "Collecting data and showing it in Venn diagrams, lists, tables, pictograms and block graphs.", 2)
    b.lesson("9.1", "Venn diagrams, lists and tables", "Record data in Venn diagrams, lists and tables, and say what the data shows.", [
        ("idea", "Venn diagrams", ["A **Venn diagram** sorts things into circles. Where two circles **cross**, the thing belongs to **both** sets."], {"kind": "venn", "sets": ["Fruit", "Red"], "a": ["banana", "pear"], "b": ["tomato"], "ab": ["apple"]}),
        CK(p_("The apple is in the middle, where the circles cross. What does that tell us?", "It is in both sets", ["It is only in “Fruit”", "It is in no set"], fig={"kind": "venn", "sets": ["Fruit", "Red"], "a": ["banana", "pear"], "b": ["tomato"], "ab": ["apple"]})),
        ("idea", "Lists and tables", ["A **list** writes things one under another. A **table** has **rows** and **columns**. Find the row you need, then read the number."], {"kind": "ctable", "cols": ["", "How many"], "rows": [["Dogs", "4"], ["Cats", "6"], ["Fish", "2"]], "rh": 46}),
        ("tip", "Say what you see", ["After you read the data, say what it tells you: which has the **most**, which has the **fewest**, and how many **altogether**."]),
        CK(n_("Look at the table. How many cats?", 6, [4, 2], fig={"kind": "ctable", "cols": ["", "How many"], "rows": [["Dogs", "4"], ["Cats", "6"], ["Fish", "2"]], "rh": 46}))],
        [("Venn diagram", "circles that show sets", "@circle"), ("table", "rows and columns of data", "@table"), ("list", "things written one under another", "@write"), ("data", "facts we collect", "@data")],
        [q_venn(True), q_table(), q_venn(), Q(s2_numvenn), q_table()],
        [Q(s2_numvenn), q_table(), q_venn(True)])
    b.lesson("9.2", "Pictograms and block graphs", "Record data in pictograms and block graphs, and say what the data shows.", [
        ("idea", "Pictograms", ["A **pictogram** uses pictures to show data. Read the **key**: sometimes one picture stands for **2**. Then count in twos."], {"kind": "emojis", "groups": [["@apple", 4], ["@banana", 2]], "per": 10, "size": 32}),
        CK(n_("In this pictogram, each picture stands for 2 children. How many children chose apples?", 8, [4, 6], fig={"kind": "emojis", "groups": [["@apple", 4], ["@banana", 2]], "per": 10, "size": 32})),
        ("idea", "Block graphs", ["In a **block graph**, each block is **one**. The tallest column has the **most**. Read across from the top of a column to the number."], {"kind": "barchart", "labels": ["dogs", "cats", "fish"], "values": [4, 6, 2], "ymax": 8, "step": 1, "ylabel": "Number of children"}),
        ("tip", "How many more?", ["To find **how many more**, take the smaller number away from the larger number."]),
        CK(p_("The block graph shows children's favourite pets. Which pet is the most popular?", "cats", ["dogs", "fish"], pics={"cats": "@cat", "dogs": "@dog", "fish": "@fish"}, fig={"kind": "barchart", "labels": ["dogs", "cats", "fish"], "values": [4, 6, 2], "ymax": 8, "step": 1, "ylabel": "Number of children"}))],
        [("pictogram", "pictures that show data", "@apple"), ("block graph", "columns of blocks that show data", "@blocks"), ("key", "it tells what one picture stands for", "@sympoint"), ("most popular", "chosen by the most people", "@symstar")],
        [W(t_pictogram), W(t_barchart, 10), Q(s2_key), W(t_barchart, 10, 4), W(t_pictogram, 8, 4)],
        [Q(s2_key), W(t_barchart, 10, 4), W(t_pictogram, 8, 4)])
    U.append(b.u)
    # ------------------------------------------------------------------ 10 Calculating
    b = BUnit(10, "Calculating", "Number", "Adding and subtracting two 2-digit numbers, fact families and inverses, and linking the multiplication and division tables.", 2)
    b.lesson("10.1", "Adding and subtracting two 2-digit numbers", "Add and subtract two 2-digit numbers using tens and ones.", [
        ("idea", "Add the tens, then the ones", ["To add 34 + 25: tens 30 + 20 = 50, ones 4 + 5 = 9, so **34 + 25 = 59**."], {"kind": "emojis", "groups": [["@tenrod", 3], ["@dotyellow", 4], ["@tenrod", 2], ["@dotyellow", 5]], "per": 10, "size": 26}),
        CK(n_("23 + 14 = ?", 37, [36, 47])),
        ("idea", "Take the tens, then the ones", ["For 57 − 23: tens 50 − 20 = 30, ones 7 − 3 = 4, so **57 − 23 = 34**."], NL(57, 60, 30)),
        ("tip", "The 100 square helps", ["To add 23, go **down 2 rows** (2 tens) and then **along 3** (3 ones)."]),
        CK(n_("48 − 15 = ?", 33, [32, 63]))],
        [("2-digit number", "a number from 10 to 99", "@ten"), ("tens", "groups of ten", "@tenrod"), ("ones", "single things", "@dotyellow"), ("difference", "how much more one number is", "@compare")],
        [W(t_add2), W(t_sub2), W(t_add2, True), Q(s2_diff2), W(t_sub2, True)],
        [W(t_story2), Q(s2_est), claim(s2_wrong)])
    b.lesson("10.2", "Connecting addition and subtraction", "Use the inverse to check, find fact families and estimate by rounding.", [
        ("idea", "Inverse", ["Addition and subtraction **undo** each other. They are **inverse** operations. 34 + 23 = 57, so 57 − 23 = 34."], None),
        CK(p_("Which addition checks 65 − 21 = 44?", "44 + 21 = 65", [("44 + 65 = 21", "The answer plus what you took away gives the start number."), ("21 − 44 = 65", "Use addition to check a subtraction.")])),
        ("idea", "Fact family", ["Three numbers make a **fact family** of four facts. For 5, 7 and 12: 5 + 7 = 12, 7 + 5 = 12, 12 − 5 = 7 and 12 − 7 = 5."], None),
        ("tip", "Estimate first", ["**Round** each number to the nearest 10 to estimate: 38 + 21 is about 40 + 20 = 60. Then work it out and check with the inverse."]),
        CK(n_("30 + 40 = 70. So 70 − 40 = ?", 30, [40, 110]))],
        [("inverse", "the calculation that undoes another", "@turn"), ("fact family", "four facts made from three numbers", "@mother"), ("estimate", "a sensible guess", "@glasses"), ("check", "make sure the answer is right", "@check")],
        [Q(s2_inverse), Q(s2_family), Q(s2_missing), Q(s2_comp), Q(s2_est)],
        [Q(s2_family), Q(s2_missing), claim(lambda r: (lambda a, c, ok: (f"{a} + {c} = {a + c}, so {a + c} − {c} = {a if ok else c}.", ok, f"Take one part away from the total and the other part is left: {a}.", None))(r.randint(12, 50), r.randint(11, 40), r.random() < 0.5))])
    b.lesson("10.3", "Multiplication", "Find links between the tables for 1, 2, 5 and 10 and connect multiplying by 2 with doubling.", [
        ("idea", "Doubling", ["Multiplying by **2** is the same as **doubling**. Double 6 is 6 × 2 = **12**."], ARR(2, 6)),
        CK(n_("Double 7 is the same as 7 × 2. What is double 7?", 14, [9, 16])),
        ("idea", "Tables that help each other", ["10 is **double** 5, so the 10 table is double the 5 table: 5 × 4 = 20, so 10 × 4 = **40**. In the same way, the 2 table is double the 1 table."], None),
        ("idea", "The same value", ["Two different multiplications can have the same answer, or **product**: 2 × 10 = 20 and 5 × 4 = 20. So **2 × 10 = 5 × 4**."], None),
        CK(n_("5 × 3 = 15. So 10 × 3 = ?", 30, [25, 15]))],
        [("double", "two lots of the same", "@two"), ("product", "the answer when we multiply", "@total"), ("equal", "the same value", "@balance"), ("multiplication table", "a list of facts for one number", "@table")],
        [W(t_times, (1, 2, 5, 10)), Q(s2_double), Q(s2_swap), Q(s2_ten_five), Q(s2_value)],
        [Q(s2_equiv), Q(s2_cost), claim(lambda r: (lambda n, ok: (f"5 × {n} = {5 * n}, so 10 × {n} = {10 * n if ok else 5 * n + 10}.", ok, f"10 is double 5, so 10 × {n} is double {5 * n}: {10 * n}.", None))(r.randint(2, 9), r.random() < 0.5))])
    b.lesson("10.4", "Division", "Build division facts from multiplication facts and connect halving with dividing by 2.", [
        ("idea", "Division undoes multiplication", ["If **5 × 3 = 15**, then **15 ÷ 5 = 3** and 15 ÷ 3 = 5. Every multiplication fact gives a division fact."], ARR(3, 5)),
        CK(n_("4 × 5 = 20. So 20 ÷ 5 = ?", 4, [5, 15])),
        ("idea", "Halving", ["**Halving** is the same as **dividing by 2**. Half of 16 is 16 ÷ 2 = **8**."], ARR(2, 8)),
        ("idea", "A quarter", ["To find a **quarter**, halve and halve again. Half of 16 is 8. Half of 8 is 4. So a quarter of 16 is **4**."], None),
        CK(n_("18 ÷ 2 = ?", 9, [8, 16]))],
        [("divide", "share or group equally", "@slice"), ("halve", "divide by 2", "@two"), ("inverse", "the calculation that undoes another", "@turn"), ("fact", "something we know is true", "@fact")],
        [Q(s2_invdiv), Q(s2_halve), Q(s2_div), Q(s2_quarter), W(t_share)],
        [Q(s2_snake), Q(s2_invdiv), claim(lambda r: (lambda n, ok: (f"Half of {2 * n} is the same as {2 * n} ÷ 2. The answer is {n if ok else 2 * n - 2}.", ok, f"{2 * n} ÷ 2 = {n}.", None))(r.randint(3, 10), r.random() < 0.5))])
    U.append(b.u)
    # ------------------------------------------------------------------ 11 Geometry (2)
    b = BUnit(11, "Geometry (2)", "Geometry and measure", "Angles as turns, clockwise and anticlockwise, right angles, and finding the centre of a circle.", 2)
    b.lesson("11.1", "Angles and turns", "Use angles to measure a turn, clockwise and anticlockwise, and find right angles.", [
        ("idea", "Clockwise and anticlockwise", ["The hands of a clock turn **clockwise**. A turn the other way is **anticlockwise**."], {"kind": "clock", "h": 12, "m": 0}),
        ("idea", "Quarter turns", ["An **angle** tells us how big a turn is. A **quarter turn** makes a square corner. We call it a **right angle**. Two quarter turns make a **half turn**. Four make a **whole turn**."], {"kind": "clock", "h": 12, "m": 15}),
        CK(n_("The minute hand starts at 12. It makes a quarter turn clockwise. Which number does it point to now?", 3, [6, 9], fig={"kind": "clock", "h": 12, "m": 0})),
        ("tip", "Find right angles", ["The corner of a book is a right angle. Hold it against other corners to test them."]),
        CK(n_("How many right angles does a square have?", 4, [2, 3], fig=shp("square")))],
        [("angle", "how big a turn is", "@corner"), ("clockwise", "the way clock hands turn", "@clock"), ("anticlockwise", "the opposite way to clock hands", "@turn"), ("right angle", "a quarter turn: a square corner", "@corner")],
        [Q(lambda o, r: s2_hand(o, r, False)), Q(s2_turnword), Q(s2_rightangles), q_turn(), Q(s2_hand)],
        [Q(lambda o, r: s2_hand(o, r, True)), Q(s2_shapeturn), Q(s2_twoturns), Q(s2_same)])
    b.lesson("11.2", "Circles", "Find the centre of a circle by folding and use folded circles to show turns.", [
        ("idea", "The centre", ["Fold a paper circle **in half**, open it, and fold it in half another way. The two folds **cross** at the **centre** of the circle."], PIE(0)),
        CK(p_("What do we call the point in the middle of a circle?", "the centre", ["the edge", "the corner"])),
        ("idea", "Across the circle", ["Every straight line from edge to edge **through the centre** is the **same length**."], PIE(0, (1, 1))),
        ("idea", "Folded circles and turns", ["A circle folded in half shows a **half turn**. Folded again, the pointed corner is a **right angle**: a **quarter turn**."], PIE(1)),
        CK(n_("Fold a paper circle in half, then in half again, and open it. How many equal parts can you see?", 4, [2, 3], fig=PIE(0)))],
        [("circle", "a perfectly round shape", "@circle"), ("centre", "the middle point", "@sympoint"), ("fold", "bend one part over another", "@turn"), ("edge", "the outside line of a shape", "@line")],
        [Q(s2_circle), Q(s2_folds), Q(s2_across), Q(s2_round_things), Q(s2_turnword)],
        [Q(s2_across), Q(s2_round_things), claim(lambda r: pick(r, [("Every circle has a centre.", True, "The centre is the middle point.", PIE(0)), ("A circle has four corners.", False, "A circle has no corners.", PIE(0, (1,))), ("A circle folded in half makes two equal parts.", True, "A fold through the centre makes two halves.", PIE(0, (1, 1))),
                                                              ("A line across a circle through the centre is longer one way than another.", False, "All lines through the centre are the same length.", PIE(0))]))])
    U.append(b.u)
    # ------------------------------------------------------------------ 12 Telling the time
    b = BUnit(12, "Telling the time", "Geometry and measure", "Reading the time to five minutes on clocks with hands and digital clocks, and quarter past and quarter to.", 2)
    b.lesson("12.1", "Telling the time", "Read the time to 5 minutes on analogue and digital clocks and use quarter past and quarter to.", [
        ("idea", "Quarter past and quarter to", ["When the long hand points to **3**, it has gone a quarter of the way round: **quarter past**. When it points to **9**, there is a quarter to go: **quarter to** the next hour."], {"kind": "clock", "h": 4, "m": 15}),
        CK(p_("What time does the clock show?", "quarter past 4", [("quarter to 4", "The long hand at 3 means quarter past."), ("half past 4", "At half past the long hand is at 6.")], fig={"kind": "clock", "h": 4, "m": 15})),
        ("idea", "Five minutes at a time", ["Each number on the clock is **5 minutes**. Count in fives from the 12: 5, 10, 15, 20… The long hand at 4 means **20 minutes past**."], {"kind": "clock", "h": 2, "m": 20}),
        ("idea", "Digital clocks", ["A **digital clock** shows the hour, then the minutes: **2:20**. A clock with hands is an **analogue clock**."], None),
        CK(p_("What time does the clock show?", "2:20", ["2:04", "4:10"], fig={"kind": "clock", "h": 2, "m": 20}))],
        [("analogue clock", "a clock with hands", "@clock"), ("digital clock", "a clock that shows numbers", "@screen"), ("quarter past", "15 minutes after the hour", "@clock"), ("quarter to", "15 minutes before the hour", "@clock")],
        [W(t_clock, (15,)), Q(s2_five), W(t_clock, (45,)), Q(s2_minutes), Q(s2_digital), W(t_clock, (0, 15, 30, 45))],
        [Q(s2_later), Q(s2_digital), Q(s2_five)])
    U.append(b.u)
    # ------------------------------------------------------------------ 13 Measures (2)
    b = BUnit(13, "Measures (2)", "Geometry and measure", "Mass in grams and kilograms, temperature in degrees Celsius, capacity in millilitres and litres, and reading scales.", 2)
    b.lesson("13.1", "Mass and temperature", "Use grams and kilograms for mass, read scales and thermometers, and estimate mass.", [
        ("idea", "Grams and kilograms", ["**Mass** tells us how heavy something is. We measure light things in **grams** (g). We measure heavier things in **kilograms** (kg). **1 kilogram = 1000 grams**."], E("@apple", 1)),
        CK(p_("Would you measure the mass of a dog in grams or kilograms?", "kilograms", [("grams", "A dog is heavy, so we use kilograms.")])),
        ("idea", "Reading a scale", ["Look where the **pointer** stops. Read the number at that mark."], NL(6, 10)),
        ("idea", "Temperature", ["**Temperature** tells us how hot or cold something is. We measure it with a **thermometer**, in **degrees Celsius** (°C). A bigger number is hotter."], {"kind": "thermometer", "min": 0, "max": 40, "value": 25, "minor": 5, "major": 10}),
        CK(n_("What temperature does the thermometer show, in degrees Celsius?", 25, [20, 30], fig={"kind": "thermometer", "min": 0, "max": 40, "value": 25, "minor": 5, "major": 10}))],
        [("mass", "how heavy something is", "@heavy"), ("gram", "a small unit of mass (g)", "@leaf"), ("kilogram", "1000 grams (kg)", "@heavy"), ("temperature", "how hot or cold something is", "@hot")],
        [Q(s2_g_kg), Q(s2_scale), Q(s2_temp), Q(s2_light), q_hotcold(), q_mass()],
        [Q(s2_recipe), Q(s2_weights), claim(lambda r: pick(r, [("1 kilogram is the same as 1000 grams.", True, "1 kg = 1000 g.", None), ("A leaf is weighed in kilograms.", False, "A leaf is very light: we use grams.", None), ("30 °C is hotter than 10 °C.", True, "A bigger number of degrees is hotter.", None),
                                                               ("A big thing is always heavier than a small thing.", False, "A big balloon is lighter than a small stone. Size and mass are different.", None)]))])
    b.lesson("13.2", "Capacity", "Estimate and measure capacity in litres and millilitres and read scales.", [
        ("idea", "Litres and millilitres", ["**Capacity** is how much a container **holds**. We measure small amounts in **millilitres** (ml) and large amounts in **litres** (l). **1 litre = 1000 millilitres**."], E("@cup", 1)),
        CK(p_("Would you measure how much a bath holds in millilitres or litres?", "litres", [("millilitres", "A bath holds a lot, so we use litres.")])),
        ("idea", "Reading the scale", ["A measuring jug has a **scale** on its side. Look at the level of the water and read the number."], NL(4, 10)),
        ("mistake", "Tall is not always more", ["A tall, thin jar can hold **less** than a short, wide jar. Pour the water to compare."]),
        CK(n_("A bottle holds 1 litre. How many bottles of water fill a 5-litre bucket?", 5, [4, 6]))],
        [("capacity", "how much a container holds", "@cup"), ("litre", "a unit of capacity (l)", "@milk"), ("millilitre", "a small unit of capacity (ml)", "@spoon"), ("scale", "marks for reading a measurement", "@ruler")],
        [Q(s2_ml_l), Q(lambda o, r: s2_scale(o, r, "litres", "capacity")), Q(s2_fill), Q(s2_capest), q_capacity()],
        [Q(s2_pour), Q(s2_fill), claim(lambda r: pick(r, [("1 litre is the same as 1000 millilitres.", True, "1 l = 1000 ml.", None), ("A bath holds about 2 millilitres of water.", False, "A bath holds many litres.", None), ("A tall jar always holds more than a short jar.", False, "A short, wide jar can hold more. Pour to compare.", None),
                                                          ("A teaspoon holds about 5 millilitres.", True, "A teaspoon holds a very small amount.", None)]))])
    U.append(b.u)
    # ------------------------------------------------------------------ 14 Pattern and probability
    b = BUnit(14, "Pattern and probability", "Statistics and probability", "Regular and random patterns, and chance experiments with spinners and beads.", 2)
    b.lesson("14.1", "Pattern and probability", "Describe regular and random patterns and say what a chance experiment shows.", [
        ("idea", "Regular patterns", ["A **regular** pattern follows a rule, so we know what comes next: red, blue, red, blue… A **random** pattern has no rule. We cannot tell what comes next."], E("@dotred", 1)),
        CK(p_("What comes next in the pattern?  @dotred @dotblue @dotred @dotblue  ?", "@dotred", ["@dotblue", "@dotgreen"], pics={"@dotred": "@dotred", "@dotblue": "@dotblue", "@dotgreen": "@dotgreen"})),
        ("idea", "Chance", ["When you spin a spinner or pick a bead without looking, you cannot be sure what you will get. That is **chance**. Something with **more** parts or beads is **more likely**."], {"kind": "spinner", "labels": ["red", "red", "red", "blue"], "colours": ["#F6C9CC", "#F6C9CC", "#F6C9CC", "#CFE0FB"]}),
        ("idea", "Experiments", ["In a **chance experiment** we try many times and record each **outcome** with a tally. The results can be different each time."], None),
        CK(p_("Which colour is the spinner more likely to land on?", "red", ["blue"], fig={"kind": "spinner", "labels": ["red", "red", "red", "blue"], "colours": ["#F6C9CC", "#F6C9CC", "#F6C9CC", "#CFE0FB"]}))],
        [("regular", "following a rule", "@pattern"), ("random", "with no rule", "@symask"), ("chance", "what might happen", "@possible"), ("outcome", "what happens in an experiment", "@result")],
        [W(t_pattern), Q(s2_spinner), Q(s2_jar), Q(s2_regular), W(t_pattern, True)],
        [Q(s2_seqrule), Q(s2_jar), claim(s2_fair)])
    U.append(b.u)
    # ------------------------------------------------------------------ 15 Symmetry, position and movement
    b = BUnit(15, "Symmetry, position and movement", "Geometry and measure", "Reflecting shapes in a mirror line, and turning shapes clockwise and anticlockwise.", 2)
    b.lesson("15.1", "Symmetry, position and movement", "Sketch the reflection of a shape in a mirror line and describe quarter and half turns.", [
        ("idea", "Reflection", ["A **mirror line** works like a mirror. The **reflection** is the same size and shape, the same distance from the line, but **flipped over**."], shp("triangle")),
        CK(n_("A shape is 3 squares away from the mirror line. How many squares away from the mirror line is its reflection?", 3, [0, 6])),
        ("idea", "Vertical and horizontal", ["A mirror line can be **vertical** (up and down) or **horizontal** (side to side)."], shp("rectangle")),
        ("idea", "Turning shapes", ["A shape can **turn**: a quarter turn, a half turn, clockwise or anticlockwise. After a **half turn** it is upside down. After a **whole turn** it is back where it started."], {"kind": "clock", "h": 12, "m": 30}),
        CK(p_("An arrow points up. It makes a half turn. Where does it point now?", "down", ["to the right", "up"]))],
        [("reflection", "what you see in a mirror", "@reflection"), ("mirror line", "the line a shape is flipped over", "@line"), ("horizontal", "going from side to side", "@straight"), ("turn", "move round a point", "@turn")],
        [Q(s2_mirror), Q(s2_mirrorline), Q(s2_shapeturn), Q(s2_hand), Q(s2_letters), q_turn()],
        [Q(s2_shapeturn), Q(s2_twoturns), Q(lambda o, r: s2_hand(o, r, True))])
    U.append(b.u)
    return U


TITLES = {1: ["Numbers to 10", "Geometry", "Fractions", "Measures", "Working with numbers to 10", "Position", "Statistics", "Time", "Numbers to 20", "Geometry (2)", "Fractions (2)", "Measures (2)", "Working with numbers to 20",
              "Statistics (2)", "Time (2)", "Position, direction and patterns"],
          2: ["Numbers to 100", "Geometry", "Measures", "Statistics", "Working with numbers to 100", "Money", "Time", "Numbers to 100 (2)", "Statistics (2)", "Calculating", "Geometry (2)", "Telling the time", "Measures (2)",
              "Pattern and probability", "Symmetry, position and movement"]}
