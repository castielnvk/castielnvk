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
out += music * .42

# ---- sound effects (Pixabay) ----
stamp = fade(load('stamp.mp3', .50, .9, peak=.9), .002, .2)          # hit at .06 s into the slice
for hit in (3.395, 4.185, 4.974):
    add(stamp, hit - .06, 1.80)
shutter = fade(load('shutter.mp3', 0, .34, peak=.7))
air = fade(load('swoosh-air.mp3', 0, 1.6, peak=.6), .01, .4)            # peak at .9 s
fast = fade(load('swoosh-fast.mp3', 0, 1.0, peak=.5), .005, .2)          # peak at .15 s
simple = fade(load('whoosh-simple.mp3', 0, .57, peak=.5), .005, .1)      # peak at .15 s
cine = fade(load('whoosh-cinematic.mp3', 0, 2.1, peak=.6), .01, .4)      # peak at .9 s
click = fade(load('click.mp3', 0, .3, peak=.55), .002, .08)              # hit at .06 s

add(air, 6.0 - .9, 0.99)
for cut in (6.0, 7.5, 9.0):
    add(shutter, cut - .03, 2.8)
for cut in (7.5, 9.0):
    add(fast, cut - .15, 1.0)
add(simple, 10.5 - .15, 1.08)
for i in range(4):
    st = 10.85 + i * .5
    add(fast, st, 0.40)
    add(click, st + .4 - .06, 2.4)
add(simple, 14.0 - .15, 1.08)
add(click, 14.62 - .06, 2.4)
add(cine, 16.0 - .9, 1.08)
plane = fade(load('airplane.mp3', 3.0, 4.6, peak=.7), .6, 1.4)           # fly-by peak (4.6 s) lands at 17.6 s
add(plane, 16.0, 0.99)

out /= max(1.0, np.max(np.abs(out)) / .95)
with wave.open(os.path.join(HERE, 'mix.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
print('ok')
