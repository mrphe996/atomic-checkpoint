# Fast track: Check Progress papers for Stages 3, 4 and 5 (owner, 22 Dec: correct, good, and faster than Stage 6)

You are the author of FOUR papers. Your packet lists every question slot. Write each paper as one Python script with the kit; the kit makes
the paper file, the marking patterns, the meta file and the pictures, and types your sample answers into the real marker.
Read ONLY: this file, fast/figs.md, your packet. (No blueprint, no other papers, no AUTHORING.md, no v1 files.) Work alone, start no other agents.

## What a good paper is here
- Like a real end-of-year school test of this stage: many short clear tasks, most parts 1 or 2 marks, a picture, table or scale in about half of the
  questions, numbers and words a child of this age knows. Stage 3 = age 7-8, Stage 4 = 8-9, Stage 5 = 9-10; many learners read English as a second language.
- Sentences of at most 12 words (Stage 3: 10). One idea per sentence. At most 3 short sentences before the first task (a table comes on top of that).
- Every part states its own task and unit. The learner never has to guess what to write.
- Stay inside the lesson text in the packet. Harder means one more thinking step or a reason to give, never content of a later stage.
- Original: never copy a school book, a past paper or an old Camday question. No two questions of your four papers share a story or a trick.
- Science is thinking and working like a scientist (observe, test, read results, decide), not copying definitions. True facts and believable data only.
- No A/B/C/D choices and no true/false guess: the learner writes a word, number, letter of a labelled thing, table cell, order or reason.
- Settings: choose from the packet's list only where a setting is natural for the task, or write a plain one (a class, a home, a park). Never join two things that do not belong together (no seeds at a birthday party, no diet of a man on a police boat). People: only names from the packet.
- You may change a task kind when it does not suit the lesson (say so in the report), not the lesson, marks or level.
- Pictures carry information the question needs and never show or hint the answer (no answer label, alt text says what is seen, not what it means).
- L1 one fact or one step; L2 a taught idea applied; L3 two steps or a reason; L4 choose, prove, find all or an unfamiliar case.
- Money in $ and cents, metric units, multiplication sign ×, minus sign −, times as 3:20 pm.

## The kit
Script: content/private/pc2/fast/<id>.py, run from the repo root with `python3 content/private/pc2/fast/<id>.py`. Start of every script:
```python
import sys; sys.path.insert(0, 'tools')
from pc_fast import *
P = Paper('mat5-a-p1')
```
One question: `q = P.q(lead, obj=<code from the slot>, do=<task kind>, ctx=<what the question is about in 3-8 words, 'none' for a bare skill>, pic=..., alt=...)`. A table in the lead = lines `| a | b |`.
Then 1 to 4 parts, each with L=level, why='worked answer or what the mark is for', slip='usual wrong answer and why':
- `q.num(1, 'How many ...?', 144, unit='people', L=1, why='48 × 3 = 144.', slip='51 (3 added).')` number, also a fraction '3/4' (give also=['6/8'] for equal forms you accept) (times: q.time). need_unit=True if the unit must be written. money: unit='$'.
- `q.word(1, 'Name ...', 'evaporation', 'evaporat*', no='condens*', bad=['melting'], L=1)` a word or short phrase: first the answer shown, then other right forms, no= words that make it wrong, bad= wrong answers to test. For a yes/no with nothing else, use say.
- `q.every(2, 'Write all the ...', [12, 15, 18], L=3)` find ALL: numbers or capital letters in any order, nothing missing, nothing extra.
- `q.oneof(2, 'Write ONE number that ...', [31, 37, 41], bad=[33])` make an example: give every number that fits; a list of guesses earns nothing.
- `q.time(1, 'When ...?', '3:20', half='pm')` a clock time; leave half out when am/pm is not asked; '15:20' for the 24-hour clock.
- `q.order(1, 'Put ... in order. Start with ...', [first, second, ...], L=1)` 3 to 6 items in the right order (the page shuffles them).
- `q.table(2, 'Complete the table.', ['head', 'head'], [['row', A(5)], ['row', A('solid', 'a solid')]], L=2, why='...')` A(...) is a gap: number, or word with other right forms; A(0.5, tol=0.05) for a reading.
- `q.plot(2, 'Plot ...', (0, 10, 1, 'time in hours'), (0, 20, 2, 'height in cm'), [(1, 4), (2, 6)], L=2)`; the learner plots points on this grid.
- `q.work(2, 'How much ...? Show your working.', 14.5, unit='$', via=[[8.7], [5.8]], traps={13.5: 'hint for this wrong answer'}, L=3, why='...')` via = for each way of solving, the values its lines give (without the final answer).
- `q.gaps(2, 'Complete the sentences.', 'Water {1} at 0 °C. It is now a {2}.', 'freezes/turns to ice', 'solid')`.
- `q.say(2, 'Ben says ... Is he right? Explain.', [('it is colder at night', 'cold*/cool*', 'night'), ('the Sun has set', 'sun', '~shin*/set/sets')], verdict='no', of='Ben', L=3, model='No. ...', slip='...', ok=['a right answer in a child\'s words'], half=['worth some marks'], bad=['wrong 1', 'wrong 2', 'agrees with Ben'])`
  A point = what it says, then 1 to 3 groups that must ALL be there; in a group '/' separates alternatives (a fraction inside a group is written r'14\/5'), '*' ends a word stem, '~x' = not/never/cannot ... x (it belongs to that one alternative: '~move/~change'). Numbers are matched whole.
  need = points needed for full marks (default: one per mark). verdict='no' or 'yes' blocks the opposite verdict. no='...' words that spoil the answer.
  Think of what children really write (short, no apostrophes, everyday words) and put those words in the groups. Give at least 2 ok, 1 half (for 2 marks) and 3 bad.
Pictures: `pic=fig('clock', h=3, m=20)` from fast/figs.md; `alt=` is needed. For something the kinds cannot draw: `pic=draw(600, 260, R(..), T(..), ...)` with the functions of
content/private/pc2/figs/camday_draw.py, already imported by the kit with its colours (grep its def lines; T text, L line, R rect, C circle, E ellipse, path(d) = path, poly, arrow, leader, ruler, beaker, thermometer, bar_chart, line_graph, food_web ...; do NOT import camday_draw yourself, its P is a path). Text at least 14 px. Keep your own drawings few.
  A picture must hold data or a scene the learner needs; a box with "?" or a drawing that only repeats the text is not a picture question.
End: `P.save()`. It prints check.cjs (marks and levels), every sample answer that the marker scores differently from what you said, and the picture share.
Fix until it says OK with 0 mismatches. Maths needs pictures in 45-60 % of the questions, Science in 60-75 %; the packet's PICTURE slots are the minimum.
Marks by level must land near the slots (tolerance 3). Paper 1 of Maths is without a calculator: all numbers workable by hand.

## Lessons from the first papers (QA, 22 Dec)
- Check what tables, labels and pictures of one paper give away for the other three (paper 1 listed the faces of a solid that paper 2 asked for).
- Do not mark the property that is asked (no square-corner mark when the question is "which is the right angle?").
- The text must count what the picture shows ("three beams", two drawn). Sizes must fit the thing (no sign with 12 m sides).
- When several answers are possible, the key takes all of them, and a list of guesses ("32 or 36") earns nothing.
- Never call a thing, fact or pipe "A" when the learner writes the letter: the marker drops "a" as an article. Use P, Q, R, S or K, L, M, N.
- For each explain part test one wrong answer that contains the key words ("No, it has to touch").
- In four papers use one idea once: one "further away is weaker", one warning colour, one spinning Earth, one cube net.
- A clue or "between" question has exactly the answers the key takes: list every one before you write the key. "Between 4 and 6" becomes "more than 4 and fewer than 6".
- In choice questions test the wrong choice followed by the right key words ("Tray P because 65 is more than 60"). When pairs are asked, the pattern checks the pairs.
- An unknown length or angle is not drawn to scale. The picture of a question stands above part a: it must belong to part a.
- Test "they are the same" and an answer that only repeats words of the question.
- Ask for everything you mark (if the reason earns a mark, the prompt says "Say why").
- Check speeds, times, masses and sizes against real life. No tasting or unsafe tests in Science.
- A helper file of your own goes into fast/ with your set in its name, never into /tmp with a common name (other authors work at the same time).
- Clock times in words a child knows: 1 o'clock, never "13 o'clock".

- No later part, lead or picture may name an earlier answer; never print the variable or condition you then ask for.
- No mark for a bare choice between two things: ask for the reason, the number or an example too.
- An answer must not be copyable from the lead (the drops "drip", the fraction 2/9 written in the text).
- Swap the names or numbers of a right answer and test it: "Luca has 8 more" must fail when it is Sofia. For a sum, ask for the whole sum, not loose digits.
- "always, sometimes or never" at most once in two sets; otherwise "Is she right? Show an example."
- In no= separate with / (never |). A right "No it gets water" without a comma must still score.
- Count "1 per row" against "1 row"; draw an uneven triangle clearly uneven.
- A pattern that lists number sets must stay short: a paper file over 60 KB cannot be loaded (mat3-h-p2 was 88 KB).

## Order of work (keep it lean)
1. Read the three files. 2. Write the four scripts in one go each (one Write per paper), run, fix. 3. Look at all pictures once per paper:
`python3 content/private/pc2/fast/sheet.py <id>` writes /tmp/<id>.png; open it with Read; fix wrong, cut off or answer-giving pictures.
4. From the repo root: `npm run -s audit -- <id>` for each paper; fix PATTERN, STAGE and NUMFORM lines; CONTEXT lines only when it is truly the same task. 5. Solve every part once more from the paper text alone and compare with your key.
Do not touch git, Supabase, web/content, tools/ or files of other papers. If the kit itself has a bug, work around it and report it.
Final message, under 250 words: per paper questions/parts/pictures, slots you changed and why, anything you are unsure of, kit problems.
