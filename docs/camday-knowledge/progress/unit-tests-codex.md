# Unit Test A/B upgrade: Codex work plan (CD-UT-01)

Branch: `mv-codex-unit-tests`, created by Claude from `staging`. Codex commits here. Claude reads this branch after
each check-in and integrates the tests into `staging`.

## Scope and order

These units have every lesson aligned (10/15/10/3, QA'd). Work through them in this order, one unit per commit:

1. Maths 7: stage17-unit01 … unit12
2. Maths 8: stage18-unit01 … unit11
3. Science 7: stage7-unit01 … unit09
4. Science 8: stage8-unit01 … unit06, unit08
5. Science 9: stage9-unit01, unit02, unit04, unit06, unit08
6. Maths 9: stage19-unit04, then the Maths 9 units Codex aligns itself

New units are added here as Claude's batches finish. Claude is writing stage17-unit13/14, stage18-unit12/13,
stage7-unit10 and stage8-unit09 now; leave them until they are listed.

## What to change

Only the `tests` object (`A`, `B`, `pass`) of `web/content/<unit>.json`. Never change sections, Practice, video or anything
else in the file. Claude's agents keep changing Practice, and integration only copies `tests`.

For each unit:
- Each test item matches an objective of the unit and the Stage (see `docs/camday-knowledge` stage limits).
- **Out-of-stage items:** leave these as they are until the owner decides:
  - Maths 7 Unit 1 Aq07–08
  - Maths 7 Unit 7, division by a fraction
  - Maths 7 Unit 9, two-step nth terms
  - Science 7 Unit 4 Bq23, DNA
  - Science 7 Unit 6/9, conservation of mass
  - Science 7 Unit 7, density
  - Science 8 Unit 6, displacement
  - Science 9 Unit 8 Bq07/Bq22
- **No overlap with Practice:** no test item may repeat a Practice/Core question of the same unit, or reuse its numbers.
  Practice was rewritten to avoid the tests, so check both directions. `tests/align_qa_checks.test.mjs`
  (QA-B3A-TESTCOPY, QA-B3C-NUMCOPY) flags close copies.
- **A and B must be parallel.** Form B is the retake: the same objectives and level spread as A, with different questions.
- **Picture, level and marks:** pictures never give the answer away; `diff` matches the demand; `pts` matches the marking
  points.
- **Keep ids.** Keep each id for an item you improve. Give a new item a new id in the unit's pattern
  (`m7u01v3Aq26`, `s8u06v3Bq25`). Removing an item changes the server keys, so list it.

## Answer keys (important)

Test items in `web/content` carry **no answers**. The keys live on the server, outside git, and are on neither Claude's
nor Codex's machine. So:
- Do not put answer, accept, expr, rubric or model fields in a test item. `tools/tests_ab.py check` refuses them.
- For each unit, write the key for every new or changed item in a separate file **outside the repo** (or in the handoff
  file as a short table, if the answers are not secret test keys, for example worked values only). The owner adds
  the keys server-side before the tests go live.
- Until the keys are added, a changed item would be marked against the old key. So integration into staging happens
  unit by unit, only once its keys are ready. Claude will report to the owner which units are waiting for keys.

## Hand-over

1. After each unit, run `python3 tools/tests_ab.py export <unit> /tmp/<unit>.json`, then
   `python3 tools/tests_ab.py check /tmp/<unit>.json`, and commit the unit file on this branch with the message
   `Unit Test A/B: <unit> (CD-UT-xx)`.
2. In the handoff file (`mv-codex-handoff`), list per unit: items changed, items new, items removed, out-of-stage items
   left, and whether the keys are ready.
3. Claude integrates with `python3 tools/tests_ab.py apply <patch.json>`. That command only replaces `tests.A/B/pass`
   and asserts nothing else in the file changed. Claude runs the Unit Test e2e checks, then commits to staging.

## Never

Check Progress papers, videos, experiments, learner data, Supabase functions, production deploys, or answer keys in git.
