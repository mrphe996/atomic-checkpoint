# Practice levels (course alignment, Dec 2026)

Owner decision, 19 Dec 2026: every Maths and Science lesson in Stages 7–9 has 38 Practice questions:
10 Easy · 15 Medium · 10 Hard · 3 Challenge, shown in that order. The Worksheet is the same 38 questions.

## Data (unit JSON in web/content/stageNN-unitUU.json)
- Each Practice question gets `lvl`: `E` | `M` | `H` | `C`. The level is the thinking the question asks for, not a label:
  - E: one step, recall or a direct use of the rule; reading a value off a picture or table.
  - M: apply in context, two steps, interpret data, explain one idea, spot one error.
  - H: multi-step, reverse thinking, combine ideas, evaluate a claim from data, plan or judge an investigation.
  - C: choose your own method in an unfamiliar or open problem; cross-topic; a short investigation.
- Existing pools stay: `req` (Core: lesson completion still counts these, so old progress is kept), `prac`, `adv`, `more`.
  New questions go in `prac` (E/M/H) or `adv` (C). Do not move an existing question between pools.
- `reserve`: good questions beyond the 38 (not shown in Practice; kept for revision and personalised practice later).
- `origin` on every new or changed question: `KEEP` | `RECLASSIFY` | `IMPROVE` | `EXTEND` | `REUSE` | `ADAPT` | `ADD_VISUAL` | `CREATE_NEW`.
  `src` names where an idea came from, e.g. `cp:mat8-c-p1-q7a` or `test:m7u02v3Aq04`.
- Never change an existing question's `id`. New ids: the lesson prefix plus `n01`, `n02`, … (e.g. `m7u02s1n01`).

## Rules
- A level changes only when the question's demand changes: relabelling Easy as Hard without rewriting it is not allowed.
- Medium, Hard and Challenge are never made by changing numbers or the setting. Use reverse thinking, error analysis,
  comparing methods, another representation, multi-step reasoning, evaluating a claim, data, investigation.
  Number or setting changes are allowed only for Easy skill practice.
- End of Unit Test questions and Check Progress questions are assessment only: their ideas, methods and pictures may be
  used, the questions themselves may not appear in Practice (tools/align_inventory.py flags number-only matches).
- Every question has a worked answer (`reason`), marks, accepted alternatives and, where useful, the common mistake.
- New pictures go into the visual library at once (web/library/qfigs, `python3 tools/build_qfigs.py <course>`).
- Video, Science experiments, Check Progress papers and learners' history are never changed.
- **What counts towards the 70 % for the next Stage** (owner, 29 Dec 2026): every question on the page, except the optional ones of English: Reading (`e…`)
  and Extra (`m…`) in Stages 6-9, the grammar game (`g…`) in Stages 1-2. One rule for all: `PracticeLevels.counts` and `countDone` in
  shared/practice-levels.js; the server has the same pattern in `public.admin_progress_of`. `qs` in web/content/stageNN.json is what counts, `xq` what is
  optional (`python3 tools/build_stats.py` writes both). A new kind of question in English needs a decision here first. The other half is 70 % of the Unit
  Tests of the subjects that the learner studies; the payment servers ask `public.may_open_level`.

Inventory and per-lesson work table: `python3 tools/align_inventory.py` → content/private/align/worktable.md.

## Marking fields (shared/grade-core.js, 19 Dec 2026)
The marker accepts equivalent answers by itself; data only states what the question requires.
- Algebra (`expr`): the command word sets the form: Expand → no brackets, Factorise → a product with a bracket,
  Simplify / like terms → no more terms than the model. `form: 'expanded' | 'factorised' | 'simplified' | 'any'` overrides it;
  `must` / `mustNot` patterns still apply on top. Any term order and a leading `w =` are accepted.
- Several unknowns (`short`, accept `x = 3, y = 5`): any order and `(3, 5)` are accepted. A plain number accept also takes the
  equal fraction or decimal unless the prompt asks for a form (fraction, decimal, simplest, d.p., s.f., nearest, round).
  Check Progress papers (items with `qn`) keep their reviewed markers.
- Numbers (`num`): `accept: [other right values]`; the unit may be typed in the box; another unit of the same quantity is converted
  unless the prompt says "convert" or "in <unit>". Accuracy: `dp` / `sf`, else "Give/Round/Write … to 2 d.p." or "(decimal, 3 d.p.)?"
  in the prompt; a right but unrounded value gets half (`accErr`). Form: `form: 'fraction' | 'simplest' | 'decimal'`, else the prompt.
- Show your working (`steps`): `methods` give method marks; `ft: "a * 4"` (the last step as an expression in `a`) gives
  follow-through: a wrong earlier value carried through correctly keeps all but the answer mark.
- Explanations (`explain`, `para`): `syn: [["subtract", "take away", "minus"], …]`: a rubric keyword containing one word of a
  group matches the others. Write rubric points from the idea, not one model wording (ALIGN-QA-01).
- Marks: `pts` (the worksheet and tests total it). Mark-scheme lines go in `reason` as "M1 …", "A1 …".
- Check: `node tools/marker_scan.mjs --strict` (model answer passes its own marker, typed alternatives pass, Expand/Simplify refuse
  the expression copied from the question), `node tests/grade-core-equiv.test.mjs`, `node tests/pc-grade-snapshot.test.mjs`.

## The sentences behind a typed explanation (28 Dec 2026)
Every typed explanation of Science 5–9 ends with three sentences: the learner writes, then chooses the one that says what is meant (`follow`).
The rows stand in `content/authoring/practice_why.py` (Practice) and `film_why.py` (films); `python3 content/authoring/film_why.py` puts them in, `--check` compares.
- One right sentence (true without "it depends", answers all parts, the numbers of the question), one that turns it round, one with a mistake learners of
  this age really make; each wrong one with a hint that fits it, never the answer. 8–20 words, the same form and length; the right one is the longest in a third.
- **Safety:** no sentence, hint, model answer or explanation may tell a child to do what is dangerous (heat, chemicals, electricity, heights, the Sun, water),
  also not as a thought experiment, or call it safe. Say what somebody else does, or what is already there.
- A second person reads every row against its question before it goes in: of 1,001 rows, 134 were repaired that way, and about 45 questions with them.

## Options of a multiple-choice question
The right answer must not stand out: it is the longest option in about one question of three or four (`length` = characters). Take reasons nobody asked for out of
the right one, or give the wrong ones the reason a learner with that mistake would give. A change of an option keeps its feedback true.

Every wrong option has a sentence of its own that says what is wrong with it (5 to 16 words, true by itself, no verdict in front, no dash), and it does not give the
right option away, because the learner has one more try. Write these sentences before the second reader comes: saying why an option is wrong shows faults of a question that
solving it does not show. The two practices for gaps take a question out of the reserve only when it has an explanation.
