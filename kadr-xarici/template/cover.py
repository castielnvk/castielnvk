"""THE Kadr Xarici reel cover. Every episode uses this file; positions are fixed so that the profile grid lines up. Do not move anything per episode.
cover(top, bottom, label, line1, line2, tease, out): top/bottom = float RGB 0..1 (any size, they are cropped to fill), line1 ivory, line2 gold."""
import os, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920; HERE = os.path.dirname(os.path.abspath(__file__)); IVORY = (244, 239, 230); GOLD = (232, 188, 112)
LOGO = (367, 459, 346); LABEL_Y, RULE_Y, L1_Y, L2_Y, TEASE_Y = 728, 776, 900, 1076, 1222     # logo x, y, width; centre lines of the texts
MAXW = 980
def fit(x, h, cx=.5, cy=.5, z=1.0):
    sh, sw = x.shape[:2]; s = max(W / sw, h / sh) * z; a = W / s / 2; b = h / s / 2; px = min(max(cx * sw, a), sw - a); py = min(max(cy * sh, b), sh - b)
    return cv2.warpAffine(x.astype(np.float32), np.float32([[s, 0, W / 2 - px * s], [0, s, h / 2 - py * s]]), (W, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
def text(im, s, path, size, col, cy, track=0, maxw=MAXW):
    while True:
        f = ImageFont.truetype(path, size); wd = [f.getlength(c) for c in s] if track else [f.getlength(s)]; w = sum(wd) + track * (len(s) - 1) * bool(track)
        if w <= maxw: break
        size -= 2
    m = Image.new('L', (W, H)); d = ImageDraw.Draw(m); x = (W - w) / 2; asc = -f.getbbox('H', anchor='ls')[1]; y = cy + asc / 2       # centred on the capitals
    if track:
        for c, q in zip(s, wd): d.text((x, y), c, font=f, fill=255, anchor='ls'); x += q + track
    else: d.text((x, y), s, font=f, fill=255, anchor='ls')
    sh = m.filter(ImageFilter.GaussianBlur(14)).point(lambda v: min(255, int(v * 1.7))); im.paste((0, 0, 0), (0, 3), sh); im.paste(col, (0, 0), m); return size
def cover(top, bottom, label, line1, line2, tease, out, fonts):
    """fonts = folder that holds package/<weight>/PlayfairDisplay_<weight>.ttf"""
    pb = f'{fonts}/package/700Bold/PlayfairDisplay_700Bold.ttf'; pi = f'{fonts}/package/500Medium_Italic/PlayfairDisplay_500Medium_Italic.ttf'; ib = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); fr = np.zeros((H, W, 3), np.float32); fr[:1000] = top[:1000]; b = np.zeros_like(fr); b[920:] = bottom[:1000]; m = np.clip((yy - 920) / 80, 0, 1)[..., None]; fr = fr * (1 - m) + b * m
    vig = np.clip(np.hypot((xx - W / 2) / W, (yy - H / 2) / H) * 1.5 - .35, 0, 1); fr = fr * (1 - .90 * np.exp(-(np.abs(yy - 960) / 300) ** 4))[..., None] * (1 - .35 * vig)[..., None]
    im = Image.fromarray((np.clip(fr, 0, 1) * 255 + .5).astype(np.uint8)); lg = Image.open(f'{HERE}/brand/kadr_xarici_logo.png').convert('RGBA').crop((127, 402, 834, 559)); lg = lg.resize((LOGO[2], round(157 * LOGO[2] / 707)), Image.LANCZOS)
    a = Image.new('L', (W, H)); a.paste(lg.getchannel('A'), LOGO[:2]); im.paste((0, 0, 0), (0, 2), a.filter(ImageFilter.GaussianBlur(12)).point(lambda v: min(255, int(v * 1.3)))); im.paste((250, 250, 250), (0, 0), a)
    text(im, label, ib, 36, GOLD, LABEL_Y, 14); ImageDraw.Draw(im).rectangle((440, RULE_Y, 639, RULE_Y + 2), fill=GOLD)
    text(im, line1, pb, 190, IVORY, L1_Y); text(im, line2, pb, 150, GOLD, L2_Y); text(im, tease, pi, 66, IVORY, TEASE_Y); im.save(out, quality=95); return im
