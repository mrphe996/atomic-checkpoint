"""python3 tools/mail_icons.py → web/mail/<name>.png: drawings of the site's own library (art*.js) for the letters of shared/mail-core.js. Mailboxes show no SVG, so each is a PNG of 144 px, shown at 72.
Needs the dev server (node tools/dev-server.mjs)."""
import os, re
from playwright.sync_api import sync_playwright
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); OUT = os.path.join(ROOT, 'web/mail'); os.makedirs(OUT, exist_ok=True)
names = re.findall('[a-z]+', re.search(r'const ART = \[([^\]]+)\]', open(os.path.join(ROOT, 'shared/mail-core.js'), encoding='utf-8').read()).group(1))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 144, 'height': 144}); pg.goto(os.environ.get('BASE', 'http://localhost:8765/')); pg.wait_for_function('window.Art && window.Core && Core.C')
    for n in names:
        assert pg.evaluate('n => Art.has(n)', n), n
        svg = pg.evaluate('n => Art.svg(n, 144)', n); q = b.new_page(viewport={'width': 144, 'height': 144}); q.set_content(f'<body style="margin:0;background:transparent">{svg}</body>'); q.screenshot(path=f'{OUT}/{n}.png', omit_background=True); q.close()
    b.close()
print(len(names), 'drawings in web/mail')
