"""Səadət sarayı, Kadr Xarici. 24 fps, warm gold for the love story, cold and red after 1920. Usage: render.py OUT F0 F1 | render.py still t1,t2.. out.jpg"""
import sys, subprocess, math, cv2, numpy as np
from text import *
cv2.setNumThreads(1)
def lum(x): return x[..., 0] * .2126 + x[..., 1] * .7152 + x[..., 2] * .0722
class Clip:
    def __init__(s, p): s.cap = cv2.VideoCapture(p); s.n = int(s.cap.get(7)); s.i = -1; s.buf = {}; s.fps = s.cap.get(5); assert s.n > 0, p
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
D = 'lo/'
SRC = dict(ex=(D + 'TLQQE_v07nA', None), nw=(D + 'OzfaVwjueMk', (4, 10, 648, 470)), rs=(D + '43n9SSF0NSU', (8, 8, -8, -8)), ni=(D + 'Ev5crEb2BQw', None), fc=(D + '7R7OMsZn2dg', None), mu=(D + 'lCHxFQqCmpU', None),
 pc=(D + '7I_LBc6OyNo', (560, 74, 1280, 715)), pm=(D + '7I_LBc6OyNo', (20, 4, 620, 715)), pl=(D + '7I_LBc6OyNo', (60, 40, 620, 715)), pk=(D + '7I_LBc6OyNo', (8, 4, 560, 474)), oil=(D + 'kff0tPqhaPk', (14, 14, 946, 706)), oi2=(D + '7kIKFTwH8KE', (8, 8, 472, 352)), ve=(D + 'rZyNe4CwTrU', (30, 20, 556, 462)),
 ul=(D + '_UL6Z77CSMM', None), a1=('src/ai1', None), a2=('src/ai2', None), a3=('src/ai3', None), a4=('src/ai4', None))
CL = {k: Clip(v[0] + '.mp4') for k, v in SRC.items()}
def raw(c, sec):
    x = CL[c].get(int(max(sec, 0) * CL[c].fps + 1e-6)); b = SRC[c][1]
    if b: x = x[b[1]:b[3], b[0]:b[2]]
    if x.shape[0] < 700: x = cv2.bilateralFilter(x, 5, 14, 2.2)
    return x.astype(np.float32) / 255.
def view(x, z, cx, cy, w=W, h=H):
    sh, sw = x.shape[:2]; sc = max(w / sw, h / sh) * z; hw, hh = w / sc / 2, h / sc / 2; px = min(max(cx * sw, hw), sw - hw); py = min(max(cy * sh, hh), sh - hh)
    y = cv2.warpAffine(x, np.float32([[sc, 0, w / 2 - px * sc], [0, sc, h / 2 - py * sc]]), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return np.clip(y + .35 * (y - cv2.GaussianBlur(y, (0, 0), 1.6)), 0, 1)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32); YS, XS = YY[::8, ::8], XX[::8, ::8]
BOT = (np.clip((YY - 1080) / 620, 0, 1) ** 1.3 * .66)[..., None]; TOP = (np.clip((620 - YY) / 620, 0, 1) ** 1.3)[..., None]
DITHER = ((np.random.default_rng(7).random((H, W, 1)) - .5) / 255.).astype(np.float32); REDF = np.array(RED, np.float32) / 255.
def grade(x, m):
    l = lum(x)[..., None]
    if m == 'bw': y = l * (np.array([.86, .96, 1.03]) * (1 - l) + np.array([1.03, 1.0, .94]) * l) * .95
    elif m == 'sep': y = l * (np.array([1.02, .90, .74]) * (1 - l) + np.array([1.08, 1.0, .86]) * l) * .97
    elif m == 'warm': y = (l + (x - l) * .78) * np.array([1.04, .99, .90]) * .96
    elif m == 'cold': y = (l + (x - l) * .30) * np.array([.72, .90, 1.05]) * .80
    elif m == 'dusk': y = np.clip(l * .9 + (x - l) * .25, 0, 1) ** 1.5 * np.array([.70, .90, 1.10]) * .95
    else: y = (l + (x - l) * .88) * 1.14
    y = np.clip(y, 0, 1); return (y + .40 * (y * y * (3 - 2 * y) - y)).astype(np.float32)
rg = np.random.default_rng(5); _n = np.interp(np.arange(0, DUR + 2, 1 / 24), np.arange(0, DUR + 3, .11), rg.normal(0, 1, len(np.arange(0, DUR + 3, .11))))
def flick(t): return 1 + .018 * _n[int(t * 24)]
def torch(t, cx=.5, cy=.44, r=1.0, lo=.10):
    x0 = W * (cx); y0 = H * (cy); d = np.sqrt(((XS - x0) / (W * .66 * r)) ** 2 + ((YS - y0) / (H * .44 * r)) ** 2); k = np.clip(1.12 - d, 0, 1); k = k * k * (3 - 2 * k)
    return cv2.resize((lo + (1 - lo) * k).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * max(flick(t), .6)
PH, PY = 1150, 226
ME = np.clip(np.minimum(np.arange(PH) / 150., (PH - 1 - np.arange(PH)) / 190.), 0, 1); ME = (ME * ME * (3 - 2 * ME))[:, None, None].astype(np.float32)
def soft(x, k=.20): q = cv2.GaussianBlur(cv2.resize(x, (135, 240), interpolation=cv2.INTER_AREA), (0, 0), 7); return cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC) * k
def panel(c, t, z, cx, cy, m):
    x = grade(raw(c, t), m); y = view(x, z, cx, cy, W, PH); f = soft(view(x, 1.2, .5, .5)); f[PY:PY + PH] = f[PY:PY + PH] * (1 - ME) + y * ME; return f
v = V
def S(a, b, l, c='', src=0, m='bw', z=(1., 1.06), a_=(.5, .5), a2=None, sp=1., tr=0, r=1.55, lo=.42, lit=1.08): return dict(t0=a, t1=b, l=l, c=c, src=src, m=m, z=z, a=a_, a2=a2 or a_, sp=sp, tr=tr, r=r, lo=lo, lit=lit)
SH = [S(0, v(1.7), 'P', 'fc', 8.2, 'warm', (1.0, 1.10), (.5, .5), sp=-1.5), S(v(1.7), v(3.55), 'P', 'ni', 283.6, 'warm', (1.45, 1.55), (.56, .78)),
 S(v(3.55), v(4.95), 'P', 'ex', 30.2, 'warm', (1.0, 1.12), (.5, .5), sp=1.9), S(v(4.95), v(6.97), 'F', 'a2', 2.0, 'ai', (1.0, 1.16), (.5, .5), (.62, .6), sp=1.1, lo=.75, lit=1.75),
 S(v(7.3), v(8.1), 'P', 'mu', 19.3, 'warm', (1.05, 1.15), (.57, .5)), S(v(8.1), v(9.9), 'P', 'pm', 23.5, 'sep', (1.0, 1.14), (.45, .38), sp=0),
 S(v(9.9), v(11.65), 'P', 'ul', 357.5, 'sep', (1.0, 1.12), (.35, .6), (.5, .6)), S(v(11.65), v(14.1), 'P', 'rs', 216.0, 'sep', (1.0, 1.12), (.55, .55), sp=1.0),
 S(v(14.1), v(15.66), 'P', 'oil', 5.0, 'bw', (1.0, 1.10), (.3, .5), sp=1.3), S(v(15.66), v(17.1), 'P', 'oi2', 14, 'bw', (1.0, 1.12), (.5, .6), sp=1.4), S(v(17.1), v(18.4), 'P', 'oil', 32, 'bw', (1.25, 1.5), (.25, .4), (.25, .5), sp=1.3), S(v(18.4), v(20.15), 'P', 'mu', 19.55, 'warm', (1.35, 1.6), (.57, .36), sp=.55),
 S(v(20.15), v(22.0), 'P', 've', 5.0, 'sep', (1.0, 1.08), (.4, .5), tr=.35), S(v(22.0), v(23.3), 'P', 'pl', 35.5, 'sep', (1.0, 1.14), (.45, .3), sp=0), S(v(23.3), v(25.25), 'P', 've', 11.0, 'sep', (1.0, 1.10), (.35, .5)),
 S(v(25.25), v(27.95), 'P', 'pl', 35.5, 'sep', (1.35, 1.75), (.42, .26), sp=0), S(v(27.95), v(29.65), 'P', 'pm', 23.5, 'sep', (1.35, 1.8), (.48, .32), sp=0),
 S(v(29.65), v(31.5), 'P', 'pc', 11.5, 'sep', (1.0, 1.10), (.55, .5), sp=0, tr=.3), S(v(31.5), v(33.25), 'P', 'fc', 8.4, 'warm', (1.0, 1.10), (.52, .45), tr=.55), S(v(33.25), v(34.65), 'P', 'ex', 82.0, 'warm', (1.0, 1.08), (.5, .5), sp=2.2),
 S(v(34.65), v(37.1), 'P', 'fc', .2, 'dusk', (1.02, 1.16), (.5, .4), sp=.9, lit=1.25), S(v(37.45), v(39.6), 'F', 'a3', .1, 'ai', (1.0, 1.05), (.5, .5), sp=.95), S(v(39.6), v(41.35), 'F', 'a3', 2.5, 'ai', (1.15, 1.35), (.62, .35), sp=.95), S(v(41.35), v(42.1), 'F', 'a3', 7.2, 'ai', (1.1, 1.9), (.5, .5), (.3, .9), sp=.9),
 S(v(42.45), v(44.6), 'P', 'ex', 454.6, 'cold', (1.0, 1.10), (.5, .5), sp=.8, tr=.5, lit=1.2), S(v(44.6), v(47.15), 'P', 'ex', 364.2, 'cold', (1.0, 1.14), (.5, .5), sp=.6, lit=1.15),
 S(v(47.15), v(49.1), 'P', 'mu', 20.95, 'warm', (1.1, 1.3), (.53, .42), sp=.55, tr=.4), S(v(49.1), v(50.55), 'P', 'ex', 396.8, 'warm', (1.0, 1.10), (.45, .5)),
 S(v(50.55), v(52.6), 'P', 'rs', 197.2, 'bw', (1.0, 1.10), (.5, .5)), S(v(52.6), v(54.45), 'P', 'rs', 207.6, 'bw', (1.0, 1.15), (.5, .45), sp=1.2), S(v(54.45), v(55.5), 'P', 'rs', 219.6, 'bw', (1.05, 1.15), (.5, .4), lo=.8, lit=1.5), S(v(55.5), v(56.6), 'P', 'ex', 28.3, 'cold', (1.0, 1.25), (.5, .5), sp=3.4, lit=1.2),
 S(v(56.6), v(58.4), 'F', 'a1', .2, 'ai', (1.0, 1.06), (.5, .5), sp=1.1), S(v(58.4), v(60.35), 'F', 'a1', 3.0, 'ai', (1.25, 1.1), (.5, .35), sp=1.3),
 S(v(60.35), v(61.95), 'F', 'a2', 1.6, 'ai', (1.2, 1.05), (.5, .4), sp=1, lo=.75, lit=1.7), S(v(61.95), v(62.4), 'F', 'a1', 5.2, 'ai', (1.7, 1.8), (.55, .35)), S(v(62.55), v(65.0), 'F', 'a2', 4.6, 'ai', (1.3, 1.95), (.6, .55), (.66, .72), sp=.8, lo=.7, lit=1.5),
 S(v(65.3), v(68.1), 'F', 'a4', .2, 'ai', (1.0, 1.08), (.5, .5), sp=.9, tr=.8), S(v(68.1), v(69.3), 'F', 'a4', 4.2, 'ai', (1.3, 1.4), (.45, .5)), S(v(69.3), v(71.6), 'P', 'pl', 35.5, 'bw', (1.05, 1.0), (.45, .3), sp=0, tr=.5),
 S(v(71.6), v(72.85), 'P', 'nw', .2, 'bw', (1.0, 1.06), (.5, .5), tr=.4), S(v(72.85), v(74.75), 'P', 'nw', 60.4, 'bw', (1.0, 1.10), (.6, .5)), S(v(74.75), v(76.0), 'P', 'ni', 301.6, 'warm', (1.0, 1.10), (.5, .5), tr=.25), S(v(76.0), v(77.7), 'P', 'nw', 11.9, 'bw', (1.0, 1.10), (.5, .6), sp=1.1),
 S(v(77.7), v(81.05), 'ghost')]
def ghost(t, d):
    f = panel('ex', 33.4 + d * .9, 1.0 + .03 * d, .5, .55, 'warm'); k = ease((d - .55) / .9) * (1 - .5 * ease((d - 2.7) / .6)); g = view(grade(raw('a1', 1.0 + d), 'ai'), 1.0, .5, .5); g = g * np.array([.72, .95, 1.15], np.float32)
    return (f * (1 - .62 * k) + np.clip(g * 1.25 - .06, 0, 1) * k * .85) * torch(t, r=1.5, lo=.45)            # today's hall, and the night of 1920 in it
def shot(s, t):
    d = t - s['t0']; p = min(max(d / (s['t1'] - s['t0']), 0), 1.1); l = s['l']
    if l == 'ghost': return ghost(t, d)
    sr = s['src'] + d * s['sp']; q = p * p * .5 + p * .5; z = s['z'][0] + (s['z'][1] - s['z'][0]) * q; cx = s['a'][0] + (s['a2'][0] - s['a'][0]) * q; cy = s['a'][1] + (s['a2'][1] - s['a'][1]) * q
    if s['m'] in ('ai', 'dusk', 'cold'): cx += .0016 * _n[int(t * 24 + 9)]; cy += .0016 * _n[int(t * 24 + 31)]                    # the hand that holds the light is not steady
    f = view(grade(raw(s['c'], sr), s['m']), z, cx, cy) if l == 'F' else panel(s['c'], sr, z, cx, cy, s['m'])
    return f * s['lit'] * torch(t, r=s['r'], lo=s['lo'])
def T(txt, path, size, col, y, t_in, t_out, track=0, fi=.3, fo=.25, cx=540): return dict(ti=text_img(txt, path, size, col, track, shadow=.95, blur=16), cx=cx, y=y, a=t_in, b=t_out, fi=fi, fo=fo)
def lab(x, y, a, b, c=IVORY): return T(x, F_INTB, 30, c, y, a, b, 10, .2, .15)
TT = [T('SƏADƏT', F_PLAYB, 196, GOLD, 236, -1, v(3.45), 0, .01, .2), T('SARAYI', F_PLAYB, 196, GOLD, 424, -1, v(3.45), 0, .01, .2), T('Burada nə baş verib?', F_PLAYI, 92, IVORY, 1170, -1, v(3.3), 0, .01, .2),
 T('Murtuza Muxtarov', F_PLAYB, 112, GOLD, 262, v(8.16), v(12.2), fi=.2), lab('NEFT MİLYONÇUSU · REAL FOTO', 1262, v(8.2), v(9.8)), lab('KÖHNƏ BAKI · REAL FOTO', 1262, v(10.0), v(11.6)), lab('ARXİV KADRI', 1262, v(11.8), v(14.0)), lab('BAKI, 1898 · REAL FİLM', 1262, v(14.2), v(18.3)),
 lab('VENESİYA, 1896 · REAL FİLM', 1262, v(20.3), v(21.95)), T('Liza', F_PLAYI, 190, GOLD, 250, v(22.55), v(23.25), fi=.15), lab('REAL FOTO', 1262, v(22.1), v(23.25)), lab('VENESİYA, 1896 · REAL FİLM', 1262, v(23.4), v(25.2)), lab('LİZA · REAL FOTO', 1262, v(25.4), v(27.9)), lab('MURTUZA · REAL FOTO', 1262, v(28.1), v(29.6)),
 lab('BAKI · KÖHNƏ FOTO', 1262, v(29.8), v(31.4)), lab('BU GÜN', 1262, v(31.9), v(33.2)), T('1 il', F_PLAYB, 220, GOLD, 262, v(33.6), v(34.6), fi=.12),
 T('can aldı.', F_PLAYI, 200, RED, 270, v(36.48), v(37.05), fi=.04, fo=.05), T('8 il', F_PLAYB, 220, GOLD, 262, v(49.16), v(50.5), fi=.12), lab('REAL FOTO', 1262, v(47.5), v(49.0)),
 T('1920', F_PLAYB, 270, RED, 250, v(50.75), v(54.4), fi=.05), lab('BAKI · REAL KADRLAR, 1920–21', 1262, v(50.8), v(55.4)),
 lab('LİZA · REAL FOTO', 1262, v(69.7), v(71.5)), lab('SARAYDA İLK TOYLAR · ARXİV', 1262, v(71.9), v(74.7)), lab('BU GÜN', 1262, v(74.95), v(75.95)), lab('HƏMİN PİLLƏKƏN · ARXİV', 1262, v(76.1), v(77.6)), lab('SARAYIN İÇİ · BU GÜN', 1262, v(77.9), v(79.0))]
FIN = [(text_img(w, F_PLAYI, s, c, shadow=0), V(a)) for w, s, c, a in (('Murtuza ilə Lizanın hekayəsi', 74, IVORY, 81.3), ('kadr', 108, GOLD, 83.46), ('xaricində', 108, GOLD, 83.78), ('qaldı.', 108, GOLD, 84.44))]
lg = np.asarray(Image.open('src/logo.png').convert('RGBA'), np.float32)[402 - 14:558 + 14, 126 - 14:833 + 14] / 255.
def logo_img(wd):
    r = cv2.resize(lg, (wd, int(lg.shape[0] * wd / lg.shape[1])), interpolation=cv2.INTER_AREA); a = r[..., 3]; return dict(a=np.pad(a, 40), sh=np.pad(np.clip(cv2.GaussianBlur(a, (0, 0), wd / 40.) * 1.5, 0, 1) * .55, 40), col=np.array([1, 1, 1], np.float32) * .98, w=wd, h=r.shape[0], pad=40)
LOGO_S = logo_img(264); LOGO_B = logo_img(700); ENDT = V(81.15); LOGO_IN = V(85.0) + 1.25
CUTS = [v(37.1), v(50.55), v(56.6)]
PITS = []
SHOTS = [v(6.97), v(61.98), v(65.2) + 1.0]                                                                # the three pistol shots; the last one on a black screen
WHITE = [(v(4.95), .14), (v(50.7), .25), (v(61.98), .75)]
def render(t):
    act = [s for s in SH if s['t0'] <= t < s['t1']]; cur = act[-1] if act else None
    if cur is None or any(0 < c - t <= 2.01 / 24 for c in CUTS): fr = np.zeros((H, W, 3), np.float32)
    elif any(0 <= t - p < 3 / 24 for p in PITS): fr = view(grade(raw('a4', 7.7), 'ai'), 1.7, .42, .8) * 1.3
    else:
        fr = shot(cur, t); d = t - cur['t0']; i = SH.index(cur)
        if cur['tr'] and d < cur['tr']: k = ease(d / cur['tr']); pv = SH[i - 1]; fr = fr * k + (shot(pv, t) * (1 - k) if i and t - pv['t1'] < .02 + cur['tr'] and cur['t0'] - pv['t1'] < .02 else 0)
        for h0, a in WHITE:
            if h0 <= t < h0 + .25: fr = fr + (1 - fr) * a * (1 - (t - h0) / .25) ** 2
        if t > v(81.05) - .5: fr = fr * (1 - ease((t - v(81.05) + .5) / .48))
    text_only = cur is not None and False; fr = fr + DITHER; ta = 0.
    if not text_only: fr = fr * (1 - BOT)
    for x in TT:
        if x['a'] <= t < x['b'] and x['y'] < 700: ta = max(ta, ease((t - x['a']) / .3) * (1 - ease((t - x['b'] + .25) / .25)))
    if not text_only: fr = fr * (1 - TOP * (.25 + .50 * ta))
    if 0 <= t - SHOTS[2] < .10: fr = fr + np.array([.30, .22, .12], np.float32) * torch(t, .5, .5, 1.2, .0) * (1 - (t - SHOTS[2]) / .10)
    fr = np.ascontiguousarray(np.clip(fr, 0, 1), np.float32)
    for x in TT:
        if x['a'] <= t < x['b']: a = eout((t - x['a']) / x['fi']); o = 1 - ease((t - x['b'] + x['fo']) / x['fo']); blit(fr, x['ti'], x['cx'] - x['ti']['w'] / 2, x['y'] + (1 - a) * 8, a * o)
    if t < ENDT: draw_subs(fr, t); blit(fr, LOGO_S, (W - 264) / 2, 148, .92 * (1 - ease((t - ENDT + .5) / .4)))
    if t >= ENDT - .1:
        out = 1 - ease((t - (LOGO_IN - .7)) / .55); sp = 30; tw = sum(f[0]['w'] for f in FIN[1:]) + 2 * sp; x = (W - tw) / 2; a = ease((t - FIN[0][1] + .05) / .45); blit(fr, FIN[0][0], 540 - FIN[0][0]['w'] / 2, 770 + (1 - a) * 10, a * out)
        for ti, w0 in FIN[1:]: a = ease((t - w0 + .06) / .5); blit(fr, ti, x, 890 + (1 - a) * 10, a * out); x += ti['w'] + sp
    if t >= LOGO_IN:
        o = 1 - ease((t - (DUR - .8)) / .75); a = ease((t - LOGO_IN) / 1.0) * o * min(flick(t), 1); blit(fr, LOGO_B, (W - 700) / 2, (H - LOGO_B['h']) / 2 - 10, a)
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
