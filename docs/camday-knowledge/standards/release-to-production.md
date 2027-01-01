# Releasing staging to production

First used on 24 Dec 2026 (English only), then on 27 Dec 2026 for everything on staging. On 28 Dec the whole way took ten minutes, because everything below had been compared and written down before the owner's yes. Production = branch `main` (Vercel builds it) + its own Supabase project (`camrubtiydncxqyjmkja`; staging is `condufamthngjudcdtgs`). The owner approves every release.
A film, a table, a key or a printed book is as much a part of the release as the page: list all of them first and compare both sides.

## What to compare before anything is moved
| Part | How |
|---|---|
| Code | Lines of `main` that never existed in the history of staging: only those can get lost. On 27 Dec there were 23, all of HOLD-MS or present in another form |
| Database | One query over columns, functions, rules, triggers, indexes, jobs and grants in both projects; compare the answers. New tables of production are open to `anon` by default: row level security must be on |
| Films | Names in `web/content/stage*-unit*.json` (`media/mv/…`) minus names in the bucket `lesson-videos` |
| Lists of the server | `tests/edge-lessons.test.mjs` (PACK-LISTS-01) |
| Answer pack | Numbers and wording of every Unit Test question, sealed copy (through `stripKeys`) against `web/content`: only fingerprints leave the server |
| Papers | `md5(string_agg(id \|\| body::text, ',' order by id collate "C"))` per subject and stage in both projects |
| Books | `release.py <checkout> --dry` of the printing folder: refuses when a lesson changed after the print |
| Settings | `/config.js` of both sites (public) |

## The tree
- **Everything:** a merge whose tree is the tree of staging: `git commit-tree <staging>^{tree} -p origin/main -p <staging>`. HOLD-MS (24 Dec) ended this way.
- **A part:** `git worktree add <dir> -b <name> origin/main`; `git checkout origin/staging -- <paths>` for the shared code and the approved content only, and a commit that holds back the rest. Never merge then: a merge marks the rest as released.
- `api`: commit the code, then `EDGE_SEALED=storage EDGE_LIB=https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/<commit>/supabase/functions/_shared node tools/build-edge.mjs`, commit `supabase/functions/api/index.ts`. `tests/edge-pin.test.mjs` is red when a shared file is newer than the built function; `signup` has the same line. Every function is deployed as one line that imports its file at a commit.

## Rehearse on staging, with an account
Push the release to `staging`, deploy `api` and `paper` there, then go the whole way on the real server with a new account (sign-up with the code, the child's yes, `start-test` before and after the work is done, `submit-test`, `start-test` again, a paid film, a Progress Check paper). The page tests use a server of their own: on 27 Dec all of them were green while the real server refused 98 lessons.
Calls go through `net.http_post` in the database, so no login token leaves it.

## Between the two projects (keys never pass through a person or a chat)
- `tools/xfer/in.ts` on production and `tools/xfer/out.ts` on staging are one-off functions; staging answers in a form only production can read. `do=key`, then `do=film&f=…` (five at a time), `do=papers&from=0,20,…` (hidden), `do=pack` (the whole answer pack) or `do=check` / `do=write` (some units).
- Papers: `do=papers&only=cp*` or `&only=<id>,<id>` takes just these; without `only` every copied paper is hidden for a while. Which rows differ: `id` and `md5` of the row without `created_at`, `updated_at`, `live` in both projects.
- Books: `supabase/functions/copy-in` with `again`, `_copy_jobs` and `_copy_tick()` (ten jobs of thirty files at a time), while the repository is public. `python3 tools/xfer/books.py <old> <new>` prints the jobs for the changed pages only; put the new commit into `_copy_tick()`, then `cron.schedule('copy-in-tick', '20 seconds', …)`. Afterwards compare `metadata->>'eTag'` of `storage.objects` with the md5 of the files.
- Afterwards all of them become 410 stubs, `do=done` removes the key, the job `copy-in-tick` stops by itself.

## The order
Database (it only adds, the old page goes on working) → films → books → tests → in one go: `api`, `paper`, the other functions, **seven minutes later** the answer pack (a running copy of the function before lives 400 seconds at most and would start a clock without its questions, AB-LEGACY-CUTOVER-01; only then the tool asks for open sittings), papers copied and set live, push `main` (the functions never before the database, the page never before `api`: no Unit Test would open; page and pack must read the same, on staging `do=revs` of `tools/xfer/repair.ts` lists nothing, production then gets the same pack and the same tree) → health check of `api` in parts (762 papers together, 0 short) → the live files against the tree → read the page News & roadmap: what is there now is no longer called "coming" (OLD-NEWS-01; admins edit it in Admin → News & roadmap).
`api/health` marks every paper with its own keys. One call has about two seconds of processor time, too little for 762 papers (546, WORKER_RESOURCE_LIMIT): ask `api/health?part=1&of=8` to `part=8&of=8`, one after the other with ten seconds between (just after a change of the pack quarters fail, 1 Jan), the checksum with `api/health?sha=1&part=1&of=99`. The answer pack may change while learners work: a sitting keeps its own questions (`public.test_papers`) and is marked on them. `tools/xfer/repair.ts` and `in.ts` write nothing only while there is a sitting without such a copy, and `do=papers` nothing while one of its papers is open (AB-LIVE-SITTING-02). A paper of Progress Check or Checkpoint keeps no copy: once learners have sat it, other questions come as a paper with a new code, not under the old one. After every change of a Unit Test `do=revs` of `repair.ts` has to be empty for every course: the page and the pack read the same, pictures included; otherwise the learner is given the older question of the pack. `do=words` takes over what a learner reads from the page, no key. `do=papers` answers 200 also when a group was refused: read `status` in the answer (a paper that moved to another slot blocks the group before it: run that group again).
`apply_migration` asks the owner to confirm a statement that drops or deletes something, also a `delete` inside the body of a function; he has two minutes, and on 30 Dec and 1 Jan the question did not reach him at first: tell him before, and send it while he is writing in the chat. Write the step without a drop (`create or replace trigger`, `create or replace function`): then it runs at once. A step that really has to drop something is told to him in the chat first.

## The way back
- Page: Vercel promote. Vercel keeps only the last three production deployments (STAGING-GONE-01); later push the old commit again.
- Page and functions go back together. Functions: deploy the one-line import of the commit before. Answer pack: `sealed/units.enc.bak-<time>`. Papers: `live = false`.
- Films keep their old names in the store; books come back with `copy-in` at the old commit.
- The database changes only add; nothing has to be undone for the old page.
