# Stages 1–6, Maths and Science: Practice, Unit Tests, End of Unit Tests (22 Dec 2026)

Owner, 19:56: check that the Unit Tests and Practice of Stages 1–6 were corrected, and give every unit an End of Unit Test.
All of it is on staging (commits c4354c6b, 603fc5b4, 6ac40b43, 478ae5ed). Production not touched.
Owner, 22:10: finish Stages 1 and 2 completely → second round, below.

| Stage | Practice | Unit Test (A and B) | End of Unit Test, Maths | End of Unit Test, Science |
|---|---|---|---|---|
| 1 | every question read; 1,001 of 1,265 rewritten in two rounds | every question read; 482 of 660 rewritten | 16 papers, new | 6 papers, new |
| 2 | every question read; 863 of 1,294 rewritten in two rounds | every question read; 388 of 630 rewritten | 15 papers, new | 6 papers, new |
| 3 | corrected 22 Dec morning | corrected 22 Dec morning | 17 papers | 6 papers, new |
| 4 | corrected 22 Dec morning | corrected 22 Dec morning | 18 papers | 6 papers, new |
| 5 | corrected 22 Dec morning | corrected 22 Dec morning | 18 papers | 6 papers, new |
| 6 | corrected 22 Dec morning | corrected 22 Dec morning | 17 papers | 6 papers, new |

## Stages 1 and 2, second round (22 Dec, 22:15–23:00)

One author read EVERY remaining question of a unit beside its lesson and both papers; a second reader solved the new ones without the key and
looked at every picture; the lead looked at all 86 papers, with the keys of the rewritten questions. The 428 test questions that stayed were
solved once more by a reader without the key: 428 of 428 as on the server; the 3 he found hard to understand were replaced.

| Course | Questions | Rewritten now | Only a picture added | With a picture before → now |
|---|---|---|---|---|
| Science 1 | 758 | 308 | 83 | 84% → 98% |
| Science 2 | 780 | 296 | 96 | 83% → 95% |
| Maths 1 | 1,167 | 416 | 107 | 76% → 93% |
| Maths 2 | 1,144 | 307 | 283 | 55% → 92% |

- Yes / No questions in the Unit Tests: 185 → 63 (15 questions a paper, at most 2). No question twice in a lesson or a paper, none the same in paper A and B
  or in a test and Practice (content/private/align/primary12/same.py: names ignored); one pair has the same words with the opposite picture and answer (k1u04tAq09, k1u04s1r07).
- New kind of picture `scene` (web/figures5.js): CamDay drawings, arrows, letters P Q R where the author puts them (parts of a plant, circuits, shadows, balances, rulers).
- A child who taps a wrong answer now reads why (one line under the question); before, the written explanations never appeared in Stages 1–2.
- Blind solving of the new questions: 0 wrong keys, one doubtful one replaced; 289 repairs by the readers, 54 more by the lead. Keys on staging: 680 questions merged, then all
  1,290 test keys of Stages 1–2 compared with the server: 1,290 the same; api health 762 papers, 0 short; state before: `sealed/units.enc.bak-2026-12-22T15-55-49-830Z`.
- An error of the first round, live on staging for one evening: table cells with one drawing were empty (110 shown Maths questions). Fixed, with a test.
- Checks: tests/e2e_tap_fit.py 11,547 of 11,547 (every question on phone, upright and sideways tablet, with the explanation open, every drawing of every figure
  present, no two words on each other); the other page tests all pass.

## First round and End of Unit Tests

- Practice of Stages 1–2: 1,376 of the 2,559 shown Core, Practice and Advanced questions have new words or answers. Measured over
  Stages 1–6: no question twice in a lesson, no Unit Test question that repeats a Practice question, A and B different.
- 67 new papers: 659 questions, 1,403 marks, one ★ per section, 30 minutes (Stages 5–6: 40). Stages 1–2: 14–26 marks, large print, pictures,
  the adult may read aloud. Stages 3–6: 20–31 marks. The answer key is a separate file, open at any time with the course.
- Where: unit menu → "End of Unit Test N · paper" (under the Unit Test) → "Answer key" button. On a phone: the ☰ menu.
- Checks: every new question solved again by a second reader (0 wrong keys, about 200 repairs in all; for Maths 1 units 6–16 and
  Science 4 the reader did not write the answers down before opening the key), the lead read every new paper with its key; every
  paper opened and printed by tests/e2e_eou.py; every Stage 1–2 question opened at phone, upright tablet and sideways tablet size
  (tests/e2e_tap_fit.py). Keys on staging: 323 questions merged, api health 762 papers, 0 short; state before:
  `sealed/units.enc.bak-2026-12-22T14-01-01-832Z`.
- App errors found and fixed on the way: Science answers of Stages 1–2 were pictures without words; the Advanced round could not be
  opened (third star out of reach); on an upright tablet the third picture fell off the screen (757 questions); the exam room
  printed the question twice with one picture per screen; two drawings showed the wrong thing (orange, slide).

Not done: no child has tried the new questions or papers, nobody has looked at a real printout; Science 7–9 has no End of Unit Test;
lesson books and PDFs do not hold the new examples; the GitHub repo is still public and holds the End of Unit Test keys (the owner
knows and will make it private himself).

To go on: authors' brief content/authoring/eou/BRIEF-units.md, QA brief QA-units.md, one script per unit, kit tools/pc_print.py;
one-tap questions: tools/young_apply.py. Lessons: experience/mistakes.jsonl (YOUNG-*, EOU-*, ART-*, TAP-ADVANCED-01).
