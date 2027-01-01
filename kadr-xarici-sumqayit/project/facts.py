"""Three Sumqayit fact stories as film stills: one photograph, darkness, one short sentence. 2160x3840. No label/headline/body stack, no gold."""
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
    w = (sum(f.getlength(c) + tr * S for c in t) - tr * S) if tr else f.getlength(t, features=['lnum']); X = x * S - (w / 2 if anchor == 'm' else w if anchor == 'r' else 0)
    if not tr: d.text((X, y * S), t, font=f, fill=IV + (a,), anchor='ls', features=['lnum']); return
    for c in t: d.text((X, y * S), c, font=f, fill=IV + (a,), anchor='ls'); X += f.getlength(c) + tr * S
def info(d, y, rows, s=45, step=62):                        # the actual facts, small, like a documentary caption
    f = fnt(IN, s)
    for t in rows: line(d, t, f, 540, y, 0, 'm', 225); y += step
def finish(fr, draw, n, ser="Sumqayit"):
    fr = np.clip(fr + (np.random.default_rng(n).random((H, W, 1), np.float32) - .5) / 255, 0, 1); im = Image.fromarray((fr * 255 + .5).astype(np.uint8))
    lay = Image.new('RGBA', (W, H), IV + (0,)); d = ImageDraw.Draw(lay); draw(d)
    lg = Image.open('src/logo.png').convert('RGBA'); lg = lg.crop(lg.getchannel('A').getbbox()); lg = lg.resize((210 * S, round(210 * S * lg.height / lg.width)), Image.LANCZOS); lg.putalpha(lg.getchannel('A').point(lambda q: int(q * .85))); lay.alpha_composite(lg, ((W - lg.width) // 2, 232 * S))
    line(d, f'{n} / 3', fnt(IN, 24), 540, 1628, 6, 'm', 150)
    al = lay.getchannel('A'); im.paste((0, 0, 0), (0, 0), al.filter(ImageFilter.GaussianBlur(16 * S)).point(lambda q: int(q * .6))); im.paste(lay, (0, 0), al); im.save(f'{ser}_fakt_{n}_3.jpg', quality=95, subsampling=0)
def L(fr): return (fr @ np.array([.3, .59, .11], np.float32))[..., None]
def fade(fr, a, b, c, d): return fr * (st(YY, a, b) * (1 - .97 * st(YY, c, d)))[..., None]
def say(d, rows, y, s=104, step=108):
    for t in rows: line(d, t, fnt(CG, s), 540, y, 0, 'm'); y += step
def n1():
    fr, b = place('river1', 1230, -75, -60); l = L(fr); fr = l * np.array([1.0, .95, .86], np.float32); fr = np.clip((fr - .10) / .80, 0, 1) ** 1.45; fr *= (1 - .6 * np.clip(((XX - 540) / 720) ** 2 + ((YY - 720) / 900) ** 2, 0, 1))[..., None]; fr = fade(fr, 160, 520, 900, 1190)
    def draw(d): say(d, ['Sumqayıtın adı bir sevgi', 'əfsanəsindən gəlir.'], 1216, 98, 104); info(d, 1408, ['Sum quruyan çayı qaytarır, özü isə həlak olur.', 'Ceyran hər gün sahildə onu çağırır:', '«Sum, qayıt!»'], 42)
    finish(fr, draw, 1)
def n2():
    fr, b = place('horse1', 1900, -560, 120); l = L(fr); fr = np.clip((l * .3 + fr * .7) * np.array([.92, 1.0, .98], np.float32) * 1.25 - .03, 0, 1) ** 1.1; fr = halation(fade(fr, 130, 560, 950, 1200), .8)
    def draw(d): say(d, ['Aleksandr Düma 1858-də', 'Sumqayıtda dayanıb.'], 1216, 100, 106); info(d, 1412, ['O vaxt burada şəhər yox, yol stansiyası vardı.', 'Yazıçı gecə təpəyə çıxıb Xəzərə baxmış,', 'bunu «Qafqaz» kitabında özü yazmışdı.'], 42)
    finish(fr, draw, 2)
def n3():
    fr, b = place('factory3', 1800, -230, 60); l = L(fr); fr = np.clip((l * .25 + fr * .75) * np.array([1.0, .93, .82], np.float32) - .04, 0, 1) ** 1.25; fr = halation(fade(fr, 60, 480, 980, 1200), .3)
    def draw(d): say(d, ['Süd zəhərin', 'dərmanı deyildi.'], 1216, 108); info(d, 1420, ['Bu adət Rusiyada 1918-də, aclıqdan yaranıb.', 'Norma: bir növbəyə yarım litr.', 'Sumqayıtda nə baş verdi? Videomuzda.'], 42)
    finish(fr, draw, 3)
def run(f): globals()[f]()
if __name__ == '__main__':
    with ProcessPoolExecutor(3) as ex: list(ex.map(run, ['n1', 'n2', 'n3']))
    s = Image.new('RGB', (1840, 1080), 'white')
    for i in range(3): s.paste(Image.open(f'Sumqayit_fakt_{i+1}_3.jpg').resize((607, 1080), Image.LANCZOS), (i * 616, 0))
    s.save('qc/facts.jpg', quality=92)
