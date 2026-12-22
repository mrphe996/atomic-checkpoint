# Golden reference: Progress Check Stage 8 (approved by the owner, 18 Dec 2026)

Stage 8 Maths (20 papers) and Science (20 papers) are the standard for every other stage. They are READ ONLY: never rewrite, re-render or re-review them. Reuse the method, not the questions: no copying a Stage 8 question structure into another stage with new numbers.

## What made the quality
- **Curriculum first.** Objectives per stage (research/source-index.json) with an explicit "not this stage" list. Every question has objective codes in its meta file.
- **Blueprint before writing.** 20 papers per subject-stage: sets A–E Standard, F–J Advanced, Paper 1 and 2. Each question has a family, strand, marks, level and its own context; avoidContexts per paper. Families are used at most twice per stage.
- **Levels by marks.** Standard 12/20/13/5, Advanced 5/12/20/13 (±2). Labels are honest: one fact = L1, one taught idea applied = L2. 50 marks, 45 min (Science) or 60 min (Maths).
- **Thinking, not recall.** Most parts need a decision, a calculation from given data, an error to find, a claim to judge, or two topics joined. Few 1-mark recall/reading marks (≤5 on Advanced). No method hints in the stem. No A/B/C/D choices.
- **Science as doing science.** Real set-ups, tables, graphs, anomalies, variables, evaluating claims and methods, unfamiliar situations. Experiments must behave as described.
- **Maths reasoning.** Show-working parts with method marks, reverse problems, error analysis, always/sometimes/never, graphs to plot, tables to complete.
- **Pictures.** Clean 2D SVG in the Camday palette, Lexend, drawn by a per-paper figs script, opened as PNG and checked: no overlap, no answer given away (labels, colours, alt text). About 60–75% of questions have a picture or data table. Every new drawing goes into the library (build_qfigs).
- **Marking.** Keys never reach the browser. Each explain part has points that accept every honest wording (no apostrophes, number words, decimals) and block the opposite verdict; balanced answers still score; one phrase earns one point. Mark scheme gives model, reason and the common mistake.
- **Measured difficulty.** A QA pass sits the paper as Weak, Middle and Strong learners on the real marker. Targets: Standard W15–22 / M28–35 / S42–48; Advanced W8–15 / M20–28 / S36–45. First drafts always came out too easy, so write hard from the start.
- **Checks.** check.cjs (50 marks, keys 50/50, nonsense 0, meta, levels, minutes), pc_lint (stage words, marking bugs, shared settings), pc_diversity, pc_render_check (screen and print), md5 match after loading.

## Workflow that should have been used (and now is)
1. Lead: blueprint with contexts per question (already done for Stage 7 and 9). Generate briefs from the blueprint.
2. Agent 1 (author): writes a batch of papers in one session, claims each new context in the registry, runs `npm run audit -- <prefix>` before handing in.
3. Scripts: `npm run audit -- <prefix>` and the render check. Only what passes goes to QA.
4. Agent 3 (QA, independent): one combined review per paper (solve every part, check science/maths, stage, simulate W/M/S on the real marker, try wrong and agreeing answers). Findings only, with exact fixes.
5. Agent 1 fixes only what QA lists. No re-review unless a question was replaced.
6. One whole-set read at the end of a subject-stage for shared settings the script misses.
7. Lead: import, build_qfigs, commit, load to staging (recipe below), verify md5, report in the short table.
Agent 2 (engineering) only when the platform needs a change (renderer, marker, components).

## Loading to staging (recipe)
Per paper (22 Dec, six Stage 6 papers loaded this way): `node tools/import-paper.mjs <paper.txt>`, `python3 tools/build_qfigs.py <course>`,
`npm run audit:visuals <ids>`; copy `web/content/demo/papers/<id>.json` to `content/private/pc2/load/`; redeploy an existing
loader stub (`pc-load`, `pc-load-s8-N`; never make new functions) with `load/index.ts` and the paper as `p.json` passed by file
reference (`sha256:<hash>:<absolute path>`, so nobody retypes the paper); trigger with `net.http_post` and read the row in a
SECOND SQL call (pg_net sends after the first call commits, so a sleep in the same call shows the old row); compare
`md5(body::text)` with `helpers/jsonbmd5.py`; redeploy the stub; then commit pictures, `pc-papers.json` and the library.
Upsert to public.pc_papers through a temporary edge function: plain JSON files by reference (≤64 KB per call; split a larger paper's items into two halves and append the second half once), a new function name per batch, trigger with net.http_post, check net._http_response, compare md5(body::text) with helpers/jsonbmd5.py, then redeploy each loader as a 410 stub.
