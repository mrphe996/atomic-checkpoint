"""Papers for tools/xfer/load.ts, as plain text in pieces: python3 tools/xfer/pack.py <folder with <id>.json> <out folder> <name> <id> …   -> <name>-<sum>-1.ts, -2.ts, … (each under 62 KB).
Prints for each piece the end of its index.ts and the line that names the file in a call (such a line takes plain text only, no packed or encoded data).
The files hold keys: the out folder must be git-ignored (content/private/…)."""
import hashlib, json, os, sys
src, out, name, ids = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3], sys.argv[4:]; os.makedirs(out, exist_ok=True)
P = [json.load(open(os.path.join(src, i + '.json'), encoding='utf-8')) for i in ids]; assert [p['id'] for p in P] == ids
text = json.dumps(P, ensure_ascii=False, separators=(',', ':')).replace('`', '\\u0060').replace('${', '\\u0024{')   # both would end a raw template
name += '-' + hashlib.sha256(text.encode()).hexdigest()[:8]
pieces, cur, size = [], [], 0
for c in text:
    if size > 61000 and cur[-1] != '\\': pieces.append(''.join(cur)); cur, size = [], 0   # a raw template cannot end in a backslash
    cur.append(c); size += len(c.encode())
pieces.append(''.join(cur)); assert json.loads(''.join(pieces)) == P
for n, t in enumerate(pieces, 1):
    t = f'export default String.raw`{t}`;\n'; f = os.path.join(out, f'{name}-{n}.ts'); open(f, 'w', encoding='utf-8').write(t)
    print(f"load(P, '{name}', {n}, {len(pieces)});  sha256:{hashlib.sha256(t.encode()).hexdigest()}:{f}")
