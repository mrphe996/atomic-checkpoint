# QA of ten print papers (one stage and subject): solve, repair, remove repeats

You did not write these papers. Read print/BRIEF.md (rules and kit). Work alone. Paths from content/private/pc2, run from the repo root. Scratch files only in /tmp/<pre>-qa/.
1. **Solve blind.** `python3 content/private/pc2/print/pages.py <ten ids>`; open each /tmp/pcp/<id>.png with Read and answer every part as a good child of this age, using only the page. Write your answers down
   (/tmp/<pre>-qa/<id>.txt), then compare with web/content/pcp/<id>.key.json. For each difference: is the key wrong, can the question be read in two ways, is the picture unclear, or did you slip?
2. **Strict teacher.** For each part: true facts and right numbers (count the things in the picture yourself); one reading; says exactly what to do; everything marked is asked for; inside the lesson words of the packet
   (print/<pre>-1-5.md, print/<pre>-6-10.md); short easy words; the picture shows what the words say, is big enough and does not give the answer; another question of the paper does not give it away; a guess does not win
   (ring or tick: at least 5 things, or 4 with a reason); a parent can mark it with the key: all kinds of right answers are named, 2 marks are split. Stage 1: no written sentence needed.
3. **Repeats.** Read all 100 questions side by side. Same thinking on the same idea with the same kind of picture (only names, numbers or things differ), or the same story for the same idea: replace the weaker one by a new
   idea for the same lesson and marks. Plain one-line sums and "write the time" may come back up to 4 times. At most about 12 replacements, the clearest first.
4. **Repair** in the script print/<id>.py (smallest change), run it until there is no ERROR, print the changed papers again and look at them.
5. Write reviews/<pre>-print-qa.md: errors repaired, repeats replaced, repeats kept (one line each).
Do not touch git, Supabase, tools/ or web/. Final message under 200 words: real errors (wrong key, wrong fact, unclear, off-stage) with ids, repeats replaced, general lessons (at most 4), what you did not check.
