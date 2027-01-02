"""Original score for Hadrut 1930. Recorded strings, contrabass and piano only (see ks.py) + low impacts, a heartbeat and a telegraph key. No melody, no music box: clusters, slides, silence."""
import numpy as np, scipy.io.wavfile as wf, importlib.util
from common import V, DUR, OFF, GAPS
from ks import *
import ks as S
S.rng = rng = np.random.default_rng(51)
st, pn, sb, hi = (Bus(DUR) for _ in range(4))
def pad(ns, t, d, g=.5, cut=700, att=1.2, rel=1.0, tr=0): st.put(strings([M(n) for n in ns], d, cut, att, rel, tr), max(t, 0), g)
def high(ns, t, d, g=.2, att=1.5, rel=.8, tr=.35, cut=3600): hi.put(strings([M(n) for n in ns], d, cut, att, rel, tr), max(t, 0), g)
def boom(t, g=1., d=3.0, f=30): x = np.arange(int(d * SR)) / SR; y = np.sin(2 * np.pi * np.cumsum(f + 46 * np.exp(-x * 11)) / SR) * np.exp(-x * 1.7) + .5 * lp(rng.normal(0, 1, len(x)), 190) * np.exp(-x * 7); y = np.tanh(y * 1.6) * .7; sb.put(np.stack([y, y], 1) * np.minimum(x / .003, 1)[:, None] * .55, t, g)
def heart(t, g=.5):
    for dt, a in ((0, 1), (.19, .72)): x = np.arange(int(.35 * SR)) / SR; y = np.sin(2 * np.pi * np.cumsum(44 + 38 * np.exp(-x * 40)) / SR) * np.exp(-x * 15); sb.put(np.stack([y, y], 1) * np.minimum(x / .004, 1)[:, None], t + dt, g * a)
def hearts(t0, t1, b0, b1, g0=.35, g1=.6):
    t = t0
    while t < t1: u = (t - t0) / (t1 - t0); heart(t, g0 + (g1 - g0) * u); t += b0 + (b1 - b0) * u
def swell(t, d=1.6, g=.9, ns=('C3', 'Db3', 'Gb3', 'G3', 'C4')):                   # a struck cluster played backwards, stops dead on t
    a = strings([M(n) for n in ns], d, 2200, .02, .3, .2); p = np.zeros((len(a), 2))
    for n in ('C2', 'Db2', 'Gb2'): q = felt(M(n), 1, d); p[:len(q)] += q[:len(p)]
    a = (a + p * .8)[:int(d * SR)] * np.exp(-np.arange(int(d * SR)) / SR * 2.2)[:, None]; a = a[::-1]; k = int(.01 * SR); a[-k:] *= np.linspace(1, 0, k)[:, None]; st.put(a, t - d, g * 1.5)
def hit(t, g=1.): boom(t, 1.25 * g); [pn.put(felt(M(n), 1, 4.5), t, .75 * g) for n in ('C1', 'Db2', 'G1') if 1 or n]; st.put(strings([M(n) for n in ('C2', 'Gb2', 'Db3')], .5, 1600, .01, .5, .1), t, .75 * g)
def p(n, t, g=.3, d=4): pn.put(felt(M(n), 1, d), max(t, 0), g)
def slide(n0, n1, t, d, g=.3):                                                   # the players slide slowly together
    a = strings([M(n0), M(n0) + 1], d * 1.3, 2600, .8, .2, .25); n = int(d * SR); r = 2 ** ((M(n1) - M(n0)) / 12 * (np.linspace(0, 1, n) ** 1.6)); ix = np.cumsum(r); ix = ix / max(ix[-1] / (len(a) - 2), 1); hi.put(np.stack([np.interp(ix, np.arange(len(a)), a[:, c]) for c in (0, 1)], 1), t, g)
# opening: the lit grave
hit(0, .9); pad(('C2', 'Db2', 'G2'), 0, 5.0, .7, 420, .1, .2, .2); high(('B5', 'C6'), .3, 4.0, .17, 1.8); hearts(.9, V(4.3), .86, .62); swell(V(4.44), 1.3, .8); hit(V(4.44), .8); st.a[int(V(5.45) * SR):] = 0
pad(('C2', 'G2', 'Eb3'), V(5.7), 4.4, .48, 380, 1.5, 1.0); p('C3', V(6.3), .30); p('Db3', V(8.4), .26)
pad(('C2', 'Ab2', 'B2'), V(9.8), 5.6, .55, 520, 1.5, .2, .15); high(('G5', 'Ab5'), V(10.5), 4.6, .13, 3.0); swell(V(15.84), 1.7, .95); hit(V(15.86), .9); pad(('C2', 'Gb2', 'C3', 'Db3'), V(15.9), 4.6, .62, 600, .2, 1.0, .25)
pad(('C2', 'C3'), V(20.6), 5.9, .32, 300, 1.2, .5); p('Ab3', V(21.8), .18); p('G3', V(25.16), .24)
T0 = 26.7 + OFF; pad(('B1', 'C2'), T0, 8.2, .34, 260, 2.0, .6, .1); hearts(T0 + 2.0, T0 + 7.7, 1.15, .95, .30, .5); hit(T0 + 4.65, .85); high(('Db6', 'C6'), T0 + 4.8, 3.0, .11, .8, .6)
# the journey and the search: a slow limping pulse
def limp(t0, t1, ns, g=.4, b=.60):
    t = t0; k = 0
    while t < t1: u = (t - t0) / (t1 - t0); st.put(stab(M(ns[k % len(ns)]), .42, 620 + 700 * u), t + rng.normal(0, .01), g * (1 + .6 * u) * (1.25 if k % 3 == 0 else .75)); t += b * (1 if k % 3 else 1.25); k += 1
pad(('C2', 'G2', 'Db3'), V(26.9), 10.6, .42, 480, .6, .3); limp(V(26.95), V(37.3), ('C2', 'C2', 'Db2', 'C2', 'B1', 'C2'), .34); swell(V(37.55), 1.5, .7)
pad(('C2', 'Db2', 'Gb2'), V(37.6), 9.0, .55, 520, .5, .05, .2); hearts(V(37.7), V(46.3), .92, .46, .35, .85); high(('C6', 'B5', 'Db6'), V(41.0), 5.6, .26, 5.2, .03, .45); slide('G4', 'D5', V(43.4), 3.1, .30); swell(V(46.55), 2.4, 1.0)
e = V(46.57)
for b in (st, pn, hi, sb): i = int(e * SR); b.a[i:] = 0
boom(e, 1.4, 3.2, 27); heart(V(46.57) + 2.2, .5); heart(V(46.57) + 3.1, .34)        # nothing but the heart, and then not even that
pad(('C2', 'G2'), V(48.3), 6.4, .34, 340, 1.5, .8); p('Eb3', V(48.4), .24); p('D3', V(50.3), .22); p('Db3', V(52.4), .24)
# the belief
pad(('C2', 'Db3', 'G3'), V(54.9), 10.8, .46, 560, 2.5, .2, .2); high(('Ab5', 'G5'), V(57.2), 8.2, .17, 5.0, .1); hearts(V(57.4), V(65.3), 1.3, .8, .25, .5); hit(V(63.0), .6); slide('G4', 'C4', V(63.9), 2.0, .30); swell(V(65.95), 1.3, .7)
pad(('C2', 'C3'), V(66.0), 7.9, .36, 300, 1.0, .05, .1); p('G3', V(66.3), .2); p('Ab3', V(68.15), .2); high(('C6', 'Db6'), V(70.4), 2.9, .24, 2.6, .02, .5); hearts(V(70.5), V(72.7), .7, .44, .4, .75)
e = V(72.98)
for b in (st, pn, hi): i = int((e - .02) * SR); b.a[i:] = 0
hit(e, 1.15); pad(('C2', 'Gb2', 'C3', 'Db3', 'G3'), V(74.0), 5.5, .72, 900, .4, .4, .3); hearts(V(74.1), V(79.2), .6, .5, .5, .8); high(('B5', 'C6', 'Db6'), V(75.6), 3.8, .26, 3.0, .1, .4); hit(V(78.36), .65)
pad(('C2', 'Ab2', 'Eb3'), V(79.6), 6.2, .42, 480, 1.0, 1.0); p('C3', V(81.2), .26); p('B2', V(84.76), .32)
G4 = V(85.95) ; pad(('C2', 'Db2'), G4 + .1, 11.0, .22, 240, 2.5, .6)               # under the real voice only a floor
# the cure
pad(('C2', 'G2', 'D3'), V(86.1), 6.6, .50, 620, .8, .3, .15); limp(V(86.2), V(92.6), ('C2', 'C2', 'Db2', 'C2', 'Eb2', 'D2'), .40, .52)
pad(('Ab1', 'Eb2', 'C3', 'G3'), V(92.9), 5.1, .46, 900, 1.2, .3); p('Eb4', V(93.1), .26); p('C4', V(94.38), .24); p('G3', V(96.4), .24)
pad(('C2', 'Db2', 'Gb2'), V(98.2), 3.5, .50, 480, 1.8, .05, .2); swell(V(101.70), 1.8, .95); hit(V(101.72), .85); pad(('C2', 'Gb2', 'Db3'), V(102.3), 5.8, .46, 480, .8, 1.0, .15); hearts(V(102.9), V(106.0), 1.1, 1.3, .4, .25)
pad(('C2', 'G2', 'Eb3'), V(108.5), 8.0, .42, 560, 1.5, .5); p('G3', V(108.8), .24); p('Ab3', V(111.0), .22); p('Eb3', V(112.5), .24); p('D3', V(115.4), .24)
pad(('C2', 'Ab2', 'C3'), V(116.9), 4.2, .36, 420, 1.0, 1.4); p('C3', V(118.06), .3); z = V(120.35) + 1.05; hit(z, .7); pad(('C2', 'G2', 'Db3'), z, 2.8, .4, 420, .3, 2.0); heart(z + 1.9, .5); heart(z + 3.0, .32)
mu = room(st.a, .30) * 1.1 + room(pn.a, .42) * 1.0 + room(hi.a, .45) * .9; r = lambda a: np.sqrt((a ** 2).mean()); mu = mu / r(mu) * .07
wf.write('score.wav', SR, (mu + sb.a * .30).astype(np.float32)); m = mu + sb.a * .3; print('sec', ' '.join(f'{i}:{20*np.log10(r(m[i*SR:(i+3)*SR])+1e-9):.0f}' for i in range(0, 146, 3)))
