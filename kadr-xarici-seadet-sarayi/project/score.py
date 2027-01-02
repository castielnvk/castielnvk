"""Original score for Səadət sarayı: a slow D minor waltz for Murtuza and Liza (piano, strings), a limping march for 1920, and silence after the shots. Recorded instruments only (ks.py); blows and heartbeat are made here."""
import numpy as np, scipy.io.wavfile as wf
from common import V, DUR
from ks import *
import ks as S
S.rng = rng = np.random.default_rng(77)
st, pn, sb, hi = (Bus(DUR) for _ in range(4)); B = .62                            # one waltz beat
def pad(ns, t, d, g=.5, cut=900, att=1.0, rel=1.2, tr=0): st.put(strings([M(n) for n in ns], d, cut, att, rel, tr), max(t, 0), g)
def high(ns, t, d, g=.2, att=1.2, rel=1.0, tr=0, cut=3200): hi.put(strings([M(n) for n in ns], d, cut, att, rel, tr), max(t, 0), g)
def p(n, t, v=.4, d=4): pn.put(felt(M(n), 1, d), max(t + rng.normal(0, .008), 0), v)
def boom(t, g=1., d=3.0, f=30): x = np.arange(int(d * SR)) / SR; y = np.sin(2 * np.pi * np.cumsum(f + 46 * np.exp(-x * 11)) / SR) * np.exp(-x * 1.7) + .5 * lp(rng.normal(0, 1, len(x)), 190) * np.exp(-x * 7); y = np.tanh(y * 1.6) * .7; sb.put(np.stack([y, y], 1) * np.minimum(x / .003, 1)[:, None] * .55, t, g)
def heart(t, g=.5):
    for dt, a in ((0, 1), (.19, .72)): x = np.arange(int(.35 * SR)) / SR; y = np.sin(2 * np.pi * np.cumsum(44 + 38 * np.exp(-x * 40)) / SR) * np.exp(-x * 15); sb.put(np.stack([y, y], 1) * np.minimum(x / .004, 1)[:, None], t + dt, g * a)
def swell(t, d=1.5, g=.8, ns=('D3', 'Eb3', 'A3', 'D4')):
    a = strings([M(n) for n in ns], d, 2200, .02, .3, .2)[:int(d * SR)] * np.exp(-np.arange(int(d * SR)) / SR * 2.2)[:, None]; a = a[::-1].copy(); k = int(.01 * SR); a[-k:] *= np.linspace(1, 0, k)[:, None]; st.put(a, t - d, g * 1.5)
def hit(t, g=1.): boom(t, g); [p(n, t, .7 * g, 4.5) for n in ('D1', 'A1', 'D2')]; st.put(strings([M(n) for n in ('D2', 'A2', 'Eb3')], .5, 1600, .01, .5, .1), t, .7 * g)
def stop(t):
    for b in (st, pn, hi, sb): i = int(t * SR); k = int(.03 * SR); b.a[i - k:i] *= np.linspace(1, 0, k)[:, None]; b.a[i:] = 0
CH = dict(Dm=('D2', 'A3', 'D4', 'F4'), Gm=('G2', 'Bb3', 'D4', 'G4'), C=('C3', 'G3', 'C4', 'E4'), F=('F2', 'A3', 'C4', 'F4'), Bb=('Bb2', 'F3', 'Bb3', 'D4'), A=('A2', 'G3', 'A3', 'E4'), Am=('A2', 'A3', 'C4', 'E4'))
def waltz(t, bars, g=.30, b=B, s=.36, cut=800):                                   # left hand: bass, then two light chords; strings hold the harmony
    for k, c in enumerate(bars):
        q = t + k * 3 * b; n = CH[c]; p(n[0], q, g * 1.25, 3.2); [p(x, q + j * b, g * .62, 1.6) for j in (1, 2) for x in n[1:]]
        if s: pad((n[0], n[1], n[2]), q - .15, 3 * b + .2, s, cut, .5, .7)
def tune(t, L, g=.5, b=B, v=0):                                                   # the melody: (note, beats)
    q = t
    for n, d in L:
        if n: p(n, q, g, 4); (v and high((n,), q - .05, d * b + .1, v, .25, .5))
        q += d * b
T1 = [('A4', 2), ('D5', 1), ('F5', 2), ('E5', 1), ('D5', 2), ('C5', 1), ('Bb4', 3)]; T2 = [('G4', 2), ('C5', 1), ('E5', 2), ('D5', 1), ('C5', 2), ('A4', 1), ('A4', 3)]
# opening: the waltz starts like a wedding and is cut by a shot
waltz(0, ('Dm', 'Bb'), .34, B, .42); tune(0, [('A4', 2), ('D5', 1), ('F5', 2), ('E5', 1)], .56, v=.10); pad(('D2', 'A2', 'Eb3'), V(3.6), 3.2, .6, 520, .6, .1, .15); heart(V(4.0), .5); heart(V(4.9), .6); heart(V(5.7), .7); swell(V(6.95), 1.6, .9); stop(V(6.97)); boom(V(6.97), 1.0, 2.6, 27)
# his rise: a walking figure that gains strength
b2 = .44; seq = ['D3', 'A3', 'D4', 'A3', 'F4', 'A3'] * 2 + ['Bb2', 'F3', 'Bb3', 'F3', 'D4', 'F3'] * 2 + ['C3', 'G3', 'C4', 'G3', 'E4', 'G3']
t0 = V(7.5); [p(n, t0 + k * b2, .22 + .010 * k, 2.2) for k, n in enumerate(seq) if t0 + k * b2 < V(19.9)]
pad(('D2', 'A2'), t0, 5.2, .34, 500, 1.5, .8); pad(('Bb1', 'F2', 'D3'), t0 + 12 * b2, 5.2, .46, 700, .8, .8); pad(('C2', 'G2', 'E3', 'G3'), t0 + 24 * b2, 2.6, .52, 1000, .6, .8)
k = 0; t = V(14.1)
while t < V(19.3): st.put(stab(M(('D2', 'D2', 'A2', 'D2')[k % 4]) if t < V(17) else M(('C2', 'G2')[k % 2]), .36, 900), t + rng.normal(0, .008), .30 + .018 * k); t += b2 / 1; k += 1
# Liza: the theme
L0 = V(20.25); waltz(L0, ('Dm', 'Dm', 'Bb', 'Bb')[0:4], .28, B, .34); tune(L0, T1, .50, v=.13)
L1 = L0 + 12 * B; waltz(L1, ('C', 'C'), .26, B, .36); tune(L1, [('G4', 2), ('C5', 1), ('E5', 2), ('D5', 1)], .48, v=.14); L2 = L1 + 6 * B; waltz(L2, ('F',), .34, B, .5, 1300); tune(L2, [('F5', 1), ('G5', 1), ('A5', 1)], .55, v=.20); pad(('F2', 'C3', 'A3', 'C4'), L2 + 3 * B - .1, max(V(34.6) - L2 - 3 * B, .6), .5, 1200, .3, .3)
# the death on the roof
pad(('D2', 'Eb2', 'A2'), V(34.7), 2.3, .55, 480, .4, .1, .2); swell(V(36.5), 1.2, .6); hit(V(36.5), .6); stop(V(37.15)); pad(('D2', 'Ab2', 'B2'), V(37.5), 4.6, .46, 620, 1.4, .05, .2); high(('D6', 'Eb6'), V(38.6), 3.5, .16, 3.0, .03, .4); swell(V(42.05), 1.6, .9); stop(V(42.1)); boom(V(42.1) + .1, 1.1, 2.8, 26)
pad(('D2', 'A2', 'F3'), V(42.6), 4.6, .40, 480, 1.4, .9); p('A4', V(42.9), .30); p('F4', V(43.9), .26); p('E4', V(44.9), .26); p('D4', V(46.3), .30)
# eight years
waltz(V(47.45), ('Bb', 'C')[0:1], .28, .56, .36); tune(V(47.45), [('D5', 2), ('F5', 1)], .48, .56, .14); q = V(47.45) + 1.68; pad(('A2', 'E3', 'G3'), q, V(50.5) - q - .1, .44, 900, .3, .15); p('E5', q, .44); p('C5', q + .6, .36)
# 1920: the march
hit(V(50.7), 1.0); t = V(50.75); k = 0; E = V(60.2); pt = ('D2', 'D2', 'F2', 'D2', 'Eb2', 'D2', 'A1', 'C2')
while t < E: u = (t - V(50.75)) / (E - V(50.75)); st.put(stab(M(pt[k % 8]), .34, 700 + 1500 * u), t + rng.normal(0, .006), (.42 + .42 * u) * (1.3 if k % 4 == 0 else .8)); (k % 4 == 0 and boom(t, .28 + .3 * u, 1.0, 34)); t += .30 - .07 * u; k += 1
pad(('D2', 'A2', 'D3'), V(50.9), 5.6, .42, 620, .8, .3); pad(('D2', 'Ab2', 'D3', 'Eb3'), V(56.6), 3.7, .62, 950, .5, .08, .25); high(('D5', 'Eb5', 'A5'), V(56.6), 3.7, .26, 3.0, .05, .45)
pad(('D2', 'Eb3'), V(60.4), 1.5, .40, 420, .2, .05, .2); heart(V(60.5), .8); heart(V(61.15), .8); stop(V(61.95)); boom(V(61.98), 1.3, 3.2, 27)
pad(('D2',), V(62.7), 2.4, .34, 260, .5, .1); heart(V(62.9), .7); heart(V(63.9), .65); heart(V(64.95), .55); stop(V(65.12)); Z = V(65.2) + 1.0; boom(Z, .9, 3.4, 25)   # then only the room
# Liza alone
[p(n, V(65.5) + d, g, 5) for n, d, g in (('A4', 0, .40), ('D5', 1.35, .38), ('F5', 2.1, .36), ('E5', 3.5, .34), ('D5', 4.3, .32), ('C5', 5.2, .30))]; pad(('D2', 'A2', 'D3'), V(66.6), 4.6, .32, 420, 2.0, .8)
# weddings again, and under them the same night
W0 = V(71.75); waltz(W0, ('F', 'C', 'Dm'), .30, .60, .40, 1100); tune(W0, [('A4', 2), ('C5', 1), ('E5', 2), ('D5', 1), ('D5', 2), ('F5', 1)], .52, .60, .15)
pad(('D2', 'Eb3', 'Ab3'), V(77.9), 3.0, .58, 700, 1.2, .25, .3); high(('D5', 'Eb5'), V(78.3), 2.5, .20, 2.0, .1, .5); heart(V(78.7), .6); heart(V(79.6), .6); heart(V(80.4), .5)
# the last line: the theme finds its end
Y = V(81.3); pad(('Bb1', 'F2', 'D3'), Y, 1.9, .42, 700, .5, .6); p('F5', Y, .46); p('E5', Y + 1.0, .40); pad(('A1', 'E2', 'G3'), Y + 1.9, 1.6, .42, 700, .4, .5); p('D5', Y + 1.9, .42); p('C5', Y + 2.7, .36); N = V(84.7); pad(('D2', 'A2', 'D3', 'F3'), N, DUR - N - 2.2, .48, 800, .5, 2.1); p('D5', N, .48, 6); p('D2', N, .5, 6); p('A4', N + 1.6, .26, 5); p('D4', N + 2.4, .24, 5)
mu = room(st.a, .30) * 1.0 + room(pn.a, .40) * 1.25 + room(hi.a, .45) * .9; r = lambda a: np.sqrt((a ** 2).mean()); mu = mu / r(mu) * .07
wf.write('score.wav', SR, (mu + sb.a * .30).astype(np.float32)); m = mu + sb.a * .3; print(' '.join(f'{i}:{20*np.log10(r(m[i*SR:(i+3)*SR])+1e-9):.0f}' for i in range(0, 97, 3)))
