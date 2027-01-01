"""Original score, C minor, 92 BPM. Recorded instruments only (see Kinq score.py) + sub impacts. Cues follow the narration."""
import sys, os, numpy as np, scipy.io.wavfile as wf
from common import V, DUR
import importlib.util
sp = importlib.util.spec_from_file_location('ks', 'ks.py'); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
from ks import *
S.rng = rng = np.random.default_rng(33); B = .652
bx, st, pn, sb = (Bus(DUR) for _ in range(4))
C = dict(Cm=('C3', 'G3', 'Eb4'), Ab=('Ab2', 'Eb3', 'C4'), Fm=('F2', 'C3', 'Ab3'), Eb=('Eb3', 'Bb3', 'G4'), Bb=('Bb2', 'F3', 'D4'), G=('G2', 'D3', 'B3'))
def pad(c, t, d, g=.5, cut=900, att=.8, rel=1.0, tr=0): st.put(strings([M(x) for x in (C[c] if c in C else c)], d, cut, att, rel, tr), t, g)
def p(n, t, g=.35, d=3.4): pn.put(felt(M(n), 1, d), max(0, t + rng.normal(.004, .009)), g * rng.uniform(.88, 1.1))
def vl(n, t, d, g=.3, cut=2600, att=.18): st.put(strings([M(n)], d, cut, att, .7), t, g)
def boom(t, g=1., d=2.4): x = np.arange(int(d * SR)) / SR; y = np.sin(2 * np.pi * np.cumsum(33 + 42 * np.exp(-x * 10)) / SR) * np.exp(-x * 2.1) + .35 * lp(rng.normal(0, 1, len(x)), 260) * np.exp(-x * 9); sb.put(np.stack([y, y], 1) * np.minimum(x / .004, 1)[:, None] * .5, t, g)
def ost(t0, t1, root, div=2, g=.4, cut=900, grow=0., pat=(0, 0, 7, 0, 8, 0, 7, 0)):
    e = B / div; k = 0
    while t0 + k * e < t1 - .05: r = root(t0 + k * e) if callable(root) else root; st.put(stab(r + pat[k % len(pat)], e * .8, cut + grow * 900 * k * e / (t1 - t0)), max(0, t0 + k * e + rng.normal(0, .006)), (g + grow * g * k * e / (t1 - t0)) * rng.uniform(.85, 1.12) * (1.25 if k % div == 0 else .82)); k += 1

# 0-6 poison, and milk: a small high toy melody over a low sick chord
boom(0, 1.25); pad(('C2', 'C3', 'Gb3'), 0, 4.6, .62, 560, .15, .15, .2)
for t, n, g in ((.08, 'G5', .42), (.73, 'Ab5', .38), (1.38, 'G5', .40), (2.05, 'Eb5', .38)): bx.put(box(M(n)), t, g, .1); p(n[:-1] + '4', t, g * .8)
m = V(4.52); boom(m, 1.15); pad(('Ab2', 'C3', 'Eb3', 'G4'), m, 1.7, .5, 1300, .1, .6)
for k, n in enumerate(('C6', 'B5', 'G5')): bx.put(box(M(n)), m + .05 + k * .33, .36, .2)
# 6-9 the flight
pad(('C2', 'C3', 'G3'), V(6.0), 3.1, .5, 620, .5, .4); ost(V(6.2), V(8.9), 36, 2, .30, 750, .4); boom(V(9.05), .9)
# 9-21.6 paradise: warm, moving
t = V(9.05); sq = ['Ab', 'Eb', 'Bb', 'Cm', 'Ab', 'Eb', 'G']; L = (V(21.6) - t) / 7; top = ('Eb5', 'G5', 'F5', 'Eb5', 'C5', 'Bb5', 'B4')
for i, c in enumerate(sq):
    a = t + i * L; pad(c, a, L, .46, 1250 + 50 * i, .4); vl(top[i], a, L, .20 + .012 * i, 2400); p(C[c][0], a, .48); p(C[c][2], a + B, .28); p(top[i], a + L / 2, .30); rr = M(C[c][0]); rr -= 12 if rr > 46 else 0; ost(a, a + L, rr, 2, .24, 900, pat=(0, 7, 12, 7))
    for k in range(3): bx.put(box(M(C[c][k]) + 24), a + k * B / 2, .17, .2)
# 21.9-33 the works: the pulse turns into a machine
s = V(21.85); boom(s, 1.1); ost(s, V(25.3), 36, 2, .46, 850, .4, (0, 0, 1, 0, 0, 0, -1, 0)); pad(('C2', 'C3', 'Gb3'), s, 3.5, .5, 620, .6, .3, .2)
for x in (25.42, 26.35, 27.16): boom(V(x), 1.05); pad(('C3', 'Gb3', 'Db4'), V(x), .75, .5, 1500, .02, .2); p('C2', V(x), .6)
ost(V(25.42), V(28.2), 36, 2, .5, 1000, .2); ost(V(28.25), V(32.7), 36, 4, .44, 1100, .8, (0, 0, 12, 0, 1, 0, 12, 0, 0, 0, 13, 0, -1, 0, 11, 0)); pad(('C3', 'G3', 'Db4'), V(28.25), 4.5, .58, 1300, 2.0, .1, .35); boom(V(29.66), 1.0)
# 33-39 the measured distance: nearly empty, a ticking box
pad(('C2', 'Ab2', 'C3'), V(32.9), 4.3, .48, 420, .3, .2)
k = 0
while V(33.15) + k * B / 2 < V(37.1): bx.put(box(M(('C5', 'G5')[k % 2])), V(33.15) + k * B / 2, .24 + .012 * k, .15); k += 1
boom(V(37.25), 1.4); pad(('C2', 'Gb2', 'C3', 'Db4'), V(37.25), 2.0, .66, 900, .02, .5, .3)
# 39-46.9 the sea, the illness
for a, b, c, n in ((39.25, 42.6, 'Fm', 'Ab4'), (42.7, 47.0, 'Cm', 'G4')): pad(c, V(a), b - a, .55, 800, .8, .6, .15); vl(n, V(a) + .2, b - a, .26, 1500, .8); p(C[c][0], V(a), .55, 4); p(C[c][1], V(a) + B, .28); p(C[c][2], V(a) + 2 * B, .30); ost(V(a), V(b), M(C[c][0]) - (12 if M(C[c][0]) > 46 else 0), 1, .26, 600)
boom(V(41.15), .8); boom(V(45.2), 1.0)
# 47-50 the smiling crowd: the milk melody again, then it breaks
for k, n in enumerate(('G5', 'Ab5', 'G5')): bx.put(box(M(n)), V(47.08) + k * .42, .36, .2)
boom(V(48.4), 1.2); pad(('C2', 'Db3', 'Gb3'), V(48.4), 1.9, .58, 600, .05, .8, .3)
# 50-52 cemetery: single notes, and then nothing
pad(('C2', 'C3'), V(50.0), 1.3, .30, 320, .4, .9); p('Eb4', V(50.2), .36, 2.6); p('C4', V(50.95), .30, 2.2)
e = V(52.05)
for b in (st, pn, bx, sb): i = int((e - .55) * SR); k = int(.55 * SR); b.a[i:i + k] *= np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 1.2; b.a[i + k:] = 0
# 55 the list: the full weight comes back
s = V(55.02); boom(s, 1.55, 3); ost(s, V(60.1), 36, 2, .52, 1000, .7, (0, 0, 1, 0, 0, 0, -1, 0)); pad(('C3', 'G3', 'Db4'), s, 2.6, .55, 1000, .1, .3, .25); pad(('Db3', 'Gb3', 'C4', 'Eb4'), V(57.5), 2.7, .8, 1800, 1.0, .1, .4); p('C2', s, .7, 4); boom(V(58.5), 1.2)
# 60.4-67.7 a change
for a, b, c, n in ((60.45, 62.5, 'Ab', 'C5'), (62.55, 65.0, 'Fm', 'Ab4'), (65.1, 67.8, 'G', 'B4')): pad(c, V(a), b - a, .46, 900, .5, .4); vl(n, V(a), b - a, .22, 1900, .5); p(C[c][0], V(a), .5, 4); p(C[c][2], V(a) + B, .3); p(n, V(a) + 2 * B, .28)
boom(V(65.95), .7)
# 67.9-76.5 breathing again
for a, b, c, n in ((67.95, 69.7, 'Eb', 'G5'), (69.7, 71.55, 'Bb', 'F5'), (71.55, 74.3, 'Ab', 'Eb5'), (74.3, 76.6, 'G', 'D5')):
    pad(c, V(a) - .05, b - a, .60, 1700, .35, .7); vl(n, V(a), b - a, .30, 2600, .3); p(C[c][0], V(a), .5, 4); rr = M(C[c][0]); rr -= 12 if rr > 46 else 0; ost(V(a), V(b), rr, 2, .24, 950, pat=(0, 7, 12, 7))
    for k in range(3): bx.put(box(M(C[c][k]) + 24), V(a) + k * B / 2, .20, .2)
boom(V(67.9), .9)
# last line, logo
pad(('C2', 'C3', 'G3', 'Eb4'), V(76.6), 3.4, .5, 780, .4, 2.2)
for x, n, g in ((0, 'C4', .4), (.6, 'Eb4', .34), (1.55, 'G4', .36)): p(n, V(76.69) + x, g, 4)
z = V(78.74) + 1.15; boom(z, .9); pad(('C2', 'C3', 'G3', 'Eb4'), z - .2, 1.8, .5, 700, .4, 2.3)
for n, d in (('C3', 0), ('G3', .3), ('C4', .6), ('Eb4', .95), ('G4', 1.35)): p(n, z + d, .42, 4)
for k, n in enumerate(('G5', 'Ab5', 'G5')): bx.put(box(M(n)), z + 1.5 + k * .45, .26, .25)
mu = room(bx.a, .34) + room(st.a, .28) * 1.1 + room(pn.a, .30) * 1.0; r = lambda a: np.sqrt((a ** 2).mean()); mu = mu / r(mu) * .07; s_ = sb.a * .32
wf.write('score.wav', SR, (mu + s_).astype(np.float32)); print('sec', ' '.join(f'{i}:{20*np.log10(r((mu+s_)[i*SR:(i+3)*SR])+1e-9):.0f}' for i in range(0, 84, 3)))
