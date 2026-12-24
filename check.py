"""One pass over a whole film: every word heard (recogniser), loudness and silence, every state of the picture, every word on the picture with the second it appears.
  python3 check.py <film.mp4> <out folder> <caption times.json or ->    writes <out>/<name>.json and <out>/<name>-N.jpg (sheets of all picture states)"""
import sys, os, json, subprocess, re, csv, io
import numpy as np, cv2
cv2.setNumThreads(1)
SR = 16000
HEAD, CAP, GX, GY = 86, 892, 1480, 790          # 1080p: header above HEAD, captions below CAP (films without burnt-in captions: 1040), the guide right of GX and below GY
FPS = 5.0


def run(c): return subprocess.run(c, capture_output=True)


def probe(p):
    j = json.loads(run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p]).stdout); o = {'dur': float(j['format']['duration']), 'bytes': int(j['format']['size'])}
    for s in j['streams']:
        if s['codec_type'] == 'video': o['v'] = [s['codec_name'], s['width'], s['height'], s['avg_frame_rate'], float(s.get('duration') or 0)]
        if s['codec_type'] == 'audio': o['a'] = [s['codec_name'], int(s['sample_rate']), s['channels'], float(s.get('duration') or 0)]
    return o


def loud(p):
    r = run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-vn', '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-']).stderr.decode(errors='ignore')
    g = lambda k: (lambda m: float(m[-1]) if m else None)(re.findall(k + r':\s+(-?[\d.]+|-inf)', r.replace('-inf', '-99')))
    return {'I': g('I'), 'LRA': g('LRA'), 'peak': g('Peak')}


def pcm(p): return np.frombuffer(run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']).stdout, np.float32)


_r = None
def words(x, chunk=24.0):
    global _r
    if _r is None:
        import sherpa_onnx; M = os.environ['ASR'] + '/'
        _r = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=M + 'encoder.int8.onnx', decoder=M + 'decoder.int8.onnx', joiner=M + 'joiner.int8.onnx', tokens=M + 'tokens.txt', num_threads=int(os.environ.get('ASR_T', '1')), model_type='nemo_transducer')
    out, i, n = [], 0, len(x)
    while i < n:
        j = min(n, i + int(chunk * SR))
        if j < n:   # cut at a quiet point
            w = int(.3 * SR); seg = x[j - 6 * SR:j]; e = [float((seg[k:k + w] ** 2).mean()) for k in range(0, len(seg) - w, w // 3)]; j = j - 6 * SR + int(np.argmin(e)) * (w // 3) + w // 2
        s = _r.create_stream(); s.accept_waveform(SR, x[i:j]); _r.decode_stream(s); r = s.result
        for t, tok in zip(r.timestamps, r.tokens):
            t = i / SR + t
            if tok.startswith(' ') or not out: out.append([round(t, 2), tok.strip()])
            else: out[-1][1] += tok
        i = j
    return out


def env(x):   # loudness of every 50 ms, whole dB
    w = SR // 20; n = len(x) // w; e = np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1) + 1e-12); return [int(v) for v in np.round(20 * np.log10(e))]


def film(p):   # all frames at 5 a second, small and grey; full size on demand
    c = cv2.VideoCapture(p); fps = c.get(cv2.CAP_PROP_FPS) or 25; step = max(1, round(fps / FPS)); small, T, k, bad = [], [], 0, 0
    while True:
        if not c.grab(): break
        if k % step == 0:
            ok, im = c.retrieve()
            if not ok: bad += 1
            else: small.append(cv2.cvtColor(cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)); T.append(k / fps)
        k += 1
    c.release(); return np.array(small), np.array(T), k / fps, bad, (im.shape if small else None)


def main(p, out, caps, mode=''):   # mode: m = a guide character stands bottom right, p = no captions in the picture, x = experiment guide
    global CAP, GX, HEAD
    if 'p' in mode: CAP = 1040
    if 'm' not in mode: GX = 9999
    if 'x' in mode: HEAD, CAP = 66, 910
    import time; tm = [time.time()]; lap = lambda k: (o.setdefault('sec', {}).__setitem__(k, round(time.time() - tm[0], 1)), tm.__setitem__(0, time.time()))
    name = os.path.splitext(os.path.basename(p))[0]; o = {'name': name, **probe(p), 'loud': loud(p)}
    o['errors'] = run(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a', '-f', 'null', '-']).stderr.decode(errors='ignore').strip()[:400]
    x = pcm(p); o['env'] = env(x); o['words'] = words(x); o['clip'] = int((np.abs(x) > .995).sum())
    lap('sound'); S, T, dur, bad, shape = film(p); lap('decode'); o['frames'] = [len(S), round(dur, 2), bad]
    f = 360 / 1080; h0, c0, gx, gy = int(HEAD * f), int(CAP * f), int(GX * f), int(GY * f)
    A = S; mv, amt = np.zeros(len(A), np.int64), np.zeros(len(A), np.int64)
    bg = [int(np.median(a[h0 + 2:c0 - 2, 4:40])) for a in A]
    def clean(a, v): a[:h0] = v; a[c0:] = v; a[gy:, gx:] = v          # the lesson area only
    for i, a in enumerate(A): clean(a, bg[i]); amt[i] = int((cv2.absdiff(a, np.full_like(a, bg[i])) > 14).sum())
    for i in range(1, len(A)): mv[i] = int((cv2.absdiff(A[i], A[i - 1]) > 24).sum())
    ink = lambda i: cv2.absdiff(A[i], np.full_like(A[i], bg[i])) > 14
    o['move'] = [int(v) for v in mv]; o['ink'] = [int(v) for v in amt[::5]]   # moved pixels (of 230400) between two looks
    o['blank'] = [round(float(T[i]), 1) for i in range(len(T)) if amt[i] < 60]
    # one look for every sentence: the fullest moment of its last 1.2 seconds, and one more every 4 seconds inside long sentences
    if caps: ends = [t for t, _ in caps[1:]] + [min(dur, float(T[-1]))]
    else: ends = list(np.arange(4, dur, 4)) + [float(T[-1])]
    look, prev = [], 0.0
    for e in ends:
        for m in np.arange(prev + 4, e - 2, 4): look.append(int(np.argmin(np.abs(T - m))))
        w = np.where((T <= e - .05) & (T >= max(prev, e - 1.4)))[0]
        if len(w): look.append(int(w[np.argmax(amt[w] - 3.0 * mv[w] + w * 1e-3)]))   # full and not moving
        prev = e
    look = sorted(set(look)); keep = []
    hand = 900   # pixels a moving finger may change
    for a, b in zip(look, look[1:] + [None]):
        if amt[a] < 60: continue
        if b is not None:
            gone = ink(a) & (cv2.absdiff(A[a], A[b]) > 30)          # ink of this look that is not there (or changed) at the next one
            if gone.sum() <= max(hand, .01 * amt[a]): continue                    # the next look shows all of it: keep the later one
        if keep:
            diff = (cv2.absdiff(A[a], A[keep[-1]]) > 30).sum()
            if diff <= hand: keep[-1] = a; continue
        keep.append(a)
    lap('looks')
    # full-size pictures of the kept states
    c = cv2.VideoCapture(p); fps = c.get(cv2.CAP_PROP_FPS) or 25; want = {int(round(T[a] * fps)): a for a in keep}; k = 0; big = {}
    while want and c.grab():
        if k in want: ok, im = c.retrieve(); big[want.pop(k)] = im
        k += 1
    c.release(); lap('big'); o['states'] = []; cells = []
    for a in keep:
        im = big.get(a)
        if im is None: continue
        if im.shape[0] != 1080: im = cv2.resize(im, (int(im.shape[1] * 1080 / im.shape[0]), 1080))
        area = im[HEAD:CAP].copy(); area[GY - HEAD:, GX:] = np.median(im[HEAD:CAP, 6:40].reshape(-1, 3), axis=0)
        t = ocr(area); st = {'t': round(float(T[a]), 2), 'w': []}
        for (x0, y0, x1, y1, h, txt) in t:   # when did these words appear: go back while the same patch looks the same
            X0, Y0, X1, Y1 = int(x0 / 3), int((y0 + HEAD) / 3), int(x1 / 3) + 1, int((y1 + HEAD) / 3) + 1; ref = A[a, Y0:Y1, X0:X1].astype(np.int16); i = a
            while i > 0 and np.abs(A[i - 1, Y0:Y1, X0:X1].astype(np.int16) - ref).mean() < 7: i -= 1
            j = a
            while j + 1 < len(A) and np.abs(A[j + 1, Y0:Y1, X0:X1].astype(np.int16) - ref).mean() < 7: j += 1
            st['w'].append([round(float(T[i]), 1), round(float(T[j]), 1), h, txt, [x0, y0 + HEAD, x1, y1 + HEAD]])
        tx = ' '.join(z[5] for z in t); g = cv2.cvtColor(area, cv2.COLOR_BGR2GRAY); m = (cv2.absdiff(g, np.full_like(g, int(np.median(g[:, 4:40])))) > 14).astype(np.uint8)
        for z in t: m[max(0, z[1] - 16):z[3] + 20, max(0, z[0] - 24):z[2] + 24] = 0
        st['art'] = int(m.sum()); o['states'].append(st)          # ink that is not words: drawings, formulas the reader could not read
        if re.search(r'video stops so|stops so you can', tx) or ('Camday' in tx and re.search(r'STAGE|Great|Well done|practi', tx)): st['card'] = 1; continue
        key = '|'.join(sorted(z[5] for z in t)); cells.append((st['t'], area, .40 if st['art'] > 9000 else .24, key))
        if len(cells) > 2 and cells[-3][3] == cells[-2][3] == key: del cells[-2]          # a moving picture with the same words: its first and its last look
    sheets(cells, out, name); lap('ocr'); json.dump(o, open(f'{out}/{name}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print(name, round(o['dur'], 1), 's', len(o['words']), 'words', len(look), 'looks', len(cells), 'states', o['sec'], flush=True)


def ocr(im):   # lines of text with their box and letter height
    cv2.imwrite('/dev/shm/o%d.png' % os.getpid(), cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)); r = run(['tesseract', '/dev/shm/o%d.png' % os.getpid(), '-', '--psm', '11', '-l', 'eng', 'tsv']).stdout.decode(errors='ignore'); L = {}
    for q in csv.DictReader(io.StringIO(r), delimiter='\t', quoting=csv.QUOTE_NONE):
        if q.get('level') != '5' or float(q['conf']) < 45 or not q['text'].strip(): continue
        L.setdefault((q['block_num'], q['par_num'], q['line_num']), []).append((int(q['left']), int(q['top']), int(q['width']), int(q['height']), q['text']))
    out = []
    for v in L.values():
        v.sort(); g = [[v[0]]]
        for a, b in zip(v, v[1:]): (g.append([b]) if b[0] - a[0] - a[2] > 60 else g[-1].append(b))
        for w in g:
            t = ' '.join(z[4] for z in w)
            if len(re.sub(r'\W', '', t)) < 1: continue
            out.append((min(z[0] for z in w), min(z[1] for z in w), max(z[0] + z[2] for z in w), max(z[1] + z[3] for z in w), int(np.median([z[3] for z in w])), t))
    return sorted(out, key=lambda z: (z[1] // 40, z[0]))


def sheets(cells, out, name, W=1560, H=1250):   # every state cropped to what is on it, packed in rows
    im, x, y, rowh, n = None, 0, 0, 0, 0
    def new(): return np.full((H, W, 3), 255, np.uint8)
    def save(im, y): cv2.imwrite(f'{out}/{name}-{n}.jpg', im[:min(H, y + 4)], [cv2.IMWRITE_JPEG_QUALITY, 62])
    for t, a, sc, _ in cells:
        g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY); m = np.abs(g.astype(np.int16) - int(np.median(g[:, 4:40]))) > 12; ys, xs = np.where(m)
        if not len(ys): continue
        x0, x1, y0, y1 = max(0, xs.min() - 12), min(a.shape[1], xs.max() + 12), max(0, ys.min() - 8), min(a.shape[0], ys.max() + 10)
        q = a[y0:y1, x0:x1]; q = cv2.resize(q, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA); h, w = q.shape[:2]
        if w < 90: q = cv2.copyMakeBorder(q, 0, 0, 0, 90 - w, cv2.BORDER_CONSTANT, value=(255, 255, 255)); w = 90
        if im is None: im = new()
        if x + w > W: x, y, rowh = 0, y + rowh + 6, 0
        if y + h + 18 > H: save(im, y); n += 1; im, x, y, rowh = new(), 0, 0, 0
        cv2.putText(im, f'{int(t // 60)}:{t % 60:04.1f}', (x + 3, y + 13), cv2.FONT_HERSHEY_SIMPLEX, .46, (0, 0, 200), 1, cv2.LINE_AA)
        im[y + 17:y + 17 + h, x:x + w] = q; cv2.rectangle(im, (x, y + 16), (x + w - 1, y + 17 + h), (190, 190, 190), 1); x += w + 8; rowh = max(rowh, h + 18)
    if im is not None: save(im, y + rowh)


if __name__ == '__main__':
    os.makedirs(sys.argv[2], exist_ok=True); main(sys.argv[1], sys.argv[2], json.load(open(sys.argv[3])) if len(sys.argv) > 3 and sys.argv[3] != '-' else None, sys.argv[4] if len(sys.argv) > 4 else '')
