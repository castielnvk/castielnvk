"""Reel cover in the Kadr Xarici cover system: story picture on top, Baku below, dark band, logo y 452, label y 706, hairline, ivory + gold Playfair."""
import numpy as np, cv2
from PIL import Image
from render import *
top = eerie(view(raw(10, 3.5), 1.0, .5, .325, W, 1000), .7) * 1.06
bot = eerie(view(raw(5, 0.8333), 1.0, .5, .61, W, 1000), .5) * 1.0
fr = np.zeros((H, W, 3), np.float32); fr[:1000] = top; cb = np.zeros_like(fr); cb[920:] = bot
m = np.clip((np.arange(H) - 920) / 80, 0, 1)[:, None, None]; fr = (fr * (1 - m) + cb * m).astype(np.float32)
fr *= (1 - .93 * np.exp(-(np.abs(YY - 945) / 262) ** 4))[..., None]
fr *= (1 - .4 * VIG)[..., None]; fr *= (1 - .5 * np.exp(-((YY - 490) / 80) ** 2 - ((XX - 540) / 300) ** 2))[..., None]
fr = np.ascontiguousarray(np.clip(fr, 0, 1), np.float32)
def c(t, f, s, col, y, tr=0, mx=960):
    ti = text_img(t, f, s, col, tr, shadow=.9, blur=14)
    while ti['w'] > mx: s -= 2; ti = text_img(t, f, s, col, tr, shadow=.9, blur=14)
    blit(fr, ti, (W - ti['w']) / 2, y); return s
lgb = logo_img(360); blit(fr, lgb, (W - 360) / 2, 452, .97)
c('REAL HADİSƏ', F_INTB, 34, GOLD, 706, 18); fr[768:771, 440:640] = GOLDF
print(c('BAKIDA BİR', F_PLAYB, 122, IVORY, 772, 2), c('AİLƏ EVİNDƏ', F_PLAYB, 122, IVORY, 898, 2), c('ŞİR SAXLAYIRDI!', F_PLAYB, 122, GOLD, 1032, 0))
im = Image.fromarray((fr * 255 + .5).astype(np.uint8)); im.save('Kinq_Kadr_Xarici_thumbnail.jpg', quality=94)
g = Image.new('RGB', (1180, 960), 'white'); g.paste(im.resize((540, 960)), (0, 0)); g.paste(im.crop((0, 240, 1080, 1680)).resize((360, 480)), (560, 0)); g.paste(im.crop((0, 420, 1080, 1500)).resize((240, 240)), (930, 0)); g.save('qc/cover.jpg', quality=92)
