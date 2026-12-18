# Camday

Follow the rules in AGENTS.md:

@AGENTS.md

## Content work (Progress Check papers, practice, worksheets)

Start with `docs/camday-knowledge/README.md`, then read only the files the task needs. Standing owner rules: `docs/camday-knowledge/experience/owner-feedback.md`.

- **Stage 8 is the golden reference and read only.** Copy its method (`standards/golden-reference.md`), never its questions. Order: Stage 7, 9, 6, 5, 4, 3, 2.
- **At most 3 agents at once:** an academic author (writes a batch of papers in one session), an independent QA agent (one combined review per paper: solve, stage check, W/M/S simulation on the real marker, wrong and agreeing answers), and an engineering agent only when the platform must change. No agent per paper, no agent for reports or for anything a script checks. Give each agent only its files.
- **Scripts before agents:** `npm run audit -- <prefix>` (structure, keys, levels, stage words, marking bugs, shared settings) and `npm run audit:visuals <ids>` must pass before QA reads a paper.
- **Contexts:** use the blueprint's context per question; claim any new one in the context registry before using it.
- **Every mistake:** find the root cause, fix it, search for the same mistake elsewhere, then add a check or test and a line in `experience/mistakes.jsonl`. A note alone is not enough when code can check it.
- **Incremental:** fix only failing questions; re-check only what changed (plus a regression run when shared code changes).
- **Report** after a batch in the short table from owner-feedback.md; update `progress/project-status.json`.
