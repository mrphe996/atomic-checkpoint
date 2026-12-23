"""Recordings of English Progress Check papers (VoiceZuno, ElevenLabs voices): every voice reads all its lines in one text_to_speech call, this script joins them.
  python3 tools/pc_rec.py plan <paper.txt> …    -> one block per voice: title, voice id, speed, lines (send each as one text_to_speech call, split "paragraph",
                                                   options {"language":"en","speed":…}, _save_result_to_file true); a block of 2,000 characters or more is written to a file and
                                                   named by one line "sha256:…:path" that is the text of the call (plan many papers at once: up to 20,000 characters a voice). Lines are remembered: after a change of the script, plan gives the changed lines only.
  python3 tools/pc_rec.py build <paper.txt> …   -> joins the clips, compares them with the script by speech recognition, sets speed and loudness,
                                                   writes web/media/papers/<id>/<n>.mp3 (it skips the files that are there)
Who speaks: the paper field `cast: Kate girl, Leo boy2, Mr Reed man2, Narrator guide` (girl, boy, woman, man, grandma, grandpa, guide; "2" = the second voice of the type).
Voices: content/private/align/esl/voices.json. Clips, the memory of titles and the speech recognition model (github k2-fsa/sherpa-onnx, asr-models, sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8.tar.bz2): ~/esl-work, not /tmp (it was emptied once, 23 Dec 2026)."""
import difflib, glob, hashlib, json, os, re, subprocess, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP = os.path.expanduser('~/esl-work/'); MAP = TMP + 'pcmap.json'; CL = TMP + 'clips/'; SR = 44100
V = json.load(open(ROOT + '/content/private/align/esl/voices.json')); M = json.load(open(MAP)) if os.path.exists(MAP) else {}; os.makedirs(CL, exist_ok=True)
SPEED = {'Alice': 0.88, 'Emmaline': 0.71, 'Lucy': 0.7, 'Peter': 0.73, 'Adam Greene': 0.76, 'Juliet': 0.73, 'Adela': 0.75, 'James': 0.8, 'Andrew': 0.72, 'Harriet': 0.75, 'Grandfather Joe': 0.75}   # so that every voice reads about 145 words a minute (measured 23 Dec 2026)


def paper(f):
    """id, {file: [(speaker, text)]}, {speaker: (voice id, name)}"""
    pid, cast, out, cur = '', {}, {}, None
    for l in open(f, encoding='utf-8'):
        l = l.rstrip()
        if l.startswith('paper:'): pid = l[6:].strip()
        elif l.startswith('cast:'):
            for x in l[5:].split(','):
                name, typ = x.strip().rsplit(' ', 1); k = typ.rstrip('2'); L = [V['guide']] if k == 'guide' else V[k]; cast[name] = tuple(L[1 if typ.endswith('2') else 0])
        elif l.startswith('listen:'): cur = out.setdefault(l[7:].split('|')[0].strip(), [])
        elif l.startswith('script:'): who, text = l[7:].strip().split(': ', 1); cur.append((who, text)); assert who in cast, f'{f}: "{who}" is not in cast:'
        elif l.startswith('  ') and cur: cur[-1] = (cur[-1][0], cur[-1][1] + ' ' + l.strip())
        elif l.startswith('---'): cur = None
    return pid, out, cast


def plan(files):
    by, done = {}, {tuple(x) for v in M.values() for x in v}
    for f in files:
        pid, recs, cast = paper(f)
        for rec, turns in recs.items():
            for i, (who, text) in enumerate(turns):
                assert len(re.sub(r'\W', '', text)) > 4, f'{pid} {rec}: "{text}" is too short for the voice service (5 letters)'
                if (pid, rec, i, text) not in done: by.setdefault(cast[who], []).append((pid, rec, i, text))
    for (vid, name), L in by.items():
        k = 1 + max([int(t.split('-')[1]) for t in M] or [0]); t = f'pcr-{k}'; M[t] = [list(x) for x in L]
        text = '\n\n'.join(x[3] for x in L); head = f'### {t} | {name} {vid} | speed {SPEED.get(name, 0.82)} | {len(L)} lines, {len(text)} characters'; assert len(text) < 20000, f'{name}: more than 20,000 characters, plan fewer papers'
        if len(text) < 2000: print(head + '\n' + text + '\n'); continue
        f = f'{ROOT}/content/private/pc2/esl/voice/{t}.txt'; os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf-8').write(text); print(f'{head}\nsha256:{hashlib.sha256(text.encode()).hexdigest()}:{f}\n')   # a long text goes into the call as this one line
    json.dump(M, open(MAP, 'w'))


def clips():
    C = {}
    for f in sorted(glob.glob('/tmp/claude-tool-results/*/toolu_*.txt'), key=os.path.getmtime):
        try: d = json.load(open(f))
        except Exception: continue
        for j in (d.get('jobs') if isinstance(d, dict) else None) or []:
            m = re.match(r'(pcr-\d+)(?: – (\d+))?$', j.get('title') or '')
            if m and j.get('status') == 'completed' and m[1] in M and int(m[2] or 1) <= len(M[m[1]]): C[tuple(M[m[1]][int(m[2] or 1) - 1])] = (j['id'], j['audio_url'])
    return C


R = None
def heard(wav):
    """what speech recognition hears in 16 kHz mono samples"""
    global R
    if R is None:
        import sherpa_onnx; D = TMP + 'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
        R = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=D + 'encoder.int8.onnx', decoder=D + 'decoder.int8.onnx', joiner=D + 'joiner.int8.onnx', tokens=D + 'tokens.txt', num_threads=2, model_type='nemo_transducer')
    c, T = [0], []
    while len(wav) - c[-1] > 16000 * 32:   # cut at the quietest point near every 25 s
        a = c[-1] + 16000 * 18; c.append(a + int(np.convolve(np.abs(wav[a:a + 160000]), np.ones(3200) / 3200, 'same').argmin()))
    for a, b in zip(c, c[1:] + [len(wav)]):
        s = R.create_stream(); s.accept_waveform(16000, wav[a:b]); R.decode_stream(s); T.append(s.result.text.strip())
    return ' '.join(T)


def pcm(f, rate): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', '-i', f, '-ac', '1', '-ar', str(rate), '-f', 's16le', '-'], capture_output=True).stdout, dtype=np.int16).astype(np.float32) / 32768
norm = lambda t: re.findall(r"[a-z0-9']+", t.lower().replace('’', "'").replace('-', ' '))


def build(files):
    C = clips()
    for f in files:
        pid, recs, cast = paper(f)
        for rec, turns in recs.items():
            out = f'{ROOT}/web/media/papers/{pid}/{rec}'; os.makedirs(os.path.dirname(out), exist_ok=True)
            if os.path.exists(out): continue
            K = [(pid, rec, i, t) for i, (_, t) in enumerate(turns)]; miss = [k[2] for k in K if k not in C]
            if miss: print(f'{pid} {rec}: lines without a clip: {miss}'); continue
            P = []
            for i, (who, text) in enumerate(turns):
                jid, url = C[K[i]]; c = CL + jid + '.mp3'
                if not os.path.exists(c): subprocess.run(['curl', '-sS', '-L', '-o', c, url], check=True)
                x = pcm(c, SR); e = np.convolve(np.abs(x), np.ones(441) / 441, 'same'); on = np.where(e > max(0.004, e.max() * 0.02))[0]; x = x[max(0, on[0] - int(.03 * SR)):min(len(x), on[-1] + int(.12 * SR))].copy()
                x *= 0.09 / max(1e-4, np.sqrt((x[np.abs(x) > 0.02] ** 2).mean())); F = int(.01 * SR); x[:F] *= np.linspace(0, 1, F); x[-F:] *= np.linspace(1, 0, F)
                # a pause before every turn; a long one before the narrator opens the next conversation, and time to look at the pictures after the question
                if i: P.append(np.zeros(int((2.4 if cast[who][1] == 'Alice' else 1.4 if cast[turns[i - 1][0]][1] == 'Alice' else 0.45 if turns[i - 1][0] != who else 0.8) * SR), np.float32))
                P.append(x)
            y = np.clip(np.concatenate(P), -1, 1); w = f'{TMP}rec-{pid}-{rec}.wav'
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', w], input=(y * 32767).astype(np.int16).tobytes(), check=True)
            want, got = norm(' '.join(t for _, t in turns)), norm(heard(pcm(w, 16000))); sm = difflib.SequenceMatcher(None, want, got, autojunk=False)
            diff = [(' '.join(want[a:b]), ' '.join(got[c:d])) for op, a, b, c, d in sm.get_opcodes() if op != 'equal']; speech = sum(len(p) for p in P if np.abs(p).max() > 0) / SR; wpm = len(want) / speech * 60; r = min(1.0, 150 / wpm)
            print(f'{pid} {rec}: {len(y) / SR:.0f} s, {wpm:.0f} words a minute, match {sm.ratio():.3f}', [d for d in diff if d[0].replace(' ', '') != d[1].replace(' ', '')][:12])
            if r < 0.84: print('   TOO FAST, record again'); continue
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', w, '-af', (f'atempo={r:.3f},' if r < 0.99 else '') + 'loudnorm=I=-17:TP=-1.5:LRA=11,apad=pad_dur=0.4', '-ar', '44100', '-ac', '1', '-b:a', '64k', out], check=True)


if __name__ == '__main__': {'plan': plan, 'build': build}[sys.argv[1]](sys.argv[2:])
