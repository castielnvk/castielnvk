# Cinema + Səhər Şousu purple diagonals; captions in the vMix bar colours. Only the speaker is on screen.
import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
S = '/tmp/claude-0/s/567811861160/scratchpad'; A = f'{S}/assets'
W, H = 1080, 1920
BOX = {'L': (164, 254, 1793, 1790), 'R': (2060, 254, 3675, 1790)}
TOPIC = 'Səhərlər sizi ən tez nə əsəbiləşdirir?'
IR = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'; ISB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
IB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; IXB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
def F(p, s): return ImageFont.truetype(p, s)
# broadcast (vMix) palette, sampled from the 4K frame
INDIGO = (56, 15, 155); VIOLET = (140, 31, 207); MAGENTA = (200, 40, 180)
BAR = (110, 43, 253); BAR_HI = (140, 85, 243); BAR_LINE = (160, 120, 255); YEL = (255, 230, 0)
SHOTS = [('R', f'{S}/w16/g1.png', 0.42, 'Qonşu niyə əsəbiləşdirib?', {'Qonşu', 'əsəbiləşdirib?'}),
         ('L', f'{S}/w16/g71.png', 0.46, 'Sara, çox yaxın qonşudur, yoxsa uzaqdan uzağa?', {'yaxın', 'uzaqdan'})]

def crop(fr, k, w, h, cx=0.5):
    x0, y0, x1, y1 = BOX[k]; x0 += 8; y0 += 8; x1 -= 8; y1 -= 8
    bw, bh = x1-x0, y1-y0; ch = bh; cw = ch*w/h
    X = min(max(x0+bw*cx-cw/2, x0), x1-cw)
    return fr.crop((int(X), y0, int(X+cw), int(y0+ch))).resize((w, h), Image.LANCZOS).convert('RGBA')
def logo(name, h):
    lg = Image.open(f'{A}/logo_{name}.png').convert('RGBA'); return lg.resize((round(lg.size[0]*h/lg.size[1]), h), Image.LANCZOS)
def logos(im):
    s = logo('show', 115); a = logo('araz_white', 66)
    for L_, pos in [(s, (71, 152)), (a, (W-71-a.size[0], 183))]:
        al = L_.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: v*140//255)
        sh = Image.new('RGBA', L_.size, (0, 0, 0, 255)); sh.putalpha(al); im.alpha_composite(sh, (pos[0], pos[1]+4)); im.alpha_composite(L_, pos)
def hgrad(w, h, c0, c1, c2=None):
    x = np.linspace(0, 1, w)[None, :, None]
    if c2 is None: arr = np.array(c0)*(1-x)+np.array(c1)*x
    else: arr = np.where(x < 0.5, np.array(c0)*(1-2*x)+np.array(c1)*2*x, np.array(c1)*(2-2*x)+np.array(c2)*(2*x-1))
    arr = np.repeat(arr, h, 0); return Image.fromarray(np.dstack([arr, np.full((h, w, 1), 255)]).astype(np.uint8), 'RGBA')
def vfade(w, h, a0, a1):
    a = np.linspace(a0, a1, h)[:, None].repeat(w, 1); im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); im.putalpha(Image.fromarray(a.astype(np.uint8))); return im
def poly_layer(poly, fill_img):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    l = fill_img.copy(); l.putalpha(Image.fromarray(np.minimum(np.asarray(fill_img.split()[3]), np.asarray(m)))); return l
def sparkles(im, pts):
    d = ImageDraw.Draw(im)
    for x, y, r in pts:
        d.polygon([(x, y-r), (x+r*0.22, y-r*0.22), (x+r, y), (x+r*0.22, y+r*0.22), (x, y+r), (x-r*0.22, y+r*0.22), (x-r, y), (x-r*0.22, y-r*0.22)], fill=(255, 225, 150, 230))
def caption(d, text, hi, cx, cy, f, maxw=900, lh=70):
    words = text.split(); lines = [[]]
    for w in words:
        if lines[-1] and f.getlength(' '.join(lines[-1]+[w])) > maxw: lines.append([])
        lines[-1].append(w)
    top = cy-lh*len(lines)/2+lh/2; sp = f.getlength(' ')
    for i, ln in enumerate(lines):
        tw = sum(f.getlength(w) for w in ln)+sp*(len(ln)-1); x = cx-tw/2
        for w in ln:
            d.text((x, top+i*lh), w, font=f, fill=YEL if w in hi else (255, 255, 255), anchor='lm'); x += f.getlength(w)+sp
    return len(lines)
def rot_text(text, font, fill, angle):
    bb = font.getbbox(text); t = Image.new('RGBA', (bb[2]-bb[0]+40, bb[3]-bb[1]+30), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((20-bb[0], 15-bb[1]), text, font=font, fill=fill); return t.rotate(angle, Image.BICUBIC, expand=True)

SL = 150  # diagonal rise across the width (px)
ANG = math.degrees(math.atan2(SL, W))

# V1: purple diagonal wedges top and bottom, vMix-style violet bar carries the caption
def framed(k, path, cx, y0, vh):
    im = hgrad(W, H, INDIGO, VIOLET, MAGENTA)
    im.alpha_composite(crop(Image.open(path).convert('RGB'), k, W, vh, cx), (0, y0)); return im
def v1(k, path, cx, cap, hi):
    im = framed(k, path, cx, 300, 1360)
    im.alpha_composite(vfade(W, 500, 120, 0), (0, 0))
    grad = hgrad(W, H, INDIGO, VIOLET, MAGENTA)
    # top wedge
    im.alpha_composite(poly_layer([(0, 0), (W, 0), (W, 250), (0, 250+SL)], grad))
    # MÖVZU strip along the top wedge edge
    strip = poly_layer([(0, 250+SL), (W, 250), (W, 250+62), (0, 250+SL+62)], hgrad(W, H, BAR, BAR_HI))
    im.alpha_composite(strip)
    t = rot_text('MÖVZU: '+TOPIC, F(IR, 32), (255, 255, 255), ANG); im.alpha_composite(t, (int(W/2-t.size[0]/2), int(250+SL/2+31-t.size[1]/2)))
    # bottom wedge + violet caption bar
    yb = 1500
    im.alpha_composite(poly_layer([(0, yb+SL), (W, yb), (W, H), (0, H)], grad))
    bar = poly_layer([(0, yb+SL+40), (W, yb+40), (W, yb+40+230), (0, yb+SL+40+230)], hgrad(W, H, BAR, BAR_HI))
    im.alpha_composite(bar)
    d = ImageDraw.Draw(im); d.line([(0, yb+SL+40), (W, yb+40)], fill=BAR_LINE+(255,), width=3)
    # caption: straight text on the slanted bar (readable), centred on the bar
    capimg = Image.new('RGBA', (W, 260), (0, 0, 0, 0)); caption(ImageDraw.Draw(capimg), cap, hi, W/2, 130, F(ISB, 58), 920, 72)
    capimg = capimg.rotate(ANG, Image.BICUBIC, expand=False); im.alpha_composite(capimg, (0, int(yb+40+SL/2+115-130)))
    sparkles(im, [(110, 1460+SL, 16), (980, 1440, 12), (1010, 1850, 14), (70, 1880, 10), (990, 230, 12)])
    logos(im)
    return im

# V2: lighter — the speaker stays big; one slanted vMix bar for the caption, a magenta accent stripe, topic as a small bar chip
def v2(k, path, cx, cap, hi):
    im = framed(k, path, cx, 250, 1500)
    im.alpha_composite(vfade(W, 120, 0, 0), (0, 0))
    top = poly_layer([(0, 0), (W, 0), (W, 270), (0, 270+60)], hgrad(W, H, INDIGO, VIOLET, MAGENTA)); im.alpha_composite(top)
    # topic chip in vMix bar style, straight, under the logos
    f = F(IR, 30); t = 'MÖVZU: '+TOPIC; tw = f.getlength(t)+56
    chip = hgrad(int(tw), 58, BAR, BAR_HI); m = Image.new('L', chip.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, chip.size[0]-1, 57], 10, fill=255); chip.putalpha(m)
    im.alpha_composite(chip, (int(W/2-tw/2), 340)); ImageDraw.Draw(im).text((W/2, 369), t, font=f, fill=(255, 255, 255), anchor='mm')
    yb = 1560
    accent = poly_layer([(0, yb+SL-18), (W, yb-18), (W, yb+6), (0, yb+SL+6)], hgrad(W, H, VIOLET, MAGENTA))
    im.alpha_composite(accent)
    bar = poly_layer([(0, yb+SL+14), (W, yb+14), (W, yb+14+220), (0, yb+SL+14+220)], hgrad(W, H, BAR, BAR_HI))
    im.alpha_composite(bar)
    capimg = Image.new('RGBA', (W, 240), (0, 0, 0, 0)); caption(ImageDraw.Draw(capimg), cap, hi, W/2, 120, F(ISB, 56), 900, 70)
    capimg = capimg.rotate(ANG, Image.BICUBIC, expand=False); im.alpha_composite(capimg, (0, int(yb+14+SL/2+110-120)))
    sparkles(im, [(960, 1500, 14), (120, 1560+SL+260, 12)])
    logos(im)
    return im

outs = []
for fn in (v1, v2):
    for sh in SHOTS: outs.append(fn(*sh))
for i, o in enumerate(outs): o.convert('RGB').save(f'{S}/tpl/p{i+1}.jpg', quality=92)
sw, sh = 540, 960
sheet = Image.new('RGB', (sw*4+70, sh+130), (24, 24, 28)); dd = ImageDraw.Draw(sheet)
for i, o in enumerate(outs):
    x = 10+i*(sw+10)+(20 if i >= 2 else 0)
    sheet.paste(o.convert('RGB').resize((sw, sh), Image.LANCZOS), (x, 120))
    dd.text((x+sw/2, 92), ['Elgün danışır', 'Aparıcı danışır'][i % 2], font=F(ISB, 28), fill=(200, 200, 210), anchor='mm')
dd.text((10+sw+5, 40), 'A · PURPLE DIAGONAL (dolu)', font=F(IXB, 36), fill=YEL, anchor='mm')
dd.text((30+3*sw+25, 40), 'B · PURPLE DIAGONAL (yüngül)', font=F(IXB, 36), fill=YEL, anchor='mm')
sheet.save(f'{S}/tpl/purple.jpg', quality=88)
print('ok')
