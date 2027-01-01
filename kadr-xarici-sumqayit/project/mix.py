import numpy as np, subprocess, scipy.signal as sg, scipy.io.wavfile as wf
from common import *
import common
SR = 48000; N = int(DUR * SR); t = np.arange(N) / SR
db = lambda x: 10 ** (np.asarray(x, float) / 20); rms = lambda a: np.sqrt((a ** 2).mean() + 1e-12)
lp = lambda a, f: sg.sosfilt(sg.butter(2, f, 'low', fs=SR, output='sos'), a, axis=0); hp = lambda a, f: sg.sosfilt(sg.butter(2, f, 'high', fs=SR, output='sos'), a, axis=0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'src/vo.mp3', '-af', 'highpass=f=70,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3500:t=q:w=1.2:g=1.2,deesser=i=0.25,acompressor=threshold=-22dB:ratio=2:attack=12:release=160:makeup=1.5,aresample=48000', '-ac', '2', 'vo_p.wav'], check=True)
vo = load_audio('vo_p.wav').astype(float); vo = vo / rms(vo[np.abs(vo).max(1) > .01]) * db(-19); voice = np.zeros((N, 2)); c0 = 0
for cut in [g[0] for g in GAPS] + [99]:
    a = vo[int(c0 * SR):int(cut * SR)].copy(); k = 240; a[:k] *= np.linspace(0, 1, k)[:, None]; a[-k:] *= np.linspace(1, 0, k)[:, None]; i = int(round(V(c0 + 1e-6) * SR)); a = a[:N - i]; voice[i:i + len(a)] += a; c0 = cut
ve = sg.sosfiltfilt(sg.butter(1, 4, 'low', fs=SR, output='sos'), np.abs(voice).max(1)); duck = np.clip(sg.sosfiltfilt(sg.butter(1, .5, 'low', fs=SR, output='sos'), np.clip(ve / .03, 0, 1)), 0, 1)
m = wf.read('score.wav')[1].astype(float)[:N]; m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
P = [(0, -20.5), (4.4, -21), (6.3, -19), (8.8, -19), (9.4, -23), (21, -22.5), (22, -21.5), (25, -20.5), (28.3, -19), (30, -17.5), (32.7, -17.5), (33.2, -22.5), (37, -21.5), (39, -22.5), (47, -22), (50, -23), (V(54.9), -21), (V(55.1), -19), (V(60), -20), (V(61), -23), (V(67.5), -23), (V(68), -21), (V(76.5), -21), (V(79.5), -19.5), (DUR, -19)]
music = m * (db(np.interp(t, [p[0] for p in P], [p[1] for p in P])) * db(-4 * duck))[:, None]
fx = np.zeros((N, 2)); rg = np.random.default_rng(3)
def put(src, s0, t0, t1, lev, lo=5000, fi=.25, fo=.4):
    a = load_audio(f'../sum/dl/{src}.mp4' if src != 'milk' else 'src/milk.mp4').astype(float); a = lp(hp(a, 70), lo)[int(s0 * SR):]; n = int((t1 - t0) * SR); a = a[:n]
    if len(a) < n: a = np.concatenate([a, a[::-1]])[:n]
    a = a / rms(a) * db(lev); e = np.ones(len(a)); k = int(fi * SR); e[:k] = np.linspace(0, 1, k); k = int(fo * SR); e[-k:] *= np.linspace(1, 0, k); i = int(max(t0, 0) * SR); a = (a * e[:, None])[:N - i]; fx[i:i + len(a)] += a
def air(t0, t1, lo, hi, lev, fi=.4, fo=.5, lfo=.25):                # steam / wind / ventilation, shaped noise
    n = int((t1 - t0) * SR); a = lp(hp(rg.normal(0, 1, (n, 2)), lo), hi); a = a / rms(a) * db(lev) * (1 + .45 * np.sin(2 * np.pi * lfo * np.arange(n) / SR + lo))[:, None]; e = np.ones(n); k = int(fi * SR); e[:k] = np.linspace(0, 1, k); k = int(fo * SR); e[-k:] *= np.linspace(1, 0, k); i = int(t0 * SR); a = (a * e[:, None])[:N - i]; fx[i:i + len(a)] += a
A = 'MXado22IW_M'
put(A, 16, 0, V(3.0), -31, 3000, .01); put('milk', 1.3, V(2.9), V(6.0), -29, 6000, .1, .3); air(V(4.4), V(6.1), 900, 5000, -37, .05, .8)
air(V(6.0), V(9.0), 120, 700, -34, .5, .3, .5); put(A, 16, V(21.8), V(28.2), -33, 3500, .2, .2); air(V(25.3), V(28.3), 60, 260, -33); air(V(28.2), V(33.0), 500, 3500, -35, .05, .4, .8); put(A, 71, V(29.5), V(31.0), -30, 4000, .05, .1)
air(V(39.2), V(42.7), 150, 900, -37); air(V(42.7), V(47.0), 50, 220, -33); air(V(49.9), V(55.0), 180, 800, -42, 1.0, .3, .3); put(A, 21, V(55.0), V(60.4), -33, 3000, .05); put(A, 79.5, V(62.4), V(67.8), -38, 3000); air(V(67.8), V(71.6), 200, 1500, -38, .3, .8, .35)
fx *= db(-2.5 * duck)[:, None]; mixd = voice + music + fx; k = int(1.3 * SR); mixd[-k:] *= np.linspace(1, 0, k)[:, None] ** 1.3
for n, x in (('voice', voice), ('music', music), ('sfx', fx)): wf.write(f'stem_{n}.wav', SR, np.clip(x, -1, 1).astype(np.float32))
wf.write('premix.wav', SR, mixd.astype(np.float32)); D = lambda x: round(20 * np.log10(rms(x) + 1e-9))
print(' '.join(f"{q}:{D(voice[q*SR:(q+3)*SR])}/{D(music[q*SR:(q+3)*SR])}/{D(fx[q*SR:(q+3)*SR])}" for q in range(0, 84, 3)))
