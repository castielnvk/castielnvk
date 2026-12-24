"""ABŞ vizası Reel (v2): Mixkit musiqisi (energetic, trek 706) + Envato səs effektləri -> mix.wav
Video 0 s = trekin 1.788 s-dəki vuruşu; vuruş = 0.4283 s."""
import os
import numpy as np, librosa, soundfile as sf
SR, DUR = 48000, 11.1358
HERE = os.path.dirname(os.path.abspath(__file__))
P = 0.4283; b = lambda n: n * P
out = np.zeros((int(SR * DUR), 2))

def load(name, start=0.0, length=None):
    y, _ = librosa.load(os.path.join(HERE, 'audio', name), sr=SR, mono=False, offset=start, duration=length)
    y = np.atleast_2d(y)
    if y.shape[0] == 1: y = np.vstack([y, y])
    return y.T
def fade(y, a=.005, c=.05):
    n = len(y); t = np.arange(n) / SR
    return y * np.clip(np.minimum(t / a, 1) * np.minimum((n / SR - t) / c, 1), 0, 1)[:, None]
def add(y, at, gain=1.0):
    i = int(round(at * SR)); j = max(0, -i); i = max(0, i); y = y[j: j + len(out) - i]; out[i:i + len(y)] += y * gain
def lev(y, db):
    h = int(.05 * SR); m = max(np.sqrt(np.mean(y[k:k + h] ** 2)) for k in range(0, max(1, len(y) - h), h // 2))
    return y / (m + 1e-9) * 10 ** (db / 20)

music = np.zeros_like(out); m = load('music2.mp3', 1.788 - .03, DUR); music[:len(m)] += m[:len(music)]
t = np.arange(len(music)) / SR
music *= (np.minimum(t / .03, 1) * np.clip((DUR - t) / .8, 0, 1))[:, None]
out += music * .32
MUS = 20 * np.log10(np.sqrt(np.mean(music[int(1 * SR):int(9 * SR)] ** 2)) * .32 + 1e-9)
S = lambda name, start, length, db, a=.002, c=.08: fade(lev(load(name, start, length), MUS + db), a, c)

stamp = S('stamp.wav', .20, .9, 8, c=.25)
fast = S('whoosh-fast.wav', 0, 1.0, 1, .005, .3)      # peak .35 s
short = S('whoosh-short.wav', 0, 1.0, 2, .005, .3)
click = S('click.wav', 0, .25, 6, .001, .06)
shutter = S('shutter.wav', 0, .5, 4, c=.15)

add(stamp, 0 - .06 + .02); add(shutter, 0)
add(click, b(1)); add(click, b(2)); add(click, b(3) + .05)
for n in (5, 7, 9, 11):
    add(fast, b(n) - .35, .8); add(click, b(n) + .25)
add(short, b(13) - .35)
for i in range(4): add(click, b(13) + i * P * .5, .6)
add(stamp, b(15) - .06); add(shutter, b(15), .6)
add(short, b(19) - .35)
sf.write(os.path.join(HERE, 'mix.wav'), out, SR, subtype='FLOAT')
print('ok')
