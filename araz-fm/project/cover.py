from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
F='/tmp/claude-0/s/941751227324/scratchpad/araz2/fonts/'
W,H=1080,1920
im=Image.open('c_15.2.png').convert('RGB')
im=im.crop((22,62,698,1262))                       # drop the rounded film border
s=1130/im.width; im=im.resize((1130,round(im.height*s)),Image.LANCZOS)
x0=-(1130-W)//2; y0=228
bg=Image.new('RGB',(W,H))
sky=im.crop((0,20,1130,140)).resize((1130,y0+160),Image.LANCZOS).filter(ImageFilter.GaussianBlur(45))
bg.paste(sky,(x0,0))
m=Image.new('L',im.size,255); md=ImageDraw.Draw(m)
for i in range(150): md.line([(0,i),(im.width,i)],fill=int(255*i/150))
bg.paste(im,(x0,y0),m)
bg=ImageEnhance.Brightness(bg).enhance(1.22); bg=ImageEnhance.Color(bg).enhance(1.12); bg=ImageEnhance.Contrast(bg).enhance(1.05)
bg=bg.filter(ImageFilter.UnsharpMask(2,70,2))
a=np.asarray(bg).astype(float)
a+=np.random.default_rng(1).normal(0,3.0,(H,W,1))   # fine grain hides the sky fill
y=np.arange(H)[:,None,None]
a*=1-0.86*np.clip((y-960)/420,0,1)**1.2             # dark base for the title
bg=Image.fromarray(np.clip(a,0,255).astype('uint8')).convert('RGBA')
lg=Image.open('/tmp/claude-0/s/941751227324/scratchpad/araz2/src/logo.png').convert('RGBA'); lg=lg.crop(lg.getbbox())
lg=lg.resize((300,round(lg.height*300/lg.width)),Image.LANCZOS); bg.alpha_composite(lg,((W-300)//2,292))
d=ImageDraw.Draw(bg)
def fit(txt,font,width):
    z=50
    while ImageFont.truetype(F+font,z).getlength(txt)<width: z+=1
    return ImageFont.truetype(F+font,z)
def centre(txt,f,top,fill):
    b=d.textbbox((0,0),txt,font=f); d.text(((W-(b[2]-b[0]))/2-b[0],top-b[1]),txt,font=f,fill=fill); return top+b[3]-b[1]
e=centre('31 DEKABR',fit('31 DEKABR','Oswald-SemiBold.ttf',860),1215,(255,255,255))
e=centre('təkcə Yeni il deyil',fit('təkcə Yeni il deyil','Oswald-Regular.ttf',700),e+48,(255,205,130))
print('text bottom',e,'(grid crop ends 1680)')
out=bg.convert('RGB'); out.save('reel_cover.png')
g=out.crop((0,240,W,1680)); g.save('grid.png')
p=Image.new('RGB',(1240,960),(255,255,255)); p.paste(out.resize((540,960),Image.LANCZOS),(0,0)); p.paste(g.resize((400,533),Image.LANCZOS),(580,0)); p.paste(g.resize((180,240),Image.LANCZOS),(1020,0)); p.save('check.png')
