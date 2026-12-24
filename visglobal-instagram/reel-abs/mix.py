"""ABŞ vizası Reel: Pixabay musiqisi (tanıtım Reel-indəki trek) + Envato səs effektləri -> mix.wav
python3 mix.py   (needs librosa; the audio/ files are listed in README.md)"""
import os
import wave
import numpy as np
import librosa

SR = 48000
DUR = 15.0
HERE = os.path.dirname(os.path.abspath(__file__))
A = lambda n: os.path.join(HERE, 'audio', n)
out = np.zeros((int(SR * DUR), 2))


def load(name, start=0.0, length=None, peak=None):
    y, _ = librosa.load(A(name), sr=SR, mono=False, offset=start, duration=length)
    y = np.atleast_2d(y)
    if y.shape[0] == 1:
        y = np.vstack([y, y])
    y = y.T
    if peak:
        y = y / (np.max(np.abs(y)) + 1e-9) * peak
    return y


def fade(y, a=.005, b=.05):
    n = len(y); t = np.arange(n) / SR
    e = np.minimum(t / a, 1) * np.minimum((n / SR - t) / b, 1)
    return y * np.clip(e, 0, 1)[:, None]


def add(y, at, gain=1.0):
    i = int(round(at * SR))
    j = max(0, -i); i = max(0, i)
    y = y[j: j + len(out) - i]
    out[i:i + len(y)] += y * gain



B = lambda n: 2.8 + n * 0.395
# ---- music: "Background Upbeat - Version 4" by BombinSound (Pixabay); video 2.8 s = the track's big hit at 26.69 s
OFF = 26.69 - 2.8
music = np.zeros((len(out), 2))
m = load('music.mp3', OFF, DUR); music[:len(m)] += m[:len(music)]
t = np.arange(len(music)) / SR
music *= (np.minimum(t / .3, 1) * np.clip((DUR - t) / 1.2, 0, 1))[:, None]
out += music * .30

def lev(y, db):
    h = int(.05 * SR); m = max(np.sqrt(np.mean(y[k:k + h] ** 2)) for k in range(0, max(1, len(y) - h), h // 2))
    return y / (m + 1e-9) * 10 ** (db / 20)
MUS = 20 * np.log10(np.sqrt(np.mean(music[int(3 * SR):int(12 * SR)] ** 2)) * .30 + 1e-9)
S = lambda name, start, length, db, a=.002, b=.08: fade(lev(load(name, start, length), MUS + db), a, b)

stamp = S('stamp.wav', .20, .9, 9, b=.25)
whoosh_in = S('whoosh-in.wav', 0, 1.8, 4, .01, .4)    # peak .95 s
fast = S('whoosh-fast.wav', 0, 1.0, 2, .005, .3)      # peak .35 s
short = S('whoosh-short.wav', 0, 1.0, 3, .005, .3)    # peak .35 s
big = S('whoosh-big.wav', 0, 2.6, 10, .01, .6)         # peak 1.45 s
click = S('click.wav', 0, .25, 8, .001, .06)          # click at .03 s
shutter = S('shutter.wav', 0, .5, 5, b=.15)

add(whoosh_in, .55 - .95)          # "ABŞ" lands
add(click, 1.35 + .15 - .03)       # question pill
add(short, 2.8 - .35)
for st in (B(1), B(4), B(8), B(11)):
    add(fast, st - .2, .35)
    add(click, st + .4 - .03)
add(short, B(7) - .35, .7)
add(short, B(15) - .35)
add(stamp, B(17) - .06)            # 444 ₼
add(shutter, B(17) - .03, .6)
add(big, B(23) - 1.45, .8)

import soundfile as sf
sf.write(os.path.join(HERE, 'mix.wav'), out, SR, subtype='FLOAT')
print('ok')
