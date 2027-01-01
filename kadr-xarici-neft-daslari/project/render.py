"""Neft Dasları, Kadr Xarici. 24 fps. Usage: render.py OUT F0 F1 | render.py still t1,t2.. out.jpg"""
import sys, subprocess, math, cv2, numpy as np
from text import *
cv2.setNumThreads(1)
def lum(x): return x[..., 0] * .2126 + x[..., 1] * .7152 + x[..., 2] * .0722
class Clip:
    def __init__(s, p): s.cap = cv2.VideoCapture(p); s.n = int(s.cap.get(7)); s.i = -1; s.buf = {}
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
CL = {n: Clip(f'src/c{n}.mp4') for n in range(1, 11)}
def raw(c, sec):
    q = max(sec, 0) * 24; i = int(q + 1e-6); f = q - i; x = CL[c].get(i).astype(np.float32)
    if f > .04: x = x * (1 - f) + CL[c].get(i + 1).astype(np.float32) * f
    return x / 255.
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
    if m == 'past': y = l + (x - l) * .82; y = y * (np.array([.94, 1.0, 1.03]) * (1 - l) + np.array([1.05, 1.0, .91]) * l)
    elif m == 'warm': y = (l + (x - l) * .95) * np.array([1.02, 1.0, .96])
    elif m == 'sea': y = (l + (x - l) * .88) * np.array([.90, 1.0, 1.02])
    elif m == 'storm': y = (l + (x - l) * .85) * .97
    elif m == 'grief': y = l * np.array([.86, .98, 1.05]) * .62
    else: y = l + (x - l) * .93
    y = np.clip(y, 0, 1); return (y + .38 * (y * y * (3 - 2 * y) - y)).astype(np.float32)
# ---- real Sentinel-2 imagery: Baku -> Neft Dasları in one flight
def my(la): return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(la) / 2)))
def sgr(c, k): 
    g = np.clip((c - np.array([.018, .032, .042], np.float32)) * k, 0, 1) ** .78; l = lum(g)[..., None]; w = np.clip((l - .16) / .12, 0, 1)
    g = g * w + (1 - w) * (l + (g - l) * .45) * np.array([.75, .98, 1.1], np.float32)
    return (g * (.40 + .60 * w) + np.array([.018, .062, .085], np.float32) * (1 - w) + (l + (g - l) * .9) * 0).astype(np.float32)
_s = {}
def sat_img(n):
    if n not in _s:
        if n == 'mos': a = np.load('sat/mos.npy').astype(np.float32) / 65535; _s[n] = (sgr(a, 2.5), 49.70, (my(39.90) + my(40.68)) / 2, 1.44)
        else: a = cv2.imread('sat/nc.png')[..., 2::-1].astype(np.float32) / 255; _s[n] = (sgr(a, 2.9), 50.853 - .0375, my(40.243), .075)
    return _s[n]
def sview(n, lon, la, w):
    a, x0, yc, ww = sat_img(n); h, wd = a.shape[:2]; s = wd / ww; k = W / (w * s); px = (lon - x0) * s; py = h / 2 - (my(la) - yc) * s
    return cv2.warpAffine(a, np.float32([[k, 0, W / 2 - px * k], [0, k, H / 2 - py * k]]), (W, H), flags=cv2.INTER_AREA if k < .7 else cv2.INTER_CUBIC, borderValue=(.018, .062, .085)).clip(0, 1)
def flight(t):
    u = ease((t - .15) / 3.35); lon = 49.90 + (50.842 - 49.90) * ease((t - .35) / 2.7); la = 40.33 + (40.247 - 40.33) * ease((t - .35) / 2.7)
    w = .30 * (1 - u) + .066 * u + .30 * math.sin(math.pi * min(max((t - .1) / 3.1, 0), 1)) ** 2; w *= 1 - .05 * max(0, t - 3.4); f = sview('mos', lon, la, w); b = ease((.34 - w) / .12) * (t > 1.8)
    if b > 0: q = near(lon, la, w) * b; f = f * (1 - q) + sview('nc', lon, la, w) * q
    return f.astype(np.float32)
def near(lon, la, w):
    x = (XX / W - .5) * w + lon; y = my(la) - (YY / H - .5) * w * H / W; d = np.maximum(np.abs(x - 50.853) / .0375, np.abs(y - my(40.243)) / (.0375 * 16 / 9)); q = np.clip((.985 - d) / .30, 0, 1); return (q * q * (3 - 2 * q))[..., None]
def glow(f, t, k):                                    # lights of the living town: only the bright pixels of the photograph
    m = np.clip(lum(f) - .30, 0, 1)[..., None]; m[:] = m * (1 + 0 * k); g = cv2.GaussianBlur(m[..., 0], (0, 0), 5)[..., None] * 1.6 + cv2.GaussianBlur(m[..., 0], (0, 0), 22)[..., None] * 2.2
    return f * (1 - .45 * k) + (g * np.array([1, .72, .36]) + m * 1.2 * np.array([1, .86, .6])) * k
def S(t0, t1, c, src, m='past', z=(1, 1.05), a=(.5, .5, .5, .5), sp=1., tr=0, dim=0.): return dict(t0=t0, t1=t1, c=c, src=src, m=m, z=z, a=a, sp=sp, tr=tr, dim=dim)
CUTB = V(56.02); DARK = V(56.5)                       # the lamp goes out / the count begins
SH = [S(0, 4.62, 'fly', 0), S(4.62, V(7.2), 1, 1.0, 'sea', (1.0, 1.10), (.5, .5, .42, .46), tr=.35, sp=1.5),
 S(V(7.2), V(9.66), 2, 0, z=(1.0, 1.04)), S(V(9.66), V(12.98), 2, 4.2, z=(1.5, 1.66), a=(.52, .36, .60, .34)),
 S(V(12.98), V(15.55), 3, 1.0, z=(1.0, 1.05)), S(V(15.55), V(17.78), 3, 7.0, z=(1.75, 1.95), a=(.5, .33, .5, .36)),
 S(V(17.78), V(20.65), 4, 0, z=(1.0, 1.05)), S(V(20.65), V(23.92), 4, 3.6, z=(1.35, 1.5), a=(.5, .36, .48, .40)),
 S(V(23.92), V(27.62), 5, 0, z=(1.0, 1.06), sp=.95), S(V(27.62), V(29.78), 5, 3.4, z=(2.1, 2.3), a=(.45, .5, .45, .52)),
 S(V(29.78), V(31.66), 6, .25, z=(1.06, 1.0), sp=1.1), 
 S(V(31.66), V(34.58), 7, 0, 'warm', (1.0, 1.06)), S(V(34.58), V(36.6), 'roads', 0), S(V(36.6), V(38.3), 7, 3.2, 'warm', (1.9, 2.05), (.80, .34, .80, .33)),
 S(V(38.3), V(39.5), 7, 5.0, 'warm', (2.0, 2.1), (.18, .34, .2, .34)), S(V(39.5), V(41.2), 7, 6.0, 'warm', (1.0, 1.05)),
 S(V(41.2), V(44.1), 4, 1.0, 'storm', (1.9, 2.3), (.55, .80, .5, .78), sp=.62, tr=.25, dim=.45),
 S(V(44.1), V(46.5), 8, 0, 'storm', (1.0, 1.04)), S(V(46.5), V(49.5), 8, 5.0, 'storm', (1.3, 1.45), (.45, .42, .45, .40)),
 S(V(49.5), V(52.02), 8, 1.1, 'storm', (1.45, 1.6), (.5, .30, .5, .32)), S(V(52.02), V(54.1), 8, 3.3, 'storm', (1.15, 1.3), (.45, .6, .45, .62)),
 S(V(54.1), CUTB + .9, 8, 5.9, 'storm', (1.9, 2.5), (.54, .36, .55, .31), sp=.75), S(DARK - .15, V(59.38), 'lights', 0),
 S(V(59.38), V(62.9), 5, 0, 'grief', (1.5, 1.7), (.9, .36, .9, .34), sp=.22, tr=.6), S(V(62.9), V(65.44), 6, 1.6, 'grief', (1.0, 1.1), sp=.5, tr=.4),
 S(V(65.44), V(69.18), 9, 1.0, 'now', (1.0, 1.05), tr=.5), S(V(69.18), V(73.1), 'live', 0, tr=.4),
 S(V(73.1), V(75.97), 10, 0, 'now', (1.5, 1.35), (.5, .80, .5, .74), sp=.7, tr=.3), S(V(75.97), V(81.05), 10, 2.3, 'now', (1.0, 1.05), sp=1.05),
 S(V(81.05), V(83.68), 7, 1.2, 'warm', (1.12, 1.05), (.5, .4, .5, .45)), S(V(83.68), V(86.12), 'print', 0)]
_g = np.random.default_rng(5); ORD = _g.permutation(21); LP = [(W / 2 + (i % 7 - 3) * 122 + _g.uniform(-16, 16), 800 + (i // 7) * 150 + _g.uniform(-22, 22)) for i in range(21)]
def lights(t):                                        # twenty-one lamps on the water, each goes out
    f = grade(view(raw(4, 3.0 + (t - DARK) * .4), 2.2, .5, .97), 'grief') * .16 * ease((t - DARK + .1) / 1.0); g = np.zeros((H // 4, W // 4), np.float32); gx, gy = XX[::4, ::4], YY[::4, ::4]
    for j, i in enumerate(ORD):
        x, y = LP[i]; on = ease((t - DARK + .1 - .018 * j) / .25) * (1 - ease((t - (V(57.3) + j * .078)) / .22)); on *= 1 + .12 * math.sin(t * 9 + i); y += 5 * math.sin(t * 1.3 + i)
        if on > .01: g += on * (np.exp(-((gx - x) ** 2 + (gy - y) ** 2) / 60.) + .20 * np.exp(-((gx - x) / 7) ** 2 - ((gy - y - 46) / 34) ** 2))
    b = g * 1.0 + cv2.GaussianBlur(g, (0, 0), 3) * 2.2 + cv2.GaussianBlur(g, (0, 0), 11) * 3.5; return f + cv2.resize(b, (W, H), interpolation=cv2.INTER_CUBIC)[..., None] * np.array([1, .74, .40], np.float32)
def roads(t, s):
    p = (t - s['t0']) / (s['t1'] - s['t0']); f = sview('nc', 50.846 + .004 * p, 40.245 - .002 * p, .060 - .006 * p); r = ease(p * 1.3); d = np.hypot(XX - W * .33, YY - H * .42); return glow(f, t, np.clip((r * 1500 - d) / 250, 0, 1)[..., None]) * (1.0)
def live(t, s): p = (t - s['t0']) / (s['t1'] - s['t0']); return glow(sview('nc', 50.840 + .005 * p, 40.2475 - .004 * p, .036 + .026 * p), t, ease((t - s['t0'] - .2) / 1.3))
def pr(t):
    s0 = V(83.68); k = ease((t - s0) / .9); o = ease((t - (V(86.12) - .75)) / .75); im = grade(view(raw(3, .6 + (t - s0) * .35), 1.0, .5, .5), 'past'); b = int(34 * k)
    if b: im = im.copy(); im[:b] = im[-b * 3:] = .90, .87, .80; im[:, :b] = im[:, -b:] = .90, .87, .80
    sc = 1 - .30 * k - .05 * o; an = math.radians(-3.2 * k - 7 * o); cx, cy = W / 2 + o * 1250, H * (.5 - .045 * k) + o * 120; c_, s_ = math.cos(an) * sc, math.sin(an) * sc
    M = np.float32([[c_, -s_, cx - c_ * W / 2 + s_ * H / 2], [s_, c_, cy - s_ * W / 2 - c_ * H / 2]]); m = cv2.warpAffine(np.ones((H, W), np.float32), M, (W, H), flags=cv2.INTER_LINEAR); sh = cv2.resize(cv2.GaussianBlur(cv2.resize(m, (W // 4, H // 4)), (0, 0), 9), (W, H))
    bg = np.array([.022, .026, .030], np.float32) * (1 - .5 * sh[..., None]); return bg * (1 - m[..., None]) + cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR) * (1 - .12 * k)
def shot(s, t):
    p = min(max((t - s['t0']) / (s['t1'] - s['t0']), 0), 1.1); c = s['c']
    if c == 'fly': return flight(t)
    if c == 'lights': return lights(t)
    if c == 'roads': return roads(t, s)
    if c == 'live': return live(t, s)
    if c == 'print': return pr(t)
    z = s['z'][0] + (s['z'][1] - s['z'][0]) * p; a = s['a']; f = grade(view(raw(c, s['src'] + (t - s['t0']) * s['sp']), z, a[0] + (a[2] - a[0]) * p, a[1] + (a[3] - a[1]) * p), s['m'])
    return f * (1 - s['dim'])
def T(txt, path, size, col, y, t_in, t_out, track=0, fi=.35, fo=.3, cx=540): return dict(ti=text_img(txt, path, size, col, track, shadow=.9, blur=14), cx=cx, y=y, a=t_in, b=t_out, fi=fi, fo=fo)
def lab(x, y, a, b, c=GOLD): return T(x, F_INTB, 32, c, y, a, b, 14)
TT = [T('NEFT DAŞLARI', F_INTB, 32, GOLD, 262, -1, 4.45, 14, .01, .2), T('Bu şəhərin altında', F_PLAYI, 88, IVORY, 300, -1, 4.45, 0, .01, .2), T('NƏ YATIR?', F_PLAYB, 158, GOLD, 394, -1, 4.45, 0, .01, .2),
 T('1949', F_PLAYB, 230, IVORY, 270, V(7.5), V(9.5), fi=.25), 
 lab('MƏŞHUR TANKER', 292, V(18.7), V(20.55)), T('Zoroastr', F_PLAYI, 170, GOLD, 330, V(18.64), V(20.55)),
 lab('QAZMA USTASI', 282, V(24.6), V(27.5)), T('Mixail', F_PLAYI, 120, IVORY, 318, V(24.58), V(27.5)), T('Kaveroçkin', F_PLAYI, 150, GOLD, 430, V(25.22), V(27.5)),
 lab('İLK NEFT', 282, V(29.9), V(31.5)), T('7 noyabr 1949', F_PLAYB, 112, IVORY, 326, V(29.84), V(31.5), fi=.15),
 lab('REAL PEYK GÖRÜNTÜSÜ', 282, V(34.7), V(36.45)),
 T('1957', F_PLAYB, 250, IVORY, 262, V(44.5), V(46.4), fi=.2), lab('20–21 NOYABR GECƏSİ', 292, V(46.7), V(49.35), IVORY),
 lab('KÜLƏK · METR/SANİYƏ', 282, V(49.6), V(51.95)), lab('DALĞA · METR', 282, V(52.2), V(54.05)),
 lab('İLK NEFTİ TAPAN ADAM', 318, V(63.1), V(65.3), IVORY), lab('İLK QUYUDAN', 292, V(60.5), V(62.75), IVORY), T('8 il sonra', F_PLAYI, 140, IVORY, 330, V(60.5), V(62.75), fi=.6),
 lab('BU GÜN · REAL PEYK GÖRÜNTÜSÜ', 282, V(69.5), V(72.95)), lab('HƏR İL 21 NOYABRDA', 292, V(76.3), V(80.9)), T('21 gül dəstəsi', F_PLAYI, 128, IVORY, 336, V(78.3), V(80.9))]
NUM = {n: text_img(str(n), F_PLAYB, 270, IVORY, 0, shadow=.9, blur=14) for n in range(0, 45)}; SHIP = {n: text_img(str(n), F_PLAYB, 250, IVORY, 0, shadow=.9, blur=14) for n in range(1, 8)}; SHL = text_img('GƏMİ', F_INTB, 46, GOLD, 20, shadow=.9, blur=14)
def count(t): 
    if V(49.9) <= t < V(51.95): return NUM[round(44 * eout((t - V(49.9)) / .95))], 318, min((V(51.95) - t) / .2, 1)
    if V(52.3) <= t < V(54.05): return NUM[round(13 * eout((t - V(52.3)) / .6))], 318, min((V(54.05) - t) / .2, 1)
    if V(15.62) <= t < V(17.65): return SHIP[min(1 + int(max(0, t - V(15.75)) / .15), 7)], 270, min((V(17.65) - t) / .2, 1)
FIN = [(text_img(w, F_PLAYI, s, c, shadow=0), V(a)) for w, s, c, a in (('Onun hekayəsi' if 0 else 'çox vaxt', 84, IVORY, 86.18), ('kadr', 108, GOLD, 86.78), ('xaricində', 108, GOLD, 87.3), ('qalır.', 108, GOLD, 87.88))]
lg = np.asarray(Image.open('src/logo.png').convert('RGBA'), np.float32)[402 - 14:558 + 14, 126 - 14:833 + 14] / 255.
def logo_img(wd):
    r = cv2.resize(lg, (wd, int(lg.shape[0] * wd / lg.shape[1])), interpolation=cv2.INTER_AREA); a = r[..., 3]; return dict(a=np.pad(a, 40), sh=np.pad(np.clip(cv2.GaussianBlur(a, (0, 0), wd / 40.) * 1.5, 0, 1) * .55, 40), col=np.array([1, 1, 1], np.float32) * .98, w=wd, h=r.shape[0], pad=40)
LOGO_S = logo_img(264); LOGO_B = logo_img(700); ENDT = V(86.12); LOGO_IN = V(88.5) + 1.25
HITS = [(4.62, .30), (V(29.84), .28), (V(44.3), .22), (V(49.58), .12), (V(52.11), .12)]
def render(t):
    act = [s for s in SH if s['t0'] <= t < s['t1']]; cur = act[-1] if act else None
    if cur is None: fr = np.zeros((H, W, 3), np.float32)
    else:
        if t >= CUTB and t < DARK - .15: fr = np.zeros((H, W, 3), np.float32); k = max(0, 1 - (t - CUTB) / .5); fr += (np.exp(-((XX - 540) / 26) ** 2 - ((YY - 900) / 26) ** 2) * k ** 2 * .9)[..., None] * np.array([1, .6, .25], np.float32)     # the lamp dies
        else: fr = shot(cur, t)
        d = t - cur['t0']
        if cur['tr'] and d < cur['tr'] and cur is not SH[0]: k = ease(d / cur['tr']); fr = fr * k + shot(SH[SH.index(cur) - 1], t) * (1 - k)
        if cur['c'] == 'fly' and t > 4.25: k = ease((t - 4.25) / .37); fr = fr * (1 - k) + np.array([.02, .12, .12], np.float32) * k
        for h0, a in HITS:
            if h0 <= t < h0 + .3: fr = fr + (1 - fr) * a * (1 - (t - h0) / .3) ** 2
        v = .30 if cur['c'] in ('print', 'lights') else .5; fr = fr * (1 - v * VIG)[..., None] + DITHER; fr = fr * (1 - BOT * 1.05); ta = 0.
        for x in TT:
            if x['a'] <= t < x['b']: ta = max(ta, ease((t - x['a']) / .4) * (1 - ease((t - x['b'] + .3) / .3)))
        fr = fr * (1 - TOP * (.34 + .38 * ta))
    fr = np.ascontiguousarray(np.clip(fr, 0, 1), np.float32)
    for x in TT:
        if x['a'] <= t < x['b']: a = eout((t - x['a']) / x['fi']); o = 1 - ease((t - x['b'] + x['fo']) / x['fo']); blit(fr, x['ti'], x['cx'] - x['ti']['w'] / 2, x['y'] + (1 - a) * 14, a * o)
    c = count(t)
    if c: blit(fr, c[0], 540 - c[0]['w'] / 2, c[1], max(c[2], 0)); 
    if V(15.62) <= t < V(17.65): blit(fr, SHL, 540 - SHL['w'] / 2, 612, min((V(17.65) - t) / .2, 1))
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
