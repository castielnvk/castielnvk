import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from common import *
PF = 'fonts/package/%s/PlayfairDisplay_%s.ttf'
F_PLAYI = PF % ('500Medium_Italic', '500Medium_Italic'); F_PLAYB = PF % ('700Bold', '700Bold')
F_INT = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'; F_INTB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
IVORY = (240, 238, 234); GOLD = (238, 74, 56)          # blood red instead of the usual gold, only in this film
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
    tw = int(sum(widths) + track * (len(txt) - 1)) if track else int(f.getlength(txt, features=['lnum']))
    asc, desc = f.getmetrics(); pad = 40
    im = Image.new('L', (tw + pad * 2, asc + desc + pad * 2), 0)
    d = ImageDraw.Draw(im)
    if track:
        x = pad
        for ch, wd in zip(txt, widths):
            d.text((x, pad), ch, font=f, fill=255); x += wd + track
    else:
        d.text((pad, pad), txt, font=f, fill=255, features=['lnum'])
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
for ci, ch in enumerate(CHUNKS[:-2]):
    words = []
    for w, t, hl in ch:
        dim = text_img(w, F_INTB if hl else F_INT, SUB_SIZE, GOLD if hl else IVORY)
        words.append(dict(ti=dim, t=V(t), hl=hl))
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
    t_in = V(ch[0][1]) - .10
    t_out = V(CHUNKS[ci + 1][0][1]) - .10 if ci + 1 < len(CHUNKS) - 2 else V(CHUNK_END[ci]) + .25
    t_out = min(t_out, V(CHUNK_END[ci]) + .55)
    SUBS.append(dict(words=words, t_in=t_in, t_out=t_out))

def draw_subs(fr, t):
    for s in SUBS:
        if s['t_in'] <= t < s['t_out']:
            a_in = eout((t - s['t_in']) / .16); a_out = 1 - ease((t - (s['t_out'] - .10)) / .10)
            op = a_in * a_out; dy = (1 - a_in) * 12
            for wd in s['words']:
                k = ease((t - (wd['t'] - .06)) / .14)
                blit(fr, wd['ti'], wd['x'], wd['y'] + dy, op * (.42 + .58 * k))




