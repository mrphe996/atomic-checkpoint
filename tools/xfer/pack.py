"""Papers for tools/xfer/load.ts, packed: python3 tools/xfer/pack.py <folder with <id>.json> <out folder> <id> …   -> p1.ts, p2.ts, … (each under 62 KB) and the line that names each file in a call.
The files hold keys: the out folder must be git-ignored (content/private/…)."""
import base64, gzip, hashlib, json, os, sys
src, out, ids = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3:]; os.makedirs(out, exist_ok=True)
pack = lambda P: "export default '" + base64.b64encode(gzip.compress(json.dumps(P, ensure_ascii=False, separators=(',', ':')).encode(), 9, mtime=0)).decode() + "';\n"
groups, cur = [], []
for i in ids:
    p = json.load(open(os.path.join(src, i + '.json'), encoding='utf-8')); assert p['id'] == i, i
    if cur and len(pack(cur + [p])) > 62000: groups.append(cur); cur = []
    cur.append(p)
for n, P in enumerate(groups + [cur], 1):
    t = pack(P); assert len(t) < 64000, f'{P[0]["id"]} alone is too large'; f = os.path.join(out, f'p{n}.ts'); open(f, 'w', encoding='utf-8').write(t); print(' '.join(p['id'] for p in P), len(t)); print(f'sha256:{hashlib.sha256(t.encode()).hexdigest()}:{f}')
