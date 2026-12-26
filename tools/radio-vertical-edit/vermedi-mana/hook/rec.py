# REC look for the hook: black & white footage, viewfinder, blinking REC; captions/logos stay in colour
import numpy as np, cv2, compose as C, glass_render as G
from engine import *
F_=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',46)
yy=np.arange(H)[:,None,None]; SCAN=np.where(yy%4<2,1.0,0.93).astype(np.float32)
_cap=C.draw_captions; _rng=np.random.default_rng(3); NOISE=[cv2.resize(_rng.normal(0,7,(H//2,W//2)).astype(np.float32),(W,H))[...,None] for _ in range(5)]
def overlay(ot):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); w=(255,255,255,235); x0,y0,x1,y1=70,290,1010,1628; L=90
    for x,y,sx,sy in ((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
        d.line([(x,y),(x+sx*L,y)],fill=w,width=7); d.line([(x,y),(x,y+sy*L)],fill=w,width=7)
    if (ot%1.0)<0.62: d.ellipse([104,330,144,370],fill=(255,35,45,255))
    d.text((162,350),'REC',font=F_,fill=w,anchor='lm',stroke_width=2,stroke_fill=(0,0,0,150))
    f=int(ot*30); d.text((104,1580),f'00:00:{f//30:02d}:{f%30:02d}',font=F_,fill=w,anchor='lm',stroke_width=2,stroke_fill=(0,0,0,150))
    return np.asarray(im)
def caps(dst,ot):
    g=dst@np.array([.299,.587,.114],np.float32); g=np.clip((g-128)*1.12+124,0,255)[...,None]
    dst[:]=np.clip(g*SCAN+NOISE[int(ot*30)%5],0,255); C.draw_logos(dst); rgba_blend(dst,overlay(ot),0,0); _cap(dst,ot)
C.draw_captions=caps
