# Maths and Science Stages 3–6: practice and tests upgrade — plan (22 Dec 2026, waiting for the owner's go-ahead)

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
