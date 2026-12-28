#!/usr/bin/env python3
"""python3 tools/xfer/books.py <commit on production> <release commit>   the jobs that copy only the changed pages of books, readings and experiments:
rows for _copy_jobs (index ranges of tools/private-files.txt at the release commit, as supabase/functions/copy-in counts them). Used on 28 Dec 2026: 432 changed files, 53 jobs, two minutes."""
import re, subprocess, sys
RULE = re.compile(r'^web/media/(books|read|xp)/[A-Za-z0-9_\-/.]+\.(pdf|webp|jpg|mp4|json)$')   # the rule for lesson-docs in copy-in/index.ts
def git(*a): return [l for l in subprocess.run(['git', *a], capture_output=True, text=True, check=True).stdout.split('\n') if l]
def jobs(names, changed, gap=10, size=30):   # near neighbours go together: a page copied without need costs less than one more call
    J = []
    for i in sorted(names.index(c) for c in changed):
        if J and i - J[-1][1] <= gap and i - J[-1][0] < size: J[-1][1] = i
        else: J.append([i, i])
    return [(a, b - a + 1) for a, b in J]
if __name__ == '__main__':
    old, new = sys.argv[1:3]; names = [l for l in git('show', f'{new}:tools/private-files.txt') if RULE.match(l)]; before = set(git('show', f'{old}:tools/private-files.txt'))
    changed = {l for l in git('diff', '--name-only', '--diff-filter=d', old, new, '--', 'web/media/books', 'web/media/read', 'web/media/xp') if RULE.match(l)} | {l for l in names if l not in before}
    J = jobs(names, changed); assert changed <= {names[i] for a, n in J for i in range(a, a + n)} and max((n for _, n in J), default=0) <= 60
    print('insert into _copy_jobs (bucket, frm, n) values ' + ', '.join(f"('lesson-docs',{a},{n})" for a, n in J) + ';'); print(f'{len(changed)} changed files, {len(J)} jobs, {sum(n for _, n in J)} copied', file=sys.stderr)
