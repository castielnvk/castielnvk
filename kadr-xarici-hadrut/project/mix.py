import numpy as np, subprocess, scipy.signal as sg, scipy.io.wavfile as wf
from common import *
SR = 48000; N = int(DUR * SR); t = np.arange(N) / SR
db = lambda x: 10 ** (np.asarray(x, float) / 20); rms = lambda a: np.sqrt((a ** 2).mean() + 1e-12)
lp = lambda a, f: sg.sosfilt(sg.butter(2, f, 'low', fs=SR, output='sos'), a, axis=0); hp = lambda a, f: sg.sosfilt(sg.butter(2, f, 'high', fs=SR, output='sos'), a, axis=0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'src/vo.mp3', '-af', 'highpass=f=70,equalizer=f=220:t=q:w=1:g=-1.0,equalizer=f=3500:t=q:w=1.2:g=1.2,deesser=i=0.25,acompressor=threshold=-22dB:ratio=2:attack=12:release=160:makeup=1.5,aresample=48000', '-ac', '2', 'vo_p.wav'], check=True)
vo = load_audio('vo_p.wav').astype(float); vo = vo / rms(vo[np.abs(vo).max(1) > .01]) * db(-19); voice = np.zeros((N, 2)); c0 = 0
for cut in [g[0] for g in GAPS] + [999]:
    a = vo[int(c0 * SR):int(cut * SR)].copy(); k = 240; a[:k] *= np.linspace(0, 1, k)[:, None]; a[-k:] *= np.linspace(1, 0, k)[:, None]; i = int(round(V(c0 + 1e-6) * SR)); a = a[:N - i]; voice[i:i + len(a)] += a; c0 = cut
SON0 = 85.95 + OFF + sum(g for a, g in GAPS[:3]); SA = SON0 + .35; SB = SA + 3.35                       # the son's own recorded words, two uncut passages
doc = hp(load_audio('../had/lo/9bJ5SB_Qme0.mp4').astype(float), 90); son = np.zeros((N, 2))
for s0, s1, at in ((141.80, 145.08, SA), (148.05, 155.42, SB)):
    a = doc[int(s0 * SR):int(s1 * SR)].copy(); k = int(.06 * SR); a[:k] *= np.linspace(0, 1, k)[:, None]; k = int(.12 * SR); a[-k:] *= np.linspace(1, 0, k)[:, None]; i = int(at * SR); son[i:i + len(a)] += a
son = son / rms(son[np.abs(son).max(1) > .02 * np.abs(son).max()]) * db(-19.5); speech = voice + son
ve = sg.sosfiltfilt(sg.butter(1, 4, 'low', fs=SR, output='sos'), np.abs(speech).max(1)); duck = np.clip(sg.sosfiltfilt(sg.butter(1, .5, 'low', fs=SR, output='sos'), np.clip(ve / .03, 0, 1)), 0, 1)
m = wf.read('score.wav')[1].astype(float)[:N]; m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
e = np.sqrt(np.clip(sg.sosfiltfilt(sg.butter(1, 1.2, 'low', fs=SR, output='sos'), (m ** 2).mean(1)), 1e-6, None)); m = m * np.clip((e / 1.0) ** -.38, .55, 2.6)[:, None]       # quiet strings up, blows down
music = m * (db(-18.5) * db(-5.0 * duck))[:, None]
fx = np.zeros((N, 2)); rg = np.random.default_rng(3); _l = {}
def env(n, fi, fo): e = np.ones(n); k = int(fi * SR); e[:k] = np.linspace(0, 1, k); k = int(fo * SR); e[-k:] *= np.linspace(1, 0, k); return e[:, None]
def put(i_, s0, t0, t1, lev, lo=7000, fi=.15, fo=.3):
    if i_ not in _l: _l[i_] = hp(load_audio(f'src/ai{i_}.mp4').astype(float), 70)
    a = lp(_l[i_], lo)[int(s0 * SR):]; n = int((t1 - t0) * SR)
    while len(a) < n: a = np.concatenate([a, a[::-1]])
    a = a[:n]; a = a / rms(a) * db(lev) * env(n, fi, fo); i = int(max(t0, 0) * SR); a = a[:N - i]; fx[i:i + len(a)] += a
def wind(t0, t1, lev, lo=140, hi=900, lfo=.3): n = int((t1 - t0) * SR); a = lp(hp(rg.normal(0, 1, (n, 2)), lo), hi); a = a / rms(a) * db(lev) * (1 + .6 * np.sin(2 * np.pi * lfo * np.arange(n) / SR + lo))[:, None] * env(n, .5, .5); i = int(t0 * SR); a = a[:N - i]; fx[i:i + len(a)] += a
def key(at, lev=-15):                                # one stroke of a telegraph key / type bar
    x = np.arange(int(.09 * SR)) / SR; y = rg.normal(0, 1, len(x)) * np.exp(-x * 260) + .7 * np.sin(2 * np.pi * rg.uniform(1500, 1900) * x) * np.exp(-x * 110) + .8 * np.sin(2 * np.pi * 210 * x) * np.exp(-x * 60); y = y / np.abs(y).max() * db(lev) * rg.uniform(.7, 1.1); i = int(at * SR); fx[i:i + len(y)] += y[:, None]
put(4, .25, 0, V(5.3), -27, fi=.01, fo=.05); wind(V(5.6), V(20.6), -35); wind(V(15.3), V(20.6), -31, 300, 2200, .5); wind(V(26.8), V(37.5), -38)
T0 = 26.7 + OFF; L = [('СООБЩИТЕ В МОСКВУ.', .35), ('РАЙОН В ОПАСНОСТИ.', 1.75), ('УСИЛЬТЕ КАРАНТИН.', 3.1), ('УМИРАЮ.', 4.65), ('ВРАЧ ХУДЯКОВ', 5.95)]
for s, t0 in L: [key(T0 + t0 + (k + 1) / 21. + rg.normal(0, .004), -13 if s[0] == 'У' and len(s) < 8 else -16) for k, c in enumerate(s) if c != ' ']
for k in range(4): key(V(22.5) + (k + 1) / 12., -20); key(V(24.72) + (k + 1) / 12., -19)
put(4, .5, V(37.5), V(46.56), -25, fo=.02); wind(V(48.3), V(54.8), -40); wind(V(54.8), V(66), -33); put(3, .2, V(66.0), V(72.97), -25, fo=.02); put(4, 5, V(73.9), V(77.4), -27); wind(V(77.4), V(85.9), -33, 200, 1500, .4)
put(2, .2, V(86.0), V(92.7), -28); wind(V(92.8), V(98), -40); put(1, .2, V(100.15), V(108.4), -24, 6000, .05, .6); wind(V(108.5), V(116.6), -39, lfo=.2)
fx *= db(-1.5 * duck)[:, None]; mixd = speech + music + fx; k = int(1.3 * SR); mixd[-k:] *= np.linspace(1, 0, k)[:, None] ** 1.3
for n, x in (('voice', speech), ('music', music), ('sfx', fx)): wf.write(f'stem_{n}.wav', SR, np.clip(x, -1, 1).astype(np.float32))
wf.write('premix.wav', SR, mixd.astype(np.float32)); D = lambda x: round(20 * np.log10(rms(x) + 1e-9))
print('peak', np.abs(mixd).max().round(2), ' '.join(f"{q}:{D(speech[q*SR:(q+3)*SR])}/{D(music[q*SR:(q+3)*SR])}/{D(fx[q*SR:(q+3)*SR])}" for q in range(0, 146, 3)))
