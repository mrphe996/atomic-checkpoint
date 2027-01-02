"""The page tests in the engine of Safari. This machine has no Playwright build of WebKit, but it has WebKitGTK with its driver; this file stands in for playwright.sync_api and drives it, so the tests of tests/ run as they are:
  PYTHONPATH=tests/webkit python3 tests/e2e_turn.py         one test at a time: two windows take the focus from each other, and a paper of the exam room notices that
It needs: apt-get install webkit2gtk-driver xvfb openbox   (the site runs on http://localhost:8765/ or at BASE, as always)
The site is shown in a frame of the asked size, which can be turned while the page is open. A proxy in this process stands between: it answers the routes of a test, puts init scripts in, and makes the page believe what a desktop
engine cannot be: a coarse pointer (has_touch), less motion, and on a phone "100vh" that is higher than what is seen, as on an iPhone with its address bar. Clicks, keys and the wheel are real events of the browser.
Not the same as a real iPhone: fingers, the keyboard on the screen, the notch, sound and film decoding. Full screen is only told to the page (an iPhone has none for a page)."""
import base64, fnmatch, http.client, http.server, io, json, os, re, subprocess, threading, time, types, urllib.parse, urllib.request
UP = os.environ.get('BASE', 'http://localhost:8765/').rstrip('/'); MB = '/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser'; FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../web/vendor/lexend/lexend-latin-%s-normal.woff2')
IPHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'; MAC = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Safari/605.1.15'
class Error(Exception): pass
class TimeoutError(Error): pass
LIVE = []   # the open contexts, the newest last
def _glob(p):
    if hasattr(p, 'search'): return p.search
    if callable(p): return p
    r = re.compile('^' + re.sub(r'\\\*\\\*/', '(?:.*/)?', re.sub(r'(?<!\*)\\\*(?!\\?\*)', '[^/]*', re.escape(p).replace(r'\*\*', '\x00').replace('\x00/', '(?:.*/)?').replace('\x00', '.*'))) .replace('\\(?:', '(?:') + '$'); return r.match
class Route:
    def __init__(s, h, url): s._h = h; s.done = None; s.request = types.SimpleNamespace(url=url, method=h.command, headers={k.lower(): v for k, v in h.headers.items()}, post_data=h.body.decode('utf-8', 'replace') if h.body else None, resource_type='fetch')
    def fulfill(s, status=200, headers=None, content_type=None, body=b'', path=None, json=None, response=None):
        if path: body = open(path, 'rb').read()
        if json is not None: import json as J; body = J.dumps(json); content_type = content_type or 'application/json'
        if response is not None: status, body, headers = response.status, body or response.raw, {**response.headers, **(headers or {})}
        s.done = (status, {**({'Content-Type': content_type} if content_type else {}), **(headers or {})}, body.encode() if isinstance(body, str) else body)
    def abort(s, *a): s.done = (0, {}, b'')
    def continue_(s, **k): s.done = 'net'
    fallback = continue_
    def fetch(s, **k):
        st, hd, b = s._h.net(); return types.SimpleNamespace(status=st, headers=hd, raw=b, text=lambda: b.decode('utf-8', 'replace'), body=lambda: b, json=lambda: json.loads(b), ok=st < 400)
class H(http.server.BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def log_message(s, *a): pass
    def net(s):
        u = urllib.parse.urlsplit(UP); c = http.client.HTTPConnection(u.hostname, u.port or 80, timeout=60); hd = {k: v for k, v in s.headers.items() if k.lower() not in ('host', 'connection', 'accept-encoding', 'if-none-match', 'if-modified-since')}
        c.request(s.command, s.path, body=s.body or None, headers=hd); r = c.getresponse(); b = r.read(); c.close(); return r.status, dict(r.getheaders()), b
    def go(s):
        n = int(s.headers.get('Content-Length') or 0); s.body = s.rfile.read(n) if n else b''; path = s.path.split('?')[0]; ctx = LIVE[-1] if LIVE else None
        if path == '/__wk': return s.out(200, {'Content-Type': 'text/html'}, b'<!doctype html><title>wk</title><body style="margin:0;background:#777"><script>window.__errs=[];window.__con=[]</script><iframe id="f" style="border:0;display:block;background:#fff" allow="fullscreen;microphone;clipboard-write" allowfullscreen></iframe>')
        if path == '/__fonts.css': return s.out(200, {'Content-Type': 'text/css'}, ''.join("@font-face{font-family:Lexend;font-weight:%d;src:url(/__font-%d.woff2) format('woff2')}" % (w, w) for w in (400, 500, 600, 700)).encode())
        m = re.match(r'/__font-(\d+)\.woff2$', path)
        if m: return s.out(200, {'Content-Type': 'font/woff2'}, open(FONTS % m[1], 'rb').read())
        res = None; url = BASE.rstrip('/') + s.path
        for ok, h in (ctx.all_routes() if ctx else []):
            if ok(url):
                r = Route(s, url)
                try: h(r) if h.__code__.co_argcount < 2 or h.__defaults__ else h(r, r.request)
                except AttributeError: h(r)
                if r.done and r.done != 'net': res = r.done; break
                if r.done == 'net': break
        if res and res[0] == 0: s.close_connection = True; s.connection.close(); return
        st, hd, b = res or s.net(); hd = {k: v for k, v in hd.items() if k.lower() not in ('content-length', 'transfer-encoding', 'connection', 'content-encoding', 'x-frame-options', 'content-security-policy', 'etag', 'last-modified', 'cache-control')}
        t = next((v for k, v in hd.items() if k.lower() == 'content-type'), '')
        if ctx and 'text/html' in t: b = ctx.html(b.decode('utf-8', 'replace')).encode()
        elif ctx and ('text/css' in t or path.endswith('.css')): b = ctx.css(b.decode('utf-8', 'replace')).encode()
        if ctx: ctx.heard(url, st)
        s.out(st, hd, b)
    def out(s, st, hd, b):
        try:
            s.send_response(st); [s.send_header(k, v) for k, v in hd.items()]; s.send_header('Cache-Control', 'no-store'); s.send_header('Content-Length', str(len(b))); s.end_headers()
            if s.command != 'HEAD': s.wfile.write(b)
        except (BrokenPipeError, ConnectionResetError): pass
    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = do_HEAD = do_OPTIONS = go
class Srv(http.server.ThreadingHTTPServer): daemon_threads = True; request_queue_size = 128
SRV = Srv(('127.0.0.1', 0), H); threading.Thread(target=SRV.serve_forever, daemon=True).start(); BASE = os.environ['BASE'] = f'http://localhost:{SRV.server_port}/'
_open = urllib.request.build_opener(urllib.request.ProxyHandler({})).open
class Driver:
    """one WebKitWebDriver for the process, one display for all"""
    p = None
    def __init__(s):
        d = os.environ.get('WK_DISPLAY', ':98'); home = f'/tmp/wk{os.getpid()}'; os.makedirs(home, mode=0o700, exist_ok=True)
        env = {**os.environ, 'DISPLAY': d, 'LIBGL_ALWAYS_SOFTWARE': '1', 'WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS': '1', 'NO_AT_BRIDGE': '1', 'HOME': home, 'XDG_RUNTIME_DIR': home, 'no_proxy': 'localhost,127.0.0.1', 'NO_PROXY': 'localhost,127.0.0.1', 'GST_REGISTRY': '/tmp/wk-gst.bin'}; env.pop('PYTHONPATH', None)
        if subprocess.run(['pgrep', '-f', f'Xvfb {d} '], capture_output=True).returncode: subprocess.Popen(['Xvfb', d, '-screen', '0', '3000x3000x24', '-nolisten', 'tcp'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True); time.sleep(1.5)
        rc = f'{home}/openbox.xml'; open(rc, 'w').write('<openbox_config xmlns="http://openbox.org/3.4/rc"><applications><application class="*"><decor>no</decor><focus>yes</focus><position force="yes"><x>0</x><y>0</y></position></application></applications></openbox_config>')
        if subprocess.run(['pgrep', '-f', f'openbox {d}'], capture_output=True).returncode: subprocess.Popen(['bash', '-c', f'exec -a "openbox {d}" openbox --config-file {rc}'], env={**os.environ, 'DISPLAY': d}, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True); time.sleep(.6)   # a window without a manager is never active: no :focus, no focus ring
        import socket; k = socket.socket(); k.bind(('127.0.0.1', 0)); s.port = k.getsockname()[1]; k.close()
        s.p = subprocess.Popen(['WebKitWebDriver', f'--port={s.port}'], env=env, stdout=open(f'{home}/driver.log', 'w'), stderr=subprocess.STDOUT); time.sleep(.8)
    def req(s, m, p, d=None, t=150):
        r = urllib.request.Request(f'http://127.0.0.1:{s.port}{p}', method=m, data=None if d is None else json.dumps(d).encode(), headers={'Content-Type': 'application/json'})
        try:
            with _open(r, timeout=t) as f: return json.load(f)['value']
        except urllib.error.HTTPError as e: v = json.loads(e.read().decode() or '{}').get('value') or {}; raise Error(f"{v.get('error')}: {v.get('message')}"[:900])
LIB = r"""(() => { if (window.__wkq) return; const T = s => String(s || '').replace(/\s+/g, ' ').trim(), vis = e => { const r = e.getBoundingClientRect(), c = getComputedStyle(e); return r.width > 0 && r.height > 0 && c.visibility !== 'hidden' && (!e.checkVisibility || e.checkVisibility()); };
  const txt = (e, t, exact) => { const a = T(e.innerText ?? e.textContent); return exact ? a === T(t) : a.toLowerCase().includes(T(t).toLowerCase()); };
  const PS = /:(visible|has-text\((?:"((?:[^"\\]|\\.)*)"|'((?:[^'\\]|\\.)*)')\)|text\((?:"((?:[^"\\]|\\.)*)"|'((?:[^'\\]|\\.)*)')\)|text-is\((?:"((?:[^"\\]|\\.)*)"|'((?:[^'\\]|\\.)*)')\))/;
  const css = (roots, sel) => { let cur = roots, rest = sel, first = true; while (rest) { const m = PS.exec(rest), head = m ? rest.slice(0, m.index) : rest, out = new Set(); const q = /(^|[\s>+~])$/.test(head) ? head + '*' : head;
        for (const r of cur) { if (first) r.querySelectorAll(r.nodeType === 9 ? q : ':scope ' + q).forEach(e => out.add(e)); else if (!head) out.add(r); else if (/^\s/.test(head)) r.querySelectorAll(':scope ' + q).forEach(e => out.add(e)); else if (r.matches('*' + head)) out.add(r); }
        cur = [...out].sort((a, b) => a === b ? 0 : a.compareDocumentPosition(b) & 4 ? -1 : 1); first = false; if (!m) break; rest = rest.slice(m.index + m[0].length); const w = m[2] ?? m[3] ?? m[4] ?? m[5] ?? m[6] ?? m[7];
        cur = cur.filter(e => m[1] === 'visible' ? vis(e) : m[1].startsWith('has-text') ? txt(e, w) : txt(e, w, m[1].startsWith('text-is')) && ![...e.children].some(k => txt(k, w, m[1].startsWith('text-is')))); } return cur; };
  const step = (roots, p) => { let m; if ((m = /^nth=(-?\d+)$/.exec(p))) { const i = +m[1], e = roots.at(i); return e ? [e] : []; } if ((m = /^text=(.*)$/.exec(p))) { const ex = /^["'](.*)["']$/.exec(m[1]), t = ex ? ex[1] : m[1]; return roots.flatMap(r => [...(r.nodeType === 9 ? r.body : r).querySelectorAll('*')].filter(e => !/^(SCRIPT|STYLE)$/.test(e.tagName) && txt(e, t, !!ex) && ![...e.children].some(k => txt(k, t, !!ex)))); } return css(roots, p.replace(/^css=/, '')); };
  window.__wkq = (chain) => { let cur = [document]; for (const c of chain) { if (typeof c === 'number') { const e = cur.at(c); cur = e ? [e] : []; } else if (c && c.h != null) cur = [window.__wkh[c.h]].filter(Boolean); else if (c && c.has) cur = cur.filter(e => txt(e, c.has)); else for (const p of String(c).split(/ >> /)) cur = step(cur, p.trim()); } return cur; };
  window.__wkh = []; window.__wkv = vis; })();"""
CHECK = """(e) => { if (!e.isConnected) return 'gone'; if (!__wkv(e)) return 'not visible'; if (e.disabled) return 'disabled'; const fit = () => { const r = e.getBoundingClientRect(); return r.top >= 0 && r.left >= 0 && r.bottom <= innerHeight && r.right <= innerWidth; };
  const look = () => { const rs = [...e.getClientRects()].filter(r => r.width && r.height), R = rs[0] || e.getBoundingClientRect(), x = Math.max(1, Math.min(innerWidth - 2, R.left + R.width / 2)), y = Math.max(1, Math.min(innerHeight - 2, R.top + R.height / 2)), t = document.elementFromPoint(x, y);
    const hit = t && (e === t || e.contains(t) || t.contains(e) && t.closest('label,button,a') === e.closest('label,button,a') || (t.closest('label') && t.closest('label').control === e)); return hit ? [x, y] : 'covered by ' + (t ? t.outerHTML.slice(0, 160) : 'nothing') + ' at ' + [x, y]; };
  let r = fit() ? look() : ''; if (!Array.isArray(r)) { e.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' }); r = look(); } return r; }"""   # a thing in a box that scrolls is brought into that box first
KEYS = {'Enter': '\ue007', 'Escape': '\ue00c', 'Tab': '\ue004', 'Backspace': '\ue003', 'Delete': '\ue017', 'ArrowLeft': '\ue012', 'ArrowUp': '\ue013', 'ArrowRight': '\ue014', 'ArrowDown': '\ue015', 'Home': '\ue011', 'End': '\ue010', 'PageUp': '\ue00e', 'PageDown': '\ue00f', 'Space': ' ', 'Shift': '\ue008', 'Control': '\ue009', 'Alt': '\ue00a', 'Meta': '\ue03d', 'F5': '\ue035'}
class El:
    """a locator or a handle: a chain that is looked up again each time (a handle points at its element)"""
    def __init__(s, pg, chain): s.pg = pg; s.chain = chain
    def _js(s, fn, arg=None, all_=False): return s.pg._ev(f'(a) => {{ {LIB if False else ""} const L = __wkq(a.c); return ({fn})({"L" if all_ else "L[0]"}, a.a); }}', {'c': s.chain, 'a': arg})
    def nth(s, i): return El(s.pg, s.chain + [i])
    @property
    def first(s): return s.nth(0)
    @property
    def last(s): return s.nth(-1)
    def locator(s, q): return El(s.pg, s.chain + [q])
    def filter(s, has_text=None, **k): return El(s.pg, s.chain + [{'has': has_text}])
    def count(s): return s._js('L => L.length', all_=True)
    def all(s): return [s.nth(i) for i in range(s.count())]
    def query_selector(s, q): return s.pg._handle(s.chain + [q])
    def query_selector_all(s, q): return s.pg._handles(s.chain + [q])
    def evaluate(s, fn, arg=None): s._need(); return s._js(f'(e, a) => {{ const f = ({fn}); return typeof f === "function" ? f(e, a) : f; }}', arg)
    def evaluate_all(s, fn, arg=None): return s._js(fn, arg, True)
    def _need(s, t=30000):
        e = time.time() + t / 1000
        while not s.count():
            if time.time() > e: raise TimeoutError(f'nothing found: {s.chain}')
            time.sleep(.1)
    def is_visible(s, **k): return bool(s._js('e => !!e && __wkv(e)'))
    def is_hidden(s, **k): return not s.is_visible()
    def _g(s, fn, arg=None): s._need(); return s._js(fn, arg)
    def inner_text(s, **k): return s._g('e => e.innerText')
    def inner_html(s, **k): return s._g('e => e.innerHTML')
    def text_content(s, **k): return s._g('e => e.textContent')
    def all_inner_texts(s): return s._js('L => L.map(e => e.innerText)', all_=True)
    def all_text_contents(s): return s._js('L => L.map(e => e.textContent)', all_=True)
    def get_attribute(s, n, **k): return s._g('(e, a) => e.getAttribute(a)', n)
    def input_value(s, **k): return s._g('e => e.value')
    def is_checked(s, **k): return s._g('e => e.checked')
    def is_enabled(s, **k): return s._g('e => !e.disabled')
    def is_disabled(s, **k): return s._g('e => !!e.disabled')
    def bounding_box(s, **k): return s._g('e => { const r = e.getBoundingClientRect(); return r.width || r.height ? { x: r.x, y: r.y, width: r.width, height: r.height } : null; }')
    def scroll_into_view_if_needed(s, **k): s._g("e => e.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: 'instant' })")
    def focus(s, **k): s._g('e => e.focus()')
    def wait_for(s, state='visible', timeout=30000): s.pg._until(lambda: s._state(state), timeout, f'{s.chain} {state}')
    def _state(s, state): n = s._js('L => [L.length, L.some(e => __wkv(e))]', all_=True); return {'visible': n[1], 'attached': n[0] > 0, 'hidden': not n[1], 'detached': n[0] == 0}[state]
    def click(s, timeout=30000, force=False, position=None, button='left', click_count=1, no_wait_after=None, trial=False, modifiers=None, delay=None, **k):
        e = time.time() + timeout / 1000; why = 'nothing found'
        while True:
            r = s._js(f'(e) => e ? ({CHECK})(e) : "nothing found"')
            if isinstance(r, list): time.sleep(.05); q = s._js(f'(e) => e ? ({CHECK})(e) : "nothing found"'); r = r if q == r else 'it moves'   # a press waits until the thing stands still
            if isinstance(r, list) or force:
                if not isinstance(r, list): r = s._js('e => { e.scrollIntoView({ block: "center", behavior: "instant" }); const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }')
                if position: q = s.bounding_box(); r = [q['x'] + position['x'], q['y'] + position['y']]
                if not trial:
                    for _ in range(click_count): s.pg._tap(r[0], r[1], {'left': 0, 'middle': 1, 'right': 2}[button])
                    s.pg._settle()
                return
            why = r
            if time.time() > e: raise TimeoutError(f'click {s.chain}: {why}')
            time.sleep(.12)
    tap = click
    def dblclick(s, **k): s.click(click_count=2, **k)
    def hover(s, **k): s._need(); r = s._js(f'(e) => ({CHECK})(e)'); r = r if isinstance(r, list) else [5, 5]; s.pg.mouse.move(*r)
    def fill(s, v, **k):
        s.wait_for('visible', k.get('timeout', 30000)); s._g("""(e, v) => { e.focus(); if (e.isContentEditable) { e.textContent = v; } else { const p = e.tagName === 'TEXTAREA' ? HTMLTextAreaElement : HTMLInputElement; Object.getOwnPropertyDescriptor(p.prototype, 'value').set.call(e, v); }
          e.dispatchEvent(new InputEvent('input', { bubbles: true, data: v, inputType: 'insertText' })); e.dispatchEvent(new Event('change', { bubbles: true })); }""", str(v)); s.pg._settle(.12)   # the engine scrolls to the caret a moment later
    def type(s, t, delay=0, **k): s.focus(); s.pg.keyboard.type(t, delay)
    press_sequentially = type
    def press(s, key, **k): s.focus(); s.pg.keyboard.press(key)
    def check(s, **k):
        if not s.is_checked(): s.click(**k)
    def uncheck(s, **k):
        if s.is_checked(): s.click(**k)
    def set_checked(s, on, **k): (s.check if on else s.uncheck)(**k)
    def select_option(s, value=None, label=None, index=None, **k):
        s._g("""(e, a) => { const o = [...e.options], x = a.index != null ? o[a.index] : a.label != null ? o.find(k => k.label.trim() === a.label) : o.find(k => k.value === String(a.value)) || o.find(k => k.label.trim() === String(a.value)); if (!x) throw Error('no option ' + JSON.stringify(a)); e.value = x.value; e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true })); }""", {'value': value[0] if isinstance(value, list) else value, 'label': label, 'index': index}); s.pg._settle(.02)
    def dispatch_event(s, t, init=None, **k): s._g('(e, t) => e.dispatchEvent(new Event(t, { bubbles: true, cancelable: true }))', t)
    def screenshot(s, path=None, **k): s.pg.screenshot(path=path)
    def __bool__(s): return True
class Keyboard:
    def __init__(s, pg): s.pg = pg
    def press(s, key, **k):
        P = key.split('+') if len(key) > 1 else [key]; P = [('Control' if x == 'ControlOrMeta' else x) for x in P]; v = [KEYS.get(x, x) for x in P]; s.pg._act('key', [{'type': 'keyDown', 'value': x} for x in v] + [{'type': 'keyUp', 'value': x} for x in reversed(v)]); s.pg._settle()
    def type(s, t, delay=0, **k): s.pg._act('key', [a for c in t for a in ({'type': 'keyDown', 'value': c}, {'type': 'keyUp', 'value': c})]); s.pg._settle(.02)
    insert_text = type
    def down(s, k): s.pg._act('key', [{'type': 'keyDown', 'value': KEYS.get(k, k)}])
    def up(s, k): s.pg._act('key', [{'type': 'keyUp', 'value': KEYS.get(k, k)}])
class Mouse:
    def __init__(s, pg): s.pg = pg; s.at = (0, 0)
    def move(s, x, y, steps=1, **k): s.at = (x, y); s.pg._act('pointer', [{'type': 'pointerMove', 'duration': 0, 'x': int(x), 'y': int(y)}])
    def down(s, **k): s.pg._act('pointer', [{'type': 'pointerDown', 'button': 0}])
    def up(s, **k): s.pg._act('pointer', [{'type': 'pointerUp', 'button': 0}]); s.pg._settle()
    def click(s, x, y, **k): s.at = (x, y); s.pg._tap(x, y); s.pg._settle()
    def wheel(s, dx, dy): s.pg._act('wheel', [{'type': 'scroll', 'x': int(s.at[0] or 50), 'y': int(s.at[1] or 200), 'deltaX': int(dx), 'deltaY': int(dy)}]); s.pg._settle(.1)
class Download:   # what the page wants to save goes to a file of this test instead
    def __init__(s, pg): s.pg = pg
    def __enter__(s):
        s.pg._ev('''(() => { window.__dl = null; const g = a => fetch(a.href).then(r => r.blob()).then(b => { const f = new FileReader(); f.onload = () => { window.__dl = [a.download, f.result.split(',')[1] || '']; }; f.readAsDataURL(b); }), P = HTMLAnchorElement.prototype, o = P.click;
          P.click = function () { this.download ? g(this) : o.call(this); }; document.addEventListener('click', e => { const a = e.target.closest && e.target.closest('a[download]'); if (a) { e.preventDefault(); g(a); } }, true); })()'''); return s
    def __exit__(s, *x):
        if x[0]: return
        s.pg._until(lambda: s.pg._ev('!!window.__dl'), 30000, 'a download'); n, d = s.pg._ev('window.__dl'); f = f'/tmp/wk{os.getpid()}/{len(n)}-{n}'; open(f, 'wb').write(base64.b64decode(d)); s.value = types.SimpleNamespace(suggested_filename=n, path=lambda: f)
class Page:
    def __init__(s, ctx): s.context = ctx; s.keyboard = Keyboard(s); s.mouse = Mouse(s); s.touchscreen = types.SimpleNamespace(tap=lambda x, y: s.mouse.click(x, y)); s.h = {}; s.inits = []; s.routes = []; s.v = dict(ctx.viewport); s.handle = None; s.ready = False; s.t = 30000; s.closed = False
    # ---- the browser
    def _c(s, m, p, d=None): return s.context._cmd(s, m, p, d)
    def _top(s, x, *a): return s._c('POST', '/execute/sync', {'script': x, 'args': list(a)})
    def _act(s, kind, acts): s._c('POST', '/actions', {'actions': [{'type': kind, 'id': {'key': 'k', 'pointer': 'm', 'wheel': 'w'}[kind], **({'parameters': {'pointerType': 'mouse'}} if kind == 'pointer' else {}), 'actions': acts}]})
    def _tap(s, x, y, b=0): s.mouse.at = (x, y); s._act('pointer', [{'type': 'pointerMove', 'duration': 0, 'x': int(x), 'y': int(y)}, {'type': 'pointerDown', 'button': b}, {'type': 'pointerUp', 'button': b}])
    def _settle(s, t=.06): time.sleep(t); s._load(); s._errs()
    def _errs(s):
        for kind, name in (('__errs', 'pageerror'), ('__con', 'console')):
            if name in s.h:
                for e in s._top(f'return window.{kind} ? window.{kind}.splice(0) : []') or []: [h(Error(e) if kind == '__errs' else types.SimpleNamespace(type=e[0], text=e[1])) for h in s.h[name]]
    def _load(s, t=40):
        e = time.time() + t
        while time.time() < e:
            if s._top("const w = document.getElementById('f'); if (!w) return true; try { return w.contentDocument && w.contentDocument.readyState === 'complete' && !w.contentWindow.__leaving; } catch (e) { return true; }"): return True
            time.sleep(.05)
        raise TimeoutError('the page does not finish loading')
    def _ev(s, x, arg=None, lib=True):
        s._load(); r = s._c('POST', '/execute/async', {'script': """const done = arguments[arguments.length - 1], [x, a, lib] = arguments, f = document.getElementById('f'), w = f.contentWindow, d = f.contentDocument; let over = false; const end = v => { if (!over) { over = true; clearInterval(t); done(v); } };
          const t = setInterval(() => { if (f.contentDocument !== d) end(null); }, 100);
          (async () => { if (lib) w.eval(lib); let v; try { v = w.eval('(' + x + '\\n)'); } catch (e) { if (!e || e.name !== 'SyntaxError') throw e; v = w.eval(x); } if (typeof v === 'function') v = v(a === null ? undefined : w.JSON.parse(JSON.stringify(a))); v = await v;
            if (v && v.nodeType) return '{"node":1}'; return v === undefined ? null : JSON.stringify(v, (k, y) => typeof y === 'number' && !Number.isFinite(y) ? String(y) : y); })().then(v => end(['ok', v === undefined ? null : v]), e => end(['err', (e && e.name || '') + ': ' + (e && e.message || e)]));""", 'args': [x, arg, LIB if lib else None]})
        if r is None: return None
        if r[0] == 'err': raise Error('Page.evaluate: ' + r[1])
        return None if r[1] is None else json.loads(r[1])
    def _until(s, f, t, what):
        e = time.time() + (t if t is not None else s.t) / 1000
        while True:
            try: v = f()
            except Error as x:
                if 'evaluate' not in str(x) and 'stale' not in str(x): raise
                v = None
            if v: return v
            if time.time() > e: raise TimeoutError(f'{(t if t is not None else s.t)} ms: {what}')
            time.sleep(.1)
    def _handle(s, chain): i = s._ev('a => { const e = __wkq(a)[0]; return e ? __wkh.push(e) - 1 : -1; }', chain); return None if i is None or i < 0 else El(s, [{'h': i}])
    def _handles(s, chain): return [El(s, [{'h': i}]) for i in s._ev('a => __wkq(a).map(e => __wkh.push(e) - 1)', chain)]
    # ---- Playwright's page
    def goto(s, url, **k):
        url = url if '://' in url or url.startswith('about:') else BASE + url.lstrip('/')
        if not s.ready: s._c('POST', '/url', {'url': BASE + '__wk'}); s.ready = True; s._size()
        now = s._top("const f = document.getElementById('f'); try { return f.contentWindow.location.href; } catch (e) { return ''; }"); same = now.split('#')[0] == url.split('#')[0] and '#' in url and now.startswith('http')
        if same: s._top("document.getElementById('f').contentWindow.location.hash = arguments[0]", url.split('#', 1)[1])
        else:
            s._top("const f = document.getElementById('f'), w = f.contentWindow; try { w.__leaving = 1; } catch (e) {} if (f.src && w.location.href.startsWith('http')) w.location.href = arguments[0]; else f.src = arguments[0]; if (w.location.href === arguments[0]) w.location.reload()", url)
            time.sleep(.15)
        s._settle(.1)
    def _size(s): s._top("const f = document.getElementById('f'); f.width = arguments[0]; f.height = arguments[1]; f.style.width = arguments[0] + 'px'; f.style.height = arguments[1] + 'px'", s.v['width'], s.v['height'])
    def tap(s, q, **k): El(s, [q]).click(**k)
    def get_by_text(s, t, exact=False, **k): return El(s, ['text=' + (json.dumps(t) if exact else t)])
    def add_style_tag(s, content=None, **k): s._ev("t => { const e = document.createElement('style'); e.textContent = t; document.head.append(e); }", s.context.css(content))
    def add_script_tag(s, content=None, path=None, **k): s._ev("t => { const e = document.createElement('script'); e.textContent = t; document.head.append(e); }", content or open(path).read())
    def unroute_all(s, **k): s.routes = []
    def once(s, n, h):
        def one(*a): s.h[n].remove(one); h(*a)
        s.h.setdefault(n, []).append(one)
    def set_viewport_size(s, v, **k): s.v = dict(v); s.context._room(s.v); s._size(); time.sleep(.15)
    @property
    def viewport_size(s): return s.v
    def evaluate(s, x, arg=None): return s._ev(x, arg)
    def evaluate_handle(s, x, arg=None): raise Error('evaluate_handle is not in this stand-in')
    def add_init_script(s, script=None, path=None): s.inits.append(script if script is not None else open(path).read())
    def route(s, u, h, **k): s.routes.insert(0, (_glob(u), h, u))
    def unroute(s, u, h=None): s.routes = [r for r in s.routes if r[2] != u]
    def on(s, n, h): s.h.setdefault(n, []).append(h)
    def remove_listener(s, n, h): s.h[n].remove(h)
    def wait_for_timeout(s, ms): time.sleep(ms / 1000); s._load(); s._errs()
    def wait_for_selector(s, q, state='visible', timeout=None, **k): s._until(lambda: El(s, [q])._state(state), timeout, f'{q} {state}'); return s._handle([q]) if state in ('visible', 'attached') else None
    def wait_for_function(s, x, arg=None, timeout=None, **k): return s._until(lambda: s._ev(x, arg), timeout, x[:160])
    def wait_for_url(s, u, timeout=None, **k): s._until(lambda: _glob(u)(s.url), timeout, str(u))
    def wait_for_load_state(s, *a, **k): s._load()
    def locator(s, q): return El(s, [q])
    def query_selector(s, q): return s._handle([q])
    def query_selector_all(s, q): return s._handles([q])
    def eval_on_selector(s, q, fn, arg=None): return El(s, [q]).evaluate(fn, arg)
    def eval_on_selector_all(s, q, fn, arg=None): return El(s, [q]).evaluate_all(fn, arg)
    @property
    def url(s): return s._top("return document.getElementById('f').contentWindow.location.href")
    def title(s): return s._ev('document.title')
    def content(s): return s._ev('document.documentElement.outerHTML')
    def reload(s, **k): s._top("const w = document.getElementById('f').contentWindow; w.__leaving = 1; w.location.reload()"); time.sleep(.2); s._settle()
    def go_back(s, **k): s._top("history.back()"); time.sleep(.3); s._settle()
    def go_forward(s, **k): s._top("history.forward()"); time.sleep(.3); s._settle()
    def screenshot(s, path=None, full_page=False, clip=None, **k):
        from PIL import Image
        i = Image.open(io.BytesIO(base64.b64decode(s._c('GET', '/screenshot')))).convert('RGB').crop((0, 0, s.v['width'], s.v['height'])); path and i.save(path); return path
    def set_default_timeout(s, t): s.t = t
    def emulate_media(s, color_scheme=None, reduced_motion=None, media=None, **k): s.context.media = {**s.context.media, **({'dark': color_scheme == 'dark'} if color_scheme else {}), **({'still': reduced_motion == 'reduce'} if reduced_motion else {})}
    def bring_to_front(s): pass
    def expect_download(s, **k): return Download(s)
    def close(s, **k):
        if s.ready and not s.closed: s._errs()
        s.closed = True; s in s.context.pages and s.context.pages.remove(s)
def _by(name):
    def f(s, q, *a, **k): return getattr(El(s, [q]), name)(*a, **k)
    return f
for _n in ('click', 'tap', 'dblclick', 'fill', 'type', 'press', 'hover', 'focus', 'check', 'uncheck', 'set_checked', 'select_option', 'inner_text', 'inner_html', 'text_content', 'get_attribute', 'input_value', 'is_visible', 'is_hidden', 'is_checked', 'is_enabled', 'is_disabled', 'dispatch_event'): setattr(Page, _n, _by(_n))
class Context:
    def __init__(s, br, viewport=None, is_mobile=False, has_touch=False, reduced_motion=None, color_scheme=None, user_agent=None, storage_state=None, **k):
        s.seed = storage_state and ''.join(f'localStorage.setItem({json.dumps(i["name"])},{json.dumps(i["value"])});' for o in storage_state['origins'] for i in o['localStorage'])   # once, with the first page
        s.browser = br; s.viewport = viewport or {'width': 1280, 'height': 720}; s.mobile = is_mobile; s.touch = has_touch; s.media = {'still': reduced_motion == 'reduce', 'dark': color_scheme == 'dark'}; s.ua = user_agent or (IPHONE if s.viewport['width'] < 700 or is_mobile else MAC); s.inits = []; s.routes = []; s.pages = []; s.sid = None; s.now = None; s.off = False; s.pages_all = []
        s.win = (1500, 1250); LIVE.append(s)
    def _start(s):
        while len(o := [c for c in LIVE if c is not s and c.sid]) > 2: o[0].close()   # a window that a test leaves open goes on drawing: with nine of them nothing moved any more, so the three used last stay
        s.d = Driver()   # one driver holds one session
        r = s.d.req('POST', '/session', {'capabilities': {'alwaysMatch': {'webkitgtk:browserOptions': {'binary': MB, 'args': ['--automation', f'--user-agent={s.ua}']}, 'timeouts': {'script': 90000, 'pageLoad': 60000}}}}); s.sid = r['sessionId']; s._window()
    def _window(s): s.d.req('POST', f'/session/{s.sid}/window/rect', {'width': s.win[0], 'height': s.win[1] + 90}); time.sleep(.25)
    def _room(s, v):
        if v['width'] > s.win[0] or v['height'] > s.win[1]: s.win = (max(s.win[0], v['width']), max(s.win[1], v['height'])); s._window()
    def _cmd(s, pg, m, p, d=None):
        if s.sid is None: s._start(); s._room(pg.v); pg.handle = s.d.req('GET', f'/session/{s.sid}/window'); s.now = pg
        if pg.handle is None: pg.handle = s.d.req('POST', f'/session/{s.sid}/window/new', {'type': 'tab'})['handle']
        if s.now is not pg: s.d.req('POST', f'/session/{s.sid}/window', {'handle': pg.handle}); s.now = pg
        LIVE[-1] is s or (LIVE.remove(s) if s in LIVE else None, LIVE.append(s)); return s.d.req(m, f'/session/{s.sid}{p}', d)
    def all_routes(s): return [(a, b) for p in reversed(s.pages) for a, b, _ in p.routes] + [(a, b) for a, b, _ in s.routes]
    def heard(s, url, st): [h(types.SimpleNamespace(url=url, status=st, ok=st < 400, request=types.SimpleNamespace(url=url, method='GET'))) for p in s.pages for h in p.h.get('response', [])]
    def css(s, t):
        if s.touch or s.mobile: t = re.sub(r'\(\s*pointer:\s*coarse\s*\)', '(min-width:1px)', t); t = re.sub(r'\(\s*hover:\s*hover\s*\)', '(max-width:1px)', t)
        if s.mobile: t = re.sub(r'\b100vh\b', 'calc(100vh + 86px)', t)
        if s.media.get('still'): t = re.sub(r'\(\s*prefers-reduced-motion:\s*reduce\s*\)', '(min-width:1px)', t); t = re.sub(r'\(\s*prefers-reduced-motion:\s*no-preference\s*\)', '(max-width:1px)', t)
        if s.media.get('dark'): t = re.sub(r'\(\s*prefers-color-scheme:\s*dark\s*\)', '(min-width:1px)', t)
        return t
    def html(s, t):
        swap = [] + ([[r'\(\s*pointer:\s*coarse\s*\)', '(min-width:1px)'], [r'\(\s*hover:\s*hover\s*\)', '(max-width:1px)']] if s.touch or s.mobile else []) + ([[r'\(\s*prefers-reduced-motion:\s*reduce\s*\)', '(min-width:1px)']] if s.media.get('still') else []) + ([[r'\(\s*prefers-color-scheme:\s*dark\s*\)', '(min-width:1px)']] if s.media.get('dark') else [])
        pre = "(()=>{const P=parent;try{addEventListener('error',e=>{e.message&&!/^ResizeObserver loop/.test(e.message)&&P.__errs.push(e.message+' @ '+(e.filename||'').split('/').pop()+':'+e.lineno)});addEventListener('unhandledrejection',e=>{P.__errs.push(String(e.reason&&e.reason.message||e.reason))});for(const k of ['error','warning'])if(console[k==='warning'?'warn':k]){const o=console[k==='warning'?'warn':k];console[k==='warning'?'warn':k]=function(...a){P.__con.push([k,a.map(String).join(' ').slice(0,300)]);return o.apply(this,a)}}}catch(e){}const M=matchMedia.bind(window),S=%s.map(([a,b])=>[new RegExp(a,'g'),b]);window.matchMedia=q=>M(S.reduce((t,[a,b])=>t.replace(a,b),String(q)));const N=(k,v)=>Object.defineProperty(navigator,k,{get:()=>v});N('platform',%s);const E=Element.prototype,D=Document.prototype;['requestFullscreen','webkitRequestFullscreen','webkitRequestFullScreen'].forEach(k=>delete E[k]);%s%s})();" % (json.dumps(swap), "'iPhone'" if s.mobile else "'MacIntel'", "" if s.mobile else "let F=null;const set=x=>{F=x;document.dispatchEvent(new Event('fullscreenchange'));return Promise.resolve()};Object.defineProperty(D,'fullscreenElement',{configurable:true,get:()=>F});E.requestFullscreen=function(){return set(this)};D.exitFullscreen=()=>set(null);", "Object.defineProperty(navigator,'maxTouchPoints',{get:()=>5});if(!('ontouchstart' in window))window.ontouchstart=null;" if s.touch or s.mobile else '')
        inits = [pre] + ([s.seed] if s.seed else []) + s.inits + [x for p in s.pages for x in p.inits]; tag = '<style>::-webkit-scrollbar{display:none}</style>' + ''.join('<script>' + x.replace('</script', '<\\/script') + '\n</script>' for x in inits);   # the scroll bars of Apple lie over the page and take no press
        s.seed = None
        t = re.sub(r'https://fonts\.googleapis\.com/[^"\']*', '/__fonts.css', t); return re.sub(r'(<head[^>]*>|<meta charset="utf-8">)', lambda m: m[1] + tag, t, count=1, flags=re.I) if re.search(r'<head[^>]*>|<meta charset="utf-8">', t, re.I) else tag + t
    def new_page(s): p = Page(s); s.pages.append(p); return p
    def storage_state(s, **k): return {'cookies': [], 'origins': [{'origin': '', 'localStorage': s.pages[0]._ev('Object.entries(localStorage).map(([name, value]) => ({ name, value }))')}]}
    def add_init_script(s, script=None, path=None): s.inits.append(script if script is not None else open(path).read())
    def route(s, u, h, **k): s.routes.insert(0, (_glob(u), h, u))
    def unroute(s, u, h=None): s.routes = [r for r in s.routes if r[2] != u]
    def on(s, *a): pass
    def grant_permissions(s, *a, **k): pass
    def set_default_timeout(s, t): [p.set_default_timeout(t) for p in s.pages]
    def clear_cookies(s, **k): pass
    def close(s, **k):
        for p in list(s.pages): p.close()
        if s.sid:
            try: s.d.req('DELETE', f'/session/{s.sid}', t=20)
            except Exception: pass
        if s.sid: s.d.p.terminate()
        s.sid = None; s in LIVE and LIVE.remove(s)
class Browser:
    def __init__(s): s.contexts = []; s.version = 'WebKitGTK'
    def new_context(s, **k): c = Context(s, **k); s.contexts.append(c); return c
    def new_page(s, **k): return s.new_context(**k).new_page()
    def close(s): [c.close() for c in s.contexts]
class _PW:
    def __enter__(s): s.b = []; s.chromium = s.webkit = s.firefox = types.SimpleNamespace(launch=s._launch); s.devices = {}; return s
    def _launch(s, **k): b = Browser(); s.b.append(b); return b
    def __exit__(s, *a):
        for b in s.b:
            try: b.close()
            except Exception: pass
def sync_playwright(): return _PW()
