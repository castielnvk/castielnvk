"""Sound for the location story -> mix.wav. Uses ../reel-stok/audio (Pixabay music, Envato SFX; see that README)."""
import os
import numpy as np
import librosa
import soundfile as sf

SR = 48000
DUR = 9.5
HERE = os.path.dirname(os.path.abspath(__file__))
A = lambda n: os.path.join(HERE, '..', 'reel-stok', 'audio', n)
out = np.zeros((int(SR * DUR), 2))


def load(name, start=0.0, length=None):
    y, _ = librosa.load(A(name), sr=SR, mono=False, offset=start, duration=length)
    y = np.atleast_2d(y)
    return (np.vstack([y, y]) if y.shape[0] == 1 else y).T


def fade(y, a=.005, b=.08):
    n = len(y); t = np.arange(n) / SR
    return y * np.clip(np.minimum(t / a, 1) * np.minimum((n / SR - t) / b, 1), 0, 1)[:, None]


def lev(y, db):  # loudest 50 ms RMS -> db
    h = int(.05 * SR); m = max(np.sqrt(np.mean(y[k:k + h] ** 2)) for k in range(0, max(1, len(y) - h), h // 2))
    return y / (m + 1e-9) * 10 ** (db / 20)


def add(y, at, gain=1.0):
    i = int(round(at * SR)); y = y[: len(out) - i]; out[i:i + len(y)] += y * gain


# music: the calmer opening of the same track, under everything
m = load('music.mp3', 0, DUR)[:len(out)]
t = np.arange(len(m)) / SR
m *= (np.minimum(t / .5, 1) * np.clip((DUR - t) / 1.5, 0, 1))[:, None]
out[:len(m)] += m * .28
MUS = 20 * np.log10(np.sqrt(np.mean(out[int(2 * SR):int(8 * SR)] ** 2)) + 1e-9)

add(fade(lev(load('whoosh-big.wav', 0, 2.6), MUS + 6), .3, .6), 2.2)          # camera dive, peak ~3.65 s
add(fade(lev(load('whoosh-short.wav', 0, 1.0), MUS + 3), .005, .3), 4.6 - .35)  # pin falls
add(fade(lev(load('stamp.wav', .20, .9), MUS + 8), .002, .25), 5.1 - .06)        # pin lands
add(fade(lev(load('whoosh-fast.wav', 0, 1.0), MUS + 1), .005, .3), 5.4 - .2)     # card slides in
add(fade(lev(load('click.wav', 0, .25), MUS + 7), .001, .06), 6.05 - .03)
sf.write(os.path.join(HERE, 'mix.wav'), out, SR, subtype='FLOAT')
print('ok')
