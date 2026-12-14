# Profile: avatar, cover and achievement badges — design (approved 2026-12-15)

## Why
Learners who bought a course get a page that feels like theirs, and a reason to study every day. It is also a reason to buy.

## What the learner sees (the "My progress" page, #profile)
- Top of the page: a cover picture, a round avatar over its bottom edge, the learner's name and stage.
- Tapping the avatar or the cover opens a picker: 12 avatars and 6 covers, all drawn by Camday. **No photo uploads** (many learners are 8–10 years old).
- Under the cover, a row of achievement frames, each with a picture, a name and a progress bar:
  - one **island / course journey** frame per bought course: the average of lessons finished and Unit Tests passed, in %;
  - **learning streak** frames at 7, 30 and 100 days. They use the *longest* streak ever, so a frame once won stays won;
  - **level** (current level and XP to the next);
  - **certificates** (courses with every Unit Test passed, of courses bought).
- Frames not yet won are faded, with "X days to go" / "X% to go".
- The avatar also replaces the initial letter in the top bar and wherever the initial chip is shown.

## Who gets it
Only learners with an active course (or testers / admins). Others see the same header with the default cover and their initial, the frames shown locked, and a "Enrol in a course to unlock" button to #plans. The pickers do not open for them.

## Decisions
- Stored on the learner: `learners.avatar`, `learners.cover` (short ids, checked by a constraint; unknown ids fall back to the default). Students may update only these two new columns besides the existing ones.
- Longest streak is computed from the study days the app already loads for every unit (no new storage).
- Shortcut: the paid check for choosing an avatar is in the app only; a non-paying account calling the API could set an avatar. Harmless (cosmetic); move it to the database if it ever matters.

## Approaches considered
1. Camday-drawn avatars and covers (chosen): safe for children, nothing to moderate, can be shown to others later.
2. Photo uploads: more personal, but children's faces in storage, parent consent and moderation needed. Not chosen.

## Not in scope
Showing avatars on the leaderboard; badges for other events; sharing a profile publicly.
