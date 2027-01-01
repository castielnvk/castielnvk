"""Original score, D minor, 100 BPM (B = .6 s). Recorded instruments only (see Kinq score.py) + sub impacts. Cues follow the narration."""
import sys, os, numpy as np, scipy.io.wavfile as wf
from common import V, DUR
import importlib.util
sp = importlib.util.spec_from_file_location('ks', 'ks.py'); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
from ks import *
S.rng = rng = np.random.default_rng(21); B = .6
bx, st, pn, sb = (Bus(DUR) for _ in range(4))
C = dict(Dm=('D3', 'A3', 'F4'), Bb=('Bb2', 'F3', 'D4'), Gm=('G2', 'D3', 'Bb3'), F=('F3', 'C4', 'A4'), C=('C3', 'G3', 'E4'), A=('A2', 'E3', 'Db4'))
def pad(c, t, d, g=.5, cut=900, att=.8, rel=1.0, tr=0): st.put(strings([M(x) for x in (C[c] if c in C else c)], d, cut, att, rel, tr), t, g)
def p(n, t, g=.35, d=3.4): pn.put(felt(M(n), 1, d), max(0, t + rng.normal(.004, .009)), g * rng.uniform(.88, 1.1))
def vl(n, t, d, g=.3, cut=2600, att=.18): st.put(strings([M(n)], d, cut, att, .7), t, g)
def boom(t, g=1., d=2.4): x = np.arange(int(d * SR)) / SR; y = np.sin(2 * np.pi * np.cumsum(33 + 42 * np.exp(-x * 10)) / SR) * np.exp(-x * 2.1) + .35 * lp(rng.normal(0, 1, len(x)), 260) * np.exp(-x * 9); sb.put(np.stack([y, y], 1) * np.minimum(x / .004, 1)[:, None] * .5, t, g)
def ost(t0, t1, root, div=2, g=.4, cut=900, grow=0., pat=(0, 0, 7, 0, 8, 0, 7, 0)):
    e = B / div; k = 0
    while t0 + k * e < t1 - .05: r = root(t0 + k * e) if callable(root) else root; st.put(stab(r + pat[k % len(pat)], e * .8, cut + grow * 900 * k * e / (t1 - t0)), max(0, t0 + k * e + rng.normal(0, .006)), (g + grow * g * k * e / (t1 - t0)) * rng.uniform(.85, 1.12) * (1.25 if k % div == 0 else .82)); k += 1
# 0-7.3 the question, the flight, the dive
boom(0, 1.1); pad(('D2', 'D3', 'A3'), 0, 4.4, .55, 620, .3, .6)
for t, n, g in ((.05, 'D5', .4), (.65, 'F5', .36), (1.25, 'A5', .38), (2.45, 'Bb5', .42), (3.05, 'A5', .34)): bx.put(box(M(n)), t, g, .1); p(n[:-1] + '4', t, g * .8)
boom(4.62, 1.15); pad(('D2', 'Ab2', 'D3'), 4.5, 2.6, .6, 380, .2, .9); bx.put(box(M('E5'), -6), 5.3, .24)
# 7.3-24 1949: a working pulse
t = V(7.3); seq = ['Dm', 'Dm', 'Bb', 'Gm', 'Dm', 'F', 'Bb', 'A']; L = (V(23.9) - t) / 8
for i, c in enumerate(seq): pad(c, t + i * L, L, .30 + .02 * i, 800 + 40 * i); p(C[c][0], t + i * L, .5); p(C[c][2], t + i * L + 2 * B / 2, .26); p(('D5', 'F5', 'D5', 'Bb4', 'A4', 'C5', 'D5', 'Db5')[i], t + i * L + L / 2, .34)
rt = lambda q: {'Dm': 38, 'Bb': 34, 'Gm': 31, 'F': 41, 'A': 33}[seq[min(int((q - t) / L), 7)]] + (12 if seq[min(int((q - t) / L), 7)] in ('Gm', 'A', 'Bb') else 0)
ost(t, V(23.8), rt, 2, .30, 800, .25); boom(V(15.62), .6); boom(V(18.64), .5)
# 24-41.3 the well, the gusher, the city
ost(V(23.99), V(29.7), 38, 2, .40, 950, .7); pad('Dm', V(23.99), 3.2, .36); pad(('A2', 'E3', 'G3', 'Db4'), V(27.2), 2.55, .55, 1500, 2.2, .1, .35)
h = V(29.84); boom(h, 1.3); pad('Bb', h, 2.0, .72, 1700, .05); vl('D5', h, 1.0, .36); vl('F5', h + 1.0, 1.0, .36); [p(n, h, .55) for n in ('Bb2', 'F3', 'D4')]
t = V(31.74); L = (V(41.1) - t) / 5
for i, (c, n) in enumerate((('F', 'A5'), ('C', 'G5'), ('Dm', 'F5'), ('Bb', 'D5'), ('F', 'C5'))):
    pad(c, t + i * L, L, .55, 1500, .3); vl(n, t + i * L, L, .26); ost(t + i * L, t + i * L + L, M(C[c][0]) - (12 if M(C[c][0]) > 50 else 0), 2, .28, 1000, pat=(0, 7, 12, 7)); p(C[c][0], t + i * L, .45)
    for k in range(3): bx.put(box(M(C[c][k]) + (24 if M(C[c][k]) < 60 else 12)), t + i * L + k * B / 2, .24, .2)
# 41.3 the sea answers
boom(V(41.35), .9); pad(('D2', 'D3', 'Eb3'), V(41.3), 2.9, .55, 480, .5, .2, .3)
# 44.27-56.1 the storm
s = V(44.27); e = V(56.02); boom(s, 1.35)
ost(s, V(49.55), 38, 2, .58, 1000, .35, (0, 0, 1, 0, 0, 0, -1, 0)); ost(V(49.55), e, 38, 4, .56, 1300, .8, (0, 0, 12, 0, 1, 0, 12, 0, 0, 0, 13, 0, -1, 0, 11, 0))
pad(('D3', 'A3', 'Eb4'), s, 5.3, .55, 1100, 1.5, .3, .3); pad(('D3', 'Ab3', 'D4', 'Eb4'), V(49.55), 3.0, .72, 1700, .3, .3, .45); pad(('Eb3', 'A3', 'Eb4', 'Ab4'), V(52.1), e - V(52.1), .95, 2300, 2.2, .05, .5)
for x, g in ((V(46.59), .7), (V(49.58), 1.1), (V(50.72), .8), (V(52.11), 1.2), (V(54.18), 1.25), (V(55.1), .9)): boom(x, g)
for b in (st, pn, bx): i = int(e * SR); k = int(.06 * SR); b.a[i:i + k] *= np.linspace(1, 0, k)[:, None]; b.a[i + k:] = 0
boom(e, 1.5, 3.2); p('D2', e, .75, 5)                                 # one low note rings into the silence
# 58-67 the count
t = V(56.5); pad(('D2', 'D3'), t - .2, 8.8, .34, 330, 2.0, 1.5)
for x, n, g in ((57.3, 'A4', .34), (58.4, 'F4', .32), (59.45, 'D5', .36), (60.6, 'C5', .32), (61.7, 'A4', .32), (62.98, 'Bb4', .36), (63.66, 'A4', .32), (64.5, 'F4', .32)): p(n, V(x), g * 1.25, 4); bx.put(box(M(n) + 12), V(x) + .02, g * .45, .15)
# 65.5-86 the years, the flowers
for a, b, c, n in ((65.5, 69.2, 'Bb', 'D5'), (69.2, 73.1, 'F', 'C5'), (73.1, 76.0, 'Gm', 'Bb4'), (76.0, 78.5, 'Dm', 'A4'), (78.5, 81.1, 'Bb', 'F5'), (81.1, 83.7, 'F', 'A5'), (83.7, 86.1, 'A', 'E5')):
    g = .40 + .012 * (a - 65); pad(c, V(a) - .2, b - a, g, 1000 + 25 * (a - 65), 1.0, 1.0); vl(n, V(a), b - a, .17 + .006 * (a - 65), 2300, .6); p(C[c][0], V(a), .48, 4); p(C[c][1], V(a) + B, .28); p(C[c][2], V(a) + 2 * B, .30); bx.put(box(M(n) + 12), V(a) + 3 * B, .2, .2)
# the last line, then the logo
pad(('D2', 'D3', 'A3', 'F4'), V(86.1), 3.6, .52, 800, .5, 2.2); t = V(86.18)
for x, n, g in ((0, 'D4', .4), (.6, 'F4', .34), (1.7, 'A4', .36)): p(n, t + x, g, 4)
boom(V(88.5) + 1.25, .8); z = V(88.5) + 1.25
pad(('D2', 'D3', 'A3', 'F4'), z - .2, 1.8, .5, 700, .4, 2.3); [p(n, z + d, .42, 4) for n, d in (('D3', 0), ('A3', .3), ('D4', .6), ('F4', .95), ('A4', 1.35))]; bx.put(box(M('D5') + 12), z + 1.9, .3)
mu = room(bx.a, .34) + room(st.a, .28) * 1.1 + room(pn.a, .30) * 1.0; r = lambda a: np.sqrt((a ** 2).mean()); mu = mu / r(mu) * .07; s_ = sb.a * .32
wf.write('score.wav', SR, (mu + s_).astype(np.float32)); print('sec', ' '.join(f'{i}:{20*np.log10(r((mu+s_)[i*SR:(i+3)*SR])+1e-9):.0f}' for i in range(0, 94, 3)))
