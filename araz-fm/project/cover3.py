from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
F='/tmp/claude-0/s/941751227324/scratchpad/araz2/fonts/'; W,H=1080,1920
b=Image.open('m_2.4.png').convert('RGB').crop((14,18,706,1248)).resize((W,H),Image.LANCZOS)
b=ImageEnhance.Brightness(b).enhance(1.14); b=ImageEnhance.Color(b).enhance(1.08); b=b.filter(ImageFilter.UnsharpMask(2.2,75,2))
a=np.asarray(b).astype(float); y=np.arange(H)[:,None,None]
s=np.clip((y-1010)/420,0,1); s=s*s*(3-2*s); a=a*(1-.94*s)+np.array([9,6,5])*.94*s
a+=np.random.default_rng(1).normal(0,2.5,(H,W,1))
bg=Image.fromarray(np.clip(a,0,255).astype('uint8')).convert('RGBA'); d=ImageDraw.Draw(bg)
def line(t,font,w,top,fill,sp=0):
    z=20
    ln=lambda f:sum(f.getlength(c) for c in t)+sp*(len(t)-1)
    while ln(ImageFont.truetype(F+font,z))<w: z+=1
    f=ImageFont.truetype(F+font,z); x=(W-ln(f))/2; bb=f.getbbox(t)
    if sp:
        for c in t: d.text((x,top-bb[1]),c,font=f,fill=fill); x+=f.getlength(c)+sp
    else: d.text((x,top-bb[1]),t,font=f,fill=fill)
    return top+bb[3]-bb[1]
e=line('31 DEKABR','Oswald-SemiBold.ttf',900,1235,(255,255,255))
lg=Image.open('/tmp/claude-0/s/941751227324/scratchpad/araz2/src/logo.png').convert('RGBA'); lg=lg.crop(lg.getbbox())
lw=300; lg=lg.resize((lw,round(lg.height*lw/lg.width)),Image.LANCZOS); bg.alpha_composite(lg,((W-lw)//2,e+58)); print('bottom',e+58+lg.height)
o=bg.convert('RGB'); o.save('reel_cover_v3.png'); g=o.crop((0,240,W,1680))
k=Image.new('RGB',(1240,960),(255,255,255)); k.paste(o.resize((540,960),Image.LANCZOS),(0,0)); k.paste(g.resize((400,533),Image.LANCZOS),(580,0)); k.paste(g.resize((180,240),Image.LANCZOS),(1020,0)); k.save('check3.png')
