# Usage: python3 tools/xp/film.py stage7-unit08 s7u08 [folder]  (dev server on :8765; narration l0.mp3|wav… in /tmp/s81/xpvo/<file>/, the shared outro in /tmp/s81/xpvo/outro.mp3)
# Writes web/media/<folder>/<file>-guide.mp4 and .jpg. Folder xp (default) is served from the private bucket; a clip that changes goes to xpv, so the live one stays.
"""Film the experiment guide in Full HD: CDP screencast frames (timestamped) + narration placed at each line's mark."""
import json, subprocess, os, base64, shutil, time, sys, glob
UID, FILE = sys.argv[1], sys.argv[2]; VO = f'/tmp/s81/xpvo/{FILE}'
CLIPS = sorted(glob.glob(VO + '/l*.*'), key=lambda f: int(f.split('/l')[-1][:-4])) + ['/tmp/s81/xpvo/outro.mp3']
from playwright.sync_api import sync_playwright
WEB = '/home/claude/atomic-checkpoint/web'; OUT = '/tmp/s81/xpfilm2'
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + '/f')
D = [float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode()) for f in CLIPS]; NL = len(CLIPS)
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'film_page.html'), WEB + '/_xpfilm.html')
frames = []
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); pg = b.new_page(viewport={'width': 1920, 'height': 1080})
        pg.add_init_script(f'window.__D = {json.dumps(D)}; window.Sfx = null;')
        cdp = pg.context.new_cdp_session(pg)
        def on_frame(ev):
            n = len(frames); open(f'{OUT}/f/{n:05d}.jpg', 'wb').write(base64.b64decode(ev['data'])); frames.append(ev['metadata']['timestamp'])
            try: cdp.send('Page.screencastFrameAck', {'sessionId': ev['sessionId']})
            except Exception: pass
        cdp.on('Page.screencastFrame', on_frame)
        pg.goto('http://localhost:8765/_xpfilm.html?u=' + UID); pg.wait_for_function('document.fonts.ready.then(()=>true)')
        cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 90, 'maxWidth': 1920, 'maxHeight': 1080, 'everyNthFrame': 1})
        pg.wait_for_function('window.__filmDone === true', timeout=240000, polling=500)
        marks = pg.evaluate('window.__xpMarks'); cdp.send('Page.stopScreencast'); end = time.time(); b.close()
finally:
    os.remove(WEB + '/_xpfilm.html')
t0 = frames[0]
with open(OUT + '/list.txt', 'w') as f:
    for i, t in enumerate(frames):
        nxt = frames[i + 1] if i + 1 < len(frames) else end
        f.write(f"file 'f/{i:05d}.jpg'\nduration {max(0.001, nxt - t):.4f}\n")
    f.write(f"file 'f/{len(frames)-1:05d}.jpg'\n")
total = end - t0
inputs = ['-f', 'concat', '-safe', '0', '-i', OUT + '/list.txt']; filt = []; mix = []
for i in range(NL):
    inputs += ['-i', CLIPS[i]]; d = max(0, int((marks[str(i)] / 1000 - t0) * 1000))
    filt.append(f'[{i+1}:a]adelay={d}|{d}[a{i}]'); mix.append(f'[a{i}]')
filt.append(f"{''.join(mix)}amix=inputs={NL}:normalize=0,apad[aout]")
filt.append("[0:v]fps=30,scale=1920:1080,format=yuv420p[vout]")
subprocess.run(['ffmpeg', '-y', '-v', 'error', *inputs, '-filter_complex', ';'.join(filt), '-map', '[vout]', '-map', '[aout]', '-t', f'{total:.2f}',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', OUT + '/guide.tmp.mp4'], check=True)
MEDIA = os.path.join(os.path.dirname(WEB + '/'), 'media/' + (sys.argv[3] if len(sys.argv) > 3 else 'xp')); os.makedirs(MEDIA, exist_ok=True)
os.rename(OUT + '/guide.tmp.mp4', f'{MEDIA}/{FILE}-guide.mp4')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '22', '-i', f'{MEDIA}/{FILE}-guide.mp4', '-frames:v', '1', '-q:v', '4', '-vf', 'scale=1280:-1', f'{MEDIA}/{FILE}-guide.jpg'], check=True)
print(len(frames), 'frames', round(total, 1), 's')
