# End of Unit Tests for Maths 1-2 and Science 1-6: author brief (22 Dec 2026)

A printable paper for one unit with a separate answer key. The learner prints it and works with a pencil; a parent or teacher marks it. You write one script for each of your units: `content/authoring/eou/<unit>.py`
(for example stage3-unit02.py), run from the repo root. Work alone, start no other agents, no git, scratch files only in /tmp/<your first unit>/.
Read ONLY: this file; the digest of each unit when you write it (objectives, lesson headings, every Practice and Unit Test question): `content/private/align/primary12/digest/<unit>.md` for Stages 1-2,
`content/private/align/primary/digest/<unit>.md` for Stages 3-6 (long: read it in parts); the model paper of your band: `stage1-unit02.py` (Stages 1-2) or `stage4-unit03.py` (Stages 3-6) in content/authoring/eou/ (method and
form to copy, never its questions); the top of tools/pc_print.py (docstring and the picture functions, down to "# ---------- the paper").

## The paper
| Stage | Questions | Marks | Minutes | Words in a sentence | Learner |
|---|---|---|---|---|---|
| 1 | 8-13 | 14-26 | 30 | 8 | 5-6 years: writes numbers and single words, ticks, rings, draws; no written sentence; "say why" = finish a short sentence with one word |
| 2 | 8-14 | 16-28 | 30 | 10 | 6-7 years: at most 4 short written sentences in the paper |
| 3 / 4 | 10-14 / 10-15 | 20-30 / 20-32 | 30 | 14 / 16 | short answers, some one-line reasons |
| 5 / 6 | 12-16 | 26-38 | 40 | 18 / 20 | short answers, one or two lines of reasons, results to read |
- One section for each lesson of the unit, in order, with the lesson's title: `E_.section('Loud and quiet')`. A unit with one lesson: two sections, each a skill of the lesson. 2 to 5 questions in a section, the easy ones first; the LAST question of
  every section is the thinking question (`hard=True`, printed with ★): one step more than the lesson: two steps, a mistake to find, a reason, a test to plan, results to read, the idea in a new place.
- A question has 1 to 3 parts, mostly 1 mark a part; a 2-3 mark part has its split in the key. Mix the ways to answer in every paper: write a number or word, one line, ring, tick or fill a table, match with lines, number 1-2-3-4, draw on a picture,
  finish a sentence with a box ▭. No A/B/C/D questions. A ring or tick question has 5 or more things (or "Say why").
- Every part says exactly what to do, and everything you give a mark for is asked for. One right answer, or a key that names every kind of right answer. The key is for a parent who is not a teacher: plain words, what to accept, how to split marks.
- At most 3 short sentences before the first task. Words of the lessons only; no idea of a later stage. Many learners read English as a second language.
- Science: show the lesson's idea at work (a test, a result table, a real thing, a child's wrong idea), not definitions only. Facts right, sizes and numbers believable, tests safe. Maths: every number worked twice.
- NEW questions: never a question of the digest (Practice or Unit Test) with other names or numbers; another setting and another way to ask. No story, picture idea or trick twice in your papers; no answer given away by another question or picture.
- Names from everywhere (Mai, Huy, Lan, Omar, Mia, Tom, Noor, Sam, Zara, Kofi, Leo, Ana). Letters for things: P, Q, R, S or K, L, M, N (never A). Money in cents and dollars, metric units, numbers in a row with several spaces between them.

## Pictures
- Stage 1: at least 6 questions with a picture, drawings to ring or match, or a table; Stage 2: 5; Stages 3-6: 4 to 7 pictures or tables, wherever the question needs one (apparatus, a graph, a food chain, a circuit, forces, a diagram to label).
- `pic=` takes draw(w, h, ...) with T, L, R, C, E, path, poly, arrow, art('camel', x, y, size) and every function of camday_draw (thermometer, beaker, measuring_cylinder, forcemeter, ruler, line_graph, bar_chart, particle_box, series_circuit, food_chain,
  force_arrow ...; signatures: `grep -n "^def " content/private/pc2/figs/camday_draw.py`), a function of pc_print (cards, many, clocks, shapes, pattern, track, numline, coins, blockgraph, pictogram, measure, balance_scale, venn, grid_shape, parts, rods, cubes)
  or fig(kind, ...) of the app (docs/camday-knowledge/pc-fast/figs.md). `alt=` says what is seen, never the answer.
- One scale: 500 units of width print 125 mm (Stage 1), 110 mm (2), 100 mm (3-4), 95 mm (5-6). Draw compactly, no empty margins; text 15 or more. Things to count or read must be big.
- Look at a CamDay drawing before you use it: `python3 content/private/pc2/print/arts.py kettle spade nest` writes a sheet to open with Read (names: `tr ' ' '\n' < content/private/pc2/print/art.txt | grep word`). Some are not what the word says (scales = fish skin,
  fan = a hand fan, bear = brown, cherry = a pair, wool = a sheep, slide = a screen).

## Work order
1. Read the brief, the model and the kit. 2. For each unit: read its digest, write the script in one Write, run it until there is no ERROR. 3. `python3 tests/eou_check.py` (no line about your units). 4. Print all your papers in one call:
`python3 content/authoring/eou/pages.py <unit> <unit> ...`, open each /tmp/eou/<unit>.png with Read: anything cut off, too small to read or count, an answer visible, a picture that does not fit the words, a page nearly empty? Fix the picture or the order.
5. Do every paper once from the page picture as the learner and compare with your key.
Final message, under 150 words: per unit questions / marks / pages; anything you are unsure of; kit problems.
