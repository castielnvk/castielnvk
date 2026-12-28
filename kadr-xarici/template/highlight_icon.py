"""Reusable FAKTLAR highlight cover in the film-still look. 2160x3840, circle crop centred at (540,960), everything inside r=330 (1080 scale)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = 2; W, H = 1080 * S, 1920 * S; IV = (240, 234, 222); Y = (np.arange(H, dtype=np.float32) / S)[:, None]; X = (np.arange(W, dtype=np.float32) / S)[None]
CG = 'fonts/package/600SemiBold/CormorantGaramond_600SemiBold.ttf'
def base(cx, cy, rx, ry, k):
    g = np.exp(-(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2))[..., None]; fr = np.array([.030, .010, .008], np.float32) + g * np.array([.62, .125, .055], np.float32) * k + g ** 3 * np.array([.22, .10, .04], np.float32) * k
    return fr + (np.random.default_rng(1).random((H, W, 1), np.float32) - .5) / 255
def out(fr, lay, p):
    im = Image.fromarray((np.clip(fr, 0, 1) * 255 + .5).astype(np.uint8)); im.paste((0, 0, 0), (0, 0), lay.filter(ImageFilter.GaussianBlur(14 * S)).point(lambda q: int(q * .5))); im.paste(IV, (0, 0), lay); im.save(p); return im
def glyph(d, t, size, cx, cy):
    f = ImageFont.truetype(CG, size * S); b = d.textbbox((0, 0), t, font=f); d.text((cx * S - (b[0] + b[2]) / 2, cy * S - (b[1] + b[3]) / 2), t, font=f, fill=255)
def corners(d, x0, y0, x1, y1, L, w):
    for x, sx in ((x0, 1), (x1, -1)):
        for y, sy in ((y0, 1), (y1, -1)):
            for a, b in (((x, y), (x + sx * L, y + sy * w)), ((x, y), (x + sx * w, y + sy * L))): d.rectangle((min(a[0], b[0]) * S, min(a[1], b[1]) * S, max(a[0], b[0]) * S, max(a[1], b[1]) * S), fill=255)
a = Image.new('L', (W, H)); d = ImageDraw.Draw(a); corners(d, 312, 680, 768, 1240, 112, 14); glyph(d, '?', 580, 540, 960); A = out(base(600, 640, 520, 430, .62), a, 'Highlight_FAKTLAR_icon.png')
b = Image.new('L', (W, H)); d = ImageDraw.Draw(b); d.rectangle((345 * S, 720 * S, 665 * S, 1200 * S), outline=255, width=15 * S); d.ellipse((738 * S, 915 * S, 828 * S, 1005 * S), fill=255)      # what matters stands outside the frame
fr = base(783, 960, 330, 330, 1.25); fr[720 * S:1200 * S, 345 * S:665 * S] *= .18; B = out(fr, b, 'icon_B.png')
s = Image.new('RGB', (1240, 560), (18, 18, 18))
for i, im in enumerate((A, B)):
    q = im.crop((0, 420 * S, W, 1500 * S))
    for z, x, y in ((400, 20, 20), (130, 440, 60), (70, 470, 250)):
        k = Image.new('L', (z * 4, z * 4)); ImageDraw.Draw(k).ellipse((0, 0, z * 4, z * 4), fill=255); s.paste(q.resize((z, z), Image.LANCZOS), (x + i * 620, y), k.resize((z, z), Image.LANCZOS))
s.save('qc/icon.jpg', quality=94)
