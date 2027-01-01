"""Sumqayıt, Kadr Xarici. 24 fps. Usage: render.py OUT F0 F1 | render.py still t1,t2.. out.jpg"""
import sys, subprocess, math, cv2, numpy as np
from text import *
cv2.setNumThreads(1)
def lum(x): return x[..., 0] * .2126 + x[..., 1] * .7152 + x[..., 2] * .0722
class Clip:
    def __init__(s, p): s.cap = cv2.VideoCapture(p); s.n = int(s.cap.get(7)); s.i = -1; s.buf = {}; s.fps = s.cap.get(5)
    def get(s, i):
        i = min(max(i, 0), s.n - 1)
        if i in s.buf: return s.buf[i]
        if i <= s.i or i > s.i + 40: s.cap.set(cv2.CAP_PROP_POS_FRAMES, i); s.i = i - 1
        while s.i < i:
            ok, f = s.cap.read(); s.i += 1
            if not ok: break
            s.buf[s.i] = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)
        while len(s.buf) > 4: s.buf.pop(next(iter(s.buf)))
        return s.buf.get(i, list(s.buf.values())[-1])
D = '../sum/dl/'
SRC = dict(ap=('MXado22IW_M', (80, 0, 560, 360)), b57=('bEVTOqajaDo', (162, 2, 1118, 718)), i57=('iz8_PPatHng', (168, 4, 1112, 716)), l59=('li3L4FvzgqU', (84, 2, 556, 358)), n66=('Im3sq8dtGb4', (84, 2, 556, 358)), n71=('kubFckSaRRk', (84, 2, 556, 358)),
 n72=('rp1YLEANIHs', (0, 0, 640, 360)), c60=('s3SC4ZI81zs', (0, 0, 426, 308)), g79=('Te_yUkSbH-0', (0, 0, 474, 360)), f79=('EQx5mO8XpZM', (0, 0, 526, 360)), f80=('6p7cmH-CJgo', (6, 2, 474, 358)), d22=('1l_y_QvAqw0', (0, 0, 640, 360)), d19=('LXsM-z1Bsxc', (0, 0, 1920, 1080)),
 sign=('../new/hi/ybYGCrS2qzs', (228, 4, 522, 274)), walk=('../new/hi/PkUSC49jqKc', (0, 0, 1920, 738)), tree=('../new/hi/Kp47IvCdqoc', (0, 78, 1920, 822)), pier=('../new/hi/x-gNwSSCgIY', (180, 0, 1920, 1080)), sun=('../new/lo/M-KfPLz_4Gs', (0, 24, 640, 360)))
CL = {k: Clip(D + v[0] + '.mp4') for k, v in SRC.items()}; CL['milk'] = Clip('src/milk.mp4'); SRC['milk'] = (0, None)
def raw(c, sec):
    x = CL[c].get(int(max(sec, 0) * CL[c].fps + 1e-6)); b = SRC[c][1]
    if b: x = x[b[1]:b[3], b[0]:b[2]]
    if x.shape[0] < 1000 and b: x = cv2.bilateralFilter(x, 5, 14, 2.2)            # soften the blocks of the old web copies before enlarging
    return x.astype(np.float32) / 255.
def view(x, z, cx, cy, w=W, h=H):
    sh, sw = x.shape[:2]; sc = max(w / sw, h / sh) * z; hw, hh = w / sc / 2, h / sc / 2
    px = min(max(cx * sw, hw), sw - hw); py = min(max(cy * sh, hh), sh - hh)
    y = cv2.warpAffine(x, np.float32([[sc, 0, w / 2 - px * sc], [0, sc, h / 2 - py * sc]]), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return np.clip(y + .35 * (y - cv2.GaussianBlur(y, (0, 0), 1.6)), 0, 1)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
RAD = np.sqrt(((XX - W / 2) / (W * .78)) ** 2 + ((YY - H / 2) / (H * .62)) ** 2); VIG = np.clip((RAD - .45) / .75, 0, 1) ** 1.6
BOT = (np.clip((YY - 1080) / 620, 0, 1) ** 1.3 * .62)[..., None]; TOP = (np.clip((620 - YY) / 620, 0, 1) ** 1.3)[..., None]
DITHER = ((np.random.default_rng(7).random((H, W, 1)) - .5) / 255.).astype(np.float32); GOLDF = np.array(GOLD, np.float32) / 255.
def grade(x, m):
    l = lum(x)[..., None]
    if m == 'bw': y = l * (np.array([.90, .99, 1.04]) * (1 - l) + np.array([1.03, 1.0, .93]) * l)
    elif m == 'film': k = x * np.array([1.07, .97, 1.06]); q = lum(k)[..., None]; y = (q + (k - q) * .85) * np.array([1.04, 1.0, .93])
    elif m == 'sick': y = (l + (x - l) * .55) * (np.array([.84, 1.0, .88]) * (1 - l) + np.array([1.0, 1.03, .84]) * l) * .93
    elif m == 'ap': y = (l + (x - l) * .80) * np.array([.98, 1.0, .97]) * .94
    elif m == 'cold': y = (l + (x - l) * .28) * np.array([.88, .98, 1.06]) * .80
    elif m == 'dead': y = l * np.array([.86, .97, 1.05]) * .62
    elif m == 'milk': y = (l + (x - l) * .9) * 1.0
    else: y = l + (x - l) * 1.0
    y = np.clip(y, 0, 1); return (y + .36 * (y * y * (3 - 2 * y) - y)).astype(np.float32)
# ---- real Sentinel-2 imagery
def my(la): return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(la) / 2)))
def sgr(c): g = np.clip((c - np.array([.030, .042, .050], np.float32)) * 2.15, 0, 1) ** .95; l = lum(g)[..., None]; g = (l + (g - l) * .78) * np.array([.96, 1.0, .98], np.float32); return (g + .3 * (g * g * (3 - 2 * g) - g)) * .92
_s = {}
def sat_img(n):
    if n not in _s:
        if n == 'mos': _s[n] = (sgr(np.load('sat/mos.npy').astype(np.float32) / 65535), 49.40, (my(40.25) + my(40.75)) / 2, .66)
        else: _s[n] = (sgr(cv2.imread('sat/near.png')[..., ::-1].astype(np.float32) / 255), 49.635 - .0625, my(40.590), .125)
    return _s[n]
def sview(n, lon, la, w):
    a, x0, yc, ww = sat_img(n); h, wd = a.shape[:2]; s = wd / ww; k = W / (w * s); px = (lon - x0) * s; py = h / 2 - (my(la) - yc) * s
    return cv2.warpAffine(a, np.float32([[k, 0, W / 2 - px * k], [0, k, H / 2 - py * k]]), (W, H), flags=cv2.INTER_AREA if k < .7 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).clip(0, 1)
def both(lon, la, w, b):
    f = sview('mos', lon, la, w)
    if b > 0:
        x = (XX / W - .5) * w + lon; y = my(la) - (YY / H - .5) * w * H / W; d = np.maximum(np.abs(x - 49.635) / .0625, np.abs(y - my(40.590)) / (.0625 * 16 / 9)); q = np.clip((.985 - d) / .25, 0, 1); q = (q * q * (3 - 2 * q))[..., None] * b; f = f * (1 - q) + sview('near', lon, la, w) * q
    return f.astype(np.float32)
def sxy(lon, la, c, lc, w): return W / 2 + (lon - c) / w * W, H / 2 - (my(la) - my(lc)) / w * W
def fly(t, s):
    d = t - s['t0']; u = ease((d - .25) / 2.0); return both(49.855 + (49.640 - 49.855) * u, 40.385 + (40.588 - 40.385) * u, .20 - .075 * ease((d - .5) / 2.2) + .05 * math.sin(math.pi * min(max(d / 2.4, 0), 1)) ** 2 * 0, ease((d - 1.5) / .8))
KM = 1 / (111.32 * math.cos(math.radians(40.59)))
Z0 = (49.617, 40.594)                                 # eastern edge of the works on today's picture; the line is only a scale
def dist(t, s):
    d = t - s['t0']; z = ease((t - V(37.1)) / .9); w = .198 - .006 * ease(d / 4) - .088 * z; lon = 49.690 - .058 * z; la = 40.583 + .004 * z; f = both(lon, la, w, 1.) * .74; g = ease((t - V(34.3)) / .9); km = 12 * g * (1 - z) + 1 * z
    x0, y0 = sxy(*Z0, lon, la, w); x1 = x0 + km * KM / w * W; c = np.array([236, 200, 132], np.float32) / 255 * (1 - z) + np.array([232, 62, 48], np.float32) / 255 * z
    if km > .03:
        o = np.zeros((H, W), np.float32); cv2.line(o, (int(x0), int(y0)), (int(x1), int(y0)), 1, 7, cv2.LINE_AA)
        for x in (x0, x1): cv2.line(o, (int(x), int(y0) - 30), (int(x), int(y0) + 30), 1, 7, cv2.LINE_AA)
        b = cv2.resize(cv2.GaussianBlur(cv2.resize(o, (W // 4, H // 4)), (0, 0), 5), (W, H)); f = f * (1 - .6 * np.clip(b * 2, 0, 1)[..., None]); f = f * (1 - o[..., None]) + c * o[..., None] + b[..., None] * c * .5
    a = 1 - z
    if d > .25: blit(f, L_Z, max(x0 - 60, 40), y0 - 110, ease((d - .25) / .3) * a)
    if t > V(33.7): blit(f, L_E, sxy(49.672, 40.574, lon, la, w)[0] - 90, sxy(49.672, 40.574, lon, la, w)[1] - 20, ease((t - V(33.7)) / .3) * a)
    return f
L_Z = text_img('ZAVODLAR', F_INTB, 36, GOLD, 6, shadow=.95, blur=12); L_E = text_img('EVLƏR', F_INTB, 36, IVORY, 6, shadow=.95, blur=12)
# ---- layouts. P: one wide picture over its own dark blur; F: full screen; 2: two pictures
def soft(x, k=.34): q = cv2.GaussianBlur(cv2.resize(x, (135, 240), interpolation=cv2.INTER_AREA), (0, 0), 7); return cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC) * k
PH, PY = 1000, 232
ME = np.clip(np.minimum(np.arange(PH) / 130., (PH - 1 - np.arange(PH)) / 130.), 0, 1); ME = (ME * ME * (3 - 2 * ME))[:, None, None].astype(np.float32)
def panel(c, t, z, cx, cy, m):
    x = grade(raw(c, t), m); y = view(x, z, cx, cy, W, PH); f = soft(view(x, 1.2, .5, .5)); f[PY:PY + PH] = f[PY:PY + PH] * (1 - ME) + y * ME; return f
def S(a, b, l, *p, tr=0, sp=1., dim=0., fx=None): return dict(t0=a, t1=b, l=l, p=p, tr=tr, sp=sp, dim=dim, fx=fx)
def P(c, src, m, z=(1., 1.05), a=(.5, .5)): return (c, src, m, z, a)
v = V
SH = [S(0, v(2.95), '2', P('ap', 6.3, 'ap', (1.0, 1.03), (.47, .42)), P('ap', 16.5, 'sick', (1.02, 1.10), (.55, .3))),
 S(v(2.95), v(4.5), 'F', P('milk', 1.3, 'milk', (1.9, 1.7), (.3, .22)), dim=.25), S(v(4.5), v(6.05), 'F', P('milk', 5.0, 'milk', (1.06, 1.16), (.47, .6)), sp=1.1),
 S(v(6.05), v(9.0), 'fly'),
 S(v(9.0), v(10.75), 'P', P('b57', 32.3, 'bw')), S(v(10.75), v(12.3), 'P', P('b57', 57.3, 'bw', (1.0, 1.06), (.5, .4))),
 S(v(12.3), v(13.7), 'P', P('n72', 70.5, 'bw', (1.02, 1.08), (.62, .5))), S(v(13.7), v(15.25), 'P', P('l59', 4.6, 'bw', (1.0, 1.08), (.5, .3))),
 S(v(15.25), v(17.05), 'P', P('n71', 4.9, 'bw', (1.0, 1.06), (.4, .45))), S(v(17.05), v(19.25), 'P', P('f79', 405.95, 'film', (1.0, 1.06), (.45, .4))),
 S(v(19.25), v(20.35), 'P', P('g79', 23.5, 'film', (1.0, 1.05), (.5, .55)), tr=.25), S(v(20.35), v(21.8), 'P', P('c60', 17.5, 'film', (1.0, 1.05), (.55, .5))),
 S(v(21.8), v(23.5), 'P', P('ap', 25.9, 'sick', (1.0, 1.04), (.5, .45))), S(v(23.5), v(25.3), 'F', P('ap', 17.2, 'sick', (1.0, 1.10), (.66, .4))),
 S(v(25.3), v(26.25), 'P', P('ap', 85.4, 'cold', (1.05, 1.12), (.4, .6))), S(v(26.25), v(27.05), 'P', P('g79', 46.3, 'cold', (1.0, 1.06), (.5, .5))), S(v(27.05), v(28.2), 'P', P('n71', 37.6, 'bw', (1.0, 1.06), (.5, .35))),
 S(v(28.2), v(29.55), 'P', P('ap', 56.6, 'sick', (1.0, 1.06), (.5, .6))), S(v(29.55), v(31.0), 'F', P('ap', 72.0, 'sick', (1.0, 1.10), (.5, .5))), S(v(31.0), v(33.0), 'P', P('ap', 60.5, 'sick', (1.0, 1.08), (.55, .6))),
 S(v(33.0), v(39.2), 'dist', tr=.35),
 S(v(39.2), v(41.0), 'P', P('g79', 87.4, 'cold', (1.0, 1.05), (.5, .6)), tr=.3), S(v(41.0), v(42.66), 'F', P('ap', 66.0, 'sick', (1.0, 1.12), (.5, .5))),
 S(v(42.66), v(45.0), 'P', P('ap', 96.0, 'cold', (1.0, 1.05), (.5, .5)), tr=.2), S(v(45.0), v(47.02), 'P', P('ap', 26.2, 'dead', (1.05, 1.12), (.45, .4)), sp=.5),
 S(v(47.02), v(50.0), 'P', P('f80', 36.5, 'film', (1.0, 1.10), (.55, .5)), fx='drain'),
 S(v(50.0), v(52.12), 'P', P('ap', 134.2, 'cold', (1.0, 1.05), (.5, .45)), tr=.5), S(v(52.12), v(52.15) , 'grave', P('ap', 138.9, 'cold', (1.0, 1.0))), S(v(52.15), v(55.0) - .02, 'P', P('ap', 134.6, 'dead', (1.35, 1.6), (.62, .42)), tr=.5, sp=.7),
 S(v(55.0), v(57.4), 'P', P('ap', 21.3, 'ap', (1.0, 1.05), (.55, .4))), S(v(57.4), v(60.4), 'P', P('ap', 110.3, 'sick', (1.07, 1.16), (.5, .5)), sp=.8),
 S(v(60.4), v(61.3), 'P', P('ap', 7.6, 'dead', (1.0, 1.04), (.47, .42)), tr=.2), S(v(61.3), v(62.4), 'P', P('sign', 4.72, 'now', (1.0, 1.05))),
 S(v(62.4), v(65.0), 'P', P('ap', 79.3, 'cold', (1.0, 1.10), (.5, .55))), S(v(65.0), v(67.85), 'P', P('ap', 68.0, 'cold', (1.1, 1.3), (.45, .5)), sp=.8),
 S(v(67.85), v(68.75), 'P', P('walk', 16.3, 'now', (1.0, 1.05), (.30, .5)), tr=.3), S(v(68.75), v(69.65), 'P', P('tree', 50.5, 'now', (1.0, 1.05), (.52, .5))),
 S(v(69.65), v(70.4), 'P', P('pier', 1.0, 'now', (1.0, 1.05), (.55, .5))), S(v(70.4), v(71.5), 'F', P('sun', 428.3, 'now', (1.0, 1.05), (.66, .5))),
 S(v(71.5), v(74.4), 'P', P('g79', 42.8, 'film', (1.0, 1.06), (.5, .5))), S(v(74.4), v(75.3), 'P', P('f79', 383.2, 'bw', (1.0, 1.05), (.5, .5))), S(v(75.3), v(76.62), 'print')]
def pr(t):                                            # a worker's smile becomes a photograph and leaves the frame
    s0 = v(75.3); k = ease((t - s0) / .5); o = ease((t - (v(76.62) - .6)) / .6); im = grade(view(raw('f79', 409.0 + (t - s0) * .45), 1.02, .46, .45, 1080, 1080), 'film'); b = 34
    im = im.copy(); im[:b] = im[-b * 3:] = .90, .87, .80; im[:, :b] = im[:, -b:] = .90, .87, .80; h = 1080; sc = .94 - .14 * k - .05 * o; an = math.radians(-3.2 * k - 7 * o); cx, cy = W / 2 + o * 1250, 800 + o * 120; c_, s_ = math.cos(an) * sc, math.sin(an) * sc
    M = np.float32([[c_, -s_, cx - c_ * W / 2 + s_ * h / 2], [s_, c_, cy - s_ * W / 2 - c_ * h / 2]]); m = cv2.warpAffine(np.ones((h, W), np.float32), M, (W, H)); sh = cv2.resize(cv2.GaussianBlur(cv2.resize(m, (W // 4, H // 4)), (0, 0), 9), (W, H))
    return np.array([.022, .026, .030], np.float32) * (1 - .5 * sh[..., None]) * (1 - m[..., None]) + cv2.warpAffine(im, M, (W, H)) * (1 - .12 * k)
def grave(t):                                         # name, dates and face are made unreadable on purpose
    x = raw('ap', 139.2 + (t - v(52.12) + 0) * .5 if t < v(52.12) else 139.2); return x
def shot(s, t):
    d = t - s['t0']; p = min(max(d / (s['t1'] - s['t0']), 0), 1.1); l = s['l']
    if l == 'fly': return fly(t, s)
    if l == 'dist': return dist(t, s)
    if l == 'print': return pr(t)
    def q(i): c, src, m, z, a = s['p'][i]; return c, src + d * s['sp'], m, z[0] + (z[1] - z[0]) * p, a
    c, sr, m, z, a = q(0)
    if s['fx'] == 'drain':                            # "the truth": the happy crowd freezes and loses its colour
        k = ease((t - v(48.3)) / .5); sr = min(sr, s['p'][0][1] + (v(48.35) - s['t0'])); f = panel(c, sr, z, *a, m)
        return f * (1 - k) + lum(f)[..., None] * np.array([.80, .93, 1.05], np.float32) * .62 * k if k > 0 else f
    if l == 'F': f = view(grade(raw(c, sr), m), z, *a)
    elif l == 'P': f = panel(c, sr, z, *a, m)
    else:
        f = np.zeros((H, W, 3), np.float32); f[:958] = view(grade(raw(c, sr), m), z, *a, W, 958); c, sr, m, z, a = q(1); y = view(grade(raw(c, sr), m), z, *a, W, 958)
        k = 1. if s['fx'] != 'wipe' else ease((t - v(61.25)) / .45); n = int(W * k); f[962:, :n] = y[:, :n]; f[958:962] = GOLDF * .8
        if s['fx'] == 'wipe' and n < W: f[962:, n:] = 0
    return f * (1 - s['dim'])
# the blurred stone shown in the silence opened after the word "cemetery"
SIL = (V(52.0), V(52.0) + 1.62)
def stone(t):
    p = (t - SIL[0]) / 1.62; x = raw('ap', 139.3 + p * .8); b = cv2.GaussianBlur(x, (0, 0), 17); yy, xx = np.mgrid[0:x.shape[0], 0:x.shape[1]].astype(np.float32); m = np.clip((1.12 - np.maximum(np.abs(xx - 246) / 98, np.abs(yy - 170) / 156)) / .12, 0, 1)[..., None]; x = x * (1 - m) + b * m
    x = grade(x, 'cold'); f = soft(view(x, 1.2, .5, .5)); f[PY:PY + PH] = f[PY:PY + PH] * (1 - ME) + view(x, 1.0 + .07 * p, .55, .5, W, PH) * ME; return f
def T(txt, path, size, col, y, t_in, t_out, track=0, fi=.35, fo=.3, cx=540): return dict(ti=text_img(txt, path, size, col, track, shadow=.95, blur=16), cx=cx, y=y, a=t_in, b=t_out, fi=fi, fo=fo)
def lab(x, y, a, b, c=GOLD): return T(x, F_INTB, 32, c, y, a, b, 14)
def yr(x, a, b): return T(x, F_INTB, 30, IVORY, 1236, v(a), v(b), 10, .2, .15, 540)
RED = (236, 84, 64)
TT = [T('Fəhlələrə niyə', F_PLAYI, 92, IVORY, 756, -1, v(2.8), 0, .01, .2), T('SÜD VERİRDİLƏR?', F_PLAYB, 102, GOLD, 876, -1, v(2.8), 0, .01, .2), lab('REAL ARXİV · 1995', 250, -1, v(2.8), IVORY),
 lab('REAL PEYK GÖRÜNTÜSÜ', 268, v(6.3), v(8.9), IVORY), T('30 km', F_PLAYB, 190, GOLD, 306, v(7.0), v(8.9), fi=.2),
 T('1949', F_PLAYB, 220, IVORY, 262, v(9.3), v(12.2), fi=.25), yr('ARXİV · 1957', 9.1, 12.25), yr('ARXİV · 1972', 12.35, 13.65), yr('ARXİV · 1959', 13.75, 15.2), yr('ARXİV · 1971', 15.3, 17.0), yr('ARXİV · 1979', 17.1, 20.3), yr('ARXİV · 1960-CI İLLƏR', 20.4, 21.75),
 T('cənnət', F_PLAYI, 190, GOLD, 268, v(20.54), v(21.72), fi=.25),
 T('30+', F_PLAYB, 230, IVORY, 248, v(22.7), v(25.2), fi=.2), lab('ZAVOD', 540, v(23.75), v(25.2)), yr('ARXİV · 1995', 21.9, 25.2),
 T('Alüminium', F_PLAYB, 150, IVORY, 290, v(25.4), v(26.22), fi=.1, fo=.1), T('Xlor', F_PLAYB, 170, IVORY, 280, v(26.33), v(27.02), fi=.1, fo=.1), T('Pestisidlər', F_PLAYB, 150, IVORY, 290, v(27.14), v(28.15), fi=.1, fo=.1),
 lab('HƏR İL · TON', 262, v(29.6), v(32.9)), yr('ARXİV · 1995', 28.3, 32.9),
 lab('REAL PEYK GÖRÜNTÜSÜ', 1236, v(33.5), v(39.0), IVORY), lab('OLMALI İDİ', 268, v(34.55), v(37.1)), T('12 km', F_PLAYB, 220, GOLD, 300, v(34.55), v(37.1), fi=.2), lab('QOYDULAR', 268, v(37.45), v(39.05), IVORY), T('1 km', F_PLAYB, 250, RED, 296, v(37.45), v(39.05), fi=.12),
 T('20 km', F_PLAYB, 210, IVORY, 262, v(39.85), v(41.0), fi=.2), T('ölü zona', F_PLAYI, 190, GOLD, 276, v(41.15), v(42.55), fi=.2),
 lab('ÖLKƏ ORTASINDAN ÇOX', 268, v(43.0), v(46.95), IVORY), T('50%-dək', F_PLAYB, 200, RED, 312, v(45.2), v(46.95), fi=.2), yr('ARXİV · 1995', 42.9, 46.9), yr('ARXİV · 1980', 47.15, 49.8), yr('ARXİV · 1995', 50.3, 51.9),
 T('2007', F_PLAYB, 230, IVORY, 252, v(55.2), v(57.3), fi=.2), lab('DÜNYANIN ƏN ÇİRKLİ', 262, v(57.5), v(60.25), IVORY), T('10 yeri', F_PLAYB, 200, RED, 300, v(58.4), v(60.25), fi=.15), yr('ARXİV · 1995', 55.2, 60.2),
 T('1995', F_PLAYB, 210, IVORY, 258, v(60.5), v(61.3), fi=.2, fo=.05), T('2026', F_PLAYB, 210, GOLD, 258, v(61.3), v(62.35), fi=.05, fo=.15), yr('ARXİV · 1995', 62.6, 67.7),
 T('100 ton', F_PLAYB, 190, IVORY, 262, v(65.9), v(67.75), fi=.2), lab('CİVƏ', 500, v(66.7), v(67.75)), yr('ARXİV · 1979', 71.7, 74.3), yr('2026', 68.0, 71.4)]
NUM = {n: text_img(f'{n} 000+' if n else '0', F_PLAYB, 190, IVORY, 0, shadow=.95, blur=16) for n in range(0, 71, 2)}
FIN = [(text_img(w, F_PLAYI, s, c, shadow=0), V(a)) for w, s, c, a in (('çox vaxt', 84, IVORY, 76.69), ('kadr', 108, GOLD, 77.26), ('xaricində', 108, GOLD, 77.68), ('qalır.', 108, GOLD, 78.26))]
lg = np.asarray(Image.open('src/logo.png').convert('RGBA'), np.float32)[402 - 14:558 + 14, 126 - 14:833 + 14] / 255.
def logo_img(wd):
    r = cv2.resize(lg, (wd, int(lg.shape[0] * wd / lg.shape[1])), interpolation=cv2.INTER_AREA); a = r[..., 3]; return dict(a=np.pad(a, 40), sh=np.pad(np.clip(cv2.GaussianBlur(a, (0, 0), wd / 40.) * 1.5, 0, 1) * .55, 40), col=np.array([1, 1, 1], np.float32) * .98, w=wd, h=r.shape[0], pad=40)
LOGO_S = logo_img(264); LOGO_B = logo_img(700); ENDT = V(76.62); LOGO_IN = V(78.74) + 1.15
HITS = [(V(61.3), .25), (V(4.5), .30), (V(25.42), .12), (V(26.35), .12), (V(27.16), .12), (V(37.25), .16), (V(55.0), .2), (V(67.85), .2)]
DARK = (V(54.86), V(55.0))
def render(t):
    act = [s for s in SH if s['t0'] <= t < s['t1'] and s['l'] != 'grave']; cur = act[-1] if act else None
    if SIL[0] <= t < SIL[1]: fr = stone(t); k = min((t - SIL[0]) / .25, (SIL[1] - t) / .25, 1); fr = fr * max(k, 0); cv = .5
    elif cur is None: fr = np.zeros((H, W, 3), np.float32); cv = 0
    else:
        fr = shot(cur, t); d = t - cur['t0']; cv = .5; i = SH.index(cur)
        if cur['tr'] and d < cur['tr'] and i and SH[i - 1]['l'] != 'grave': k = ease(d / cur['tr']); fr = fr * k + shot(SH[i - 1], t) * (1 - k)
        if V(52.3) < t < V(55.0): fr = fr * ease((t - SIL[1]) / .4) * (1 - ease((t - V(54.75) - .0) / .5))
        for h0, a in HITS:
            if h0 <= t < h0 + .3: fr = fr + (1 - fr) * a * (1 - (t - h0) / .3) ** 2
    fr = fr * (1 - cv * VIG)[..., None] + DITHER; fr = fr * (1 - BOT); ta = 0.
    for x in TT:
        if x['a'] <= t < x['b'] and x['y'] < 700: ta = max(ta, ease((t - x['a']) / .4) * (1 - ease((t - x['b'] + .3) / .3)))
    fr = fr * (1 - TOP * (.30 + .45 * ta))
    if t < V(2.8): fr = fr * (1 - .62 * np.exp(-((YY - 905) / 190) ** 4) * (1 - ease((t - V(2.6)) / .2)))[..., None]
    fr = np.ascontiguousarray(np.clip(fr, 0, 1), np.float32)
    if V(29.6) <= t < V(32.9): q = NUM[2 * round(35 * eout((t - V(29.6)) / .9))]; blit(fr, q, 540 - q['w'] / 2, 300, min((V(32.9) - t) / .2, 1))
    for x in TT:
        if x['a'] <= t < x['b']: a = eout((t - x['a']) / x['fi']); o = 1 - ease((t - x['b'] + x['fo']) / x['fo']); blit(fr, x['ti'], x['cx'] - x['ti']['w'] / 2, x['y'] + (1 - a) * 14, a * o)
    if t < ENDT: draw_subs(fr, t); blit(fr, LOGO_S, (W - 264) / 2, 148, .92 * (1 - ease((t - ENDT + .5) / .4)))
    if t >= ENDT - .1:
        out = 1 - ease((t - (LOGO_IN - .75)) / .6); sp = 30; tw = sum(f[0]['w'] for f in FIN[1:]) + 2 * sp; x = (W - tw) / 2; a = ease((t - FIN[0][1] + .05) / .45); blit(fr, FIN[0][0], 540 - FIN[0][0]['w'] / 2, 770 + (1 - a) * 10, a * out)
        for ti, w0 in FIN[1:]: a = ease((t - w0 + .06) / .5); blit(fr, ti, x, 890 + (1 - a) * 10, a * out); x += ti['w'] + sp
    if t >= LOGO_IN:
        o = 1 - ease((t - (DUR - .8)) / .75); a = ease((t - LOGO_IN) / 1.0) * o; ly = (H - LOGO_B['h']) / 2 - 10; blit(fr, LOGO_B, (W - 700) / 2, ly, a); y0 = int(ly + LOGO_B['h'] + 34); hw = int(150 * ease((t - LOGO_IN - .6) / 1.0))
        if hw: fr[y0:y0 + 2, 540 - hw:540 + hw] = GOLDF * .8 * o
    return np.clip(fr, 0, 1)
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        ts = [float(x) for x in sys.argv[2].split(',')]; im = Image.new('RGB', (len(ts) * 240, 427))
        for i, t in enumerate(ts): im.paste(Image.fromarray((render(t) * 255).astype(np.uint8)).resize((240, 427), Image.LANCZOS), (i * 240, 0))
        im.save(sys.argv[3], quality=92)
    else:
        a, b = int(sys.argv[2]), int(sys.argv[3]); ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '1', '-crf', '14', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', sys.argv[1]], stdin=subprocess.PIPE)
        for i in range(a, b): ff.stdin.write((render(i / 24) * 255 + .5).astype(np.uint8).tobytes())
        ff.stdin.close(); ff.wait(); print('done', sys.argv[1])
