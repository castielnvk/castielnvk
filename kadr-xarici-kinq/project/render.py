import sys, subprocess, numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import common
from common import SKIP_SUBS, FPS, W, H, OFF, DUR, CHUNKS, CHUNK_END

PF = 'fonts/package/%s/PlayfairDisplay_%s.ttf'
F_PLAY = PF % ('500Medium', '500Medium'); F_PLAYI = PF % ('500Medium_Italic', '500Medium_Italic')
F_PLAYB = PF % ('700Bold', '700Bold')
F_INT = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'; F_INTB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
F_INTM = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
IVORY = (244, 238, 226); GOLD = (236, 200, 132)

def lum(x): return x[..., 0] * .2126 + x[..., 1] * .7152 + x[..., 2] * .0722
def sat(x, s):
    l = lum(x)[..., None]; return l + (x - l) * s
def scurve(x, k):
    return x + k * (x - .5) * (1 - 4 * (x - .5) ** 2) * -1 if False else np.clip(x + k * np.sin((x - .5) * 2 * np.pi) * -0.08, 0, 1)

# ---------------- clips: decoded on demand (1080x1920, low memory) ----------------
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
CL = {n: Clip(f'src/c{n:02d}.mp4') for n in range(1, 13)}
def raw(clip, sec):
    st = sec * 24; i0 = int(st + 1e-6); f = st - i0; c = CL[clip]
    x = c.get(i0).astype(np.float32)
    if f > .04: x = x * (1 - f) + c.get(i0 + 1).astype(np.float32) * f
    return x / 255.
def view(x, z, cx, cy, w=W, h=H):
    sh, sw = x.shape[:2]; sc = max(w / sw, h / sh) * z
    hw, hh = w / sc / 2, h / sc / 2
    px = min(max(cx * sw, hw), sw - hw); py = min(max(cy * sh, hh), sh - hh)
    M = np.array([[sc, 0, w / 2 - px * sc], [0, sc, h / 2 - py * sc]], np.float32)
    return np.clip(cv2.warpAffine(x, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT), 0, 1)
# ---------------- the eerie grade: the lion stays gold while the room goes cold ----------------
def sst(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def eerie(x, e, keep=1.0):
    sm = cv2.resize(x, (W // 3, H // 3) if x.shape[0] == H else (x.shape[1] // 3, x.shape[0] // 3), interpolation=cv2.INTER_AREA)
    hsv = cv2.cvtColor(sm, cv2.COLOR_RGB2HSV); hu, s_ = hsv[..., 0], hsv[..., 1]
    m = (.72 * sst(hu, 1, 9) + .28 * sst(hu, 14, 22)) * (1 - sst(hu, 44, 54)) * sst(s_, .14, .38)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 2.2), (x.shape[1], x.shape[0]))[..., None] * keep
    l = lum(x)[..., None]
    cold = l + (x - l) * (1 - .82 * e)
    cold = cold * ((1 - l) * np.array([.70, .98, 1.04], np.float32) + l * np.array([.93, 1.0, .93], np.float32)) * (1 - .22 * e)
    gold = np.clip(l + (x - l) * .86, 0, 1) * np.array([1.06, .97, .78], np.float32) * (1 - .10 * e)
    y = cold * (1 - m) + gold * m
    y = np.clip(y, 0, 1); y = y + .55 * e * (y * y * (3 - 2 * y) - y) - .035 * e       # crushed, inky contrast
    hl = cv2.GaussianBlur(np.maximum(cv2.resize(y, (y.shape[1] // 6, y.shape[0] // 6), interpolation=cv2.INTER_AREA) - .6, 0), (0, 0), 7)
    y = y + cv2.resize(hl, (y.shape[1], y.shape[0])) * np.array([1.0, .5, .25], np.float32) * .55     # halation
    return np.clip(y, 0, 1).astype(np.float32)
def mono(x, d=1.0):
    l = np.clip(lum(x), 0, 1); l = l + .6 * (l * l * (3 - 2 * l) - l)
    return np.clip(l[..., None] * np.array([.90, 1.0, 1.03], np.float32) * d - .02, 0, 1).astype(np.float32)
def crt(x, t, w=1.0):
    x = np.clip(sat(x, 1.12) * np.array([1.0, 1.0, .94], np.float32) * 1.03 + .02, 0, 1)
    b = cv2.resize(cv2.GaussianBlur(cv2.resize(x, (W // 4, H // 4)), (0, 0), 3), (x.shape[1], x.shape[0]))
    x = x * .72 + b * .42
    ys = np.arange(x.shape[0])[:, None, None]
    x = x * (1 - .20 * w * (np.sin(ys * 2 * np.pi / 6) * .5 + .5))
    x = x * (1 + .10 * np.exp(-(((ys / x.shape[0]) - (t * .23 % 1.3) + .15) / .06) ** 2)) * (1 + .02 * math.sin(t * 50))
    return np.clip(x, 0, 1).astype(np.float32)

def S(t0, t1, clip, src, e=.6, z=(1.0, 1.05), c=(.5, .5, .5, .5), sp=1.0, tr=0, dim=0.0, m='e', keep=1.0):
    return dict(t0=t0, t1=t1, clip=clip, src=src, e=e, z=z, c=c, sp=sp, tr=tr, dim=dim, m=m, keep=keep)
SHOTS = [
 S(0, 1.72, 5, .5, .55, (1.0, 1.05), (.5, .6, .5, .6)),            # Baku from the very first frame
 S(1.72, 3.2, 10, 3.25, .75, (1.0, 1.1), (.42, .42, .42, .40)),
 S(3.2, 4.88, 9, .55, .7, (1.12, 1.2), (.38, .34, .38, .34), sp=.7),
 S(4.88, 7.2, 8, 5.2, .85, (1.5, 1.7), (.40, .37, .37, .36), dim=.1),
 S(7.2, 11.05, 10, 4.7, .9, (1.05, 1.5), (.5, .42, .52, .36), sp=.82, dim=.08),
 S(11.05, 13.85, 2, 0, .6, (1.0, 1.05), tr=.35),
 S(13.85, 16.6, 7, 0, .5, (1.0, 1.05)),
 S(16.6, 18.4, 7, 2.9, .5, (1.5, 1.6), (.47, .60, .47, .60)),
 S(18.4, 21.0, 7, 5.0, .55, (1.9, 2.1), (.52, .62, .52, .62), sp=.8),
 S(21.0, 22.7, 2, 3.2, .65, (1.8, 1.95), (.72, .5, .74, .52)),
 S(22.7, 25.4, 5, 0, .5, (1.35, 1.45), (.55, .66, .55, .66)),
 S(25.4, 28.1, 9, 3.0, .5, (1.0, 1.06)),
 S(28.1, 29.4, 4, 2.4, .5, (1.0, 1.04)),
 S(29.4, 31.85, 12, 1.2, .5, (1.0, 1.06)),
 S(31.85, 34.6, 5, 4.3, .5, (1.05, 1.12), (.5, .62, .5, .62)),
 S(34.6, 36.95, 11, .6, .5, (1.0, 1.05)),
 S(36.95, 38.3, 11, 2.7, .55, (1.75, 1.9), (.64, .62, .66, .62)),
 S(38.3, 40.85, 1, 2.6, .6, (1.35, 1.5), (.3, .5, .3, .48)),
 S(40.85, 44.95, 6, .2, .55, (1.0, 1.08)),
 S(44.95, 47.75, 12, 6.05, .5, (1.0, 1.03), sp=.68, m='raw'),
 S(47.75, 50.6, 6, 4.6, .75, (1.3, 1.45), (.66, .42, .66, .42), dim=.12),
 S(50.6, 54.1, 9, 4.6, .85, (1.25, 1.75), (.38, .33, .38, .30), sp=.6, dim=.12),
 S(55.55, 59.15, 8, .2, .95, (1.1, 1.3), (.4, .42, .5, .38), sp=.75, dim=.22, tr=.7),
 S(59.15, 61.45, 8, 5.6, 1.0, (2.3, 2.7), (.34, .36, .335, .355), sp=.6, dim=.15),
 S(61.45, 65.8, 9, 2.0, .6, m='half'),
 S(65.8, 69.05, 10, 6.4, 1.0, (1.9, 2.7), (.38, .37, .37, .36), sp=.45, dim=.34, m='mono'),
 S(69.05, 71.3, 8, 2.6, 1.0, (2.3, 2.6), (.38, .275, .38, .27), sp=.75, dim=.30, m='mono'),
 S(71.85, 74.35, 3, 2.0, 1.0, (3.4, 3.6), (.9, .14, .9, .14), m='lamp'),
 S(74.35, 80.2, 4, 2.6, 1.0, m='tvroom'),
 S(80.2, 81.95, 1, 4.6, .2, (1.05, 1.1), (.45, .5, .45, .5), m='tv'),
 S(81.95, 83.8, 3, 4.6, .2, (1.0, 1.05), m='tv'),
 S(83.8, 86.62, 12, 1.6, .2, (1.0, 1.12), (.5, .45, .55, .42), sp=.8, m='tv'),
]
OFFT = 86.42                                  # the television is switched off
TVQ = dict(cx=.815, cy=.283, hw=.105, hh=.053)   # screen of the set in clip 4 (fractions), tuned on stills
FIN_OUT, LOGO_IN = 90.2, 90.75

def shot_frame(s, t):
    p = np.clip((t - s['t0']) / (s['t1'] - s['t0']), 0, 1.1); sec = s['src'] + (t - s['t0']) * s['sp']
    q = p * p * (3 - 2 * p) if p < 1 else p
    z = s['z'][0] + (s['z'][1] - s['z'][0]) * p; cx = s['c'][0] + (s['c'][2] - s['c'][0]) * p; cy = s['c'][1] + (s['c'][3] - s['c'][1]) * p
    m = s['m']
    if m == 'half':                            # one face, two lions: the first warm, the second cold
        sl = (t - s['t0'])
        a = view(raw(9, 2.0 + sl * .16), 1.50, .347, .345); b = view(raw(10, 5.6 + sl * .3), 1.62, .372, .405)
        a = eerie(a, .35); b = mono(b, .82)
        x0 = W / 2; k = sst(np.arange(W, dtype=np.float32), x0 - 14, x0 + 14)[None, :, None]
        r = ease((t - s['t0'] - .25) / .9)
        y = a * (1 - k * r) + b * k * r
        return y * (1 - .06 * r)
    if m == 'lamp':                            # a light goes out
        x = view(raw(3, sec), z, cx, cy); y = eerie(x, .8)
        d = 1 - ease((t - 73.15) / .55); fl = 1 - .35 * (math.sin(t * 31) > .55) * (t > 72.55)
        return y * (.02 + .74 * d * fl)
    if m == 'tvroom': return tvroom(s, t)
    x = raw(s['clip'], sec)
    if m == 'tv':
        return crt(view(x, z, cx, cy), t)
    if m == 'raw':
        y = view(x, z, cx, cy); return mono(y, 1.0)
    y = view(x, z, cx, cy)
    y = mono(y) if m == 'mono' else eerie(y, s['e'], s['keep'])
    return y * (1 - s['dim'])

def happy(t):
    return raw(11, .4 + (t - 77) * 1.0)
def tvroom(s, t):
    room = eerie(raw(4, 3.0 + (t - s['t0']) * .25), 1.0, .55) * .58
    on = 77.02
    x0, y0 = TVQ['cx'] * W, TVQ['cy'] * H; hw, hh = TVQ['hw'] * W, TVQ['hh'] * H
    big = np.array(room)
    # rounded-tube mask
    u = (XX - x0) / hw; v = (YY - y0) / hh
    msk = 1 - sst((np.abs(u) ** 6 + np.abs(v) ** 6) ** (1 / 6), .94, 1.03); msk = msk[..., None].astype(np.float32)
    p = ease((t - 77.7) / 2.5); z = 2.7 * (max(W / (2 * hw), H / (2 * hh)) / 2.7 * 1.02) ** (p ** 1.25) if t > 77.7 else 2.7 - .2 * (1 - ease((t - s['t0']) / 2.6))
    if t < on:
        big = big * (1 - msk) + msk * np.array([.012, .016, .018], np.float32)
        return view(big, z, TVQ['cx'], TVQ['cy'])
    g = ease((t - on) / .22) * (1 + .5 * math.exp(-(t - on) * 9))
    # picture is composited AFTER the zoom so it stays sharp
    lit = np.exp(-(((XX - x0) / 420) ** 2 + ((YY - y0) / 460) ** 2))[..., None] * np.array([.42, .56, .66], np.float32) * .22 * g * (1 + .12 * math.sin(t * 23))
    bg = view(np.clip(big + lit, 0, 1), z, TVQ['cx'], TVQ['cy'])
    mz = view(np.repeat(msk, 3, 2), z, TVQ['cx'], TVQ['cy'])
    sc = z; hwz, hhz = hw * sc, hh * sc
    hwc = W / sc / 2; hhc = H / sc / 2
    pxc = min(max(x0, hwc), W - hwc); pyc = min(max(y0, hhc), H - hhc)
    sx, sy = W / 2 + (x0 - pxc) * sc, H / 2 + (y0 - pyc) * sc
    src = happy(t); srcy = src
    k = max(2 * hwz / W, 2 * hhz / H)                      # cover the tube
    M = np.array([[k, 0, sx - .5 * W * k], [0, k, sy - (.5 + .06 * (1 - p)) * H * k]], np.float32)
    pic = cv2.warpAffine(srcy, M, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    pic = crt(np.clip(pic, 0, 1), t, .8)
    return np.clip(bg * (1 - mz) + pic * mz * min(g, 1.3), 0, 1)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)

# ---------------- static layers ----------------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
RAD = np.sqrt(((xx - W / 2) / (W * .78)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
VIG = np.clip((RAD - .45) / .75, 0, 1) ** 1.6
BOT = (np.clip((yy - 1080) / 620, 0, 1) ** 1.3 * .62)[..., None]
TOP = (np.clip((560 - yy) / 560, 0, 1) ** 1.4)[..., None]
rng = np.random.default_rng(7)
DITHER = ((rng.random((H, W, 1)) - .5) / 255.).astype(np.float32)
LEAK = np.exp(-(((xx - W / 2) / 620) ** 2 + ((yy - H * .42) / 1100) ** 2))[..., None] * np.array([1.0, .58, .24], np.float32)

def ease(p): p = min(max(p, 0), 1); return p * p * (3 - 2 * p)
def eout(p): p = min(max(p, 0), 1); return 1 - (1 - p) ** 3

# ---------------- text ----------------
_fc = {}
def font(path, size):
    if (path, size) not in _fc: _fc[(path, size)] = ImageFont.truetype(path, size)
    return _fc[(path, size)]

def text_img(txt, path, size, color, track=0, shadow=.75, blur=9):
    f = font(path, size)
    widths = [f.getlength(ch) for ch in txt] if track else None
    tw = int(sum(widths) + track * (len(txt) - 1)) if track else int(f.getlength(txt))
    asc, desc = f.getmetrics(); pad = 40
    im = Image.new('L', (tw + pad * 2, asc + desc + pad * 2), 0)
    d = ImageDraw.Draw(im)
    if track:
        x = pad
        for ch, wd in zip(txt, widths):
            d.text((x, pad), ch, font=f, fill=255); x += wd + track
    else:
        d.text((pad, pad), txt, font=f, fill=255)
    a = np.asarray(im, np.float32) / 255.
    sh = np.asarray(im.filter(ImageFilter.GaussianBlur(blur)), np.float32) / 255.
    sh = np.clip(sh * 1.9, 0, 1) * shadow
    sh = np.roll(sh, 3, axis=0)
    return dict(a=a, sh=sh, col=np.array(color, np.float32) / 255., w=tw, h=asc + desc, pad=pad, asc=asc)

def blit(fr, ti, x, y, op=1.0):
    """x,y = top-left of text box (without pad)"""
    if op <= 0.003: return
    x0 = int(round(x)) - ti['pad']; y0 = int(round(y)) - ti['pad']
    a = ti['a']; sh = ti['sh']; h, w = a.shape
    xa, ya = max(x0, 0), max(y0, 0); xb, yb = min(x0 + w, W), min(y0 + h, H)
    if xa >= xb or ya >= yb: return
    a = a[ya - y0:yb - y0, xa - x0:xb - x0, None] * op; sh = sh[ya - y0:yb - y0, xa - x0:xb - x0, None] * op
    reg = fr[ya:yb, xa:xb]
    reg *= (1 - sh)
    reg[:] = reg * (1 - a) + ti['col'] * a

# subtitles
SUB_SIZE = 70; SUB_Y = 1390; SUB_MAXW = 950; LINE_H = 92
SUBS = []
for ci, ch in enumerate(CHUNKS[:-1]):
    if ci in SKIP_SUBS: continue
    words = []
    for w, t, hl in ch:
        dim = text_img(w, F_INTB if hl else F_INT, SUB_SIZE, GOLD if hl else IVORY)
        words.append(dict(ti=dim, t=t + OFF, hl=hl))
    sp = font(F_INT, SUB_SIZE).getlength(' ')
    lines = [[]]; cw = 0
    for wd in words:
        if lines[-1] and cw + sp + wd['ti']['w'] > SUB_MAXW:
            lines.append([]); cw = 0
        cw += (sp if lines[-1] else 0) + wd['ti']['w']; lines[-1].append(wd)
    for wd, (w0, _, _) in zip(words, ch): wd['gap'] = 0 if w0.endswith('–') else sp
    if len(lines) == 2 and len(lines[1]) == 1 and len(lines[0]) > 2:   # avoid orphan
        lines[1].insert(0, lines[0].pop())
    ytop = SUB_Y - len(lines) * LINE_H / 2
    for li, ln in enumerate(lines):
        lw = sum(w['ti']['w'] + w['gap'] for w in ln) - ln[-1]['gap']; x = (W - lw) / 2
        for wd in ln:
            wd['x'] = x; wd['y'] = ytop + li * LINE_H; x += wd['ti']['w'] + wd['gap']
    t_in = ch[0][1] + OFF - .10
    t_out = CHUNKS[ci + 1][0][1] + OFF - .10 if ci + 1 < len(CHUNKS) - 1 else CHUNK_END[ci] + OFF + .25
    t_out = min(t_out, CHUNK_END[ci] + OFF + .55)
    SUBS.append(dict(words=words, t_in=t_in, t_out=t_out))

def draw_subs(fr, t):
    for s in SUBS:
        if s['t_in'] <= t < s['t_out']:
            a_in = eout((t - s['t_in']) / .16); a_out = 1 - ease((t - (s['t_out'] - .10)) / .10)
            op = a_in * a_out; dy = (1 - a_in) * 12
            for wd in s['words']:
                k = ease((t - (wd['t'] - .06)) / .14)
                blit(fr, wd['ti'], wd['x'], wd['y'] + dy, op * (.42 + .58 * k))




def T(txt, path, size, col, cx, y, t_in, t_out, track=0, fi=.4, fo=.35, top=True, align='c', op=1.0):
    return dict(ti=text_img(txt, path, size, col, track, shadow=.9, blur=14), cx=cx, y=y, t_in=t_in, t_out=t_out, fi=fi, fo=fo, top=top, align=align, op=op)
V = lambda vo: vo + OFF
BLOOD = (196, 44, 36)
TITLES = [
 T('BAKI · REAL HADİSƏ', F_INTB, 32, GOLD, 540, 262, -1, 3.05, track=14, fi=.01, fo=.2),
 T('Bu ailəyə', F_PLAYI, 92, IVORY, 540, 298, -1, 3.05, fi=.01, fo=.2),
 T('NƏ OLDU?', F_PLAYB, 150, GOLD, 540, 392, -1, 3.05, fi=.01, fo=.2),
 T('BAKI ZOOPARKI', F_INTB, 32, GOLD, 540, 280, V(11.5), 13.7, track=16),
 T('Kinq', F_PLAYI, 190, GOLD, 540, 300, V(18.96), 20.95, fi=.5),
 T('BÜTÜN', F_INTB, 32, GOLD, 540, 270, V(42.14), 44.8, track=22),
 T('Sovet İttifaqında', F_PLAYI, 92, IVORY, 540, 312, V(42.44), 44.8),
 T('1973', F_PLAYB, 230, IVORY, 540, 270, V(47.79), 50.6, fi=.25),
 T('Kinq', F_PLAYI, 190, IVORY, 540, 300, V(59.64), 61.35, fi=.5, op=.9),
 T('BİRİNCİ', F_INTB, 40, GOLD, 270, 300, 61.6, 65.65, track=12),
 T('İKİNCİ', F_INTB, 40, IVORY, 810, 300, 61.95, 65.65, track=12),
 T('24 NOYABR', F_INTB, 40, IVORY, 540, 292, V(67.71), 69.05, track=20),
 T('1980', F_PLAYB, 240, BLOOD, 540, 330, V(65.86), 69.05, fi=.2),
 T('Roman', F_PLAYI, 120, IVORY, 540, 1010, V(72.5), 74.25, fi=.5, top=False),
 T('14 YAŞ', F_INTB, 34, GOLD, 540, 1172, V(72.6), 74.25, track=20, top=False),
]
GOLDF = np.array(GOLD, np.float32) / 255.
FIN = [(text_img(w, F_PLAYI, 104, IVORY, shadow=0), V(t)) for w, t in [('kadr', 86.97), ('xaricində', 87.26), ('qaldı.', 87.82)]]
fsp = 30; fw = sum(f[0]['w'] for f in FIN) + fsp * 2
lg = np.asarray(Image.open('src/logo.png').convert('RGBA'), np.float32)[402 - 14:558 + 14, 126 - 14:833 + 14] / 255.
def logo_img(wd):
    r = cv2.resize(lg, (wd, int(lg.shape[0] * wd / lg.shape[1])), interpolation=cv2.INTER_AREA); a = r[..., 3]
    sh = np.clip(cv2.GaussianBlur(a, (0, 0), wd / 40.) * 1.5, 0, 1) * .55
    return dict(a=np.pad(a, 40), sh=np.pad(sh, 40), col=np.array([1, 1, 1], np.float32) * .98, w=wd, h=r.shape[0], pad=40)
LOGO_S = logo_img(264); LOGO_B = logo_img(700)
HITS = [(3.2, .10), (47.89, .16), (53.06, .5), (65.96, .22), (70.66, .30)]      # exposure pops on the story's blows

def render(t, gi):
    act = [s for s in SHOTS if s['t0'] <= t < s['t1']]; cur = act[-1] if act else None
    if cur is None: fr = np.zeros((H, W, 3), np.float32)
    else:
        if cur['clip'] == 9 and 53.06 <= t < 54.1:          # Kinq is killed: the picture stops and the colour leaves it
            fr = shot_frame(cur, 53.06); k = ease((t - 53.06) / .5); fr = fr * (1 - k) + mono(fr, .8) * k; fr = fr * (1 - ease((t - 53.45) / .6))
        else: fr = shot_frame(cur, t)
        if cur['tr'] and t - cur['t0'] < cur['tr']:
            i = SHOTS.index(cur); k = ease((t - cur['t0']) / cur['tr']); pv = SHOTS[i - 1]
            fr = fr * k + (shot_frame(pv, t) * (1 - k) if pv['t1'] >= cur['t0'] - .02 else 0)
        for h0, a in HITS:
            if h0 <= t < h0 + .3: fr = fr + (1 - fr) * a * (1 - (t - h0) / .3) ** 2
        tense = cur['m'] in ('mono', 'half') or 55.5 < t < 61.4
        if tense: fr = fr * (1 - .10 * (math.sin(t * 17) * math.sin(t * 5.3) > .45))     # failing light
        fr = fr * (1 - (.52 if cur['m'] not in ('tv', 'tvroom') else .34) * VIG)[..., None]
        fr = fr + DITHER                                        # no film grain (user rule): only an invisible 1/255 dither against banding
        fr *= 1 - BOT * 1.05
        ta = 0.0
        for tt in TITLES:
            if tt['top'] and tt['t_in'] <= t < tt['t_out']: ta = max(ta, ease((t - tt['t_in']) / .5) * (1 - ease((t - (tt['t_out'] - .35)) / .35)))
        fr *= 1 - TOP * (.32 + .34 * ta)
    if t >= OFFT and cur is not None:                         # cathode-ray collapse: line, dot, nothing
        d = t - OFFT
        if d < .13: sy, sx, br = max(1 - ease(d / .13), .004), 1.0, 1 + 2.2 * d / .13
        else: sy, sx, br = .004, max(1 - ease((d - .13) / .07), .01), 3.2
        M = np.array([[sx, 0, W / 2 * (1 - sx)], [0, sy, H / 2 * (1 - sy)]], np.float32)
        ln = cv2.warpAffine(np.clip(fr, 0, 1).astype(np.float32), M, (W, H), flags=cv2.INTER_AREA) * br
        if d >= .08: cv2.ellipse(ln, (W // 2, H // 2), (max(int(W / 2 * sx), 5), 4), 0, 0, 360, (1, 1, 1), -1, cv2.LINE_AA)
        fr = ln + cv2.resize(cv2.GaussianBlur(cv2.resize(ln, (W // 4, H // 4)), (0, 0), 7), (W, H)) * .8
    elif 86.6 <= t < 87.0:                                   # phosphor afterglow
        g = math.exp(-(t - 86.6) * 11); fr = fr + (np.exp(-(((XX - 540) / 60) ** 2 + ((YY - 960) / 26) ** 2)) * g * .8)[..., None]
    fr = np.ascontiguousarray(np.clip(fr, 0, 1), np.float32)
    if 61.45 <= t < 65.8:
        k = ease((t - 61.7) / .9); hh = int(700 * k); fr[960 - hh:960 + hh, 539:541] = fr[960 - hh:960 + hh, 539:541] * .4 + GOLDF * .5
    for tt in TITLES:
        if tt['t_in'] <= t < tt['t_out']:
            a = eout((t - tt['t_in']) / tt['fi']); o = 1 - ease((t - (tt['t_out'] - tt['fo'])) / tt['fo']); w = tt['ti']['w']
            blit(fr, tt['ti'], tt['cx'] - w / 2, tt['y'] + (1 - a) * 14, a * o * tt['op'])
    if t < OFFT: draw_subs(fr, t)
    if t >= FIN[0][1] - .1:
        x = (W - fw) / 2; out = 1 - ease((t - FIN_OUT) / .6)
        for ti, tw in FIN:
            a = ease((t - (tw - .08)) / .5); blit(fr, ti, x, 880 + (1 - a) * 10, a * out); x += ti['w'] + fsp
    if t < OFFT: blit(fr, LOGO_S, (W - LOGO_S['w']) / 2, 148, .92)
    if t >= LOGO_IN:
        o = 1 - ease((t - (DUR - .9)) / .85); a = ease((t - LOGO_IN) / 1.1) * o; ly = (H - LOGO_B['h']) / 2 - 10
        blit(fr, LOGO_B, (W - LOGO_B['w']) / 2, ly, a)
        ln = ease((t - LOGO_IN - .65) / 1.0); y0 = int(ly + LOGO_B['h'] + 34); hw = int(150 * ln)
        if hw: fr[y0:y0 + 2, 540 - hw:540 + hw] = GOLDF * .8 * o
    return np.clip(fr, 0, 1)

if __name__ == '__main__':
    out, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); cv2.setNumThreads(1)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '1',
                           '-crf', '14', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', out], stdin=subprocess.PIPE)
    for i in range(a, b): ff.stdin.write((render(i / FPS, i) * 255 + .5).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
