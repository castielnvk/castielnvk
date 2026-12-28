"""Three fact stories (1/3-3/3) and the reusable highlight cover. Story-safe text zone y 250-1600."""
import numpy as np, cv2, sys
from PIL import Image, ImageDraw
from render import *
F_IM = F_INT
def out(fr, p): im = Image.fromarray((np.clip(fr, 0, 1) * 255 + .5).astype(np.uint8)); im.save(p); return im
def fact(n, base, head, body, cta=None):
    fr = base * (1 - .40 * VIG)[..., None]; fr = fr * (1 - .965 * sst(YY, 700, 1120))[..., None]; fr = fr * (1 - .55 * np.clip((420 - YY) / 420, 0, 1))[..., None]
    fr = np.ascontiguousarray(np.clip(fr + DITHER, 0, 1), np.float32)
    def put(t, f, s, col, y, tr=0, x=None, mx=930):
        ti = text_img(t, f, s, col, tr, shadow=.85, blur=12)
        while ti['w'] > mx: s -= 2; ti = text_img(t, f, s, col, tr, shadow=.85, blur=12)
        blit(fr, ti, (W - ti['w']) / 2 if x is None else x, y); return ti
    blit(fr, LOGO_S, (W - LOGO_S['w']) / 2, 262, .95)
    y = 930; a = text_img('FAKT', F_INTB, 36, GOLD, 18, shadow=.8); b = text_img(f'{n}/3', F_PLAYB, 92, GOLD, shadow=.8); tw = a['w'] + 34 + b['w']; blit(fr, a, (W - tw) / 2, y + 44); blit(fr, b, (W - tw) / 2 + a['w'] + 34, y)
    fr[1062:1065, 440:640] = GOLDF
    y = 1088
    for t, c, s in head: ti = put(t, F_PLAYB, s, c, y); y += int(s * 1.16)
    y += 34
    for t in body: put(t, F_IM, 46, IVORY, y); y += 62
    if cta: put(cta, F_INTB, 32, GOLD, y + 34, 12)
    return out(fr, f'Kinq_fakt_{n}_3.png')
A = fact(1, mono(view(raw(12, 7.0), 1.0, .5, .5), 1.05), [('Bu şiri', IVORY, 104), ('KİNODA GÖRMÜSÜNÜZ', GOLD, 104)], ['Bakılı Kinq 1974-cü ilin məşhur filmində', 'çəkilib: «İtalyanların Rusiyada', 'inanılmaz sərgüzəştləri».'])
B_ = fact(2, eerie(view(raw(9, 2.35), 1.62, .31, .425), .6), [('Atanın adı', IVORY, 104), ('LEV İDİ', GOLD, 150)], ['Rusca «lev» — şir deməkdir.', 'Evində şir saxlayan adamın öz adı', 'da «Şir» idi: Lev Berberov.'])
lamp = eerie(view(raw(3, 2.0), 3.4, .9, .19), .8) * .85
C_ = fact(3, lamp, [('Ailə', IVORY, 104), ('ATASIZ QALDI', GOLD, 118)], ['1978-ci ildə Lev Berberov vəfat etdi.', 'Ailə şirlə tək qaldı.', 'Faciəyə iki il qalırdı.'], 'TAM VİDEO SƏHİFƏDƏ')
def cover():
    S = 2; fr = np.zeros((H, W, 3), np.float32) + np.array([.020, .030, .036], np.float32)
    g = np.exp(-(((XX - 540) / 520) ** 2 + ((YY - 960) / 520) ** 2))[..., None]; fr += g * np.array([.075, .085, .085], np.float32); fr = np.ascontiguousarray(fr + DITHER, np.float32)
    m = Image.new('L', (W * S, H * S), 0); d = ImageDraw.Draw(m); cx, cy, r, L, w = 540 * S, 960 * S, 268 * S, 128 * S, 24 * S          # viewfinder corners: "kadr"
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = cx + sx * r, cy + sy * r
            d.rounded_rectangle(sorted_box(x, y, x - sx * L, y + (-sy) * w), w // 2, fill=255); d.rounded_rectangle(sorted_box(x, y, x - sx * w, y - sy * L), w // 2, fill=255)
    a = np.asarray(m.resize((W, H), Image.LANCZOS), np.float32)[..., None] / 255.; fr = fr * (1 - a) + a * GOLDF
    ti = text_img('?', F_PLAYB, 430, IVORY, shadow=0); ys, xs = np.where(ti['a'] > .5); blit(fr, ti, 540 - (xs.min() + xs.max()) / 2 + ti['pad'], 960 - (ys.min() + ys.max()) / 2 + ti['pad'])
    return out(fr, 'Highlight_FAKTLAR_icon.png')
def sorted_box(x0, y0, x1, y1): return [min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)]
I = cover(); sq = I.crop((0, 420, 1080, 1500))
sh = Image.new('RGB', (1960, 850), (245, 245, 245))
for i, im in enumerate((A, B_, C_)): sh.paste(im.resize((478, 850), Image.LANCZOS), (i * 490, 0))
for s, y in ((420, 20), (150, 500)):
    c = sq.resize((s, s), Image.LANCZOS); k = Image.new('L', (s * 4, s * 4), 0); ImageDraw.Draw(k).ellipse((0, 0, s * 4, s * 4), fill=255); sh.paste(c, (1490, y), k.resize((s, s), Image.LANCZOS))
sh.save('qc/facts.jpg', quality=93)
