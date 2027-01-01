from render import *
fr = view(grade(raw('milk', 2.6), 'milk'), 1.10, .5, .48) * 1.08; ap = view(grade(raw('ap', 17.2), 'sick'), 1.12, .46, .40, W, 900) * 1.05
m = np.clip((np.arange(H) - 560) / 300, 0, 1)[:, None, None]; m = m * m * (3 - 2 * m); t = np.zeros_like(fr); t[:900] = ap; fr = t * (1 - m) + fr * m
fr = fr * (1 - .55 * np.exp(-(np.abs(YY - 560) / 170) ** 4))[..., None] * (1 - .88 * np.clip((YY - 1330) / 130, 0, 1))[..., None] * (1 - .30 * VIG)[..., None]; fr = np.ascontiguousarray(np.clip(fr, 0, 1), np.float32)
def c(t, f, s, col, y, tr=0, mw=980):
    ti = text_img(t, f, s, col, tr, shadow=.95, blur=16)
    while ti['w'] > mw: s -= 2; ti = text_img(t, f, s, col, tr, shadow=.95, blur=16)
    blit(fr, ti, (W - ti['w']) / 2, y); return s
blit(fr, logo_img(300), 390, 300, .97); print(c('SUMQAYIT', F_PLAYB, 300, GOLD, 430, 0, 1010))
c('Fəhlələrə niyə', F_PLAYI, 104, IVORY, 1400); c('SÜD VERİRDİLƏR?', F_PLAYB, 118, IVORY, 1510)
im = Image.fromarray((np.clip(fr, 0, 1) * 255 + .5).astype(np.uint8)); im.save('cover.jpg', quality=95)
s = Image.new('RGB', (900, 800), (40, 40, 40)); s.paste(im.resize((450, 800), Image.LANCZOS), (0, 0)); g = im.crop((0, 240, 1080, 1680)); s.paste(g.resize((360, 480), Image.LANCZOS), (500, 20)); s.paste(g.resize((150, 200), Image.LANCZOS), (500, 540)); s.save('qc/cover.jpg', quality=92)
