"""Musiqi: istifadəçinin göndərdiyi "Sad Melancholic Piano" (cleanmindsounds), əvvəldən 20 saniyə.
Tablo səsi: Mixkit klikləri (1124, 1125, 2568), çox yumşaq: tonu boğulmuş, musiqidən xeyli aşağı.
python3 mix.py -> mix.wav"""
import json, os
import numpy as np, librosa, soundfile as sf
from scipy.signal import butter, sosfilt

HERE = os.path.dirname(os.path.abspath(__file__))
SR, DUR = 48000, 20.0
N = int(SR * DUR)
rng = np.random.default_rng(5)

y, _ = librosa.load(os.path.join(HERE, '..', 'reel-pencere', 'audio', 'user-piano.wav'), sr=SR, mono=False, duration=DUR)
y = y[:, :N]
env = np.ones(y.shape[1]); f = int(SR * 3.0); env[-f:] = np.linspace(1, 0, f) ** 1.6
out = np.zeros((2, N)); out[:, :y.shape[1]] += y * env
mus_rms = np.sqrt(np.mean(out[:, SR:SR * 12] ** 2))

lp = butter(4, 2600, 'low', fs=SR, output='sos')
clicks = []
for n in ('c1124.mp3', 'c1125.mp3', 'c2568.mp3'):
    c, _ = librosa.load(os.path.join(HERE, 'audio', n), sr=SR)
    k = np.argmax(np.abs(c) > .1 * np.abs(c).max())
    c = c[max(0, k - 48): k + int(SR * .08)]
    c *= np.hanning(len(c) * 2)[len(c):] ** .6
    c = sosfilt(lp, c); c /= np.abs(c).max()
    clicks.append(c)

ev = json.load(open(os.path.join(HERE, 'events.json')))
base = mus_rms * 10 ** (-1 / 20) * 2.0   # musiqidən aşağı
for e in ev:
    c = clicks[rng.integers(len(clicks))]
    c = librosa.resample(c, orig_sr=SR, target_sr=int(SR / rng.uniform(.9, 1.15)))
    g = base * rng.uniform(.35, .7) * (1.6 if e['last'] else 1)
    pan = rng.uniform(-.3, .3)
    i = int(e['t'] * SR); j = min(N, i + len(c))
    out[0, i:j] += c[:j - i] * g * (1 - pan); out[1, i:j] += c[:j - i] * g * (1 + pan)

sf.write(os.path.join(HERE, 'mix.wav'), out.T, SR, subtype='FLOAT')
print('ok', len(ev), 'clicks')
