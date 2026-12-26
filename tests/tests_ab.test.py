"""tools/tests_ab.py: export -> apply round trip leaves the unit file unchanged; key fields are refused."""
import json, subprocess, sys, tempfile, os, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); U = os.path.join(R, 'web/content/stage17-unit01.json')
keep = open(U).read(); t = tempfile.mkdtemp()
try:
    run = lambda *a: subprocess.run([sys.executable, os.path.join(R, 'tools/tests_ab.py'), *a], capture_output=True, text=True)
    p = os.path.join(t, 'p.json'); assert run('export', 'stage17-unit01', p).returncode == 0
    assert run('apply', p).returncode == 0 and json.loads(open(U).read()) == json.loads(keep), 'round trip changed the unit'
    d = json.load(open(p)); d['tests']['A'][0]['answer'] = 5; json.dump(d, open(p, 'w'))
    r = run('check', p); assert r.returncode == 1 and 'answer-key' in r.stdout, r.stdout
    print('tests_ab: ok')
finally:
    open(U, 'w').write(keep); shutil.rmtree(t)
