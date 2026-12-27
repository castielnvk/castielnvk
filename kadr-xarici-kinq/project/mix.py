import numpy as np, subprocess, scipy.signal as sg, scipy.io.wavfile as wf, glob
from common import load_audio, OFF, DUR
SR = 48000; N = int(DUR * SR); t = np.arange(N) / SR
def db(x): return 10 ** (np.asarray(x) / 20)
def rms(a): return np.sqrt((a ** 2).mean() + 1e-12)
def lp(a, f, o=2): return sg.sosfilt(sg.butter(o, f, 'low', fs=SR, output='sos'), a, axis=0)
def hp(a, f, o=2): return sg.sosfilt(sg.butter(o, f, 'high', fs=SR, output='sos'), a, axis=0)
def X(i): return load_audio(glob.glob(f'dl/sfx/{i}.*')[0]).astype(np.float64)
def cut(a, s, d): return a[int(s * SR):int((s + d) * SR)].copy()
def place(bus, a, t0, level, fi=.4, fo=.6, norm=True):
    a = a / rms(a) * db(level) if norm else a * db(level); n = len(a); e = np.ones(n)
    k = max(int(fi * SR), 1); e[:k] = np.linspace(0, 1, k) ** 1.5; k = max(int(fo * SR), 1); e[-k:] *= np.linspace(1, 0, k) ** 1.5
    i = int(t0 * SR); a = (a * e[:, None])[:max(0, N - i)]; bus[i:i + len(a)] += a
V = lambda v: v + OFF
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'src/vo.mp3', '-af', 'highpass=f=70,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3500:t=q:w=1.2:g=1.2,deesser=i=0.25,acompressor=threshold=-22dB:ratio=2:attack=12:release=160:makeup=1.5,aresample=48000', '-ac', '2', 'vo_p.wav'], check=True)
vo = load_audio('vo_p.wav').astype(np.float64); vo = vo / rms(vo[np.abs(vo).max(1) > .01]) * db(-19)
voice = np.zeros((N, 2)); i = int(OFF * SR); voice[i:i + len(vo)] = vo[:N - i]
voice *= np.interp(t, [0, 86.9, 87.05, DUR], [1, 1, db(1.5), db(1.5)])[:, None]
ve = sg.sosfiltfilt(sg.butter(1, 4, 'low', fs=SR, output='sos'), np.abs(voice).max(1))
duck = np.clip(sg.sosfiltfilt(sg.butter(1, 1.5, 'low', fs=SR, output='sos'), np.clip(ve / .03, 0, 1)), 0, 1)
# ---- music: quiet opening of the track until Kinq dies; silence; its climax-to-ending from 55.4 s, so the track's own last note closes the film
m = load_audio('dl/music/box.mp3').astype(np.float64)
K1, H = 53.06, 65.96                       # Kinq dies / "1980"
S2 = 55.7 - .91; OFFB = 184.0 - 93.9        # the same music-box theme starts again (beat-aligned with the later passage)
music = np.zeros((N, 2)); ref = rms(cut(m, 2, 48))
def lay(a, t0, fi, fo, g=1.0):
    n = len(a); e = np.ones(n); k = int(fi * SR); e[:k] = np.sin(np.linspace(0, np.pi / 2, k)); k = int(fo * SR); e[-k:] *= np.cos(np.linspace(0, np.pi / 2, k))
    i = int(t0 * SR); a = (a * g * e[:, None])[:N - i]; music[i:i + len(a)] += a
a = cut(m, 0, K1 + .9) / ref; lay(a, 0, .01, .9)
ir = np.random.default_rng(11).normal(0, 1, (int(3 * SR), 2)) * np.exp(-np.arange(int(3 * SR)) / SR * 2.0)[:, None]; ir = lp(ir, 2600); ir /= np.sqrt((ir ** 2).sum(0))
tail = a[int((K1 - 1.6) * SR):int((K1 + .1) * SR)]; tail = tail * np.linspace(0, 1, len(tail))[:, None]
wet = np.stack([sg.fftconvolve(tail[:, c], ir[:, c]) for c in (0, 1)], 1) * .6; i0 = int((K1 - 1.6) * SR); music[i0:i0 + len(wet)] += wet       # it rings out instead of stopping
intro = cut(m, .02, H - (S2 + .02) + .35); lay(intro / rms(intro) , S2 + .02, .05, .7, .62)
b = cut(m, H - .35 + OFFB, DUR - H + .35); lay(b / rms(b[:SR * 20]), H - .35, .45, .02)
P = [(0, -24), (3.2, -24), (13, -26), (44, -25), (53, -24), (55, -25), (61, -24.5), (65.5, -23), (66.1, -22.5), (71.2, -21), (73.6, -24), (77, -25), (83.4, -24), (86.4, -24), (88.6, -24), (90.6, -20), (DUR, -20)]
slow = sg.sosfiltfilt(sg.butter(1, .35, 'low', fs=SR, output='sos'), np.clip(ve / .03, 0, 1))                                          # gentle, slow ducking: no pumping in the pauses
music *= (db(np.interp(t, [p[0] for p in P], [p[1] for p in P])) * db(-4.5 * np.clip(slow, 0, 1)))[:, None]
fx = np.zeros((N, 2))
def thump(d=2.6, f0=62, f1=32):
    n = int(d * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt * 9)
    a = (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 2.2) + lp(np.random.default_rng(3).normal(0, 1, n)[:, None], 180)[:, 0] * np.exp(-tt * 7) * .5) * np.minimum(tt / .006, 1)
    return np.stack([a, a], 1)
for tt, l in [(0, -10), (3.2, -17), (18.96 + OFF, -20), (47.89, -13), (53.06, -10), (59.7, -17), (61.5, -19), (65.96, -14), (70.66, -11), (73.5, -16), (90.75, -18)]: place(fx, thump(3.0), tt, l, fi=.002, fo=.8, norm=False)
# a big animal breathing: a horse breath slowed to half speed is far too close, so it sits low; room tone + drones under the cold scenes
room = lp(X(2135), 900); place(fx, cut(room, 3, 55), 0, -42, fi=.05, fo=1); place(fx, cut(room, 10, 33.4), 53.0, -40, fi=.5, fo=.1)
d1 = lp(X(3552), 700); place(fx, cut(d1, 2, 11), 0, -37, fi=.3, fo=2); place(fx, cut(d1, 14, 6.2), 47.2, -36, fi=2.5, fo=.1); place(fx, cut(d1, 22, 18.3), 53.3, -36, fi=2.5, fo=.4)
def clip(n, s, d, f=5000): a = load_audio(f'src/c{n:02d}.mp4').astype(np.float64); return lp(hp(a, 60), f)[int(s * SR):int((s + d) * SR)]
gr = lp(sg.resample(X(1881), int(len(X(1881)) * 2.6)), 1400)                # cat growl slowed 2.6x -> a low, large growl
for tt, l in [(1.75, -28), (41.3, -31), (59.6, -29), (69.1, -26)]: place(fx, gr, tt, l, fi=.1, fo=.8)
kids = lp(X(370) if glob.glob('dl/sfx/370.*') else X('0370'), 1800); place(fx, cut(kids, 3, 13), 13.9, -42, fi=1.5, fo=2); place(fx, cut(kids, 8, 6.5), 28.0, -40, fi=.6, fo=1.2)
place(fx, lp(X(3537)[int(2 * SR):int(5.2 * SR)], 3200), 37.0, -35, fi=.05, fo=.6)                     # the small dog
place(fx, cut(lp(X('0068'), 5000), 5, 2.9), 44.95, -33, fi=.05, fo=.15)                                  # film projector
place(fx, cut(lp(X(1567), 4500), 0, 6), 65.9 - .4, -33, fi=.1, fo=.3)                                      # a clock in the house
hb = lp(X(1929), 260); place(fx, cut(hb, 2, 5.6), 65.7, -26, fi=.6, fo=.02)                              # heartbeat stops with the attack
place(fx, hp(X(1785), 80), 73.38, -25, fi=.001, fo=.05); place(fx, hp(X(1785), 80), 77.0, -22, fi=.001, fo=.05)
tv = hp(lp(X(1037), 6500), 500); place(fx, cut(tv, 5, .5), 77.0, -30, fi=.001, fo=.35); place(fx, cut(tv, 10, 9.4), 77.05, -49, fi=.1, fo=.02)
place(fx, hp(lp(kids, 2600), 500)[int(12 * SR):int(21 * SR)], 77.4, -43, fi=1, fo=.03)                    # happy voices through a TV speaker
place(fx, X(1783), 86.42, -14, fi=.001, fo=.03); w = np.arange(int(.5 * SR)) / SR; wh = np.sin(2 * np.pi * (9500 * w - 9000 * w ** 2)) * np.exp(-w * 9); place(fx, np.stack([wh, wh], 1), 86.42, -40, fi=.002, fo=.2, norm=False)
place(fx, thump(1.6, 90, 40), 86.42, -12, fi=.002, fo=.5, norm=False)
wsh = lp(sg.resample(X(1795), int(len(X(1795)) * 1.8)), 1800)
for tt in (2.7, 47.2, 65.2, 79.4): place(fx, wsh, tt, -31, fi=.05, fo=.3)
fx *= db(-2.5 * duck)[:, None]
for n, x in [('voice', voice), ('music', music), ('sfx', fx)]: wf.write(f'stem_{n}.wav', SR, np.clip(x, -1, 1).astype(np.float32))
wf.write('premix.wav', SR, (voice + music + fx).astype(np.float32))
print(' '.join(f"{q}:" + '/'.join(str(round(20 * np.log10(rms(z[q * SR:(q + 3) * SR]) + 1e-9))) for z in (voice, music, fx)) for q in range(0, 93, 3)))
