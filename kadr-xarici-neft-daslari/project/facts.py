"""Six fact stories (Neft Daslari, Kosmosdan) as film stills: one photograph, darkness, one short sentence. 2160x3840. No label/headline/body stack, no gold."""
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
def finish(fr, draw, n, ser="Neft_Daslari"):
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
    fr, b = place('under1', 2080, -640, 60); l = L(fr); fr = (l * .45 + fr * .55) * np.array([.72, 1.02, 1.0], np.float32); fr = np.clip((fr - .05) / .92, 0, 1) ** 1.25; fr = halation(fade(fr, 40, 420, 880, 1180), .25)
    def draw(d): say(d, ['Neft Daşlarına əvvəl', '«Yeddi gəmi adası» deyirdilər.'], 1216, 84, 98); info(d, 1412, ['Özülündə 7 köhnə gəmi batırılmışdı.', 'İlk evcik cəmi 14 m² idi,', 'o da bütöv briqada üçün.'])
    finish(fr, draw, 1)
def n2():
    fr, b = place('ship17', 2900, -950, 0); l = L(fr); fr = l * np.array([1.0, .93, .80], np.float32); fr = np.clip((fr - .22) / .70, 0, 1) ** 1.9 * .80; g = np.exp(-(((XX - 540) / 430) ** 2 + ((YY - 700) / 420) ** 2)); fr = fade(fr * (.16 + .95 * g)[..., None], 60, 500, 900, 1200)
    def draw(d): say(d, ['İlk neft tankerinin', 'adı Zərdüşt idi.'], 1216); info(d, 1420, ['Onu 1878-ci ildə İsveçdə Nobel tikdirdi.', 'Bakıdan Həştərxana ağ neft daşıyırdı,', 'sonda Neft Daşlarının özülü oldu.'], 43)
    finish(halation(fr, .25), draw, 2)
def n3():
    fr, b = place('ice3', 1180, -20, -40); l = L(fr); fr = np.clip((fr * .75 + l * .25) * np.array([.80, .93, 1.0], np.float32) - .06, 0, 1) ** 1.35 * .82; fr *= (1 - .90 * np.exp(-((YY - 500) / 300) ** 4) )[..., None]; fr *= (1 - .55 * np.clip(((XX - 540) / 760) ** 2 + ((YY - 1100) / 1100) ** 2, 0, 1))[..., None]; fr *= (1 - .97 * st(YY, 1480, 1900))[..., None]
    def draw(d): say(d, ['1953-cü ildə Neft', 'Daşlarına buz hücum etdi.'], 440, 96, 110); info(d, 656, ['Buz mədənin bir hissəsini dağıtdı.', 'Neftçilərin çoxu sahilə çıxarıldı.', 'Son anda külək istiqamətini dəyişdi.'], 45, 62)
    finish(fr, draw, 3)
def k1():
    fr, b = place('iss', 1760, -300, 40); fr = np.clip((fr - .04) / .74, 0, 1) ** .95; fr = halation(fade(fr, 40, 420, 860, 1160), .6)
    def draw(d): say(d, ['Kosmosda Yeni il', '16 dəfə gəlir.'], 1216, 112, 114); info(d, 1428, ['Kosmik stansiya bir sutkada', 'Yerin başına 16 dəfə fırlanır.', 'Bu şəkil də oradan çəkilib: gecə Bakı.'])
    finish(fr, draw, 1, 'Kosmosdan')
def k2():
    fr, b = place('baku', 1240, -80, -140); l = L(fr); w = st(l, .10, .20); fr = np.clip((fr * .82 + l * .18) * 2.0 - .07, 0, 1) ** 1.15 * np.array([1, .95, .86], np.float32) * w + (1 - w) * (np.array([.008, .045, .062], np.float32) + l * .2); fr *= (1 - .55 * np.clip(((XX - 540) / 700) ** 2 + ((YY - 620) / 900) ** 2, 0, 1))[..., None]; fr = fade(fr * .92, 40, 420, 940, 1240)
    def draw(d): say(d, ['Bakı dəniz səviyyəsindən', 'aşağıda yerləşir.'], 1216, 98); info(d, 1412, ['Okeandan təxminən 28 metr aşağıda.', 'Dünyada bundan aşağıda yerləşən', 'başqa paytaxt yoxdur.'])
    finish(halation(fr, .25), draw, 2, 'Kosmosdan')
def k3():
    fr, b = place('az', 1150, -30, 60); ln = np.asarray(Image.open('../sat/g/az_line.png').convert('L').resize((int(1150 * S), int(1150 * S * 16 / 9)), Image.LANCZOS), np.float32) / 255; fl = np.asarray(Image.open('../sat/g/az_fill.png').convert('L').resize((int(1150 * S), int(1150 * S * 16 / 9)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(6)), np.float32) / 255
    def pl(a): c = np.zeros((H, W), np.float32); x, y = 30 * S, 60 * S; q = a[:H - y, x:x + W]; c[y:y + q.shape[0], :q.shape[1]] = q; return c[..., None]
    fr = fr * (.14 + .86 * pl(fl)) * 1.1 + pl(ln) * np.array([.9, .84, .72], np.float32) * .55; fr = np.roll(fr, -325 * S, 0); fr = halation(fade(fr, 260, 380, 1080, 1230), .7)
    def draw(d): say(d, ['Azərbaycanın ilk peyki', '2013-cü ildə uçdu.'], 1216, 102); info(d, 1414, ['Adı «Azerspace-1»dir.', 'Kosmosa 8 fevralda buraxıldı,', 'Yerdən təxminən 36 000 km yuxarıda.'])
    finish(fr, draw, 3, 'Kosmosdan')
def run(f): globals()[f]()
if __name__ == '__main__':
    import sys
    F = sys.argv[1:] or ['n1', 'n2', 'n3', 'k1', 'k2', 'k3']
    with ProcessPoolExecutor(3) as ex: list(ex.map(run, F))
    s = Image.new('RGB', (1840, 2170), 'white')
    for r, n in enumerate(('Neft_Daslari', 'Kosmosdan')):
        for i in range(3): s.paste(Image.open(f'{n}_fakt_{i+1}_3.jpg').resize((607, 1080), Image.LANCZOS), (i * 616, r * 1090))
    s.save('qc/facts.jpg', quality=92)
