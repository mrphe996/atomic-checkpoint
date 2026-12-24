"""python3 run.py <k>: takes list k of jobs.json, fetches each film from the Git history and runs check.py on it (4 at a time)"""
import json, sys, subprocess, os, concurrent.futures as cf
L = json.load(open('jobs.json'))[int(sys.argv[1])]; os.environ['OMP_THREAD_LIMIT'] = '1'; U = 'https://github.com/' + os.environ['GITHUB_REPOSITORY']; G = '/tmp/g'
sh = lambda *c, **k: subprocess.run(c, **k)
sh('git', 'init', '-q', '--bare', G); [sh('git', '-C', G, 'config', *c) for c in (('remote.origin.url', U), ('remote.origin.promisor', 'true'), ('remote.origin.partialclonefilter', 'blob:none'), ('extensions.partialClone', 'origin'), ('core.repositoryformatversion', '1'))]
cs = sorted({f[1] for f in L}); [sh('git', '-C', G, 'fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', *cs[i:i + 30], check=True) for i in range(0, len(cs), 30)]
os.makedirs('out', exist_ok=True)
def one(f):
    p, c, blob, mode, caps = f; n = p.replace('/', '_'); v = '/tmp/' + n; j = v + '.json'
    for _ in range(3):
        with open(v, 'wb') as o: r = sh('git', '-C', G, 'cat-file', 'blob', blob, stdout=o)
        if r.returncode == 0: break
    json.dump([[t, ''] for t in caps] or None, open(j, 'w'))
    r = sh('python3', 'check.py', v, 'out', j, mode, capture_output=True, text=True); print(r.stdout.strip() if r.returncode == 0 else f'FAILED {p} {r.returncode} {r.stderr[-400:]}', flush=True); os.remove(v)
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(one, L))
