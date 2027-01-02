from render import *
b = view(grade(CL['a1'].get(40).astype(np.float32) / 255., 'ai'), 1.0, .5, .5) * 1.0
d = view(grade(raw('fc', 1.0), 'dusk'), 1.0, .5, .42, W, 1100)
x = view(grade(raw('a1', 1.6), 'ai'), 1.02, .5, .5) * 1.15; s = 330; fr = np.zeros_like(x); fr[s:] = x[:H - s]; fr[:s] = x[:s][::-1] * np.linspace(.1, 1, s)[:, None, None]
fr = fr * (1 - .62 * np.clip((900 - YY) / 260, 0, 1))[..., None]; fr = fr * (1 - .86 * np.clip((YY - 1180) / 190, 0, 1))[..., None]; fr = np.ascontiguousarray(np.clip(fr, 0, 1), np.float32)
def c(t, f, s, col, y, mw=1000):
    ti = text_img(t, f, s, col, 0, shadow=.95, blur=16)
    while ti['w'] > mw: s -= 2; ti = text_img(t, f, s, col, 0, shadow=.95, blur=16)
    blit(fr, ti, (W - ti['w']) / 2, y)
blit(fr, logo_img(300), 390, 292, .97); c('SƏADƏT', F_PLAYB, 250, GOLD, 372); c('SARAYI', F_PLAYB, 250, GOLD, 606); c('Burada nə', F_PLAYI, 128, IVORY, 1270); c('BAŞ VERİB?', F_PLAYB, 160, RED, 1396)
im = Image.fromarray((np.clip(fr, 0, 1) * 255 + .5).astype(np.uint8)); im.save('cover.jpg', quality=95)
q = Image.new('RGB', (900, 800), (40, 40, 40)); q.paste(im.resize((450, 800), Image.LANCZOS), (0, 0)); g = im.crop((0, 240, 1080, 1680)); q.paste(g.resize((360, 480), Image.LANCZOS), (500, 20)); q.paste(g.resize((150, 200), Image.LANCZOS), (500, 540)); q.save('qc/cover.jpg', quality=92)
