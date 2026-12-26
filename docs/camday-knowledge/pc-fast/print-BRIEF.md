# Papers to print, Stages 1 and 2 (owner approved the form on 22 Dec 2026)

You are the author of FIVE (or four) papers. The child prints the paper and works with a pencil; a parent marks it with the separate answer key.
Read ONLY: this file, your packet, and the two approved papers content/private/pc2/print/mat2-p1.py and sci2-p1.py (form and quality to match, never their questions). Work alone, start no other agents.

## What a good paper is
- 10 questions, exactly 20 marks, 30 minutes. Most questions 2 marks (1 to 3 parts, 1 mark a part), question 10 is the ★ thinking question. Easy questions first.
- Stage 1 (age 5-6): the child reads very little and writes numbers, single words, ticks and rings. At most 8 words a sentence. No question needs a written sentence; "say why" is answered by finishing a short
  sentence, choosing a picture and writing ONE word, or drawing. Stage 2 (age 6-7): at most 10 words a sentence, one short written sentence in at most 4 parts of the paper.
- At most 2 short sentences before the first task. One idea in a sentence. Words of the lesson only (packet). Many children read English as a second language.
- A picture, table or thing to draw on in at least 8 of 10 questions (Stage 1) or 6 of 10 (Stage 2). The picture carries what the child must see: it is never decoration and never shows the answer.
- Mix the ways to answer in every paper: write a number or word, big boxes, match with lines, ring, tick, number 1-2-3, draw or colour, a small table. "Ring all" and "tick" questions have at least 5 things, or
  4 with a reason, so a guess does not win; no A/B/C/D questions, no true/false list.
- Every part says exactly what to do ("Write its letter.", "Ring all the ...", "Colour two ..."). Everything you give a mark for is asked for.
- One right answer, or a key that names every kind of right answer ("any even number from 12 to 18"). The key is for a parent who does not teach: plain words, what to accept, how to split 2 marks.
- True and believable: real sizes, real animals and homes, safe tests (no tasting, no hot things, no plugs opened). Kind stories; no child looks silly.
- In your papers no story, trick or picture idea comes twice; no answer is given away by another question of the same paper.
- Hard papers (6-10): the same lessons, but the question needs one more step, a reason, a mistake to find or an unfamiliar thing. Never content of a later stage.
- Slots of the packet: lesson fixed; the task kind is a wish: change it when it does not suit the lesson and say so. Settings: only where natural. Never join things that do not belong together.
- Letters for things: P, Q, R, S or K, L, M, N (never A). Money in cents and $. × and ÷ only in Stage 2. Clock times 7:25 or "half past 4". Minus sign −.

## The kit
Script content/private/pc2/print/<id>.py, run from the repo root. Read the top of tools/pc_print.py once (docstring and the picture functions, up to "# ---------- the paper"): it lists everything.
```python
import sys; sys.path.insert(0, 'tools')
from pc_print import *
P = Paper('mat1-p2')
P.q('Look at the apples and pears.', part(1, 'How many apples?', '7'), part(1, 'Are there more apples or pears?', 'apples', '7 is more than 4.'), pic=many(('apple', 7), ('pear', 4)), alt='Seven apples in two rows. Four pears.')
P.q('Work these out.', part(1, '6 + 3 = ☐', '9', none=True), part(1, '☐ − 2 = 5', '7', none=True))
P.q('Look at the animals.', part(2, 'Ring all the animals that can fly.', 'owl, bee', '2 marks for both and no other; 1 mark for one of them.', ring=['@owl', '@dog', '@bee', '@fish', '@cow']))
P.q('...', part(2, '...', '...', lines=1), hard=True)   # question 10
P.save()
```
- `table=(['head', 'head'], [['row', '12'], ...])` in P.q(...) prints a table to read; in part(...) a table to fill in ('' = empty cell; the first cell of a row may be '@camel').
- In `ring`, `tick`, `order`, `match` a word or '@name' drawing. A drawing alone has no name under it: use cards(...) when the child must read or write the word.
- `☐` in a prompt is a big box for a number, `▭` a long box for a word ("Finish: They all have ▭." with none=True; never type ______ yourself). unit='cm' prints the unit after the line; do not ask for it again.
- CamDay drawings: names in content/private/pc2/print/art.txt (grep it). Look before you use one: `python3 content/private/pc2/print/arts.py camel drum bell` writes a sheet you can open with Read. Some are not
  what the word says (orange is a balloon, wool is a sheep, slide is a screen, rubber is an eraser, taste is likes): choose another one or draw it. For counting use clear single things (apple, star, ball, duck, car).
- Own drawings: draw(w, h, ...) with T text, L line, R rect, C circle, E ellipse, path, poly, arrow and art(...). Every picture prints at one scale (Stage 1: 520 units = 130 mm; Stage 2: 114 mm), at most 90 mm high; a wider or higher canvas makes
  everything smaller. Draw compactly, no empty margins. Text 15 or more in Stage 1, 14 in Stage 2 (the kit refuses smaller print).
- alt = what is seen, never the answer.
Run the script until it prints no ERROR, then print the pages: `python3 content/private/pc2/print/pages.py <id> <id> ...` (all your papers in one call) and open /tmp/pcp/<id>.png for each with Read. Look for: text or picture cut off, a picture
too small to count, an answer visible, a question whose picture does not match the words, more than 7 pages with the front page (then use a compacter picture or fewer lines, never a shrunken one). The key page: /tmp/pcp/<id>-key.png (one look at one of them is enough).

## Lessons from the first papers
- Things to count or read must be big: a clock at least 180 units wide, a thing to count 46 units or more, never a picture shrunk to save a page.
- Money in a prompt: "10 cents", not "10c" (it prints as maths). In numbers written in a row put several spaces between them.
- Two sentences on one line ("Write 1, 2, 3. 1 is the quietest.") confuse: use a new line.
- Check that the drawing really looks like the thing (a rabbit with floppy ears looked like a puppy).

## Order of work (keep it lean)
1. Read. 2. Look at the drawings you want (one or two sheets). 3. Write all papers, one Write each. 4. Run, print, look, fix. 5. Do every paper once yourself from the page picture and compare with your key.
Do not touch git, Supabase, tools/, web/ (the kit writes there for you) or papers of other authors.
Final message, under 200 words: per paper pages and pictures, slots you changed and why, anything you are unsure of, kit problems.
