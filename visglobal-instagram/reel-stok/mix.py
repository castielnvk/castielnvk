"""Mix the Pixabay music track and real sound effects for the stock reel -> mix.wav
python3 mix.py   (needs librosa; the audio/ files are listed in README.md)"""
import os
import wave
import numpy as np
import librosa

SR = 48000
DUR = 22.0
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


# ---- music: "Background Upbeat - Version 4 (Happy Upbeat)" by BombinSound (Pixabay) ----
# video 3.0 s = the track's big hit at 26.69 s; at video 16.62 s jump 20 beats ahead (40.31 -> 48.205 s)
# so the track's own ending rings out under the logo end card.
OFF = 26.69 - 3.0
CUT_V = 40.31 - OFF
XF = .12
part1 = load('music.mp3', OFF, CUT_V + XF)
part2 = load('music.mp3', 48.205, DUR - CUT_V)
n1 = int(CUT_V * SR); nx = int(XF * SR)
music = np.zeros((len(out), 2))
music[:len(part1)] += part1[:len(out)]
ramp = np.linspace(0, 1, nx)[:, None]
music[n1:n1 + nx] *= np.cos(ramp * np.pi / 2)
music[n1 + nx:] = 0
p2 = part2.copy(); p2[:nx] *= np.sin(ramp * np.pi / 2)
music[n1:n1 + len(p2)] += p2[:len(music) - n1]
t = np.arange(len(music)) / SR
music *= (np.minimum(t / .4, 1) * np.clip((DUR - t) / 1.0, 0, 1))[:, None]
out += music * .30

# ---- sound effects (Envato Elements, see README) ----
# each effect is levelled by the RMS of its loudest 50 ms, so the gains below are in dB against the music
def lev(y, db):
    h = int(.05 * SR); m = max(np.sqrt(np.mean(y[k:k + h] ** 2)) for k in range(0, max(1, len(y) - h), h // 2))
    return y / (m + 1e-9) * 10 ** (db / 20)


MUS = 20 * np.log10(np.sqrt(np.mean(music[int(5 * SR):int(16 * SR)] ** 2)) * .30 + 1e-9)  # music RMS in the mix
S = lambda name, start, length, db, a=.002, b=.08: fade(lev(load(name, start, length), MUS + db), a, b)

stamp = S('stamp.wav', .20, .9, 8, b=.25)           # hit .06 s into each slice
stamp2 = S('stamp2.wav', .97, .5, 5, b=.2)
for hit, y in zip((3.395, 4.185, 4.974), (stamp, stamp2, stamp)):
    add(y, hit - .06)
shutter = S('shutter.wav', 0, .5, 6, b=.15)          # click at .03 s
whoosh_in = S('whoosh-in.wav', 0, 1.8, 5, .01, .4)    # peak .95 s
fast = S('whoosh-fast.wav', 0, 1.0, 2, .005, .3)      # peak .35 s
short = S('whoosh-short.wav', 0, 1.0, 3, .005, .3)    # peak .35 s
big = S('whoosh-big.wav', 0, 2.6, 12, .01, .6)         # peak 1.45 s
click = S('click.wav', 0, .25, 8, .001, .06)          # click at .03 s

add(whoosh_in, 6.0 - .95)
for cut in (6.0, 7.5, 9.0):
    add(shutter, cut - .03)
for cut in (7.5, 9.0):
    add(fast, cut - .35, .7)
add(short, 10.5 - .35)
for i in range(4):
    st = 10.85 + i * .5
    add(fast, st - .2, .35)
    add(click, st + .4 - .03)
add(short, 14.0 - .35)
add(click, 14.62 - .03)
add(big, 16.0 - 1.45)
plane = fade(lev(load('airplane.wav', 4.3, 4.8), MUS + 12), .6, 1.4)  # fly-by peak (5.9 s) lands at 17.6 s
add(plane, 16.0)

import soundfile as sf  # float WAV: no clipping here, the final ffmpeg step limits peaks
sf.write(os.path.join(HERE, 'mix.wav'), out, SR, subtype='FLOAT')
print('ok')
