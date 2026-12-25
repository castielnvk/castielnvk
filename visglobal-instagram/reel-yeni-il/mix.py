"""Həmrəylik + Yeni il Reel: Mixkit "Christmas Gifts" (trek 862) + Mixkit fişəng səsləri + Envato klik/whoosh -> mix.wav
Trekin sakit girişi uzadılır: track[0:5.224] + track[0.859:], beləliklə zərbə (track 6.5 s) videoda 10.865 s-ə düşür."""
import os
import numpy as np, librosa, soundfile as sf
SR, DUR = 48000, 17.0
HERE = os.path.dirname(os.path.abspath(__file__))
bt = lambda k: 0.859 + k * 0.5455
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

# music with the extended intro (crossfade 40 ms at the splice)
SPL, BACK, XF = 5.224, 0.859, int(.04 * SR)
a = load('m862.mp3', 0, SPL + .04); bpart = load('m862.mp3', BACK, DUR - SPL + .1)
music = np.zeros_like(out); n1 = int(SPL * SR)
music[:len(a)] += a[:len(music)]
r = np.linspace(0, 1, XF)[:, None]; music[n1:n1 + XF] *= np.cos(r * np.pi / 2); music[n1 + XF:] = 0
bb = bpart.copy(); bb[:XF] *= np.sin(r * np.pi / 2); music[n1:n1 + len(bb)] += bb[:len(music) - n1]
t = np.arange(len(music)) / SR
music *= (np.minimum(t / .5, 1) * np.clip((DUR - t) / 1.2, 0, 1))[:, None]
out += music * .5
MUS = 20 * np.log10(np.sqrt(np.mean(music[int(11 * SR):int(15 * SR)] ** 2)) * .5 + 1e-9)
S = lambda name, start, length, db, a=.002, c=.08: fade(lev(load(name, start, length), MUS + db), a, c)

click = S('click.wav', 0, .25, -2, .001, .06)
for i in range(8): add(click, bt(i + 1) + .2, .55)            # city points light up
whoosh = S('whoosh-in.wav', 0, 1.8, -4, .01, .4)              # zoom to Azerbaijan, peak .95 s
add(whoosh, 6.4 - .95)
tick = S('click.wav', 0, .25, 4, .001, .06)
for k in (15.5, 16.5, 17.5): add(tick, bt(k))                 # 3, 2, 1
for name, at, db, off in [('f2990.mp3', 10.865, 4, .07), ('f2989.mp3', 11.14, 0, .07), ('f2993.mp3', bt(19), 0, .07),
                          ('f2994.mp3', bt(20.5), -1, .07), ('f2990.mp3', bt(22), -1, .07), ('f2989.mp3', bt(24), -3, .07)]:
    add(S(name, 0, None, db, .002, .6), at - off)
add(S('f3105.mp3', .4, 5.5, -9, .05, 1.5), 11.4)               # crackle bed
sf.write(os.path.join(HERE, 'mix.wav'), out, SR, subtype='FLOAT')
print('ok')
