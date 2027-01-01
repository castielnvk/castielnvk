from render import *
fr = view(grade(raw('milk', 5.6), 'milk'), 1.12, .5, .50); ap = view(grade(raw('ap', 17.2), 'sick'), 1.08, .50, .35, W, 760)
m = np.clip((np.arange(H) - 470) / 230, 0, 1)[:, None, None]; t = np.zeros_like(fr); t[:760] = ap; fr = t * (1 - m) + fr * m
fr = fr * (1 - .80 * np.exp(-(np.abs(YY - 1400) / 250) ** 4))[..., None] * (1 - .35 * VIG)[..., None]; fr = np.ascontiguousarray(np.clip(fr, 0, 1), np.float32)
def c(t, f, s, col, y, tr=0):
    ti = text_img(t, f, s, col, tr, shadow=.9, blur=14)
    while ti['w'] > 960: s -= 2; ti = text_img(t, f, s, col, tr, shadow=.9, blur=14)
    blit(fr, ti, (W - ti['w']) / 2, y)
blit(fr, logo_img(360), 360, 330, .97); c('SUMQAYIT', F_INTB, 52, GOLD, 1175, 24); fr[1250:1253, 440:640] = GOLDF
c('FƏHLƏLƏRƏ NİYƏ', F_PLAYB, 112, IVORY, 1262, 2); c('SÜD VERİRDİLƏR?', F_PLAYB, 124, GOLD, 1392)
im = Image.fromarray((np.clip(fr, 0, 1) * 255 + .5).astype(np.uint8)); im.save('cover.jpg', quality=95); im.resize((506, 900)).save('qc/cover.jpg')
