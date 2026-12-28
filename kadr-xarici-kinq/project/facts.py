"""Three fact stories (1/3-3/3) from full-size licensed photographs, 2160x3840, type drawn at native size. Text zone y 250-1600 (at 1080 scale)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from concurrent.futures import ProcessPoolExecutor
S = 2; W, H = 1080 * S, 1920 * S
PF = 'fonts/package/700Bold/PlayfairDisplay_700Bold.ttf'; IN = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'; IB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
IV, GO = (244, 238, 226), (236, 200, 132)
YY = np.arange(H, dtype=np.float32)[:, None] / S; XX = np.arange(W, dtype=np.float32)[None] / S
def st(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def width(t, f, tr): return sum(f.getlength(c) + tr for c in t) - tr if tr else f.getlength(t)
def line(d, t, f, col, y, tr=0, x=None):
    x = (W - width(t, f, tr)) / 2 if x is None else x
    if not tr: d.text((x, y), t, font=f, fill=col, anchor='ls'); return
    for c in t: d.text((x, y), c, font=f, fill=col, anchor='ls'); x += f.getlength(c) + tr
def fact(a):
    n, src, scale, fx, fy, grade, head, body, cta = a
    im = Image.open(f'ph/full_{src}.jpg').convert('RGB'); cw = im.width / scale; ch = cw * 16 / 9
    x0 = np.clip(fx * im.width - cw / 2, 0, im.width - cw); y0 = np.clip(fy * im.height, 0, max(0, im.height - ch))
    fr = np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, min(im.height, y0 + ch))), np.float32) / 255.
    l = (fr @ np.array([.3, .59, .11], np.float32))[..., None]
    if grade == 'bw': fr = l ** 1.05 * np.array([1.0, .985, .955], np.float32) * 1.08
    elif grade == 'gold': fr = np.clip(l + (fr - l) * 1.05, 0, 1) ** .92 * np.array([1.10, 1.02, .90], np.float32)
    else: fr = np.clip(l + (fr - l) * .55, 0, 1) ** 1.75 * np.array([.80, .84, .86], np.float32) * .80           # evening, muted
    v = np.clip(((XX - 540) / 900) ** 2 + ((YY - 800) / 1250) ** 2, 0, 1)
    fr *= ((1 - .45 * v) * (1 - .97 * st(YY, 760, 1130)) * (1 - .5 * np.clip((300 - YY) / 300, 0, 1)))[..., None]
    fr += (np.random.default_rng(n).random((H, W, 1), np.float32) - .5) / 255
    im = Image.fromarray((np.clip(fr, 0, 1) * 255 + .5).astype(np.uint8)); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    lg = Image.open('src/logo.png').convert('RGBA'); lg = lg.crop(lg.getchannel('A').getbbox()); lg = lg.resize((290 * S, round(290 * S * lg.height / lg.width)), Image.LANCZOS); lay.alpha_composite(lg, ((W - lg.width) // 2, 215 * S))
    fa, fb = ImageFont.truetype(IB, 36 * S), ImageFont.truetype(PF, 92 * S); wa, wb = width('FAKT', fa, 18 * S), fb.getlength(f'{n}/3'); x = (W - wa - wb - 34 * S) / 2
    line(d, 'FAKT', fa, GO, 1046 * S, 18 * S, x); line(d, f'{n}/3', fb, GO, 1052 * S, 0, x + wa + 34 * S); d.rectangle((440 * S, 1084 * S, 640 * S, 1087 * S), fill=GO)
    y = 1096
    for t, c, s in head:
        f = ImageFont.truetype(PF, s * S)
        while f.getlength(t) > 940 * S: s -= 2; f = ImageFont.truetype(PF, s * S)
        y += int(s * 1.08); line(d, t, f, c, y * S)
    y += 88; f = ImageFont.truetype(IN, 48 * S)
    for t in body: line(d, t, f, IV, y * S); y += 65
    if cta: line(d, cta, ImageFont.truetype(IB, 33 * S), GO, (y + 34) * S, 11 * S)
    al = lay.getchannel('A'); sh = al.filter(ImageFilter.GaussianBlur(11 * S)).point(lambda q: int(q * .8)); im.paste((0, 0, 0), (0, 0), sh); im.paste(lay, (0, 0), al); im.save(f'Kinq_fakt_{n}_3.png'); return n
F = [(1, 'lion2', 1.0, .5, .0, 'bw', [('Bakılı şir', IV, 104), ('KİNO ULDUZU İDİ', GO, 118)], ['Kinq 1974-cü ilin məşhur filmində', 'çəkilib: «İtalyanların Rusiyada', 'inanılmaz sərgüzəştləri».'], None),
     (2, 'lion11', 1.12, .5, .02, 'gold', [('Atanın adı', IV, 104), ('LEV İDİ', GO, 150)], ['Rusca «lev» — şir deməkdir.', 'Evində şir saxlayan adamın öz adı', 'da «Şir» idi: Lev Berberov.'], None),
     (3, 'chair9', 1.12, .53, .17, 'dusk', [('Ailə', IV, 104), ('ATASIZ QALDI', GO, 122)], ['1978-ci ildə Lev Berberov vəfat etdi.', 'Ailə şirlə tək qaldı.', 'Faciəyə iki il qalırdı.'], 'TAM VİDEO SƏHİFƏDƏ')]
if __name__ == '__main__':
    with ProcessPoolExecutor(3) as ex: list(ex.map(fact, F))
    s = Image.new('RGB', (1840, 1080), 'white')
    for i in range(3): s.paste(Image.open(f'Kinq_fakt_{i+1}_3.png').resize((607, 1080), Image.LANCZOS), (i * 616, 0))
    s.save('qc/facts.jpg', quality=94)
