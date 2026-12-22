"""python3 content/authoring/eou/pages.py <unit> ...: prints End of Unit Tests and their keys as in the app (tests/e2e_eou.py) and puts the pages of each on one sheet, /tmp/eou/<unit>.png (key: <unit>-key.png)"""
import glob, http.server, os, subprocess, sys, threading
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a): super().__init__(*a, directory='web')
    def log_message(s, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
r = subprocess.run([sys.executable, 'tests/e2e_eou.py'], env={**os.environ, 'BASE': f'http://127.0.0.1:{srv.server_port}/', 'EOU_PDF': '/tmp/eou', 'EOU_UNITS': ','.join(sys.argv[1:])}, capture_output=True, text=True); print('\n'.join(l for l in r.stdout.split('\n') if 'FAIL' in l or 'passed' in l) or r.stderr[-600:])
for i in sys.argv[1:]:
    for f in (i, i + '-key'):
        [os.remove(x) for x in glob.glob(f'/tmp/eou/{f}_*.png')]; subprocess.run(['pdftoppm', '-r', '66', '-png', f'/tmp/eou/{f}.pdf', f'/tmp/eou/{f}_']); I = [Image.open(x) for x in sorted(glob.glob(f'/tmp/eou/{f}_*.png'))][0 if f != i else 1:]
        w, h = I[0].size; n = min(3, len(I)); s = Image.new('RGB', (n * (w + 8), -(-len(I) // n) * (h + 8)), '#888'); [s.paste(p, (k % n * (w + 8), k // n * (h + 8))) for k, p in enumerate(I)]; s.save(f'/tmp/eou/{f}.png')
    print(f'/tmp/eou/{i}.png', len(glob.glob(f'/tmp/eou/{i}_*.png')), 'pages')
