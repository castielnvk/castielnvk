import numpy as np, subprocess, scipy.signal as sg, scipy.io.wavfile as wf
from common import *
SR = 48000; N = int(DUR * SR); t = np.arange(N) / SR
db = lambda x: 10 ** (np.asarray(x, float) / 20); rms = lambda a: np.sqrt((a ** 2).mean() + 1e-12)
lp = lambda a, f: sg.sosfilt(sg.butter(2, f, 'low', fs=SR, output='sos'), a, axis=0); hp = lambda a, f: sg.sosfilt(sg.butter(2, f, 'high', fs=SR, output='sos'), a, axis=0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'src/vo.mp3', '-af', 'highpass=f=70,equalizer=f=220:t=q:w=1:g=-1.0,equalizer=f=3200:t=q:w=1.1:g=2.5,deesser=i=0.3,acompressor=threshold=-26dB:ratio=3:attack=6:release=140:makeup=2,aresample=48000', '-ac', '2', 'vo_p.wav'], check=True)
vo = load_audio('vo_p.wav').astype(float); vo = vo / rms(vo[np.abs(vo).max(1) > .01]) * db(-16); voice = np.zeros((N, 2)); c0 = 0
for cut in [g[0] for g in GAPS] + [999]:
    a = vo[int(c0 * SR):int(cut * SR)].copy(); k = 240; a[:k] *= np.linspace(0, 1, k)[:, None]; a[-k:] *= np.linspace(1, 0, k)[:, None]; i = int(round(V(c0 + 1e-6) * SR)); a = a[:N - i]; voice[i:i + len(a)] += a; c0 = cut
speech = voice
ve = sg.sosfiltfilt(sg.butter(1, 4, 'low', fs=SR, output='sos'), np.abs(speech).max(1)); duck = np.clip(sg.sosfiltfilt(sg.butter(1, .5, 'low', fs=SR, output='sos'), np.clip(ve / .042, 0, 1)), 0, 1)
m = wf.read('score.wav')[1].astype(float)[:N]; m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
e = np.sqrt(np.clip(sg.sosfiltfilt(sg.butter(1, 1.2, 'low', fs=SR, output='sos'), (m ** 2).mean(1)), 1e-6, None)); m = m * np.clip((e / 1.0) ** -.38, .55, 2.6)[:, None]       # quiet strings up, blows down
music = m * (db(-18.5) * db(-8.0 * duck))[:, None]
fx = np.zeros((N, 2)); rg = np.random.default_rng(3); _l = {}
def env(n, fi, fo): e = np.ones(n); k = int(fi * SR); e[:k] = np.linspace(0, 1, k); k = int(fo * SR); e[-k:] *= np.linspace(1, 0, k); return e[:, None]
def put(i_, s0, t0, t1, lev, lo=7000, fi=.15, fo=.3):
    if i_ not in _l: _l[i_] = hp(load_audio(f'src/ai{i_}.mp4').astype(float), 70)
    a = lp(_l[i_], lo)[int(s0 * SR):]; n = int((t1 - t0) * SR)
    while len(a) < n: a = np.concatenate([a, a[::-1]])
    a = a[:n]; a = a / rms(a) * db(lev) * env(n, fi, fo); i = int(max(t0, 0) * SR); a = a[:N - i]; fx[i:i + len(a)] += a
def wind(t0, t1, lev, lo=140, hi=900, lfo=.3): n = int((t1 - t0) * SR); a = lp(hp(rg.normal(0, 1, (n, 2)), lo), hi); a = a / rms(a) * db(lev) * (1 + .6 * np.sin(2 * np.pi * lfo * np.arange(n) / SR + lo))[:, None] * env(n, .5, .5); i = int(t0 * SR); a = a[:N - i]; fx[i:i + len(a)] += a
def shot(at, lev=-6, far=1.0):                       # a pistol in a stone house: crack, body, long tail
    n = int(3.4 * SR); x = np.arange(n) / SR; y = rg.normal(0, 1, (n, 2)) * np.exp(-x * 75)[:, None] * 1.0 + lp(rg.normal(0, 1, (n, 2)), 900) * 3.2 * np.exp(-x * 16)[:, None] + (np.sin(2 * np.pi * np.cumsum(55 + 130 * np.exp(-x * 30)) / SR) * np.exp(-x * 11) * 1.4)[:, None]
    tail = lp(rg.normal(0, 1, (n, 2)), 1500 / far) * np.exp(-x * 2.0)[:, None] * .42 * np.clip(x / .02, 0, 1)[:, None]; y = np.tanh(y * 1.3) + tail; y = lp(y, 5200 / far); y = y / np.abs(y).max() * db(lev); i = int(at * SR); y = y[:N - i]; fx[i:i + len(y)] += y
def rumble(t0, t1, lev, f=130): n = int((t1 - t0) * SR); x = np.arange(n) / SR; a = lp(rg.normal(0, 1, (n, 2)), f) * (1 + .5 * np.sin(2 * np.pi * 11 * x + 2 * np.sin(x * 3)))[:, None]; a = np.tanh(a / rms(a) * .8); a = a / rms(a) * db(lev) * env(n, .25, .25); i = int(t0 * SR); a = a[:N - i]; fx[i:i + len(a)] += a
def blast(at, lev=-8): n = int(3.2 * SR); x = np.arange(n) / SR; y = lp(rg.normal(0, 1, (n, 2)), 420) * np.exp(-x * 2.2)[:, None] * 3 + (np.sin(2 * np.pi * np.cumsum(30 + 60 * np.exp(-x * 9)) / SR) * np.exp(-x * 3))[:, None]; y = np.tanh(y) * np.minimum(x / .006, 1)[:, None]; y = y / np.abs(y).max() * db(lev); i = int(at * SR); fx[i:i + n] += y
rumble(V(18.0), V(19.7), -33); rumble(V(19.7), V(21.5), -35, 320); rumble(V(28.3), V(29.6), -31); wind(V(29.6), V(31.3), -38, 250, 1200, .5)
put(2, .2, V(31.45), V(33.85), -27, fo=.05); blast(V(34.95), -9); put(2, 4.6, V(38.2), V(40.2), -28, fo=.15); rumble(V(40.2), V(41.2), -33)
wind(V(43.95), V(45.3), -38, 150, 700); put(3, .9, V(49.45), V(53.2), -18, 9000, .1, .2); put(4, 0., V(53.2), V(59.4), -25, 7000, .3, .4); put(1, 3.2, V(64.1), V(66.4), -28, 5000, .3, .3)
wind(V(69.9), V(73.0), -37, 250, 1100, .4); put(1, .6, V(76.5), V(79.6), -33, 4000, .5, .5)
fx *= db(-4.0 * duck)[:, None]; mixd = speech + music + fx; k = int(1.3 * SR); mixd[-k:] *= np.linspace(1, 0, k)[:, None] ** 1.3
for n, x in (('voice', speech), ('music', music), ('sfx', fx)): wf.write(f'stem_{n}.wav', SR, np.clip(x, -1, 1).astype(np.float32))
wf.write('premix.wav', SR, mixd.astype(np.float32)); D = lambda x: round(20 * np.log10(rms(x) + 1e-9))
print('peak', np.abs(mixd).max().round(2), ' '.join(f"{q}:{D(speech[q*SR:(q+3)*SR])}/{D(music[q*SR:(q+3)*SR])}/{D(fx[q*SR:(q+3)*SR])}" for q in range(0, int(DUR) - 3, 3)))
