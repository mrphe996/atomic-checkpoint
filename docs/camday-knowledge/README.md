# Camday knowledge base

Long-term memory for building Camday content across sessions. Read only what the task needs.

| File | Read when |
|---|---|
| standards/golden-reference.md | starting any new stage or subject (the quality bar and the workflow) |
| standards/stage-limits.json | writing or checking science content (used by tools/pc_lint.mjs) |
| experience/mistakes.jsonl | before writing a brief or a QA checklist; append a line for every new mistake |
| experience/owner-feedback.md | always (standing rules) |
| research/source-index.json | before researching anything: objectives, families, blueprints, pictures already exist |
| components/visual-index.json | drawing a picture: reusable parameterised components in content/private/pc2/figs/camday_draw.py (`from camday_draw import *`; gallery and checks: `python3 tests/camday_draw_test.py`) |
| pc-fast/ (BRIEF, figs, QA, DUP) | writing Check Progress papers of Stages 1-5 with the kit tools/pc_fast.py: 4 papers per author, then blind QA, then one repeats reader per stage and subject |
| pc-fast/print-BRIEF, print-QA | writing papers to print (Stages 1–2) with the kit tools/pc_print.py: 5 papers per author, then one QA per 10 papers (solve, strict read, repeats); 2,300 CamDay drawings with art() |
| ../../content/authoring/eou/ (BRIEF.md, BRIEF-units.md, QA-units.md) | End of Unit Tests: BRIEF.md for Maths 3–9 (figures drawn by the page), BRIEF-units.md for Maths 1–2 and Science 1–6 (kit tools/pc_print.py `UnitTest`, one script per unit), QA-units.md for the blind QA; `pages.py <unit>` prints a paper and its key to /tmp/eou; then `tools/eou_flag.py`, `tests/eou_check.py`, `tests/e2e_eou.py` |
| tools/young_apply.py (docstring) | rewriting one-tap questions of Stages 1–2: one JSON line per question, `--check` first; it refuses copies, two right answers and words above the stage, writes the Unit Test keys to the private folder; then `python3 tests/e2e_tap_fit.py <course>` (phone) |
| standards/family-law.md | touching sign-up, permissions, AI calls, payments, letters or the policy pages; also: releasing, restoring a backup, an incident |
| standards/checkpoint.md | anything of the Checkpoint page and its 70 papers (Stage 6 and Stage 9): frame, ids, tools, how a paper is changed |
| standards/esl.md | writing or checking anything of ESL (what a question must do, stages, tests, marking, tools); state of the work: progress/esl.md |
| progress/stage-1-6-tests.md | Practice, Unit Tests and End of Unit Tests of Stages 1–6: what exists, where, what is not done |
| progress/project-status.json | to know where work stands; `npm run report:progress` prints counts |

Commands: `npm run audit -- <prefix>` (check.cjs + lint for a stage, one line per paper), `npm run audit:visuals <ids>`, `npm run audit:duplicates <prefix>`, `npm run audit:regression`, `npm run report:progress`.

Private material (answer keys, briefs, plans, reviews) stays in content/private/pc2 (git-ignored; backed up by its backup.sh). Nothing in this folder may contain answer keys.
