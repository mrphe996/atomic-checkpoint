"""Self-check for tools/pc_audit.py on three made-up Science papers: B copies A with other numbers, C is different."""
import json, os, subprocess, sys, tempfile
d = tempfile.mkdtemp()
def paper(pid, qs): json.dump({'id': pid, 'subject': 'Science', 'stage': 99, 'level': 'normal', 'items': [dict(qn=i + 1, part='a', type=t, pts=1, obj=o, prompt=p) for i, (t, o, p) in enumerate(qs)]}, open(f'{d}/{pid}.json', 'w'))
paper('sci99-a-p1', [('short', 'PHY', 'A car travels 120 m in 6 s. Work out its speed.'), ('explain', 'BIO', 'Explain why the heart pumps faster during exercise.')])
paper('sci99-b-p1', [('short', 'PHY', 'A car travels 300 m in 15 s. Work out its speed.'), ('short', 'CHE', 'Name the gas made when magnesium reacts with acid.')])
paper('sci99-c-p1', [('short', 'ESS', 'Name the planet closest to the Sun.'), ('explain', 'CHE', 'Explain why salt dissolves faster in hot water.')])
out = tempfile.mkdtemp()
subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), '..', 'tools', 'pc_audit.py'), '--out', out, 'sci99'], env={**os.environ, 'PC_PAPERS': d}, check=True, capture_output=True)
r = json.load(open(f'{out}/audit.json'))[0]
ok = r['exact_dup'] == 0 and r['number_swap'] == 2 and r['questions'] == 6 and r['pairs_n'] == 3 and r['idea_pair_max'] >= 0.5
print('PASS' if ok else 'FAIL', {k: r[k] for k in ('exact_dup', 'number_swap', 'questions', 'pairs_n', 'idea_pair_max')})
sys.exit(0 if ok else 1)
