# End of Unit Test — Primary Maths (Stages 3–6) addendum. Read BRIEF.md first; this file wins where they differ.

- Read the unit from its digest, never the raw JSON: `python3 tools/primary_digest.py <13|14|15|16>` writes
  content/private/align/primary/digest/<unit>.md (objectives, lesson headings, every Practice question with its answer, the
  public Unit Test prompts). Read only your units' digests.
- Script: `from eoulib import P, Q, H, write` (content/authoring/eou/eoulib.py); end with
  `write([(paper, key), ...], marks=<range>, questions=<range>)`. Look at m8_pilot.py only for the shape of a paper and a key
  (first 60 lines are enough); never copy its questions.
- Size: Stages 3–4: 10–14 questions, 20–30 marks, `minutes: 30`. Stages 5–6: 12–16 questions, 26–38 marks, `minutes: 40`.
  `calculator: False`. One section per lesson (a unit with one lesson: split it into two skill sections).
  Each section ends with one ★ `H()` question: for Stages 3–4 a two-step or "explain how you know" question (2 marks), for
  Stages 5–6 as in BRIEF.md (2–3 marks).
- Language: short sentences, everyday words, Vietnamese and international names, dollars and cents, metric units.
  Stage 3 = ages 7–8 … Stage 6 = ages 10–11. Mostly 1-mark parts; "Draw a ring around", "Put a tick in the correct box",
  "Write the missing number", "Complete the table", short word problems.
- Stay inside the unit's objectives and the level of its Practice. Never reuse a Practice or Unit Test question
  (same numbers = copied); `python3 tests/eou_check.py` must print "0 problems" for your units.
- Figures: only when needed, and only kinds in content/authoring/eou/primary-figs.json (one small working example per kind:
  copy the object and change its numbers). A blank `numline` or `coord` is fine for "show on the number line" / "plot".
- Checks before you report: run your script; `python3 tests/eou_check.py`; then
  `EOU_UNITS=<comma list> BASE=http://localhost:<port>/ python3 tests/e2e_eou.py` (start `python3 -m http.server <free port>`
  in web/ yourself and stop it afterwards). Read each paper once as a learner. Do not edit other files; no git.
- Final reply: one line per unit (questions/marks) and anything you were unsure about. Keep it short.
- Symbols and spacing (22 Dec): a tally group of five is the single character 𝍸 and half a pictogram symbol is ◐ (both are in
  the app's symbols font; ● and ◐ print the same size). Lists may be set apart with several spaces: the paper keeps the gaps.
  Side-by-side parts need prompt + answer label of 30 characters or fewer; longer ones stack by themselves.
