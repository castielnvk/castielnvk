# 4 template mockups for the 9:16 edit (layout A: stack). Real frames, real logos.
import sys, math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
S = '/tmp/claude-0/s/567811861160/scratchpad'
A = f'{S}/assets'
W, H = 1080, 1920
FR = Image.open(sys.argv[1]).convert('RGB')
CAP = sys.argv[2]; HI = set(sys.argv[3].split('|'))
TOPIC = 'Səhərlər sizi ən tez nə əsəbiləşdirir?'
BOX = {'L': (164, 254, 1793, 1790), 'R': (2060, 254, 3675, 1790)}
MONT9 = f'{A}/Montserrat-900.ttf'; MONT8 = f'{A}/Montserrat-800.ttf'; BANG = f'{A}/Bangers.ttf'
INTER_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; INTER_XB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
def F(p, s): return ImageFont.truetype(p, s)

def crop(k, w, h, head=0.06, zoom=1.0):
    x0, y0, x1, y1 = BOX[k]; x0 += 8; y0 += 8; x1 -= 8; y1 -= 8
    bw, bh = x1-x0, y1-y0
    cw = bw/zoom; ch = cw*h/w
    if ch > bh: ch = bh; cw = ch*w/h
    cx = x0+bw/2; cy = y0+bh*head+ch/2
    cy = min(cy, y1-ch/2)
    return FR.crop((int(cx-cw/2), int(cy-ch/2), int(cx+cw/2), int(cy+ch/2))).resize((w, h), Image.LANCZOS)

def rmask(w, h, r):
    m = Image.new('L', (w*3, h*3), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w*3-1, h*3-1], r*3, fill=255)
    return m.resize((w, h), Image.LANCZOS)

def shadow(im, box, r, blur=30, off=(0, 18), col=(0, 0, 0, 120)):
    x, y, w, h = box
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x+off[0], y+off[1], x+w+off[0], y+h+off[1]], r, fill=col)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))

def panel(im, k, box, r=36, head=0.06):
    x, y, w, h = box
    p = crop(k, w, h, head).convert('RGBA'); p.putalpha(rmask(w, h, r) if r else Image.new('L', (w, h), 255))
    im.alpha_composite(p, (x, y))

def logo(name, h, tint=None):
    lg = Image.open(f'{A}/logo_{name}.png').convert('RGBA')
    lg = lg.resize((round(lg.size[0]*h/lg.size[1]), h), Image.LANCZOS)
    if tint:
        c = Image.new('RGBA', lg.size, tint+(255,)); c.putalpha(lg.split()[3]); lg = c
    return lg

def logos(im, araz_tint=None, y_show=152, y_araz=183, h_show=115, h_araz=66, shadow_a=0):
    s = logo('show', h_show); a = logo('araz_white', h_araz, araz_tint)
    for L_, pos in [(s, (71, y_show)), (a, (W-71-a.size[0], y_araz))]:
        if shadow_a:
            al = L_.split()[3].filter(ImageFilter.GaussianBlur(8)).point(lambda v: v*shadow_a//255)
            sh = Image.new('RGBA', L_.size, (0, 0, 0, 255)); sh.putalpha(al); im.alpha_composite(sh, (pos[0]+2, pos[1]+5))
        im.alpha_composite(L_, pos)

def words_line(d, cx, cy, words, font, col, hicol, hi_bg=None, pad=8, upper=False):
    sp = font.getlength(' ')
    ws = [w.replace('i', 'İ').replace('ı', 'I').upper() if upper else w for w in words]
    tw = sum(font.getlength(w) for w in ws)+sp*(len(ws)-1)
    x = cx-tw/2
    for w0, w in zip(words, ws):
        lw = font.getlength(w); bb = font.getbbox(w)
        hi = w0.strip(',.?!') in HI
        if hi and hi_bg:
            d.rounded_rectangle([x-pad, cy-font.size*0.62, x+lw+pad, cy+font.size*0.55], 12, fill=hi_bg)
        d.text((x, cy), w, font=font, fill=hicol if hi else col, anchor='lm')
        x += lw+sp
    return tw

def split_lines(words, font, maxw):
    lines = [[]]
    for w in words:
        t = ' '.join(lines[-1]+[w])
        if lines[-1] and font.getlength(t) > maxw: lines.append([])
        lines[-1].append(w)
    return lines

def emoji(code, size):
    return Image.open(f'{A}/emoji/{code}.png').convert('RGBA').resize((size, size), Image.LANCZOS)

# ---------------- 1. CLEAN STUDIO (light, minimal) ----------------
def t1():
    im = Image.new('RGBA', (W, H), (244, 241, 234, 255)); d = ImageDraw.Draw(im)
    for yy in range(0, H, 36):
        for xx in range(0, W, 36): d.ellipse([xx-1.5, yy-1.5, xx+1.5, yy+1.5], fill=(210, 204, 192, 255))
    logos(im, araz_tint=(9, 93, 106))
    f = F(INTER_B, 30); t = TOPIC; tw = f.getlength(t)+60
    d.rounded_rectangle([W/2-tw/2, 292, W/2+tw/2, 346], 27, fill=(20, 20, 24, 255))
    d.text((W/2, 319), t, font=f, fill=(255, 255, 255), anchor='mm')
    for k, y in [('L', 372), ('R', 1036)]:
        b = (40, y, W-80, 640); shadow(im, b, 34, 26, (0, 14), (60, 40, 20, 70)); panel(im, k, b, 34)
    f = F(INTER_XB, 56); lines = split_lines(CAP.split(), f, 900)
    lh = 74; top = 1752-lh*len(lines)/2
    for i, ln in enumerate(lines):
        words_line(d, W/2, top+lh*i+lh/2, ln, f, (20, 20, 24), (20, 20, 24), hi_bg=(255, 214, 10))
    return im

# ---------------- 2. NEON NIGHT (dark, glow edges) ----------------
def t2():
    im = Image.new('RGBA', (W, H), (8, 8, 14, 255))
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(glow)
    g.ellipse([-300, 100, 600, 1000], fill=(0, 200, 255, 70)); g.ellipse([500, 900, 1400, 1900], fill=(255, 40, 160, 70))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(160)))
    rnd = random.Random(2); n = np.asarray(im).astype(np.int16)
    n[..., :3] += np.random.default_rng(1).integers(-6, 7, (H, W, 1)); im = Image.fromarray(np.clip(n, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    logos(im)
    for k, y, c in [('L', 300, (0, 220, 255)), ('R', 1000, (255, 60, 180))]:
        b = (40, y, W-80, 660)
        gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(gl).rounded_rectangle([b[0]-4, b[1]-4, b[0]+b[2]+4, b[1]+b[3]+4], 34, outline=c+(255,), width=10)
        im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(18))); im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(5)))
        panel(im, k, b, 30)
        ImageDraw.Draw(im).rounded_rectangle([b[0]-2, b[1]-2, b[0]+b[2]+2, b[1]+b[3]+2], 32, outline=c+(255,), width=4)
    d = ImageDraw.Draw(im)
    f = F(INTER_B, 28); t = 'MÖVZU · '+TOPIC.replace('i', 'İ').upper(); t = TOPIC
    d.text((W/2, 1700), 'MÖVZU: '+t, font=F(INTER_B, 30), fill=(150, 230, 255), anchor='mm')
    f = F(MONT9, 60); lines = split_lines(CAP.split(), f, 960)
    lh = 76; top = 1800-lh*len(lines)/2
    for i, ln in enumerate(lines):
        words_line(d, W/2, top+lh*i+lh/2, ln, f, (255, 255, 255), (0, 230, 255))
    return im

# ---------------- 3. COMIC POP (matches the reel covers) ----------------
def t3():
    YEL = (255, 200, 0); ORG = (255, 160, 0); BLK = (15, 10, 20); RED = (230, 40, 60)
    im = Image.new('RGBA', (W, H), YEL+(255,)); d = ImageDraw.Draw(im)
    for i in range(0, 36, 2):
        a0 = 2*math.pi*i/36; a1 = 2*math.pi*(i+1)/36; cx, cy = 540, 960
        d.polygon([(cx, cy), (cx+3000*math.cos(a0), cy+3000*math.sin(a0)), (cx+3000*math.cos(a1), cy+3000*math.sin(a1))], fill=ORG+(255,))
    for yy in range(0, H, 26):
        for xx in range(0, W, 26):
            r = 5*min(1, abs(yy-960)/900)+1
            d.ellipse([xx-r, yy-r, xx+r, yy+r], fill=(235, 120, 0, 255))
    logos(im, araz_tint=(9, 93, 106))
    for k, y, rot in [('L', 290, -1.2), ('R', 930, 1.2)]:
        w_, h_ = 980, 590
        p = crop(k, w_, h_).convert('RGBA')
        card = Image.new('RGBA', (w_+60, h_+60), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rectangle([22, 26, w_+22+16, h_+26+16], fill=BLK+(255,))
        cd.rectangle([14, 14, w_+14+16, h_+14+16], fill=(255, 255, 255, 255), outline=BLK+(255,), width=8)
        card.alpha_composite(p, (22, 22)); cd.rectangle([22, 22, w_+22, h_+22], outline=BLK+(255,), width=6)
        card = card.rotate(rot, Image.BICUBIC, expand=True)
        im.alpha_composite(card, (int(W/2-card.size[0]/2), y))
    d = ImageDraw.Draw(im)
    f = F(BANG, 44); t = TOPIC.replace('i', 'İ').replace('ı', 'I').upper(); tw = f.getlength(t)+50
    d.rectangle([W/2-tw/2+8, 1628, W/2+tw/2+8, 1688], fill=BLK+(255,)); d.rectangle([W/2-tw/2, 1620, W/2+tw/2, 1680], fill=RED+(255,), outline=BLK+(255,), width=5)
    d.text((W/2, 1651), t, font=f, fill=(255, 255, 255), anchor='mm')
    f = F(BANG, 70); lines = split_lines([w.replace('i', 'İ').upper() for w in CAP.split()], f, 900); lines = [CAP.split()[sum(len(l) for l in lines[:i]):sum(len(l) for l in lines[:i+1])] for i in range(len(lines))]
    lh = 84; top = 1790-lh*len(lines)/2
    for i, ln in enumerate(lines):
        y = top+lh*i+lh/2
        ws = [w.replace('i', 'İ').replace('ı', 'I').upper() for w in ln]
        sp = f.getlength(' '); tw = sum(f.getlength(w) for w in ws)+sp*(len(ws)-1); x = W/2-tw/2
        for w0, w in zip(ln, ws):
            hi = w0.strip(',.?!') in HI
            d.text((x+5, y+6), w, font=f, fill=BLK, anchor='lm', stroke_width=9, stroke_fill=BLK)
            d.text((x, y), w, font=f, fill=RED if hi else (255, 255, 255), anchor='lm', stroke_width=9, stroke_fill=BLK)
            x += f.getlength(w)+sp
    return im

# ---------------- 4. EDITORIAL BOLD (navy + brand yellow, full-bleed) ----------------
def t4():
    NAV = (14, 22, 52); YEL = (255, 212, 0)
    im = Image.new('RGBA', (W, H), NAV+(255,)); d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (W, 0), (W, 120), (0, 300)], fill=(22, 34, 78, 255))
    logos(im, y_show=110, y_araz=140)
    panel(im, 'L', (0, 300, W, 690), 0); panel(im, 'R', (0, 1000, W, 690), 0)
    d.rectangle([0, 990, W, 1000], fill=YEL+(255,))
    f = F(INTER_XB, 28); t = 'MÖVZU'; tw = f.getlength(t)+40
    d.rectangle([40, 250, 40+tw, 300], fill=YEL+(255,)); d.text((40+tw/2, 275), t, font=f, fill=NAV, anchor='mm')
    d.rectangle([40+tw, 250, 40+tw+F(INTER_B, 28).getlength(TOPIC)+40, 300], fill=(255, 255, 255, 255))
    d.text((40+tw+20, 275), TOPIC, font=F(INTER_B, 28), fill=NAV, anchor='lm')
    d.rectangle([0, 1690, W, H], fill=NAV+(255,)); d.rectangle([0, 1690, W, 1700], fill=YEL+(255,))
    f = F(MONT9, 58); lines = split_lines(CAP.split(), f, 960)
    lh = 74; top = 1800-lh*len(lines)/2
    for i, ln in enumerate(lines):
        words_line(d, W/2, top+lh*i+lh/2, ln, f, (255, 255, 255), NAV, hi_bg=YEL)
    return im

outs = [t1(), t2(), t3(), t4()]
names = ['1 · CLEAN STUDIO', '2 · NEON NIGHT', '3 · COMIC POP', '4 · EDITORIAL BOLD']
for i, o in enumerate(outs): o.convert('RGB').save(f'{S}/tpl/t{i+1}.jpg', quality=92)
sw, sh = 540, 960
sheet = Image.new('RGB', (sw*4+50, sh+90), (24, 24, 28)); dd = ImageDraw.Draw(sheet)
for i, o in enumerate(outs):
    sheet.paste(o.convert('RGB').resize((sw, sh), Image.LANCZOS), (10+i*(sw+10), 80))
    dd.text((10+i*(sw+10)+sw/2, 42), names[i], font=F(INTER_XB, 34), fill=(255, 214, 10), anchor='mm')
sheet.save(f'{S}/tpl/templates.jpg', quality=88)
print('ok')
