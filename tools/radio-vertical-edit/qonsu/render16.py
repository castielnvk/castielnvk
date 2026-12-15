# Template A (purple diagonal cinema) renderer: speaker-only camera, comic subtitles, meme cards, graphs.
import os, sys, math, json, subprocess, functools, random, wave
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edit16 as E
S = '/tmp/claude-0/s/567811861160/scratchpad'; A = f'{S}/assets'; MEM = f'{S}/memes'
SRC = '/workspace/castielnvk/src_dl7/insta.mp4'; MZ = f'{S}/w17/mz.mp4'
W, H, FPS = 1080, 1920, 30
VY, VH = 300, 1360                      # video area (source frames)
CARD = (22, 488, 1036, 984)             # framed camera card x,y,w,h (shows the whole camera box)
BW = 1430                               # scaled box width (both cams), height = VH
BANG = f'{A}/Bangers.ttf'; IR = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
ISB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'; IXB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
@functools.lru_cache(None)
def F(p, s): return ImageFont.truetype(p, s)
INDIGO = (56, 15, 155); VIOLET = (140, 31, 207); MAGENTA = (200, 40, 180)
BAR = (110, 43, 253); BAR_HI = (140, 85, 243); BAR_LINE = (160, 120, 255); YEL = (255, 230, 0)
BLK = (15, 10, 25); WHT = (255, 255, 255); RED = (235, 45, 70); GRN = (60, 200, 90); CYA = (40, 200, 240)
SL = 150; ANG = math.degrees(math.atan2(SL, W))
def UP(s): return s.replace('i', 'İ').replace('ı', 'I').upper()

# ---------------- static layers ----------------
def hgrad(w, h, c0, c1, c2=None):
    x = np.linspace(0, 1, w)[None, :, None]
    if c2 is None: arr = np.array(c0)*(1-x)+np.array(c1)*x
    else: arr = np.where(x < 0.5, np.array(c0)*(1-2*x)+np.array(c1)*2*x, np.array(c1)*(2-2*x)+np.array(c2)*(2*x-1))
    arr = np.repeat(arr, h, 0); return Image.fromarray(np.dstack([arr, np.full((h, w, 1), 255)]).astype(np.uint8), 'RGBA')
def poly_layer(poly, fill_img):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    l = fill_img.copy(); l.putalpha(Image.fromarray(np.minimum(np.asarray(fill_img.split()[3]), np.asarray(m)))); return l
def logo(name, h):
    lg = Image.open(f'{A}/logo_{name}.png').convert('RGBA'); return lg.resize((round(lg.size[0]*h/lg.size[1]), h), Image.LANCZOS)
def sparkle(d, x, y, r, col=(255, 225, 150, 235)):
    d.polygon([(x, y-r), (x+r*0.22, y-r*0.22), (x+r, y), (x+r*0.22, y+r*0.22), (x, y+r), (x-r*0.22, y+r*0.22), (x-r, y), (x-r*0.22, y-r*0.22)], fill=col)
def rot_text(text, font, fill, angle):
    bb = font.getbbox(text); t = Image.new('RGBA', (bb[2]-bb[0]+40, bb[3]-bb[1]+30), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((20-bb[0], 15-bb[1]), text, font=font, fill=fill); return t.rotate(angle, Image.BICUBIC, expand=True)

GRAD = hgrad(W, H, INDIGO, VIOLET, MAGENTA)
BG = np.asarray(GRAD.convert('RGB')).astype(np.float32)
def topic_img(style):
    txt = UP(E.TOPIC)
    if style == 'A':   # yellow comic chip + white comic text
        f = F(BANG, 42); chip_f = F(BANG, 36)
        cw = int(chip_f.getlength('MÖVZU'))+28; ch = 48
        tw = int(f.getlength(txt))+30
        im = Image.new('RGBA', (cw+tw+40, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rectangle([5, 21, cw+5, 21+ch], fill=BLK+(255,)); d.rectangle([0, 16, cw, 16+ch], fill=YEL+(255,), outline=BLK+(255,), width=4)
        d.text((cw/2, 16+ch/2+2), 'MÖVZU', font=chip_f, fill=BLK, anchor='mm')
        x = cw+16; y = 40
        d.text((x+3, y+4), txt, font=f, fill=BLK, anchor='lm', stroke_width=5, stroke_fill=BLK)
        d.text((x, y), txt, font=f, fill=WHT, anchor='lm', stroke_width=5, stroke_fill=BLK)
        return im
    else:              # bold Montserrat, yellow MÖVZU, emoji
        f = F(f'{A}/Montserrat-900.ttf', 34); g = F(f'{A}/Montserrat-900.ttf', 34)
        a = 'MÖVZU:'; aw = g.getlength(a+' '); tw = f.getlength(txt)
        im = Image.new('RGBA', (int(aw+tw+90), 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for dx, dy in ((2, 3),):
            d.text((10+dx, 40+dy), a, font=g, fill=(20, 5, 50, 180), anchor='lm'); d.text((10+aw+dx, 40+dy), txt, font=f, fill=(20, 5, 50, 180), anchor='lm')
        d.text((10, 40), a, font=g, fill=YEL, anchor='lm'); d.text((10+aw, 40), txt, font=f, fill=WHT, anchor='lm')
        e = Image.open(f'{A}/emoji/1f621.png').convert('RGBA').resize((52, 52), Image.LANCZOS); im.alpha_composite(e, (int(10+aw+tw+14), 14))
        return im
def build_overlay():
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for x, y, r in [(40, 1860, 14), (1040, 1590, 12), (1010, 1880, 14), (60, 1895, 10), (990, 225, 12), (40, 110, 9)]: sparkle(d, x, y, r)
    s = logo('show', 115); a = logo('araz_white', 66)
    for L_, pos in [(s, (71, 132)), (a, (W-71-a.size[0], 163))]:
        pad = 40; big = Image.new('L', (L_.size[0]+2*pad, L_.size[1]+2*pad), 0); big.paste(L_.split()[3], (pad, pad))
        al = big.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(16)).point(lambda v: min(255, v*230//255))
        sh = Image.new('RGBA', big.size, (25, 8, 60, 255)); sh.putalpha(al); ov.alpha_composite(sh, (pos[0]-pad, pos[1]-pad+3)); ov.alpha_composite(L_, pos)
    return ov
CARD_BACK = None
def build_bar():
    b = hgrad(W, 186, BAR, BAR_HI); d = ImageDraw.Draw(b); d.line([(0, 1), (W, 1)], fill=BAR_LINE+(255,), width=3); d.line([(0, 184), (W, 184)], fill=BAR_LINE+(255,), width=3)
    return np.asarray(b)
BARIMG = None
def caption_active(t):
    return max([min(1, (t-c['t0']+0.15)/0.15, (c['t1']+0.15-t)/0.15) for c in CAPS if c['t0']-0.15 <= t <= c['t1']+0.15] or [0])
def build_strip():
    st = hgrad(W, 80, BAR, BAR_HI); d = ImageDraw.Draw(st); d.line([(0, 1), (W, 1)], fill=BAR_LINE+(255,), width=3); d.line([(0, 77), (W, 77)], fill=BAR_LINE+(255,), width=3)
    t = topic_img('A')
    if t.size[0] > W-40: t = t.resize((W-40, int(t.size[1]*(W-40)/t.size[0])), Image.LANCZOS)
    st.alpha_composite(t, (int(W/2-t.size[0]/2), int(40-t.size[1]/2)))
    return np.asarray(st)
STRIP = None
OV = build_overlay(); OVA = np.asarray(OV).astype(np.float32); OV_A = OVA[..., 3:4]/255.; OV_RGB = OVA[..., :3]
# where the overlay is fully opaque the video is never seen; precompute

def _card_back():
    cw, ch = CARD[2], CARD[3]; b = 17
    im = Image.new('RGBA', (cw+2*b+18, ch+2*b+20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([16, 18, cw+2*b+16, ch+2*b+18], fill=(15, 10, 25, 200))
    d.rectangle([0, 0, cw+2*b, ch+2*b], fill=(255, 255, 255, 255), outline=(15, 10, 25, 255), width=6)
    return np.asarray(im)
def blend(dst, rgba, x, y, op=1.0):
    """alpha-blend an RGBA uint8/float array into dst (float32 HxWx3) at x,y"""
    h, w = rgba.shape[:2]; x = int(round(x)); y = int(round(y))
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x+w), min(H, y+h)
    if x1 <= x0 or y1 <= y0: return
    src = rgba[y0-y:y1-y, x0-x:x1-x].astype(np.float32)
    a = src[..., 3:4]/255.*op
    dst[y0:y1, x0:x1] = dst[y0:y1, x0:x1]*(1-a)+src[..., :3]*a
def pil_blend(dst, im, cx, cy, op=1.0, scale=1.0, rot=0.0):
    if scale != 1.0: im = im.resize((max(1, int(im.size[0]*scale)), max(1, int(im.size[1]*scale))), Image.BILINEAR)
    if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
    blend(dst, np.asarray(im), cx-im.size[0]/2, cy-im.size[1]/2, op)

def pop(t, t0, t1, din=0.22, dout=0.14):
    """scale/opacity for sticker pop-in / pop-out"""
    if t < t0 or t > t1: return 0, 0
    a = (t-t0)/din
    if a < 1: s = 0.35+0.65*(1-(1-a)**3)+0.12*math.sin(a*math.pi)
    else: s = 1.0
    b = (t1-t)/dout
    if b < 1: s *= 0.6+0.4*b; return s, b
    return s, min(1, a*2)

# ---------------- comic text ----------------
@functools.lru_cache(4096)
def comic_word(w, size, col, stroke=7, shadow=6):
    f = F(BANG, size); bb = f.getbbox(w, stroke_width=stroke)
    im = Image.new('RGBA', (bb[2]-bb[0]+shadow+16, bb[3]-bb[1]+shadow+16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ox, oy = 8-bb[0], 8-bb[1]
    d.text((ox+shadow, oy+shadow), w, font=f, fill=BLK, stroke_width=stroke, stroke_fill=BLK)
    d.text((ox, oy), w, font=f, fill=col, stroke_width=stroke, stroke_fill=BLK)
    return im

# ---------------- captions ----------------
def load_words():
    out = []
    for fn in ('trC.json', 'trA.json', 'trB.json'):
        p = f'{S}/w16/{fn}'
        if os.path.exists(p):
            out.append([w for s in json.load(open(p)) for w in s['w']])
    return out
TRW = load_words()
def speech_span(s0, s1):
    for src in TRW:
        ws = [w for w in src if w[0] >= s0-0.25 and w[0] < s1]
        if ws: return max(s0, ws[0][0]), min(s1, max(w[1] for w in ws))
    return s0, s1
def norm(w): return ''.join(c for c in w.lower() if c.isalnum())
CAPS = []
for s0, s1, spk, text, hi in E.CAPS:
    words = text.split(); a, b = speech_span(s0, s1)
    L = np.cumsum([0]+[len(w)+2 for w in words]); ts = [a+(b-a)*L[i]/L[-1] for i in range(len(words))]
    chunks = []; cur = []
    for i, w in enumerate(words):
        if cur and (len(cur) >= 5 or sum(len(words[j])+1 for j in cur)+len(w) > 30): chunks.append(cur); cur = []
        cur.append(i)
        if w[-1] in '.?!' and len(cur) >= 2 and i < len(words)-1: chunks.append(cur); cur = []
    if cur:
        if len(cur) == 1 and chunks and len(chunks[-1]) <= 3: chunks[-1] += cur
        else: chunks.append(cur)
    his = {norm(h) for h in hi}
    for j, ch in enumerate(chunks):
        c0 = s0 if j == 0 else ts[ch[0]]
        c1 = ts[chunks[j+1][0]]-0.02 if j+1 < len(chunks) else s1+0.35
        CAPS.append(dict(t0=c0, t1=c1, spk=spk, words=[(words[i], ts[i], norm(words[i]) in his) for i in ch]))
CAPS.sort(key=lambda c: c['t0'])
for j, c in enumerate(CAPS):
    if j+1 < len(CAPS): c['t1'] = min(c['t1'], CAPS[j+1]['t0']-0.02)

CAP_CY = 1715
def draw_tags(dst, t):
    for a, b in E.PHONE:
        if a-0.1 <= t <= b+0.3:
            op = min(1, (t-a+0.1)/0.2, (b+0.3-t)/0.2); tag = tag_img('📞', 'ZƏNG · ŞƏFƏQ XANIM')
            pil_blend(dst, tag, 40+tag.size[0]/2, 1856, op)
    a, k = shot_at(t)
    if k == 'MZ':
        tag = tag_img(None, 'MƏZAHİR DAYI'); pil_blend(dst, tag, 40+tag.size[0]/2, 1856, min(1, (t-a)/0.2))
def draw_caption(dst, t, big=False):
    for c in CAPS:
        if not (c['t0'] <= t <= c['t1']): continue
        size = 80 if big else 64
        imgs = [comic_word(UP(w), size, YEL if h else WHT) for w, _, h in c['words']]
        sp = -8; maxw = 960; lines = [[]]; lw = 0
        for k, im in enumerate(imgs):
            if lines[-1] and lw+im.size[0] > maxw: lines.append([]); lw = 0
            lines[-1].append(k); lw += im.size[0]+sp
        lh = 90 if big else 74; top = CAP_CY-lh*len(lines)/2
        out = (c['t1']-t)/0.12
        for li, ln in enumerate(lines):
            tw = sum(imgs[k].size[0] for k in ln)+sp*(len(ln)-1); x = W/2-tw/2
            for k in ln:
                a = min(1, (t-c['t0'])/0.16+0.0); a = max(0, a-0.04*k*0); sc = 0.6+0.4*a+0.12*math.sin(a*math.pi)
                pil_blend(dst, imgs[k], x+imgs[k].size[0]/2, top+li*lh+lh/2, min(1, a*1.6)*min(1, out), sc)
                x += imgs[k].size[0]+sp

@functools.lru_cache(16)
def tag_img(icon, text):
    f = F(ISB, 30); tw = f.getlength(text); em = 44 if icon else 0
    w = int(tw+56+(em+12 if em else 0)); h = 62
    im = Image.new('RGBA', (w+10, h+10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([5, 7, w+5, h+7], 14, fill=(20, 5, 50, 120))
    g = hgrad(w, h, BAR, BAR_HI); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w-1, h-1], 14, fill=255); g.putalpha(m)
    im.alpha_composite(g, (0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w-1, h-1], 14, outline=BAR_LINE+(255,), width=2)
    x = 28
    if icon:
        e = Image.open(f'{A}/emoji/1f4de.png').convert('RGBA').resize((em, em), Image.LANCZOS); im.alpha_composite(e, (x-6, (h-em)//2)); x += em+6
    d.text((x, h/2), text, font=f, fill=WHT, anchor='lm')
    return im

# ---------------- comic cards ----------------
def card_frame(inner, border=12, outline=5, shadow=(12, 14)):
    w, h = inner.size
    im = Image.new('RGBA', (w+2*border+2*outline+shadow[0]+4, h+2*border+2*outline+shadow[1]+4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    W2, H2 = w+2*border+2*outline, h+2*border+2*outline
    d.rectangle([shadow[0], shadow[1], shadow[0]+W2, shadow[1]+H2], fill=BLK+(255,))
    d.rectangle([0, 0, W2, H2], fill=WHT+(255,), outline=BLK+(255,), width=outline)
    im.alpha_composite(inner, (border+outline, border+outline)); d.rectangle([border+outline-3, border+outline-3, border+outline+w+2, border+outline+h+2], outline=BLK+(255,), width=4)
    return im

@functools.lru_cache(None)
def meme_frames(name, width):
    p = f'{MEM}/v/{name}.mp4'
    w0, h0 = [int(v) for v in subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.split(',')[:2]]
    width = int(min(width, 380*w0/h0)//2*2)
    h = int(round(width*h0/w0/2)*2)
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'fps=30,scale={width}:{h}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True).stdout
    fr = np.frombuffer(b, np.uint8).reshape(-1, h, width, 4)
    return [card_frame(Image.fromarray(f.copy())) for f in fr]

def side(t0, cx, rot):
    k = shot_at(t0+0.05)[1]
    if k == 'L': return W-cx, -rot
    return cx, rot
def gag_y(t0, cy):
    return 700 if shot_at(t0+0.05)[1] == 'B' else cy
def gag_x(t0, cx):
    return 870 if shot_at(t0+0.05)[1] == 'B' else cx
def draw_memes(dst, t):
    for t0, t1, name, cx, cy, w, rot, snd, g, label in E.MEMES:
        s, op = pop(t, t0, t1); cx, rot = side(t0, cx, rot); cy = gag_y(t0, cy); cx = gag_x(t0, cx)
        if s <= 0: continue
        if shot_at(t0+0.05)[1] == 'B': w = min(w, 320)
        frs = meme_frames(name, w); fr = frs[int((t-t0)*30) % len(frs)]
        pil_blend(dst, fr, cx, cy, op, s, rot)
        if label:
            pil_blend(dst, label_img(label), W/2, 1470, op, s)

@functools.lru_cache(16)
def label_img(text):
    lines = text.split('\n'); ims = [comic_word(UP(l), 54, YEL) for l in lines]
    w = max(i.size[0] for i in ims); h = sum(i.size[1] for i in ims)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); y = 0
    for i in ims: im.alpha_composite(i, ((w-i.size[0])//2, y)); y += i.size[1]
    return im

# ---------------- graphs ----------------
def panel(w, h, title, bg=(255, 250, 235)):
    im = Image.new('RGBA', (w, h), bg+(255,)); d = ImageDraw.Draw(im)
    for yy in range(0, h, 18):
        for xx in range(0, w, 18): d.ellipse([xx-1.6, yy-1.6, xx+1.6, yy+1.6], fill=(238, 228, 205, 255))
    tt = comic_word(UP(title), 46, YEL, stroke=6, shadow=4); im.alpha_composite(tt, ((w-tt.size[0])//2, 8))
    return im, d

def gauge_img(p):
    im, d = panel(420, 290, 'Əsəb-metr')
    cx, cy, r = 210, 250, 150
    segs = [(GRN, 180, 240), (YEL, 240, 300), (RED, 300, 360)]
    for col, a0, a1 in segs: d.pieslice([cx-r, cy-r, cx+r, cy+r], a0, a1, fill=col+(255,), outline=BLK+(255,), width=5)
    d.pieslice([cx-r+46, cy-r+46, cx+r-46, cy+r-46], 180, 360, fill=(255, 250, 235, 255), outline=BLK+(255,), width=5)
    ang = math.radians(180+170*p)
    d.line([(cx, cy), (cx+(r-20)*math.cos(ang), cy+(r-20)*math.sin(ang))], fill=BLK+(255,), width=10)
    d.ellipse([cx-16, cy-16, cx+16, cy+16], fill=BLK+(255,))
    e = Image.open(f'{A}/emoji/{"1f621" if p > 0.7 else "1f610"}.png').convert('RGBA').resize((64, 64), Image.LANCZOS); im.alpha_composite(e, (340, 200))
    return card_frame(im, 6, 5, (10, 12))

def toz_img(p):
    im, d = panel(440, 200, 'Toz səviyyəsi')
    x0, y0, x1, y1 = 30, 100, 410, 150
    d.rectangle([x0, y0, x1, y1], fill=WHT+(255,), outline=BLK+(255,), width=5)
    fw = int((x1-x0-10)*p)
    for k in range(0, fw, 22): d.polygon([(x0+5+k, y1-5), (x0+5+k+12, y0+5), (x0+5+min(fw, k+22), y0+5), (x0+5+min(fw, k+22)-12, y1-5)], fill=(150, 110, 70, 255))
    d.text((220, 178), f'{int(p*100)}%', font=F(BANG, 40), fill=BLK, anchor='mm')
    e = Image.open(f'{A}/emoji/1f4a8.png').convert('RGBA').resize((58, 58), Image.LANCZOS); im.alpha_composite(e, (372, 142))
    return card_frame(im, 6, 5, (10, 12))

def salam_img(p):
    im, d = panel(470, 270, 'Salam vs Cavab')
    rows = [('SALAM VERDİM', 1.0, GRN), ('CAVAB ALDIM', 0.06, RED)]
    for i, (lab, v, col) in enumerate(rows):
        y = 92+i*84
        d.text((24, y), lab, font=F(BANG, 34), fill=BLK)
        bw = int(420*v*min(1, p*1.3 if i == 0 else max(0, p*1.3-0.3)))
        d.rectangle([24, y+38, 24+max(bw, 6), y+68], fill=col+(255,), outline=BLK+(255,), width=4)
        if i == 1 and p > 0.5:
            e = Image.open(f'{A}/emoji/1f443.png').convert('RGBA').resize((52, 52), Image.LANCZOS); im.alpha_composite(e, (24+max(bw, 6)+10, y+28))
            d.text((120, y+53), '(burnunun ucunda)', font=F(BANG, 28), fill=(90, 70, 60), anchor='lm')
    return card_frame(im, 6, 5, (10, 12))

def map_img(p):
    im, d = panel(470, 300, 'Bakı - Sabirabad', bg=(225, 240, 215))
    P0 = (400, 230); P1 = (80, 120)
    pts = [(P0[0]+(P1[0]-P0[0])*u+math.sin(u*math.pi)*-40*0, P0[1]+(P1[1]-P0[1])*u-math.sin(u*math.pi)*60) for u in np.linspace(0, 1, 40)]
    for k in range(0, 39, 2): d.line([pts[k], pts[k+1]], fill=RED+(255,), width=7)
    for (x, y), name in [(P0, 'BAKI'), (P1, 'SABİRABAD')]:
        e = Image.open(f'{A}/emoji/1f4cd.png').convert('RGBA').resize((54, 54), Image.LANCZOS); im.alpha_composite(e, (int(x-27), int(y-50)))
        d.text((x, y+24), name, font=F(BANG, 30), fill=BLK, anchor='mm')
    k = min(39, int(p*39)); x, y = pts[k]
    e = Image.open(f'{A}/emoji/1f3c3.png').convert('RGBA').resize((64, 64), Image.LANCZOS).transpose(Image.FLIP_LEFT_RIGHT); im.alpha_composite(e, (int(x-32), int(y-60)))
    return card_frame(im, 6, 5, (10, 12))

def draw_graphs(dst, t):
    for (t0, t1), fn, cx, cy, rot, dur in [(E.GAUGE, gauge_img, 265, 1290, -3, 1.6), (E.TOZ, toz_img, 265, 1300, -3, 2.6),
                                           (E.SALAM_CHART, salam_img, 265, 1280, -3, 1.4), (E.MAP, map_img, 265, 1280, -3, 1.8)]:
        s, op = pop(t, t0, t1); cx, rot = side(t0, cx, rot); cy = gag_y(t0, cy); cx = gag_x(t0, cx)
        if s <= 0: continue
        if shot_at(t0+0.05)[1] == 'B': s *= 0.8
        p = min(1, (t-t0)/dur); p = 1-(1-p)**2
        if fn is gauge_img and p >= 1: p = 1+0.03*math.sin((t-t0)*30)
        pil_blend(dst, fn(min(p, 1.03)), cx, cy, op, s, rot)

@functools.lru_cache(16)
def burst_img(text, col):
    fill = {'Y': YEL, 'C': CYA, 'R': RED}[col]
    f = F(BANG, 72); bb = f.getbbox(text); tw, th = bb[2]-bb[0], bb[3]-bb[1]
    W_ = int(tw*1.7); H_ = int(W_*0.72)
    im = Image.new('RGBA', (W_+40, H_+40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, cy = (W_+40)/2, (H_+40)/2; pts = []; rnd = random.Random(len(text))
    for i in range(32):
        a = math.pi*i/16; rr = (1.0 if i % 2 == 0 else 0.7)*(0.92+0.16*rnd.random()); pts.append((cx+math.cos(a)*W_/2*rr, cy+math.sin(a)*H_/2*rr))
    d.polygon([(x+8, y+10) for x, y in pts], fill=BLK+(255,)); d.polygon(pts, fill=fill+(255,), outline=BLK+(255,), width=7)
    d.text((cx-tw/2-bb[0], cy-th/2-bb[1]), text, font=f, fill=BLK)
    return im.rotate(-8, Image.BICUBIC, expand=True)

@functools.lru_cache(64)
def emoji_badge(code, size):
    e = Image.open(f'{A}/emoji/{code}.png').convert('RGBA').resize((size, size), Image.LANCZOS)
    a = e.split()[3]; out = Image.new('RGBA', (size+24, size+24), (0, 0, 0, 0))
    bl = Image.new('RGBA', e.size, BLK+(255,)); bl.putalpha(a.filter(ImageFilter.MaxFilter(9)))
    wt = Image.new('RGBA', e.size, WHT+(255,)); wt.putalpha(a.filter(ImageFilter.MaxFilter(17)))
    out.alpha_composite(bl, (14, 16)); out.alpha_composite(wt, (8, 8)); out.alpha_composite(e, (8, 8))
    return out

def draw_bits(dst, t):
    for t0, text, x, y, col in E.BURSTS:
        s, op = pop(t, t0, t0+1.1); x, _ = side(t0, x, 0)
        if s > 0: pil_blend(dst, burst_img(text, col), x, y, op, s)
    for t0, t1, code, x, y, size in E.EMOJIS:
        s, op = pop(t, t0, t1); x, _ = side(t0, x, 0)
        if s > 0: pil_blend(dst, emoji_badge(code, 120), x, y+math.sin((t-t0)*3)*6, op, s, math.sin((t-t0)*2.5)*6)

# ---------------- shots / cuts ----------------
SH = [(E.SHOTS[i][0], E.SHOTS[i+1][0] if i+1 < len(E.SHOTS) else 1e9, E.SHOTS[i][1]) for i in range(len(E.SHOTS))]
def shot_at(t):
    for a, b, k in SH:
        if a <= t < b: return a, k
    return SH[-1][0], SH[-1][2]
def swipe(dst, t):
    for i, (a, b, k) in enumerate(SH[1:], 1):
        u = (t-a)/0.26
        if 0 <= u < 1 and k != 'B' and SH[i-1][2] != 'B': swipe_band(dst, u)
def swipe_band(dst, u):
        if True:
            band = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(band)
            x = -700+u*(W+1400); wdt = 420
            y0, y1 = int(SINGLE[1]-SINGLE[3]/2), int(SINGLE[1]+SINGLE[3]/2)
            d.polygon([(x, y0), (x+wdt, y0), (x+wdt-300, y1), (x-300, y1)], fill=MAGENTA+(235,))
            d.polygon([(x+wdt, y0), (x+wdt+70, y0), (x+wdt-230, y1), (x+wdt-300, y1)], fill=YEL+(235,))
            band = np.asarray(band).copy(); band[:, :22] = 0; band[:, W-22:] = 0
            blend(dst, band[y0:y1], 0, y0)

# ---------------- hook: anger effects ----------------
_yy, _xx = np.mgrid[0:CARD[3], 0:CARD[2]]
_r = np.sqrt(((_xx-CARD[2]/2)/(CARD[2]*0.62))**2+((_yy-CARD[3]*0.45)/(CARD[3]*0.62))**2)
RED_VIG = (np.clip((_r-0.55)/0.45, 0, 1)**1.5*0.55)[..., None].astype(np.float32)
def draw_anger(dst, t, h0, h1):
    u = t-h0
    for i, (x, y) in enumerate([(880, 560), (200, 600), (900, 700), (180, 520)]):
        t0 = 0.15+i*0.42
        s, op = pop(u, t0, t0+0.9)
        if s > 0: pil_blend(dst, emoji_badge('1f4a2', 120), x, y, op, s*1.05, math.sin(u*9+i)*10)
    for side, x in ((-1, 150), (1, 930)):
        k = (u*1.3) % 1.0
        pil_blend(dst, emoji_badge('1f4a8', 120).transpose(Image.FLIP_LEFT_RIGHT) if side < 0 else emoji_badge('1f4a8', 120), x+side*k*40, 880-k*90, 1-k)
    s, op = pop(u, 0.5, h1-h0)
    if s > 0: pil_blend(dst, burst_img('ƏSƏBİ TUTDU!', 'R'), 300, 1400, op, s*0.85)
    s, op = pop(u, 0.25, h1-h0)
    if s > 0: pil_blend(dst, emoji_badge('1f621', 150), 900, 1400, op, s, math.sin(u*20)*8)

@functools.lru_cache(4)
def prep_label():
    lab = comic_word('OBRAZA GİRİR...', 58, YEL); e = emoji_badge('1f3ad', 96)
    im = Image.new('RGBA', (lab.size[0]+e.size[0]+10, max(lab.size[1], e.size[1])), (0, 0, 0, 0))
    im.alpha_composite(e, (0, (im.size[1]-e.size[1])//2)); im.alpha_composite(lab, (e.size[0]+10, (im.size[1]-lab.size[1])//2))
    return im
def draw_prep(dst, t):
    return
    p0, p1 = E.PREP
    s, op = pop(t, p0, p1)
    if s > 0: pil_blend(dst, prep_label(), W/2, 1430+3*math.sin(t*6), op, s)
    # poof at the switch
    s, op = pop(t, p1-0.05, p1+0.55)
    if s > 0:
        for i, (dx, dy) in enumerate([(-260, -120), (250, -160), (-200, 260), (230, 220), (0, -300)]):
            pil_blend(dst, emoji_badge('1f4a8', 140), 540+dx*(0.7+0.5*s), 1000+dy*(0.7+0.5*s), op*0.9, s, i*40)
        pil_blend(dst, burst_img('MƏZAHİR DAYI GƏLDİ!', 'Y'), 540, 1430, op, s*0.8)

# ---------------- frame ----------------
# ---------------- camera cards ----------------
SINGLE = (540, 1022, 1036, 1104, 0.0)
BOTH = {'L': (540, 465, 1080, 930, 0.0), 'R': (540, 1460, 1080, 920, 0.0)}
STRIP_Y = {'single': 360, 'B': 960}   # top of the MÖVZU strip
def layout(k):
    if k == 'B': return dict(BOTH)
    return {('R' if k == 'MZ' else k): SINGLE}
def ease(u): return 1-(1-u)**3
def cards_at(t):
    a, k = shot_at(t); cur = layout(k)
    prev = None
    for i, (s0, s1, kk) in enumerate(SH):
        if s0 == a and i > 0: prev = layout(SH[i-1][2])
    u = (t-a)/0.38
    if prev is None or u >= 1 or set(prev) == set(cur) and all(prev[q][2] == cur[q][2] for q in cur): return cur, k
    u = ease(max(0, u)); out = {}
    for q in set(cur) | set(prev):
        if q in cur and q in prev: out[q] = tuple(p0*(1-u)+p1*u for p0, p1 in zip(prev[q], cur[q]))
        elif q in cur:
            x, y, w, h, r = cur[q]; sx = -450 if q == 'L' else W+450; out[q] = (sx*(1-u)+x*u, y, w, h, r)
        else:
            x, y, w, h, r = prev[q]; sx = -450 if q == 'L' else W+450; out[q] = (x*(1-u)+sx*u, y, w, h, r)
    return out, k
def strip_y(t):
    a, k = shot_at(t); cur = STRIP_Y['B' if k == 'B' else 'single']
    for i, (s0, s1, kk) in enumerate(SH):
        if s0 == a and i > 0:
            prev = STRIP_Y['B' if SH[i-1][2] == 'B' else 'single']; u = (t-a)/0.38
            if u < 1: return prev+(cur-prev)*ease(max(0, u))
    return cur
def cam_card(v, rot, border=True):
    """v: HxWx3 float -> RGBA uint8 card with white border, outline and offset shadow, rotated"""
    h, w = v.shape[:2]
    if not border: return np.dstack([v, np.full((h, w), 255, np.float32)])
    b = 14; o = 5; sh = (14, 16); P = 30
    H2, W2 = h+2*b+2*sh[1]+2*P, w+2*b+2*sh[0]+2*P
    im = np.zeros((H2, W2, 4), np.float32)
    x0, y0 = P, P
    im[y0+sh[1]:y0+h+2*b+sh[1], x0+sh[0]:x0+w+2*b+sh[0]] = (15, 10, 25, 190)
    im[y0:y0+h+2*b, x0:x0+w+2*b] = (15, 10, 25, 255)
    im[y0+o:y0+h+2*b-o, x0+o:x0+w+2*b-o] = (255, 255, 255, 255)
    im[y0+b:y0+b+h, x0+b:x0+b+w, :3] = v; im[y0+b:y0+b+h, x0+b:x0+b+w, 3] = 255
    if abs(rot) > 0.05:
        M = cv2.getRotationMatrix2D((W2/2, H2/2), rot, 1.0)
        im = cv2.warpAffine(im, M, (W2, H2), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    return im
def cam_view(src, k, w, h):
    sw = int(round(src.shape[0]*w/h))
    if sw > src.shape[1]:
        sw = src.shape[1]; sh_ = int(round(sw*h/w)); src = src[:sh_]   # keep the top: heads are never cut
    c = E.CX['MZ'] if k == 'MZ' else 0.5
    sx = int(max(0, min(src.shape[1]-sw, src.shape[1]*c-sw/2)))
    return cv2.resize(src[:, sx:sx+sw], (int(w), int(h)), interpolation=cv2.INTER_AREA).astype(np.float32)

def compose(t, camL, camR, mz, hook=False, seg_u=None):
    dst = BG.copy()
    angry = hook or (E.ANGER[0] <= t <= E.ANGER[1])
    a0, a1 = (E.HOOK if hook else E.ANGER)
    cards, k = cards_at(t)
    for q in ('L', 'R'):
        if q not in cards: continue
        x, y, w, h, r = cards[q]; w = int(round(w)); h = int(round(h))
        ph = 0.0 if q == 'L' else 1.7
        x += 2.5*math.sin(t*0.6+ph); y += 2*math.sin(t*0.7+ph)
        if q == 'L': src, kk = camL, 'L'
        elif t >= E.MZ_T0-1e-6 and mz is not None and k in ('MZ', 'B'): src, kk = mz, 'MZ'
        else: src, kk = camR, 'R'
        if q == 'R' and k == 'L': continue
        v = cam_view(src, kk, w, h)
        if not hook and 0 <= t-E.ANGER[0] < 0.22:   # transformation flash
            fl = 1-(t-E.ANGER[0])/0.22; v = v*(1-0.85*fl)+255*0.85*fl
        if angry:
            x += 7*math.sin(t*41)+4*math.sin(t*67); y += 5*math.sin(t*53)
            u = 0.55+0.45*math.sin(t*14); vg = cv2.resize(RED_VIG, (w, h))[..., None] if RED_VIG.shape[:2] != (h, w) else RED_VIG
            v = v*(1-vg*u)+np.array([230., 20., 30.])*vg*u
        full = w >= W-1
        if full: x, y = cards[q][0], cards[q][1]
        cc = cam_card(v, r, border=not full); blend(dst, cc, x-cc.shape[1]/2, y-cc.shape[0]/2)
    swipe(dst, t)
    if seg_u is not None and seg_u < 1: swipe_band(dst, seg_u)
    dst = dst*(1-OV_A)+OV_RGB*OV_A
    global STRIP
    if STRIP is None: STRIP = build_strip()
    blend(dst, STRIP, 0, strip_y(t))
    global BARIMG
    if BARIMG is None: BARIMG = build_bar()
    bop = 1.0 if k != 'B' else caption_active(t)
    if bop > 0: blend(dst, BARIMG, 0, 1622, bop)
    if not hook: draw_graphs(dst, t); draw_memes(dst, t); draw_bits(dst, t); draw_prep(dst, t)
    if angry: draw_anger(dst, t, a0, a1)
    draw_tags(dst, t); draw_caption(dst, t, big=angry)
    return np.clip(dst, 0, 255).astype(np.uint8)

# ---------------- readers ----------------
def main_reader(ss=0.0, n=None):
    fc = ('[0:v]fps=30,split=2[a][b];[a]crop=1599:1520:179:262,scale=1430:1360[L];'
          '[b]crop=1599:1520:2068:262,scale=1430:1360[R];[L][R]hstack=2[o]')
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', SRC, '-filter_complex', fc, '-map', '[o]']
    if n: cmd += ['-frames:v', str(n)]
    return subprocess.Popen(cmd+['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, bufsize=10**8)
def mz_reader(ss=0.0, n=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', MZ, '-vf', 'scale=1592:1360:flags=lanczos']
    if n: cmd += ['-frames:v', str(n)]
    return subprocess.Popen(cmd+['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, bufsize=10**8)
def rd(p, w, h):
    b = p.stdout.read(w*h*3)
    return np.frombuffer(b, np.uint8).reshape(h, w, 3) if len(b) == w*h*3 else None

# ---------------- audio ----------------
def load_snd(name, sr=48000):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{MEM}/snd/{name}.mp3', '-ac', '2', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.int16).reshape(-1, 2).astype(np.float32)/32768
def build_audio(out):
    sr = 48000
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', SRC, '-ac', '2', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True).stdout
    main = np.frombuffer(b, np.int16).reshape(-1, 2).astype(np.float32)/32768
    n = int(E.DUR*sr); main = main[:n]; mix = main.copy(); duck = np.ones(len(main), np.float32)
    events = [(t0, snd, g, min(t1-t0+0.3, 3.0)) for t0, t1, _, _, _, _, _, snd, g, _ in E.MEMES if snd] + [(t, s, g, 1.4) for t, s, g in E.SFX]
    for t0, snd, g, maxd in events:
        x = load_snd(snd)[:int(maxd*sr)]; i = int(t0*sr)
        fade = np.ones(len(x), np.float32); fl = min(len(x), int(0.25*sr)); fade[-fl:] = np.linspace(1, 0, fl)
        x = x*fade[:, None]*g; j = min(len(mix), i+len(x)); mix[i:j] += x[:j-i]
        if g >= 0.6: duck[i:j] = np.minimum(duck[i:j], 0.6)
    duck = np.convolve(duck, np.ones(2400)/2400, 'same')
    mix = mix+main*(duck[:, None]-1)
    parts = []
    for s0, s1 in E.SEGS:
        x = mix[int(round(s0*FPS))*sr//FPS:int(round(s0*FPS))*sr//FPS+int(round((s1-s0)*FPS))*sr//FPS].copy()
        fl = int(0.02*sr); x[:fl] *= np.linspace(0, 1, fl)[:, None]; x[-fl:] *= np.linspace(1, 0, fl)[:, None]; parts.append(x)
    mix = np.clip(np.concatenate(parts), -1, 1)
    w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()

def render(out):
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', f'{OUTD}/video_only.mp4'], stdin=subprocess.PIPE)
    done = 0
    for si, (s0, s1) in enumerate(E.SEGS):
        n = int(round((s1-s0)*FPS)); mr = main_reader(s0, n); mzr = None
        for i in range(n):
            t = s0+i/FPS
            f = rd(mr, 2*BW, VH)
            if f is None: break
            mzf = None
            if t >= E.MZ_T0-1e-6:
                if mzr is None: mzr = mz_reader(max(0, t-E.MZ_T0))
                mzf = rd(mzr, 1592, VH)
            enc.stdin.write(compose(t, f[:, :BW], f[:, BW:], mzf, hook=(si == 0 and len(E.SEGS) > 1), seg_u=(i/FPS)/0.26 if si in getattr(E, 'SWIPE_SEGS', {1}) else None).tobytes())
            done += 1
            if done % 300 == 0: print('frame', done, flush=True)
        mr.kill()
        if mzr: mzr.kill()
    enc.stdin.close(); enc.wait()
    build_audio(f'{OUTD}/mix.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUTD}/video_only.mp4', '-i', f'{OUTD}/mix.wav',
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
    print('wrote', out)

def stills(ts, out):
    ims = []
    for t in ts:
        mr = main_reader(t, 1); f = rd(mr, 2*BW, VH); mr.kill()
        mzf = None
        if t >= E.MZ_T0: m = mz_reader(t-E.MZ_T0, 1); mzf = rd(m, 1592, VH); m.kill()
        ims.append(Image.fromarray(compose(t, f[:, :BW], f[:, BW:], mzf)).resize((540, 960), Image.LANCZOS))
    sh = Image.new('RGB', (540*len(ims)+10*(len(ims)-1), 960), (20, 20, 20))
    for i, im in enumerate(ims): sh.paste(im, (i*550, 0))
    sh.save(out, quality=88)

OUTD = '/tmp/claude-0/s/567811861160/scratchpad/w18'
if __name__ == '__main__':
    os.makedirs('/tmp/claude-0/s/567811861160/scratchpad/w18', exist_ok=True)
    if sys.argv[1] == 'stills': stills([float(x) for x in sys.argv[2].split(',')], sys.argv[3])
    else: render(sys.argv[2])
