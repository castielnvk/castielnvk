"""Original score for Hitler Bakını istəyirdi: a crooked tea-time waltz for the cake, a march that grows with the map, silence when the wells close, a wide string theme for the floating train. Recorded instruments only (ks.py)."""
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

def ost(t, E, pt, d0, d1, g0, g1, c0=700, c1=2000, bm=.3):
    T0 = t; k = 0
    while t < E: u = (t - T0) / (E - T0); st.put(stab(M(pt[k % len(pt)]), .32, c0 + (c1 - c0) * u), t + rng.normal(0, .006), (g0 + (g1 - g0) * u) * (1.3 if k % 4 == 0 else .8)); (k % 8 == 0 and boom(t, bm + .25 * u, 1.0, 34)); t += d0 + (d1 - d0) * u; k += 1
# the cake: a polite waltz over something that is not polite
waltz(0, ('Dm', 'A', 'Dm', 'Bb'), .34, .56, .30); tune(0, [('A4', 1), ('D5', 1), ('F5', 1), ('E5', 2), ('C5', 1), ('D5', 1), ('A4', 1), ('F4', 1), ('Bb4', 2), ('D5', 1)], .50, .56, .06)
pad(('D2', 'Ab2', 'D3'), V(3.4), 5.6, .55, 480, 3.0, .1, .15); heart(V(8.0), .5); heart(V(8.8), .7); swell(V(9.2), 1.6, .9); stop(V(9.25)); hit(V(9.44), 1.0)
pad(('D2', 'A2', 'Eb3'), V(10.3), 2.7, .45, 600, .6, .4)
ost(V(13.3), V(21.6), ('D2', 'D2', 'A2', 'D2', 'F2', 'D2', 'A2', 'C2'), .34, .29, .30, .60); pad(('D2', 'A2', 'F3'), V(13.3), 3.4, .36, 800, 1, .6); pad(('Bb1', 'F2', 'D3'), V(16.8), 2.8, .46, 950, .5, .5); pad(('C2', 'G2', 'E3'), V(19.6), 2.0, .5, 1100, .5, .3)
[p(n, V(15.0) + k * .68, .30 + .03 * k, 3) for k, n in enumerate(('A4', 'D5', 'F5', 'E5', 'G5', 'A5')) if k < 6]
# the date
pad(('D2', 'Eb2', 'A2'), V(21.8), 2.4, .50, 520, .8, .05, .2); swell(V(24.4), 1.4, .8); stop(V(24.43)); hit(V(24.47), 1.2)
ost(V(25.0), V(31.3), ('D2', 'D2', 'Eb2', 'D2', 'D2', 'F2', 'D2', 'Ab2'), .29, .22, .42, .85, 700, 2200, .4); pad(('D2', 'Ab2', 'D3', 'Eb3'), V(26.0), 5.2, .62, 1000, 2.0, .08, .25); high(('D5', 'Eb5', 'A5'), V(28.3), 2.9, .28, 2.4, .05, .45); stop(V(31.35)); boom(V(31.4), .9, 2.8, 27)
# the wells
pad(('D2', 'A2', 'F3'), V(31.9), 2.2, .42, 520, .9, .4); p('A4', V(31.9), .40); p('F4', V(32.9), .34); hit(V(34.97), .9); pad(('Bb1', 'F2', 'D3'), V(36.1), 2.2, .46, 620, .5, .5); p('D5', V(36.2), .42); p('Bb4', V(37.2), .36); pad(('A1', 'E2', 'C3'), V(38.3), 1.5, .44, 520, .3, .25); p('A4', V(38.3), .38); p('E4', V(39.2), .32); stop(V(40.05))
# the front waits
ost(V(40.3), V(47.9), ('D2', 'A2', 'D2', 'A2', 'Bb1', 'F2', 'C2', 'G2'), .36, .24, .34, .72, 700, 2000); pad(('D2', 'A2', 'D3'), V(40.3), 4.6, .40, 700, 1.0, .6); pad(('Bb1', 'F2', 'D3', 'F3'), V(44.8), 3.3, .5, 1000, .8, .3, .1)
pad(('A1', 'E2', 'A2', 'Eb3'), V(48.1), 3.3, .55, 800, 1.5, .05, .25); high(('E5', 'Bb5'), V(48.6), 2.8, .24, 2.4, .05, .4); swell(V(51.35), 1.8, 1.0, ('A2', 'E3', 'Bb3', 'E4')); stop(V(51.4)); boom(V(51.82), 1.2, 3.2, 28)
# it floats: the wide theme
b = .46; w = V(52.45)
for k, (c, ns) in enumerate((('D2', ('D3', 'A3', 'F4')), ('Bb1', ('D3', 'Bb3', 'F4')), ('F2', ('C3', 'A3', 'F4')), ('C2', ('C3', 'G3', 'E4')), ('D2', ('D3', 'A3', 'F4')))):
    q = w + k * 3 * b
    if q < V(59.0): pad((c, c[:-1] + str(int(c[-1]) + 1)) + ns, q - .1, 3 * b + .15, .72, 1700, .25, .5); [p(ns[j % 3], q + j * b / 2, .34, 2) for j in range(6)]; boom(q, .35, 1.2, 34)
for n, d, q in (('A4', 2, 0), ('D5', 1, 2), ('F5', 2, 3), ('E5', 1, 5), ('C5', 2, 6), ('F5', 1, 8), ('G5', 2, 9), ('E5', 1, 11), ('D5', 2.6, 12)): high((n,), w + q * b - .05, d * b + .12, .42, .12, .45); p(n, w + q * b, .5, 3)
# the women
e = .66; w = V(59.6); waltz(w, ('Dm', 'Bb', 'F'), .22, e, .34, 800); tune(w, [('A4', 2), ('D5', 1), ('F5', 2), ('E5', 1), ('C5', 3)], .44, e, .12); pad(('A1', 'E2', 'C3', 'E3'), w + 9 * e, max(V(67.0) - w - 9 * e - .8, .5), .40, 650, .5, .8)
# the day comes
waltz(V(66.5), ('F', 'C', 'Dm'), .30, .55, .46, 1200); tune(V(66.5), [('A4', 2), ('C5', 1), ('E5', 2), ('D5', 1), ('D5', 1), ('F5', 1), ('A5', 1)], .52, .55, .2); q = V(66.5) + 9 * .55; pad(('Bb1', 'F2', 'D3', 'F3'), q, V(73.0) - q, .5, 1200, .3, .3); p('G5', q, .46); p('F5', q + .8, .40)
waltz(V(73.1), ('Dm', 'A'), .36, .50, .16); tune(V(73.1), [('A4', 1), ('D5', 1), ('F5', 1), ('E5', 2), ('C5', 1)], .50, .50); stop(V(76.2)); hit(V(76.25), .35)
# the last line
Y = V(76.5); pad(('Bb1', 'F2', 'D3'), Y, 1.7, .42, 700, .5, .6); p('F5', Y, .46); p('E5', Y + .9, .40); pad(('A1', 'E2', 'G3'), Y + 1.7, 1.6, .42, 700, .4, .5); p('D5', Y + 1.7, .42); p('C5', Y + 2.5, .36); N = V(80.75); pad(('G1', 'D2', 'Bb2'), Y + 3.3, N - Y - 3.3, .40, 700, .3, .3); p('Bb4', Y + 3.35, .36); pad(('D2', 'A2', 'D3', 'F3'), N, DUR - N - 2.2, .48, 800, .5, 2.1); p('D5', N, .48, 6); p('D2', N, .5, 6); p('A4', N + 1.6, .26, 5); p('D4', N + 2.4, .24, 5)
mu = room(st.a, .30) * 1.0 + room(pn.a, .40) * 1.25 + room(hi.a, .45) * .9; r = lambda a: np.sqrt((a ** 2).mean()); mu = mu / r(mu) * .07
wf.write('score.wav', SR, (mu + sb.a * .30).astype(np.float32)); m = mu + sb.a * .3; print(' '.join(f'{i}:{20*np.log10(r(m[i*SR:(i+3)*SR])+1e-9):.0f}' for i in range(0, 90, 3)))
