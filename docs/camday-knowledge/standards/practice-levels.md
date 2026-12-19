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

Inventory and per-lesson work table: `python3 tools/align_inventory.py` → content/private/align/worktable.md.
