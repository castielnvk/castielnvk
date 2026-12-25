"""Həmrəylik + Yeni il Reel (v2): musiqi audio/abba.* (istifadəçinin faylı, olarsa) + real fişəng səsləri (Mixkit) -> mix.wav
python3 mix.py [musiqinin başlanğıc saniyəsi]"""
import os, sys, glob
import numpy as np, librosa, soundfile as sf
SR, DUR = 48000, 15.0
HERE = os.path.dirname(os.path.abspath(__file__))
out = np.zeros((int(SR * DUR), 2)); rng = np.random.default_rng(4)
def load(name, start=0.0, length=None):
    y, _ = librosa.load(name if os.path.isabs(name) else os.path.join(HERE, 'audio', name), sr=SR, mono=False, offset=start, duration=length)
    y = np.atleast_2d(y)
    if y.shape[0] == 1: y = np.vstack([y, y])
    return y.T
def fade(y, a=.005, c=.05):
    n = len(y); t = np.arange(n) / SR
    return y * np.clip(np.minimum(t / a, 1) * np.minimum((n / SR - t) / c, 1), 0, 1)[:, None]
def add(y, at, gain=1.0, pan=0.0):
    i = int(round(at * SR)); j = max(0, -i); i = max(0, i); y = y[j: j + len(out) - i]
    out[i:i + len(y), 0] += y[:, 0] * gain * (1 - pan); out[i:i + len(y), 1] += y[:, 1] * gain * (1 + pan)
def lev(y, db):
    h = int(.05 * SR); m = max(np.sqrt(np.mean(y[k:k + h] ** 2)) for k in range(0, max(1, len(y) - h), h // 2))
    return y / (m + 1e-9) * 10 ** (db / 20)

ab = sorted(glob.glob(os.path.join(HERE, 'audio', 'abba.*')))
REF = -24.0                                                   # music level reference (dBFS RMS)
if ab:
    st = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
    m = load(ab[0], st, DUR); t = np.arange(len(m)) / SR
    m *= (np.minimum(t / .8, 1) * np.clip((DUR - t) / 1.5, 0, 1))[:, None]
    m = m / (np.sqrt(np.mean(m ** 2)) + 1e-9) * 10 ** (REF / 20)
    out[:len(m)] += m

S = lambda name, start, length, db, a=.003, c=.3: fade(lev(load(name, start, length), REF + db), a, c)
# sparklers 0-6.5 s: soft crackle
add(S('f3106.mp3', 1.0, 6.5, -14, .8, 1.2), 0.0, 1, -.2)
add(S('f3105.mp3', .6, 5.5, -16, .8, 1.0), 1.2, 1, .25)
# fireworks over the footage: booms where bursts appear (gold 6.5, beach 9.5, burst 12.5)
booms = [('f1689.mp3', 6.62, -2), ('f3103.mp3', 7.35, -5), ('f2990.mp3', 8.2, -6), ('f1689.mp3', 9.62, -1),
         ('f2989.mp3', 10.3, -5), ('f3103.mp3', 11.1, -4), ('f2990.mp3', 12.65, -6), ('f2989.mp3', 13.7, -8)]
for name, at, db in booms:
    y = load(name); k = int(np.argmax(np.abs(y[:, 0]) > .3 * np.abs(y[:, 0]).max()))
    add(fade(lev(y[max(0, k - 200):], REF + db), .002, .6), at, 1, float(rng.uniform(-.35, .35)))
add(S('f3106.mp3', 1.0, 7.0, -12, .5, 2.0), 7.0, 1, .1)        # crackle bed under the fireworks
t = np.arange(len(out)) / SR; out *= np.clip((DUR - t) / 1.2, 0, 1)[:, None]
sf.write(os.path.join(HERE, 'mix.wav'), out, SR, subtype='FLOAT')
print('ok', 'music:' + (ab[0] if ab else 'none'))
