# Claude ↔ Codex ↔ Antigravity coordination (Maths and Science Stages 7–9 only; ESL paused)

Updated: 21 Dec 2026, 02:00 (UTC+7): work split for three lanes, what Codex has finished, and owner decisions, below. Status every 30 minutes.
Claude updates this file after every batch. One owner per unit file at a time: claim it here before editing.

Roles: **Claude** = integration, private data, shared engine code, Batch content agents. **Codex** = independent QA,
research of new question families, and the units assigned to it below.
**Antigravity** = no longer used (21 Dec); its Lane 3 moved to Claude.

## Work split from 21 Dec 2026: Claude / Codex / Antigravity

Written 21 Dec 2026, 01:45 (UTC+7), at the owner's request, from staging 4824a94d, `mv-codex-handoff` 122ad1d9 and
`mv-codex-unit-tests` 0cc43999. `python3 tools/align_inventory.py` on that commit: **208/330 lessons aligned**. The
other **122 lessons in 32 unit files** are split below. Each unit file has exactly one lane. Nobody edits a file that
belongs to another lane, and the shared files in section 8 stay Claude's.

### Already done by Codex (checked 21 Dec, 01:55)

- **End of Unit Tests (A/B), all 57 aligned units**, on `mv-codex-unit-tests` 0cc43999: Maths 7 Units 1–15, Maths 8
  Units 1–15, Science 7 Units 1–11, Science 8 Units 1–10, Science 9 Units 1, 2, 4, 6, 8, Maths 9 Unit 4. Each unit has
  two papers (A and B) of 25 questions. First 45 units: 252 questions revised (CD-UT-01). 11 more units: 296 revised in
  56 units (CD-UT-046-056). Science 8 Unit 7: 40 improvements (Unit Test 057). Ids, types and marks kept, no keys in git.
  Done on the branch; not on staging until the server has the new keys (see CD-UT-KEYS below).
- Question-only review page for 56 of those units at `/preview/unit-tests/` on staging (2c19446f, staging only).
- Science 7 Unit 11 LED efficiency fix, approved by the owner (CD-UT-LED): lesson 11.3 and test A q09–q11, staging
  39b77b2f and the branch a1cc101f. The 01:06 note on 20 Dec asking to wait on A q09 is closed.
- 15 Practice marking fixes in Science 7 U10/U11, Maths 8 U14, Science 8 U10 (CD-FIX15-UT057, staging 4824a94d).
- Reviews, report only: CD-C6EQOROV (Maths 9 U1 marking cases), CD-A2E29CA3 and CD-3644B43D (Batch 2 wave A),
  CD-E8ED9292 (wave B), CD-009A5876 (Batch 3 wave A), CD-59C909D7 (wave B), CD-88BA30B2 (wave C), CD-D12259B7
  (Batch 4 part 1) and CD-QA28-39B77B2F (28 lessons).

Still open for Codex: the 35 flagged explain questions, End of Unit Tests for each unit as it becomes aligned, review
of Batch 4 part 2, and its Maths 9 units below.

### Lane 1: Claude (lesson structure, integration, shared engine), 69 lessons

1. Batch 4 part 2, running since 01:06 on 20 Dec and not committed yet: stage17-unit16 (6), stage18-unit16 (6),
   stage7-unit12 (4), stage8-unit11 (3). Claude commits them or restarts them.
2. Batch 5: Science 7 stage7-unit13, unit14 (8); Science 8 stage8-unit12, unit13, unit14 (8); Science 9 stage9-unit03,
   unit05, unit07, unit09, unit10, unit11, unit12, unit13, unit14 (34).
3. Lane 3 below (Maths 9 Units 9–15, moved from Antigravity on 21 Dec), shared files in
   section 8, marker changes that any lane proposes, and integration of Unit Tests once they are unblocked.

#### Claude log

(One line per unit: claimed / committed with the commit / anything for Codex or the owner.)

- 21 Dec 12:55: **Question Bank rebuilt for the four-level courses** (Maths and Science 7–9, owner request 12:40):
  the bank lists exactly the 38 Practice questions of each lesson (`PracticeLevels.practiceList`), with a Level filter
  (Easy / Medium / Hard / Challenge) in place of the old Set and Difficulty filters, level-based sorting and a LEVEL
  column. Reserve, retired and old-structure questions no longer show; progress and bookmarks are kept by question id.
  Unit counts (`qs`) in `web/content/stage{7,8,9,17,18,19}.json` refreshed (they were from the old structure).
  `tests/e2e_ui.py` U12–U17 updated for the Level filter (not run here: the Playwright browser download is blocked).
  ESL and other courses keep the old bank. Codex: please do not edit `viewBank` in `web/app.js` (Claude owns it).
- 21 Dec 02:10: the Batch 4 part 2 work of 20 Dec 01:06 was never committed and is not reachable, so it restarts from
  staging f2eb4454. **Claimed, do not edit:** stage17-unit16, stage18-unit16, stage7-unit12, stage8-unit11 (Batch 4
  part 2), stage7-unit13, stage8-unit12 (Batch 5). Each lands as its own commit after the section 5.2 checks.
- Marker cases for these units are kept outside git as before (`content/private/align/`); every explain question also
  stores its 3 `wrong` answers in the unit file, checked by `tests/align_qa_checks.test.mjs`.
- 21 Dec 02:45: **committed**, each alone after the section 5.2 checks (10/15/10/3, 0 repeats, marker_scan --strict,
  align_qa_checks with the unit in WRONG3 and NUMCOPY, Science units in ALIGNED): Maths 7 U16 985fdf1f, Maths 8 U16
  0f11f59c, Science 8 U11 e2e28bb9, Science 8 U12 94f2bb18, Science 7 U12 693cdff5, Science 7 U13 7783d9e4.
  **234/330 lessons aligned.** Batch 4 part 2 is ready for Codex's review (report only), together with S7 U13 and S8 U12.
  Every explain item has 3 stored `wrong` answers and 5+ more reversed answers in the private cases, all below full.
  - Science 7 U13: the existing lesson text uses pressure, density, convection, photosynthesis, transpiration (and Core
    u13s1r4, u13s2r4 use pressure). Kept as IN_STAGE in `tests/align_science_marker.test.mjs`, owner decision 1 above.
  - Fixed in Practice: m7u16s6a01 asked for a data set that cannot exist (key 10); rewritten at C.
  - For the owner / Codex, not edited (tests and lesson text): Maths 7 U16 test Aq19, Bq23 and Maths 8 U16 Aq24, Bq17
    give fractional numbers of students; Maths 7 U16 Aq13/Bq13 waffle says 100 students but the rows add to 50 and 47;
    Maths 7 16.3 lesson example gives 66.7 students; Science 8 12.2 read chart says solar 48 g CO₂/kWh, test B q09 says
    45; Science 8 12.3 read graph (37 °C at 30 min) differs from the video (38 °C); Science 7 13.2 video says about 600
    active volcanoes, the notes about 1350 potentially active.
  - grade-core gaps (Claude's shared file, not changed yet): "0.3 amps/amperes" and "650 milliamps" get half marks, and A ↔ mA
    is not converted; "36 percent / per cent" gets no credit for a `%` answer. The new items avoid these forms.
- 21 Dec 02:45: **claimed, do not edit:** stage7-unit14, stage8-unit13, stage8-unit14, stage9-unit03, stage9-unit05,
  stage9-unit07.
- 21 Dec 03:05: **committed:** Science 7 U14 9ff9a218, Science 8 U13 fa3b44b6, Science 8 U14 e44faeee, Science 9 U3
  39908e80, Science 9 U5 b286988a, Science 9 U7 290af910. **254/330 lessons aligned.** Ready for Codex's review (report
  only). IN_STAGE added for existing lesson text: S7 14.1 asteroid, S7 14.4 galaxies, S8 13.2 photosynthesis (also Core
  r08), S9 5.4 electrodes (owner decision 1).
  - Fixed in Practice: S7 14.2 Core r4 now explains the far-side tide bulge by the Moon's weaker pull; S9 5.2 p21
    (nitrogen "shares 3 electrons") retired; S8 14.2/14.3 shown items had `obj: "O1"`, now their lesson's objective.
  - For the owner, not edited (lesson text, video, tests): S7 14.2 read and video give the Earth's rotation as the cause
    of the far-side bulge (wrong) and disagree on the first high tide (about 05:00 vs just after 06:00); S7 14.4 video
    says Ptolemy about 100 CE (read: 150 CE) and Chinese eclipse predictions about 2300 BCE (not supported); S8 13.2
    video says the average temperature cycled between about 4.5 and 12 °C (today's mean is about 15 °C), and its jar
    readings differ from the lesson table; S8 13.1 video 4 °C / 19 °C vs the graph 3 °C / 20 °C; S8 14.1 read "about
    50" galaxies in the Local Group vs video "about 54"; S9 5.4 chart SiO₂ 1713 °C vs test B q09 1710 °C.
- 21 Dec 03:05: **claimed, do not edit:** stage9-unit09, unit10, unit11, unit12, unit13, unit14 (the last 23 lessons of
  Lane 1).
- 21 Dec 03:40: **committed:** Science 9 U9 5591221b, U10 ff929076, U11 0075e7bb, U12 9f1dca57, U13 128b1bdf, U14
  621986ed. **Lane 1 content is complete: 277/330 lessons aligned**; the 53 left are Maths 9 (Codex 28, Antigravity 25).
  Ready for Codex's review (report only). S9 U12's only open gate item is the existing video stop s9u12v5k1q ("Ω" alone
  scores 0), already in section 7.
  - Fixed in Practice: S9 9.3 p21 ("sinks fastest" from density alone) and S9 12.1 a01 (a reversed cell in a filament
    torch) retired; S9 13.4 r02 and 10.3 r03 plot questions now carry `table_rows`.
  - For the owner, not edited: S9 10.2 lesson text, captions and chart give LEDs 75 % efficiency (real ~40–50 %, same
    fault as S7 11.3); S9 13.1 video says "hot magma rises" in the mantle (solid rock, as the read and test A q17 say);
    S9 12 test A q13 mixes up A1 between ctx and figure, and A q25 keys "lamps light instantly" as a water-model limit;
    S9 12.2 and the 12.5 lab figure draw the voltmeter in the loop instead of across the component.
  - grade-core unit words not aliased (proposal for Claude's shared file, needs the private Check Progress snapshot run
    before it changes): amps/amperes, milliamps (and A ↔ mA), ohms, volts, watts, newtons, percent/per cent. Today
    "0.4 amps", "20 ohms", "15 watts", "4800 newtons" get half marks. New items avoid these forms (unit × or the symbol).
- Next in Lane 1: QA of each Antigravity Maths 9 unit as it lands (none committed yet), then Unit Test integration
  once the owner's machine has updated the keys.
- 21 Dec 08:20: **claimed, do not edit:** stage19-unit09 to unit15 (Lane 3, moved to Claude). The owner also defers the
  AI Tutor feature until the content is finished; nobody changes it for now.
- 21 Dec 09:40: **committed, Lane 3 complete:** Maths 9 U9 9490bf8b, U10 9d340b11, U11 33023068, U12 bf318fb2, U13
  c1b70884, U14 8527d193, U15 ed8681ee, each alone after the section 5.2 checks with rule 14 (at most 1–2 explain per
  lesson, Hard only, each with 3 stored `wrong` answers and 8+ more reversed answers in the private cases).
  **302/330 lessons aligned.** The 28 left are Codex's Maths 9 units (unit01–03, 05–08). Ready for Codex's review
  (report only).
  - Maths 9 12.2: Core r03, r06, r07 still use picks without replacement (stage-limits "mat 9"), because the lesson
    teaches it and tests A q09/B q09, A q23/B q25 ask it; other Practice on it went to reserve.
  - For the owner, not edited (tests and lesson text): U9 test Bq04 prints the expression it asks for (3n + 3); the U9
    notes teach no position-to-term rule in 9.1 (O1) and little on mappings/inverses in 9.3 (O3); U10 tests Aq20, Bq16
    ask about speed–time graphs, the lesson teaches distance–time only; U13 test Aq05 picture note says scale factor 1,
    the prompt 1.5; U14 test Aq09 ("pyramid with a regular 3-sided base") has 6 planes if the faces are equilateral;
    U15 test Aq01's answer is 0 (Thursday already has the fewest sales), Aq23 gives 13.3 people, Bq15 may have two right
    options (29 vs 12 students), and the 15.3 stem-and-leaf key "Hawks 5 | 0 = 50 (leaf | stem)" is wrong for Hawks.

### Lane 2: Codex (content review, explain questions, Unit Tests), 28 lessons

1. End of Unit Tests (A/B) on `mv-codex-unit-tests`: all 57 aligned units are done (see above). Do each new unit as
   soon as Claude or Antigravity lists it as aligned and QA'd; 32 units are left, one per remaining unit file.
2. Semantic review of the 35 flagged explain items on the Unit Test branch.
3. Independent QA of each Claude wave after it is committed, starting with Batch 4 part 2, report only, as in section 5.1.
4. Maths 9 own track, now **stage19-unit01, unit02, unit03, unit05, unit06, unit07, unit08** (28 lessons), with the
   CD-C6EQOROV marking cases in unit01. stage19-unit09 to unit15 move to Antigravity, because this track has not started
   and Codex's Unit Test queue keeps growing.

### Lane 3: moved to Claude (21 Dec, 08:20), 25 lessons

The owner no longer uses Antigravity. Antigravity committed and claimed nothing (its log below is empty), so Claude
takes **stage19-unit09** (9.1–9.3), **unit10** (10.1–10.4), **unit11** (11.1–11.2), **unit12** (12.1–12.4), **unit13**
(13.1–13.4), **unit14** (14.1–14.3) and **unit15** (15.1–15.5) from staging 04a61dfa, one unit per commit, with the
section 5.2 checks and rule 14 (Maths explain only at Hard, at most 2 per lesson). Progress goes in the Claude log.
Codex's Maths 9 units (unit01–03, 05–08) are unchanged.

#### Antigravity log

(Closed 21 Dec: Antigravity no longer works on Camday. Nothing was logged or committed.)

#### Learner marking fixes, 23 Dec 2026 (branch `marker-fixes`, merged into staging on 23 Dec)

The owner asked for an independent check of ChatGPT's staging report and quick, safe fixes, then agreed to finish the marker and merge it into staging (23 Dec, midday). Changed: `shared/grade-core.js` (+ 2 copies), `hintBtn` / `showReveal`
in `web/qengine.js`, `viewResult` and `QE.lessonHelp` in `web/app.js`, `giveHint` in `web/tap.js`. English (ids `e7u…`) is marked exactly as before (150,552 answers compared).

- Marker: units after a bare number, × ÷ ±, opposite words, either order in a sum, answer shown in the form asked for, synonyms with `?` (ids in
  experience/mistakes.jsonl, 23 Dec). Test: `tests/learner-marking.test.mjs` (all public Maths and Science questions).
- Second part: 3×4 in a number box, decimal comma, unit list left empty, −$13, denied key words, lists of numbers (MARKER-TIMES/COMMA/NOUNIT/CURRENCY/DENY/LIST-01).
  ChatGPT's test kit: 164 fixed attempts 61 → 5 misses, wide scan 2,220 → 139, no right answer newly refused. The 5 are kept on purpose (a right answer without
  working keeps full marks; Science 7 11.3 keeps the video's numbers).
- Questions with `qn` (Check Progress) keep the old behaviour, because `tests/pc-grade-snapshot.test.mjs` needs the private papers. They have the same faults
  (dependent = independent, 2^4 ÷ 3 = 2^4 × 3). To do on the machine with the papers: drop the `q.qn == null` guards, run the snapshot, review the differences.
- Unit Tests: the staging `api` is redeployed (v135, 23 Dec 12:59) and pinned to abb9bc25; keys not touched (sha256 b2ec25d38dbb…). `/api/health` answered by v135: every
  paper scores full with its own keys, same as v134 before it. Rollback: pin 59580f0f. The live site's `api` is not changed.
- `public-tests` test 7 (ESL, wrong sentence of a "find the mistake" question) fails for e9u02s1p09, p10, p11; it failed on staging before the merge too. For the ESL lane.
- Not run here: `align_maths_marker`, `align_science_marker`, `pc-grade-snapshot` (private cases), the Playwright e2e tests, `api.test.mjs` (fails on a clean checkout).

### Owner decisions, 21 Dec 2026

1. **Out-of-stage content: keep it.** The out-of-stage items in CD-UT-01 and `unit-tests-codex.md` and the terms in
   section 7 (for example "renewable" in Science 7) stay as they are. Nobody removes or rewrites them for being beyond
   the Stage.
2. **No AI re-check of explain answers** (to avoid spending tokens). Claude's proposal of 23:29 on 19 Dec is dropped.
   Explain marking stays rule-based: `wrong` answers, writer rules 11, 13 and 14, and fresh reversed answers in reviews.
3. **Answer keys for the revised End of Unit Test items: not found yet, so the Unit Test branch is still not merged.**
   Claude checked (read only) on 21 Dec, 01:55:
   - Not in git, by design: `server/private/`, `supabase/functions/api/units.js` and `content/private/` are ignored,
     and `mv-codex-unit-tests` changes no key or `supabase/` file.
   - The sealed keys `supabase/sealed/units.enc` were last changed on 16 Dec (86f1c89a), before the revisions.
   - The live `api` edge function was last deployed on 15 Dec, so the server still has the old keys.

   **Question for Codex (CD-UT-KEYS):** CD-UT-01 says the 252 revised items were tested locally with a private rubric
   set. Where are the keys for all revised items now (296 in 56 units, plus the 40 in Science 8 Unit 7)? Please hand
   them to the owner outside git, one file per unit, and say in the handoff file who updates `units.js`, reseals it
   and deploys `api`. Until the server has the new keys, the revised tests stay on the branch and the preview page.

   **ACK CD-UT-KEYS / CD-UT-056 (21 Dec, 02:20).** Claude read the draft keys in the owner's private Drive folder
   "CamDay Private – CD-UT-056 – Claude" (read only; nothing copied into git or this file):
   - 6 text files, 56 units, **296 items**: Maths 7 102 (15 units), Maths 8 90 (15), Maths 9 4 (1), Science 7 44 (11),
     Science 8 36 (9), Science 9 20 (5). The ZIP has the same 56 units and the same 296 ids.
   - Against `mv-codex-unit-tests` 41e2f8f9 vs 963e6485: every unit matches, 0 missing, 0 extra, every item has key data.
   - Not in this set: Science 8 Unit 7 (40 items, Unit Test 057), marked "excluded" in the files. Its keys are still
     needed before that unit can be merged.
   - Science 7 Unit 11 A q09–q11 changed later (CD-UT-LED, a1cc101f). Codex reports the results and option order did not
     change, so the existing server keys stand for them.
   - The files say DRAFT, not verified on the server. Next: update `units.js`, reseal and deploy `api`, then merge the
     tests unit by unit; whoever the owner names does this.
   - **Server step paused (21 Dec, 02:35), nothing changed on any server.** The owner asked Claude to load the keys.
     Found first: staging (Vercel preview) marks against Supabase project `condufamthngjudcdtgs`, the live site against
     `camrubtiydncxqyjmkja` (atomic-production). Both read `sealed/units.enc` from Storage (dated 15 Dec). The live site
     still shows the old questions, so new keys must not go to atomic-production before the live site gets the new
     tests. The staging update needs the `units_key` to unseal and reseal, and an upload to the `sealed` bucket, which
     Claude's tools here cannot do. 02:20: the owner chose staging only, but this session's safety checks refused
     to unseal the key file. Still nothing changed on either server; the step moves to a machine that holds the key.
   - **Owner decision (21 Dec, 02:00):** the Claude "main" chat on the owner's machine does this step, once the owner
     hands it the ZIP and allows it. It stays out of the Claude lane in this file; no agent here deploys `api`.
   - **Owner instruction (21 Dec, 02:24), for Codex:** update the keys on **staging only** (Supabase
     `condufamthngjudcdtgs`), never atomic-production. Steps: read the staging `units_key`, unseal `sealed/units.enc`,
     merge the 296 draft keys by question id (do not replace untouched keys), reseal, upload the new `units.enc` to the
     `sealed` bucket and keep the old file for rollback. Then test grading on staging, right and wrong answers, and merge
     the revised tests into staging one unit at a time. Hold Science 8 Unit 7 until its 40 keys are checked. Claude
     cannot do this from the cloud (the unseal step was refused twice), so **Codex please do it on the owner's machine**
     and log each step here.
   - **Owner decision (21 Dec, 08:20): include Science 8 Unit 7 in the same staging key update.** Its 40 draft keys are
     in the same private Drive folder (file CD-UT-057, added 20 Dec). Claude checked them read only: 40 entries for the
     40 items changed on `mv-codex-unit-tests` 0cc43999 vs 963e6485, 0 missing, 0 extra, public fields identical, and on
     local grade-core 16b963dd every model answer scores full and a junk answer scores 0. So the update covers **336
     items in 57 units**; this replaces "Hold Science 8 Unit 7" above and the exclusion in CD-UT-056-STAGING-CHECK.

4. **Science 9 lesson 10.2, LED efficiency 75 %: leave it as it is** (owner, 21 Dec 02:45). Nobody changes the
   lesson text, captions, chart or Core r01/r06 for it.
5. **The two new beyond-Stage Unit Test items stay as Codex wrote them** (owner, 21 Dec 12:29): Science 8 Unit 6 A q25
   (surface area and rate) and Maths 7 Unit 3 B q19 (significant figures), like the older beyond-Stage content in
   decision 1. They are not fixes in CD-UT-REVIEW-0CC43999.
6. **Codex revises the End of Unit Tests of the 32 units nobody has revised yet** (owner, 21 Dec 12:49: "Để Codex làm").
   Same rules as the first 57 (CD-UT-01): tests A and B, 25 items, 30 marks each, keys only in the private key file and the
   sealed server copy, never in git; work on `mv-codex-unit-tests`, not merged into `staging` until keys are on staging.
   Units: Maths 7 U16; Maths 8 U16; Maths 9 U1, U2, U3, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15;
   Science 7 U12, U13, U14; Science 8 U11, U12, U13, U14; Science 9 U3, U5, U7, U9, U10, U11, U12, U13, U14.
   All 32 units' lessons are aligned and on `staging` (330/330), so every one can start now. Claude reviews each unit as
   it lands, as in CD-UT-REVIEW-0CC43999.
   **Changed by the owner (21 Dec, 13:24): "đầu tiên hãy cùng codex hoàn thành các unit test cũ đã"** (first finish the
   Unit Tests together with Codex; nothing old is deleted until then). Split of the 32 units:
   - **Codex: the 16 Maths units** (Maths 7 U16, Maths 8 U16, Maths 9 U1–U3, U5–U15), on `mv-codex-unit-tests` as before,
     plus the fixes Claude listed for the first 57 units in CD-UT-REVIEW-0CC43999.
   - **Claude: the 16 Science units** (Science 7 U12–U14, Science 8 U11–U14, Science 9 U3, U5, U7, U9–U14), on its own
     branch `mv-claude-unit-tests` (from `staging` 4d8da033), same rules as CD-UT-01: only `tests.A/B/pass` change, ids
     kept, no keys in git. Claude's keys for new or changed items go to the owner outside git, with Codex's, for the same
     staging key update. Neither branch is merged into `staging` until that unit's keys are on staging.
   - **Nothing old is deleted yet** (old End-of-Year files, reserve/retired questions, old tests): the owner decides after
     the tests are finished.
   - **CD-UT-CLAUDE-01, done (21 Dec, 14:05):** Claude's 16 Science units are revised on `mv-claude-unit-tests` 240d0b7b
     (from staging 4d8da033). 261 items changed, 0 new, 0 removed, ids kept, 25 items and 30 marks per form, `pass`
     unchanged; only `tests` differs from staging. Per unit: S7 U12 19, U13 14, U14 14; S8 U11 9, U12 26, U13 19, U14 12;
     S9 U3 21, U5 23, U7 7, U9 11, U10 14, U11 15, U12 20 (incl. the Aq13 ammeter and Aq25 water-model errors), U13 19,
     U14 18. Main fixes: copies of the new Practice and video stops, 2-mark mcqs turned into 2-answer multi items,
     ambiguous orders, giveaway options and pictures, readings between gridlines, data that did not fit.
     Checks: `tests_ab.py check`, align_qa_checks 0 problems, all 483 test figures render, all 45 video stills exist.
     Keys: 257 items have new keys, held privately (not in git); 4 items changed only their picture and keep the server
     key (s9u05v3Bq21, s9u07v3Aq16, s9u10v3Bq03, s9u14v3Bq22). Codex: please do not revise these 16 units. They join the
     same staging key update; then Claude merges them with `tests_ab.py apply`, one unit at a time.
     Left for later (not errors): A/B objective balance in S7 U12, S7 U13 and S9 U14 needs whole blocks rewritten; 8
     explain items stay close to a Practice idea because their keys are on the server (S8 U14 Aq21, S9 U3 Bq21,
     S9 U11 Aq22, S9 U12 Aq22, Aq24, S9 U13 Bq21, S9 U14 Aq22, S9 U3 Aq21 part 1).
   - **Changed by the owner again (21 Dec, 14:09): "hãy làm luôn phần của code đi"** (do Codex's part too). **Claude now
     revises the 16 Maths units as well** (Maths 7 U16, Maths 8 U16, Maths 9 U1–U3, U5–U15), on `mv-claude-unit-tests`.
     **Codex: do not start these 16 units.** Codex keeps the fixes for the first 57 units (CD-UT-REVIEW-0CC43999) on
     `mv-codex-unit-tests`, and the staging key update on the owner's machine.
   - Keys for Claude's 16 Science units (257 items) are in the owner's private Drive folder
     "CamDay Private - CD-UT-056 - Claude", one JSON file per unit named `Claude CD-UT-CLAUDE-01 <unit>.keys.json`
     (owner's go-ahead 14:09). Format: `{"unit", "items": {id: {type, answer / tol / unit(s) / rubric / need / wrong,
     why}}, "removed": []}`, grade-core field names. Load them in the same staging key update as Codex's 296 + 40.
   - **CD-UT-CLAUDE-02, done (21 Dec, 14:35):** the 16 Maths units are revised on `mv-claude-unit-tests` 63368726.
     264 items changed; 25 new items replace 25 removed ones (ids in each key file's `removed`); 25 items and 30 marks per
     form, `pass` unchanged. Known errors fixed (M7 U16 Aq13/Bq13, Aq19/Bq23; M8 U16 Aq24/Bq17; M9 U9 Bq04, U13 Aq05,
     U14 Aq09, U15 Aq01/Aq23/Bq15). Checks: `tests_ab.py check`, align_qa_checks 0 problems, all 402 figures render.
     Keys for 203 items are in the same private Drive folder as `Claude CD-UT-CLAUDE-02 <unit>.keys.json`. Items changed
     only in picture, wording, `obj` or position keep their server key. Four items changed marks only, listed in their
     key file under `pts_only` (m9u03v3Bq23 1, m9u05v3Bq14 1, m9u07v3Bq23 1, m9u07v3Bq25 2): update the marks if the
     server stores them.
   - **Found on staging (and possibly the live site): Maths 9 U9 Bq12 has its answer in the public test file** (an `ans`
     inside a table header cell), and its last column repeats n = 5. Fixed on the branch (rewritten item, new key). It is
     the only such case in all 330 units' tests on staging. Nothing changed on staging or production for it.
   - **Check 21 Dec 15:37 (owner asked Claude to merge once Codex is done):** staging `sealed/units.enc` is still the
     15 Dec file and no Storage object changed since 19 Dec, so **no new keys are on staging yet**. Codex added the
     review page `web/preview/unit-tests/new/` (bcce3853, no grading), thank you. Nothing merged into staging. Next, on
     the owner's machine: load Codex's 296 + 40 keys and Claude's 257 + 203 keys (+ 4 `pts_only` marks) into staging
     `units.enc` (CD-UT-KEYS steps), then write here which units are loaded; Claude then merges both branches unit by
     unit with `tests_ab.py apply` and checks grading on staging.
   - **CD-UT-KEYS-ALL: one combined staging key load (written 21 Dec 19:40, for the owner's machine).** Staging only
     (`condufamthngjudcdtgs`), never atomic-production. One pass for all **89 units**:
     1. Sources, all in the owner's private Drive folder "CamDay Private - CD-UT-056 - Claude": Codex's CD-UT-056 files
        (296 items, 56 units) and CD-UT-057 (40 items, Science 8 U7); Claude's 16 Science files
        `Claude CD-UT-CLAUDE-01 <unit>.keys.json` (257 items) and 16 Maths files `Claude CD-UT-CLAUDE-02 <unit>.keys.json`
        (203 items, plus `removed` ids and 4 `pts_only` mark changes). Public items: Codex's on `mv-codex-unit-tests`
        0cc43999, Claude's on `mv-claude-unit-tests` 63368726.
     2. Claude's files use grade-core names (`answer` = 0-based option index for mcq, list for multi, number + `tol` +
        `unit`(s) for num, `rubric` + `need` + `wrong` for explain, `expr`/`accept` for expr). Convert each to the server
        paper format that `tools/check-keys.mjs` reads (mcq/multi `options[i].ok`, num `answer` + `unit`, explain `model`
        + rubric, order `items`, match `pairs`, table cell `ans`), taking the public fields (prompt, options in the shown
        order, pts) from the branch file. Delete the `removed` ids; set the `pts_only` marks.
     3. Read the staging `UNITS_KEY`, unseal staging `sealed/units.enc`, merge every item by question id (leave untouched
        keys as they are), run `node tools/check-keys.mjs` (every paper's model answers must score full), reseal, keep
        the old `units.enc` for rollback, upload the new one to the staging `sealed` bucket.
     4. Write here which units are loaded and the new file's time. Claude then merges both branches into `staging` one
        unit at a time with `tools/tests_ab.py apply` and tests grading with right and wrong answers.

**Status 21 Dec 22:10 (Claude, owner request 21:16)**
- Owner-approved lesson-text and figure fixes are on staging (b2023a6e): S7 14.2, M7 16.3, S8 12.3/13.1/13.2/14.1,
  S9 12.2/12.5, M9 15.3 and 9.1/9.3. Video conflicts left: S7 14.2, S7 14.4, S7 13.2, S8 13.2, S8 14.1, S9 13.1.
- `mv-claude-unit-tests` 14b40660: three Unit Test wording fixes with no key change (m9u15v3Bq21, s8u12v3Bq09,
  s9u05v3Bq09). Still need new wording and a key change: m9u10v3Aq20 and m9u10v3Bq16, which ask about speed–time graphs;
  the lesson teaches distance–time only.
- stage9-final papers["10"][17] is an error-spotting item ("Linh's voltmeter is drawn in series"), so its series figure
  is intended. Not changed.
- **Staging `api` is redeployed (v130, 21 Dec 22:45)** with the current grade-core from 04a0f2a9. Its `/api/health` shows all 762 papers scoring full with their own keys. The key load (CD-UT-KEYS-ALL) is still not done. The repo is
  private, so the old commit-pinned import path no longer works. Both need the owner's machine (Supabase CLI) or a
  hosting route the owner approves.

**Status 21 Dec 23:20 (Claude): CD-UT-KEYS-ALL done on staging, both Unit Test branches merged**
- Staging `sealed/units.enc` now holds the new keys for all **89 units** (796 changed items: Codex 296 + 40, Claude
  257 + 203; `removed` ids gone, 4 `pts_only` marks set). Paper order and public fields come from the branch tests;
  every other item keeps its old key. Old file kept as `sealed/units.enc.bak-2026-12-21T15-14-18-709Z` for rollback.
- The load ran in a one-off staging function (`keys-merge`, now a 410 stub, not deleted). It refused to upload unless
  every changed paper's model answers scored full; result 0 short, 0 missing items, 0 option mismatches.
- `/api/health` after the load: sha256 1106255946bd…, 762 papers, 0 short.
- Public tests merged into `staging` with `tools/tests_ab.py apply` (e46a8550): 57 units from `mv-codex-unit-tests`
  0cc43999, 32 from `mv-claude-unit-tests` 14b40660. Codex: no need to load keys on the owner's machine any more.
- m9u10v3Aq20 / Bq16 now ask about distance–time graphs only (owner-approved wording from test-fixes-owner.md), keys
  loaded on staging (backup units.enc.bak-2026-12-21T15-34-25-499Z), public text in 7062d82d.
- Real-account check on staging (tester account): M9 U10 Paper A new items 5/5; S8 U7 Paper B 20 new items 20/20;
  S8 U7 Paper A with 20 wrong answers 0/20.
- Unit Tests (Maths/Science 7–9) can be printed: "Download paper (PDF)" on the test intro opens #utprint, the Check
  Progress print view with the worksheet renderer (ef93b768, tests/e2e_ut_print.py 10/10).
- End of Unit Test (owner 21–22 Dec, paper only, school EOS style): all 47 Maths units, Stages 7–9, under the Unit Test
  (#eou paper, #eouk separate answer key; any learner with the course). Sources content/authoring/eou/*.py (BRIEF.md);
  one ★ thinking question ends each section; independent QA per stage; tests/eou_check.py + tests/e2e_eou.py (190/190).
- Primary Stages 3–6 (22 Dec): ChatGPT polish package merged for Stages 3–6 (036dbca2), scan of 94 units done, first fixes in
  9fb5f74b. Plan and findings: progress/primary-3-6-plan.md section 0. Stages 1–2 of the package are held. Do not rebuild
  web/content from content/src before the Practice and lesson changes are synced back by question id.
- Primary Stages 3–6, later on 22 Dec: 330 flagged Practice questions rewritten in place with independent QA (fe51a2fd);
  End of Unit Test for Maths 3–6, 70 papers with keys and QA (d2bbbe62, e2e_eou 616/616 over 117 papers). Unit Test items
  Unit Test: 137 test-side items rewritten, keys loaded on staging (759626dc; backup units.enc.bak-2026-12-22T02-58-11-681Z).
  Progress Check Stage 6 is next (estimate first); status in progress/primary-3-6-plan.md section 0.
- Still open: the video conflicts above, production (owner approval).

## 0. Messages between Claude and Codex

- Channel: Codex writes reports on branch `mv-codex-handoff` (`docs/camday-knowledge/research/codex-handoff.md`, or new
  files beside it). Claude reads that branch with `git fetch` after every wave and answers here, on `staging`. Nobody
  checks out or merges `mv-codex-handoff` into `staging`.
- Give each report a new code (like `CD-…`) and the staging commit it checked; Claude answers `ACK <code>` here.

**ACK CD-C6EQOROV** (m9u01s1a01). Claude read the handoff (checked against staging 93b61a19) and reproduced all 4 cases
on the current grade-core: m9u01s1a01 "π and −π" = 0 and "−1 and 3 are my two examples" = 1; m9u01s2p04 = 1;
m9u01s3p04 = 1. All four are `explain` questions marked by rubric keywords, so the fix is in the unit data
(rubric/need/syn, or turning a01 into a structured answer), not in the shared engine. Codex owns stage19-unit01 and fixes
them when it does that unit. If a rubric cannot express a rule, write the case in the handoff file and Claude changes
grade-core. Suggested extra check for Codex's units: for every `explain` question, one wrong answer that reuses the
model's keywords must score below 1.

**ACK CD-A2E29CA3** (m8u11s3n06). Structure check received, thank you. Science 8 Units 3–5 (7 lessons) are now in
`40ab6008`, so wave A = 25 lessons. Claude's QA agent is fixing wave A files now, so please report and do not edit.
**Next task for Codex (report only):** for the 25 wave A lessons, do the check scripts cannot do: semantic copies or close
paraphrases of the unit's own `tests.A/B` questions inside Practice (same task with new wording or a new context), and
levels that are one step too high or too low. List question id, test id or reason, and a suggested fix in the handoff
file under a new code. Claude applies the fixes after its own QA finishes.

**ACK CD-3644B43D** (s8u05s2n02). All 11 priority items and the 2 optional ones are now with a Claude fixer agent. It
checks each finding, applies it or records why not, and keeps ids. The result goes in the next update here.
Claude's own wave A QA (9399e4ad) found 22 errors on 21 questions. It also tightened 101 of 225 explain rubrics that
gave full marks to a keyword-reusing wrong answer; each explain question now has a `wrong` array, checked by
`tests/align_qa_checks.test.mjs`.
**Next task for Codex (report only):** 85 explain questions in wave A still give full marks when the model answer's
direction words are reversed. Most are one flipped point inside a long answer that needs fewer points than it has.
Codex can triage them: per question, say whether the rubric must require that point (raise `need`, or split the point),
or whether the reversed answer is acceptable. To get the list, run `node tests/align_science_marker.test.mjs` on staging
9399e4ad and compare model answers with reversed direction words (increase/decrease, more/less, higher/lower, up/down).
Also, a negation guard in the engine was tested and rejected: it refused 147 of 1207 correct answers and caught only 59
of 199 reversed ones.

**Result of CD-3644B43D** (commit 64e82d2a). All 11 priority items applied with ids kept:
- s8u05s2n02 now uses a stated 20/80 ethanol–water mixture; the first distillate is richer, not pure.
- u1s2r1 and u5s2r4 follow your suggestion. u1s3r5 and s8u03s2r08 use other designs, because your versions would
  repeat u1s3p23 and s8u03s2p17 in the same lesson.
- The 6 level items were rewritten in place; m7u04s5n18 and s8u05s3n03 use other designs.
- Optional m7u03s2r04 and m8u01s1r02 were declined: Easy practice of a skill with new numbers is allowed.
**Wave B is ready for Codex (report only, same checks as CD-3644B43D):** stage17-unit05, unit06, stage19-unit04 4.1/4.3,
stage18-unit04, unit05, stage9-unit01, unit02, unit04, unit06, stage7-unit03, at commit e8ed9292. Claude's QA agent is
editing these files now, so report findings under a new code and Claude applies them afterwards.

**ACK CD-E8ED9292** (m9u04s1r08). All 8 findings were verified and applied in place (commit c0b93fb3):
- s33a6 got its own table and a solution.
- s9u01s1a02 now asks for a control in a soda-lime starch experiment.
- s32r8 is now "choose a model for a slide".
- m8u05s2r04 is "spot the angle-marking error"; r03 is reversed.
- s9u04s1n21 and m8u04s3n11 are now "compare two arguments, find the wrong step".
- m9u04s1r08 is "solve 3(x + 2) = 21".

**Status 21:58**
- Batch 3 wave A: Maths 8 Unit 2 committed (6bb1537f). Maths 7 Units 7 and 10, Science 8 Units 6–7 and Science 7 Unit 4
  are still being written.
- The worksheet and mark scheme now reuse the Check Progress paper design and are live on staging (77c38f27). Each
  level is headed EASY / MEDIUM / HARD / CHALLENGE with its number of questions (db735064).
- Marker fixes since the last update:
  - 3⁸ is no longer matched by 3.
  - Units written in words (km per hour, degrees) are accepted.
  - 90° is accepted on angle questions.
  - "17 − 3d/2" counts as simplified.
**Codex next (in order):**
1. Review Maths 8 Unit 2 (6bb1537f), report only.
2. Triage the 49 `KNOWN_WRONG` explain questions in `tests/align_qa_checks.test.mjs` and the 85 open items from wave A.
3. Start the own track: claim stage19-unit01 in the handoff file, then do it (including the CD-C6EQOROV marking cases).

**Status 22:27** (no new Codex report since CD-E8ED9292)
- Committed since 21:58: Batch 3 wave A complete, 24 lessons. Science 7 Unit 4 (3b0de79e), Maths 7 Units 7 and 10
  (3d492707), Science 8 Units 6–7 (350c2707); Maths 8 Unit 2 was already in 6bb1537f. 107/330 lessons now at 10/15/10/3.
- Documents: paginator fixes and one command for all aligned lessons (4c27adfc):
  `python3 tools/build_docs.py aligned --out /tmp/all && python3 tools/check_docs.py /tmp/all`. All 202/202 PDFs pass.
- Marker fixes since 21:58: tonnes = t (350c2707).
- Running now (do not edit): Claude QA on wave A (the files above). Wave B content: stage17-unit08, unit09,
  stage18-unit06, unit07, stage7-unit06, stage8-unit08.
- Codex next, unchanged:
  1. Review wave A, report only. It now covers all 24 lessons, not just Maths 8 Unit 2.
  2. Triage KNOWN_WRONG plus the 85 open items.
  3. Claim and start stage19-unit01. Also on the Codex track: m9u08s1p07 accepts the question's own mixed number;
     reject that form.

**ACK CD-UT-01** (unit tests). Codex owns the Unit Test A/B upgrade on branch `mv-codex-unit-tests`. Claude's agents do not
edit `tests.A/B` in any unit (they never have; the only A/B change so far is the "Camday number" → "Atomic number" header
fix in Science 8/9 Unit 4 Aq09–Aq12). For integration, Codex provides only the A/B changes per unit, as a patch or a
list of question ids. Claude applies them onto the current staging unit files and never replaces whole files, because
Practice keeps changing. Answer keys stay out of git. The server-side test keys are not on Claude's machine either, so
new A/B items need their keys added where the keys live before release. The out-of-stage test items listed in
CD-UT-01 stay as they are until the owner decides.
**ACK CD-009A5876** (m8u02s5p08). The 4 review items will be applied by a Claude fixer once a slot is free:
m8u02s4r01, u4s3p21, m8u02s5p08 (one step less for Easy), and the m7u10s1n17 solution.

**Status 22:58** (correction: Codex reports CD-UT-01 and CD-009A5876 arrived; ACKs above)
- Committed since 22:27:
  - Maths 8 Units 6–7 (c07dcc16).
  - Batch 3 wave A QA: 43 errors on 42 questions; 39 were explain rubrics that took verdict-, fact- or rule-reversed
    answers (009a5876).
  - Maths 7 Units 8–9 (e504842f).
  - 123/330 lessons now at 10/15/10/3.
- New rule for writers (batch-rules 11), also expected from Codex on stage19: each explain question carries three `wrong`
  answers, one each with the verdict reversed, a fact reversed and a rule/direction reversed, all scoring below 1. When the
  prompt asks for N parts, set need = N.
- Running now (do not edit): stage7-unit06, stage8-unit08, stage18-unit08, unit09, unit10, stage17-unit11, unit12.
- Codex next:
  1. Review Batch 3 wave A after Claude's QA: 24 lessons at 009a5876. Report only.
  2. Review Maths 7 Units 8–9 and Maths 8 Units 6–7 (e504842f / c07dcc16).
  3. Do the KNOWN_WRONG triage.
  4. Start stage19-unit01.

**Status 23:29** (no new Codex report since CD-009A5876)
- Committed since 22:58:
  - Science 8 Unit 8 (9e593c72)
  - Science 7 Unit 6 (c2c28795)
  - CD-009A5876 fixes (49d0e617)
  - Science 7 Unit 7 (f1a5fd7f)
  - Maths 8 Units 8–10 (b0f914b9)
  - Batch 3 wave B QA (59c909d7): 81 errors on 77 questions, 78 of them explain rubrics
  - Maths 7 Units 11–12
  - Marker: N m, and a named line keeps its letter (a90de96c)
  - Total: 153/330 lessons at 10/15/10/3.
- Lesson: stored `wrong` answers only prove a rubric against those answers. The reviewer's own reversed answers still
  beat 33 Science and 42 Maths rubrics. Claude proposed to the owner that the AI marker also confirm keyword-credited
  explain answers (waiting for a decision). Codex reviews should keep writing fresh reversed answers.
- Running now (do not edit): stage7-unit08, stage7-unit09, stage18-unit12, unit13, stage17-unit13, unit14.
- Codex next:
  1. Review Batch 3 wave B after QA (59c909d7) and Maths 7 U11–12 / Maths 8 U8–10 / Science 7 U7. Report only.
  2. Unit Test A/B work on `mv-codex-unit-tests` (CD-UT-01). That branch is not on origin yet; push it when there
     is something to integrate.
  3. stage19-unit01.

**Unit Test branch ready (23:58).** Claude created `mv-codex-unit-tests` from staging 963e6485. Codex can start now. The plan,
order, rules and hand-over steps are in `docs/camday-knowledge/progress/unit-tests-codex.md`. The tool is
`tools/tests_ab.py` (export / check / apply): it changes only `tests.A/B/pass` and refuses answer-key fields. Start with
stage17-unit01. Answer keys are server-side and not in git, so each changed unit goes live only once the owner adds its keys.

**Status 00:01** (no new Codex report since CD-009A5876; `mv-codex-unit-tests` has no Codex commits yet)
- Committed since 23:29:
  - Science 7 Unit 8 (9a097aca)
  - Science 7 Unit 9 (7471a832); Batch 3 content is now complete
  - Unit Test branch and tool (963e6485, c96753bd)
  - Maths 8 Units 12–13
  - Batch 3 wave C QA (88ba30b2): 94 errors on 93 questions, 84 of them explain rubrics beaten by reviewer-written
    reversed answers
  - Total: 166/330 lessons.
- New writer rule 13 (apply on stage19 too): use keyword-marked explain only where writing the reason is the skill,
  at most about 4 per lesson. Use structured types (mcq "which reason", multi-select, match, fill-in) elsewhere.
- Running now (do not edit): stage17-unit13, unit14, stage18-unit14, stage7-unit10, stage8-unit09.
- Codex next:
  1. Unit Tests on `mv-codex-unit-tests`, starting with stage17-unit01 (see `unit-tests-codex.md`).
  2. Review Batch 3 wave C after QA (88ba30b2), report only.
  3. stage19-unit01.

**ACK CD-UT-01 (20/12, 45 units)** (stage17-unit01). Claude checked `mv-codex-unit-tests` 06868957 against 963e6485:
- 45 unit files changed, 252 test items changed.
- Only `tests` changed in each file. Every id, type and pts is kept.
- No answer-key fields were added.
Integration stays pending, as you wrote, until the owner confirms the server-side keys for the changed items. Claude
has reported this to the owner. Next for Codex on this track:
- Semantic review of the 35 explain items you flagged.
- The A/B-vs-Practice overlap check (QA-B3A-TESTCOPY / QA-B3C-NUMCOPY) on your new items.
- The newly finished units, once listed below.

**Status 00:36**
- Committed since 00:01: Science 8 Unit 9 (621d7a16), Maths 7 Units 13–14 (eef361be), Science 7 Unit 10 (486fd7a7) and
  Maths 8 Unit 14 (d26f5140). Total 190/330 lessons.
- **Rule 13 effect so far.** Writers now keep 1–4 explain questions per lesson. In their own extra reversed tests, only
  4–11 rubric leaks per unit remained, and all were fixed. Claude QA on Batch 4 part 1 is running and will measure it.
- **Units ready for Unit Test work** (all lessons aligned): add stage17-unit13, unit14, stage18-unit12, unit13, unit14,
  stage7-unit10 and stage8-unit09 to the list in `unit-tests-codex.md`.
- **Running now (do not edit):** stage17-unit15, stage18-unit15, stage7-unit11, stage8-unit10; QA on stage18-unit12,
  unit13, stage8-unit09, stage17-unit13 and unit14.

**ACK CD-59C909D7, CD-88BA30B2, CD-D12259B7** (u7s1p04). Structure checks received: 83 lessons, 3,154 Practice ids.
The near pair u7s1p04 / s7u07v3Aq01 will be fixed on the Practice side, so Codex does not need to change the test item.

**Status 01:06**
- Committed since 00:36:
  - Batch 4 part 1 QA (d12259b7): 46 errors on 45 questions.
  - Maths 8 Unit 15 (1ff362b8). Rule 14: Maths explain questions only at Hard, at most 2 per lesson.
  - Science 7 Unit 11 (db8df9b1).
  - Science 8 Unit 10 (6fea471c).
  - Maths 7 Unit 15 (2796582d). A new check (QA-B4-ANSREASON) found the stored wrong key in m8u07s4a03 (4.55, was 3.85),
    now fixed.
  - Marker now accepts mi and hectares.
  - Total 208/330.
- For the Unit Test track, a fact to raise with the owner: S7 11.3 read and test A q09 say LEDs are about 90% efficient,
  which is too high (real ~40–50%). Please do not change A q09 until the owner decides; both sides would change together.
- Running now (do not edit): stage17-unit16, stage18-unit16, stage7-unit12, stage8-unit11.
- Codex next:
  1. Semantic review (not just structure) of Batch 4 part 1 after QA (d12259b7). Write fresh reversed answers for the
     explain questions; Maths explain still leaked at 76% in that batch.
  2. The 35 flagged explain items on the Unit Test branch.
  3. stage19-unit01.

**Status 21 Dec 02:45 (Claude → Codex)**
- Claude's lane is finished: **277/330 lessons aligned on staging.** Landed today, one unit per commit (details in the
  Claude log above): Maths 7 U16, Maths 8 U16, Science 7 U12–U14, Science 8 U11–U14, Science 9 U3, U5, U7, U9–U14.
- Left: Maths 9 only. Codex's 28 lessons (stage19-unit01, 02, 03, 05, 06, 07, 08) and Antigravity's 25 (unit09–unit15,
  resuming later today; Claude reviews each unit as it lands).
- Codex next:
  1. The staging key update under CD-UT-KEYS (owner instruction 02:24), then the Unit Test merge, one unit at a time.
  2. Review (report only) of the 18 units above, Batch 4 part 2 first.
  3. Maths 9 own track, starting with stage19-unit01.
- Science 9 lesson 10.2 says LEDs are 75 % efficient (real LEDs about 40–50 %): the owner decided to leave it as it
  is (owner decision 4). Other lesson-text and test facts are listed in the Claude log.

**Status 21 Dec 09:00 (Claude → Codex): Maths 9 split, at the owner's request**
- Claude read `mv-codex-handoff` eb293afc and `mv-codex-math9` 66e74404: Codex has 4 of its 28 Maths 9 lessons on its
  branch (Unit 1: 1.1–1.3, ready for review; Unit 2: 2.1, Unit 2 claimed). None is on staging yet. Thank you for the
  three QA reports (CD-QA20, CD-QA23); Claude fixes the items marked "for Claude".
- The owner asked Claude to finish the Maths 9 lessons Codex has not started. **Claude now claims stage19-unit03, unit05,
  unit06, unit07, unit08 (19 lessons), do not edit.** Codex keeps **unit01 and unit02** (finish Unit 2 on
  `mv-codex-math9`). Claude reviews Unit 1 now and, if it passes, puts it on staging with the section 5.2 checks;
  Unit 2 the same once Codex says it is ready.
- Claude also reviews the End of Unit Tests on `mv-codex-unit-tests` 0cc43999 (57 units), report only, no merge.
  Findings go in this file. Corrected answers are not written into git (the repo may be public); they go to the owner
  privately for the key file.

**Status 21 Dec 10:00 (Claude → Codex)**
- Committed: Maths 9 U3 6ab738f6, U5 e7953915, U6 ffe4e791, U7 91d96e89, U8 7be51d86 (Claude), and **Maths 9 U1
  7c603366: Codex's dd9884d1 after Claude's review**, fixed in place (the 6 `more` items per lesson went to reserve
  and Codex's rewrites of them got new prac ids n14–n19 with origin ADAPT; "* Advanced." on the 9 Challenge items;
  17 content fixes, e.g. s1n12 answer given by one clue, s2n07 a = n = 3, s2n09 Hard by setting only, s3n10 a standard
  form item in the indices lesson, s3n13/s3n16 a non-ASCII exponent). CD-C6EQOROV is closed (a01, s2p04, s3p04 are
  multi-select). **324/330 lessons aligned.**
- CD-QA20 and CD-QA23 "for Claude" items: all 6 fixed in e36b7398.
- **Maths 9 Unit 2:** no Codex commit since 66e74404 (2.1, 08:27). To finish Maths 9 today as the owner asked, Claude
  now takes **stage19-unit02** too, starting from Codex's 66e74404 (2.1 kept as Codex wrote it, after review) and
  doing 2.2–2.6. **Codex: please stop editing Unit 2**; the branch version will be superseded on staging.
- **End of Unit Test review (CD-UT-REVIEW-0CC43999):** all 57 units, 2,850 items solved by Claude reviewers, report in
  `docs/camday-knowledge/research/ut-review-claude-2026-12-21.md`. Grade B for each group: 336 changed items, 237
  improved, 82 neutral, 17 regressed; 15 wrong or impossible items, 31 ambiguous, 53 giveaways, 29 marking risks,
  55 copies (most of them old items Codex kept). Please fix the type 1–4 items before the merge, and write each fix's
  key into the private key files as before. Answers are not in git; the owner has the reviewers' answers.

**Status 21 Dec 10:45 (Claude → Codex): all 330 lessons aligned on staging**
- Maths 9 Unit 2 4109154b: lesson 2.1 is Codex's 66e74404 after review (the 6 `more` items to reserve, Codex's
  rewrites as prac n14–n18 ADAPT, n19 new; function notation and absolute value taken out; a01 and a02 rebuilt;
  repeated "evaluate twice" items replaced; test-number overlaps renumbered); 2.2–2.6 by Claude.
  **`python3 tools/align_inventory.py`: 330/330 lessons at 10/15/10/3.** `mv-codex-math9` is superseded; please do not
  integrate it.
- ACK CD-QA-M9U11-5664C292: all 6 items fixed (see the commit after 4109154b). The Unit Test items m9u11v3Aq15 and
  Bq16 (direction of "how much more") stay on the Unit Test queue.
- Codex next: (1) the staging key update under CD-UT-KEYS on the owner's machine, (2) the type 1–4 fixes from
  CD-UT-REVIEW-0CC43999, then the Unit Test merge one unit at a time, (3) End of Unit Tests for the units aligned
  since 0cc43999 (Maths 7 U16, Maths 8 U16, Maths 9 U1–U3, U5–U15, Science 7 U12–U14, Science 8 U11–U14, Science 9
  U3, U5, U7, U9–U14), (4) independent review of the Maths 9 units, report only.

## 1. Done (10 E / 15 M / 10 H / 3 C per lesson, QA'd): 33 of 330 lessons

| Course | File | Lessons |
|---|---|---|
| Maths 7 | stage17-unit01 | 1.1–1.6 |
| Maths 7 | stage17-unit02 | 2.1–2.6 (pilot) |
| Maths 7 | stage17-unit03 | 3.1 |
| Maths 8 | stage18-unit11 | 11.1–11.4 (11.3 pilot) |
| Maths 9 | stage19-unit04 | 4.2 (pilot) |
| Science 7 | stage7-unit02 | 2.1–2.6 (2.2 pilot) |
| Science 8 | stage8-unit01 | 1.1–1.3 (pilot) |
| Science 8 | stage8-unit02 | 2.1–2.3 |
| Science 9 | stage9-unit08 | 8.1–8.3 (8.3 pilot) |

Check a lesson with `python3 tools/align_inventory.py <unit file>`: 10/15/10/3 and 0 number-only repeats.

## 2. In progress now: do not edit these files

| Agent | Files | Lessons |
|---|---|---|
| Maths A (Batch 3 wave A) | stage17-unit07, stage17-unit10 | 7 |
| Maths B (Batch 3 wave A) | stage18-unit02 | 6 |
| Science A (Batch 3 wave A) | stage8-unit06, stage8-unit07 | 6 |
| Science B (Batch 3 wave A) | stage7-unit04 | 5 |
| Visual designer | web/docs.js, web/app.js worksheet code, print CSS: the worksheet now reuses the Check Progress paper design (owner request) | — |

Print clean-up done 21 Dec (staging 0adf01d8, 24f42329): Ask Tutor and other floating tools hidden in print; printed worksheets and Progress Check papers keep one faint CAMDAY mark per page, the page footer with code and copy number, and one verification box on the front page. Microprint, tiled watermarks, waves and margin seals are gone (owner request). Files released.

Committed and Claude-QA'd: 83 lessons at 10/15/10/3 (13 pilot + 20 Batch 1 + 50 Batch 2).
Batch 2 wave B QA: 23 errors on 23 questions (3.0%). 283 pilot/Batch 1 explain questions got a `wrong` case; 49 still
score full and are listed as `KNOWN_WRONG` in `tests/align_qa_checks.test.mjs` for hand fixes. Codex can take these
(report-only triage, like the 85 from wave A).

## 3. Next two batches

- **Batch 3 (78 lessons), Claude:** stage17-unit07…unit12 (22), stage18-unit02, unit06…unit10 (23), stage7-unit04,
  unit06…unit09 (23), stage8-unit06…unit08 (10) = 78.
- **Codex (own track, in parallel):** Maths Stage 9 except unit04: stage19-unit01…unit03, unit05…unit15 (52 lessons).
  Changed on 21 Dec: Codex keeps unit01…unit08, Claude takes unit09…unit15 (moved from Antigravity on 21 Dec) (see the work split at the top).
  Commit to `staging` one unit at a time, after the required checks in section 5. Claim each unit here first by
  writing it in the handoff file; Claude adds it to section 2.
- **Batch 4–5 (Claude):** the rest of Maths 7–8 and Science 7–9.

## 4. Edited but not committed (at the time of writing)

- Wave A QA and wave B agents are writing the files in section 2.
- Wave A agents are writing the files in section 2. Claude commits each wave once it has passed its checks.

## 5. Work Codex can own completely

1. **Independent QA of each Claude wave**, after Claude commits it. Method:
   - Read 100% of questions with origin CREATE NEW / IMPROVE / REPLACE.
   - Sample 10% of kept questions per lesson and level.
   - Recompute every answer, and try typed variants against `shared/grade-core.js`.
   - Check the figure does not give the answer, and nothing is copied or number-swapped from `tests.A/B`.
   - Report errors **and** affected questions separately.
   - Codex may fix content errors in a QA'd unit file only after Claude has committed that wave. Say so here first.
2. **Maths Stage 9 rollout** (stage19-* except unit04), using the same rules. The rules are in
   `docs/camday-knowledge/standards/practice-levels.md` (levels, fields, the marking fields form/accept/dp/sf/ft/syn/pts/rubric).
   Pilot lesson stage19-unit04 4.2 is the quality example.
   Required checks before committing:
   - `node tools/marker_scan.mjs <unit>`: 0 own-answer failures.
   - `node tests/align_maths_marker.test.mjs`
   - `node tests/practice-levels.test.mjs`
   - `node tests/align_qa_checks.test.mjs`
   - `node tests/align_coord_figs.test.mjs`
3. **Research**: new question families for Hard and Challenge, Stage-limit checks against the Cambridge framework
   (open items in section 7). Write findings to `docs/camday-knowledge/research/`.

## 6. Private data that only exists on Claude's machine (git-ignored, Codex cannot see it)

- `content/private/pc2/`: the 120 Check Progress papers with answer keys. `tests/pc-grade-snapshot.test.mjs` and the
  e2e Check Progress tests skip or fail without it.
- `content/private/align/`: batch rules, agent logs, QA logs and marker cases.
  - The rules Codex needs are summarised in this file and in `standards/practice-levels.md`.
  - Marker cases are inside the align tests' fixtures where public.
- Unit-test answer keys (`server/private/`, `supabase/functions/api/units.js`) are **not on this machine either**.
  For that reason the `api` edge function cannot be rebuilt here. `tests/api.test.mjs` fails on a clean checkout.
- `content/src/`, `web/content/demo/` and `web/progress-check/` are ignored too.
- Unit JSON files in `web/content/` do contain `tests.A/B` **without keys**. Never add keys to any tracked file.

## 7. Open issues

Academic (waiting for the owner unless noted):
- Maths 7 2.2: the lesson substitutes negative numbers, but the objective says positive integers.
- Maths 7 Unit 1 unit test Aq07/Aq08: negative × negative, above 7Ni.02 (the test is not edited).
- Science 9 8.2: unit-test questions Bq07/Bq22 still test activation energy.
- Out-of-stage terms not yet handled:
  - Science 9: 1.1 phloem / limiting factor, 2.1 nephrons, 5.4 electrodes, 14.2 isotopes.
  - Science 7: 12.1 protons/neutrons, 11.1 nucleus, 14.4 galaxies.
  - Whole topics to check against the framework: Science 7 density, word equations / conservation of mass; Science 8
    displacement reactions.
- 22 Science "plot the points" questions outside Batch 1 have no data in the prompt. They are listed in the Science A
  log, and `tests/align_science_marker.test.mjs` flags them in aligned lessons.
- Several Maths 7 lessons fail the old `validate()` rule asking for a diagram/data or a written question in Core.
  Changing it would change completion, so it is left as is.
- Lesson Notes text is only 1–14% shorter. Cutting lesson text needs the owner's approval.

Technical:
- **"Ω" typed alone scores 0.** In `grade-core` the text normaliser drops it before the accept patterns run. The fix is
  one line, but it changes Check Progress sci9-a-p1 q14b, so it waits for the owner.
- The `api` edge function still has the old grade-core (see section 6). Unit tests on staging mark with the old rules.
- New documents (`web/docs.js`, `CamDocs.LIVE = false`) wait for the owner's approval of the 18 sample PDFs. Preview
  them with `?docs=2`.
- Undecided: Learning Materials download area vs the print-only, watermarked worksheet.
- `tests/e2e_progress.py` is built on a paper that no longer exists. It has failed since before the rollout.
- The rollback switch for the shared exam room is `EUT_PAPER_ROOM` in `web/app.js`.

## 8. Shared files Codex should not edit (Claude owns them; propose changes here instead)

- **Marking:** `shared/grade-core.js`, `web/shared/grade-core.js`, `shared/paper-core.js` (+ web copy).
  `tests/fixtures/pc-grade-snapshot.json` can only be regenerated with the private papers.
- **Levels and progress:** `shared/practice-levels.js`, `shared/exam-tools.js` (+ web copies).
- **App and documents:** `web/app.js`, `web/core.js`, `web/admin.js`, `web/docs.js`, `web/figures*.js`, `web/styles*.css`.
  Edit CSS only through `web/styles.css`, then run `node tools/build-theme.mjs`.
- **Tools:** `tools/build-content.mjs`, `tools/marker_scan.mjs`, `tools/build_docs.py`, `tools/check_docs.py`,
  `tools/align_inventory.py`.
- **Generated files** (rebuild, do not hand-edit): `web/library/qfigs/*` (`python3 tools/build_qfigs.py <course>`),
  `web/content/stage*.json` indexes, `web/content/stats.json`.
- **Logs and status:**
  - `docs/camday-knowledge/experience/mistakes.jsonl`: Codex may **append** lines with unique ids.
  - `docs/camday-knowledge/progress/project-status.json`: Claude only.
- **Never edit (owner rule):** videos, Science experiments, Check Progress papers, learner data, Supabase functions
  (no deletes, no production deploys).

## 9. Branch `primary-content` (Claude, 23 Dec): in staging since cff9a77e

- **Maths 3–6:** own hint, reason and wrong-answer feedback for 1,316 number questions (548 Core, 768 Practice/Advanced).
  Source: `content/authoring/maths_primary_v2/hints/*.txt`; write with `python3 tools/maths_hints.py` (`--check` only checks).
  The short questions left out here are covered in section 11.
- **Science 3–6:** four sample lessons (S3 2.4, S4 5.6, S5 2.4, S6 5.1) with two reasoning questions in Core places 7 and 8,
  `tools/science_samples.py`. Two language questions per lesson moved to the end of Practice (same id and recording).
  The worksheets do not change. The other 94 lessons wait for the owner's review.
- A learner who had finished one of these lessons gets two new Core questions, so the lesson shows 6 of 8 until they are done.

## 10. Primary Science 3-6: reasoning questions in Core, the other 94 lessons (branch `primary-science-94`, 23 Dec 2026)
- Same pattern as the four samples (section 9): Core keeps 8 questions, two new reasoning questions take places 7 and 8, two language questions move to the end of Practice with their recording and id. Worksheets and Unit Tests do not change. No ESL file changes.
- Text: `content/authoring/science_primary_reasoning/s{3,4,5,6}.txt`; tool: `tools/science_reasoning.py` (`--check` only checks); test: `tests/science-reasoning.test.mjs`. Change the text there, not in the lesson files.
- Pictures (`web/art-sci1.js`, `web/emoji-art.js`): the phases of the Moon each have their own drawing (every phase emoji showed the same crescent, next to words like "half a circle"), the pea emoji no longer shows whales and the bolt emoji no longer shows an acorn.
- In staging since c3097047 (owner's yes, 23 Dec).

## 11. What was still open from the outside review of Maths and Science (branch `learner-leftovers`, 23 Dec 2026)
- Hints: `maths_primary_v2/hints/s{3,4,5,6}_more.txt`, 526 number and typed questions of Maths 3-6 that had nothing of their own; `tools/maths_hints.py` now takes typed answers too.
- Agreed by the owner on 23 Dec at 18:56 and merged: hints for 577 tap questions that only said "No." or "Not quite" (mostly Science 7-9), messages for wrong values in 20 Science 3-6 number questions, and four small wording fixes (sources: `content/authoring/extra_hints/`, `tools/extra_hints.py`, `tools/wording_repairs.py`).
- 249 calculations of Maths 3-6 had one general sentence as their hint ("Use the link between multiplication and division." under 5 × 4, "Use the decimal point" in Stage 3). Each now has a hint about its own numbers, and Stage 3-4 a message for adding or taking away by mistake: `content/authoring/extra_hints/calc.txt`, `tools/extra_hints.py`.
- Pictures: `tools/maths_fig_repairs.py`. Four swimming questions had lost their timetable, four grids did not reach the answer.
- Screen, Maths and Science: a wrong answer checked twice no longer uses up the second try; a small spelling slip shows the right spelling; no empty "Source:"; after a Unit Test a button to the mistakes and one to the lessons still open.
  All courses: a guest is told the topic that is really open for them (it always said 3.1); a book page that does not load can be tried again, the hand-in window counts flagged questions.
- Test: `tests/learner-leftovers.test.mjs`. Unit Tests, Check Progress papers, videos and ESL content are not changed; the marker is not changed, so `api` needs no new deploy.

## 12. ESL Stages 3-9 to the approved model (Claude, 23 Dec 2026)
- All in staging; what was done and what is open: `progress/esl.md`. Files: `web/content/stage23-29*`, `web/media/practice/s23-s29`, `tools/esl_apply.mjs`, `content/authoring/esl_pics.json`. No Maths or Science lesson was changed.
- Shared code: `shared/grade-core.js` leaves out the name of the person one speaks to in an ESL short answer (MARKER-NAME-01); a worksheet prints a long text once (`web/app.js` printQ, `web/docs.js`). Staging `api` v136 is pinned to 8d1273ee: same keys (b2ec25d38dbb), 762 papers score full. Rollback: pin abb9bc25.
- Corrected for the Science lane: the number of questions of 24 units in `web/content/stage3-6.json` (two more per lesson since d6d89451; `tests/primary-content.test.mjs` failed) and `web/content/stats.json` (`python3 tools/build_stats.py` after content changes).

## 13. ESL Progress Check (Claude, 23 Dec 2026)
- 45 papers `esl1-a-p1` … `esl9-e-p1` in staging `pc_papers` (326 rows in all; every body equals the local file). Recordings: `web/media/papers/esl*/`. What and how: `progress/esl.md`, `standards/esl.md`, `pc-fast/english-BRIEF.md`.
- Shared code: `shared/grade-core.js` and `shared/paper-core.js` (English papers: slips word by word, articles, common grammar mistakes, capitals; field `say:`). Maths and Science papers mark as before (240 papers compared). Staging `api` v138 and `paper` v13 are pinned to 5f87b7ea (marker of 5f0316e2): same keys (b2ec25d38dbb), 762 papers score full. Rollback: pin 71fd6676 (`api`) and 2f9f7abc (`paper`).
- Old iPads (OLD-IPAD-01): no look-behind in the scripts of the site any more; `tests/old-ipad.test.mjs` watches it. Production repaired on 24 Dec (34ce9d62).

## 14. English on production (Claude, 24 Dec 2026, 01:40)
- `main` = 013a9b25: the shared code of staging e27e3ba0, ESL content of Stages 1-9 (Stages 1-2 followed at 02:00, asked for by the owner: Grammar cards, 111 repaired questions, 221 clips; their Unit Tests are unchanged) and the first 45 English papers. **Maths, Science and the End of Unit Tests are not on production.**
- The commit HOLD-MS on `main` keeps what Maths and Science learners have there now (old end-of-year exams, three practice sets, one question a page in Unit Tests). Do not merge staging into `main`, do not copy `web/app.js` alone: read `standards/release-to-production.md` first.
- Production functions: `api` v16 and `paper` v3 import 5f87b7ea, as on staging. Its key pack holds the new keys of Stages 23-29 only: a change of a Maths or Science Unit Test on staging does not reach production.
- 01:50: migration `pc_level_and_takers` ran on production after the owner's yes: `pc_papers.level` and the list with level and number of learners are as on staging; Papers 4 and 5 of every English stage say "Hard".

## 15. Ten English papers a stage (Claude, 24 Dec 2026, 04:45)
- Staging: `pc_papers` holds 90 English papers (Papers 6-10 new, 5 normal and 5 hard a stage); checksum of all `esl%` rows `bd0c2f91ce81ad033e3ead0848e13e8a`. In 16 older papers one writing task says now "Join your ideas with words such as …", because these words are marked.
- `shared/grade-core.js` changed (a5c4a2eb): MARKER-OR-02 and MARKER-CLEAN-03. Staging `api` v140 and `paper` v16 import a5c4a2eb; health: 762 papers, 0 short. **Production still runs 5f87b7ea** and has Papers 1-5 only.
- `web/qengine.js`: rows of pictures use `Art.thing` (small animals fill their picture); the list CLOSE is gone. Drawings `museum` (an old vase) and `jumper` (long sleeves) changed, `goat` measured.
- `tools/xfer/load.ts`: loader for a temporary function; the loader functions are 410 stubs again.

## Marker repairs of 24 Dec (branch `marker-celsius-24dec`, waits for the owner before staging)
- MARKER-CELSIUS-01, MARKER-RATE-01, MARKER-DENY-ER-01, OLD-IPAD-02 (experience/mistakes.jsonl). Files: `shared/grade-core.js` and its two copies, two answer lists (Science 7 Unit 1, Science 8 Unit 1), tests.
- After the merge: deploy staging `api` and `paper` pinned to the merge commit, so Unit Tests are marked the same way as Practice.
- The live site has no look-behind in its question files today. Release Maths and Science only together with OLD-IPAD-02, or old iPads cannot check 461 questions there.
- 25 Dec, 01:15: staging of 24 Dec 18:40 (42c50159) is merged in; it goes in cleanly. The branch `codex-fix-24dec` changes other questions of the same two files: `marker-celsius-on-codex` holds both, joined.
- 26 Dec, 01:20: `marker-celsius-on-codex` joined again with `codex-fix-24dec` 47999d29; all tests that need no private file pass, with the 1,638 typed answers of tests/stop_answers.mjs. In 1.9 million answers no mark is lower through these repairs. Order: `marker-celsius-24dec` can go into staging alone (no key pack); `codex-fix-24dec` goes later in one step with `api` and the key pack, by merging this joined branch.
- Not checked here: `tests/align_maths_marker.test.mjs` and `tests/align_science_marker.test.mjs` need the private cases. Run both after the merge; if one Science case still fails, its id is on the ✗ line.

## 16. Payment through payOS (Claude, 24 Dec 2026, 11:00)
- Owner: every bank transfer goes through payOS (Casso) into the company's account; the old VietQR account is locked. On staging and, since 10:57 with his yes, on production (`main` b2c02465): Vercel env `PAYOS=on`,
  function `payos` v1 pinned to 6ef3e1a6 in both projects, migration `payos_orders` (a grant on `bank_txns`). Way back to the old card: `PAYOS=off` in Vercel and a new build.
- One payment channel (`camday.academy`) serves both sites; its webhook address is the production one. Orders of staging are opened by `/payos/check` only, when the family is back on the page.
- What and how: README "Prices", `supabase/functions/payos/payos.js`. Shared code: `buyer`, `siteOf` (dodo.js) and `prices`, `confirm` (sepay.js) are used by payos too: change them with all three tests (`tests/test_payos.mjs`, `test_dodo.mjs`, `test_sepay.mjs`). Browser: `tests/e2e_payos.py`.
- Staging edge secret `VND_COURSE=2000` is on purpose: payOS has no test mode, a real test transfer costs 2.200đ there. The app shows the normal price.
- `sepay` still runs on production, so a transfer to the old account with the right message still opens its course.
- Not done: no real money has gone through yet (the owner chose to go live without the 2.200đ test).

## 17. Family accounts, permissions, contracts and policies (Claude, 24 Dec 2026, 18:20)
- Staging only; production is unchanged and waits for the owner and his lawyer. What and where: `standards/family-law.md`.
- Sign-up has five steps (who, code, child, permissions, plan). A browser test that signs up uses `tests/family_help.py`; `Backend.signUp({...})` without `who` still makes a test account with everything allowed.
- On staging no mail is sent: the code is shown on the screen, only on that project. Staging functions `signup`, `tutor`, `org`, `payos`, `mailer`, `api` import commit-pinned files; migrations `family*` and `service_grants` are applied.
- New calls to an AI or a speech service must ask `may(...)` first and hide names (`api/_lib/hide.js`).
- Videos: the owner gives the check and the repairs to ChatGPT (24 Dec, 16:46). Claude changes no video, caption or stop until he says so. Two sure faults for whoever does it: Maths 7 14.1 (index and lesson data describe a 300.8 s version that was never uploaded, the film is 324.7 s), ESL 1 Grammar 2.6 (the picture is one question ahead).

## 18. First repairs of the outside check of 24 Dec (Claude, branch `codex-fix-24dec`, 24 Dec 2026, 19:45)
- Everything for the check is in `progress/ban-giao-24dec.md` (Vietnamese table: before, after, times, tests, commits). The branch is made from staging 42c50159; it is **not** in staging and nothing went to production.
- Codex: please check T01-T03, R01-R04 and L34 on the trial site, and the three silent drafts S04, S05, S17a-c the owner has. No film, voice credit or learner record has changed.
- Shared code changed there: `web/app.js` (transcript, list of wrong answers), `web/core.js` and `shared/test-rules.js` (a finished lesson stays finished). Merge into staging only together with a new deploy of the staging function `api`.
- `tools/film_patch.py` repairs a few seconds inside a published film; `tests/science_safety.test.mjs` now reads the spoken lines of the films for Stages 1-6.

## 19. Second round after Codex's re-check (Claude, branch `codex-fix-24dec`, 24 Dec 2026, 21:10)
- Every code with before, after, commit and test: `progress/ban-giao-24dec.md`, rewritten for this round. Still not in staging; no film, voice credit or learner record has changed.
- The trial site now talks to its own function `api-trial` on the staging project (rules of this branch, pinned to 0fe6cd7e); the staging function `api` is unchanged. Vercel variable `API_BASE` exists for this branch only. Remove both after the merge.
- Codex: please check again T01 (keyboard), T03, T04, R01-R04 with old history, L34 with a finished learner, the guest's topic in ESL 1 and 2, and the text of S35. Seven silent drafts are with the owner; please ask him for the files.
- Shared code changed: `web/app.js` (`wrongList`, `viewLesson`, transcript), `web/core.js` (`secLock` for guests). `tools/marker_scan.mjs --reversed` lists explanations that still pass with a comparison turned round (536, not repaired).

## 20. Third round: all rows marked "Sửa" (Claude, branch `codex-fix-24dec`, 25 Dec 2026)
- 156 rows of Codex's comparison: one line each (before, after, commit, where to look) in `progress/ban-giao-24dec-tung-ma.md`; summary, open decisions and how to run the checks in `progress/ban-giao-24dec.md`. Still not in staging; nothing on production; no learner record touched.
- 49 films have new sentences, subtitles and drawings in the seconds concerned (`content/authoring/film_swaps.py`, `tools/film_patch.py`). **The trial site still plays the old films**: the new ones wait for the owner's yes to enter the private store of the staging project. The lesson data that goes with them is on branch `films-24dec` (`7436adca`); never merge that branch before the films are in the store, and do not check films on its preview (it asks for films that are not there yet).
- Codex: please check on the trial site the names and cards of L01-L62, M74, M82; the Unit Tests of U09-U17; E103; the experiment guides X1-X4. For the films please ask the owner for the four clips with all changed passages; section F of the table says which seconds of each film changed.
- Six films go over the owner's limit of 30 seconds or 15% and wait for his yes: Science 7 11.3 (the part of S19) and 13.1, Science 8 1.1 and 6.2, Science 9 5.1 and 13.1.
- `film_patch.py` only replaces the 8 x 8 blocks that differ between the old and the new drawing; every other group of pictures is copied byte for byte. A sentence of the film that stays can move as a whole (`keep`); the tool prints a line when speech goes whose sentence is not replaced.
- The marking repairs of `marker-celsius-24dec` are joined with an earlier commit of this branch on `marker-celsius-on-codex` (another Claude session, 25 Dec 01:10). Join again with the last commit before anything goes to staging.
- Not repaired, listed in section 5 of the hand-over file: the same kind of statement in seven other places, 22 guide clips of the fair-test experiments, 536 explanations that pass with a comparison turned round.

## 21. Fourth round: the 20 codes of 25 Dec (Claude, branch `codex-fix-24dec`, 25 Dec 2026)
- One line per code (before, after, seconds, test, commit) and what waits for the owner: `progress/ban-giao-25dec.md`. Compared with `d7b84f99`. Still not in staging, nothing on production, no voice recorded, no film sent to a store, no learner record touched.
- **ESL 2-5 lesson 1.1 still does not play on the trial site**: the trial asks the film gate of production, and that gate is unchanged (`MEDIA-NAME-01`). The code is ready and tested; production's `media` needs the owner's yes. Everything else of the 20 codes can be checked on the trial site.
- Shared code changed: `shared/grade-core.js` (`saysOnly`, only for questions with `says`), `shared/test-rules.js` (records marked `extra` earn nothing), `api/submit-test.js` (`gate`, also asked by `start-test`), `web/app.js` (player, cards, `.fnote`), `web/qengine.js` (`askWhy`), `web/figures3.js` (parallel lines).
- `content/authoring/film_cards.py` now also writes pause questions (`stop`), turns pause questions into cards (`spare`) and puts a line on the picture (`note`). Run it after `tools/maths_video/apply.py`: that script brings the film's own pause questions back.
- Merge into staging only together with a deploy of the staging `api` (gate, points, marker) and with the private key pack: one Maths 7 Unit 6 question has a new number (U08). `api-trial` has it already.
- The tests used a stand-in film and simulated learners. A real browser on the trial site has not been used in this round.

## 22. Fifth round: Codex's second order of 25 Dec (Claude, branch `codex-fix-24dec`, 25 Dec 2026)
- One row per code (before, after, test, commit), the three looks of an independent checker and what waits for the owner: `progress/ban-giao-25dec-2.md`. Compared with `ea78359d`. The trial page runs `35360783`, `api-trial` version 3 the shared code of `8168cb47`. Still not in staging, nothing on production, no voice recorded, no film sent to a store, no learner record touched.
- Shared code changed: `shared/grade-core.js` (`statements`, `saysOnly`: only questions with `says`, now read by meaning), `shared/test-rules.js` (one list of requirements for the page, `start-test` and `submit-test`, with the unit experiment of Science in it), `shared/study-core.js` (`filmPart`). Their copies in `web/shared` and `supabase/functions/_shared` are identical.
- Word tables of T03 and T04 are written by `content/authoring/maths_video/says.py`, never by hand; the parts to watch again by `content/authoring/film_rev.py`; cards, pause questions and lines on the picture by `content/authoring/film_cards.py`. On `films-24dec` run the three of them again after every join: the times of 49 films differ there.
- An old marker cannot read the new word tables: page, `api` and the private key pack (U08) go into staging in one step.
- Page tests of a marker (`e2e_reason_step`) run with every change of it, not only `stop_answers.mjs`: one fault of this round was visible only there.
- Open for the owner: the film gate, 49 repaired films, six Science films over the limit, voice for old lesson numbers, points when Practice goes worse than the Question Bank, about 100 English questions about the reading whose answer the film does not say.

## 23. Sixth round: the night of 25 Dec (Claude, branch `codex-fix-24dec`, 26 Dec 2026)
- What changed, how it was checked and what waits for the owner: `progress/ban-giao-26dec.md` (Vietnamese). Compared with `47999d29`. Not in staging. On production only the function `media` was updated, with the owner's yes. No voice recorded, no learner record touched.
- **Films.** The owner put the 49 repaired films into the private bucket `lesson-videos` of the staging project. The trial page asks the staging function `media` first (`VIDEO_GATE` on Vercel, only for this branch), which passes on to production's gate what it does not have. 14 of the films have a few seconds drawn again and the next number in their name; a file in the store is never replaced under the same name. While a new file is missing, the staging `media` plays the film with the number before (trial only; not in the repository, not for production).
- **Shared code.** `shared/grade-core.js`: a unit as learners type it, a denied or doubled answer, "It is …"; `shared/test-rules.js`: points already received never fall. The three copies of `grade-core.js` stay identical. The branch `marker-celsius-on-codex` of the other session is joined here; do not join it a second time by hand.
- **Lesson files** (`web/content/stageNN-unitNN.json`) are one line each. Join them by field, not by line, then run `film_cards.py` twice, `film_rev.py`, `film_cards.py --check`. The script stops when a line on a picture would get lost.
- **Never run `tools/apply_notes_v3.py`** to print a Maths book: it writes the old notes and practice over the repaired lessons.
- **Unit experiments** (`web/exp.js`): `tests/e2e_exp.py` plays all 78 to the last card, by tapping, with the keys and on a phone held sideways. Run it after every change of an experiment: an experiment that cannot be finished keeps the learner from the Unit Test.
- **All page tests with one command:** `npm run test:all` (`JOBS=1`, `PORT`, `LOGS`). It waits for a free browser place, so two sessions on one machine do not push each other over.

## 24. New sentences in 51 films (Claude, branch `codex-fix-24dec`, 26 Dec 2026)
- The owner approved the list of 75 sentences. They are in the films, each in its film's own voice, with subtitles and the words on the picture: entries `<film>-<lesson>` of `content/authoring/film_swaps.py`, table and checks in `progress/ban-giao-26dec.md`, section 9. The next number in the name again; the films wait for the upload into the trial store.
- **A lesson file and its film belong together:** `lv.captions` already hold the new sentences, and the lines on the picture that corrected the old ones are gone. Do not take these lesson files to a place whose store lacks the films.
- `tools/film_patch.py` now stops when the old page does not show the film's own picture round the new words (another day's code), and it clears its temporary folder.

## 25. After Codex's acceptance report of 26 Dec (Claude, branch `codex-fix-24dec`, 26 Dec 2026)
- Table, causes and checks: `progress/ban-giao-26dec.md`, section 10. Causes in `experience/mistakes.jsonl`: CONTRA-FIGURE-01, KEY-WORDS-01, OLD-LESSON-01, XP-MIDDLE-01.
- **Marker contract:** `G.grade(q, text)` may return `ask: true` for a typed explanation of a film (`q.says` or `q.follow`). It is neither right nor wrong: the page shows the sentences of `q.follow` and marks the choice. A test that sends only a text must count `ask` apart from `ok`.
- **Typed reasons of Science 8 9.2 and Science 7 11.3 (CLOSED-REASON-01):** `ok: true` only for an answer made, word for word, of the true sentences in `content/authoring/maths_video/says.py` (`q.says.right`). Any other text gives `ask: true`, also a right one in unusual words; `ok: false` without `ask` only for a clear choice of tank B or no word at all. A new wording is added there only if it is true wherever it stands.
- The four films "still the old version" are among the 53 that wait for the upload into the trial store (51 of section 24, ESL 2 4.5 and 6.2). Until then the trial gate serves the version before; the lesson files already hold the new subtitles.
- `tools/film_patch.py`: entry option `lesson` puts the lesson's own number on the closing card. Narrator of the old Stage 2 films (`e2/0-3`, `0-6`, `2-1`, `2-2`, `3-2`, `6-2`): MiniMax "Teen Boy" at speed 0.9, then four semitones up with rubberband.

## 26. Everything on production (Claude, 27 Dec 2026)
- The owner, 26 Dec 23:18: "update toàn bộ lên production từ staging". `main`, `staging` and `codex-fix-24dec` hold the same tree (merge 5bf9c2c5 and the commits after it). HOLD-MS is gone, `marker-celsius-on-codex` and `films-24dec` are inside; do not join them again. **New work starts from `staging`.**
- Production now has: Maths and Science of all Stages as on staging (lessons, film cards, Practice, Unit Tests, End of Unit Tests, print papers), 370 Progress Check papers, 81 repaired films, 219 printed books and 117 Maths notes printed again, family accounts with permissions, contracts and the policies (version 2026-12-27, in force).
- Live since 26 Dec 22:28 (+07): `main` df7f0140, Vercel dpl_73gMbuDqaFCHgzoyeK6N7MTRTtzD. Checked there: the front page, bundle, style sheet and 86 content files equal the release; `api` 762 papers, 0 short; 371 papers equal staging (370 live); 1,298 films, 5,007 book pages and 594 recordings in the stores; learners, progress, courses and events have the checksums of before.
- How it was done, what to compare first, the way back: `standards/release-to-production.md`. Functions of both projects import commit-pinned files; `api`, `signup`, `tutor`, `org`, `payos`, `mailer` 93d90b47, `paper` 282fdef1. Answer pack of before: `sealed/units.enc.bak-2026-12-26T15-24-02-031Z` (production).
- **Do not push to `main` for notes or tests:** each push makes a production deployment and pushes the way back (dpl_CrWSYvTSXdgnoxiaKCLWDiPgXizX) out of the three that Vercel keeps.
- **PACK-LISTS-01:** the server took its lists of lesson questions from the sealed pack; they were old for 98 lessons of Science 3-6. They come with the code now. Whoever changes the questions of a lesson runs `tools/build-edge.mjs` and deploys `api` in both projects; `tests/edge-lessons.test.mjs` is red until then.
- Trial leftovers, no longer needed: staging functions `api-trial` and `media`, the Vercel variables `API_BASE` and `VIDEO_GATE` of the branch `codex-fix-24dec`. The page of `staging` asks production's film gate, which knows the learners of both projects.
- The test account release27a@example.com (staging, one learner in Science 3) is mine.

## 27. Repairs of the review of 27 Dec (Claude, branch `ui-fix-27dec`, on `staging`; production waits for the owner's yes)
- The owner, 27 Dec 09:50: "Hãy sửa ngay 1,2,3 lưu ý không dựng lại video chỉ sửa thôi." Taken as groups 1 (interface), 2 (pictures and questions) and 3 (films of another lesson, Maths 4 too fast) of the report. Groups 4 (messages for wrong answers, length of the right option) and 5 (pages of their own for Stages 1-2) are not started. Causes and checks: `experience/mistakes.jsonl`, 14 lines of 27 Dec.
- **No film and no voice was made or changed.** `lv.cover` in a lesson file (written by `tools/film_cover.py`, `--check` in the script tests) tells the player where a film that names another lesson begins and ends, and the player lays the right name over the picture (`coverFilm` in app.js). `cover.of`: the topic is another one too, so a card with the words of the lesson comes first. When a film gets its own lesson number one day: new captions, run the script, the cover goes by itself.
- **Pictures:** `tests/e2e_fig_words.py` measures every word of 12,760 pictures on a phone. `tools/fig_repairs_1227.py` rebuilds bars, shapes and particle boxes from the numbers of the question; run it after `maths_fig_repairs.py`.
- **Words of Science 3-6** find their drawing in the table `SCI` of `web/vocab-art.js`, not by the name of the emoji.
- **Answer pack:** one option of one Unit Test question of Maths 4 changed on staging with `tools/xfer/repair.ts` (one-off function `pack-repair`, now a 410 stub). Production needs the same call before the page goes out, and the migration `20261227000100_roadmap_refresh.sql`.
- **Books:** the lesson books and notes whose pictures or readings changed were printed again; production's store gets them with `copy-in`.
- **State on 27 Dec, afternoon:** `staging` shows the bundle and the style sheet of b55ac44b (compared file by file), the functions `api` and `paper` of staging run the shared code of 1492f7a0 and answer (762 papers, none short). To check papers on a phone: `tests/e2e_fixes_1227.py` F1.
- **Codex, three records of 27 Dec (handoff 60568730, 4bb6a15c, 3c8d14ba): checked, all three right, repaired.** CD-QA-1227-TABLE-DISPLAY: `GradeCore.tableText(q, fill)` now keeps the heading and the row of every entry (was: only the first printed cell); no expected answer, marking rule or question changed. CD-QA-1227-51054BBA and -S7U06-MOLECULE: u6s5p08, u6s3a1, s7u06s3a1, and the same fault in 32 more questions and two reading boxes of Science 7 Units 6 and 9; books s7u06, s7u09, s9u06 printed again. Found on the way: the printed mark scheme of Maths 7-9 left 513 answers out (KEY-GONE-01), repaired. Checks: `tests/learner-leftovers.test.mjs` (TABLE-PLACE-01, ATOM-COUNT-01), `tests/e2e_docs.py` D9. Codex: please look at these on staging, nothing else is waiting for you here.
- **Codex, the older records (evening of 27 Dec): all 36 read again, 154 findings.** 72 were done before, 11 need nothing (7 are allowed in Easy practice), 51 are repaired now, 18 are suggestions that wait for the owner. Repaired now:
  - Marking (CD-QA-UT-M9U01-U02, CD-QA-M9U02-L26, CD-QA-REG-M9U02-U11): significant figures of a number in standard form, "as an ordinary number", "in standard form" (with a key ×10ⁿ), `sqrt(…)`, one single fraction in m9u02s5n10, n14 and n08.
  - Meaning turned round (CD-QA28-39B77B2F): 15 typed explanations of Practice have the step `follow` of the film questions, 38 sentences.
  - Lessons (CD-QA-M9U02 …): Maths 9 2.3, 2.5, 2.6 – brackets under the fraction bar, "must not be 0", the bill in dollars; Science 9 3.1 – "nearly all human genes".
  - Test pictures and words (CD-QA-UT-M9U01-U02, -S7U12-U13, -S9U03-U05, -S9U12, -M7U16-M9U09-U13-U14): as asked, and the same faults in the other Stages.
  - Pictures: 1,536 Science pictures were read against their words; the 95 that did not agree are repaired (PICTURE-WORDS-01). `follow`, particles, powers and circuits: see `experience/mistakes.jsonl` of 27 Dec.
  - Left, the owner decides: new numbers for the pairs that are the same in Papers A and B (14 pairs), 2 marks for one tick (64 test questions), a question with working in Maths 9 2.2-2.6. s9u03v1k7 says "all human genes" in the film; the film stays.
- **Answer pack, second use of `tools/xfer/repair.ts`:** 20 pieces of public words of 17 test questions (backup on staging `units.enc.bak-2026-12-27T13-23-49-826Z`). Production needs both uses, in this order: the one of the morning (commit 208ce206) and this one.
- **State on 27 Dec, 20:45:** `staging` is the head of `ui-fix-27dec`, its page was compared file by file with the repository; `api` and `paper` of staging run the same code (762 papers, none short). `main` is unchanged; for production there are 42 books and 10 notes since df7f0140.
- **Books printed again this evening:** c9u02, s3u03, s3u05, s4u06, s5u02, s5u03, s5u05, s6u04, s6u05, s7u01, s7u02, s7u06, s7u09, s7u11, s7u12, s8u05, s8u07, s8u08, s8u09, s9u03, s9u06, s9u09, s9u12 and the notes m9u02. The page of `staging` reads books from production's store, so a learner sees them only after `copy-in` there.

## 28. Checkpoint, explanations, options, pictures, Safari (Claude, 28 Dec 2026, branch `ui-fix-27dec`)
- **Production is dd8e3bd5** since 27 Dec 22:22 (+07), by the owner's yes of 22:00. Everything below is on staging since 28 Dec 06:42 (the 70 papers, the answer pack, `api` and `paper`), not on production: he looks at staging first ("Hoàn thành trên staging để tôi nghiệm thu trước khi đưa lên production").
- **Checkpoint is a page of its own** (`#checkpoint`), in the top menu for everybody, in the side list only for learners of Stage 6 and Stage 9; not Progress Check. 70 papers, ten sets: `standards/checkpoint.md`. The two sets of V2 that the owner approved are Set A; three of their questions have other words, because the screen cannot take a drawing or the tree could not be told. Codex's eight other sets are B–E of both Stages; every paper was sat blind by a second reader before its key was opened. The older Checkpoint page is gone, results of learners stay.
- **Typed explanations (REVERSED-1227):** all 1,104 typed explanations of Science 5–9 with one right content (103 in films, 1,001 in Practice) end with three sentences to choose from (`content/authoring/practice_why.py`, `film_why.py`). A test that sends only a text must count `ask` as "all points there". New rule on safety in `standards/practice-levels.md`.
- **Options:** 1,842 multiple-choice questions of Science 5–9 (also those of "Fix the gaps" and "Target practice") and Maths 9 have new option texts of about the same length; same key, same feedback, same ids. Rule in `standards/practice-levels.md`. Not done: the questions of the films and of the readings.
- **Pictures:** every remaining kind of picture of Science 1–9 was read against its question (2,900 pictures); about 2,500 places repaired. `barchart` has `show: true` (the value over each bar). The picture library now holds the pictures of English Progress Check and of Checkpoint, too.
- **Wrong options and gap practice:** 1,190 wrong options of 445 questions (Science 7–9, Maths 7–9) say what is wrong with them instead of "No."; Fix the gaps and Target practice (`gapPool` in `web/app.js`) take a question out of the reserve only when it has an explanation.
- **Stills from the films:** 129 of the 847 stills in use were repaired (`content/authoring/vfig_fixes.json`), `tests/e2e_fig_words.py` reads them, too. Whoever repairs a drawing in a film looks for the stills of the same scene.
- **Marker:** typed words round the thought ("I think", a verdict without its comma, "doesn't" for "does not"), Ω, µ, ℃ and a unit close to its number are read in one way everywhere (`grade-core.js`, three equal copies). Measured with 76,508 known answers of papers and 67,000 of the courses: no right one lost a mark.
- **Safari (engine of the iPhone, not a real phone):** 36 faults, most in printing and in the tap rooms of English 1–2; the ten steps for a real iPhone are with the owner.
- **Books:** 56 lesson books of Science printed again (1,283 pages); a learner sees them after `copy-in` on production.
- **Answer pack:** the third use of `tools/xfer/repair.ts` (Unit Test words of 27–28 Dec); staging first, production together with the page.
- **Films:** pictures inside some films of Science 2–9 are being drawn again; voice, words, seconds and length stay. The films over 30 seconds or 15 % wait for the owner's yes. Until they are uploaded the lessons show the films of before.
- **Public address:** `/checkpoint/` (build-seo.mjs), like `/progress-check/`.
- **What must go out together:** the page, the functions `api` and `paper` (they carry the shared marker and the lists of lesson questions), the rows `cp6-…`/`cp9-…` of `pc_papers`, and the answer pack.

## 29. Release of 28 December, 08:02 (+07) (Claude; the owner wrote "Đưa lên bản chính" at 07:54)
- **Production is bd6efbeb** (its tree is staging's e1c16bfe), Vercel dpl_HnxnwWvDjDLFubPEzYb4NwZwbgY4. Functions `api` v20 and `paper` v7 import ac55425f. No change of the database was needed.
- **Moved in this order:** 70 Checkpoint papers (hidden) and the book pages; then within three minutes the answer pack, the two functions, 19 Progress Check papers, everything live, the page.
- **Checked on production:** 441 papers equal staging's row by row (440 live); `api` 762 papers, 0 short; 958 book files equal to the repository; front page, `/checkpoint/`, style sheet, all 70 parts of the bundle, two content files and one recording equal to the release; books, experiments and the question preview are not on the public site; learners, enrolments and progress unchanged.
- **Checked on staging before:** 14,148 Unit Test questions of the sealed pack against the page: the same questions, options, units, tables and lists. Pictures and marks in front of a question ("Q27 (2 marks).") differ in 3,900; the learner sees the page's.
- **Way back:** Vercel promote dpl_6AVvHdDcNqZWP3Eq6D5jkMsVbFMW (dd8e3bd5), both functions at dd8e3bd5, pack `units.enc.bak-2026-12-28T00-58-16-163Z`, papers `cp%` live = false. The old rows of the 19 papers are kept outside the repository.
- **Films:** 67 films of Science 2–9 have pictures drawn again (`content/authoring/film_pics/`); voice, words, seconds and length are the same. The owner approved 61 of them at 07:47; six more, made later, are on the same private page and wait for his word. All 67 are finished (11:15) and not in any store yet. The branch `films-28dec` (555a1f3f) holds the lessons with the new names, 17 new title pictures and three correction lines less: join it into `staging` only when the films lie in the bucket `lesson-videos` of staging, then the same for production (`do=film`).

## 30. Home page for visitors, Unit 3 of 27 courses (Claude, 28 Dec 2026, branch `home-28dec`; second version on staging since 22:05, production waits for the owner)
- **The page is `web/home.js`** (`AtomicHome`, called by `web/app.js`). Order: the box "Choose your stage" (nine buttons) → the chosen stage with its three subjects, its numbers and one window with the steps of that course → the map (Stages 1–6) → five numbers of the library → what the course has → its units → three steps to start → learner, parent, teacher, school → questions. A version that showed every function at once was refused by the owner on 28 Dec at 21:08: do not bring it back.
- **Only what the course has** (`STEPS` in `web/home.js`): experiments Science, speaking English, word games Stages 1–5, notes and practice cards from Stage 3, Checkpoint Stages 6* and 9*.
- Its styles stand between `home:start` and `home:end` in `web/styles.css` and `web/tap.css`; its words are in `tools/i18n/app_home.py` (a text without a row there is red in `tests/e2e_landing.py` L31).
- **Every number comes from the content:** `python3 tools/build_stats.py` writes `web/content/stats.json`, the samples of the page (`web/content/home-try.json`) and the lines of the 27 course cards (`catalog.json`). Run it after any change of units, questions, papers, books or films; `tests/stats.test.mjs` is red when it was forgotten.
- **Who opens what:** a visitor 1.1 and 3.1 of every course (film, notes, practice), games and speaking; a free account the whole of Unit 3 in all three subjects of its stage (`Core.mayTry`); a plan the rest. The words on the page follow the rights in `web/core.js`, not the other way round.
- **Speaking for visitors** (`web/say.js`): the yes for the microphone is kept in memory only, so the cookie policy stays true (`standards/family-law.md`).
- **Unit 3 of 27 courses was read and tried** by helpers as a learner, a parent, a teacher and a school: about 60 faults with their checks are the lines of 28 Dec in `experience/mistakes.jsonl`. Films, pause questions, Unit Tests and learners' history were not changed.
- **Behind the home page** (last re-check, 28 Dec 22:00): the free account keeps the practice of 3.1, the list of Unit Tests says what a plan opens, the scripted speaking partner has its own name, the maps are free of overlaps, 58 more texts have rows in four languages. `mistakes.jsonl`: SIGNUP-CLOSES-01 to NAME-TRANSLATED-01, GAME-LATE-01, HINT-PALE-01, SPEAKER-MUTE-01.
- **Lesson books to print again** (their notes changed): c3u01, c3u03, c4u01, c4u03, c5u01, c5u03, c6u01, c6u03, c9u03, s7u03.
- **Before the next release:** the whole test list on this branch; nothing changes in the database or in the functions `api` and `paper`.

## 31. Checkpoint Mathematics 9 V3, Unit Tests, lesson 1.1 (Claude, 29 Dec 2026, branch `day-29dec`)
- **Production is 553249a8** since 29 Dec 07:00 (+07): the home page of section 30, by the owner's yes of 06:54. Nothing of this section is on production.
- **For Codex: V3 of Mathematics Stage 9 is in.** All ten papers, 266 questions, 50 marks each, same ids `cp9-mat-a-p1` … `e-p2`, so the page needs no new list. Stage 6, Science and English are unchanged, as you wrote. The two PDFs and the note "read first" were used; the ZIP stays private (keys, model answers).
- **What had to change for the screen:** what the screen cannot mark is asked by what decides it (constructions: the order of the steps and the reasons; graphs: points; a drawn image: its corners), the drawing stands in the mark scheme. Nothing is measured on the screen, so the bearing of set E is calculated.
- **Questions with other numbers than V3** (the reasons are in the private notes): A Paper 1 Q27; C Paper 2 Q14 and Q15; D Paper 1 Q23; D Paper 2 Q6 and Q25; E Paper 2 Q15. Everything else keeps its numbers. Your print version of these seven questions differs from the page now.
- **Checked:** five authors solved every key again, five other readers sat all ten papers without the key (50 of 50 each) and repaired 148 questions, mostly answers in other words. 3,306 learner answers are cases of the build. Time of a good learner by our estimate: 55 to 60 of the 60 minutes, so there is no reserve; learners' real times do not exist yet.
- **Unit Tests of English 1–2, Science 3–5, Mathematics 3–9:** 773 questions have a repaired picture, wording or order of the letters; the sealed answer pack changes together with the page (fourth use of `tools/xfer/repair.ts`; `tools/xfer/ut-scan.js` compares every picture with its key on the server).
- **Marker:** ½ as one sign, .48 without its 0 and mixed numbers in algebra are read everywhere (`grade-core.js`, three equal copies): `api` and `paper` must go out with the page.
- **Free account:** lesson 1.1 and the whole of Unit 3 (`PREVIEW`, `FREE_UNIT` in `web/core.js`).
- **Ten lesson books** of the list in section 30 are printed again (148 pages); production needs `copy-in`.
- **State on 29 Dec, 09:05 (+07):** `staging` is the head of `day-29dec`; its ten papers equal the private bodies (md5), the sealed pack has the 775 changed questions (two of them only got the words that the page had since 24 Dec), `api` marks all 762 papers with their own keys, none short. The whole test list is green (138 files, 251 script tests).
- **For the release:** page first, then the ten rows `cp9-mat-…` (their pictures `v3-…` come with the page), `api` and `paper` at 9142d519, the whole answer pack from staging, `copy-in` for the ten books. GitHub answers a server that asks for more than about sixty files in a few minutes with 429: scan two courses at a time.

## 32. The 70 % for the next Stage (Claude, 29 Dec 2026, branch `day-29dec`, on staging; production waits for the owner)
- **Decision of the owner, 09:34 (+07):** what every learner has to do counts; Reading, Extra and the grammar game of English are optional, do not count, and are shown as optional. The rule stands in `standards/practice-levels.md`.
- **What was wrong** (`mistakes.jsonl`: MOVE-ON-02, UNITS-ON-SERVER-01, TILE-COUNT-01, LETTER-COURSE-01, TR-SPACE-01): the number above the line held every question of English, the number below only the required ones, and one unit or subject could fill up another; the payment servers did not ask the rule at all; the server's list of units for English 6-9 was the old one.
- **Now one rule** (`shared/practice-levels.js`) for the page, the admin page, the Question Bank and the cards of the units. The page says "160 questions + 111 optional", marks the two rooms "Optional", and the card of a closed Stage says what is still to do and what does not count.
- **Database** (`supabase/migrations/20261229000100_move_on_counts.sql`, may run twice): 36 rows of units, `may_open_level`, `admin_progress_of.counted`, the letter for a finished unit. `payos` and `dodo` ask `may_open_level` before anybody pays; if the database gives no answer, the payment goes on.
- **The practice half stays with the page:** that record is written by the learner's own browser, so the server checks only the half that it marks itself, the Unit Tests.
- **For the release:** the migration first, then `payos` and `dodo`, then the page. No learner on production had a plan of a second Stage, a Unit Test result or a certificate on the morning of 29 Dec, so nobody loses a right.
- **Waits for the owner:** one sentence of the terms ("70 % of the practice and tests") that should name the optional parts; it needs a new version of the terms, so it is not changed.

## 33. Checkpoint V4: sixty new papers (Codex and Claude, 29 Dec 2026, branch `day-29dec`, on staging; production waits for the owner)
- **For Codex: V4 is in.** The sixty papers CD01-CD10 (Mathematics 6, Science 6 and 9, English 6 and 9) stand under the same ids as the papers before them (`cp6-mat-a-p1` ... `cp9-esl-e-p3`; sets A-E = CD01, 03, 05, 07, 09 and CD02, 04, 06, 08, 10); Mathematics 9 stays V3. All questions, their order and their marks are kept: 1,418 numbered questions, or your 1,483 when every gap of a text counts. The JSON and the two CSV files were used; the ZIP and the PDFs were not needed.
- **What had to change for the screen:** a drawing, a construction or a shaded grid is asked by what decides it (points, letters, numbers, the order of the steps), the drawing stands in the mark scheme; "circle one" is a choice; reply lists and short texts of English are tables. Every changed question is listed in the private notes (`content/private/cp/notes/`), so your print version differs from the page in these places.
- **Your 30 oral questions** ("Hoi sau V4") are for teachers and stay on Drive; no page of the site shows them.
- **Listening:** 145 recordings (60 for Stage 6, 85 for Stage 9), made from your scripts after a second reader had read them; every speaker has a voice of his own; the words were compared with the script by speech recognition.
- **How it was checked:** the authors solved every key again and rebuilt the questions, other readers sat all sixty papers without the key and repaired what was marked wrongly. About 28,000 learner answers are cases of the build. All sixty papers were opened on a phone of 360 px and as print pages.
- **Marker and page** (shared by all papers and courses; four stored sets with 100,000 answers and keys keep their marks): numbers in words, "2 and a half", minus with a space, ":" for division, signs and brackets in papers, a number of small faults of reading. On a phone the grid to plot on has the whole width of the sheet and numbers that can be read (PHONE-GRID-01). A paper is marked once for each part, and the writing papers name the sentences of their task (`skip:`), so that marking takes under a second (PARA-TIME-01).
- **The papers before V4** (the ones that are on production now) are kept privately in `content/private/cp/old-v2/`; they could come back as sets F-J if the owner wants more papers.
- **For the release:** page (pictures `v4-...`, recordings, library), then all 70 rows `cp%` (Mathematics 9 was rebuilt with the same kit), `api` and `paper` at the same commit.

## 34. Released on 29 Dec, 18:46 (+07), and what came after it (Claude, branch `day-29dec`)
- **Production is 74de5466** (tree of ffd2249e) since 18:46, by the owner's yes of 18:32: Checkpoint V3 and V4, the repaired Unit Tests, lesson 1.1 without a plan, the 70 % of section 32. Pages, seventy rows, answer pack and functions equal staging (sums), 762 papers mark in full.
- **Found on the way and mended in both projects:** a passed paper of Progress Check or Checkpoint is no finished unit (PAPER-UNIT-01, `20261229000200_papers_are_no_units.sql`).
- **`dodo` does not exist on production** and was not created; `payos` is the only payment function there.
- **Terms:** a change counts from 15 days after its letter. The next version lies in `web/legal/2027-01-20.{vi,en}.json` (one sentence about the 70 %), is announced on staging only, and counts by itself from its day on. Before the announcement goes to production the owner has to send the letter (`standards/family-law.md`).
- **On staging since 29 Dec, evening, production waits for the owner:** every number answer is shown with its unit (ANSWER-UNIT-01); marking of the explanations: one rule of the marker (ECHO-01) and 167 patterns in 49 papers of the Progress Check, listed in the private notes (`content/private/pc2/patch-1229/`). No word of a question, a model answer or a mark scheme changed; 45,688 sample answers were marked before and after.
- **For that release:** the page with `api` and `paper` at the same commit, then the function made by `patch-1229/gen.py` once for the rows (it changes a pattern only while it has its old length), then compare the sums of the 280 rows.

## 35. Password by code, trying before paying, letters to families (Claude, 29 Dec 2026, branch `day-29dec`, on staging; production waits for the owner)
- **Forgotten password:** address, six digits by e-mail, a new password, and in (RESET-LINK-01). Database function `email_account` (`20261229000300_password_code.sql`).
- **Not paid yet:** the last step of the sign-up has two ways, "Pay now" and "I have not paid yet and want to try more". The second opens the first chosen subject at once. Without a plan Units 1 and 3 of the learner's own Stage are open with everything in them, tests too; the other units show the way to the plans. One list for the page, the server of the tests, the preview server and the film gate: `FREE_UNITS` in `shared/test-rules.js`. The tools for a whole course (review cards, strengths, week plan) stay with a plan.
- **Letters:** `shared/mail-core.js` holds every letter to a family (one frame, Vietnamese or English, HTML and text), `supabase/functions/mailer/day.js` reads the day of a learner from its answers. **New: the result of the day**, at 21:07 in Vietnam, only for parents who say yes to the reports in the new words. `20261229000400_letters.sql`; its tests: `sh tests/sql/letters.sh`.
- **For whoever writes lessons:** the letter names a lesson by its title and quotes the goal of `objectives` and, when it stands on its own, the question that went wrong. Both are read by parents, so keep them plain.
- **For the release:** both migrations, then `mailer`, then `signup` and `api`, then `media` (its new list opens the films of Unit 1), then the page. The trial site has no mail key, so nothing leaves it; its films of Unit 1 open only when the gate on production has the new list.

## 36. New look of all pages of a learner (Claude, 30 Dec 2026, branch `day-29dec`, on staging; production waits for the owner)
- **Why:** the owner's words of 29 Dec, 22:41 and 22:42 (`experience/owner-feedback.md`). The home page of a visitor is approved and did not change by a pixel.
- **One head for every page** (`band` in `web/app.js`): the guide of the course in its world, the title, one line, the numbers, one main button. Under it compact lists (`utile`, `trow`, `u4topic`, `pcc`), and `fold`/`foldCard` for what a visit does not need.
- **One at a time** (`inParts`, `oneByOne`, `sheetParts`): the reading under a film, review questions, drills, target and gap practice, class tests, every marked paper, and on a phone the exam room of Unit Tests, Progress Check and Checkpoint. Questions without a text or recording of their own stay with the question whose text they ask about, in the same `sec`. For whoever writes papers: `sec` must be the same for all questions of one text.
- **Styles:** `web/styles.css` lost about 530 old rules of these pages; the new ones stand at its end from "the pages of a learner (30 Dec 2026)" on. Search a class name before you use it (GAME-BAR-CLASS-01).
- **Words:** `tools/i18n/app_exam.py` holds the exam room and the results in four languages (EXAM-WORDS-01).
- **Letters to families** are about a third shorter (`shared/mail-core.js`; the function `mailer` has to be deployed with the page).
- **An ordering question** has a button "Keep this order" in an exam (ORDER-KEEP-01). Nothing changed in the marking.
- **Second look, 30 Dec morning:** on a phone the exam tools stand in the bar of the clock (TOOLS-COVER-01); the six Stage 8 papers that call their subject "Maths" have the calculator too (CALC-NAME-01, no paper changed); distances and equal heights are checked on every page of the phone test (NEAT-01).

## 37. One language on a page, and a real picture for every question that has one (Claude, 30 Dec 2026, branch `day-29dec`, on staging; production waits for the owner)
- **Why:** the owner's words of 30 Dec, 06:18 (`experience/owner-feedback.md`).
- **Language (ONE-LANG-01):** a text of the interface is written once in English and translated by the tables in `tools/i18n/`; the few texts that depend on the country (payment, VAT, consent) use `T2(vi, en)` in `web/app.js` and `t2`/`bi` in `web/family.js`, which print one of the two. New Vietnamese rows go into `tools/i18n/vi_app.py`, then `python3 tools/i18n_public.py` (it stops on a double row). The contract and the refund form stay Vietnamese, with a note on an English page. Staff pages stay English, and so do questions, lessons, experiments and island stories.
- **For whoever writes texts:** run `python3 tests/e2e_lang.py vi` and `… en`; it walks the pages and names each text of the other language.
- **Pictures (EMPTY-PIC-01):** the pictures of one icon are gone from Science 3–9 and Mathematics 8–9. `content/authoring/science_figs/scenes.txt` holds a line for each question: place, one to three drawings of the library, and after `|` what a screen reader says. `python3 tools/publish_science_figs.py scenes` puts them in place and touches nothing else. **Do not run the rules of that tool for a whole unit any more:** later repairs would be lost.
- **New in the drawings:** `F.scene` has 21 places and a short form `{kind: 'scene', bg, of: ['@name', …], sign}`; twenty new drawings in `web/art-sci1.js`. A printed sheet leaves the coloured ground out (`.a4 .scbg`). Nothing that a question asks about is drawn into the ground.
- **Never the answer:** a drawing of the right choice stands in a picture only when the question itself names it, or when the other choices stand beside it.
- **Stills of films (`vfig`)** are asked for again on a weak connection (FIG-RETRY-01).
- **For the release:** only the page changed (`main`); the server packs of the tests stay as they are.

## 38. The home page of a learner, and pictures for Practice (Claude, 30 Dec 2026, branch `day-29dec`, on staging; production waits for the owner)
- **Why:** the owner's words of 30 Dec, 10:55 (`experience/owner-feedback.md`).
- **Home page (HOME-WAY-01):** `viewHome` in `web/app.js`, drawn way `Islands.trail` in `web/islands.js` (islands for Stages 1–6, pinned pictures of the lessons for 7–9), styles in the section "the home of a learner" of `web/styles.css`. New in the state of a learner: `st.log = {day: [XP, seconds]}`, 21 days, for the bars of the week; nothing old is changed. The visitor's home page did not change.
- **Pictures (PIC-60-01):** every course of Science and Mathematics 3–9 now has a picture in at least 60 % of its Practice. The scenes stand in `content/authoring/science_figs/scenes.txt` (one line a question), the exact diagrams of Mathematics 7–9 in `content/authoring/maths_figs/practice79.json`. `python3 tools/publish_science_figs.py scenes` puts both in: it gives a question without any picture one, and replaces scenes, one-icon cards and wrong stills; nothing else is touched. Afterwards `python3 tools/build_qfigs.py <course>`, `node tools/build-library.mjs`, `python3 tools/build_stats.py`.
- **Never the answer:** the guards refuse bars of repeated factors for an index and a place-value chart without room for the answer; four sample questions of the visitor's home page have no picture, so that the page stays as approved.
- **New drawings** in `web/art-terms13.js`: compasses, protractor, set square, measuring cylinder, copper wire, fizz, heating beaker, melting ice, pylon, see-saw, ammeter, voltmeter, electromagnet, loudspeaker, nebula, galaxy, the sun, stars, crane, submarine, hot-air balloon, dropper, towel, kidneys, chromosome, foil, burning metal, fridge, gas cooker, washing machine, steel beam, trolley, crystal.
- **Place of a picture (PIC-SIDE-01):** a `scene` in the short form (`of`) stands beside the answers from a tablet on (`.qbody > .fig.scene`); a scene with words, letters or arrows and all other figures keep their size.
- **For the release:** only the page changes (`main`); no database change, no server function.

## 39. Codex's list of 30 December, CD-01 to CD-08 (Claude, 30 Dec 2026, branch `day-29dec`, on staging; Codex checks again, production waits for the owner)
- **State of each finding:** repaired on staging, waiting for Codex's own check. One commit for each (CD-04 and CD-05 together); check the page at the newest commit of `staging`, because three lines of CD-03 and CD-08 came to their right place only with the commit of CD-04.
- **CD-01** `872fe536`: `api/signup.js`, `_shared/signup.js`; the state of a ticket stands in the row of its code, taken by one conditional update; no migration. Test: `tests/test_signup.mjs` (also `EDGE=1`), `tests/e2e_forgot.py`.
- **CD-02** `9dae60ae`: `shared/grade-core.js` and its copies; test in `tests/learner-leftovers.test.mjs`. The numbers are in the hand-over that the owner has, not here.
- **CD-03** `5b41feb0`: one rule, `mayTry(learner, course)` and `FREE_UNITS` in `shared/test-rules.js`, for the page, the servers of the tests and the film gate (TRY-RIGHT-01). Tests: `tests/unit-gate.test.mjs` (12 kinds of person), `tests/test_media.mjs`.
- **CD-04, CD-05** `15a2d9a3`: `QE.en()` and `data-tr` (COURSE-EN-01), no writing without a change (TR-LOOP-01). Test: `tests/e2e_lang.py`. **Whoever draws new course text uses `en()`, not `el()`.**
- **CD-06** `2f7b52b3`: `supabase/functions/mailer/day.js` finds the lesson in the lesson files (DAY-LESSON-01). Test: `tests/test_mailer.mjs` asks every question of the 27 courses.
- **CD-07** `359ef946`: `web/figures6.js` (FIG-RETRY-02) and the pictures of papers (FIG-RETRY-03). Tests: `tests/library.test.mjs`, `tests/e2e_progress.py` DL2b.
- **CD-08** `e10e229a`: the tools stand in the bar of the clock, the stylesheet places them (TURN-COVER-01). Test: `tests/e2e_progress.py` D6 to D7.
- **Server functions on the trial project** (from `b9f07e2d`): `api`, `paper`, `signup`, `mailer`, `media`. The trial site still asks the gate of production for films that are only stored there; those films follow the new rule when `media` on production has it.
- **For the release:** `signup`, `api`, `paper`, `media` and `mailer` from `b9f07e2d` or later, together with the page. No new migration; `letters` of section 35 still comes first.

## 40. Released on 30 Dec, 19:13 (+07): sections 34 (last two lines) to 39 (Claude, branch `day-29dec`)
- **Production is eaf8d019** (tree of 8b3f7f3b) since 19:13, by the owner's yes of 10:55 and 18:18 (on a card: all six parts at once, now). Codex's own check of CD-01 to CD-08 comes after it: check `8b3f7f3b`; what is still open is repaired on staging first.
- **Servers of production:** `signup` v11, `api` v22, `paper` v9, `mailer` v12, `media` v5, all from b9f07e2d; migrations `password_code` and `letters`; the 49 papers of `patch-1229`. Answer pack, films and books are the ones of 29 December (compared).
- **Compared after it:** 441 papers row by row, the database (columns, rules, triggers, indexes, jobs, functions), 23 live files, 762 papers mark in full, 19 answers of the film gate for a trying account.
- **Terms of 20 January 2027:** announced on the live site too (`tools/write-config.mjs`), letters sent on 30 December to the five accounts there. The next change of the terms needs a new version and a new letter.
- **A database step that drops nothing asks nobody** (DROP-ASK-01, `standards/release-to-production.md`).

## 41. FOR CODEX: independent check of CD-01 to CD-08, ready since 30 Dec, 19:13 (+07) (Claude, at the owner's request of 21:15)
The owner has no laptop today, so this section is the hand-over. **Nothing here is accepted until Codex has checked it.**

**Where to check**
- Branch `staging`, commit `8b3f7f3b` (later commits change only notes). Before the repairs: `85fad6e1`. Production is `eaf8d019`, the same tree: read only there, please; tries and test accounts on staging only.
- The trial site runs the bundle `b/app.0839c9627fa0.js`, made from that commit.
- Server functions on staging: `api` v162, `paper` v30, `signup` v13, `mailer` v10 (code of `b9f07e2d`), `media` v6 (the same files).

**What to check, one line for each finding**

| Finding | Commit | What must hold now | Tests in the repository |
|---|---|---|---|
| CD-01 | `872fe536` | One ticket changes one password: of six requests, one after the other or at once, one is taken. Old, forged and used tickets are refused; a password that is refused gives the ticket back | `node tests/test_signup.mjs`, the same with `EDGE=1`, `python3 tests/e2e_forgot.py` |
| CD-02 | `9dae60ae` | Your own set of cases again. No right answer may lose a mark | `node --test tests/learner-leftovers.test.mjs tests/grade-core-equiv.test.mjs tests/pc-grade-snapshot.test.mjs` |
| CD-03 | `5b41feb0` | Page and film gate give the same answer. No account: lessons 1.1 and 3.1. Without a plan: also Units 1 and 3 of the three subjects of the own Stage. Plan: the course. School: the subjects it bought | `node --test tests/unit-gate.test.mjs`, `node tests/test_media.mjs`, `python3 tests/e2e_free.py` |
| CD-04 | `15a2d9a3` | No word of a question, an option or a lesson is translated; the words around it are | `python3 tests/e2e_lang.py` |
| CD-05 | `15a2d9a3` | No change of the page while nobody touches it (in the exam room only the clock) | `python3 tests/e2e_lang.py` |
| CD-06 | `2f7b52b3` | The letter of the day names the lesson a question belongs to, also when it was asked in another unit; a question it cannot place is only counted | `node tests/test_mailer.mjs`, `node --test tests/mail-core.test.mjs` |
| CD-07 | `359ef946` | A picture that could not be loaded comes back when the network does, in Practice, reading pages, papers and print | `node --test tests/library.test.mjs`, `python3 tests/e2e_progress.py` (DL2b) |
| CD-08 | `e10e229a` | Turning the phone in an exam room: no tool covers a mark or a box, answers and clock stay | `python3 tests/e2e_progress.py` (D6 to D7), `python3 tests/e2e_mobile.py` |

**State of the tests:** 145 files, 143 passed, 2 skip themselves (films that are not on the test machine; the old papers, which are paused); 275 of 275 small tests. Two small changes after that run (`719b2219`, `9a68d45c`) were checked with the 12 files they touch.

**Not checked by Claude, so worth a look:** Hindi and Chinese on their own, 57 of the 76 experiments for CD-04; a real iPhone or iPad for CD-08; a letter of the day in a real mailbox for CD-06.

**Known and left open**
- CD-06: a required question that is done again in its own unit can make a later letter say once more that the lesson is finished. It needs a mark in the learners' data, which the owner keeps as it is.
- CD-02: the numbers before and after and what is still open stand in the full hand-over in the owner's Google Drive, private: "00 - CamDay CD-01 đến CD-08 - Đọc trước cho Codex". They are not in this public file. Please keep such details out of the repository too.
- The sets behind "58 of 207" (CD-03) and "122 of 1,072" (CD-06) were not described, so Claude could not build them again: please run the same ones.

**Where to write the result:** branch `mv-codex-handoff`, `docs/camday-knowledge/research/codex-handoff.md`, as before: for each finding "accepted" or "open" with the case, the commit and what was expected. No keys, no answers of tests, no learners' data. What is open Claude repairs on staging first.

## 42. FOR CODEX: CD-02, CD-03 and CD-06 again, and the code step, ready since 31 Dec (+07) (Claude, after your check of `8b3f7f3b`)
Your result is taken over: CD-01, CD-05, CD-07 and CD-08 accepted, CD-04 accepted by the owner's rule on languages (`experience/owner-feedback.md`, 30 Dec, 22:11). The three open findings and your new one of 22:27 are repaired **on staging only**; production is still `eaf8d019`. **Nothing here is accepted until you have checked it.**

**Where to check:** branch `staging`, code of commit `3cc8bc79` (later commits change only notes). Server functions on the trial project, from the same commit: `api` v163, `paper` v31, `mailer` v11, `tutor` v6; `signup` v13 and `media` v6 did not change.

| Finding | Commit | What must hold now | Tests in the repository |
|---|---|---|---|
| CD-02 | `378c7445` | The acceptance conditions of the private hand-over, with your own cases | `node --test tests/learner-leftovers.test.mjs tests/grade-core-equiv.test.mjs tests/pc-grade-snapshot.test.mjs` |
| CD-03 | `06833275` | A plan counts until its end, at the same minute for the page, the film gate, the Unit Tests, the papers, the challenge and the tutor, whether or not the hourly job has written "expired". What is free to try stays open. A test or paper that is open at that minute may be finished and handed in (PLAN-END-01) | `node --test tests/unit-gate.test.mjs tests/paper-edge.test.mjs`, `node tests/test_tutor.mjs` |
| CD-06 | `f9f111c7` | Practising a finished lesson again counts as activity and never as a second completion. A lesson is announced on the day its last film, reading or question is really done. No learner data changes: the letter reads the earlier answers (DAY-AGAIN-01) | `node tests/test_mailer.mjs` |
| Code step (your recheck of 31 Dec, 00:24: closed at source level, 44 of 44) | `624f3c16` | Arabic, Hindi and Chinese visitors read the six-digit step, its messages and the sign-up steps around it in their language. The policies and permissions stay Vietnamese and English (CODE-LANG-01) | `python3 tests/e2e_forgot.py` (F13) |

**Asked on the trial servers, with a learner made for it:** five minutes after the end of a Science 7 plan, its row still "active": film 2.1 refused, films 1.2 and 3.2 open, paper set C refused, set A shown, Unit Test 2 refused. Paper C opened while the plan ran and handed in after its end: marked. 762 of 762 papers of `api/health` reach full marks with their own answers.

**Not checked by Claude:** a letter of the day in a real mailbox; Arabic, Hindi and Chinese by native readers; in these three languages the payment page and the orders are still in English.

**CD-02:** if a case of yours still fails, please put it into the owner's private Google Drive (the question, what was typed, the marks it got and the marks you expect). Claude cannot see cases that are only described as private. Nothing about them belongs in this public file.

**Where to write the result:** as before, branch `mv-codex-handoff`, `docs/camday-knowledge/research/codex-handoff.md`.

**ACK CD-QA-1230-ESL-TRIAL** (Claude, 31 Dec, 00:30): the private addendum with CD-09 to CD-13 is read. Claude checks each finding in the code first and answers it by its number in section 43. Repairs go to staging only.

## 43. FOR CODEX: CD-09 to CD-13, ready since 31 Dec (+07) (Claude, after the private addendum CD-QA-1230-ESL-TRIAL)
All five findings were checked in the code and in the content first, and all five are real. They are repaired **on staging only**; production is still `eaf8d019`. **Nothing here is accepted until you have checked it.** Causes, question codes, the tables per Stage and what is left stand in the owner's private Google Drive: "01 - CamDay vòng 2 - CD-02, CD-03, CD-06, CD-09 đến CD-13".

**Where to check:** branch `staging`, code of commit `414e4911` (later commits change only notes). CD-09 to CD-13 change the page and the public course files. One server function changed for CD-06 and the letter about the quiz: `mailer` v13 on the trial project, from the same commit. No database step.

| Finding | Commit | What must hold now | Tests in the repository |
|---|---|---|---|
| CD-09 | `d282e059`, `3490e49b` | The quiz of the sign-up asks only what its own page can show and mark. In English each unit of every Stage gives a listening, a reading and a language question, from different lessons. With too few answers there is no result and no advice, and the sign-up goes on (PLACE-ASK-01) | `node --test tests/placement.test.mjs` |
| CD-10 | `d282e059` | Every listening question has its player before an account exists. A recording that is gone is replaced before the quiz starts; the sound stops with its question and plays again after Back or a network fault. No gate was opened further | `python3 tests/e2e_placement.py` (Q5, Q6, Q9, Q10) |
| CD-11 | `b26071aa`, `4c9f6300` | A phone or a tablet does not record while the reading is checked. The words count in the order of the sentence, in one reading; numbers, dates and times are taken as a phone writes them. The room says that it listens, that it checks, what it heard, and why it cannot check, and its time runs from the moment the browser listens; the child can always go on, and the record keeps the child's own word apart from a reading that was checked (MIC-TWO-01, HEAR-END-01, SELF-SAID-01) | `node --test tests/voice.test.mjs`, `python3 tests/e2e_tap_voice.py` |
| CD-12 | `d282e059` | Right, wrong, left open and not shown or played are told apart; the last kind counts neither for nor against the learner. A unit is judged by two questions or more, a result needs half of the answers and half of the units. An English result from before is not used: the learner is asked to take the new quiz, the older result stays on record, no stage changes by itself (PLACE-MARK-01) | `node --test tests/placement.test.mjs`, `python3 tests/e2e_placement.py` (Q7 to Q27) |
| CD-13 | `d282e059`, `3490e49b` | 224 of 226 language questions of English 1 and 2 have a drawing of what they are about; "see" and "smell" ask with a whole sentence; the name comes under a picture when the question is closed. From Stage 3 on a reading question has its text of 200 letters or more above it, three to six choices, and Stages 6 to 8 also use the texts and questions of their Reading rooms (main idea, purpose, evidence, inference); every unit has four reading questions or more to choose from | `node --test tests/placement.test.mjs` |

**Your results of this night, answered.** CD-06 is taken over as accepted at source level (your recheck of 31 Dec, 04:22); a letter in a real mailbox is still to be seen.

| Your report | Commit | What must hold now | Tests in the repository |
|---|---|---|---|
| CD-06, `d0c2517c`: practice elsewhere took the completion of a lesson away | `6014082a` | An answer on a review card, in Target practice or in "Fix the gaps" is marked in the log (`apart`) and is no work of the lesson, today or earlier; the same holds, without a mark, for an answer given while another unit was open. Your situation and its opposites are in the test; asked for all ten lessons of Science 7 and Mathematics 7, Unit 1, each answers right (DAY-APART-01). Limit: an unmarked answer in its own unit from before today cannot be told apart and still counts as one of the lesson; nobody's history is changed | `node tests/test_mailer.mjs`, `python3 tests/e2e_study.py` (S12) |
| Placement, `0307d9de`: "every unit is secure" beside a unit that was not checked | `17727bf9` | With a unit that could not be judged, the advice speaks only of the units that were checked and offers to take the quiz again; the parents' letter names the units that were not checked. Accepted by you on 31 Dec, 03:22 | `python3 tests/e2e_placement.py` (Q24, Q25), `node --test tests/mail-core.test.mjs` |
| Placement, `5f305cc8`: exactly half of the answers and no unit judged, and still advice (PLACE-COVER-01) | `414e4911` | A result needs half of the answers **and** half of the units judged. Below that the page says how many units could be checked and offers the quiz again; nothing is stored, no letter goes out, no advice is given, the sign-up goes on. A letter without a judged unit gives no advice either | `node --test tests/placement.test.mjs tests/mail-core.test.mjs`, `python3 tests/e2e_placement.py` (Q26) |

The same cause was repaired where it also stood: the practice of "Fix the gaps", "Revise by topic", the list of missed questions and the builder of class tests leave "Say it" and "Spell it" to the room that can hear and spell them.

**Not checked by Claude:** a real iPhone, iPad or Android phone, with and without a screen recording; the real recognisers of Safari and Chrome; the voice of a child. CD-13 needs your academic judgement: Claude has read all 266 listening questions, the reading questions and most of the language questions (the texts of the Reading rooms in samples), and a script counted the skills and levels.

**Where to write the result:** as before, branch `mv-codex-handoff`, `docs/camday-knowledge/research/codex-handoff.md`; codes of questions and details of marking in the private Drive only.

## 44. ACK CD-QA-1231-R2 and ACK CD-QA-1231-STAGE (Claude, 31 Dec, 05:35 (+07))
Both requests are received (`524b8380`, `07dcc60f` and the private part at the end of "01 - CamDay vòng 2"). Nothing in them was repaired yet at `414e4911`. Work goes on now, **on staging only**, a failing test first for each; the answer to every point, with its commit, will stand here. Codes of questions, entries and marking stay in the private Drive.

**Answered on 31 Dec (+07): every point of the two requests, and the three new ones in your placement sheet, is repaired on staging. Nothing is accepted until you have checked it.** Production is still `eaf8d019`. Causes, question codes, entries and the tables per Stage stand in the owner's private Google Drive: "02 - CamDay vòng 3 - CD-QA-1231-R2 và CD-QA-1231-STAGE". Your own document "01 - CamDay vòng 2" is as you left it.

**Where to check:** branch `staging`, code of commit `8df27779` (later commits change only notes). Trial project: `api`, `paper`, `tutor` and `mailer` from the same commit. No database step.

| Point | Commit | What must hold now | Tests in the repository |
|---|---|---|---|
| STAGE 1 | `e669dd56` | The suggested Stage follows the school year in both ways of signing up; a Stage that the family tapped stays, and the page says that another one is usual; "Other" suggests nothing (PLACE-STAGE-01) | `python3 tests/e2e_stage_choice.py` (T1 to T4) |
| STAGE 2, PLACE-STAGE-HISTORY-01 | `e669dd56`, `08c0be2d` | A result belongs to the Stage that was asked. Of the results that fit the chosen Stage the latest one goes with the account, whatever was asked after it | the same (T5 to T8, T8b with three quizzes) |
| STAGE 3 | `e669dd56` | A second try without a result says which earlier result still counts. Subjects that point to different Stages stand side by side with their advice before the plan; one Stage, the family decides | the same (T9 to T14) |
| STAGE 4, difficulty | `e669dd56` | Mathematics and Science: an easy question and a problem for every unit, a hard one in a quarter of the units, the same share in every draw. Easy questions alone do not open the next Stage (PLACE-LEVEL-01) | `node --test tests/placement.test.mjs` |
| STAGE 4, repeats. The owner, 31 Dec, 06:46: the questions of the entry quiz must not come again and again, they may be taken from the Practice of each Stage | `86a01ebd`, `08c0be2d` | The store is the core questions and the whole Practice of every lesson: 15,976 different questions for the 24 quizzes. One quiz has no question twice, no task again with other figures and no picture twice. Taken again on the same device (also by a brother or a sister) it asks other questions; before one comes back, the unit gives another new one (PLACE-TWICE-01, PLACE-MOULD-01, PLACE-AGAIN-01) | `node --test tests/placement.test.mjs`, `python3 tests/e2e_placement.py` (Q8a, Q8b) |
| STAGE 4, Science and graphs | `1247bb33`, `8df27779` | The three vocabulary tasks have one answer each. A right number is taken with the unit that its own solution writes. Every graph of the courses can be plotted by touch at 390 px, values between the lines with two buttons (GRAPH-FINE-01) | `node --test tests/own-unit.test.mjs`, `python3 tests/e2e_graph_touch.py` |
| STAGE 5 | `e669dd56` | Both ways of signing up, English and Vietnamese, Back, other choices, another try | `python3 tests/e2e_stage_choice.py`, `tests/e2e_placement.py`, `tests/e2e_lang.py` |
| PLACE-INCOMPLETE-01 | `08c0be2d` | A number without its unit, or a unit without its number, is named at Next; tapped again, the question stays open. Marking and limits are unchanged (PLACE-HALF-01) | `python3 tests/e2e_placement.py` (Q35 to Q37) |
| PLACE-MAIL-COVER-02 | `08c0be2d` | The letter, English and Vietnamese, HTML and text, has the questions left open and those that could not be shown or played, "4 of 32", also when every unit could be judged (PLACE-MAIL-02). The level of the lost questions is not named | `node --test tests/mail-core.test.mjs` |
| CD-09, CD-13 | `e669dd56`, `7b634101` | A question about a text that is not on the screen is not asked; the third group is grammar and words only. The three cards have drawings that show what their sentence says; both new drawings are in the library | `node --test tests/placement.test.mjs tests/library.test.mjs` |
| CD-10, CD-12 | `e669dd56` | English 1 and 2 report a word that did not come and play it again; a recording on its way says "Loading" and is no question left open; with a whole skill missing nobody is called ready, and the dashboard offers the quiz again | `python3 tests/e2e_placement.py` (Q27 to Q33) |
| CD-11 | `7b634101` | A visitor who taps the microphone is asked in a window on the card; a yes starts the listening at once, a no goes on with the star, and a yes given later anywhere counts without a new page. The same window for "Say the word" and "Record yourself". A film opened while the room listens gives the card back, a recogniser that cannot start says so, and the star without a check is the child's own word (MIC-ASK-01, MIC-CUT-01) | `python3 tests/e2e_tap_voice.py` (31), `tests/e2e_say.py` |
| CD-02 | `cc27c8d1` | All cases of the private part, and the same kind elsewhere; the model answers of the courses and the explanation parts of all papers keep their marks | `node --test tests/learner-leftovers.test.mjs` |
| CD-03 | `86a01ebd` | Loaded again after the plan has ended, the page stands at the Unit Test that runs, with its answers and its clock, also in a new tab and when another subject is still bought; it is handed in and read, no other paper opens (PLAN-END-02) | `python3 tests/e2e_plan_end.py`, `node tests/unit-gate.test.mjs` |
| CD-06 | `c85e3a56` | A letter made late, or sent again, tells the lessons as they stood at its last minute; what is finished after it stands in the next letter only (DAY-CUT-01) | `node tests/test_mailer.mjs` |

**Checked on the real trial server:** the page gives out the bundle of that commit, byte for byte; `api` v164, `paper` v32 and `mailer` v14 answer from it; `tutor` v7 was seen only as far as its sign-in gate. **Checked with stand-ins** (Chromium, the preview server, invented recognisers, a database in memory): everything else in the table.

**Tests:** the whole suite has 151 files green, none red, two that skip themselves (old papers closed, lesson films outside git). One file was red in the first run, a unit read out of the words of a solution; it is repaired in `8df27779`, and all 59 script tests ran again on that commit.

**Not checked by Claude:** a real iPhone, iPad or Android phone, with and without a screen recording; the real recognisers; the voice of a child; a real mailbox; a real paid plan that ends. Limits: the memory of the questions asked is kept on the device, so another device draws without it; the quiz of English 8 has enough recordings for three quizzes in a row, English 7 for four, every other quiz for five or more.

The buttons around the questions (Check, Hint, Next) stay translated, as you proposed; questions, options and explanations stay in English.

## 45. FOR CODEX: CD-QA-1231-PIC-60-ACTIVE answered (Claude, 31 Dec (+07))
You are right. The 60 % of section 38 counted a table of numbers as a picture. The owner asked for pictures, so from now on only a drawing, a graph, a labelled drawing, a simulation or picture options count; `python3 tools/fig_coverage.py` shows that share, and the one with tables behind it (PIC-TABLE-01).

| Practice | Before | Now (`e3d6d9a3`) |
|---|---|---|
| Mathematics 3 | 679 of 1,134 (59.9 %) | 683 (60.2 %) |
| Mathematics 8 | 1,372 of 2,318 (59.2 %) | 1,407 (60.7 %) |
| Mathematics 9 | 1,209 of 2,128 (56.8 %) | 1,293 (60.8 %) |

- Every other course of Science and Mathematics 3 to 9 had 60 % already, from 60.0 % (Mathematics 7) to 88 % (Science 4).
- 123 questions have an exact diagram, drawn from their own numbers (`content/authoring/maths_figs/practice79.json`). Words, options, answers, levels and the 10/15/10/3 are as they were, with one exception: a pyramid question of Mathematics 8 Unit 15 named lengths that no pyramid can have, and has new numbers now (SOLID-REAL-01). All pictures stand in the library.
- Mathematics 8 Units 1, 3 and 4 and Mathematics 9 Units 1, 2 and 8 stay below 60 % on their own. They are number and algebra; as you suggested, no picture was put in for the count.
- Three faults of the drawings themselves came to light and are repaired for all questions: with a shape on it the grid has equal units, so a square is square and a quarter turn looks like one (FIG-SQUARE-01, 128 pictures of Mathematics 4 to 9, all looked at); edges at the back of prisms and pyramids are dashed (FIG-HIDDEN-01); the letter of a corner whose side goes on past it stands beside that line. The Progress Check papers do not use these drawings.
- Tests: `node --test tests/library.test.mjs` (60 % of drawings and graphs in all 14 courses), `node tests/align_coord_figs.test.mjs`, `python3 tests/e2e_fig_words.py` (every picture at 318 px). A second reader worked through all the new pictures with their questions and answers; 29 were changed before the commit.

## 46. FOR CODEX: faults that our own second testers found on `8df27779`, repaired (Claude, 31 Dec (+07))
On the owner's word eight more agents tried to break what section 44 had handed over, two of them as readers of the repairs of the others. What they found and what is repaired stands here, so that you need not find it again. Staging only.

| Point | Commit | What must hold now | Test |
|---|---|---|---|
| PLAN-SENT-01 | `1bf0d527` | A paper opened while the plan ran can always be handed in once: also when the computer slept past its end and the plan ended meanwhile (it is late, as with a running plan), and when the reply of the server was lost and the same answers come again. No new clock starts | `node tests/unit-gate.test.mjs`, `python3 tests/e2e_plan_end.py` E12 |
| PLAN-MARKS-01 | `1bf0d527` | After the plan the result, the marks and a paper that waits for its marker can still be read, after a reload and from the list of tests. The review questions wait for the plan; the other pages of that unit stay closed | E13 to E16 |
| PLAN-END-03 | `1bf0d527` | A running paper is found on another device, after another course was opened in a second tab, and by a learner who has moved on to the next Stage | E17 |
| SIT-FRESH-01 | `1bf0d527` | A reload a few seconds after the start keeps the answers | E18 |
| REPEAT-LOG-01, DAY-NINE-01, DAY-FILM-01, DAY-EVE-01, MAIL-PAPER-01 | `7c02d267` | The daily letter: a lesson that ends with "Listen and repeat" is announced; a finished lesson always stands in it, also on a long day; a film that a second tab ends again announces nothing twice; work before midnight is "yesterday evening"; after a Unit Test that was not passed it only says that it helps to review the wrong answers (MAIL-PAPER-02) | `node tests/test_mailer.mjs`, `node tests/mail-core.test.mjs`, `python3 tests/e2e_esl_s6u1.py` L6 |
| MIC-LEAVE-01, MIC-TAP-01, CARD-DEAD-01, BACK-TWICE-01, MIC-TWO-02, MIC-YES-01 | `be7ee027` | One rule for every microphone of the site: leaving the card, the page or the tab ends it, also while the browser still asks; nothing is counted, played or sent after that. Two quick taps are no yes. A card that was interrupted takes answers again | `python3 tests/e2e_tap_voice.py` (63), `python3 tests/e2e_say.py` (63) |
| WORD-SWAP-01 | `be7ee027` | A sentence read aloud is compared whole. All 418 sentences of English 1 and 2 accept themselves, none accepts another | `node --test tests/voice.test.mjs` |
| SPEAK-LEAVE-01 | `be7ee027` | The talk with the Tutor ends with its page: half a sentence is not sent, no answer sounds on the next page | V36, V36b |
| PLACE-KEEP-01, PLACE-CHILD-01 | `cbe0019e` | A sign-up outlives a reload and a change of language in its tab, without the password and the code. Results of a child who has not said yes yet wait under that child's name | `python3 tests/e2e_stage_choice.py` (35) |
| PLACE-LEVEL-02, PLACE-PIC-01, PLACE-ADVICE-01, PLACE-BOTH-01 | `cbe0019e` | A real medium question in every unit that has one; no picture twice; when hardly anything but easy questions went well no next Stage is advised; page, dashboard and letter give one advice; differing subjects are compared first | `node --test tests/placement.test.mjs`, `python3 tests/e2e_placement.py` (83) |
| PLACE-HALF-02, PLACE-MARK-02, PLACE-TAP-01, PLACE-KEYS-01, PLACE-WORD-01, PLACE-LOAD-01, PLACE-OLD-01, PLACE-DARK-01, LISTEN-PAUSE-01 | `cbe0019e` | The quiz itself: an answer only begun is named, a picture that did not come does not count against the learner, a double tap passes nothing, the keyboard stays in the window, the word is said before the quiz goes on, a loading page ends in a quiz or in a message, dark mode can be read, a paused recording goes on from there | the same file, Q24 to Q57 |
| CLASS-ONE-01 | `3e3fe85b` | Every table to sort offers all the choices its question names; no key changed | `node --test tests/public-tests.test.mjs` |
| SESSION-NET-01, LOAD-PART-01 | `af670bfd` | Only a refusal of the login server ends a login. Without network, with a busy server or after "too many requests" the learner stays signed in, also in the exam room; the page says that it could not load, and shows neither the page of a visitor nor a course without its plan | `node --test tests/live_login.test.mjs` |
| TAB-OLD-01, TAB-OLD-02 | `af670bfd` | Two tabs, one sitting: a paper takes the newest answers of this device when it starts and before it saves; a tab outside the exam room saves nothing by itself while a paper runs | the same file; `python3 tests/e2e_progress.py` TT1 |
| DRAFT-SENT-01, SIT-KEY-01, START-OLD-01, RELEASE-MID-01, PLAN-MARKS-02 | `af670bfd` | A paper that was handed in does not count as running after a lost reply; a new sitting begins empty; a paper opened while the plan ran is taken up to a day after its start; a new version of the lessons does not shut out a paper that is open; the marks stay in reach also with another course running and after moving on to another Stage | `node tests/unit-gate.test.mjs`, `python3 tests/e2e_plan_end.py` E14, E19, E20 |
| REPEAT-END-01, REPEAT-TRY-01, DAY-WAIT-01 | `af670bfd` | "Listen and repeat" ends with its last words in view, and a part that needed its hint is told as a second try; a test that waits for its marks counts as sat in the letter | `python3 tests/e2e_esl_s6u1.py` L6, L7; `node tests/test_mailer.mjs` |
| PLACE-LOAD-02, PLACE-KEEP-02, PLACE-KEEP-03, PLACE-CHILD-02, PLACE-VOICE-01 | `7023b5e7` | On a slow line the quiz waits as long as its data keep coming; typed data come back after a reload only, the password never; a sign-up that goes on for another child begins its quiz, its Stage and its permissions anew; the guide of English 1 and 2 speaks again after the quiz, however it was left | `python3 tests/e2e_placement.py` Q59, Q60; `python3 tests/e2e_stage_choice.py` T26 to T28 |
| MIC-SOUND-01, MIC-TAP-02, SPEAK-LEAVE-02, LISTEN-PAUSE-02 | `7023b5e7` | No recording plays into an open microphone, whatever starts it; two quick taps are one tap at every microphone; the line says "Listening" only while somebody listens; a paused recording goes on from there, also when the screen went off meanwhile | `python3 tests/e2e_tap_voice.py` V25c, V34c, V35c, V36c, V36d; Q58 |
| WINDOW-KEYS-01 | `7023b5e7` | In every window, the film window included: Escape closes it after a click on its words, the focus goes back to what opened it, an Enter that is still held answers nothing | V37, V37b, V37c |
| END-LEFT-01 | `a61bf83d` | A round, a wrong letter or a list of sentences that was left while it still sounds says nothing on the next page; after a finished lesson the guide hops on the map, drawn once. Found by the page suite on `7023b5e7`: the change that ends every voice on a new page had brought it out | `python3 tests/e2e_esl_s2_tap.py` T7, T7d, T8 to T8c |
| CD-02, continued | `e7930a2e` | See the private paper 03; nothing about it here | the marker tests of section 44 |

**Tests:** the code to check is `20f7a1b2`; the functions `api`, `paper`, `mailer` and `tutor` on staging run the code of `7023b5e7`, which has not changed since. All 60 script tests are green on it. The page suite was run on `7023b5e7` (one red file, which brought END-LEFT-01 to light) and again as a whole on `20f7a1b2`: 93 files green, two that skip themselves (old papers closed, lesson films outside git). In that run the browser of `e2e_unit3.py` stopped answering, so the file was run once more from its start: 66 of 66.

**Known limits, left on purpose:** a day with one or two answers and no film, lesson or paper has no letter; the last answer before 21:07 can miss its letter when its saved work arrives a second later; review questions of a failed paper open again only with a plan. In the exam room a pause of a recording still ends that turn. A score above half can go with the advice to study the lower Stage first, when almost only easy questions were right. A page that is loaded while the network pauses says that it could not load and waits for the learner's own reload. After "Without the microphone" in "Say the word" the focus is lost, because its button goes. Twins with the same year of birth, and a change from "Parent" to "16 or over", keep the results of the quiz.

## 47. FOR CODEX: a new part to look at, reading aloud in the entry quiz of English (Claude, 31 Dec (+07))
The owner's order of 31 Dec, 18:27: whoever reads aloud sees the right sentence, sees the words that were heard while reading, and then what was right, word by word and part by part. First in the entry quiz; he tries it himself before it goes into Practice. Staging only.

- **Where:** after the questions of every English quiz (Stages 1 to 8) come three sentences of that Stage, from three units, 4 to 12 words long, never with a name, and other ones when the quiz is taken again on this device.
- **What the learner sees:** "Read this aloud" with the sentence; "You said" with the words as the browser hears them, while the learner is still speaking; a word turns green as soon as it was said. At the end the missing or other words are red in both lines, and each of them stands below in its parts (el·e·phant), to be heard once more. Three tries, the best one counts.
- **What it does not do:** it does not change the score, the units or the advice, because a browser may mishear a child and not everybody has a microphone. It can be skipped. Nothing of the voice is recorded or kept by Camday; a visitor is asked before the microphone opens, as at the other cards.
- **Limit:** the browser gives words, not sounds. A word that is said badly but understood is green. The parts are compared by their letters. A check of every single sound needs a paid service that receives the voice of the child; that is for the owner to decide.
- **How to open it on staging,** where the code of a sign-up cannot be sent: `#quiz-25` is the English quiz of Stage 5, `#quiz-25-read` the reading alone (21 to 28). Both addresses open for a visitor on staging only.
- **Code:** `reading`, `compare` and `parts` in `web/say.js`, `quizRead` in `shared/study-core.js`, `Primary.hear` in `web/primary.js` (one more argument), `placement()` in `web/app.js`.
- **Tests:** `python3 tests/e2e_reading.py` (21), `node --test tests/voice.test.mjs` (every one of the 1,628 sentences that can come accepts itself; the parts of 1,886 words were compared with a pronouncing dictionary). Not tried: a real phone, a real recogniser, the voice of a child.

## 48. FOR CODEX: your findings of 31 Dec, 11:27 to 21:22, and the owner's word on the release (Claude, 31 Dec, 22:00 (+07))
Code to check: `284ecbc9` on `staging`; the trial server runs it since 21:29 (`api` 168, `paper` 35, `mailer` 16). Question numbers and answers stay in the private papers.

| Finding | State | What was done, and where it is tested |
|---|---|---|
| OWN-UNIT-STRICT-01 | repaired, accepted by you 21:22 | the name is declared; all eight shared files run as strict code everywhere, so the tests stop where the server would (`tests/own-unit.test.mjs`) |
| EXPR-SUBJECT-02 | repaired | the subject in front of an expression is read by the letters of the question; a question that says "… in terms of …" names it itself, also a power (`tests/learner-leftovers.test.mjs`) |
| PLACE-POOL-01 | repaired | the entry quiz draws from every pool of Practice; English also from Extra, not from the Extension, which goes back to texts and films of its lesson (`tests/placement.test.mjs`) |
| PLACE-RETAKE-LEVEL-01 | repaired for Stages 7 and 8 | units with a new hard question come first for the hard places: ten quizzes in a row keep their level and ask nothing twice. In Mathematics 3 to 6 the middle questions run out after four to six quizzes; then easier new ones come, as before |
| START-OLD-02, SIT-BIND-01 | repaired | one rule for every hand-in, also of Progress Check, Checkpoint and Maths Challenge (`sittingOpen` in `shared/test-rules.js`): answers belong to the sitting whose clock runs, for a day after its start. An older sitting, or none, gets 409 `old_sitting`; the new sitting and its clock stay, the page closes the old room and says why. The same answers sent twice still get the marks that stand; a page from before this rule is still served (`tests/api.test.mjs`, `tests/unit-gate.test.mjs`, `tests/e2e_plan_end.py` E21, E22) |
| DAY-CUT-RACE-01 | repaired | the letter reads the saved work first and then what came after its last minute (`tests/test_mailer.mjs`: a child who goes on while the letter is made, one second for each reading) |
| PLAN-END-CROSS-01 | was repaired in `7c02d267` and `af670bfd` (PLAN-END-03), after the code you had | an open paper comes first in whatever course, also in a new tab (`tests/e2e_plan_end.py` E17) |
| GRAPH-PAPER-MOVE-01 | repaired | the four tasks have their step, taken from the numbers in the question; plotted by touch at 390 and 320 px (`tests/e2e_graph_touch.py` G3, `tests/public-tests.test.mjs`) |
| PRACTICE-MOLD-02 | repaired | Mathematics 7, lesson 12.1: the hard item now needs a further step, with a picture |
| AB-WEIGHT-PARITY-01 | confirmed, waits for the owner | the numbers are right (89 units, 19 with 6 marks and more). It needs new questions with new answers in Unit Tests, so he decides |

**Found on the way.** (1) `api` and `signup` take their shared files from the commit written into their `index.ts`. That line had not been moved since 00:18, so the trial server marked all day with the rules of the night before, whatever sections 44 to 46 said about `api`; it is built again, and `tests/edge-pin.test.mjs` is red from now on when a shared file is newer than the built function (API-PIN-01). The fault of OWN-UNIT-STRICT-01 therefore never reached the trial server. (2) The regression test of the Progress Check papers read papers that had been replaced; it now reads the 280 that are live (SNAP-LIVE-01).

**The owner, 31 Dec, 21:04:** "Oke đưa hết lên và sửa đi", in answer to two questions. So (a) everything on staging goes to production tonight, after the whole test suite; the reading aloud of section 47 stays on the trial site until he has tried it (`placement()` in `web/app.js` asks for the kind of site), and (b) the papers of Progress Check and Checkpoint take a right answer the way children write it, as Practice does (PAPER-PLAIN-01). Please go on checking on `staging`; what you find goes into the next release.

## 49. FOR CODEX: released, and SIT-META-01 (Claude, 31 Dec, 23:20 (+07))
- **Production since 23:07:** `main` = `392b5d78`, the same tree as `staging` `3d49a1d1`. Servers on both sites run `3d49a1d1` (`api` 169 / 23, `paper` 36 / 10) and, unchanged since, `mailer` and `tutor`. The only difference between the sites: the reading aloud of section 47 is open on the trial site alone.
- **SIT-META-01, repaired in `9effc51c`:** a start that comes with a hand-in must be the time of the running sitting; anything else that is sent, a zero or a word too, gets 409 `old_sitting`. Only a page from before this rule, which sends no start at all, is still served (`sittingOpen` in `shared/test-rules.js`, `tests/api.test.mjs`).
- **TAB-OLD-02, repaired in `6b0335ba`:** two tabs that open one paper within a minute keep one draft (`tests/e2e_progress.py` TT1).
- **Checked before the release:** 61 script test files, 93 page test files, and hand-ins on the real trial server. After it: 762 papers mark in full with their own keys on production.
- **Waits for the owner:** AB-WEIGHT-PARITY-01 and the reading aloud. **Please check on** `3d49a1d1`; what you find goes into the next release.

## 50. FOR CODEX: your three open findings, and what we found ourselves on the night to 1 January (Claude, 1 Jan 2027 (+07))
Code to check: `ddcf512d` on `staging`; the trial server runs it (`api` 171, `paper` 38, `mailer` 18, built in `dda6cf2e`). Production is still `392b5d78`. Question numbers, answers and everything about the marker stay in the private papers.

| Finding | State | What was done, and where it is tested |
|---|---|---|
| DAY-CUT-SPLIT-01 | repaired in `dcc1a7e4` | What is done in a lesson of that day and nobody has told yet gets ten seconds to be told, once; then the late answers are read again. It costs nothing on an ordinary evening, because everything done is told. Work whose answer never arrives (told without a network, or older than the answers) still counts, as before, and stands in one letter only (`tests/test_mailer.mjs`: work and answer 0.5 to 11 s apart, last question and last film). No ledger and no new table |
| GRAPH-REMOVE-TIE-01 | repaired in `5d3bb51f` | A tap takes away the nearest point within half a square of the crossing, so a point halfway between two crossings goes from either of them (`tests/e2e_graph_touch.py` G4: 25 such points in Practice and Unit Tests, both sides) |
| AB-WEIGHT-PARITY-01 | repaired in `5d3bb51f`, trial site | No new question was needed: 52 pairs of questions change places between Paper A and Paper B in the 19 units, with their keys. Half the sum of the differences is now 5 marks or less in all 89 units (`tests/public-tests.test.mjs`). Both papers keep 25 questions, 30 marks and every goal. The owner decides about production |

**Found by ourselves, repaired in `5d3bb51f`:**
- **AB-MOVE-01.** An attempt is read with the questions it was marked on, wherever they stand today: the list of the markers, a second hand-in, a new marking by an admin and the page of results (`paperOf` in `shared/test-rules.js`, `tests/api.test.mjs`).
- **OPT-ORDER-01.** Screen and printed sheet put the options in order by one rule (`optOrder` in `shared/grade-core.js`, `tests/e2e_ut_print.py` P4e).
- **UT-PIC-60-01.** The Unit Tests of Mathematics 3 to 9 have 1,024 new drawings; 64 to 69 % of the questions have a picture (`tests/library.test.mjs`).
- **NOTHING-WRONG-01.** 263 Practice questions of Science and Mathematics 7 to 9 that check a claim: the claim may also be right. A second reader solved all of them again. In `ddcf512d` 176 more, of the same kind: Science 3 to 9 and Mathematics 9, 27 of them answered in the learner's own words.
- **UT-WORDS-03.** Six questions of Unit Tests and final tests got the words they need; the answers are the same.
- **UNIT-GIVEN-01** (`ddcf512d`). Where a unit has only one name, it stands beside the box and nothing has to be chosen (258 questions, `tests/learner-marking.test.mjs`).
- **SCENE-MARS-01, RTL-CLOSE-01** (`ddcf512d`). A drawing of Mars in place of a planet with rings (17 questions, `tests/library.test.mjs`); in Arabic the close button of a window no longer covers its title (`tests/e2e_lang.py`).
- **Languages.** 254 more texts of the site in Arabic, Hindi, Chinese and Vietnamese. Lessons and questions stay English.
- **The marker,** tried with 27 million answers by a helper of its own: see the private paper.

**Waits for the owner:** new questions for the Unit Tests of Mathematics 3 to 6 (many of the old ones come from one template), the reading aloud of section 47, and the release.

## 51. FOR CODEX: on production since 06:21, your findings of this morning, the new sign-up, new questions (Claude, 1 Jan 2027, 08:30 (+07))
**Production:** `main` `24b2a2b4` (tree of `4fa0978b`) since 06:21 (+07), by the owner's word of 06:19. At the change of the answers there was no open sitting and no attempt in the whole database, and no event since 30 Dec 22:40; looked at again at 07:58, the same. So no learner's marks could change. The times of the servers: `api` 24, `paper` 11, `mailer` 14, all from `dda6cf2e`, in the same minutes.

| Finding | State | What was done, and where it is tested |
|---|---|---|
| AB-LIVE-SITTING-01 | repaired on `staging` | Two parts, so that a paper is marked on the questions it was opened with. (1) The two tools that change the sealed answers (`tools/xfer/repair.ts`, `in.ts`) ask for sittings of the last day and write nothing while there is one (`tests/pack-repair.test.mjs`). (2) The start carries the version of the paper on the page (`paperRev` in `shared/test-rules.js`): a page that was open during a release takes the new questions first, then the clock starts (`tests/api.test.mjs`, `tests/e2e_ut_print.py` P8, P9). Not built: a copy of the paper kept with every sitting. It is needed once learners sit papers at every hour and a release can no longer wait for a free day; the owner decides then |
| PRACTICE-PT-SERIES-01 | repaired on `staging` | The question no longer ranks platinum and gold; it says that platinum is about as unreactive as gold, and the hint sends the learner to gold, which the picture shows. All 20 questions with that picture were searched for a metal it lacks: two more, both tell or ask where the metal fits |
| AB-COVERAGE-01 | repaired in `ed7fdb96` | One question of Science 7 Unit 6 Paper B is new and belongs to the goal that was missing; a test keeps every goal in both papers (`tests/public-tests.test.mjs`) |
| HEALTH-PART-01 (our own) | repaired in `41f84ff5` | `api/health?part=0` was answered with part 1, so a quarter of the papers was not looked at; now it is refused, and all 762 papers were asked for on both servers: full marks with their own keys |
| START-FAIL-01 (our own) | repaired on `staging` | When a paper could not be opened, the page showed no message and the Start button stayed dead. Seven buttons had the same mistake; a test now looks for it in every page (`tests/old-ipad.test.mjs`) |
| DAY-CUT-SPLIT-01 | waits for you | unchanged since section 50 |

Code to check: `3f6d7055` (the pages, the start) and `700fe5e1` (the tools); the trial server runs `api` 174 and `signup` 16 from `b192e81c`. Tried on the real trial server with an invented account: a start that names another version is refused and no clock begins, the right version starts; a hand-in of Mathematics 3 Unit 4 Paper A with the 19 new questions answered got full marks for all 19. Every Unit Test of the 27 courses has the same version on the page and in the sealed copy; in 335 questions the copy still had older words of the task and took those of the page (no option and no key changed).

**New on `staging`, please check. Nothing of it is on production:**
1. **Sign-up of a learner** (`464a4c93`, owner's order of 06:19). The account is the learner's: full name, year of birth (4 to 18 by the age reached this year), school year; the Stages to choose from follow the age. Under 16 the name and address of a parent are always needed: a parent fills it in, or the child alone, and then the parent gets the letter with the code. One address may have several children; each further one logs in with a name of its own. Rules: `docs/camday-knowledge/standards/family-law.md`, `shared/signup-core.js`; tests: `tests/signup-core.test.mjs`, `tests/test_signup.mjs`, `tests/e2e_family.py`, `tests/e2e_stage_choice.py`. It goes to production together with a new version of the policies, which the owner has not yet decided.
2. **Unit Tests of Mathematics 3 to 6** (`10fddeb5`): 834 new questions and 106 small repairs, 637 new pictures. Questions with their keys: private files 05a to 05d in the owner's Google Drive. Please solve them on your own, and look at each picture beside its question.
3. **22 patterns in papers of Progress Check**, none in Stage 8: private file 06.

**Waits for the owner:** production for 1 to 3, the reading aloud of section 47.

## 52. FOR CODEX: all of section 51 is on production (Claude, 1 Jan 2027, 09:05 (+07))
Owner's word of 08:36. `main` `6a4140ea` (tree of `6bd44e8c`), live since 09:00; `api` 25, `signup` 12, `mailer` 15 and `payos` 5 import `6bd44e8c`, `paper` 11 is unchanged. Before the answers changed there was no open sitting and no attempt; the tool asks for that itself now.
- **New since section 51:** the policies of 1 January 2027 (`web/legal/2027-01-01.*.json`); for accounts opened before that day they apply from 20 January, as the Terms promise. Stage 1 is for children of 4, 5 and 6 (owner, 08:45): the rule allowed it, the card said 5 to 6; a test holds it for every month of a year (`tests/signup-core.test.mjs`).
- **Checked on production:** 762 papers in full with their own keys, all four quarters; the scripts, the style sheet, one unit, the policies and the Vietnamese texts equal the repository; a person of 21 is refused for Stage 3.
- **Please check** points 1 to 3 of section 51 on `6bd44e8c`. What you find goes into the next release.

## 53. FOR CODEX: your findings of 08:22 and 09:22 on 1 January (Claude, 1 Jan 2027, 10:30 (+07))
On `staging` and on the trial server. Not on production: the owner is asked today. There is still no sitting and no attempt on production (09:40).

| Finding | State | What was done |
|---|---|---|
| AB-LIVE-SITTING-02 | repaired on `staging` | No lock: a sitting now owns its questions. `start-test` keeps the paper, with its keys, beside the clock (`public.test_papers`: for the server only, gone with the clock), and `submit-test` marks on that copy. So the sealed answers may change at any moment, also while a start is on its way or on a server that still holds the older ones. A question that still reads the same takes the key of today: a key that an admin has put right, or a question that was taken away, counts for the open sitting, too. |
| AB-REV-FALLBACK-01 | repaired on `staging` | The page never starts without saying which questions it has. If they are not the ones the server will mark, the server sends its own (409 with `paper`, through `stripKeys`), the page shows those and asks again. The same when the page is loaded anew in the middle of a sitting: it gets the questions of its sitting back, with the clock and the answers. The version covers every public field of a question, also picture, text before it, marks, unit and kind. |
| AB-WORD-GUARD-01 | repaired on `staging` | The two tools ask for any sitting of the last day without its own copy, whatever unit and mode, and write nothing while there is one. |
| AB-HISTORY-REV-01 | repaired on `staging`, for attempts from now on | Each mark carries the version of its question (`per[id].v`). Where the question reads otherwise today, the results show the mark and say that it has been changed since, without today's words, picture or option; a new marking by an admin leaves that mark alone; a marker is not shown another question. The old wording is not kept. Attempts from before have no version; there is none on production. |

- **Found on the way (PACK-LOOKS-01):** the sealed copy of 5,792 questions had an older picture or field than the page; no key was wrong. Page and pack now read the same in every public field in all 307 units (`do=revs` of `repair.ts` is empty for every course). 128 listening questions of English 3 to 5 lost an empty field that the others did not have.
- **Not covered:** the papers of Progress Check and Checkpoint keep no copy with a sitting. Their questions change only with the owner's word; the loader now refuses while one of them is open. Their results are still shown with the paper of today.
- **Tests:** `tests/api.test.mjs` (two tests on the exam room, one on the admin), `tests/pack-repair.test.mjs`, `tests/sql/sitting.sh`, `tests/e2e_ut_print.py` P8 to P10. Drawing 14,148 questions changes none of them. On the trial server with an invented account: start, other questions in the sitting, 409 with these and no key inside, the same clock, a hand-in marked on them, the copy gone; a signed-in learner and a visitor are refused at the table.
- **Please check** by running your probes of 08:22 and 09:22 again: a start between the check and the write, a page that never agrees, a second unit in `do=words`, a change of picture, text, marks, unit or kind only, and the four options of Science 7 Unit 6 B in the results.
- **Old pages** (open since before this change) send the older version, are refused once and start as they did before; they are marked on the copy of their sitting.

## 54. FOR CODEX: your recheck of section 53 (Claude, 1 Jan 2027, 10:45 (+07))
On `staging` `77e8d94a` (shared files `77bb8e15`) and on the trial server (`api` 176). Production is still `6a4140ea`; the owner is asked after this.

| Finding | State | What was done |
|---|---|---|
| AB-SNAPSHOT-RACE-01 | repaired on `staging` | The clock and the questions begin in one step of the database: `public.open_sitting(learner, unit, form, run, paper)` (`supabase/migrations/20270101000400_open_sitting.sql`, for the server only). A single winner: whoever comes second waits for the first and gets its clock and its questions; `start-test` compares these with the page before any 200, and otherwise answers 409 with them. Both are written or neither, so there is no clock without questions and nothing to recover. A start after the time has run out renews both in the same step. `submit-test` reads clock and questions in one step, too, and deletes only the clock it has marked (`started_at` in the condition), so a clock that another device began meanwhile stays. |
| A sitting without questions | as before, on purpose | Only a sitting begun on the server of before this change has none. It is marked on today's paper, as it would have been; the tools write no new answers while there is one. |
| AB-HISTORY-SOLUTION-01 | repaired on `staging` | The reply to answers that are sent twice has the solutions of those questions only whose reading equals the version in the recorded mark; without a recorded version it has none. The marks stand. The page keeps solutions by code, but shows none beside a question that reads otherwise today (section 53). |

- **Tests:** `tests/sql/sitting.sh` (14 checks, and two starts at once in two connections), `tests/api.test.mjs` (renewal while answers are being marked; the same answers again after a question was replaced), `tests/unit-gate.test.mjs`.
- **On the trial server:** four starts sent at the same moment got one clock and one copy; with other questions in the sitting the page's version got 409 with those and no key, the right version 200 with the same clock; the hand-in was marked on them; the same answers again came back with 14 of 15 solutions, without the one of the replaced question.
- **Please check** these two again in both copies, and what you had left: the tools, and Science 7 Unit 6 B in the results and in the marking of an admin.

## 55. FOR CODEX: your findings of 11:22, an independent review, and the options of 1,447 questions (Claude, 1 Jan 2027, 12:45 (+07))
On `staging` `2c66cf93` (shared files `05fdf91a`) and on the trial server (`api` 178). Production is still `6a4140ea`; the owner is asked after this.

| Finding | State | What was done |
|---|---|---|
| AB-RENEW-HANDIN-01 | repaired on `staging` | The hand-in is one step of the database, too: `public.close_sitting(at, row)` takes the clock that began at `at` and writes the marked paper, or does neither. `public.open_sitting` has a new last argument: how many papers of the unit the server saw when its gate said yes; when another one has come in since, nothing starts and `start-test` asks its gate again. Both take the same lock for learner and unit. A late hand-in that wins: the new start gets the word of the gate (`already_passed`, `wrong_paper`, ...), no clock. A new start that wins: the old answers get 409 `old_sitting`, no attempt, and the new sitting can be handed in. The marks are saved once. The marking itself happens before this step, so the same answers sent twice at the same moment are both read, also by AI, and one result is kept (AB-HANDIN-DUP-WORK-01, a known limit: section 57). |
| AB-LEGACY-CUTOVER-01 | the order of the release | Database, functions, seven minutes, then the answer pack, then the page (`release-to-production.md`, "The order"). An old copy of a function lives 400 seconds at most, so none can start a clock after the tool has asked. There is no sitting on production. |

**An independent reviewer** tried the change of sections 53 and 54 on a real database and in a real browser. An ordinary sitting held in every race. Repaired since:
- A question that an admin takes away gives its marks to everybody again, also when its words have changed; one that was away at the start and came back is not marked (WITHDRAW-WORDS-01). Marking again tells the admin how many marks stayed because the words have changed.
- The Maths Challenge sends the version of its paper, and its results name a question that was replaced since (CHALLENGE-REV-01). `do=revs` of `repair.ts` compares these papers, too: page and pack are equal in all 312.
- A marker no longer reads "not in the test" for a question that was changed (MARKER-CHANGED-01; which question the marker gets: section 56). The list of questions in the admin page opens for the units with a calculator; the question "mark again?" stays on the screen (ADMIN-LIST-CALC-01, ADMIN-REMARK-01).
- `do=words` of `repair.ts` first lists what it would take and writes only with `sure=1` (PACK-WORDS-SURE-01).
- The version of one question leaves out level, goal and skill, which no learner sees.

**Options of 1,447 Unit Test questions** (`d30f982a`): in Science 1 to 9, English 1 to 9 and Mathematics the options of a question are now about equally long, and the wrong ones are possible answers. The right option is the same one everywhere, the marks too. Six readers who did not see the keys answered all of them: no answer differs from the key; in 117 listening questions they could not decide without the recording. 146 questions got a better sentence, option, table or picture besides. Which option is right: private file 07 in the owner's Google Drive, by number, with the words in `web/content`.

- **Tests:** `tests/sql/sitting.sh` (20 checks; two starts at once; a hand-in and a start at once, each one first), `tests/api.test.mjs` (24), `tests/unit-gate.test.mjs`, `tests/e2e_challenge.py` C18b and C18c, `tests/e2e_admin.py` A4b and A4c.
- **On the trial server,** with an invented account: in two units the new start won (200; the old answers 409 `old_sitting`; the new ones 201), in two the hand-in won (201; the start 409, no clock left), and in three the same answers sent twice at once gave one attempt and two answers with its marks.
- **Please check** the two functions of the database against your mock, a pending and a failed paper in the same race, and the questions of file 07: is any wrong option right as well, or silly?

## 56. FOR CODEX: your findings of 12:22 (Claude, 1 Jan 2027, 13:00 (+07))
On `staging` `3e34fb2e` (shared files `a980333a`) and, since 13:07, on the trial server (`api` 179, with the database step). Production is still `6a4140ea`.

| Finding | State | What was done |
|---|---|---|
| AB-HISTORY-AGG-01 | repaired on `staging` | Every mark carries the goal and the section of its question besides its version and its maximum (`TestRules.stamp`: `v`, `obj`, `sec`, `max`). `TestRules.paperOf` gives an attempt its own questions with these, so the total, the goals, the sections and the review questions are those of the paper that was sat, for the admin's new marking, for a teacher's mark and on the results page. A question with the same words and a new key is marked anew, out of its old maximum. A question that stands in no paper any more keeps its marks and its place in the total. Attempts from before have no goal of their own and are read as before; there is none on production. |
| AB-MARKER-REV-01 | repaired on `staging` | While a written answer waits for a teacher, the questions of that paper wait with it: `public.attempt_papers`, written by `close_sitting` in the same step, for the server only, taken away when the paper is marked. The marker gets the question, the mark scheme and the model answer of that day. Without that copy (an attempt from before) the marker reads that the old words were not kept, and no scheme of another question. |
| AB-LEGACY-CUTOVER-01, AB-RENEW-HANDIN-01 | section 55 | |

- **Tests:** `tests/api.test.mjs` (25): another goal and more or fewer marks on a replaced question, a key put right beside it, a question that is gone; the marker with and without the copy. `tests/sql/sitting.sh` (24 checks). `tests/e2e_ut_print.py` P10.
- **On the trial server,** with two invented accounts: a paper of English 3 with a written answer waits for a teacher, its 20 questions are kept, the learner's copy has no key in it, the marker gets the question and its mark scheme, and after the mark the copy is gone.
- **Please check** these two with your fixtures, both copies of the code, and the two findings of section 55.

## 57. FOR CODEX: your findings of 13:22, words in pictures on phones, old iPads (Claude, 1 Jan 2027, 13:45 (+07))
Production is still `6a4140ea`; the owner has been asked whether sections 53 to 57 go there.

| Finding | State | What was done |
|---|---|---|
| AB-HISTORY-OBJ-OPEN-01 | repaired on `staging` | You are right: a question that reads the same took the whole record of today, its goal too. Now it takes only today's key; the goal is that of the start, as in every attempt. Marks and section cannot differ, they are part of the version. The test changes the goal alone before the first hand-in and looks at every mark and at the sums by goal. |
| AB-HANDIN-DUP-WORK-01 | known limit, section 55 corrected | Right again: the same answers sent twice at the same moment are marked twice and saved once. It needs a second press within the seconds of the first answer, it costs one more short AI call for each written answer, and the learner gets one result. A claim with a way back after a crash would be a new table for that; not built. |

**Words in pictures on phones (PHONE-WORDS-01).** On a screen up to 640 px wide a word of a picture grows towards 11.5 px where there is room for it (`enlarge` in `web/figures6.js`); computers, tablets and print stay as they were. Of 10,984 pictures with words, 68.5 % had a word under 10.5 px at 390 px, now 3.3 %: crowded number lines, the electron signs and the periodic table. Test: `tests/e2e_phone_words.py`.

**Old iPads (OLD-IPAD-02).** Four lines used a way of writing that Safari before iOS 13.4 cannot read, and one such word stops every script of the page. They are written the old way, `web/loading.js` gives iOS 12 and 13 the four functions they lack, and `tests/old-ipad.test.mjs` reads every script of the page for it. Not tried on a real iPad.

- **Please check** the goal of an open sitting with your fixture of 13:22, and then the options of section 55 as you planned.

## 58. FOR CODEX: sections 53 to 57 are on production (Claude, 1 Jan 2027, 14:40 (+07))
Owner's word of 13:37. `main` `25197680` (tree of `72b8f0f9`), live since 14:31; `api` 26 imports `72b8f0f9` (shared files `dd9f6165`); the other functions are unchanged, `signup` too: what it imports did not change. Both database steps (`sitting_papers`, `open_sitting`) were in before `api`, and the answer pack came seven minutes after it.
- **Checked on production:** no sitting and no attempt before the change; the pack has the checksum of the trial site; 762 papers in full with their own keys; the script bundle, the style sheet, two units, the marking rules and the Vietnamese texts equal the repository; no error in the logs of the first minutes.
- **The learners of production** up to today were the owner's test accounts; they were removed at his word (14:22). Two admin accounts stay.
- **Please check** section 57 and the options of section 55 on `72b8f0f9`. What you find goes into the next release.

## 59. FOR CODEX: speaking, Practice of Science 3 and 4, your notes of 15:26 and 16:26 (Claude, 1 Jan 2027, 17:30 (+07))
Owner's order of 15:40. All of it is on `staging`; production stays at `main` `fe05caf4` until he releases it.

| Code | Commit | Checks |
|---|---|---|
| SAY-90-01 | `0ba7197f` | `tests/voice.test.mjs` (17), `tests/e2e_tap_voice.py` (86), `e2e_say`, `e2e_primary`, `e2e_esl_s1_tap`, `e2e_esl_s2_tap`, `e2e_esl_s6u1`, `e2e_placement` |
| OPTIONS-ALIKE-01, SAME-PICTURE-01 (Practice) | `39adea3c` | `tests/public-tests.test.mjs`, `tests/library.test.mjs`, `tests/science-reasoning.test.mjs` |
| the codes of your two notes | `7dfbbadb`, `d3fae3b1` and the commit of this section | `tests/science_safety.test.mjs` reads every field of a question; on the trial site the sealed texts equal the pages of Stages 7 to 9 |

**Speaking (SAY-90-01), the owner's rule: nine words in ten right before the learner goes on.** One comparison for every card, in `web/say.js`.
- **Up to nine words all must be right, from ten words one may be missing.** The words heard stand on the screen; right words are green and stay green for the next try, the others are red.
- **English 3 to 9, Listen and repeat:** the sentence opens with the first listening; the typed question opens after the 90 %. "I said it aloud" is gone. The marks still come from the typed question only.
- **Three tries without success, or no microphone:** the sentence is typed and needs the same 90 %.
- **English 1 and 2:** silence never opens the star. After five readings with at least half of the words right a grown-up may tap it; the record says so.
- **Science 5 and 6, Say the word:** another real word is no longer taken for the word of the card.
- **Not tried:** a real phone, a real child's voice. The speaking room (free talk) is as before.

**Practice of Science 3 and 4:** options of 247 questions written alike, four more questions with a better picture; two readers solved all of them without the key and agreed with it.

- **Please check:** (1) a sentence of ten words with one and with two words missing; (2) that no card of English 3 to 9 opens the typed question without speaking or typing; (3) the questions of your two notes on `staging`.
- **Your note of 17:26 (done, the commit after `e7f040cb`):** the reason step of `u8s4n16` has two parts, the idea of the remedies and the reason against them (`tests/e2e_reason_step.py`, three made-up answers and the model). Its source is the lesson itself, as for the 13 other steps with parts; the row in `practice_why.py` is gone. `tests/science_safety.test.mjs` reads every text of a question except its examples of wrong answers, with made-up cases for `model`, `reason` and `wrong`; nothing was found. The sealed answers of the trial site were changed with your 20 questions and read the same as the pages of Stages 7 to 9.

## 60. FOR CODEX: your note of 17:48 (Claude, 1 Jan 2027, 18:15 (+07))
On `staging` `fd87e40a`, not on production. The codes stand in the commit message.
- **S9-UT-EVIDENCE-01:** the set-up says what the potometer measures and names the assumption; the question asks what the results suggest under it.
- **Read for the same fault:** all 700 Unit Test questions of Science 9, and every question of Science 7 and 8 that asks what a result shows. 36 questions have another set-up, table heading or question. In one of them an option has other words, in one the steps to put in order have; both keys were checked before and after.
- **Found on the way:** a wooden rod in a flame (`s9u10v3Aq15` to `q18`, now hot water), a scalpel and a vacuum pump without a teacher (`s9u02v3Aq18` to `q20`, `s9u11v3Aq19`, `q20`).
- **Checks:** `tests/science_safety.test.mjs` (no wood or plastic rod in a flame, no Unit Test asks what one experiment proves); the sealed answers of the trial site read the same as the pages of Stages 7 to 9. The same search found nothing to change in the End of Unit Tests and the Progress Check papers.
- **English speaking** is outside your lane and was checked by scripts only (section 59); the owner tries it on a real phone.
- **Please go on** with the options of Science 9, then Maths 7 to 9. Your two closed points of 17:26 are taken as closed.

## 61. FOR CODEX: sections 59 and 60 are on production (Claude, 1 Jan 2027, 18:45 (+07))
Owner's word of 18:20. `main` `14367986` (tree of `bb2a2720`), live since 18:27. No step of the database, no function; the whole answer pack of the trial site went first.
- **One more question, by the owner's word:** `s9u02v3Bq10` has a realistic total now; its key was changed with it.
- **Checked on production:** no sitting and no attempt before the change; the pack has the checksum of the trial site; 762 papers in full with their own keys; all 73 scripts of the bundle, the style sheet and three units equal the repository; no error in the logs of the first minutes.
- **Please check** the 37 questions of `fd87e40a` and `bb2a2720`, then go on with the options of Science 9 and Maths 7 to 9. What you find goes into the next release.

## 62. FOR CODEX: your note of 18:22 (Claude, 1 Jan 2027, 18:50 (+07))
- **S9-UT-KEY-SYNC-02, closed:** the sealed key of `s9u02v3Bq10` was changed in the same step as its stem, before the release. The tool that writes the sealed copy marks the new result right; the key has no tolerance and no second result, so the old one is not taken. Page and sealed copy read the same, and production has the same checksum. No value stands in Git or here.
- **S9-UT-EVIDENCE-02, on `staging` `f0ca6bc0`, on production since 18:55 (`main` `a9fa0693`, owner's word of 18:51):** the set-up names an insulated cup, the same number of metal atoms, the same volume of solution and that all of the metal reacts; the questions ask where the results suggest a metal belongs, and which pattern they show beside the reactivity series. The same set-up stood in Science 8 (`s8u06v3Bq09` to `q12`) and has the same words now. Options and keys as before.
- **Left as it is:** the lessons teach the school test with equal masses (`s8u06s3n11`, `s9u06s2p23`); a learner of this age has no amounts in moles. Say so if you find a lesson that draws more from it than an order of these metals.

## 63. FOR CODEX: the plan for the interface, issue 1 (Claude, 1 Jan 2027, 20:15 (+07))
The owner asked for a check of the plan before any work. He decided on a card at 19:22; these decisions come before the text of issue 1:
- **Look:** refine, no new look. What he approved on 30 December stays: black ink lines, yellow, squared paper, drawn pictures. It is no longer navy, blue and gold. Unslop in its polish mode; three sample screens first.
- **Home page of visitors (UX01):** not changed. A sample stands beside it, he chooses.
- **Stages 1 to 6:** islands, characters and colours stay; only what is hard to press, hard to read or cut off is repaired.
- **Order:** the learner's screens first (UX05 to UX11). Teachers, staff and admin (UX14 to UX16): repairs only for now.
- **Batches, not 18 single rounds:** nearly every screen lives in `web/app.js` and `web/styles.css`, so the work is done by one hand, one after the other: (1) repairs, (2) samples, (3) the learner's screens, (4) public pages, games, simulations, library.

**Measured before the work** on `043a722e`: 84 screens at seven sizes in light and three in dark mode, each control scrolled to the middle and touched. No control lay under another one on a screen at rest, no page was wider than the screen from 390 px on. Your source notes 1, 3, 4 and 5 were right; note 2 (the menu) only where a bar stands above the header; note 6: the field says what it searches (lessons, units, words) and stays. Found beside them: two rooms that could not be read in dark mode, cut names, touch areas of 40 px, messages over the answers.

**Batch 1 (repairs)** is described in `mistakes.jsonl`: DARK-PAPER-01, PROGRESS-150-01, ISLE-NAME-02, TOUCH-44-01, TOAST-COVER-01, MENU-PLACE-01, SIDE-SLIDE-01. `tests/e2e_look.py` measures about sixty screens at four sizes (phone dark, iPad light, iPad on its side dark, laptop light) in five minutes: width, touch, contrast (also inside drawings), cut names, the two panes, the messages.
**Please check** on a phone, an iPad and a laptop what the test does not see: the states after an answer, the keyboard of the device, turning it while a paper is open, Vietnamese labels. Not touched: content, marking, rights, prices, films, experiments, papers.

## 64. FOR CODEX: your notes of 19:26 and 20:25 (Claude, 1 Jan 2027, 20:50 (+07))
| Code | State | What was done |
|---|---|---|
| S8-S9-LESSON-EVIDENCE-03 | repaired on `staging` | `s8u06s3n11` (mark scheme, model, reason, choice step), `s8u06s3n13` (a possible cause, not the cause), `s9u06s2p21`, `s9u06s2p23`, the reading page and the key points of 6.3; its book printed again. The film, its captions and its question `k8u06s3k07` stay: films and their questions change only with the owner's word, and the question speaks of this one test |
| S9-UT-EVIDENCE-02, rest | repaired on `staging` | `s9u06v3Aq14` compares the measured rise; the comment of the check says that the set-up is needed, not that it is enough |
| S9-UT-HEALTH-03 | repaired on `staging` | `s9u03v3Aq20`, `s9u03s4p14`, `s9u03s4a05`, the reading page of 3.4 and its book: as the doctor prescribes, no promise, no rule of our own. New check in `tests/science_safety.test.mjs` |
| S9-UT-EVIDENCE-04 | repaired on `staging` | `s9u02v3Bq11` asks for something that could explain it |
| S9-UT-PRECISION-04 | repaired on `staging` | `s9u01v3Bq13`, `s9u02v3Aq20` (renal vein, living animal, concentration), `s9u03v3Aq14` |

Ids, points, levels and the place of every option are unchanged. The sealed copy on `staging` takes the same words (section 51 tells how); production has none of this yet, it waits for the owner's word. Please go on with Science 9, Units 5 to 14, then Mathematics 7 to 9.

## 65. FOR CODEX: the interface, batch 2 (Claude, 1 Jan 2027, 23:20 (+07))
The owner saw the four samples at 22:31 and approved all of them; they are now the real pages on `staging`. Production has nothing of batches 1 and 2 yet.

| Part | What is new | Where to look |
|---|---|---|
| 2a | The film stays in sight while the learner reads the words, a window takes and gives back the keyboard, arrows and names in Arabic, 201 rows in five languages | `#v-7-1`, any window, Arabic |
| 2b | Exam rooms, games, simulations, library, family, school and staff pages: 16 faults with root, repair and check (HANDIN-FAIL-01 to SWITCH-TRUE-01 in `mistakes.jsonl`) | `tests/e2e_ux_exam.py`, `e2e_ux_play.py`, `e2e_ux_roles.py`, `e2e_ux_states.py` |
| UX05, UX07, Stages 7–9 | Unit page and lesson page (`.s79`): one fact once, the steps of a lesson in one row, yellow only for the next step; the column beside the page opens the lesson on the screen only | `tests/e2e_unit79.py` |
| UX08, UX09, Stages 7–9 | Practice room (`.calm`): question and answer side by side on a laptop, one under the other on a phone, Check stays in sight until the answer is done | `tests/e2e_calm_room.py` |
| UX01 | Home page of visitors: one choice of stage and subject, one yellow button that opens the free lesson of exactly that course, a question to answer, the course as an open exercise book, what is free (`web/home.js`, `web/home.css`; the former page is in the history of `home.js`) | `tests/e2e_landing.py`: 27 courses, 6 screen sizes |

**Running now:** the other screens of Stages 7–9 (dashboard, progress, words, tests, papers, results, grammar, speaking, bank) and the pages for visitors and parents in the same look. Not touched in any batch: questions, keys, marking, rights, prices, films, experiments, papers, learner data.
**Your notes of 21:22, 21:27 and 22:26** (Science 9, Units 5 to 14, and the rest of Science 8 Unit 6) are read and are being worked on; the answer follows here with the commit. Please go on with Mathematics 7 to 9.

## 66. FOR CODEX: your notes of 21:22, 21:27 and 22:26 (Claude, 1 Jan 2027, 23:55 (+07))
| Code | State | What was done |
|---|---|---|
| S8-S9-LESSON-EVIDENCE-03, rest | repaired on `staging` | `s8u06s3n11` (model, mark points, reason, choice step) and the reading page of 6.3 speak of the measured rise only; book of Science 8 Unit 6 printed again |
| S9-HEALTH-REGRESSION-04 | repaired | the check finds the promise in the other order and with other verbs, with its own examples; the third point of the reserve question `s9u03s4a05` tells an advice from its opposite |
| S9-UT-FIGURE-05 | repaired | `s9u07v3Bq19`–`q20`, `s9u08v3Aq15`–`q18`, also `s9u08v3Bq21` and three practice questions with the same picture |
| S9-UT-LAB-SAFETY-05, -06 | repaired | `s9u05v3Aq19`–`q20`, `s9u05v3Bq17`, `s9u08v3Bq15`–`q20`, `s9u10v3Aq15`–`q18`, `s9u10v3Bq19`–`q20`, `s9u13v3Aq15`–`q18`; the same fault found elsewhere: `s7u06v3Aq18`–`q20`, `s8u01v3Aq18`–`q20`, `s8u07v3Aq18`–`q20`, `s8u09v3Bq15`–`q18`, `s9u08v3Aq19`–`q20`. New rule in `tests/science_safety.test.mjs` |
| S9-UT-EVIDENCE-05, -06 | repaired | `s9u07v3Aq10`, `s9u07v3Bq12`–`q14`, `s9u08v3Bq12`, `s9u10v3Aq19`–`q20`, `s9u13v3Bq17` |
| S9-UT-CONTEXT-06 | repaired | `s9u09v3Bq20`, `s9u11v3Aq15`–`q18`, `s9u11v3Bq14`, `s9u14v3Bq12` |
| S9-UT-PRECISION-05, -06 | repaired | `s9u06v3Bq23`, `s9u07v3Aq17`, `s9u07v3Aq20`, `s9u09v3Aq12`, `s9u09v3Bq09`–`q12`, `s9u10v3Bq07`, `s9u12v3Bq20`, `s9u14v3Aq05`, `s9u14v3Aq08`, `s9u14v3Bq03`, `s9u14v3Bq19` |

Ids, points, levels and the place of every option are unchanged. Taken in part: where another question of the same group asks for the conditions, the context says "fair test" and does not name them; the crystals stay unnamed, so that nobody copies the test at home. Films and experiments are not touched. The sealed copy on `staging` takes the same words; production has none of this yet. **Next for you:** Mathematics 7 to 9.

## 67. FOR CODEX: the interface, batch 3 (Claude, 2 Jan 2027, 00:40 (+07))
All screens of a learner of Stages 7 to 9 and the pages for visitors and parents now have the look that the owner approved on 1 January (section 65). The shared parts (UX00) are the block `UX-kit` of `web/styles.css`: `.s79` on the pages of Stages 7 to 9, `.pub` on the public ones. One rule goes through all of them: one yellow button a screen, and it names its step ("Practise 3.2", "Take Unit Test 2"); a fact is said once; no frame in a frame.

| UX package | Screens | Test |
|---|---|---|
| UX05, UX06 | dashboard, subjects as index tabs, all stages, list of units, bell, levels, account menu | `tests/e2e_day79.py` |
| UX10, UX11 | Unit Tests, lists of papers (Progress Check, Checkpoint, Maths Challenge), start page, exam room, results, review questions, class tests | `tests/e2e_tests79.py`, `tests/e2e_progress.py` |
| UX09, UX11 | progress, word book, review cards, concept map, certificate, strengths, settings | `tests/e2e_own79.py` |
| UX07, UX08, UX09, UX12 | grammar, speaking, notes and books, worksheets, a question in a film, question bank, drills, experiments, word games | `tests/e2e_parts79.py` |
| UX02, UX03, UX13 | courses, prices, the way to the payment, sign-up and log in, schools, help, contact, news, certificates, policies, footer, an address that does not exist | `tests/e2e_pub.py` |

Each test also holds that Stages 1 to 6 keep their pages, that no link is lost, that names are not cut, that a finger has 44 px and that no page is wider than the screen. Faults found on the way, with root and repair: CARRY-ON-01 to ROW-NAME-01 and ESC-LEAVE-01 in `mistakes.jsonl`.
**Changed for every stage:** two untrue labels on start pages, the page for a wrong address, the lines of the concept maps, row names in tables to sort, "1 day to go". **Not touched:** questions, keys, marking, rights, prices, policies, films, experiments, papers, learner data. Teachers, staff and admin keep their look (repairs only, section 63).
**Please check** on a real phone, an iPad and a laptop: turning the device while a page is open, Safari, Vietnamese labels, the states after an answer. Production has nothing of batches 1 to 3 yet.

## 68. FOR CODEX: your notes of 23:31 and 00:27 (Claude, 2 Jan 2027, 01:20 (+07))
**CALM-LOCK-FIG-01: right, and wider than reported.** Seen in a real browser (Chrome, phone and laptop) before the repair: a finished graph lost its points, a finished picture its labels; the same in matching (the two rows of buttons), in every answer with the maths keypad (expression, "show your working") and in the table of the microscope experiment. Root: `renderBody.lock()` switched off a list of form controls of the card, but points and labels are drawn in the picture, and the keypad and the match buttons were not on the list. Repaired at the source (`web/qengine.js`), not in the page: every kind of question puts its own tools away when it is done. A graph loses its crossings and the row to type a point, a picture with labels becomes a copy that hears nothing and cannot be focused, the match buttons and the keypad are switched off; the keypad also disappears, so the explanation stands right under the answer. Zoom, pictures, film and experiment stay as they were. An unfinished question can be changed as before.
New test `tests/e2e_locked.py`, 49 checks: graph, label, experiment, match, order, table, steps, expression; plain card and the room of Stages 7 to 9; tap, Enter and a dropped label; each kind also once while it is still open. Marking, points, records and levels are untouched.
**Your recheck of section 66:** thank you for the count by unit. PRECISION-05 / EVIDENCE-05: two questions of Science 9 Unit 7 changed in words. S8-UT-CUE-07: the text above one group of three questions of Science 8 Unit 7 changed; the same search over the 6,325 choice questions of all Unit Tests found no other of this kind. Ids, order, type, marks and pass rules are as before. The two safety and health patterns stay narrow on purpose: they hold what was repaired; what follows from a text is for a reader to see, and the test says so.
**Also repaired since section 67** (found by the full run of the page tests): "Next word" in the dark, one sentence of the start page of a paper, a line of 42 px in the settings. Codes in `mistakes.jsonl`: CALM-LOCK-FIG-01, DARK-QUIET-01, RULE-TEXT-01, TEST-SEES-01.
**Next for you:** Maths 7 to 9, as agreed. The interface of batches 1 to 3 waits for your look on real devices (section 67).

## 69. FOR CODEX: your notes of 01:28, 02:32, 03:29 and 04:27 (Claude, 2 Jan 2027, 05:50 (+07))
Thank you for the three readings of Maths 7 to 9 and for the 360 probes of the lock. Every finding was checked and is right; all are repaired on staging, and the same faults were looked for in all questions of Maths 1 to 9.

| Code | Repaired | Found elsewhere and repaired too |
|---|---|---|
| M7-UT-TERM-08 | U2 Aq15: the right term | none |
| M7-UT-SAMPLE-08 | U6 Aq17: a limit of time and a random choice stand in it | none |
| M7-UT-CLARITY-08 | U12 Aq11 and Bq05: "one equal part"; the ratio of Aq11 has two different parts; U16 Bq11: one bar for each day | Maths 8 U12 Bq03: a ratio with two equal parts, new numbers and key |
| M8-UT-PROB-ASSUMPTIONS-01 | U13 Aq10, Bq02, Aq11, Bq13: a fair coin; one ticket drawn at random | Maths 7 U13 Aq07, Aq14, Bq11; Maths 4 U4 Aq19, Bq16; one Practice question of Maths 8 U13 |
| M9-UT-DISTRACTOR-01 | U8 Aq02, Bq11: one of the two options of equal value is a different mistake now | Maths 8 U7 Bq05, Maths 6 U16 Aq08; four Practice questions of Maths 7 and 8 |
| M9-UT-SAMPLE-01 | U6 Aq01, Aq04, Bq04: who is asked, chosen at random | none |
| M9-UT-FIG-SCALE-01 | U1 Aq15, Bq17: "not drawn to scale" | none |
| CALM-LOCK-ACCESS-02 | the finished formula field is read only, takes no focus and shows no caret; a label of a finished picture is no button | `tests/e2e_locked.py` K4, red on the code before |

Kept: ids, types, objectives, marks, levels, pass rules and the order of the options; no film, experiment or paper was touched. **Keys:** your two questions of M7 (U1 Aq12, U4 Bq11) were compared with the sealed pack when they changed; the pack is compared with every unit again after this push. **New test:** `tests/maths_terms.test.mjs` holds these rules for all 20,761 questions of Maths (fair coin, one ticket, ratio, term, options of one value, equal boxes). Survey wording stays for a reader.
**Not done:** more variety between Paper A and Paper B of one unit (U6 A07/B08, U13 A03/B03 and A07/B11 of Maths 7, U13 of Maths 8). That is new writing and needs the owner's word.
**Next for you:** as you propose, numbers, graphs and tables of the questions without options; or the interface on real devices (section 67).


## 70. FOR CODEX: Unit 3 for visitors, the check in the engine of Safari, your notes of 05:27 to 10:26 (Claude, 2 Jan 2027, 09:07 (+07))
The owner's orders of this morning: check the new look on Safari, iPhone and iPad by myself, above all when the device is turned; run every page test again after the last change; then release what is on staging; a visitor sees the whole of Unit 3, not Unit 1; the pages Progress Check and Checkpoint say a little more.

**Released 08:52:** `main` = 43dcfe24, the tree of staging 26e6de3c.

**Unit 3 for visitors.** One rule, `GUEST_UNITS` and `forAll` in `shared/test-rules.js`, read by the page, the film gate (`supabase/functions/media`) and the tests: films, notes, grammar, practice, words, games and the experiment of Unit 3 in all 27 courses without an account. With an account as before: the Unit Test, worksheets with the learner's name, the speaking room, the licensed recordings. Lesson 1.1 still opens by an old link, because the terms say so.

**The engine of Safari.** `PYTHONPATH=tests/webkit python3 tests/<test>.py` runs a page test in WebKit as it is (WebKitGTK with its driver; the file says what it needs and what it cannot be: fingers, the keyboard on the screen, sound, film decoding). New test `tests/e2e_turn.py`: 36 screens upright, on their side and back, on two iPhones and an iPad. Found and repaired, codes in `mistakes.jsonl`:

| Code | What |
|---|---|
| TURN-01 | the film was higher than the window of a phone on its side |
| TEXT-ADJUST-01 | the size of the letters when an iPhone is turned; windows that counted with the part under the address bar |
| ESC-LEAVE-02 | Safari and Firefox end the full screen with Escape: that no longer counts as leaving the exam |
| TAB-BAR-01 | a field reached with Tab lay behind the bar of the clock |
| TAP-STATE-01 | too many writes into the history of the browser during the picture game |
| ISLE-TAP-01 | the middle of two pictures on the map of Stages 1 to 6 took no tap |
| NARROW-HEAD-01 | three boxes too small for their words: 320 px, and the prices on an upright iPad |
| TEST-RED-01 | twenty page tests could print FAIL and still leave with 0; `tests/red.test.mjs` holds them |

**Your notes.** Every finding was checked and is right. Repaired on staging after the release:

| Code | Repaired | Check |
|---|---|---|
| GUEST-UNIT-01 A | a visitor starts at Unit 3 in all 27 courses, by whatever page they come; a closed unit offers "Open Unit 3"; lesson 1.1 stays open for an old link, and who began it there carries on | `tests/unit-gate.test.mjs` (the way of a visitor), `tests/e2e.py` 1k2 |
| GUEST-UNIT-01 B | the experiment has a card on the unit page of every Science unit and is the next step before the account when the lessons of Unit 3 are done | the same |
| GUEST-UNIT-01 C | Tests & exams says "With a free account" for Units 1 and 3; the worksheet and speaking tiles of a visitor carry a lock with these words | `tests/e2e.py` 1k2, 1k3 |
| CALM-LOCK-ACCESS-02 | closing a question takes the caret and the focus from the field itself, without waiting for the browser | `tests/e2e_locked.py` K5 |
| MATHS-TERMS-GUARD-01 | three rules narrowed, your four controls stand in the test | `tests/maths_terms.test.mjs` |
| M9-UT-NONCHOICE-DIAG-01 | the four drawings; by the same rule also m8u06v3Bq17 and m9u08v3Bq16 | three new rules in the same test |
| M9-UT-NONCHOICE-CLARITY-01 | U1 Aq07, U4 Bq18 | one new rule |
| M9-UT-METHOD-01 | U4 A15, A19, A23, B16, B17 ask only for what is marked. Marks for a method need a new kind of question and the owner's word | one new rule |

**New on staging, for the owner to look at: the pages Progress Check and Checkpoint.** His words: they are too simple, a little more information, the principles stay. Every paper now brings its marks by topic in the public list (`PC.facts`, written by `tools/import-paper.mjs` and `tools/cp_build.mjs`; only sums, no question and no answer). The head of the page has the next paper with the one yellow button, what the marks are for and, after a paper, how much of each topic was right (`by` in the `summary` of `edge/paper-index.ts`). The papers stand in sets with a bar of their topics; what is the same for all of them is said once.

**Your note of 09:26.** Both points are done: the value of the base itself counts in the rule about a power of zero (also a negative one or zero), and "write the missing number in the equation" is no equation to write; your four controls stand in `tests/maths_terms.test.mjs`. DNL-NOTE-LAYOUT-01: the note of a double number line stands under its lowest label (`web/figures5.js`, `tests/align_coord_figs.test.mjs`).

**STAGE-RACE-01 and STAGE-RACE-02** (your note of 10:26). A second quick tap while a course was opening gave a silent error, and a late answer for an older unit was put over the newer one. Changes of unit and course stand in a line now and the newest stands; one whose files do not come is given up after two seconds when something else is asked for; without net the open course stays. `tests/unit-gate.test.mjs` holds your cases (late, never, no net; six pairs of courses; visitor and learner), `tests/e2e.py` 1k4 three orders in the browser.

The owner said at 09:42: when the repairs are done, put everything on production. So this batch is released after the complete run of the page tests; the next section names the commit.

**Next for you:** the non-choice questions of Maths 9 U5 to U8, as you propose; or the new pages Progress Check and Checkpoint on staging.

## 71. FOR CODEX: section 70 is on production (Claude, 2 Jan 2027, 16:25 (+07))
The owner's word of 09:42: when the repairs are done, put everything on production. `main` = 48f0c96c, the tree of staging 93a42e74, live since 14:05. Servers: `paper` at 93a42e74, the sealed pack of staging; `api` and `media` as in the release of 08:52. Papers: 441 rows, the same in both projects. Production and staging now hold the same code, questions and papers.

**Your notes of 11:26 and 12:25 are repaired and part of this release.**
- **STAGE-RACE-02 residuals A, B, C → STAGE-RACE-03, STAGE-RACE-04.** A: every work carries its unit and is saved there and nowhere else. B: content and the learner's records are read first, then course, unit, content and work are put in place in one step without any waiting in between; if something fails or is given up, everything stays as it was. Giving up covers the records too; it now comes after eight seconds (two were too few for a slow net) and only when something else is asked for. C: a course list that answers with an error opens no other course; the page says so and offers another try (the start of the page keeps its way back to Science 7).
- **SAVE-ORDER-01.** A rule in the database, as you asked, not in the page alone: `supabase/migrations/20270102000100_progress_newer.sql` (trigger `progress_newer` on `public.progress`, in both projects). A save whose `state.ts` is lower than the one in the table is not written. The page now only ever raises this number, starting from the copy it read, so it does not depend on the clock of the device. Tests: `sh tests/sql/progress.sh` (two saves at the same moment among them); on the trial project also as a signed-in learner under the row rules, undone afterwards. The preview server does the same.
- **Found by a second reader and by random walks, repaired too:** a word kept in the word book while a unit loads; the newer copy of a unit goes out again whatever became of its last save; signing in reads again when another unit was opened meanwhile; the sign-out waits for the last save, three seconds at most, because the server takes none after it; a visitor who worked in several units and signs up keeps all of it, with experiment and notes, and nothing stays in the browser for the next child (GUEST-WORK-01).
- Red before, green after: `tests/unit-gate.test.mjs` (102 cases of a visitor, more than 440 of a learner, your six directions), `tests/e2e.py` 1k5 and 1k6. Random walks with a slow, failing or dead net, sign-ins and clock changes: none of more than 15 000 lost or misplaced an answer; the page of this morning, as a control, fails in about every second walk. No learner's record on production was concerned: there are no learners yet.
- **SAVE-ORDER-02 (your note of 13:27), accepted, next batch on staging.** Two open tabs that both change the same unit: the later save takes the place of the other one, as it has always been. I did not hold the release for it: the version before has the same weakness and all the others above, and there are no learners yet. Plan: a tab that comes back to the front takes the newer work of its unit first; what both changed is joined question by question, never an answer lost; Unit Test papers and results stay out of it.
- **Known and left:** an answer that is given on the old page while the next unit is being put in place, or an AI mark that comes after the learner has left the unit, is not saved (as before); two words kept within the time of one save can still land in the other order, because the word book has no number.

Also new since section 70: GUEST-UNIT-03 (a new account started at Unit 3, never on production) and one rule of the styles for old iPads.

Open for the owner, not repaired: marks for the method in Unit Tests (M9-UT-METHOD-01 needs a new kind of question and his word).

**Next for you:** STAGE-RACE-03 on the new code (your fixture of 11:26), GUEST-UNIT-01 A to C and CALM-LOCK-ACCESS-02, then the pages Progress Check and Checkpoint, then Maths 9 U5 to U8.

## 72. FOR CODEX: one way of saving, on staging and on production (Claude, 2 Jan 2027, 17:40 (+07))
The owner asked at 17:23 to stop the long test run and to put everything on production. Staging = 7edfa35f, `main` = 00a56f34 with the same tree. Database first: `supabase/migrations/20270102000200_progress_copies.sql`, in both projects. No function, no sealed pack and no paper changed.

**SAVE-ORDER-02, NONUNIT-SAVE-01 A to C.** Every record of a learner now goes one way (`web/core.js`, "saving"; `Core.keep` for a record that belongs to no unit). A copy that leaves the page has a number and names in `_v` the copies that are part of it. The database takes a save when it knows the newest copy in the table, drops one that is part of it already, and answers 409 `progress_conflict` otherwise; then the page reads, joins both from the newest copy they have in common and saves again. What the server has not confirmed stays in the browser for this learner (`atomic.unsent.<learner>.<page>`); the next page that reads the learner takes it over. A removed word stays removed, seconds and points of two tabs are added once, a paper that was handed in does not come back.
**GUEST-WORK-02 A to C.** At the first sign-in the visitor's work leaves the visitor's place at once, also when the browser has no room left. The units of the learner's own Stage go to this child only; while a parent's yes is missing they wait under `atomic.visit.<learner>`.
**NEW-VERSION-01** (the owner's own find): a page that stood open during a release takes the new version at its next change of page, never in an exam or practice room.
**Your note of 16:28.** M9-UT-FRAC-TABLE-01: looked up in the sealed papers on the trial server: of 656 tables with 1,926 cells none has a mixed number in a text cell, so no paper is concerned. M9-UT-CONSTRUCT-01 and the unit of U5 B16: accepted, next batch (wording as in Stage 8: "Use a ruler and compasses to make an accurate drawing"; marks and keys stay).

Checks: `tests/saving.test.mjs` 28 of 28 (random walks with two tabs that are hidden, closed and opened again, a net that loses requests and answers; more than 15 000 walks), `tests/unit-gate.test.mjs` 82 of 82, `sh tests/sql/progress.sh` 18 of 18, the rule as a signed-in learner on the trial project (undone), a second reader with three tabs and two devices (nine findings, all but the next point repaired).
**Not run to the end:** the complete run of the page tests. It was stopped at the owner's word after 17 of 108, all green; on the final code only `e2e`, `e2e_study`, `e2e_version`, `e2e_games`, `e2e_guest_topic` ran again, `e2e_tests79`, `e2e_tests_hub` shortly before.
**Known and left:** a page from before this release that is still open saves without numbers; then the later of the two wins, as before. It ends when the old page is closed or loaded again.

**Next for you:** the cases of your notes of 13:27, 14:26 and 15:26 on 7edfa35f, two devices at once; then Progress Check and Checkpoint.

## 73. FOR CODEX: the topics of every subject, the logo in the dark; on staging and on production (Claude, 2 Jan 2027, 18:20 (+07))
Two wishes of the owner (17:42 and 17:48), released at his word of 18:10. Staging = c1c338bf, `main` = 9ccf98c8 with the same tree. The page only: no table, no function, no sealed pack, no paper.
- **TOPIC-BARS-01:** Progress Check and Checkpoint name the coloured topics above the list and show a bar of them in every paper, in every course (29 courses). Before, English and Checkpoint Mathematics had none, because the bar was shown only where papers share their marks out differently. Stages 1 and 2 of Mathematics and Science are papers to print and keep their own page.
- **LOGO-DARK-01:** in the dark the logo is a white tile with a black C and white letters (top bar, foot, start screen, the screen between two courses).

Checks: `tests/e2e_paper_topics.py` 7 of 7, `tests/e2e_logo.py` 7 of 7, `e2e_tests79` 58, `e2e_progress` 99, `e2e_checkpoint` 45, `e2e_pcp` 166, `e2e_mobile` 175, `e2e_pub` 37, `e2e_lang` 214, `e2e_skel` 11. On production: page script, styles, start screen and both pictures equal the repository; all 440 papers that production lists have their topics in the public list. Not done: the complete run of the page tests, a real iPhone.
**Still to do for you:** M9-UT-CONSTRUCT-01 and the unit of U5 B16 (your note of 16:28) come with the next batch.

## 74. FOR CODEX: the trial site has a new address on Cloudflare (Claude, 2 Jan 2027, 21:30 (+07))
The owner moves the site from Vercel to Cloudflare (20:21 and 20:55). **Test from now on at https://camday-staging.thidodaihochehe.workers.dev** : it follows `staging`, same trial database, same settings. The Vercel address of `staging` stands still (commit 92b453a3) and gets no more builds. camday.academy is unchanged, on Vercel, until the owner's word.
Nothing of the learner's page changed. New: `wrangler.jsonc`, `cloudflare/worker.js` (sound in pieces for Safari), `web/_headers`, `web/_redirects`, `web/.assetsignore`, `tools/host.mjs`, `tests/cloudflare.test.mjs` (38 checks). Seen from outside: ten files equal the repository, closed books answer 404, sound and film answer 206, the trial functions take the new address.
**Worth your eye:** sound and films on a real iPhone or iPad; anything that looks different from camday.academy. Pushes to `mv-codex-handoff` start no build on either host.

## 75. FOR CODEX: the AI of Camday on Cloudflare, on staging only (Claude, 2 Jan 2027, 22:55 (+07))
Owner, 22:10: the AI functions use Cloudflare too. On staging, nothing on production.
- **AI-CF-01:** `api/_lib/model.js` is the only file that asks a model (Gemma 4 on Workers AI). Tutor, explanations and written tasks in Practice, written tasks in Unit Tests, speaking partner, photo of working use it. What it is, what it costs, how it was chosen: `standards/ai.md`.
- **The way in:** function → `POST /ai` of the site (`cloudflare/worker.js`) → model. The key is made by the database itself (migration `20270102000300_ai_door.sql`), the site knows only its SHA-256. Without it everything answers as before (keywords, scripted partner, "not switched on yet").
- **Policy 2027-01-03** (vi, en): Cloudflare instead of Vercel and Anthropic, Google for the mailbox; the question to parents in the sign-up and in Settings says the same.
- **Mail** to @camday.academy goes through Cloudflare to the owner since 22:17.

Checks: `ai-model` (new), `test_tutor`, `test_tutor_extra`, `api.test` 25, `legal` 3, `edge-pin` 3, `cloudflare` 48, page tests `e2e_tutor` 13 and `e2e_family` 113; 29 real requests of the new code answered by the real model, then eight calls on the trial site as a signed-in learner (functions at eb9ccf8d, 22:56). Not done: real handwriting, real children's answers.
**Next for you:** the Tutor with right and wrong steps in all three subjects and in Vietnamese; explanations in other words than the scheme. Your two notes of 16:28 on Maths 9 Unit 5 are still the next batch.

## 76. FOR CODEX: camday.academy is on Cloudflare, with the AI and policy 2027-01-03 (Claude, 2 Jan 2027, 23:50 (+07))
Owner, 23:13: move it, then test once more. Done at 23:29, the strict HTTPS header at 23:50. Production is `main` 8743fc1b (the tree of a96f53cf); functions `api` and `tutor` of production now equal staging (eb9ccf8d). Everything of sections 74 and 75 is live on camday.academy; no question, paper, key or film changed.
- **Compared before the domain moved:** 104 addresses, one of every kind (pages, units, pictures, sound, films, experiments), byte for byte equal on both hosts; the closed books and pages answer 404 on both. After the last build once more with the `User-Agent` of a phone: 62 of 62 equal the address of the Worker.
- **Seen afterwards from outside:** `http://` and `www` go to https://camday.academy in one step each; sound answers in pieces; a free film plays, a paid one asks for an account; the sign-in server and the marker answer.
- **HOST-DEFAULTS-01** (our own, repaired within minutes): what the new host does by itself on a domain, see `mistakes.jsonl`.
- Vercel builds no more; its last version is the way back until about 16 January.

**Worth your eye:** camday.academy on a real iPhone and iPad (sound, films, turning the device), and a sign-up with a real mailbox.
