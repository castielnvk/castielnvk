import numpy as np, glob, scipy.io.wavfile as wf, importlib.util
from common import load_audio
sp = importlib.util.spec_from_file_location('ks', 'ks.py'); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S); import sys; sys.modules['ks'] = S
from ks import *
S.rng = rng = np.random.default_rng(8); TD = 10.5; B = .5; db = lambda x: 10 ** (x / 20); rms = lambda a: np.sqrt((a ** 2).mean() + 1e-12)
st, bx, fx, vo = Bus(TD), Bus(TD), Bus(TD), Bus(TD)
def boom(t, g=1., d=1.6): x = np.arange(int(d * SR)) / SR; y = np.sin(2 * np.pi * np.cumsum(34 + 60 * np.exp(-x * 13)) / SR) * np.exp(-x * 2.6) + .4 * lp(rng.normal(0, 1, len(x)), 400) * np.exp(-x * 14); fx.put(np.stack([y, y], 1) * np.minimum(x / .003, 1)[:, None] * .42, t, g)
for s in range(18): st.put(stab(36 + (0, 0, 1, 0, 8, 0, 7, 0)[s % 8], .2, 900 + 50 * s), s * B / 2 + abs(rng.normal(0, .005)), (.48 + .02 * s) * (1.25 if s % 2 == 0 else .85))
for s in range(8): st.put(stab(48 + (0, 1, 0, 3)[s % 4], .11, 1900), 4.5 + s * .125, .55 + .02 * s)
for t, n in ((.05, 'G5'), (.55, 'Ab5'), (1.05, 'G5'), (1.55, 'Eb5'), (2.55, 'G5'), (3.05, 'Ab5'), (3.55, 'B5'), (4.05, 'C6')): bx.put(box(M(n)), t, .42, .1)
for s in range(8): bx.put(box(M(('C6', 'Db6', 'G5', 'Gb5')[s % 4])), 4.5 + s * .125, .28)
st.put(strings([M('C3'), M('Gb3'), M('Db4')], 3.0, 1500, 2.6, .08, .4), 2.5, .85); st.put(strings([24, 36], 5.4, 380, .3, .1), 0, .55)
for a in (st, bx): i = int(5.5 * SR); k = int(.03 * SR); a.a[i:i + k] *= np.linspace(1, 0, k)[:, None]; a.a[i + k:] = 0
st.put(strings([36, 43], 1.5, 420, .9, .1), 5.7, .22)
for k, n in enumerate(('C6', 'B5', 'G5')): bx.put(box(M(n)), 7.12 + k * .33, .5, .2)
for t, n in ((8.5, 'C4'), (8.5, 'Db4'), (9.3, 'C3'), (9.3, 'G3'), (9.3, 'C4')): bx.put(felt(M(n), 1, 3), t, .5)
st.put(strings([24, 36, 43], .9, 700, .02, .3), 9.3, .6)
mu = room(st.a, .2) + room(bx.a, .3); mu = mu / rms(mu[:int(5.5 * SR)]) * db(-20.5)
sh = []
for i in ('2394', '2395', '2544', '3022'): x = load_audio(f'dl/sfx/{i}.flac').astype(float); p = int(np.argmax(np.abs(x).max(1) > .25 * np.abs(x).max())); x = x[max(0, p - 60):p + int(.28 * SR)]; x = hp(x, 120) / np.abs(x).max(); x[-2000:] *= np.linspace(1, 0, 2000)[:, None]; sh.append(x)
C = [0, 1] + [2 + .5 * k for k in range(14)] + [9 + .25 * k for k in range(8)]
for k, n in enumerate(C):
    fx.put(sh[k % 4], n * B, .26 if n % 1 == 0 else .17)
    if n % 1 == 0: boom(n * B, .34 if n else 1.0, .6)
boom(5.5, 1.3, 1.8); boom(7.12, 1.1, 1.5); boom(8.5, 1.5, 1.6); boom(9.3, 1.1, 2); fx.put(sh[0], 7.12, .3); fx.put(sh[2], 8.5, .3)
v = load_audio('vo_p.wav').astype(float); v = v / rms(v[np.abs(v).max(1) > .01]) * db(-16.5)
for a, b, t in ((0, 2.56, .04), (47.10, 49.80, 2.57), (3.0, 5.68, 5.5 + .07)): x = v[int(a * SR):int(b * SR)].copy(); x[:400] *= np.linspace(0, 1, 400)[:, None]; x[-1500:] *= np.linspace(1, 0, 1500)[:, None]; vo.put(x, t)
m = vo.a + mu + fx.a; k = int(.35 * SR); m[-k:] *= np.linspace(1, 0, k)[:, None]; wf.write('tpre.wav', SR, m.astype(np.float32))
d = lambda x: round(20 * np.log10(rms(x))); print([(i, d(vo.a[i * SR:(i + 1) * SR]), d(mu[i * SR:(i + 1) * SR]), d(fx.a[i * SR:(i + 1) * SR])) for i in range(10)])
