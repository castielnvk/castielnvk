"""Hitler Bakını istəyirdi, Kadr Xarici. 24 fps. Usage: render.py OUT F0 F1 | render.py still t1,t2.. out.jpg"""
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
SRC = dict(hd=(D + '62P7RB3c7JQ', None), bf=(D + 'BKj3J4jAVn0', (0, 90, 1280, 720)), a1=('src/ai1', None), a2=('src/ai2', None), a3=('src/ai3', None), a4=('src/ai4', None))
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
    elif m == 'arc': y = (l + (x - l) * .62) * np.array([1.0, .98, .95]) * 1.02; y = np.clip(y, 0, 1) ** .80
    elif m == 'fire': y = (l + (x - l) * .9) * np.array([1.05, .95, .85])
    elif m == 'seaai': y = (l + (x - l) * .9) * 1.06
    else: y = (l + (x - l) * .88) * 1.14
    y = np.clip(y, 0, 1); return (y + (.12 if m in ('arc', 'fire') else .40) * (y * y * (3 - 2 * y) - y)).astype(np.float32)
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
def A(a, b, src, z=(1., 1.08), a_=(.5, .5), a2=None, **k): return S(v(a), v(b), 'P', 'hd', src, k.pop('m', 'arc'), z, a_, a2, r=1.7, lo=.55, lit=k.pop('lit', 1.15), **k)
def AI(a, b, c, src, z=(1., 1.06), a_=(.5, .5), a2=None, **k): return S(v(a), v(b), 'F', c, src, k.pop('m', 'seaai'), z, a_, a2, r=1.8, lo=.6, lit=k.pop('lit', 1.12), **k)
SH = [A(-.1, 1.2, 1765.2, (1.0, 1.2), (.55, .45)), A(1.2, 3.3, 1744.0, (1.0, 1.12), (.5, .5)), A(3.3, 4.55, 1781.1, (1.0, 1.15), (.6, .45)), A(4.55, 5.85, 1773.1, (1.05, 1.2), (.42, .55)),
 A(5.85, 7.6, 1778.05, (1.0, 1.12), (.55, .5)), A(7.6, 9.19, 1784.6, (1.0, 1.15), (.5, .55)), A(9.3, 10.3, 1787.1, (1.9, 2.3), (.66, .22), sp=.7), A(10.3, 11.4, 1781.9, (1.0, 1.12), (.555, .4)), A(11.4, 13.2, 1788.2, (1.0, 1.35), (.55, .45)),
 A(13.2, 14.85, 332.6, (1.0, 1.10), (.5, .5)), A(14.85, 16.8, 145.6, (1.1, 1.5), (.62, .6), (.72, .65), sp=.9), A(16.8, 18.0, 241.0, (1.0, 1.1), (.5, .5)), A(18.0, 19.7, 2147.2, (1.0, 1.1), (.5, .5)), A(19.7, 21.6, 891.55, (1.0, 1.12), (.5, .5)),
 A(21.6, 23.2, 1747.9, (1.0, 1.1), (.55, .5)), A(23.2, 24.4, 1753.0, (1.0, 1.12), (.55, .5)), A(24.4, 26.1, 1755.9, (1.1, 1.35), (.65, .6)), A(26.1, 28.25, 2615.2, (1.0, 1.7), (.45, .5), (.33, .45), sp=.6),
 A(28.25, 29.65, 1938.6, (1.0, 1.1), (.5, .5)), A(29.65, 30.5, 2055.4, (1.0, 1.1), (.55, .45)), A(30.5, 31.4, 2079.85, (1.0, 1.1), (.4, .5)),
 AI(31.4, 33.9, 'a2', .2), A(33.9, 34.95, 1979.4, (1.0, 1.12), (.45, .5), m='fire'), A(34.95, 36.0, 1998.0, (1.0, 1.25), (.5, .5), m='fire'), A(36.0, 38.25, 244.6, (1.0, 1.12), (.5, .5)), AI(38.25, 40.15, 'a2', 4.6, (1.0, 1.12), (.55, .4)),
 A(40.15, 41.2, 2630.0, (1.0, 1.1), (.5, .5)), A(41.2, 42.5, 1463.8, (1.0, 1.1), (.5, .5)), A(42.5, 43.95, 1976.0, (1.0, 1.12), (.55, .5), m='fire'), A(43.95, 45.3, 2296.6, (1.0, 1.1), (.5, .5)), A(45.3, 46.75, 2305.0, (1.0, 1.12), (.5, .5)), A(46.75, 48.0, 2308.6, (1.0, 1.1), (.55, .5)),
 S(v(48.0), v(49.45), 'P', 'bf', 327.4, 'bw', (1.0, 1.14), (.715, .5), sp=0, r=1.7, lo=.55, lit=1.15), AI(49.45, 51.55, 'a3', .9, (1.0, 1.08)), AI(51.55, 53.25, 'a3', 3.0, (1.25, 1.05), (.6, .6)),
 A(53.25, 55.25, 2321.8, (1.0, 1.25), (.5, .5), (.45, .5), sp=.5), AI(55.25, 56.5, 'a4', 0.0, (1.0, 1.06)), A(56.5, 57.75, 2316.1, (1.0, 1.1), (.5, .5)), AI(57.75, 59.4, 'a4', 3.0, (1.12, 1.0), (.5, .4)),
 A(59.4, 61.25, 1172.6, (1.0, 1.1), (.5, .5)), A(61.25, 62.3, 1219.0, (1.0, 1.12), (.5, .45)), A(62.3, 63.2, 1254.2, (1.0, 1.1), (.45, .5)), A(63.2, 64.3, 1263.2, (1.0, 1.1), (.4, .5)), AI(64.3, 66.3, 'a1', 3.2, (1.0, 1.14), (.55, .35), lit=1.35),
 A(66.3, 68.1, 1200.0, (1.0, 1.1), (.5, .5), tr=.3), A(68.1, 69.95, 10.6, (1.0, 1.1), (.5, .5)), A(69.95, 71.5, 2738.0, (1.0, 1.1), (.45, .5)), A(71.5, 73.0, 2745.55, (1.0, 1.12), (.4, .5)), A(73.0, 74.65, 1766.6, (1.3, 1.6), (.53, .35)), A(74.65, 76.28, 1789.0, (1.2, 1.9), (.6, .4), (.68, .24), sp=.7),
 A(76.35, 78.0, 1225.9, (1.0, 1.15), (.52, .45), tr=.4, sp=.8), AI(78.0, 79.65, 'a1', .6, (1.0, 1.1), (.55, .35), lit=1.35)]
def shot(s, t):
    d = t - s['t0']; p = min(max(d / (s['t1'] - s['t0']), 0), 1.1); l = s['l']
    sr = s['src'] + d * s['sp']; q = p * p * .5 + p * .5; z = s['z'][0] + (s['z'][1] - s['z'][0]) * q; cx = s['a'][0] + (s['a2'][0] - s['a'][0]) * q; cy = s['a'][1] + (s['a2'][1] - s['a'][1]) * q
    if s['m'] in ('xx',): cx += .0016 * _n[int(t * 24 + 9)]; cy += .0016 * _n[int(t * 24 + 31)]                    # the hand that holds the light is not steady
    f = view(grade(raw(s['c'], sr), s['m']), z, cx, cy) if l == 'F' else panel(s['c'], sr, z, cx, cy, s['m'])
    return f * s['lit'] * torch(t, r=s['r'], lo=s['lo'])
def T(txt, path, size, col, y, t_in, t_out, track=0, fi=.3, fo=.25, cx=540): return dict(ti=text_img(txt, path, size, col, track, shadow=.95, blur=16), cx=cx, y=y, a=t_in, b=t_out, fi=fi, fo=fo)
def lab(x, y, a, b, c=IVORY): return T(x, F_INTB, 30, c, y, a, b, 10, .2, .15)
def big(x, size, c, y, a, b, f=F_PLAYB): return T(x, f, size, c, y, a, b, fi=.10, fo=.12)
TT = [T('HİTLER', F_PLAYB, 210, RED, 800, -1, v(3.2), 0, .01, .2), T('Bakını istəyirdi', F_PLAYB, 124, IVORY, 1020, -1, v(3.2), 0, .01, .2), T('Niyə?', F_PLAYI, 110, GOLD, 1170, -1, v(3.1), 0, .01, .2),
 lab('RƏNGLƏNMİŞ ARXİV KADRI', 1262, v(3.4), v(5.8)), lab('LENTİN HƏQİQİLİYİ MÜBAHİSƏLİDİR', 1262, v(6.0), v(9.1)), big('BAKI', 300, GOLD, 236, v(9.44), v(10.28)),
 big('3/4', 300, GOLD, 236, v(16.1), v(17.95)), lab('SOVET NEFTİNDƏ BAKININ PAYI', 1262, v(15.9), v(17.95)),
 big('25 sentyabr', 168, RED, 262, v(24.47), v(28.2)), lab('ALMAN PLANINDAKI TARİX', 1262, v(24.8), v(28.2)), lab('QAFQAZ, AVQUST 1942', 1262, v(28.4), v(31.3)),
 big('764 quyu', 190, GOLD, 250, v(36.7), v(38.2)), lab('ARXİV KADRI', 1262, v(36.1), v(38.2)), lab('ARXİV KADRI', 1262, v(42.6), v(47.9)),
 lab('“BAKI, CƏBHƏYƏ” · REAL FOTO', 1262, v(48.05), v(49.4)), lab('REAL FOTO, RƏNGLƏNMİŞ', 1262, v(53.3), v(55.2)), big('35 vaqon', 190, GOLD, 250, v(55.36), v(57.7)),
 big('25 000 qadın', 160, GOLD, 1050, v(61.86), v(64.25)), lab('ARXİV KADRI', 1262, v(59.6), v(64.2)), big('18 saat', 210, RED, 250, v(64.8), v(66.25)),
 big('25 sentyabr', 168, IVORY, 262, v(66.9), v(68.05)), big('Bakı yerindədir', 138, GOLD, 276, v(68.7), v(69.9)), lab('ARXİV KADRI', 1262, v(66.5), v(69.9)), lab('ARXİV KADRI', 1262, v(70.1), v(72.9))]
FIN = [(text_img(w, F_PLAYI, 104, GOLD, shadow=0), V(a)) for w, a in (('kadr', 79.78), ('xaricində', 80.08), ('qaldı.', 80.7))]
lg = np.asarray(Image.open('src/logo.png').convert('RGBA'), np.float32)[402 - 14:558 + 14, 126 - 14:833 + 14] / 255.
def logo_img(wd):
    r = cv2.resize(lg, (wd, int(lg.shape[0] * wd / lg.shape[1])), interpolation=cv2.INTER_AREA); a = r[..., 3]; return dict(a=np.pad(a, 40), sh=np.pad(np.clip(cv2.GaussianBlur(a, (0, 0), wd / 40.) * 1.5, 0, 1) * .55, 40), col=np.array([1, 1, 1], np.float32) * .98, w=wd, h=r.shape[0], pad=40)
LOGO_S = logo_img(264); LOGO_B = logo_img(700); ENDT = V(79.66); LOGO_IN = V(81.13) + 1.35
CUTS = [v(9.3), v(33.9), v(66.3)]
PITS = []
HITS = [v(9.44), v(24.47), v(36.7), v(51.75), v(55.36), v(64.8)]
WHITE = [(v(9.3), .12), (v(28.25), .18), (v(34.95), .22)]
def render(t):
    act = [s for s in SH if s['t0'] <= t < s['t1']]; cur = act[-1] if act else None
    if cur is None or any(0 < c - t <= 2.01 / 24 for c in CUTS): fr = np.zeros((H, W, 3), np.float32)
    else:
        fr = shot(cur, t); d = t - cur['t0']; i = SH.index(cur)
        if cur['tr'] and d < cur['tr']: k = ease(d / cur['tr']); pv = SH[i - 1]; fr = fr * k + (shot(pv, t) * (1 - k) if i and t - pv['t1'] < .02 + cur['tr'] and cur['t0'] - pv['t1'] < .02 else 0)
        for h0, a in WHITE:
            if h0 <= t < h0 + .25: fr = fr + (1 - fr) * a * (1 - (t - h0) / .25) ** 2
        if t > v(79.65) - .5: fr = fr * (1 - ease((t - v(79.65) + .5) / .48))
        if v(39.85) < t < v(40.15): fr = fr * (1 - .85 * ease((t - v(39.85)) / .95))
    text_only = cur is not None and False; fr = fr + DITHER; ta = 0.
    if not text_only: fr = fr * (1 - BOT)
    for x in TT:
        if x['a'] <= t < x['b'] and x['y'] < 700: ta = max(ta, ease((t - x['a']) / .3) * (1 - ease((t - x['b'] + .25) / .25)))
    if not text_only: fr = fr * (1 - TOP * (.25 + .50 * ta))
    fr = np.ascontiguousarray(np.clip(fr, 0, 1), np.float32)
    for x in TT:
        if x['a'] <= t < x['b']: a = eout((t - x['a']) / x['fi']); o = 1 - ease((t - x['b'] + x['fo']) / x['fo']); blit(fr, x['ti'], x['cx'] - x['ti']['w'] / 2, x['y'] + (1 - a) * 8, a * o)
    if t < ENDT: draw_subs(fr, t); blit(fr, LOGO_S, (W - 264) / 2, 148, .92 * (1 - ease((t - ENDT + .5) / .4)))
    if t >= ENDT - .1:
        out = 1 - ease((t - (LOGO_IN - .6)) / .5); sp = 30; tw = sum(f[0]['w'] for f in FIN) + 2 * sp; x = (W - tw) / 2
        for ti, w0 in FIN: a = ease((t - w0 + .06) / .5); blit(fr, ti, x, 850 + (1 - a) * 10, a * out); x += ti['w'] + sp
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
