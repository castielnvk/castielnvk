import numpy as np, subprocess, scipy.signal as sg, scipy.io.wavfile as wf
from common import *
import common
SR = 48000; N = int(DUR * SR); t = np.arange(N) / SR
db = lambda x: 10 ** (np.asarray(x, float) / 20); rms = lambda a: np.sqrt((a ** 2).mean() + 1e-12)
lp = lambda a, f: sg.sosfilt(sg.butter(2, f, 'low', fs=SR, output='sos'), a, axis=0); hp = lambda a, f: sg.sosfilt(sg.butter(2, f, 'high', fs=SR, output='sos'), a, axis=0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'src/vo.mp3', '-af', 'highpass=f=70,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3500:t=q:w=1.2:g=1.2,deesser=i=0.25,acompressor=threshold=-22dB:ratio=2:attack=12:release=160:makeup=1.5,aresample=48000', '-ac', '2', 'vo_p.wav'], check=True)
vo = load_audio('vo_p.wav').astype(float); vo = vo / rms(vo[np.abs(vo).max(1) > .01]) * db(-19); voice = np.zeros((N, 2)); g = int(GAP_AT * SR)
for a, at in ((vo[:g], OFF), (vo[g:], GAP_AT + OFF + GAP)): i = int(at * SR); a = a[:N - i]; voice[i:i + len(a)] += a
ve = sg.sosfiltfilt(sg.butter(1, 4, 'low', fs=SR, output='sos'), np.abs(voice).max(1)); duck = np.clip(sg.sosfiltfilt(sg.butter(1, .5, 'low', fs=SR, output='sos'), np.clip(ve / .03, 0, 1)), 0, 1)
m = wf.read('score.wav')[1].astype(float)[:N]; m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= rms(m)
P = [(0, -21.5), (4.4, -21), (7.4, -23.5), (23.5, -23.5), (24.5, -21), (29.8, -22.5), (31.5, -22.5), (41, -22.5), (44, -21.5), (45, -21), (54, -21), (55.6, -20), (56.05, -17.5), (56.3, -20), (58, -23.5), (67, -23.5), (80, -22.5), (87, -21.5), (89.6, -19.5), (DUR, -19)]
music = m * (db(np.interp(t, [p[0] for p in P], [p[1] for p in P])) * db(-4 * duck))[:, None]
fx = np.zeros((N, 2))
def put(c, src, t0, t1, lev, lo=5000, fi=.25, fo=.4, rate=1.):
    a = load_audio(f'src/c{c}.mp4').astype(float); a = lp(hp(a, 50), lo); ref = rms(a); a = a[int(src * SR):]; n = int((t1 - t0) * SR)
    if len(a) < n: k = int(.5 * SR); L = a; 
    while len(a) < n: a = np.concatenate([a[:-k] , a[-k:] * np.linspace(1, 0, k)[:, None] + L[:k] * np.linspace(0, 1, k)[:, None], L[k:]])
    a = a[:n] / ref * db(lev); e = np.ones(n); k = int(fi * SR); e[:k] = np.linspace(0, 1, k); k = int(fo * SR); e[-k:] *= np.linspace(1, 0, k); i = int(max(t0, 0) * SR); a = (a * e[:, None])[:N - i]; fx[i:i + len(a)] += a
put(2, 0, 0, 4.5, -42, 1500); put(1, 0, 4.5, V(7.5), -27, 1800, .05); put(2, 0, V(7.1), V(13.1), -35); put(3, 1, V(12.9), V(17.9), -33); put(4, 0, V(17.7), V(24), -33); put(5, 0, V(23.8), V(29.8), -35)
put(6, .1, V(29.72), V(31.9), -26, 7000, .03, .8); put(7, 0, V(31.6), V(41.3), -36); put(4, 1, V(41.1), V(44.3), -30, 2500)
put(8, 0, V(44.1), V(49.5), -28, 6000); put(8, 1.1, V(49.4), V(52.1), -27, 7000, .05); put(8, 3.0, V(52.0), V(56.02), -25.5, 7000, .05, .04)
put(10, 0, V(56.02) + .2, V(65.6), -41, 1200, 1.0, 1.5); put(9, 0, V(65.3), V(69.4), -35, 7000); put(2, 0, V(69), V(73.2), -42, 2000); put(10, 0, V(73), V(81.2), -36); put(7, 0, V(81), V(86.2), -38)
put(10, 0, V(86), DUR, -45, 1200, .6, 2.0)
fx *= db(-2.5 * duck)[:, None]; mixd = voice + music + fx; k = int(1.3 * SR); mixd[-k:] *= np.linspace(1, 0, k)[:, None] ** 1.3
for n, x in (('voice', voice), ('music', music), ('sfx', fx)): wf.write(f'stem_{n}.wav', SR, np.clip(x, -1, 1).astype(np.float32))
wf.write('premix.wav', SR, mixd.astype(np.float32)); D = lambda x: round(20 * np.log10(rms(x) + 1e-9))
print(' '.join(f"{q}:{D(voice[q*SR:(q+3)*SR])}/{D(music[q*SR:(q+3)*SR])}/{D(fx[q*SR:(q+3)*SR])}" for q in range(0, 95, 3)))
