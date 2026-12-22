# Fast track QA: check four papers and repair them yourself

You did not write these papers. A paper is made by a script content/private/pc2/fast/<id>.py with the kit described in fast/BRIEF.md (read it: the
rules of a good paper and the kit calls). Work alone, no other agents, no copies of the pc2 folder outside /tmp.

1. **Solve first, blind.** `python3 content/private/pc2/helpers/strip-paper.py <id> ...` writes /tmp/blind/<id>.txt (questions without keys). Read it and look at the
   pictures (`python3 content/private/pc2/fast/sheet.py <id>` -> /tmp/<id>.png). Answer EVERY part as a good child of this age would type it and save
   content/private/pc2/reviews/<id>-answers-S.json: {"1a": "...", tables {"0": {"1": "..."}} (row and column from 0), steps {"w": ["line"], "v": "answer"}, order [items], cloze [words], plot {"pts": [[x, y]]}}.
   Also a weak child (-W.json: short answers, usual mistakes, about 4 parts in 10 right). Then `node content/private/pc2/helpers/scores.cjs <id>` and compare every lost mark of S with the key:
   either the key is wrong, or the question can be read in two ways, or the pattern refuses a right answer, or you slipped. Never change the sheets afterwards to look better.
2. **Read the paper as its strictest teacher.** For each part: is it true (science, numbers, data believable); one reading only; task and unit stated; all data given; inside the
   lesson of the stage; language short and easy; mark fits the work; the picture shows what the text says and does not give the answer; no other part, picture or paper of the four gives it away; the
   two things in the story belong together; not decoration; not the same trick twice in the four papers. Two or more right answers? The key must take them all.
   Yes/no or two-word choices that can be guessed: ask for the reason or make the mark depend on more than one cell.
3. **Marker.** For every explain part try 4 more answers of real children: right in other words, half right, wrong but with the key words, contradicting itself.
   Scratch files: /tmp/<your set>/ only (other reviewers work at the same time).
4. **Repair** in the script (smallest change; replace a question only when it is wrong, off-stage, a repeat or pointless), add the answers that failed as ok= / half= / bad=, run the script until OK with 0 mismatches,
   then `npm run -s audit -- <id>` (fix PATTERN, STAGE, NUMFORM, GRID). Keep marks, levels and lessons.
5. Do not touch git, Supabase, web/content, tools/ or other papers. If the kit marks something wrong in general, report it.

Final message, under 250 words: S and W score per paper before repair; the list of real errors you repaired (wrong key, wrong fact, unclear, off-stage: one line each); questions replaced; how many pattern repairs;
general lessons for the next authors (at most 5, concrete); what you did not check.
