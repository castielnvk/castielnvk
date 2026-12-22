"""Səs: Mixkit "Staring at the Night Sky" (Alejandro Magaña) + tablo klikləri (Mixkit 1124, 1125, 2568).
python3 mix.py -> mix.wav"""
import json, os
import numpy as np, librosa, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
A = lambda n: os.path.join(HERE, 'audio', n)
SR, DUR = 48000, 14.0
N = int(SR * DUR)
rng = np.random.default_rng(3)

def load(n, offset=0, dur=None):
    y, _ = librosa.load(A(n), sr=SR, mono=False, offset=offset, duration=dur)
    if y.ndim == 1: y = np.stack([y, y])
    return y

out = np.zeros((2, N))

# music from the start of the track, gentle fade-out at the end
mus = load('m168.mp3', 0, DUR)[:, :N]
env = np.ones(mus.shape[1]); f = int(SR * 1.8); env[-f:] = np.linspace(1, 0, f) ** 1.5
mus *= env
mus_rms = np.sqrt(np.mean(mus[:, int(SR*2):int(SR*10)] ** 2))
out[:, :mus.shape[1]] += mus * .55

# clicks
clicks = []
for n in ('c1124.mp3', 'c1125.mp3', 'c2568.mp3'):
    y = load(n).mean(0)
    k = np.argmax(np.abs(y) > .1 * np.abs(y).max())
    y = y[max(0, k - 48): k + int(SR * .09)]
    y *= np.hanning(len(y) * 2)[len(y):] ** .5  # quick decay tail
    y /= np.abs(y).max()
    clicks.append(y)

ev = json.load(open(os.path.join(HERE, 'events.json')))
target = mus_rms * .55 * 10 ** (4 / 20)  # clatter a bit above music
for e in ev:
    c = clicks[rng.integers(len(clicks))]
    rate = rng.uniform(.85, 1.2) * (.8 if e['last'] else 1)
    c = librosa.resample(c, orig_sr=SR, target_sr=int(SR / rate))
    g = target * rng.uniform(.45, .9) * (1.5 if e['last'] else 1) * 2.2
    pan = rng.uniform(-.35, .35)
    i = int(e['t'] * SR); j = min(N, i + len(c))
    out[0, i:j] += c[:j - i] * g * (1 - pan)
    out[1, i:j] += c[:j - i] * g * (1 + pan)

sf.write(os.path.join(HERE, 'mix.wav'), out.T, SR, subtype='FLOAT')
print('ok peak', np.abs(out).max())
