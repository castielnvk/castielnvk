import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
A='/workspace/castielnvk/gulay-zeynalli-kesf-et/project/assets/'
OUT='/workspace/castielnvk/gulay-zeynalli-kesf-et/highlight/concepts/'
import os; os.makedirs(OUT,exist_ok=True)
S=4
def bg(w,h):
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    r=np.sqrt(((xx-w/2)/(w*0.75))**2+((yy-h/2)/(h*0.55))**2)
    c0=np.array([22,104,78]);c1=np.array([5,38,29]);t=np.clip(r,0,1)[...,None]**1.2
    return Image.fromarray((c0*(1-t)+c1*t).astype(np.uint8)).convert('RGBA')
def gold(mask):
    w,h=mask.size;yy=np.linspace(0,1,h)[:,None,None]
    top=np.array([252,226,160]);mid=np.array([228,176,84]);bot=np.array([184,128,46])
    g=np.where(yy<0.5,top+(mid-top)*(yy/0.5),mid+(bot-mid)*((yy-0.5)/0.5))
    im=Image.fromarray(np.broadcast_to(g,(h,w,3)).astype(np.uint8)).convert('RGBA');im.putalpha(mask);return im
def mic(d,cx,cy,s,lw):
    # capsule + U holder + stand
    w=0.20*s;h=0.42*s
    d.rounded_rectangle([cx-w,cy-h,cx+w,cy+0.05*s],radius=int(w),fill=255)
    d.arc([cx-0.32*s,cy-0.30*s,cx+0.32*s,cy+0.24*s],0,180,fill=255,width=lw)
    d.line([cx,cy+0.24*s,cx,cy+0.42*s],fill=255,width=lw)
    d.line([cx-0.16*s,cy+0.42*s,cx+0.16*s,cy+0.42*s],fill=255,width=lw)
def person(d,cx,cy,s):
    r=0.20*s;d.ellipse([cx-r,cy-0.62*s-r,cx+r,cy-0.62*s+r],fill=255)
    w=0.43*s;d.rounded_rectangle([cx-w,cy-0.30*s,cx+w,cy+0.52*s],radius=int(0.36*s),fill=255)
def waves(d,cx,cy,s,lw,side):
    for k,r in enumerate((0.30,0.48)):
        R=r*s; a0,a1=(-40,40) if side>0 else (140,220)
        d.arc([cx-R,cy-R,cx+R,cy+R],a0,a1,fill=255,width=lw)
def concept(kind,size=620):
    W=H=size*S;m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);s=W*0.64;cx,cy=W/2,H/2;lw=int(0.065*s)
    if kind=='mic_guest':      # guest + studio mic
        p=Image.new('L',(W,H),0);person(ImageDraw.Draw(p),cx-0.22*s,cy+0.12*s,s*0.95)
        mm=Image.new('L',(W,H),0);mic(ImageDraw.Draw(mm),cx+0.42*s,cy+0.05*s,s*0.75,int(lw*0.8))
        gap=mm.filter(ImageFilter.MaxFilter(int(0.06*s)//2*2+1))
        m=ImageChops.lighter(ImageChops.subtract(p,gap),mm)
        clip=Image.new('L',(W,H),0);ImageDraw.Draw(clip).rectangle([0,0,W,cy+0.62*s],fill=255);m=ImageChops.multiply(m,clip)
    elif kind=='onair':        # ON AIR lamp
        f=ImageFont.truetype(A+'Archivo-Black.ttf',int(0.30*s))
        d.rounded_rectangle([cx-0.78*s,cy-0.36*s,cx+0.78*s,cy+0.36*s],radius=int(0.18*s),outline=255,width=lw)
        t='ON AIR';tw=f.getlength(t);d.text((cx-tw/2,cy-0.21*s),t,font=f,fill=255)
        for x in (-0.5,0.5): d.line([cx+x*s,cy-0.36*s,cx+x*0.8*s,cy-0.62*s],fill=255,width=int(lw*0.7))
    elif kind=='mic_waves':    # mic + broadcast waves
        mic(d,cx,cy,s*0.95,lw);waves(d,cx,cy-0.18*s,s*1.35,int(lw*0.8),1);waves(d,cx,cy-0.18*s,s*1.35,int(lw*0.8),-1)
    elif kind=='headphones':   # headphones + star (guest of the studio)
        R=0.62*s;d.arc([cx-R,cy-R*0.95,cx+R,cy+R],190,350,fill=255,width=lw)
        for sx in (-1,1):
            x=cx+sx*0.60*s;d.rounded_rectangle([x-0.16*s,cy-0.05*s,x+0.16*s,cy+0.48*s],radius=int(0.12*s),fill=255)
        pts=[];R2=0.24*s
        for k in range(10):
            rr=R2 if k%2==0 else R2*0.42;a=np.pi*k/5-np.pi/2;pts.append((cx+rr*np.cos(a),cy+0.18*s+rr*np.sin(a)))
        d.polygon(pts,fill=255)
    return m.resize((size,size),Image.LANCZOS)
names={'mic_guest':'A_Qonaq_ve_mikrofon','onair':'B_ON_AIR','mic_waves':'C_Mikrofon_efir_dalgalari','headphones':'D_Qulaqliq_ulduz'}
prev=[]
for k,n in names.items():
    for (w,h,suf) in [(1080,1920,'story_1080x1920'),(1080,1080,'1080x1080')]:
        im=bg(w,h);m=concept(k);sz=m.size[0]
        sh=Image.new('RGBA',(sz,sz),(0,0,0,0));sh.putalpha(m.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*0.45)))
        x,y=(w-sz)//2,(h-sz)//2;im.alpha_composite(sh,(x,y+12));im.alpha_composite(gold(m),(x,y))
        R=int(1080*0.40);ring=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(ring).ellipse([2*(w//2-R),2*(h//2-R),2*(w//2+R),2*(h//2+R)],outline=255,width=8)
        rg=Image.new('RGBA',(w,h),(232,184,96,0));rg.putalpha(ring.resize((w,h),Image.LANCZOS).point(lambda v:int(v*0.85)));im.alpha_composite(rg)
        im.convert('RGB').save(f'{OUT}{n}_{suf}.png')
        if suf=='1080x1080': prev.append((n,im.convert('RGB')))
# preview sheet with IG-style circles
P=Image.new('RGB',(4*300+50,420),'white');dd=ImageDraw.Draw(P);f=ImageFont.truetype(A+'Archivo-Bold.ttf',22)
for i,(n,im) in enumerate(prev):
    s=240;c=im.resize((s,s));mk=Image.new('L',(s,s),0);ImageDraw.Draw(mk).ellipse([0,0,s-1,s-1],fill=255)
    P.paste(c,(30+i*300,30),mk);s2=90;c2=im.resize((s2,s2));mk2=Image.new('L',(s2,s2),0);ImageDraw.Draw(mk2).ellipse([0,0,s2-1,s2-1],fill=255)
    P.paste(c2,(105+i*300,285),mk2);dd.text((30+i*300+120-f.getlength(n.split('_')[0])/2,385),n.split('_')[0],font=f,fill=(20,20,20))
P.save(OUT+'_preview.png');print('ok')
