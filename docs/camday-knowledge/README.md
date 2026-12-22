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
| progress/project-status.json | to know where work stands; `npm run report:progress` prints counts |

Commands: `npm run audit -- <prefix>` (check.cjs + lint for a stage, one line per paper), `npm run audit:visuals <ids>`, `npm run audit:duplicates <prefix>`, `npm run audit:regression`, `npm run report:progress`.

Private material (answer keys, briefs, plans, reviews) stays in content/private/pc2 (git-ignored; backed up by its backup.sh). Nothing in this folder may contain answer keys.
