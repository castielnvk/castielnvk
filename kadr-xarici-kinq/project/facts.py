"""Three fact stories as film stills: one photograph, darkness, one short sentence. 2160x3840. No label/headline/body stack, no gold."""
import numpy as np, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from concurrent.futures import ProcessPoolExecutor
S = 2; W, H = 1080 * S, 1920 * S; IV = (240, 234, 222)
def fnt(p, s): return ImageFont.truetype(p, int(s * S))
CG = next(iter(sorted(glob.glob('fonts/package/500Medium/CormorantGaramond*.ttf')) or sorted(glob.glob('fonts/package/*/CormorantGaramond*.ttf')))); IN = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
YY = (np.arange(H, dtype=np.float32) / S)[:, None]; XX = (np.arange(W, dtype=np.float32) / S)[None]
def st(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def place(src, w, x, y):                                        # photo drawn w px wide with its top-left at x,y (1080 scale); outside = black
    im = Image.open(f'ph/full_{src}.jpg').convert('RGB'); s = w * S / im.width; im = im.resize((int(w * S), int(im.height * s)), Image.LANCZOS)
    c = Image.new('RGB', (W, H)); c.paste(im, (int(x * S), int(y * S))); return np.asarray(c, np.float32) / 255., (x, y, w, im.height / S)
def halation(fr, k=.35):                                        # film glow around the brightest parts, warm
    s = Image.fromarray((np.clip((fr - .55) / .45, 0, 1) * 255).astype(np.uint8)).resize((270, 480)).filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BICUBIC)
    return 1 - (1 - fr) * (1 - np.asarray(s, np.float32) / 255. * np.array([1, .55, .32], np.float32) * k)
def line(d, t, f, x, y, tr=0, anchor='l', a=255):
    w = sum(f.getlength(c) + tr * S for c in t) - tr * S; X = x * S - (w / 2 if anchor == 'm' else w if anchor == 'r' else 0)
    if not tr: d.text((X, y * S), t, font=f, fill=IV + (a,), anchor='ls'); return
    for c in t: d.text((X, y * S), c, font=f, fill=IV + (a,), anchor='ls'); X += f.getlength(c) + tr * S
def finish(fr, draw, n):
    fr = np.clip(fr + (np.random.default_rng(n).random((H, W, 1), np.float32) - .5) / 255, 0, 1); im = Image.fromarray((fr * 255 + .5).astype(np.uint8))
    lay = Image.new('RGBA', (W, H), IV + (0,)); d = ImageDraw.Draw(lay); draw(d)
    lg = Image.open('src/logo.png').convert('RGBA'); lg = lg.crop(lg.getchannel('A').getbbox()); lg = lg.resize((210 * S, round(210 * S * lg.height / lg.width)), Image.LANCZOS); lg.putalpha(lg.getchannel('A').point(lambda q: int(q * .85))); lay.alpha_composite(lg, ((W - lg.width) // 2, 232 * S))
    line(d, f'{n} / 3', fnt(IN, 24), 540, 1628, 6, 'm', 150)
    al = lay.getchannel('A'); im.paste((0, 0, 0), (0, 0), al.filter(ImageFilter.GaussianBlur(16 * S)).point(lambda q: int(q * .6))); im.paste(lay, (0, 0), al); im.save(f'Kinq_fakt_{n}_3.png')
def one():
    fr, b = place('lion12', 1120, -20, 130); l = (fr @ np.array([.3, .59, .11], np.float32))[..., None]; bg = l * np.array([.96, 1.0, 1.02], np.float32)
    e = np.zeros((H, W), np.float32)
    for ex, ey in ((.352, .347), (.618, .347)): e = np.maximum(e, np.exp(-(((XX - b[0] - ex * b[2]) / 52) ** 2 + ((YY - b[1] - ey * b[3]) / 40) ** 2)))
    fr = bg * .80 + (fr - bg * .80) * (.30 + .70 * e[..., None]); fr = np.clip((fr - .115) / .80, 0, 1) ** 1.12
    fr *= (st(YY, 130, 420) * (1 - .97 * st(YY, 1010, 1330)) * (1 - .6 * st(np.abs(XX - 540), 330, 560)))[..., None]; fr = halation(fr, .5)
    def draw(d): line(d, 'Bakılı şiri kinoda', fnt(CG, 92), 540, 1330, 0, 'm'); line(d, '49 milyon insan gördü.', fnt(CG, 108), 540, 1440, 0, 'm'); line(d, 'KİNQ, 1974', fnt(IN, 25), 540, 1522, 7, 'm', 200)
    finish(fr, draw, 1)
def two():
    fr, b = place('lion1', 1330, -150, 40); fr = np.clip((fr - .07) / .90, 0, 1); hx, hy = b[0] + .42 * b[2], b[1] + .44 * b[3]
    t = Image.new('L', (W, H)); d = ImageDraw.Draw(t); f = fnt(CG, 470); x0 = 540 * S
    for c, x in (('L', 205), ('E', 535), ('V', 868)): d.text((x * S, 648 * S), c, font=f, fill=255, anchor='ms')
    m = np.asarray(t, np.float32) / 255.; mane = 1 - st(np.sqrt(((XX - 440) / 205) ** 2 + ((YY - 890) / 305) ** 2) + .05 * np.sin(XX / 9.) * np.sin(YY / 13. + XX / 21.), .90, 1.06); lum = fr.max(2)       # the word stands behind the animal
    al = m * (1 - mane); fr = fr * (1 - al[..., None] * .92) + al[..., None] * .92 * np.array([.90, .86, .80], np.float32) * (.80 + .20 * st(YY, 380, 700))[..., None]
    fr = halation(fr, .3) * st(YY, 40, 300)[..., None] * (1 - .93 * st(YY, 1130, 1420))[..., None]
    def draw(d): line(d, 'Evində şir saxlayan atanın adı.', fnt(CG, 74), 540, 1390, 0, 'm'); line(d, 'Rusca mənası: şir.', fnt(CG, 74), 540, 1478, 0, 'm'); line(d, 'LEV BERBEROV, BAKI', fnt(IN, 25), 540, 1555, 7, 'm', 200)
    finish(fr, draw, 2)
def three():
    fr, b = place('lion4', 1290, -170, 0); fr = np.clip((fr - .05) / .95, 0, 1) ** 1.18; fr *= (1 - .50 * np.clip(((XX - 540) / 760) ** 2 + ((YY - 900) / 1150) ** 2, 0, 1) - .30 * st(YY, 1450, 1900))[..., None]
    def draw(d): line(d, '1978', fnt(CG, 66), 540, 520, 10, 'm', 220); line(d, 'Ata öldü.', fnt(CG, 150), 540, 690, 0, 'm'); line(d, 'Şir evdə qaldı.', fnt(CG, 150), 540, 850, 0, 'm')
    finish(halation(fr, .3), draw, 3)
def run(f): globals()[f]()
if __name__ == '__main__':
    with ProcessPoolExecutor(3) as ex: list(ex.map(run, ('one', 'two', 'three')))
    s = Image.new('RGB', (1840, 1080), 'white')
    for i in range(3): s.paste(Image.open(f'Kinq_fakt_{i+1}_3.png').resize((607, 1080), Image.LANCZOS), (i * 616, 0))
    s.save('qc/facts.jpg', quality=94)
