"""Hadrut 1930, Kadr Xarici. 24 fps, everything is lit by an unsteady torch. Usage: render.py OUT F0 F1 | render.py still t1,t2.. out.jpg"""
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
D = '../had/lo/'; DH = '../had/hi/'
SRC = dict(bk=(D + '4TVl5_4QmQM', (26, 4, 460, 240)), fog=(D + 'xq7NmADPBAY', (232, 2, 640, 358)), h26=(DH + 'NwWAKSRvfqw', (0, 0, 1920, 925)), b35=(D + 'JEpS3NODlew', (92, 18, 544, 312)),
 z1=(D + 'pXG55kc0Ru8', (164, 2, 476, 358)), z2=(D + 'pXG55kc0Ru8', (0, 2, 640, 358)), ph=(D + '9bJ5SB_Qme0', (226, 66, 548, 290)), fld=(D + '9bJ5SB_Qme0', (214, 76, 556, 300)), son=(D + '9bJ5SB_Qme0', (140, 54, 470, 256)),
 a1=('src/ai1', None), a2=('src/ai2', None), a3=('src/ai3', None), a4=('src/ai4', None))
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
DITHER = ((np.random.default_rng(7).random((H, W, 1)) - .5) / 255.).astype(np.float32); REDF = np.array(GOLD, np.float32) / 255.
def grade(x, m):
    l = lum(x)[..., None]
    if m == 'bw': y = l * (np.array([.84, .96, 1.04]) * (1 - l) + np.array([1.03, 1.0, .93]) * l) * .92
    elif m == 'night': y = np.clip(l * .92 + (x - l) * .22, 0, 1) ** 1.45 * np.array([.68, .92, 1.10]) * .98            # a real daylight shot printed down
    elif m == 'ai': y = (l + (x - l) * .82) * 1.10
    elif m == 'day': y = (l + (x - l) * .62) * np.array([.95, 1.0, 1.0]) * .92
    else: y = (l + (x - l) * .55) * np.array([.96, 1.0, 1.02]) * .95
    y = np.clip(y, 0, 1); return (y + .42 * (y * y * (3 - 2 * y) - y)).astype(np.float32)
rg = np.random.default_rng(5); _n = np.interp(np.arange(0, DUR + 2, 1 / 24), np.arange(0, DUR + 3, .11), rg.normal(0, 1, len(np.arange(0, DUR + 3, .11))))
def flick(t): return 1 + .085 * _n[int(t * 24)] + .05 * math.sin(t * 2.3)
def torch(t, cx=.5, cy=.44, r=1.0, lo=.10):
    x0 = W * (cx + .07 * math.sin(t * 1.13) + .012 * _n[int(t * 24)]); y0 = H * (cy + .035 * math.sin(t * .83 + 1)); d = np.sqrt(((XS - x0) / (W * .66 * r)) ** 2 + ((YS - y0) / (H * .44 * r)) ** 2); k = np.clip(1.12 - d, 0, 1); k = k * k * (3 - 2 * k)
    return cv2.resize((lo + (1 - lo) * k).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * max(flick(t), .6)
PH, PY = 1120, 236
ME = np.clip(np.minimum(np.arange(PH) / 150., (PH - 1 - np.arange(PH)) / 190.), 0, 1); ME = (ME * ME * (3 - 2 * ME))[:, None, None].astype(np.float32)
def soft(x, k=.20): q = cv2.GaussianBlur(cv2.resize(x, (135, 240), interpolation=cv2.INTER_AREA), (0, 0), 7); return cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC) * k
def panel(c, t, z, cx, cy, m):
    x = grade(raw(c, t), m); y = view(x, z, cx, cy, W, PH); f = soft(view(x, 1.2, .5, .5)); f[PY:PY + PH] = f[PY:PY + PH] * (1 - ME) + y * ME; return f
v = V
def S(a, b, l, c='', src=0, m='bw', z=(1., 1.06), a_=(.5, .5), a2=None, sp=1., tr=0, r=1.0, lo=.10, lit=1.0): return dict(t0=a, t1=b, l=l, c=c, src=src, m=m, z=z, a=a_, a2=a2 or a_, sp=sp, tr=tr, r=r, lo=lo, lit=lit)
SON0 = 85.95 + OFF + sum(g for a, g in GAPS[:3]); SA = SON0 + .35; SB = SA + 3.35                        # film times of the two pieces of the interview
TEL0 = 26.7 + OFF; TEL1 = TEL0 + 8.4
SH = [S(0, v(2.95), 'F', 'a4', .25, 'ai', (1.02, 1.12), (.5, .45), r=1.5, lo=.5, lit=1.15), S(v(2.95), v(5.25), 'F', 'a4', 5.55, 'ai', (1.05, 1.5), (.45, .62), (.42, .74), r=1.5, lo=.5, lit=1.7),
 S(v(5.72), v(7.9), 'P', 'fog', 1.0, 'night', (1.0, 1.05), (.5, .4), tr=.5), S(v(7.9), v(9.8), 'P', 'fog', 12.0, 'night', (1.0, 1.06), (.5, .4)),
 S(v(9.8), v(12.95), 'P', 'bk', 536.5, 'bw', (1.0, 1.10), (.5, .5)), S(v(12.95), v(14.3), 'P', 'bk', 548, 'bw', (1.0, 1.06), (.5, .5)), S(v(14.3), v(15.3), 'P', 'bk', 196.5, 'bw', (1.0, 1.08), (.4, .5)),
 S(v(15.3), v(17.5), 'P', 'bk', 394, 'bw', (1.0, 1.06), (.6, .5)), S(v(17.5), v(20.6), 'P', 'bk', 398.5, 'bw', (1.0, 1.08), (.4, .5)),
 S(v(20.6), v(26.55), 'code'), S(TEL0 - .2, TEL1, 'tel'),
 S(v(26.85), v(28.05), 'P', 'b35', 16.2, 'bw', (1.0, 1.05), (.5, .5), r=1.2), S(v(28.05), v(30.5), 'P', 'z2', 1225, 'bw', (1.05, 1.18), (.72, .35), sp=0, r=1.2, lo=.2),
 S(v(30.5), v(32.85), 'P', 'fld', 79.6, 'bw', (1.0, 1.08), (.5, .55), sp=.3, r=1.2), S(v(32.85), v(35.3), 'P', 'bk', 515, 'bw', (1.0, 1.08), (.4, .5)), S(v(35.3), v(37.5), 'P', 'z2', 849, 'bw', (1.0, 1.16), (.56, .45), sp=0, r=1.0),
 S(v(37.5), v(40.35), 'F', 'a4', 1.2, 'ai', (1.75, 1.60), (.40, .33), r=1.5, lo=.4, lit=1.1), S(v(40.35), v(43.5), 'F', 'a4', 3.3, 'ai', (1.0, 1.10), (.5, .5), sp=.85, r=1.5, lo=.45, lit=1.15),
 S(v(43.5), v(46.55), 'F', 'a4', 6.1, 'ai', (1.1, 1.7), (.55, .66), (.42, .78), sp=.55, r=1.5, lo=.45, lit=1.6),
 S(v(48.25), v(49.5), 'P', 'bk', 119.5, 'bw', (1.0, 1.05), (.35, .4), tr=.3), S(v(49.5), v(51.45), 'P', 'bk', 121.2, 'bw', (1.0, 1.08), (.5, .5)), S(v(51.45), v(54.8), 'P', 'z2', 1414, 'bw', (1.0, 1.08), (.5, .5), sp=0, r=1.1),
 S(v(54.8), v(57.1), 'P', 'fog', 69.5, 'night', (1.0, 1.06), (.58, .5), tr=.4), S(v(57.1), v(60.4), 'P', 'h26', 470, 'night', (1.0, 1.10), (.6, .5)),
 S(v(60.4), v(62.9), 'F', 'a3', .3, 'ai', (2.5, 2.35), (.55, .44), r=1.1, lo=.25, lit=1.1), S(v(62.9), v(65.95), 'F', 'a4', 6.7, 'ai', (1.05, 2.0), (.42, .66), (.42, .76), sp=.3, r=1.5, lo=.5, lit=1.9),
 S(v(66.05), v(70.55), 'F', 'a3', .2, 'ai', (1.0, 1.05), (.5, .5), sp=.95, tr=.3, r=1.6, lo=.5, lit=1.15), S(v(70.55), v(73.8) + .75, 'F', 'a3', 4.55, 'ai', (1.05, 1.75), (.5, .5), (.48, .24), sp=.8, r=1.4, lo=.4, lit=1.15),
 S(v(73.95), v(75.5), 'F', 'a4', 5.2, 'ai', (1.7, 1.8), (.88, .62), sp=.9, r=1.4, lo=.4, lit=1.5), S(v(75.5), v(77.35), 'F', 'a4', 7.2, 'ai', (1.1, 1.6), (.42, .7), (.42, .76), sp=.3, r=1.4, lo=.45, lit=1.9), S(v(77.35), v(79.55), 'P', 'bk', 196.2, 'bw', (1.1, 1.3), (.5, .4)),
 S(v(79.55), v(82.25), 'P', 'bk', 544, 'bw', (1.0, 1.08), (.5, .5), tr=.3), S(v(82.25), v(85.9), 'P', 'bk', 406.6, 'bw', (1.0, 1.12), (.5, .5)),
 S(SON0 + .1, SB + 1.14, 'P', 'z1', 1.0, 'bw', (1.0, 1.10), (.5, .35), sp=0, tr=.4, r=1.3, lo=.25), S(SB + 1.14, SON0 + 11.3, 'P', 'son', 149.19, 'tv', (1.0, 1.05), (.47, .45), r=1.7, lo=.55),
 S(v(85.96), v(89.0), 'F', 'a2', .2, 'ai', (1.0, 1.06), (.5, .5), tr=.35, r=1.7, lo=.55), S(v(89.0), v(91.15), 'P', 'h26', 384, 'night', (1.0, 1.05), (.45, .5)), S(v(91.15), v(92.8), 'F', 'a2', 5.2, 'ai', (1.9, 2.0), (.28, .36), r=1.5, lo=.4),
 S(v(92.8), v(95.3), 'P', 'h26', 606, 'day', (1.0, 1.06), (.6, .5), r=1.5, lo=.4, tr=.4), S(v(95.3), v(98.05), 'P', 'b35', 61, 'bw', (1.0, 1.06), (.5, .5), r=1.4, lo=.3),
 S(v(98.05), v(100.15), 'P', 'z2', 849, 'bw', (1.0, 1.06), (.55, .45), sp=0), S(v(100.15), v(102.7), 'F', 'a1', .2, 'ai', (1.05, 1.1), (.5, .45), r=1.5, lo=.4, lit=1.1), S(v(102.7), v(106.3), 'F', 'a1', 2.8, 'ai', (1.1, 1.25), (.45, .4), r=1.4, lo=.4, lit=1.1), S(v(106.3), v(108.45), 'F', 'a1', 6.4, 'ai', (1.3, 1.7), (.62, .2), (.66, .18), sp=.7, r=1.4, lo=.4, lit=1.1),
 S(v(108.45), v(112.2), 'P', 'z1', 943, 'bw', (1.0, 1.10), (.5, .35), sp=0, r=1.2, lo=.2, tr=.4), S(v(112.2), v(114.5), 'P', 'h26', 352, 'day', (1.0, 1.05), (.5, .5), r=1.6, lo=.45, tr=.4), S(v(114.5), v(116.64), 'P', 'h26', 541, 'night', (1.0, 1.06), (.5, .5), r=1.3)]
MONO = next(p for p in subprocess.run(['fc-list', ':family=Liberation Mono:style=Bold', 'file'], capture_output=True, text=True).stdout.replace(':', '').split() if p.endswith('.ttf'))
def tx(s, f, z, c, tr=0): return text_img(s, f, z, c, tr, shadow=.6, blur=12)
GREY = (176, 178, 176); _tc = {}
def typed(fr, s, n, x, y, z, col, op=1):
    k = (s[:n], z, col)
    if n <= 0: return
    if k not in _tc: _tc[k] = tx(s[:n], MONO, z, col)
    blit(fr, _tc[k], x, y, op)
TEL = [('СООБЩИТЕ В МОСКВУ.', 'Moskvaya xəbər verin.', .35), ('РАЙОН В ОПАСНОСТИ.', 'Rayon təhlükədədir.', 1.75), ('УСИЛЬТЕ КАРАНТИН.', 'Karantini gücləndirin.', 3.1), ('УМИРАЮ.', 'Mən ölürəm.', 4.65), ('ВРАЧ ХУДЯКОВ', 'Həkim Xudyakov', 5.95)]
CPS = 21.; TR = [tx('“' + b + '”' if 0 else b, F_INT, 52, GOLD if i == 3 else (212, 212, 208)) for i, (a, b, c) in enumerate(TEL)]
T_H = tx('HADRUTDAN GƏLƏN TELEQRAM · 1930', F_INTB, 30, GREY, 8); T_F = tx('Mətn: Lev Zilberin xatirələrindən', F_INT, 32, (130, 132, 132))
PAPER = np.array([.060, .056, .050], np.float32)
def paper(t): return np.ones((H, W, 3), np.float32) * PAPER * 1.5 * torch(t, r=1.15, lo=.05)
def tel(t):
    f = paper(t); d = t - TEL0; f = np.ascontiguousarray(f); o = 1 - ease((d - 7.95) / .35); blit(f, T_H, 540 - T_H['w'] / 2, 330, ease((d + .1) / .3) * o)
    for i, (a, b, t0) in enumerate(TEL):
        y = 440 + i * 178; n = int((d - t0) * CPS); typed(f, a, min(n, len(a)), 130, y, 78, GOLD if i == 3 else IVORY, o)
        if n > 0: blit(f, TR[i], 132, y + 92, ease((d - t0 - .35) / .25) * o)
        if 0 <= n < len(a): x = 130 + n * 46.8; f[y + 14:y + 84, int(x):int(x) + 34] = np.array(IVORY) / 255 * .8
    blit(f, T_F, 540 - T_F['w'] / 2, 1400, ease((d - 1.0) / .4) * o); return f
C1 = tx('= taun', F_PLAYI, 84, GREY); C2 = tx('= filiz', F_PLAYI, 84, GREY); C0 = tx('GİZLİ TELEQRAMLARDA', F_INTB, 32, GREY, 12)
def code(t):
    f = np.ascontiguousarray(paper(t)); blit(f, C0, 540 - C0['w'] / 2, 420, ease((t - v(20.7)) / .3)); a, b = 'ЧУМА', 'РУДА'; x = 540 - 4 * 120 / 2
    typed(f, a, min(int((t - v(22.5)) * 12), 4), x, 540, 200, IVORY, 1 - .55 * ease((t - v(23.6)) / .3)); blit(f, C1, 540 - C1['w'] / 2, 760, ease((t - v(22.9)) / .25) * (1 - .5 * ease((t - v(23.6)) / .3)))
    k = eout((t - v(23.52)) / .22)
    if k > 0: cv2.line(f, (int(x - 30), 672), (int(x - 30 + 540 * k), 640), tuple(float(q) for q in REDF), 14, cv2.LINE_AA)
    typed(f, b, min(int((t - v(24.72)) * 12), 4), x, 920, 200, GOLD); blit(f, C2, 540 - C2['w'] / 2, 1140, ease((t - v(25.16)) / .25)); return f
def shot(s, t):
    d = t - s['t0']; p = min(max(d / (s['t1'] - s['t0']), 0), 1.1); l = s['l']
    if l == 'tel': return tel(t)
    if l == 'code': return code(t)
    sr = s['src'] + d * s['sp']; q = p * p * .5 + p * .5; z = s['z'][0] + (s['z'][1] - s['z'][0]) * q; cx = s['a'][0] + (s['a2'][0] - s['a'][0]) * q; cy = s['a'][1] + (s['a2'][1] - s['a'][1]) * q
    if s['c'] != 'son': cx += .0022 * _n[int(t * 24 + 9)]; cy += .0016 * _n[int(t * 24 + 31)]                    # the hand that holds the light is not steady
    f = view(grade(raw(s['c'], sr), s['m']), z, cx, cy) if l == 'F' else panel(s['c'], sr, z, cx, cy, s['m'])
    return f * s['lit'] * torch(t, r=s['r'], lo=s['lo'])
def T(txt, path, size, col, y, t_in, t_out, track=0, fi=.3, fo=.25, cx=540): return dict(ti=text_img(txt, path, size, col, track, shadow=.95, blur=16), cx=cx, y=y, a=t_in, b=t_out, fi=fi, fo=fo)
def lab(x, y, a, b, c=IVORY): return T(x, F_INTB, 30, c, y, a, b, 10, .2, .15)
SQ = [('Atam bunun səbəbini tapdı.', SA + .05, SA + 3.3), ('Taundan qorunmaq üçün', SB + .05, SB + 2.75), ('xəstələrin qəbirlərini qazmaq,', SB + 2.75, SB + 4.7), ('orqanlarını çıxarıb', SB + 4.7, SB + 6.3), ('yemək lazım sayılırdı.', SB + 6.3, SB + 7.75)]
TT = [T('HADRUT', F_PLAYB, 230, GOLD, 246, -1, v(5.2), 0, .01, .1), T('Qəbirləri kim açırdı?', F_PLAYI, 104, IVORY, 1190, -1, v(2.85), 0, .01, .2),
 T('1930', F_PLAYB, 220, IVORY, 262, v(6.3), v(9.6)), lab('HADRUT · REAL GÖRÜNTÜ', 1236, v(5.9), v(9.7)), lab('ARXİV · 1930-CU İLLƏR', 1236, v(9.9), v(15.2)),
 T('TAUN', F_PLAYB, 290, GOLD, 246, v(15.86), v(20.45), fi=.05), lab('ARXİV · 1930-CU İLLƏR', 1236, v(16.1), v(20.5)),
 lab('ARXİV · BAKI, 1935', 1236, v(27.0), v(28.0)), T('Lev Zilber', F_PLAYB, 150, IVORY, 262, v(28.1), v(30.4), fi=.25), lab('MİKROBİOLOQ · REAL FOTO', 1236, v(28.2), v(30.4)), lab('ARXİV FOTOSU', 1236, v(30.6), v(32.8)), lab('ARXİV · 1930-CU İLLƏR', 1236, v(32.95), v(35.2)), lab('REAL FOTO', 1236, v(35.4), v(37.4)),
 lab('ARXİV · 1930-CU İLLƏR', 1236, v(48.5), v(51.4)), lab('REAL FOTO', 1236, v(51.6), v(54.7)), lab('HADRUT · REAL GÖRÜNTÜ', 1236, v(55.0), v(60.3)),
 T('sağdır.', F_PLAYI, 230, GOLD, 300, v(72.98), v(73.8) + .7, fi=.04, fo=.05), lab('ARXİV · 1930-CU İLLƏR', 1236, v(77.5), v(85.8)),
 lab('ZİLBERİN OĞLU DANIŞIR', 262, SA, SON0 + 11.2, GOLD), T('Fyodor Kiselyov', F_PLAYB, 92, IVORY, 306, SB + 1.14, SON0 + 11.2), lab('ORİJİNAL SƏS · TƏRCÜMƏ', 1236, SA, SON0 + 11.2),
 T('2 həftə', F_PLAYB, 190, IVORY, 270, v(93.0), v(95.2)), lab('HADRUT · 2026', 1236, v(92.95), v(95.2)), lab('ARXİV · BAKI, 1935', 1236, v(95.45), v(97.95)), lab('REAL FOTO', 1236, v(98.2), v(100.1)),
 T('həbs', F_PLAYI, 230, GOLD, 262, v(101.72), v(102.6), fi=.05), T('4 ay', F_PLAYB, 220, IVORY, 1040, v(106.8), v(108.35)), lab('LEV ZİLBER · 1894–1966', 1236, v(108.7), v(112.1)), lab('HADRUT · 2026', 1236, v(112.5), v(116.6))]
TT += [T(a, F_INT, 64, IVORY, 1345, b, c, 0, .12, .1) for a, b, c in SQ]
FIN = [(text_img(w, F_PLAYI, s, c, shadow=0), V(a)) for w, s, c, a in (('Onların hekayəsi', 84, IVORY, 116.87), ('kadr', 108, GOLD, 118.06), ('xaricində', 108, GOLD, 118.77), ('qaldı.', 108, GOLD, 119.66))]
lg = np.asarray(Image.open('src/logo.png').convert('RGBA'), np.float32)[402 - 14:558 + 14, 126 - 14:833 + 14] / 255.
def logo_img(wd):
    r = cv2.resize(lg, (wd, int(lg.shape[0] * wd / lg.shape[1])), interpolation=cv2.INTER_AREA); a = r[..., 3]; return dict(a=np.pad(a, 40), sh=np.pad(np.clip(cv2.GaussianBlur(a, (0, 0), wd / 40.) * 1.5, 0, 1) * .55, 40), col=np.array([1, 1, 1], np.float32) * .98, w=wd, h=r.shape[0], pad=40)
LOGO_S = logo_img(264); LOGO_B = logo_img(700); ENDT = V(116.66); LOGO_IN = V(120.35) + 1.05
CUTS = [v(2.95), v(15.3), v(46.55), v(62.9), v(75.5), v(100.15)]                                          # two black frames before the blow
PITS = [v(14.95), v(36.95), v(65.55)]                                                                     # the open grave, for three frames
WHITE = [(v(15.86), .30), (v(4.44), .18), (v(72.98), .16), (v(101.72), .16)]
def render(t):
    act = [s for s in SH if s['t0'] <= t < s['t1']]; cur = act[-1] if act else None
    if cur is None or any(0 < c - t <= 2.01 / 24 for c in CUTS): fr = np.zeros((H, W, 3), np.float32)
    elif any(0 <= t - p < 3 / 24 for p in PITS): fr = view(grade(raw('a4', 7.7), 'ai'), 1.7, .42, .8) * 1.3
    else:
        fr = shot(cur, t); d = t - cur['t0']; i = SH.index(cur)
        if cur['tr'] and d < cur['tr']: k = ease(d / cur['tr']); pv = SH[i - 1]; fr = fr * k + (shot(pv, t) * (1 - k) if i and t - pv['t1'] < .02 + cur['tr'] and cur['t0'] - pv['t1'] < .02 else 0)
        for h0, a in WHITE:
            if h0 <= t < h0 + .25: fr = fr + (1 - fr) * a * (1 - (t - h0) / .25) ** 2
        if t > v(116.64) - .5: fr = fr * (1 - ease((t - v(116.64) + .5) / .48))
    text_only = cur is not None and cur['l'] in ('tel', 'code'); fr = fr + DITHER; ta = 0.
    if not text_only: fr = fr * (1 - BOT)
    for x in TT:
        if x['a'] <= t < x['b'] and x['y'] < 700: ta = max(ta, ease((t - x['a']) / .3) * (1 - ease((t - x['b'] + .25) / .25)))
    if not text_only: fr = fr * (1 - TOP * (.25 + .50 * ta))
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
