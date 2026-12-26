# Camday

Follow the rules in AGENTS.md:

@AGENTS.md

## Content work (Progress Check papers, practice, worksheets)

Start with `docs/camday-knowledge/README.md`, then read only the files the task needs. Standing owner rules: `docs/camday-knowledge/experience/owner-feedback.md`.

- **Stage 8 is the golden reference and read only.** Copy its method (`standards/golden-reference.md`), never its questions. Order: Stage 7, 9, 6, 5, 4, 3, 2, 1.
- **Frame per stage (real test frame):** Stages 7–9 50 marks; Stages 5–6 40 marks (Maths 45 min, Science 35 min); Stages 3–4 30 marks (Maths 40 min, Science 30 min). Stages 1–2 (owner 22 Dec): papers to print with a separate answer key, 10 per subject and stage, no exam room.
- **Scope:** Mathematics and Science Stages 1–7 and 9 (Stage 1 added by the owner on 22 Dec 2026), and ESL Stages 1–9 (added on 22 Dec 2026: read `docs/camday-knowledge/standards/esl.md` first). No video edits.
- **Six agent roles, at most 8 agents at once (6 until 22 Dec 2026):** 1 Curriculum & question research (objectives, families, blueprints with a context per question; reuse research first), 2 Maths author, 3 Science author (each writes one set = Paper 1 + 2 per session), 4 Visual & interactive designer (reusable parameterised drawings, library registration, picture checks), 5 Diversity & assessment auditor (190 pairs per 20-paper set, script first, semantic judgement for the rest), 6 Independent academic & final QA (one combined review per paper). No agent per paper, no agent for reports or for anything a script checks. Give each agent only its files; a fresh session per batch is cheaper than resuming a long one.
- **Reuse First, Improve Before Replace, Create When Necessary:** start from the live paper (content/private/pc2/v1/<id>.json) and mark each question KEEP/IMPROVE/EXTEND/ADD VISUAL/MERGE/REPLACE/CREATE NEW in the meta (`origin`, `from`).
- **Save Immediately:** every new picture enters the visual library (web/library/qfigs) as soon as its paper is imported (`python3 tools/build_qfigs.py <course>`; status draft until the stage is approved). `npm run audit` prints a LIBRARY line for any picture not yet registered; a paper is not done while one shows.
- **Scripts before agents:** `npm run audit -- <prefix>` (structure, keys, levels, stage words, marking bugs, shared settings) and `npm run audit:visuals <ids>` must pass before QA reads a paper.
- **Contexts:** use the blueprint's context per question; claim any new one in the context registry before using it.
- **Every mistake:** find the root cause, fix it, search for the same mistake elsewhere, then add a check or test and a line in `experience/mistakes.jsonl`. A note alone is not enough when code can check it.
- **Incremental:** fix only failing questions; re-check only what changed (plus a regression run when shared code changes).
- **Report** after a batch in the short table from owner-feedback.md; update `progress/project-status.json`.
