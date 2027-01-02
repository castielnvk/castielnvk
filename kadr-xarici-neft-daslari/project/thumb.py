from render import *
top = grade(view(raw(7, 2.0), 1.12, .5, .30, W, 1000), 'warm'); bot = grade(view(raw(1, 4.5), 1.0, .5, .42, W, 1000), 'sea') * 1.12
fr = np.zeros((H, W, 3), np.float32); fr[:1000] = top; cb = np.zeros_like(fr); cb[920:] = bot; m = np.clip((np.arange(H) - 920) / 80, 0, 1)[:, None, None]; fr = fr * (1 - m) + cb * m
fr = fr * (1 - .92 * np.exp(-(np.abs(YY - 930) / 285) ** 4))[..., None] * (1 - .35 * VIG)[..., None]; fr = np.ascontiguousarray(np.clip(fr, 0, 1), np.float32)
def c(t, f, s, col, y, tr=0):
    ti = text_img(t, f, s, col, tr, shadow=.9, blur=14)
    while ti['w'] > 960: s -= 2; ti = text_img(t, f, s, col, tr, shadow=.9, blur=14)
    blit(fr, ti, (W - ti['w']) / 2, y)
blit(fr, logo_img(360), 360, 452, .97); c('NEFT DAŞLARI', F_INTB, 36, GOLD, 690, 18); fr[752:755, 440:640] = GOLDF
c('BU ŞƏHƏRİN', F_PLAYB, 124, IVORY, 758, 2); c('ALTINDA', F_PLAYB, 124, IVORY, 888, 2); c('NƏ YATIR?', F_PLAYB, 168, GOLD, 1010)
im = Image.fromarray((np.clip(fr, 0, 1) * 255 + .5).astype(np.uint8)); im.save('cover.jpg', quality=95); im.resize((506, 900)).save('qc/cover.jpg')
