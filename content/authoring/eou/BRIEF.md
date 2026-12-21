# End of Unit Test (EOU) — author brief, Maths Stages 7–9

Owner (22 Dec): a printable, school-style paper for every Maths unit, shown under the Unit Test. Paper only: no exam room, no marking.
The answer key is a separate printable file. Approved pilot: `m8_pilot.py` (Maths 8 Units 1–3). Copy its method, never its questions.

## Style (from the school "EOS revision" papers the owner uploaded)
- Sections A, B, C… = one per lesson/section of the unit, each headed by its skill title and framework code (from the unit's
  `unit.objectives` in `web/content/<unit>.json`).
- Short, tidy questions; parts (a), (b), (c); many 1-mark parts. Mix: "Work out", "Write down", "Draw a ring around",
  "Put a tick in the correct box for each statement" (true/false table), "Write the missing number", short word problems with
  Vietnamese names and everyday contexts (VND, school, market, bus), "Explain", "Show that".
- No calculator. Answers with friendly numbers. Show-your-working questions get `lines`.
- **Each section ends with one harder thinking question** made with `H(...)` (shown with a ★): multi-step, reasoning, "show that",
  "explain why", finding a missing value, a smallest/largest problem. 2–3 marks. It must still use only that section's content.
- Size per unit: 16–24 questions, 38–56 marks (about 12–18 base questions + one ★ per section), 45–60 minutes.

## Hard rules
- Original Camday questions. Never copy or lightly edit questions from the school papers, the unit's Unit Test (`tests.A/B`),
  its practice (`sections[].req/prac/adv`), Check Progress papers, or textbooks. Change contexts, numbers and structure.
- Stay inside what the unit's lessons teach (read each section's `lesson`/`read` text and its practice to see the level).
  No content from a later stage. Stage 7 = 7xx.xx codes, Stage 8 = 8xx.xx, Stage 9 = 9xx.xx.
- Every computable answer is checked by an `assert` in the script (as in the pilot). Every part has a key entry
  (`a` = answer, optional `note` = method marks / guidance, e.g. "M1 for 75"). Partial-credit rules for 2+ mark parts.
- Plain Unicode maths in text (×, ÷, −, ², ³, √, ∛, ≤, ≥, ½, π). Fractions as `3/4`. No "✓" or other emoji characters.
- Figures: only library kinds that already appear in `web/content/stage1[789]-unit*.json` (copy a working fig object from there and
  change its numbers): numline, ineq, venn, tree, shape, coord, linegraph, barchart, pie, solid, solid3, anglept, parallel, circle,
  stemleaf, spinner, dice, bars, areamodel, dotplot, ctable, dnl, popsample, bearing, fracgrid. Use a figure only when the question needs it.
  Never ask for a drawing that the paper cannot hold (a blank `numline`/`coord` grid is fine for "show on the number line" / "plot").

- Every part of a multi-part question states its own task: "(a) Make t the subject…", "(b) Use your formula to find t…".
  Never put two tasks in the stem with bare (a)/(b) answer lines (EOU-PART-01). Never write "question <n>"; say "above".
  `python3 tests/eou_check.py` checks both.

## Format (Python, same helpers as the pilot)
One script per batch, e.g. `content/authoring/eou/m7_u01_08.py`, defining `P`, `Q`, `H` and the renumbering/output loop copied
from `m8_pilot.py`. Question numbers passed to `Q`/`H` are placeholders that must be unique within a unit (the loop renumbers in
order and moves each key with its question). Part fields: `l` letter, `q` text, `a` answer label(s) ('=', 'Answer:', 'x =' or a list),
`m` marks, `lines` working lines, `unit` answer unit, `ring` [options] (+ `ringAll=True`), `tf` [statements], `fig`, `table`
{head, rows}. Question fields: `q` stem, `fig`, `table`. Output: `web/content/eou/<unit>.json` and `<unit>.key.json`.

## Checks before you report
1. `python3 content/authoring/eou/<your script>.py` (asserts, totals 38–56, 16–24 questions, every part keyed).
2. `EOU_UNITS=<comma list> BASE=http://localhost:8765/ python3 tests/e2e_eou.py` — a web server is already running on 8765;
   do not start another. All E2–E5 must pass (questions and sections counted, no answer printed, every figure drawn).
3. Read your own paper once as a learner: is every question answerable from the paper alone, unambiguous, one correct answer?
Do not edit web/app.js, web/docs.js, other units, or git. Do not commit. Report: units done, questions/marks per unit, anything unsure.
