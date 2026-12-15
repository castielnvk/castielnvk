# 4 completely different 9:16 concepts. Real frames, real logos, real lines.
import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
S = '/tmp/claude-0/s/567811861160/scratchpad'; A = f'{S}/assets'
W, H = 1080, 1920
FR_R = Image.open(f'{S}/w16/g12.png').convert('RGB')   # Elgün talking
FR_L = Image.open(f'{S}/w16/g40.png').convert('RGB')   # left host smiling
BOX = {'L': (164, 254, 1793, 1790), 'R': (2060, 254, 3675, 1790)}
TOPIC = 'Səhərlər sizi ən tez nə əsəbiləşdirir?'
MONT9 = f'{A}/Montserrat-900.ttf'; MONT8 = f'{A}/Montserrat-800.ttf'
IB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; IXB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
IM = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
def F(p, s): return ImageFont.truetype(p, s)
YEL = (255, 212, 0)

def crop(fr, k, w, h, cx=0.5, top=0.02, zoom=1.0):
    x0, y0, x1, y1 = BOX[k]; x0 += 8; y0 += 8; x1 -= 8; y1 -= 8
    bw, bh = x1-x0, y1-y0
    ch = bh/zoom; cw = ch*w/h
    if cw > bw: cw = bw; ch = cw*h/w
    X = x0+bw*cx-cw/2; X = min(max(X, x0), x1-cw)
    Y = y0+bh*top; Y = min(Y, y1-ch)
    return fr.crop((int(X), int(Y), int(X+cw), int(Y+ch))).resize((w, h), Image.LANCZOS).convert('RGBA')

def rmask(w, h, r):
    m = Image.new('L', (w*3, h*3), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w*3-1, h*3-1], r*3, fill=255)
    return m.resize((w, h), Image.LANCZOS)
def cmask(s):
    m = Image.new('L', (s*3, s*3), 0); ImageDraw.Draw(m).ellipse([0, 0, s*3-1, s*3-1], fill=255); return m.resize((s, s), Image.LANCZOS)
def logo(name, h, tint=None):
    lg = Image.open(f'{A}/logo_{name}.png').convert('RGBA'); lg = lg.resize((round(lg.size[0]*h/lg.size[1]), h), Image.LANCZOS)
    if tint: c = Image.new('RGBA', lg.size, tint+(255,)); c.putalpha(lg.split()[3]); lg = c
    return lg
def logos(im, y_show=152, y_araz=183, tint=None, shadow=True):
    s = logo('show', 115); a = logo('araz_white', 66, tint)
    for L_, pos in [(s, (71, y_show)), (a, (W-71-a.size[0], y_araz))]:
        if shadow:
            al = L_.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: v*150//255)
            sh = Image.new('RGBA', L_.size, (0, 0, 0, 255)); sh.putalpha(al); im.alpha_composite(sh, (pos[0], pos[1]+4))
        im.alpha_composite(L_, pos)
def grad(w, h, top, bot):
    g = np.linspace(0, 1, h)[:, None, None]
    arr = (np.array(top)[None, None]*(1-g)+np.array(bot)[None, None]*g).repeat(w, 1)
    return Image.fromarray(arr.astype(np.uint8), 'RGBA')

# ---------- 1. CINEMA: full-screen speaker, huge word-by-word captions, reaction bubble ----------
def c1():
    im = crop(FR_R, 'R', W, H, cx=0.40, top=0.0)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sh.alpha_composite(grad(W, 520, (0, 0, 0, 150), (0, 0, 0, 0)), (0, 0))
    sh.alpha_composite(grad(W, 900, (0, 0, 0, 0), (0, 0, 0, 215)), (0, H-900))
    im.alpha_composite(sh)
    logos(im)
    d = ImageDraw.Draw(im)
    d.text((W/2, 330), TOPIC, font=F(IM, 30), fill=(255, 255, 255, 230), anchor='mm')
    # reaction bubble: the other host
    s = 250; b = crop(FR_L, 'L', s, s, cx=0.5, top=0.10, zoom=1.7); b.putalpha(cmask(s))
    ring = Image.new('RGBA', (s+24, s+24), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse([0, 0, s+23, s+23], fill=(255, 255, 255, 255))
    im.alpha_composite(ring, (W-60-s-12, 1060-12)); im.alpha_composite(b, (W-60-s, 1060))
    # big captions: 2 lines, active word in yellow
    f = F(MONT9, 104)
    for i, (ln, act) in enumerate([('QONŞU NİYƏ', 0), ('ƏSƏBİLƏŞDİRİB?', 0)]):
        y = 1500+i*118
        d.text((W/2+4, y+6), ln, font=f, fill=(0, 0, 0, 140), anchor='mm')
        d.text((W/2, y), ln, font=f, fill=YEL if i == 1 else (255, 255, 255), anchor='mm')
    return im

# ---------- 2. CHAT: video on top, the talk as a messenger thread ----------
def c2():
    im = grad(W, H, (247, 245, 250, 255), (233, 228, 244, 255)); d = ImageDraw.Draw(im)
    logos(im, tint=(9, 93, 106), shadow=False)
    v = crop(FR_R, 'R', W-80, 860, cx=0.42, top=0.0); v.putalpha(rmask(W-80, 860, 40))
    shd = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(shd).rounded_rectangle([40, 312, W-40, 1182], 40, fill=(60, 30, 90, 90))
    im.alpha_composite(shd.filter(ImageFilter.GaussianBlur(24))); im.alpha_composite(v, (40, 300))
    # little live pill on the video
    d = ImageDraw.Draw(im); d.rounded_rectangle([70, 330, 236, 380], 25, fill=(230, 30, 60, 255)); d.ellipse([88, 346, 106, 364], fill=(255, 255, 255, 255))
    d.text((170, 355), 'CANLI', font=F(IXB, 26), fill=(255, 255, 255), anchor='mm')
    # thread
    msgs = [('L', 'Qonşunun adı nədir?'), ('R', 'Sara, çox yaxın qonşudur, yoxsa uzaqdan uzağa?'), ('L', 'Qonşudur, yaxın qonşudur.')]
    av = {'L': crop(FR_L, 'L', 84, 84, cx=0.5, top=0.12, zoom=1.8), 'R': crop(FR_R, 'R', 84, 84, cx=0.42, top=0.05, zoom=1.8)}
    for k in av: av[k].putalpha(cmask(84))
    f = F(IB, 44); y = 1250
    for k, t in msgs:
        words = t.split(); lines = [[]]
        for w in words:
            if lines[-1] and f.getlength(' '.join(lines[-1]+[w])) > 640: lines.append([])
            lines[-1].append(w)
        lines = [' '.join(l) for l in lines]; bw = max(f.getlength(l) for l in lines)+64; bh = 52*len(lines)+40
        if k == 'L':
            x = 150; im.alpha_composite(av[k], (50, int(y+bh-84))); fill = (255, 255, 255, 255); tc = (25, 20, 35)
        else:
            x = W-150-bw; im.alpha_composite(av[k], (W-50-84, int(y+bh-84))); fill = (120, 60, 230, 255); tc = (255, 255, 255)
        sh2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh2).rounded_rectangle([x, y+6, x+bw, y+bh+6], 34, fill=(60, 30, 90, 40))
        im.alpha_composite(sh2.filter(ImageFilter.GaussianBlur(10)))
        d = ImageDraw.Draw(im); d.rounded_rectangle([x, y, x+bw, y+bh], 34, fill=fill)
        for i, l in enumerate(lines): d.text((x+32, y+20+i*52), l, font=f, fill=tc)
        y += bh+34
    d.text((W/2, 1860), 'MÖVZU: '+TOPIC, font=F(IM, 28), fill=(110, 100, 130), anchor='mm')
    return im

# ---------- 3. PODCAST PLAYER: blurred ambience, square split card, player UI ----------
def c3():
    bg = crop(FR_R, 'R', W, H, cx=0.45).filter(ImageFilter.GaussianBlur(60))
    im = Image.alpha_composite(bg, Image.new('RGBA', (W, H), (20, 8, 40, 150)))
    logos(im)
    s = 940; x0 = (W-s)//2; y0 = 330
    l = crop(FR_L, 'L', s//2, s, cx=0.48, top=0.05, zoom=1.25); r = crop(FR_R, 'R', s//2, s, cx=0.40, top=0.0, zoom=1.15)
    card = Image.new('RGBA', (s, s)); card.paste(l, (0, 0)); card.paste(r, (s//2, 0)); card.putalpha(rmask(s, s, 44))
    shd = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(shd).rounded_rectangle([x0, y0+30, x0+s, y0+s+30], 44, fill=(0, 0, 0, 160))
    im.alpha_composite(shd.filter(ImageFilter.GaussianBlur(40))); im.alpha_composite(card, (x0, y0))
    d = ImageDraw.Draw(im); d.line([(x0+s//2, y0), (x0+s//2, y0+s)], fill=(255, 255, 255, 200), width=4)
    # caption chip on the card
    f = F(MONT9, 54); t = 'Qonşu niyə əsəbiləşdirib?'
    tw = f.getlength(t)+70; cy = y0+s
    d.rounded_rectangle([W/2-tw/2, cy-48, W/2+tw/2, cy+48], 48, fill=(255, 255, 255, 240)); d.text((W/2, cy), t, font=f, fill=(20, 10, 40), anchor='mm')
    # player
    d.text((x0, 1365), '100% Səhər Şousu', font=F(IXB, 54), fill=(255, 255, 255), anchor='la')
    d.text((x0, 1432), 'Araz FM 103.3  ·  '+TOPIC, font=F(IM, 30), fill=(220, 210, 240), anchor='la')
    yb = 1520; d.rounded_rectangle([x0, yb, x0+s, yb+10], 5, fill=(255, 255, 255, 90)); d.rounded_rectangle([x0, yb, x0+int(s*0.26), yb+10], 5, fill=(255, 255, 255, 255))
    d.ellipse([x0+int(s*0.26)-14, yb-9, x0+int(s*0.26)+14, yb+19], fill=(255, 255, 255, 255))
    d.text((x0, yb+30), '0:40', font=F(IM, 28), fill=(220, 210, 240)); d.text((x0+s, yb+30), '2:37', font=F(IM, 28), fill=(220, 210, 240), anchor='ra')
    cy = 1680; cx = W/2
    d.ellipse([cx-75, cy-75, cx+75, cy+75], fill=(255, 255, 255, 255))
    d.rectangle([cx-24, cy-32, cx-8, cy+32], fill=(20, 10, 40)); d.rectangle([cx+8, cy-32, cx+24, cy+32], fill=(20, 10, 40))
    for sgn in (-1, 1):
        bx = cx+sgn*230
        d.polygon([(bx-sgn*20, cy-26), (bx-sgn*20, cy+26), (bx+sgn*14, cy)], fill=(255, 255, 255)); xa, xb = sorted([bx+sgn*14, bx+sgn*22]); d.rectangle([xa, cy-26, xb, cy+26], fill=(255, 255, 255))
    # waveform
    rng = np.random.default_rng(4)
    for i in range(60):
        x = x0+i*(s/60)+4; hgt = 8+abs(math.sin(i*0.5))*30*rng.uniform(0.4, 1)
        d.rounded_rectangle([x, 1830-hgt, x+8, 1830+hgt], 4, fill=(255, 255, 255, 150 if i > 15 else 255))
    return im

# ---------- 4. DIAGONAL SPLIT: both hosts full-bleed, brand band through the middle ----------
def c4():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    top = crop(FR_L, 'L', W, 1100, cx=0.5, top=0.02); bot = crop(FR_R, 'R', W, 1100, cx=0.42, top=0.0)
    mt = Image.new('L', (W, H), 0); ImageDraw.Draw(mt).polygon([(0, 0), (W, 0), (W, 820), (0, 1060)], fill=255)
    mb = Image.new('L', (W, H), 0); ImageDraw.Draw(mb).polygon([(0, 1060), (W, 820), (W, H), (0, H)], fill=255)
    lt = Image.new('RGBA', (W, H)); lt.paste(top, (0, 0)); lt.putalpha(mt); im.alpha_composite(lt)
    lb = Image.new('RGBA', (W, H)); lb.paste(bot, (0, 820)); lb.putalpha(mb); im.alpha_composite(lb)
    im.alpha_composite(grad(W, 420, (0, 0, 0, 140), (0, 0, 0, 0)), (0, 0))
    im.alpha_composite(grad(W, 520, (0, 0, 0, 0), (0, 0, 0, 200)), (0, H-520))
    # band
    band = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    bd.polygon([(0, 1010), (W, 770), (W, 870), (0, 1110)], fill=YEL+(255,))
    im.alpha_composite(band)
    tl = Image.new('RGBA', (1300, 90), (0, 0, 0, 0)); td = ImageDraw.Draw(tl)
    td.text((650, 45), 'MÖVZU: '+TOPIC.replace('i', 'İ').replace('ı', 'I').upper(), font=F(MONT9, 33), fill=(20, 15, 40), anchor='mm')
    tl = tl.rotate(math.degrees(math.atan2(240, W)), Image.BICUBIC, expand=True); im.alpha_composite(tl, (int(W/2-tl.size[0]/2), int(940-tl.size[1]/2)))
    logos(im)
    d = ImageDraw.Draw(im); f = F(MONT9, 84)
    for i, (ln, c) in enumerate([('Qonşu niyə', (255, 255, 255)), ('əsəbiləşdirib?', YEL)]):
        y = 1640+i*100; d.text((W/2+4, y+6), ln, font=f, fill=(0, 0, 0, 160), anchor='mm'); d.text((W/2, y), ln, font=f, fill=c, anchor='mm')
    return im

outs = [c1(), c2(), c3(), c4()]
names = ['1 · CINEMA', '2 · CHAT', '3 · PODCAST', '4 · DIAGONAL']
for i, o in enumerate(outs): o.convert('RGB').save(f'{S}/tpl/n{i+1}.jpg', quality=92)
sw, sh = 540, 960
sheet = Image.new('RGB', (sw*4+50, sh+90), (24, 24, 28)); dd = ImageDraw.Draw(sheet)
for i, o in enumerate(outs):
    sheet.paste(o.convert('RGB').resize((sw, sh), Image.LANCZOS), (10+i*(sw+10), 80))
    dd.text((10+i*(sw+10)+sw/2, 42), names[i], font=F(IXB, 34), fill=(255, 214, 10), anchor='mm')
sheet.save(f'{S}/tpl/concepts.jpg', quality=88)
print('ok')
