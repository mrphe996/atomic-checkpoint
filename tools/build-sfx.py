"""CamDay sound effects: every effect is synthesised here (original, no sound packs) and written to web/media/sfx/<name>.mp3,
plus web/media/sfx/index.json (duration and size of each file). Run: python3 tools/build-sfx.py"""
import json, os, subprocess, tempfile, wave
import numpy as np

SR = 44100
OUT = os.path.join(os.path.dirname(__file__), '..', 'web', 'media', 'sfx')
rng = np.random.default_rng(7)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)   # MIDI note → Hz


def env(n, a=0.005, d=0.25):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a) * np.exp(-t / d)
    return e


def note(f, dur, kind='bell', vol=1.0, d=None):
    n = int(dur * SR); t = np.arange(n) / SR
    if kind == 'bell':      # soft bell: sine + a little 2nd and 3rd partial
        w = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t) + 0.08 * np.sin(2 * np.pi * 3.01 * f * t); e = env(n, 0.004, d or dur / 3)
    elif kind == 'marimba':  # warm wooden tone for Stages 1–3
        w = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t / 0.03); e = env(n, 0.003, d or dur / 3.5)
    elif kind == 'soft':     # plain sine, for the quiet Stage 7–9 set
        w = np.sin(2 * np.pi * f * t); e = env(n, 0.006, d or dur / 3)
    elif kind == 'pluck':
        w = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / 0.02); e = env(n, 0.002, d or dur / 5)
    elif kind == 'synth':    # future city: soft square-ish
        w = np.tanh(2.2 * np.sin(2 * np.pi * f * t)) * 0.7; e = env(n, 0.004, d or dur / 3)
    return w * e * vol


def mix(parts, total=None):
    end = max(int(s * SR) + len(p) for s, p in parts)
    buf = np.zeros(max(end, int((total or 0) * SR)))
    for s, p in parts:
        i = int(s * SR); buf[i:i + len(p)] += p
    return buf


def seq(notes, step, kind, dur, vol=1.0, start=0.0):
    return [(start + i * step, note(hz(m), dur, kind, vol)) for i, m in enumerate(notes)]


def noise(dur, lp=4000, vol=1.0):
    n = int(dur * SR); x = rng.standard_normal(n)
    a = np.exp(-2 * np.pi * lp / SR); y = np.zeros(n); p = 0.0
    for i in range(n): p = (1 - a) * x[i] + a * p; y[i] = p   # one-pole low-pass
    return y / (np.abs(y).max() + 1e-9) * vol


def knock(vol=1.0, f=200):
    n = int(0.16 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * f * t * (1 - 0.15 * t / 0.16)) * np.exp(-t / 0.035)
    click = noise(0.16, 2500) * np.exp(-t / 0.006) * 0.35
    return (body + click) * vol


def clap():
    n = int(0.09 * SR); t = np.arange(n) / SR
    return noise(0.09, 3500) * (np.exp(-t / 0.012) + 0.4 * np.exp(-((t - 0.012) % 0.011) / 0.004) * (t < 0.03))


def applause(dur, density=40):
    buf = np.zeros(int(dur * SR)); c = clap()
    for _ in range(int(dur * density)):
        s = rng.uniform(0, dur - 0.1); i = int(s * SR); g = rng.uniform(0.25, 1) * min(1, s / 0.35) * min(1, (dur - s) / 0.6)
        buf[i:i + len(c)] += c * g
    return buf


def bubbles(n=6, start=0.0):
    out = []
    for k in range(n):
        d = 0.09; t = np.arange(int(d * SR)) / SR; f0 = rng.uniform(500, 900)
        out.append((start + k * 0.07 + rng.uniform(0, 0.03), np.sin(2 * np.pi * (f0 + 2500 * t) * t) * np.exp(-t / 0.03) * 0.5))
    return out


def norm(x, peak):
    x = x - np.mean(x)
    fade = min(len(x), int(0.02 * SR)); x[-fade:] *= np.linspace(1, 0, fade)
    return x / (np.abs(x).max() + 1e-9) * peak


# peak level per file (0–1): right is louder than wrong; Stage 7–9 is quieter
FX = {}
C5, D5, E5, F5, G5, A5, B5, C6, E6, G6, C7 = 72, 74, 76, 77, 79, 81, 83, 84, 88, 91, 96
FX['dung'] = (mix(seq([E5, A5], 0.11, 'bell', 0.32)), 0.55)
FX['dung-nho'] = (mix(seq([C5, G5], 0.13, 'marimba', 0.34)), 0.6)
FX['dung-lon'] = (mix(seq([A5, E6], 0.08, 'soft', 0.22)), 0.32)
FX['sai'] = (knock(1, 210), 0.3)
FX['sai-nho'] = (knock(1, 240), 0.32)
FX['sai-lon'] = (knock(1, 190), 0.2)
FX['sua-dung'] = (mix(seq([C5, E5, G5, C6], 0.09, 'bell', 0.4)), 0.58)
FX['sua-dung-nho'] = (mix(seq([C5, E5, G5, C6], 0.1, 'marimba', 0.42)), 0.62)
FX['sua-dung-lon'] = (mix(seq([E5, A5, C6], 0.07, 'soft', 0.26)), 0.34)
FX['buoc-giai'] = (note(hz(C7), 0.07, 'pluck', d=0.018), 0.28)
FX['ghep'] = (mix([(0, note(hz(G5), 0.12, 'pluck')), (0.035, note(hz(C6), 0.14, 'pluck'))]), 0.42)
FX['ghep-xong'] = (mix([(0, note(hz(G5), 0.12, 'pluck')), (0.035, note(hz(C6), 0.14, 'pluck'))] + seq([E6, G6, C7], 0.09, 'bell', 0.35, 0.8, 0.2)), 0.5)
FX['xong-practice'] = (mix(seq([G5 - 12, C5, E5, G5], 0.13, 'bell', 0.45) + [(0.55, note(hz(C6), 0.9, 'bell', 0.7)), (0.55, note(hz(E5), 0.9, 'bell', 0.5)), (0.55, note(hz(G5), 0.9, 'bell', 0.5))]), 0.55)
FX['xong-practice-lon'] = (mix(seq([C5, E5, G5], 0.12, 'soft', 0.4) + [(0.36, note(hz(C6), 0.7, 'soft', 0.6))]), 0.32)
FX['da-nop'] = (mix([(0, note(hz(A5 - 12), 0.35, 'soft')), (0.13, note(hz(E5), 0.4, 'soft', 0.8))]), 0.35)
STAR = [C6, E6, G6]; STEP = 0.35   # the star animation shows one star every 0.35 s
for k in (1, 2, 3): FX[f'sao-{k}'] = (mix(seq(STAR[:k], STEP, 'bell', 0.5) , total=STEP * (k - 1) + 0.5), 0.5)
FAN = [C5, E5, G5, C6]
def fanfare(kind, extra=()):
    return mix(seq(FAN, 0.12, kind, 0.4) + [(0.5, note(hz(C6), 1.0, kind, 0.8)), (0.5, note(hz(G5), 1.0, kind, 0.55)), (0.5, note(hz(E5), 1.0, kind, 0.5))] + list(extra))
FX['xong-dao-1'] = (fanfare('marimba', [(1.15, note(hz(C7 + 2), 0.09, 'pluck', 0.4)), (1.27, note(hz(C7 + 4), 0.09, 'pluck', 0.4))]), 0.6)   # forest: a bird call
FX['xong-dao-2'] = (mix(bubbles(7) + [(0.45, fanfare('bell'))]), 0.6)                                                            # reef: bubbles first
FX['xong-dao-3'] = (fanfare('bell', seq([C7, G6, E6 + 12], 0.07, 'bell', 0.5, 0.35, 1.2)), 0.6)                                  # mountains: crystal chimes
FX['xong-dao-4'] = (mix([(0, noise(1.6, 600, 0.18) * np.sin(np.linspace(0, np.pi, int(1.6 * SR))))] + [(0, fanfare('bell'))]), 0.6)   # islands: a wave
FX['xong-dao-5'] = (fanfare('bell', seq([G6, C7, E6 + 12], 0.16, 'bell', 0.7, 0.5, 1.3)), 0.6)                                   # galaxy: three bright notes ring out
FX['xong-dao-6'] = (fanfare('synth'), 0.5)                                                                                       # future city
FX['xong-unit-lon'] = (mix(seq([G5, C6, E6], 0.14, 'soft', 0.6)), 0.3)
def journey(star_lead=0.0):
    music = fanfare('bell'); claps = applause(3.4)
    parts = [(star_lead, music), (star_lead + 0.3, claps * 1.6), (star_lead + 1.6, note(hz(C6 + 12), 1.4, 'bell', 0.5)), (star_lead + 1.6, note(hz(G6), 1.4, 'bell', 0.4))]
    return mix(parts)
FX['xong-hanh-trinh'] = (journey(), 0.62)
FX['sao-hanh-trinh'] = (mix(seq(STAR, STEP, 'bell', 0.5) + [(0, journey(STEP * 3))]), 0.62)   # 3 stars, then the journey finale, mixed as one clip


def write(name, x, peak):
    x = norm(x, peak); pcm = (x * 32767).astype('<i2')
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f: wav = f.name
    with wave.open(wav, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    dst = os.path.join(OUT, name + '.mp3')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-ac', '1', '-ar', '44100', '-b:a', '48k' if len(x) > 2 * SR else '64k', dst], check=True); os.unlink(wav)
    return {'dur': round(len(x) / SR, 2), 'kb': round(os.path.getsize(dst) / 1024, 1)}


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    idx = {k: write(k, x, p) for k, (x, p) in FX.items()}
    json.dump(idx, open(os.path.join(OUT, 'index.json'), 'w'), indent=0)
    assert all(v['kb'] < 30 for v in idx.values()), {k: v for k, v in idx.items() if v['kb'] >= 30}
    print(len(idx), 'files', round(sum(v['kb'] for v in idx.values()), 1), 'KB'); [print(k, v) for k, v in idx.items()]
