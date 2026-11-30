import render as r, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter
cap=cv2.VideoCapture(r.S+"src/src.mp4"); cap.set(cv2.CAP_PROP_POS_FRAMES,int(50*60)); ok,fr=cap.read()
img=Image.fromarray(r.bg(5).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(img)
cx=r.crop_x(50); x0=int(np.clip(cx-247,0,1206-494)); cr=cv2.resize(fr[:,x0:x0+494],(760,850),interpolation=cv2.INTER_LANCZOS4)
bl=cv2.GaussianBlur(cr,(0,0),1.2); cr=cv2.addWeighted(cr,1.35,bl,-.35,0)
pv=Image.fromarray(cv2.cvtColor(cr,cv2.COLOR_BGR2RGB)); X,Y=160,330
sh=Image.new("RGBA",img.size); ImageDraw.Draw(sh).rounded_rectangle([X+6,Y+18,X+766,Y+868],14,fill=(0,0,0,160)); img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
m=Image.new("L",(760,850)); ImageDraw.Draw(m).rounded_rectangle([0,0,759,849],12,fill=255); img.paste(pv,(X,Y),m)
d=ImageDraw.Draw(img); d.rounded_rectangle([X-1,Y-1,X+760,Y+850],13,outline=r.CREAM+(210,),width=3)
# title band overlapping the photo bottom, inside centre square
d.rounded_rectangle([70,1060,1010,1470],16,fill=r.INK+(235,))
r.text_c(d,1095,"30 NOYABR · EV HEYVANLARI GÜNÜ",r.F(r.SANS_B,30),r.AMBER)
r.text_c(d,1155,"Onların dünyası",r.F(r.SERIF,84),r.CREAM)
r.text_c(d,1255,"yalnız bizdən",r.F(r.SERIF_I,84),r.AMBER)
r.text_c(d,1355,"ibarətdir",r.F(r.SERIF_I,84),r.AMBER)
r.paw(d,940,1110,26,r.TEAL)
img.convert("RGB").save(r.S+"out/Ev_Heyvanlari_Gunu_cover.jpg",quality=93)
