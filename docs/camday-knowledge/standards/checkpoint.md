# Checkpoint (Stage 6 and Stage 9)

A page of its own in the top menu, for everybody; in the side list only for learners of Stage 6 and Stage 9 (owner, 28 Dec 2026). It is **not** Progress Check: other papers, other list, other history. It uses the same exam room, marker, result page and print (`web/app.js`, `viewPc(stage, cp)`, `isCp`, `cpWhat`).

| | Mathematics | Science | English as a Second Language |
|---|---|---|---|
| Papers of a set | 1 (no calculator), 2 (calculator) | 1, 2 | 1 Reading and Usage, 2 Listening, 3 Writing |
| Stage 6: minutes, marks | 45 · 40 | 35 · 40 | 35 · 34, 25 · 20, 35 · 35 |
| Stage 9: minutes, marks | 60 · 50 | 45 · 50 | 45 · 42, 35 · 25, 40 · 35 |

Ten sets: A–E for each Stage, 70 papers. Sets A and B are free, C–E belong to the course of that subject. **All papers were written anew by Codex and brought into the exam room here on 29 Dec 2026:** Mathematics Stage 9 is V3 (ten papers, from the frame of 16 real papers of 2023–2026), the other sixty are V4 (inference, contradictory data, faults of an investigation, hidden conditions, longer writing). 1,418 numbered questions (1,483 when every gap of a text counts), 260 pictures, 145 recordings. No set is fixed for ever any more: a question that is unclear, unfair or beyond the Stage is repaired at once, the number and the marks of the questions stay.

## Where things are
- Ids `cp6-mat-a-p1` … `cp9-esl-e-p3`. Table `public.pc_papers`: column `stage` 16 or 19 (a shelf of its own, so the lists of Progress Check never show them), `body.stage` 6 or 9, level `hard`. The public list with minutes and marks: `web/content/cp-papers.json`.
- Private, git-ignored (`content/private/cp/`): sources, scripts `py/<id>.py` (Mathematics, Science), texts `txt/<id>.paper.txt`, bodies with keys `body/`, briefs `BRIEF.md` and `BRIEF-V4.md`, `ENGLISH.md` and `ENGLISH-V4.md`, `QA.md` and `QA-V4.md`, the originals of Codex `v4/src/`, the papers before them `old-v2/`, notes of every change of content `notes/`, reports of the second reader `qa/`.
- Pictures are named after the version of the paper (`v3-q4.svg`, `v4-q4.svg`), recordings too (`v4-1.mp3`): a browser keeps the old file, so new questions under an old id need new names, and the old files leave git (`tests/checkpoint.test.mjs`).
- In git: pictures and recordings `web/media/papers/cp…/`, the tools, the tests, three fixtures. Never a key, a script of a recording or a model answer.

## How a paper is made or changed
1. Mathematics, Science: change `py/<id>.py` and run it (kit `tools/cp_kit.py` on `tools/pc_fast.py`). English: change `txt/<id>.paper.txt`.
2. `node tools/cp_build.mjs <id>` checks keys, learner answers, the mark scheme and the public copy. `node tools/pc_lint.mjs cp6-mat` looks for faults of patterns. `--sheet <id>` prints the paper without keys, `--mark <answers.json> <id>` marks a second reader's answers.
3. Listening: `python3 tools/pc_rec.py plan|cut|build content/private/cp/txt/<id>.paper.txt`; only changed lines are recorded again.
4. Pictures into the library: `python3 tools/build_qfigs.py …`. Counts on the pages: `python3 tools/build_stats.py`.
5. Load the bodies into `pc_papers`: `python3 tools/xfer/pack.py <folder> <out> <name> <id> …` cuts the JSON text of a group of papers (say all ten of a subject) into pieces under 62 KB, plain text, one for each call; `tools/xfer/load.ts` in the stub functions puts them together and writes the rows; compare `md5(body::text)`, then the page goes out.
6. On a phone: `content/private/cp/qa/phone.py 360 <id> …` (cut-off tables, pictures, small numbers), `tools/pc_render_check.py` for one Stage at a time (print pages; a listening paper has none), `content/private/cp/qa/slow.mjs` (patterns that take long on odd input).
Tests: `tests/checkpoint.test.mjs`, `tests/e2e_checkpoint.py` (fixtures only).

## Rules that were learnt
- A choice of A, B, C exists only here (`type mcq`, ids `cp…`); Progress Check refuses it.
- What the screen cannot mark (draw, construct, shade) is asked by what decides it: a point, a direction, a height, a reason. The drawing of the answer comes with the mark scheme (`solsvg`), after the paper is handed in.
- One recording can serve several questions, so in a Listening paper every question counts as heard: no PDF, no printed mark scheme.
- The second reader sits each paper before opening its key and repairs at once. Then he marks at least 300 answers of his own, for every part also: the sentence of the question copied, the right number with the wrong decision, the answer with its label, its unit or its working behind it (SECOND-READER-01). They stay as cases in the script.
- `mcq(m, prompt, options, right)` in the kit is only for "Circle …" and "Tick one …" of the original.
- `work(…, via=[…])`: the last value before rounding stands in the list, too (ONE-LINE-01). The answer box of `work` reads a number with its sign, in figures or in words, and halves, thirds, hundreds; where "more" or "less" counts, ask in a gap.
- An explanation: `say`, or `tell` when a point can be earned in several ways. The scripts of Science end with `soft(P)` and `deny(P)` (`py/sci6_end.py` is both; `py/sci9_deny.py`).
- Writing (Paper 3): `skip:` says how the sentences of the task begin; what a learner types above his own text from the task is taken off once, before the points are looked for. A call of the server has about 2 s of processor time: time a changed paper with `content/private/cp/qa/p3mark.mjs <id> model|off|mix|task` (0.7 s is usual).
- Kit and marker changed while authors worked: after any change of `tools/pc_fast.py`, `tools/cp_kit.py` or `shared/grade-core.js` run every script once more and read the mismatches.
- `look` shows the drawings of the mark scheme, too: a blind reader uses the pictures in `web/media/papers/<id>/`.
