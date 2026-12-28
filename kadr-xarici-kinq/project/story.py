"""Story background: the two half-faces look over the top of the shared post; the middle stays dark. Text only in the safe strip below the post."""
import numpy as np, cv2
from PIL import Image
from render import *
a = eerie(view(raw(9, 2.35), 1.42, .347, .489), .35); b = mono(view(raw(10, 6.0), 1.53, .372, .543), .95)
k = sst(np.arange(W, dtype=np.float32), W/2-10, W/2+10)[None, :, None]; base = (a*(1-k)+b*k).astype(np.float32)
soft = cv2.resize(cv2.GaussianBlur(cv2.resize(base, (270, 480), interpolation=cv2.INTER_AREA), (0, 0), 9), (W, H), interpolation=cv2.INTER_CUBIC)
m = sst(YY, 470, 760)[..., None]; fr = base*(1-m) + soft*m                       # sharp eyes, then it melts away
fr *= (1 - .80*sst(YY, 430, 900) - .10*sst(YY, 1250, 1600))[..., None]
fr *= (1 - .42*VIG)[..., None]; fr *= (1 - .45*np.clip((230-YY)/230, 0, 1))[..., None]
amb = np.exp(-(((XX-250)/430)**2 + ((YY-1580)/300)**2))[..., None]*np.array([.20,.115,.045], np.float32) + np.exp(-(((XX-860)/430)**2 + ((YY-1580)/300)**2))[..., None]*np.array([.045,.075,.095], np.float32)
fr = np.ascontiguousarray(np.clip(fr + amb + DITHER, 0, 1), np.float32)
Image.fromarray((fr*255+.5).astype(np.uint8)).save('Kinq_story_fon_sade.png')
def c(t,f,s,col,y,tr=0): ti=text_img(t,f,s,col,tr,shadow=.9,blur=14); blit(fr,ti,(W-ti['w'])/2,y)
c('YENİ VİDEO', F_PLAYB, 104, GOLD, 1478, 6); c('PAYLAŞILDI', F_INTB, 34, IVORY, 1618, 22)
Image.fromarray((fr*255+.5).astype(np.uint8)).save('Kinq_story_fon_yazili.png')
cov = Image.open('Kinq_Kadr_Xarici_thumbnail.jpg'); sh = Image.new('RGB', (1660, 960), 'white')
def mock(p, w, y0, h):
    im = Image.open(p).copy(); r = cov.resize((w, int(w*16/9))); d = (r.height-h)//2; r = r.crop((0, d, w, d+h)); mk = Image.new('L', r.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0,0,*r.size), 36, fill=255); im.paste(r, ((W-w)//2, y0), mk); return im
for i, im in enumerate((Image.open('Kinq_story_fon_yazili.png'), mock('Kinq_story_fon_yazili.png', 800, 460, 1000), mock('Kinq_story_fon_sade.png', 720, 450, 1080))): sh.paste(im.resize((540, 960)), (i*560, 0))
sh.save('qc/story.jpg', quality=92)
