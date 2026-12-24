# Releasing part of staging to production

First used on 24 Dec 2026 (English only). Production = branch `main` (Vercel builds it) + its own Supabase project. The owner approves every release, item by item.

## The tree
1. `git worktree add <dir> -b <name> origin/main`; `git checkout origin/staging -- <paths>` for the shared code and the approved content only. Do not merge staging: a merge would mark the rest as released.
2. Shared code meets the old content of the courses that are not released. What learners of those courses have now must stay: the commit **HOLD-MS** on `main` does that for Maths and Science
   (old end-of-year exams, three practice sets, one question a page in Unit Tests, no print papers for Stages 1–2, English-only search pages).
   When Maths and Science are approved, take `web/app.js`, `shared/practice-levels.js`, `web/shared/practice-levels.js` and `tools/build-seo.mjs` from staging: the hold goes away by itself.
3. Media of the approved content comes with it; every path in the content must exist in the tree.

## Checks before the push
- Every browser test on `main` and on the release tree, side by side; a test that is worse on the release is read, not skipped.
- Every question of the courses that stay is drawn and marked by both versions: only wanted differences.
- `esbuild --target=safari15` on the bundle (OLD-IPAD-01).

## The servers (keys never pass through a person or a chat)
- `tools/xfer/in.ts` (production) and `tools/xfer/out.ts` (staging) are one-off functions. `do=key` on production makes a key pair; its public half goes into `out.ts`; staging then answers in a form only production can read.
- `do=papers&from=0,9,…` copies Progress Check rows hidden (`live: false`); compare the checksum with staging.
- Compare what the page gets, not only the papers: `select * from pc_list(n)` in both projects, every column (on 24 Dec the column `level` was missing on production: REL-LEVEL-01).
- Database changes: `apply_migration` asks the owner to confirm a statement that drops something; he has two minutes. Do it while he is there, before anything else.
- `do=check` merges the units in memory and marks all papers with their own keys and the new marker; go on only with `short: []`. `do=write&sha=…` makes a backup and writes; `do=done` removes the key. Then both functions become 410 stubs.
- Edit `UNIT` and `PAPER` in `out.ts` to what was approved.

## The order
papers hidden → tests → push `main` → when Vercel says READY: keys, `api`, `paper`, then `live = true`, then the health check (all papers, 0 short) and the site itself.

## The way back
Vercel: promote the deployment before. `api` and `paper`: deploy the one-line import of the commit before. Keys: the backup `sealed/units.enc.bak-<time>`. Papers: `live = false`.
