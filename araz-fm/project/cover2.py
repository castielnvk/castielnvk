from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
import numpy as np
F='/tmp/claude-0/s/941751227324/scratchpad/araz2/fonts/'; W,H=1080,1920
rng=np.random.default_rng(4)
# background: the tree and fireplace from the film, soft focus
b=Image.open('c_2.8.png').convert('RGB').crop((14,20,470,831)).resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(20))
b=ImageEnhance.Color(b).enhance(1.25)
# bokeh fairy lights around the edges
lay=Image.new('RGB',(W,H)); 
for _ in range(46):
    x=int(rng.choice([rng.uniform(-20,190),rng.uniform(890,1100)])) if rng.random()<.75 else int(rng.uniform(0,W))
    y=int(rng.uniform(60,1250)); r=int(rng.uniform(10,44)); o=Image.new('RGB',(W,H))
    k=rng.uniform(.25,.7); ImageDraw.Draw(o).ellipse((x-r,y-r,x+r,y+r),fill=tuple(int(c*k) for c in (255,196,104)))
    lay=ImageChops.screen(lay,o)
b=ImageChops.screen(b,lay.filter(ImageFilter.GaussianBlur(3)))
a=np.asarray(b).astype(float); y=np.arange(H)[:,None,None]
a*=1-0.93*np.clip((y-1000)/330,0,1)**1.1; a*=1-0.55*np.clip((470-y)/300,0,1)
bg=Image.fromarray(np.clip(a,0,255).astype('uint8')).convert('RGBA')
# old photo print: the brothers, warm faded tone
p=Image.open('c_16.8.png').convert('RGB').crop((14,110,706,740))
pw=725; p=p.resize((pw,round(p.height*pw/p.width)),Image.LANCZOS)
p=ImageEnhance.Brightness(p).enhance(1.38); p=ImageEnhance.Contrast(p).enhance(1.05).filter(ImageFilter.UnsharpMask(2,60,2))
q=np.asarray(p).astype(float); q=q*np.array([1.05,1.0,.88])+np.array([12,8,2])+rng.normal(0,5,(p.height,p.width,1))
p=Image.fromarray(np.clip(q,0,255).astype('uint8'))
bd=34; bot=112; card=Image.new('RGB',(pw+2*bd,p.height+bd+bot),(244,236,218)); card.paste(p,(bd,bd))
hf=ImageFont.truetype(F+'Caveat.ttf',92); hf.set_variation_by_axes([700])
ImageDraw.Draw(card).text((card.width/2,p.height+bd+bot/2-4),'Araz, 1989',font=hf,fill=(62,48,40),anchor='mm')
c=Image.new('RGBA',(card.width+8,card.height+8),(244,236,218,0)); c.paste(card,(4,4)); c=c.resize((c.width*2,c.height*2),Image.LANCZOS).rotate(3,Image.BICUBIC,expand=True); c=c.resize((c.width//2,c.height//2),Image.LANCZOS)
sh=Image.new('RGBA',(W,H)); s=Image.new('RGBA',c.size,(0,0,0,215)); s.putalpha(c.getchannel('A').point(lambda v:int(v*.85)))
px,py=(W-c.width)//2,396
sh.paste(s,(px+10,py+26),s); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26))); bg.alpha_composite(c,(px,py))
lg=Image.open('/tmp/claude-0/s/941751227324/scratchpad/araz2/src/logo.png').convert('RGBA'); lg=lg.crop(lg.getbbox())
lw=290; lg=lg.resize((lw,round(lg.height*lw/lg.width)),Image.LANCZOS); bg.alpha_composite(lg,((W-lw)//2,268))
d=ImageDraw.Draw(bg)
def fit(t,f,w):
    z=40
    while ImageFont.truetype(F+f,z).getlength(t)<w: z+=1
    return ImageFont.truetype(F+f,z)
def cen(t,f,top,fill):
    x0,y0,x1,y1=d.textbbox((0,0),t,font=f); d.text(((W-x1+x0)/2-x0,top-y0),t,font=f,fill=fill); return top+y1-y0
print('photo bottom',py+c.height)
e=cen('31 DEKABR',fit('31 DEKABR','Oswald-SemiBold.ttf',840),1304,(255,255,255))
e=cen('təkcə Yeni il deyil',fit('təkcə Yeni il deyil','Oswald-Regular.ttf',620),e+40,(255,203,120)); print('text bottom',e)
o=bg.convert('RGB'); o.save('reel_cover_v2.png'); g=o.crop((0,240,W,1680))
k=Image.new('RGB',(1240,960),(255,255,255)); k.paste(o.resize((540,960),Image.LANCZOS),(0,0)); k.paste(g.resize((400,533),Image.LANCZOS),(580,0)); k.paste(g.resize((180,240),Image.LANCZOS),(1020,0)); k.save('check2.png')
