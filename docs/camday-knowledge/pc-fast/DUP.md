# Fast track: one reader for all 20 papers of a stage and subject

A learner may sit all 20 papers. Find tasks that repeat and replace the weaker one. Work alone, no other agents.
1. Read /tmp/blind/<pre>-all-questions.txt completely (questions without keys; read it in parts to the end).
2. List SAME pairs: the same thinking on the same idea with the same kind of stimulus (only names, numbers or objects differ), or the same story used for the same idea; also a paper that gives away an
   answer another paper asks for. Same lesson but another demand (read, explain, find the mistake, work backwards, plan) is NOT a repeat. Bare one-line sums of one skill may come back up to 4 times.
   Also list any trick, story or claim used 4 or more times (for example "always, sometimes or never" about the same rule).
3. Read fast/BRIEF.md (kit and rules). For each SAME pair replace the weaker part or question in its script fast/<id>.py by a new idea for the same lesson, marks and level that is nowhere in the digest.
   At most about 25 replacements: take the clearest repeats first. Run the script until OK with 0 mismatches; `python3 fast/sheet.py <id>` when a picture changed.
4. Solve every new part yourself from the paper text; type 3 right and 3 wrong child answers for it (ok=, bad=).
5. Write reviews/<pre>-duplicates.md: the SAME list with what you replaced and what you kept (one line each), then ideas used 4+ times.
Paths are relative to content/private/pc2 of the repo; scripts run from the repo root. Scratch files only in /tmp/<pre>-dup/. Do not touch git, Supabase, web/content, tools/.
Final message under 200 words: number of SAME pairs, replacements (ids), pairs kept and why, anything unsure.
