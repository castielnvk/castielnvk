from render import *
x = view(grade(raw('a4', .9), 'ai'), 1.0, .5, .5) * 1.25; s = 300; fr = np.zeros_like(x); fr[s:] = x[:H - s]; fr[:s] = x[:s][::-1] * np.linspace(.2, 1, s)[:, None, None]; fr = fr * (1 - .5 * np.clip((700 - YY) / 300, 0, 1))[..., None]
fr = fr * (1 - .80 * np.clip((YY - 1200) / 160, 0, 1))[..., None]; fr = np.ascontiguousarray(np.clip(fr, 0, 1), np.float32)
def c(t, f, s, col, y, mw=980):
    ti = text_img(t, f, s, col, 0, shadow=.95, blur=16)
    while ti['w'] > mw: s -= 2; ti = text_img(t, f, s, col, 0, shadow=.95, blur=16)
    blit(fr, ti, (W - ti['w']) / 2, y); return s
blit(fr, logo_img(300), 390, 300, .97); print(c('HADRUT', F_PLAYB, 320, GOLD, 395, 1010)); c('Qəbirləri kim', F_PLAYI, 130, IVORY, 1285); c('AÇIRDI?', F_PLAYB, 170, IVORY, 1400)
im = Image.fromarray((np.clip(fr, 0, 1) * 255 + .5).astype(np.uint8)); im.save('cover.jpg', quality=95)
s = Image.new('RGB', (900, 800), (40, 40, 40)); s.paste(im.resize((450, 800), Image.LANCZOS), (0, 0)); g = im.crop((0, 240, 1080, 1680)); s.paste(g.resize((360, 480), Image.LANCZOS), (500, 20)); s.paste(g.resize((150, 200), Image.LANCZOS), (500, 540)); s.save('qc/cover.jpg', quality=92)
