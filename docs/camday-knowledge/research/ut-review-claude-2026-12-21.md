# Claude's review of the revised End of Unit Tests (CD-UT-REVIEW-0CC43999), 21 Dec 2026

Branch `mv-codex-unit-tests` 0cc43999, 57 units, 2,850 items (A and B, 25 each). Every item was solved by a Claude
reviewer from its prompt, data and figure alone; Codex's changed items were compared with the staging version, and every
item was checked against the current staging Practice of its unit (both directions). Report only: no file on the branch
was changed and nothing was merged.

**No answers are written here.** The reviewer's answers and working for every flagged item are with the owner, outside
git (the repo may be public). Where a fix changes an item's answer, the key file must change with it.

Issue types: 1 wrong or impossible · 2 ambiguous · 3 gives the answer away · 4 marking risk (type or marks do not fit
what is asked) · 5 copy (Practice, the other form, another item) · 6 level, objective or A/B balance · 7 style.

## Overall

| Group | Units | Items changed by Codex | Improved / neutral / regressed | T1 | T2 | T3 | T4 | T5 | Grade |
|---|---|---|---|---|---|---|---|---|---|
| Science 7–9 | 26 | 140 | 90 / 42 / 8 | 6 | 10 | 10 | 9 | 5 | B |
| Maths 7 | 15 | 102 | 87 / 11 / 4 | 2 | 11 | 8 | 4 | 25 | B |
| Maths 8 + Maths 9 U4 | 16 | 94 | 60 / 29 / 5 | 7 | 10 | 35 | 16 | 25 | B |

Counts are per unit-level finding (some findings cover several items). Common strengths: most changes turn recall into
real reasoning and remove a few old A/B clones (U12/U13 Aq23 in Maths 8), and Maths 7 U08 Bq19 fixes an impossible
triangle. Common weaknesses:
- Codex edited the items it changed, but older faults in the items it kept are still there: figure giveaways (Maths 8
  U03 and U10 number lines and bar labels), A and B forms that are the same item with new numbers (Maths 7: 14 pairs),
  Practice copies, and pre-existing factual errors.
- Often only one form was edited, so A and B are no longer parallel (Maths 8 U03, U05, U06, U13; Science: 18 units).
- New marking risk: numbers or structured answers inside keyword-marked explain items (Science), and items worth
  2 marks with one answer box (Maths 8 U02 Bq23, U06 Aq23, U09 Aq18/Bq19).

## Science 7–9 (26 units)

- s7u01 Bq14 | 1 | the meniscus figure contradicts the ctx readings | redraw at the ctx value
- s7u02 Aq23, Bq23 | 4 | a calculation inside a keyword-marked explain | split into num + explain
- s7u03 Bq23 | 3 | the stem states the comparison it asks learners to predict | take it out of the stem
- s7u04 Aq08; s7u05 Aq01, Bq01; s7u06 Aq01 | 2 | figure letters A–D clash with option letters | use names
- s7u04 Bq25 | 4 | many valid answer pairs | give a list to choose from
- s7u05 Aq12 | 2 | a second food-web effect makes "most likely" contestable | name the link asked about
- s7u05 Bq05 | 5 | same template and options as Practice u5s2p09 | new format
- s7u06 Aq15–Aq17 | 1 | heating a bunged flask is a pressure hazard | use a balloon or syringe seal
- s7u07 Aq03 | 3 | options print the Mohs values | remove the numbers
- s7u07 Bq14 | 1 | gold paired with sterling silver | pair silver with sterling silver
- s7u08 Bq24 | 3 | three absurd distractors | plausible distractors
- s7u09 Aq24 | 3 | repeats Aq23, whose options give the reason | change the context
- s7u10 Bq14 | 2 | equal size not stated | add "same radius"
- s8u01 Bq23 | 2 | per-100 g values read as per serving | label them in the options
- s8u01 Aq18 | 2 | two steps can swap | fix the sequence cue
- s8u02 Aq18 | 5 | paraphrases Practice s8u02s1p16 | another movement
- s8u04 Aq23 | 3 | an option prints Aq22's explanation | rephrase
- s8u05 Aq11 | 2, 5 | water mass not stated; Practice s3p22/s3n19 use the same scenario | state the mass; change the salt
- s8u06 Aq24 | 3 | products given before the equation is asked | name the reactants only
- s8u06 Aq25 | 6 | new beyond-stage content (surface area and rate) | keep only if the owner agrees
- s8u07 Bq05, Bq07, Bq12 | 3 | wording names the property tested (Bq05 also duplicates Bq25) | neutral wording
- s8u08 Aq09–Aq11 | 5 | graph matches the Practice bus graph | new shape and times
- s8u09 Aq21, Bq21; s9u02 Bq24; s9u04 Bq24 | 4 | numeric or structured answer inside an explain | num or short type
- s8u09 Bq12 | 2 | equal weight not stated | state it
- s8u10 Bq21 | 3, 4 | duplicates Bq04; a number inside an explain | new context
- s9u02 Bq10 | 1 | implied daily urine output is implausible | raise the hot-day total
- s9u04 Aq10 | 5 | Practice s9u04s2n15 chart prints this value | Claude changes the Practice item
- s9u06 Aq21; s9u08 Bq21 | 1 | the figure shows other elements than the prompt | match the figure
- Already reported in Claude's log and still on the branch: S9 U12 Aq13 (ammeter A1), Aq25 (water-model key).

## Maths 7 (15 units)

- U04 Bq11 | 1 | "4 × 7" has no decimal (objective O3) | put a decimal back
- U06 Aq12 | 1 | 25 % of 750 members is not a whole number | change the numbers
- U01 Aq18 | 2 | "difference of two negatives" is ambiguous | say "first minus second"
- U02 Bq12 | 2 | is 0 a "whole number"? | say "integers"
- U05 Bq24 | 2 | the parallelogram row also fits Rhombus | add "sides not all equal"
- U06 Aq14 | 2 | 7/30 as a percentage with no rounding stated | add "to 1 d.p."
- U07 Aq13 | 2 | the decimal recurs; the common denominator could be 12 or 24 | ask for a fraction and the lowest denominator
- U08 Aq17 | 2 | the "order 1" and parallelogram rows each have two defensible answers | make both rows exact
- U09 Aq17, Bq17 | 2 | the prompt never says the steps are equal | state "equal steps"
- U13 Aq25 | 2 | damaged wording "number of s" | write "1s"
- U13 Bq23 | 2 | "happens every other time": Never and Sometimes both defensible | reword
- U13 Bq21 | 2, 4 | the 1/2 reference is never explained; free-text answer | explain it or drop it
- U02 Aq05 | 3 | counting the 11 blocks gives the answer | remove the blocks
- U05 Bq15 | 3 | an option restates the prompt's "smaller than a right angle" | describe the angle instead
- U05 Bq16 | 3 | row 4 names its own reason | cut the "because…" clause
- U11 Bq01 | 3 | the prompt states the 8 km | ask something else
- U14 Bq14 | 3 | the answer equals the given 5 | ask for the image's coordinates
- U15 Aq11, Bq01, Bq13 | 3 | each prints the answer to Aq02, Bq08, Bq24 | change one value in each pair
- U01 Bq08 | 4 | a negative answer will be typed as "20" | ask for a signed change
- U06 Bq16, Bq17 | 4 | prompt says "pupils", unit is "students": "8 pupils" gets half marks on grade-core | make the unit match
- U01 Bq01 | 5 | exact copy of Practice m7u01s3p02 | new numbers
- U01 Bq20 | 5 | reuses 48/30 of Practice s4p03 | new numbers
- U12 Aq22 | 5 | same as Practice s2m02 ($50 in 2 : 3) | new amount
- U04 Bq25, U15 Aq23 | 5 | same structure as Practice s4n04 / s5n16 | change the structure
- A and B the same item with new numbers | 5 | U01 Aq02/Bq03, Bq05/Bq21; U03 Aq10/Bq14; U04 Aq13/Bq09; U07 Aq02/Bq07,
  Aq10/Bq14; U08 Aq09/Bq13; U09 Aq25/Bq09; U10 Aq10/Bq09, Aq09/Bq10; U11 Aq19/Bq18, Aq15/Bq16; U12 Aq13/Bq09;
  U14 Aq25/Bq20 | new content in B
- Minor row overlaps with Practice | 5 | U02 Bq15, U04 Bq24, U10 Bq16, U12 Bq19, U13 Bq23/Bq16
- New in Codex's revision: U03 Bq19 brings in significant figures (beyond Stage 7); U10 B has three reverse-percentage
  items against one in A. Regressions: U02 Bq17, U03 Bq19, U05 Bq15, U06 Bq16.

## Maths 8 and Maths 9 Unit 4 (16 units; * = new in Codex's revision)

- U01 Aq03, Aq04 | 3 | the figure shows the result | plain figure
- U01 Aq17 | 4 | two-option mcq | add options
- U01 Aq21 | 5 | Practice s1n01 numbers | renumber
- U02 Aq04, Aq05, Bq01, Bq03 | 5 | Practice s2r07 / s4r01 templates | reword
- U02 Bq13 | 3 | the bar draws the expression | drop the bar
- U02 Bq20* | 2 | two readings | go back to "find x"
- U02 Bq23* | 4 | 2 marks for one box | 1 mark
- U03 Aq04, Bq11 and 9 more rounding items | 3 | the number line labels the candidates | leave the ends unlabelled
- U03 Bq06 | 3 | the caption answers it | drop the caption
- U03 Aq13, Bq13; U04 Bq05; U07 Aq16 | 4 | an answer with a trailing zero cannot be marked | other values
- U03 Aq21, Bq14, Bq16 | 5 | Practice s1n04 / s1r02 / s1r06 numbers | renumber
- U03 Bq20, Bq02 | 5 | repeats Bq12; uses Aq02's number | replace
- U04 Bq17* | 3 | a given fact contains the answer | require scaling
- U05 Aq13 | 1 | garbled label, wrong angle | fix the label
- U05 Bq07, Bq23* | 5 | Practice s3r03 swap; Bq01 set-up | new items
- U05 Aq17, Aq19, Bq17 | 4 | measuring needs a tolerance | check the key's tolerance
- U06 Aq19, Bq18 | 2 | non-whole pupils, no rounding | state the rounding
- U06 Aq23* | 4 | 2 marks for one mcq | 1 mark
- U06 Aq16 | 5 | Practice s2n10 numbers | renumber
- U07 Aq02, Bq01 | 2 | options straddle the exact value | one clear estimate
- U07 Aq01, Bq06 | 3 | the bar shows the answer | plain bar
- U08 Aq12, Bq11 | 2, 5 | cylinder view ambiguous; same item in A and B | state the view
- U08 Bq18 | 1 | "rhombus" drawn with unequal sides | redraw
- U08 Bq23* | 5 | same prism as Bq17 | renumber
- U09 Aq07, Bq07 | 3 | the hops reach the term | remove the hops
- U09 Aq18, Bq19* | 4 | Yes/No mcq; 2 marks against 1 | num; 1 mark
- U10 Aq02, Aq05, Aq13, Bq01, Bq03, Bq09, Bq11 | 3 | bar labels print the answer | label "?"
- U10 Aq04, Bq05 | 1 | "?" on the 2-year row | a one-year figure
- U10 Bq09, Aq20, Bq20 | 5 | repeats Bq01; identical A/B | replace
- U11 Aq01 | 3 | the graph shows the answer | drop the graph
- U12 Bq03 | 1 | figure mislabelled | relabel
- U13 Aq02, Bq16 | 2 | no rounding rule | add "to 2 d.p."
- U13 Bq15 | 5 | same game as Aq24 | new spinner
- U14 Aq05, Bq13, Aq16, Bq19 | 3 | the figure draws the direction; a point on the mirror | change
- U14 Aq14, Bq05, Bq07, Bq14 | 4 | format risk; 2 marks for a trivial step | cells; 1 mark
- U15 Bq07, Aq14 | 1 | labels contradict the drawing; contradictory context | fix
- U15 Bq14 | 2 | a cube fits two columns | make the columns exclusive

## Not checked

Check Progress papers (not on Claude's machine), the server's keys and live marking, and how the figures render.
