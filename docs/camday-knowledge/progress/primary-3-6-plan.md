# Maths and Science Stages 3–6: practice and tests upgrade — plan (22 Dec 2026)

**Read section 0 first: the owner changed the direction on 22 Dec (reuse first). Sections 1–6 are the earlier, larger plan, kept for its measurements.**

## 0. Direction from the owner, 22 Dec 07:55 (replaces sections 2–5 where they differ)

Keep everything that exists. Do not restructure Practice into levels. Change only Practice questions that are off-focus.
Then: Unit Test, End of Unit Test (Maths), Progress Check. Review the reading for problems. Stages 1–2 wait.

Done on staging (22 Dec):
- ChatGPT's polish package merged for Stages 3–6 only (036dbca2): clearer prompts, wrong-option feedback, one teaching example and
  one application question per lesson, Maths quick checks. Video-stop wording restored, currency in dollars, pictures registered.
  Stages 1–2 part of the package is held until a phone check. Its validator change for Primary Maths (written explanation may sit
  in the first 14 worksheet questions instead of Core) was kept.
- One read-only scan of all 94 units from digests (tools/primary_digest.py; 12 sessions, cheaper model, 1.8M tokens):
  Practice focus, yesterday's additions, reading blocks, public Unit Test prompts. 509 findings in
  content/private/align/primary/scan/all.json (private). About 50 "missing data" findings were set aside: the first digest did
  not show ctx/data (DIGEST-CTX-01, fixed).
- Fixed at once (9fb5f74b): 10 wrong or contradictory Practice items, 18 worked answers, 4 reading blocks.

Findings left (after setting aside the doubtful ones):

| Course | Practice off-focus | Practice unclear | Unit Test findings | Lesson gaps |
|---|---|---|---|---|
| Maths 3 | 4 | 17 | 52 | 0 |
| Maths 4 | 3 | 6 | 70 | 0 |
| Maths 5 | 22 | 3 | 33 | 2 |
| Maths 6 | 13 | 2 | 29 | 5 |
| Science 3 | 7 | 1 | 25 | 0 |
| Science 4 | 39 | 1 | 11 | 0 |
| Science 5 | 46 | 0 | 20 | 0 |
| Science 6 | 9 | 1 | 15 | 0 |

Unit Test findings: 168 repeat a Practice question (same numbers and setting), 47 are off the unit's objectives, 47 other
(templates that break, e.g. Maths 4 Unit 16 "which class had the highest score", Unit 8 degree drills, Maths 5 Unit 13 ">31 rainy days").
Reading: structure fine (296 new or changed blocks, known kinds, short). Open issue: the static lesson books / PDFs do not contain the new examples.

Status after the first two steps (22 Dec, staging):
- **Step 1 Practice: done (fe51a2fd).** 330 flagged questions rewritten in place, 3 kept (false flags). Independent QA of all
  330: 0 wrong answers, 29 smaller defects fixed. 41 Maths pictures redrawn for the new numbers (10 have no fitting picture
  kind: spinner, tally chart, line graph, triangular pyramid). 20 Science 3–4 lab-result questions now show the lab's results
  table (LAB-RESULT-DATA-01, test added). Tool: tools/primary_apply.py (keep / replace / patch).
- **Step 3 End of Unit Test Maths 3–6: done (d2bbbe62).** 70 papers, 881 questions, 1992 marks (Stage 3: 17 papers, Stage 4: 18,
  Stage 5: 18, Stage 6: 17). Independent QA of about 1 600 parts: 0 wrong keys, 31 notes (30 fixed, 1 rejected). Scripts in
  content/authoring/eou/m3_*.py … m6_*.py, flags by tools/eou_flag.py. Print fixes that also reach the Stage 7–9 papers:
  side-by-side parts, 9 pt picture labels, gaps in lists, footer, tally and half-symbol glyphs (tools/font_symbols_add.py).
- **Step 2 Unit Test: done (759626dc).** 117 of the 168 repeats went away when the Practice side changed. The other 137
  test-side items (Maths 3: 35, Maths 4: 53, Maths 5: 19, Maths 6: 13, Science: 17; 64 papers in 43 units) were rewritten with
  new keys, independent QA of all 137 (0 wrong keys, 29 notes fixed), marks per item and paper totals unchanged. Keys merged
  into the sealed pack on staging by id (dry run, checksum, backup `sealed/units.enc.bak-2026-12-22T02-58-11-681Z`); api health
  762 papers, 0 short. Function source: tools/keys-merge/index.ts; the function on staging is a 410 stub again.
  Working files (private): content/private/align/primary/ut/ (FIX.md, check.mjs, build.mjs, out-*.json).
- **Step 4 Progress Check Stage 6: open**, estimate first.
- Still open: Maths 6 lesson 11.1 reading teaches surface area while its Practice no longer asks it; 5 of the 7 lesson gaps;
  static books / PDFs do not hold the new reading examples; a rebuild from content/src would overwrite today's changes.

- **Stages 1–2 (Maths and Science) and Science 1–6 papers: done on 22 Dec evening (owner 19:56).** The Stage 1–2 part of the
  ChatGPT package is merged, then every copied or off-objective one-tap question was rewritten (measured against the site before:
  1,376 of the 2,559 shown Core, Practice and Advanced questions and 342 of the 1,290 Unit Test questions have new words or
  answers; the reserve pool `more` was not rewritten), blind QA of all new ones (0 wrong keys, 125 repaired), a picture added where it
  helps, every question opened at phone and tablet size (tests/e2e_tap_fit.py), practice
  room and exam room.
  Stages 3–6 measured again: no Unit Test question repeats a Practice question.
- **End of Unit Test for every unit of Stages 1–6: 67 new papers** (Maths 1: 16, Maths 2: 15, Science 1–6: 6 each), 659 questions,
  1,403 marks, one ★ per section, separate key; 14–23 marks in Stage 1, up to 31 in Stage 6. Blind QA of all: 0 wrong keys, about
  80 repairs. With the earlier 117 (Maths 3–9) only Science 7–9 has no End of Unit Test.

Next steps as planned on 22 Dec (each: verify the flag first, fix only what is confirmed):
1. Practice: about 180 flagged items rewritten in place (Core keeps its id and meaning), on the lesson objective. Main model, 3–4 sessions.
2. Unit Test: a repeat is removed on the Practice side when the Practice item is not Core (no key load); off-unit and broken
   test items are rewritten with their keys and loaded once per stage (existing merge function, full-score check, backup).
3. End of Unit Test for Maths 3–6: 70 papers in the approved style, shorter for Primary, one ★ per section, from digests.
4. Progress Check: Stage 6 first (mat6, sci6 still on old v1 papers), own pipeline and estimate.
Open for the owner: Maths 6 lesson 11.1 practises surface area, which its objective 6Gg.05 does not include (keep as
enrichment or replace); confirm replacing the Science 4–5 off-focus group (safety, energy saving, jokes, ordering printed values).

Owner decisions (22 Dec): lighter Practice for Primary, but Stage 6 gets the full set for revision; Stages 3–5 = exercises and
tests only; Stage 6 = exercises, tests, lesson reading and book; Stages 1–2 later (skip now); Stage 6 is in scope.
Whatever part is renewed is renewed for Stages 3–6 together (Progress Check is separate and keeps its own order).
The owner wants a detailed plan before any work, fast and token-lean.

## 1. Measured starting point (scripts, 22 Dec)

| Course | Units | Lessons | Shown questions / lesson | First-pass levels E / M / H / C per lesson | Number-only repeats | Empty worked answer | Notes |
|---|---|---|---|---|---|---|---|
| Science 3 | 6 | 25 | 32 | 25 / 2.5 / 3 / 2 | 0 | 66% | 40% of items are listening / word items |
| Science 4 | 6 | 28 | 32 | 25 / 2.6 / 3 / 1 | 0 | 68% | same |
| Science 5 | 6 | 24 | 41 | 22 / 12 / 4 / 3 | 0 | 70% | 26 explain items |
| Science 6 | 6 | 21 | 46 | 26 / 12.5 / 4 / 3 | 0 | 70% | 21 explain items |
| Maths 3 | 17 | 42 | 25 | 21 / 0 / 3 / 1 | 315 | 91% | 53% of prompts under 25 characters ("2 groups of 7?") |
| Maths 4 | 18 | 40 | 25 | 21 / 0 / 3 / 1 | 281 | 91% | 45% |
| Maths 5 | 18 | 39 | 25 | 21 / 0 / 2.5 / 1.5 | 266 | 91% | 43% |
| Maths 6 | 17 | 37 | 25 | 21 / 0 / 2.5 / 2 | 205 | 90% | 40% |

94 units, 256 lessons. Every lesson has a video (not edited). Unit Tests: 25 items per paper, A and B, in every unit
(Maths about 70 explain items per stage; keys are sealed, not on this machine). marker_scan: 0 failures except 2 Maths 6 explain.
Unit files are large (Maths about 55 KB, Science 130–150 KB): an agent that reads a raw Science unit spends about 40k tokens on it.

Meaning: the gap is not the number of questions but their level and quality. Maths is mostly one-line drills with no worked
answers and many number swaps; Science is mostly Easy recognition plus language-support items. Medium and Hard are nearly empty.

## 2. Target per lesson (proposal, to confirm)

| Stage | Easy | Medium | Hard | Challenge | Total |
|---|---|---|---|---|---|
| 3–4 | 6 | 8 | 4 | 2 | 20 |
| 5 | 8 | 10 | 6 | 2 | 26 |
| 6 | 10 | 15 | 10 | 3 | 38 (as Stages 7–9) |

Core (`req`) ids keep their meaning so finished learners stay finished. Surplus goes to `reserve`, never deleted.
Science listening / word items stay as they are, outside the four levels (proposal). Every shown question gets a worked answer
(Easy one line). No number swaps above Easy. Maths explain at most 2 per lesson (rule 14). Primary wording: short sentences,
stage word limits (standards/stage-limits.json), everyday contexts.

## 3. How the work is cut (token-lean)

One pass per unit: the author who understands a unit writes, in the same session, (a) its Practice by level with worked
answers, (b) its End of Unit Test paper + key (Maths), (c) a list of Unit Test A/B items that need fixing with the fixed item
and key. Reading and understanding the unit is the main fixed cost, so it is paid once, not once per component.
Release is by wave: the same unit range of all 8 courses goes to staging together.

Token levers, in order of effect:
1. Digest in, patch out. `tools/primary_digest.py <unit>` prints objectives, lesson text, and one line per question
   (id, pool, level, type, prompt, answer, flags). Authors never open the raw JSON. They return a compact patch
   (keep / relevel / improve / new, short field names); `tools/primary_apply.py` expands defaults (ids, origin, unit fields)
   and refuses anything that breaks a rule. About 8% of the raw size for Maths.
2. Scripts decide what needs an author. Pre-pass marks KEEP for questions that already pass every check; authors see only gaps
   (missing levels, bare prompts, empty worked answers, number swaps, test look-alikes).
3. Zero-token components: worksheet, mark scheme and all counts on screen come from the Practice data through the existing
   renderer (web/docs.js) and shared/practice-levels.js.
4. All checks exist before the first author starts: level counts per stage, number-only repeats, copy against the unit's tests
   and practice (EOU-COPY-01), every part has its own task (EOU-PART-01), bare prompt, empty worked answer, marker_scan --strict,
   stage words, figure in library, pts numeric (KEYS-GRAPH-PTS-01). In Stages 7–9 two of these came after writing: 39 questions were flagged late and rewritten.
5. One short brief (2 pages) per subject band; rules live in checks, not in long logs. Each agent gets only its digests.
6. QA reads the patch (new and changed questions) plus a 10% sample of KEEP, not whole units.
7. Sessions: Maths about 7 lessons (3 units), Science 1 unit (4 lessons); a fresh session per batch; at most 6 at once.
8. Keys: Unit Test fixes are collected and loaded once per wave with the existing merge function (full-score check, backup);
   tests and keys go live in the same step. A separate QA account does the mark checks, not the owner's tester account.
9. Optional: a cheaper model for Stage 3–4 Easy/Medium authoring, the main model for Hard/Challenge, Stage 6 and QA
   (decide after the pilot compares quality and cost).

## 4. Steps

| Step | What | Who | Output |
|---|---|---|---|
| 0 | Standards for 3–4, 5, 6; per-stage targets in shared/practice-levels.js and align_inventory; digest + apply tools; all checks; renderer fixes found in 7–9 (figure scale note, larger answer grids); QA account | lead, scripts | tools and tests green on today's data |
| 1 | Horizontal pilot: one unit of each of the 8 courses, full pass; tokens per lesson measured | 4 authors + 2 QA | staging; owner approves look, level, counts; budget for the rest fixed from real numbers |
| 2 | Rollout in 5 waves by unit range across the 8 courses (wave = about 18 units) | 6 agents per round | each wave: patch → checks → QA → staging → short table |
| 3 | Unit Test fixes: one key load per wave; End of Unit Test papers published with their wave | lead | health 0 short; e2e |
| 4 | Stage 6 only: lesson reading and book in the new Lesson PDF design, after its Practice is final | 2 authors + designer | 58 lessons |
| 5 | Whole-set regression, project-status, report; production only with the owner's approval | lead | |

Not in this plan: Stages 1–2 (after 3–6), Progress Check (own order), ESL, videos, experiments, learner history.

## 5. Rough token budget (to be replaced by pilot numbers)

Measured this week: End of Unit Test author 33k tokens per paper, independent QA 18k per paper.
Estimate with digests and one pass per unit: Practice about 12M (about 4,900 questions written or rewritten), QA 4M,
End of Unit Test Maths 3M, Unit Test fixes 2M, Stage 6 reading and book 2M: about 23M, ±40%.
Without the levers (raw files, one wave per component): about 35M.

## 6. Open decisions for the owner
1. The per-lesson numbers in section 2.
2. Science listening / word items outside the four levels (proposal) or counted as Easy.
3. End of Unit Test for Maths 3–6 only (as in 7–9) or also Science.
4. A cheaper model for Stage 3–4 authoring: try in the pilot or not.
