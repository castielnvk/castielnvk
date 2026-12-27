import re
src = open('mix.py').read(); pre = src[:src.index("V = lambda v")]; exec(pre)          # shared helpers (place, lp, hp, X, cut)
exec(src[src.index("def thump"):src.index("for tt, l in [(0, -10)")])
import os
B = 60 / 130.; TD = 23.5 * B; N = int(TD * SR); t = np.arange(N) / SR; b = lambda n: n * B
C = [0, 1] + [1.5 + .5 * k for k in range(25)] + [14 + .25 * k for k in range(16)]
vo = load_audio('vo_p.wav').astype(np.float64); vo = vo / rms(vo[np.abs(vo).max(1) > .01]) * db(-17.5)
voice = np.zeros((N, 2)); place(voice, vo[int(0 * SR):int(2.70 * SR)], .08, 0, .01, .04, norm=False); place(voice, vo[int(3.17 * SR):int(6.75 * SR)], 2.85, 0, .02, .05, norm=False)
m = load_audio('dl/music/box.mp3').astype(np.float64)
g = lambda n: .91 + n * B                                                                       # track time of its beat n
i0 = 246; a = cut(m, g(i0), b(18) + .02); a = a / rms(a)                                       # the track's climax, on the grid
music = np.zeros((N, 2)); lv = np.interp(t, [0, 2.7, 2.8, 6.3, 6.46, b(18)], [-27, -27, -26, -25, -17, -15]); music[:len(a)] += a; music *= db(lv)[:, None]
ir = np.random.default_rng(5).normal(0, 1, (int(2.2 * SR), 2)) * np.exp(-np.arange(int(2.2 * SR)) / SR * 2.6)[:, None]; ir = lp(ir, 3000); ir /= np.sqrt((ir ** 2).sum(0))
q = music[int((b(18) - .8) * SR):int(b(18) * SR)]; w = np.stack([sg.fftconvolve(q[:, c], ir[:, c]) for c in (0, 1)], 1) * .45; j = int((b(18) - .8) * SR); w = w[:N - j]; music[j:j + len(w)] += w
fx = np.zeros((N, 2)); sh = []
for i in ('2394', '2395', '2544', '3022'):
    if os.path.getsize(f'dl/sfx/{i}.flac') > 5000:
        x = X(i); p = int(np.argmax(np.abs(x).max(1) > .25 * np.abs(x).max())); x = x[max(0, p - 60):p + int(.30 * SR)]; sh.append(hp(x, 120) / np.abs(x).max())
for k, n in enumerate(C):                                                                       # SHAK on every cut
    x = sh[k % len(sh)]; place(fx, x, b(n), (-8 if n % 1 == 0 else -13) if n < 14 else -6, .0005, .06, norm=False)
    if n < 14 and n % 1 == 0: place(fx, thump(.7, 95, 44), b(n), -15 if n else -8, .001, .3, norm=False)
    elif n % .5 == 0: place(fx, thump(.35, 120, 50), b(n), -13, .001, .15, norm=False)
ws = lp(hp(sg.resample(X(1795), int(len(X(1795)) * .55)), 200), 5000)
for n in (2, 4, 6, 9, 11, 14): place(fx, ws, b(n) - .22, -27, .02, .05)
n = int(1.8 * SR); r = hp(lp(np.random.default_rng(9).normal(0, 1, (n, 2)), 4200), 300) * (np.linspace(0, 1, n) ** 3)[:, None]; place(fx, r, b(18) - 1.8, -27, .01, .004)
gr = lp(sg.resample(X(1881), int(len(X(1881)) * 2.4)), 1600); place(fx, gr, b(4), -29, .05, .5); place(fx, gr, b(15.5), -24, .05, .3)
place(fx, X(1783), b(18), -9, .001, .03, norm=False); place(fx, thump(2.2, 85, 30), b(18), -5, .002, 1, norm=False); place(fx, thump(2.4, 60, 30), b(19), -8, .002, 1, norm=False)
place(fx, sh[0], b(19), -9, .0005, .06, norm=False)
for n, l in ((18.5, -13), (20.5, -7), (21, -4)): place(fx, thump(1.6, 75, 30), b(n), l, .002, .8, norm=False); place(fx, sh[1], b(n), -9, .0005, .06, norm=False)
mixd = voice + music + fx; mixd[-int(.25 * SR):] *= np.linspace(1, 0, int(.25 * SR))[:, None]; wf.write('tpre.wav', SR, mixd.astype(np.float32)); print(len(sh), 'shutters')
