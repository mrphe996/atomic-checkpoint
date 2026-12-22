# Stages 1–6, Maths and Science: Practice, Unit Tests, End of Unit Tests (22 Dec 2026)

Owner, 19:56: check that the Unit Tests and Practice of Stages 1–6 were corrected, and give every unit an End of Unit Test.
All of it is on staging (commits c4354c6b, 603fc5b4, 6ac40b43). Production not touched.

| Stage | Practice | Unit Test (A and B) | End of Unit Test, Maths | End of Unit Test, Science |
|---|---|---|---|---|
| 1 | rewritten 22 Dec evening | 217 of 660 questions changed | 16 papers, new | 6 papers, new |
| 2 | rewritten 22 Dec evening | 125 of 630 questions changed | 15 papers, new | 6 papers, new |
| 3 | corrected 22 Dec morning | corrected 22 Dec morning | 17 papers | 6 papers, new |
| 4 | corrected 22 Dec morning | corrected 22 Dec morning | 18 papers | 6 papers, new |
| 5 | corrected 22 Dec morning | corrected 22 Dec morning | 18 papers | 6 papers, new |
| 6 | corrected 22 Dec morning | corrected 22 Dec morning | 17 papers | 6 papers, new |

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
