import numpy as np, glob, scipy.io.wavfile as wf, importlib.util
from common import load_audio
sp = importlib.util.spec_from_file_location('ks', 'ks.py'); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S); import sys; sys.modules['ks'] = S
from ks import *
S.rng = rng = np.random.default_rng(3); TD = 10.25; B = .5; db = lambda x: 10 ** (x / 20); rms = lambda a: np.sqrt((a ** 2).mean() + 1e-12)
st, bx, fx, vo = Bus(TD), Bus(TD), Bus(TD), Bus(TD)
def boom(t, g=1., d=1.6): x = np.arange(int(d * SR)) / SR; y = np.sin(2 * np.pi * np.cumsum(34 + 60 * np.exp(-x * 13)) / SR) * np.exp(-x * 2.6) + .4 * lp(rng.normal(0, 1, len(x)), 400) * np.exp(-x * 14); fx.put(np.stack([y, y], 1) * np.minimum(x / .003, 1)[:, None] * .42, t, g)
for s in range(22): st.put(stab(38 + (0, 0, 1, 0, 8, 0, 7, 0)[s % 8], .2, 900 + 45 * s), s * B / 2 + abs(rng.normal(0, .005)), (.46 + .018 * s) * (1.25 if s % 2 == 0 else .85))
for s in range(8): st.put(stab(50 + (0, 1, 0, 3)[s % 4], .11, 1900), 5.5 + s * .125, .55 + .02 * s); bx.put(box(M(('D6', 'F5', 'A5', 'Eb5')[s % 4])), 5.5 + s * .125, .26)
st.put(strings([M('D3'), M('A3'), M('Eb4')], 3.4, 1500, 3.0, .08, .4), 3.0, .85); st.put(strings([26, 38], 6.4, 380, .3, .1), 0, .55)
for a in (st, bx): i = int(6.5 * SR); k = int(.03 * SR); a.a[i:i + k] *= np.linspace(1, 0, k)[:, None]; a.a[i + k:] = 0
for t, n in ((8.0, 'D4'), (8.0, 'Eb4'), (9.0, 'D3'), (9.0, 'A3'), (9.0, 'D4')): bx.put(felt(M(n), 1, 3), t, .5)
st.put(strings([26, 38, 45], .9, 700, .02, .45), 9.0, .6)
mu = room(st.a, .2) + room(bx.a, .3); mu = mu / rms(mu[:int(6.5 * SR)]) * db(-20.5)
sh = []
for i in ('2394', '2395', '2544', '3022'): x = load_audio(f'dl/sfx/{i}.flac').astype(float); p = int(np.argmax(np.abs(x).max(1) > .25 * np.abs(x).max())); x = x[max(0, p - 60):p + int(.28 * SR)]; x = hp(x, 120) / np.abs(x).max(); x[-2000:] *= np.linspace(1, 0, 2000)[:, None]; sh.append(x)
C = [0, 1] + [2 + .5 * k for k in range(18)] + [11 + .25 * k for k in range(8)]
for k, n in enumerate(C):
    fx.put(sh[k % 4], n * B, .26 if n % 1 == 0 else .17)
    if n % 1 == 0: boom(n * B, .34 if n else 1.0, .6)
sea = load_audio('src/c8.mp4').astype(float); sea = lp(hp(sea, 60), 7000); sea = sea / rms(sea) * db(-25); w = sea[int(1.9 * SR):int(5.5 * SR)].copy(); w[:9000] *= np.linspace(0, 1, 9000)[:, None]; w[-1500:] *= np.linspace(1, 0, 1500)[:, None]; fx.put(w, 2.9, 1.0)
boom(6.5, 1.3, 2); boom(8.0, 1.5, 1.8); boom(9.0, 1.2, 2); fx.put(sh[0], 8.0, .3)
v = load_audio('vo_p.wav').astype(float); v = v / rms(v[np.abs(v).max(1) > .01]) * db(-16.5)
for a, b, t in ((0, 2.75, .05), (41.28, 43.92, 3.0), (3.22, 4.45, 6.59)): x = v[int(a * SR):int(b * SR)].copy(); x[:400] *= np.linspace(0, 1, 400)[:, None]; x[-1500:] *= np.linspace(1, 0, 1500)[:, None]; vo.put(x, t)
m = vo.a + mu + fx.a; k = int(.35 * SR); m[-k:] *= np.linspace(1, 0, k)[:, None]; wf.write('tpre.wav', SR, m.astype(np.float32))
d = lambda x: round(20 * np.log10(rms(x))); print([(i, d(vo.a[i * SR:(i + 1) * SR]), d(mu[i * SR:(i + 1) * SR]), d(fx.a[i * SR:(i + 1) * SR])) for i in range(10)])
