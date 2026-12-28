"""python3 render.py still NAME t1 t2 ... | seg K N"""
import sys,json,subprocess as sp,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
from edl import *
W,H,FPS=1080,1920,25; NF=round(DUR*FPS); T="work/"
CR=(255,246,230); GO=(244,200,118); INK=(14,6,20)
cl=lambda p,a=0.,b=1.:float(min(max(p,a),b)); ease=lambda p:1-(1-cl(p))**3
def smooth(p): p=cl(p); return p*p*(3-2*p)
# ---------- footage
SAFE=dict(p_leyli=(0,.12,1,.74),kaftan=(.2,.08,.82,1),kaftan2=(.2,.08,.82,1),blue=(.02,.02,.9,.96),bluew=(.02,.02,.95,.96),red=(.22,0,.8,1),redc=(.22,0,.8,1),bloom=(.2,.12,.85,.88),bw=(.2,0,.7,1),bww=(.13,0,.7,1),
 tvc=(.05,0,.7,.92),tvw=(.1,.13,.9,.9),green=(0,.28,1,.72),dancers=(0,.14,1,.9),smile=(.05,.14,.95,.9),smile2=(.1,.14,.9,.9),hat=(.02,.03,.98,.97),bouq=(.02,.03,.98,.97),crowd1=(0,0,1,.95),crowd2=(.02,.03,.98,.97),
 wide=(.02,.03,.98,.97),p_fan=(.05,.13,.95,.86),p_rey=(0,.13,1,.75),p_gold=(0,.13,1,.75),p_trio=(0,.13,1,.75),mirror=(.2,0,.85,.95),stairs=(.3,0,.72,1))
@lru_cache(40)
def clip(n):
    x0,y0,x1,y1=SAFE[n]; w,h=map(int,raw(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",T+f"clips/{n}.mp4"]).decode().split(","))
    F=np.frombuffer(raw(["ffmpeg","-v","error","-i",T+f"clips/{n}.mp4","-f","rawvideo","-pix_fmt","rgb24","-"]),np.uint8).reshape(-1,h,w,3)
    out=[]
    for f in F:
        f=f[int(y0*h):int(y1*h),int(x0*w):int(x1*w)].astype(np.float32); g=f.mean(2,keepdims=True)
        if n not in("bw","bww","p_rey"): f=g+(f-g)*1.28
        f=((f/255).clip(0,1)**.92*255-128)*1.08+130
        out.append(cv2.imencode(".jpg",f.clip(0,255).astype(np.uint8),[1,94])[1])
    return out
def raw(c): return sp.run(c,capture_output=True,check=True).stdout
def fr(n,t):
    c=clip(n); return cv2.imdecode(c[int(cl(t*25,0,len(c)-1))],1)
def cover(f,w,h,z=1.,cx=.5,cy=.5):
    fh,fw=f.shape[:2]; s=max(w/fw,h/fh)*z; x=cl(cx*fw*s-w/2,0,fw*s-w); y=cl(cy*fh*s-h/2,0,fh*s-h)
    return cv2.warpAffine(f,np.float32([[s,0,-x],[0,s,-y]]),(int(w),int(h)),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)

# ---------- light and colour
J=dict(ruby=((72,4,30),(190,20,66),(255,122,84)),emerald=((2,50,46),(6,136,108),(246,204,110)),sapphire=((10,18,84),(36,80,205),(206,120,240)),
 amethyst=((48,8,80),(146,38,166),(255,128,150)),amber=((120,34,8),(226,104,24),(255,218,130)),peacock=((2,48,78),(0,144,164),(255,180,130)),night=((8,5,18),(34,18,58),(120,80,140)),grey=((22,22,24),(70,70,74),(150,150,150)))
yy,xx=np.mgrid[0:240,0:135].astype(np.float32); yy/=240; xx=xx/135*.5625
rg=np.random.default_rng(7); DU=rg.random((46,5)); GR=rg.normal(0,1,(6,H//2,W//2,1)).astype(np.float32)
def bg(j,t,n=None,tt=0,dust=1.):
    d,m,g=[np.float32(c) for c in J[j]]; f=np.empty((240,135,3),np.float32); f[:]=d
    for c,x,y,r,a in((m,.12+.10*np.sin(t*.7),.22,.34,1.),(m,.48+.08*np.cos(t*.6),.80,.36,.95),(g,.46+.10*np.sin(t*.9+1),.12+.05*np.cos(t),.20,.62),(g,.05,.62+.10*np.sin(t*.8),.17,.42)):
        w=np.exp(-((xx-x)**2+(yy-y)**2)/(r*r))[...,None]*a; f=f*(1-w)+c*w
    if n:
        b=cv2.GaussianBlur(cv2.resize(cover(fr(n,tt),270,480),(135,240)),(0,0),9).astype(np.float32); f=f*.72+(b*1.1)*.28
    f=cv2.resize(f,(W,H),interpolation=cv2.INTER_CUBIC)
    if dust:
        for x,y,r,s_,p in DU:
            X=(x*1.1*W+24*np.sin(t*.8+p*9)); Y=((y-t*(.015+.035*s_))%1)*H; glow(f,X,Y,3+r*r*17,np.float32(J[j][2])*.5+110,(.16+.4*s_)*(.6+.4*np.sin(t*2.2+p*20))*dust*(1 if r<.8 else .4))
    return f
@lru_cache(40)
def spot(r): q=np.mgrid[-r:r+1,-r:r+1].astype(np.float32); d=np.hypot(*q)/r; return (np.clip(1-d,0,1)**1.4)[...,None]
def glow(f,x,y,r,c,a):
    r=int(max(3,r)); x,y=int(x),int(y); X0,Y0,X1,Y1=max(0,x-r),max(0,y-r),min(W,x+r+1),min(H,y+r+1)
    if X1>X0 and Y1>Y0: k=spot(r)[Y0-y+r:Y1-y+r,X0-x+r:X1-x+r]*a; R=f[Y0:Y1,X0:X1]; R+=(np.float32(c)-R)*k
# ---------- sprites (premultiplied)
def paste(f,s,cx,cy,sc=1.,rot=0.,op=1.):
    rgb,a=s; h,w=a.shape; c,sn=sc*np.cos(rot),sc*np.sin(rot); hw,hh=int((abs(c)*w+abs(sn)*h)/2)+3,int((abs(sn)*w+abs(c)*h)/2)+3
    X0,Y0,X1,Y1=max(0,int(cx-hw)),max(0,int(cy-hh)),min(W,int(cx+hw)),min(H,int(cy+hh))
    if X1<=X0 or Y1<=Y0 or sc<=.01 or op<=0: return
    M=np.float32([[c,-sn,cx-X0-c*w/2+sn*h/2],[sn,c,cy-Y0-sn*w/2-c*h/2]]); sz=(X1-X0,Y1-Y0)
    A=cv2.warpAffine(a,M,sz,flags=cv2.INTER_LINEAR)[...,None]*op; C=cv2.warpAffine(rgb,M,sz,flags=cv2.INTER_LINEAR)*op; R=f[Y0:Y1,X0:X1]; R*=1-A; R+=C
@lru_cache(60)
def frame(w,h,shape):
    """mask, soft shadow, thin gold line"""
    P=60; k=3; def_=lambda ins,wd=None:None
    def m(ins,line=0):
        im=Image.new("L",((w+2*P)*2,(h+2*P)*2)); d=ImageDraw.Draw(im); b=[(P+ins)*2,(P+ins)*2,(P+w-ins)*2,(P+h-ins)*2]; kw=dict(fill=255) if not line else dict(outline=255,width=line)
        if shape=="arch":
            r=(w-2*ins); d.rounded_rectangle(b,min(r,h-2*ins)-4,corners=(True,True,False,False),**kw)
        elif shape=="circle": d.ellipse(b,**kw)
        else: d.rounded_rectangle(b,28,**kw)
        return np.asarray(im.resize((w+2*P,h+2*P),Image.LANCZOS),np.float32)/255
    a=m(0); return a,cv2.GaussianBlur(a,(0,0),24)*.6,m(-14,5),P
def win(f,n,t,cx,cy,w,h,shape="r",z=1.,fx=.5,fy=.5,op=1.,line=True,sc=1.):
    a,sh,ln,P=frame(w,h,shape); paste(f,(np.float32(INK)*sh[...,None],sh),cx,cy+26,sc,0,op)
    im=cover(fr(n,t),w,h,z,fx,fy).astype(np.float32); C=cv2.copyMakeBorder(im,P,P,P,P,cv2.BORDER_CONSTANT)
    g=np.linspace(1.04,.82,h+2*P,dtype=np.float32)[:,None,None]; paste(f,(C*g*a[...,None],a),cx,cy,sc,0,op)
    if line: paste(f,(np.float32(GO)*ln[...,None],ln),cx,cy,sc,0,op*.95)
FONT={"P":"PlayfairDisplay_800ExtraBold","I":"PlayfairDisplay_800ExtraBold_Italic","M":"Montserrat_700Bold"}
LN=['lnum']
@lru_cache(20)
def font(k,s): return ImageFont.truetype(f"fonts/{FONT[k]}.ttf",s)
@lru_cache(600)
def txt(s,k,size,c="gold",blur=16,sa=.55):
    F=font(k,size); asc,des=F.getmetrics(); P=50; w=int(F.getlength(s,features=LN))+2*P; h=asc+des+2*P
    im=Image.new("L",(w,h)); ImageDraw.Draw(im).text((P,P),s,font=F,fill=255,features=LN); a=np.asarray(im,np.float32)/255
    if c=="gold": q=((np.arange(h,dtype=np.float32)-P-asc*.25)/(asc*.8)).clip(0,1)[:,None,None]; rgb=np.float32((255,242,204))*(1-q)+np.float32((232,168,78))*q
    else: rgb=np.float32(c)[None,None]
    s_=cv2.GaussianBlur(np.roll(a,6,0),(0,0),blur)*sa; A=a+s_*(1-a); return (rgb*a[...,None]+np.float32(INK)*(s_*(1-a))[...,None]).astype(np.float32),A
def title(f,s,k,size,cx,cy,u,c="gold",mw=920,op=1.,st=.035,sc=1.):
    """letters rise and settle one after another; cy = vertical centre of capitals"""
    F=font(k,size); L=F.getlength(s,features=LN)
    if L>mw: size=int(size*mw/L); F=font(k,size); L=F.getlength(s,features=LN)
    asc,des=F.getmetrics()
    if u>st*len(s)+.45 or 1 and u>st*len(s)+.45: paste(f,txt(s,k,size,c),cx,cy+(des-asc)/2+size*.36,sc,0,op); return
    for i,ch in enumerate(s):
        p=ease((u-st*i)/.45)
        if p<=0 or ch==" ": continue
        x=cx-L/2+F.getlength(s[:i+1],features=LN)-F.getlength(ch,features=LN)/2; paste(f,txt(ch,k,size,c),x,cy+(des-asc)/2+size*.36+(1-p)*70,sc,0,op*p)
def small(f,s,cx,cy,u,c=CR,size=36,tr=9):
    F=font("M",size); L=sum(F.getlength(ch)+tr for ch in s)-tr; x=cx-L/2
    for ch in s: w=F.getlength(ch); paste(f,txt(ch,"M",size,c,8,.6),x+w/2,cy,1,0,ease(u/.5)); x+=w+tr
def hair(f,cx,y,w,u):
    w=w*ease(u/.6)/2
    if w>1: cv2.line(f,(int(cx-w),int(y)),(int(cx+w),int(y)),[float(v) for v in GO],3,cv2.LINE_AA)
@lru_cache(90)
def cut(n,h,i=0,boost=1.,col=1.12,fade=.34,wrap=GO):
    z=np.load(T+f"mt/{n}.npz"); F=z["f"][i].astype(np.float32); m=z["m"][i].astype(np.float32)/255; m=np.clip((m*boost-.1)/.82,0,1)
    s=h/F.shape[0]; sz=(int(F.shape[1]*s),h); F=cv2.resize(F,sz,interpolation=cv2.INTER_CUBIC);  m=cv2.GaussianBlur(cv2.resize(m,sz,interpolation=cv2.INTER_CUBIC),(0,0),1.2).clip(0,1)
    if n in("chin","smile2"):                                   # close holes inside the figure
        c,_=cv2.findContours(cv2.morphologyEx((m>.4).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); q=np.zeros_like(m); cv2.drawContours(q,[max(c,key=cv2.contourArea)],-1,1.,-1); m=np.maximum(m,cv2.GaussianBlur(cv2.erode(q,np.ones((7,7))),(0,0),2))
    if n=="port": m=np.clip((m-.22)/.7,0,1); m[:int(h*.012)]=0; m=m*np.clip(np.minimum(np.arange(sz[0]),sz[0]-1-np.arange(sz[0]))/160,0,1).astype(np.float32)[None] if 0 else m
    if n in("asli","leyli","smile2"): m=m*np.clip(np.arange(h)/60,0,1).astype(np.float32)[:,None]
    if n=="chin":                                               # keep the source page's round badge out of the cut-out
        k=h/626; q=np.zeros_like(m); [cv2.circle(q,(int(x*k),int(63*k)),int(27*k),1.,-1) for x in(560,611,663)]; m=m*(1-cv2.GaussianBlur(q,(0,0),4)); m=m*np.clip(np.arange(h)/70,0,1).astype(np.float32)[:,None]
    g=F.mean(2,keepdims=True); F=(g+(F-g)*col-128)*.95+132; b=cv2.GaussianBlur(F,(0,0),14); F=np.clip(F*.84+np.maximum(F,b)*.16,0,255)   # gentle portrait bloom
    v=np.clip((h-np.arange(h))/(h*fade),0,1).astype(np.float32); m=m*(v*v*(3-2*v))[:,None]
    e=np.clip(np.minimum(np.arange(sz[0]),sz[0]-1-np.arange(sz[0]))/170,0,1).astype(np.float32); m=m*(e*e*(3-2*e))[None]     # photo borders dissolve
    m=np.pad(m,((40,0),(0,0))); m=cv2.GaussianBlur(cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))),(0,0),7.5)[40:]     # feathered edge
    w=((1-cv2.GaussianBlur(m,(0,0),30))*1.25).clip(0,.6)[...,None]; F=F*(1-w)+(np.float32(wrap)*.62+F*.38)*w     # background light wraps round the outline
    return F*m[...,None],m
@lru_cache(90)
def csh(n,h,**k): s=np.pad(cut(n,h,**k)[1],160); q=cv2.resize(s,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA); q=cv2.resize(cv2.GaussianBlur(q,(0,0),8),(s.shape[1],s.shape[0]))*.34; return np.float32(INK)*q[...,None],q
def fig(f,n,h,cx,bot,u,sc=1.,g=GO,**k):
    k['wrap']=tuple(g)
    p=ease(u/.6); y=bot-h*sc/2+(1-p)*90; glow(f,cx,y-h*.12,h*.62,g,.42*p); paste(f,csh(n,h,**k),cx+10,y+24,sc,0,p); paste(f,cut(n,h,**k),cx,y,sc,0,p)
BE=np.array(json.load(open("beats.json")))
def beat(t): i=np.searchsorted(BE,t+1e-6,"right")-1; return (i,(t-BE[i])) if i>=0 else (0,max(0,t-SG))
# ---------- scenes (one per fact; quick picture changes inside each)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def pop(v): return 1.045-.045*ease(v/.4)
def s1a(t): u=t; f=bg("ruby",t); title(f,"Zeynəb","P",330,540,440,u+.9,mw=960); fig(f,"redbg",1080,540,1650,u+.7,1+.03*u,g=(255,150,110)); return f
def s1b(t):
    u=t-W_(0,24.2); f=bg("peacock",t,"kaftan",u); win(f,"kaftan",u*.95,540,970,900,1000,"arch",1.04+.035*u,.56,.5,ease((u+.15)/.35)); title(f,"naz","I",240,235,350,u-.05)
    if u>.95: title(f,"hərəkət","I",145,730,366,u-.95,CR)
    return f
def s1c(t):
    u=t-W_(0,26.2); f=bg("amethyst",t); p=ease((u+.12)/.45); win(f,"dancers",.3+u,540,580-(1-p)*140,900,500,"r",1.05+.04*u,.5,.5,p)
    for k,(n,fx) in enumerate((("hat",.36),("red",.52))): p=ease((u-.05-.14*k)/.5); win(f,n,.2+u,307+466*k,1145+(1-p)*160,434,570,"arch",1.05+.04*u,fx,.5,p)
    title(f,"ilk","I",300,540,850,u-.45); return f
def s2(t):
    u=t-FS[1]; L=(("green",.5,.5),("hat",.4,.5),("tvc",.42,.5),("redc",.5,.5)); k=int(cl(u/.62,0,3)) if u<2.48 else 4; v=u-.62*k; f=bg(("emerald","amethyst","amber","ruby","ruby")[k],t)
    if k<4: n,fx,fy=L[k]; win(f,n,.4+v,540,960,900,1040,"arch",1.04+.04*v,fx,fy,sc=pop(v)); title(f,"geyimlər","I",210,540,360,u+.1)
    else: title(f,"cəsarətli","I",230,540,400,v+.1); fig(f,"cape",980,540,1560,v+.3,1.05+.04*v,g=(255,170,120),boost=2.2)
    return f
def s3(t):
    u=t-FS[2]; a,b=W_(2,17.1)-FS[2],W_(2,18.28)-FS[2]; c=W_(2,20.12)-FS[2]
    if u<b: f=bg("ruby",t); title(f,"Leyli","I",330,540,420,u-a+.3); fig(f,"leyli",1080,540,1600,u+.25,1+.02*u,g=(255,160,130),boost=1.5)
    elif u<c: v=u-b; f=bg("sapphire",t); title(f,"Əsli","I",330,540,370,v+.05); fig(f,"asli",1040,500,1600,v+.25,1+.02*v,g=(180,170,255),boost=1.5,col=1.)
    else:
        v=u-c; f=bg("amethyst",t); win(f,"p_leyli",.2,307,900,434,900,"arch",1.04+.02*v,.5,.4,sc=pop(v)); win(f,"p_leyli",2.8,773,900,434,900,"arch",1.04+.02*v,.62,.4,sc=pop(v)); title(f,"iki əfsanə","I",190,540,345,v+.1) if 0 else title(f,"Leyli və Əsli","I",150,540,350,v+.1)
    return f
def s4(t):
    u=t-FS[3]; f=bg("amber",t); glow(f,540,470,520,(255,232,160),.75); v=u-(W_(3,58.28)-FS[3])
    if v<0: win(f,"kaftan2",u*.8,540,1055,900,800,"r",1.02+.03*u,.5,.4,ease((u+.15)/.4))
    else: win(f,"kaftan",.2+v,540,1055,900,800,"r",1.05+.04*v,.5,.4,sc=pop(v))
    if u<1.72: title(f,"Yəmən","P",270,540,440,u+.1)
    else: d=int(20+30*ease((u-1.72)/.6)); title(f,f"{d}°","P",440,560,440,9,op=ease((u-1.72)/.25),c=CR)
    y=np.arange(H,dtype=np.float32); dx=5*np.sin(y/40+t*6)*np.clip((640-y)/300,0,1)
    return cv2.remap(f,XX+dx[:,None],YY,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def s5(t):
    u=t-FS[4]; v=u-(W_(4,70.34)-FS[4]); f=bg("emerald",t,"wide",.5); 
    if v<0: win(f,"wide",.2+u,540,980,900,940,"r",1.04+.03*u,.5,.5,ease((u+.15)/.4))
    else: win(f,"tvw",.2+v,540,980,900,940,"r",1.04+.03*v,.5,.5,sc=pop(v))
    title(f,"Əfqanıstan","P",200,540,380,u+.05); return f
def s6(t):
    u=t-FS[5]; v=u-(W_(5,96.22)-FS[5]); f=bg("ruby",t); glow(f,540,900,760,(255,90,70),.55)
    if v<0: win(f,"p_fan",1.72+u,540,930,880,880,"circle",1.06+.02*u,.5,.45,ease((u+.12)/.45))
    else: win(f,"smile",.2+v,540,930,880,880,"circle",1.04+.03*v,.48,.45,sc=pop(v))
    title(f,"Yaponiya","P",230,540,360,u); w=W_(5,97.54)
    if t>w: title(f,"ilk","I",300,770,1310,t-w)
    return f
def s7(t):
    u=t-FS[6]; v=u-(W_(6,57.22)-FS[6]); f=bg("sapphire",t)
    if v<0: title(f,"Sənə qurban","I",170,540,380,u+.1); fig(f,"smile2",1020,520,1580,u+.3,1+.02*u,g=(230,140,190),i=int(cl(u*22,0,64)),fade=.3)
    else: win(f,"mirror",v,540,960,900,980,"arch",1.04+.03*v,.55,.5,sc=pop(v)); title(f,"Fransa","P",270,540,360,v+.1)
    return f
def sq(t):   # lip-synced clip carries the song break
    u=t-QS; f=bg("amethyst",t,"stairs",u); win(f,"stairs",u,540,985,920,1130,"arch",1.02+.02*u,.5,.5,sc=pop(u)); title(f,"Sənə qurban","I",175,540,345,u+.1); return f
def s8(t):
    u=t-FS[7]; a=W_(7,19.8)-FS[7]; b=W_(7,21.86)-FS[7]
    if u<a: f=bg("sapphire",t); title(f,"1989","P",400,540,410,u+.2,mw=960); fig(f,"chin",1040,520,1600,u+.3,1+.015*u,g=(200,170,255)); return f
    if u<b: v=u-a; f=bg("amber",t,"p_gold",1.5); win(f,"p_gold",1.3+v,540,940,900,860,"r",1.05+.04*v,.36,.4,sc=pop(v)); title(f,"Amerika","P",240,540,390,v+.1); return f
    v=u-b; f=bg("emerald",t); win(f,"p_rey",.5+v*1.1,540,940,900,860,"r",1.1+.05*v,.62,.5,sc=pop(v)); title(f,"«Reyhan»","I",230,540,390,t-W_(7,23.1)); return f
def s9(t):
    u=t-FS[8]; f=bg("night",t); glow(f,540,840,620,(150,60,90),.30+.05*np.sin(t*5)); q=t-W_(8,34.16)
    if q<0: win(f,"crowd1",.2+u*.6,540,830,840,840,"circle",1.04+.03*u,.5,.45,ease((u+.1)/.4))
    else: title(f,"Reyhan","P",300,540,840,q+.05,mw=880); hair(f,540,1010,420,q-.2)
    return f
def s_reagan(t):
    R=R0; u=t-R; f=bg("sapphire",t); q=smooth(u/.3); F=font("P",240); w="Reyqan"; L=F.getlength(w); asc,des=F.getmetrics(); y=400+(840-400)*(1-ease((u+.08)/.4))+(des-asc)/2+86
    if t<W_(8,37.0): fig(f,"reagan1",1120,540,1600,u,1+.03*u,g=(150,170,255))
    else: v=t-W_(8,37.0); fig(f,"reagan2",900,540,1560,v+.35,1.05+.03*v,g=(255,150,130),fade=.2)
    for i,ch in enumerate(w):
        x=540-L/2+F.getlength(w[:i])+F.getlength(ch)/2
        if i==3: paste(f,txt("h","P",240,"gold"),x,y-50*q,1,0,1-q); paste(f,txt("q","P",240,(255,92,92)),x,y+50*(1-q),1,0,q)
        else: paste(f,txt(ch,"P",240,"gold"),x,y)
    return f
SHOTS=[("kaftan2",.2,.5,.4),("redc",.3,.5,.5),("hat",.4,.42,.5),("smile",.5,.5,.5),("blue",1.2,.5,.5),("dancers",.7,.5,.5),("tvc",.5,.4,.5),("green",.6,.5,.5),("p_trio",2.6,.5,.5),("smile2",.3,.55,.5),("bouq",.4,.45,.5),("p_fan",2.2,.5,.5),("red",.3,.52,.5),("kaftan",.4,.6,.5)]
POR=[("kaftan2",.2,.5,.4),("redc",.3,.5,.5),("tvc",.5,.42,.5),("smile2",.3,.52,.5),("green",.6,.5,.5),("red",.3,.52,.5),("smile",.5,.47,.5),("p_fan",2.2,.45,.5)]
TONE=["ruby","peacock","amethyst","emerald","amber","sapphire"]; CUTS=["port","leyli","asli","redbg","chin"]; WHEN=[SG+(39.36-S1[0]),SG+(40.5-S1[0]),SG+(41.62-S1[0])]
def s_song(t):
    i,b=beat(t); f=bg(TONE[i%6],t); pu=1.05-.05*ease(b/.4); n,o,cx,cy=SHOTS[(i*3)%len(SHOTS)]; m=(0,2,1,3)[i%4]
    if m==0: win(f,n,o+b,540,980,920,1080,"arch",1.03,cx,cy,sc=pu)
    elif m==1: c=CUTS[(i//4)%5]; fig(f,c,1180,540,1640,b+.4,pu,g=J[TONE[i%6]][2],boost=1.5 if c in("leyli","asli") else 1.)
    elif m==2:
        for k in range(3): a=POR[(i+k*3)%len(POR)]; win(f,a[0],a[1]+b,200+340*k,980+(1-ease((b+.15)/.4))*(160 if k%2 else -160),310,1080,"arch",1.03,a[2],a[3])
    else:
        for k in range(2): a=SHOTS[(i*3+k*5)%len(SHOTS)]; win(f,a[0],a[1]+b,540+(1-ease((b+.15)/.4))*(160 if k else -160),735+565*k,920,520,"r",1.03,a[2],a[3])
    if t<WHEN[0]: title(f,"Dağlar qızı","I",190,540,350,t-SG+.25)
    for k,w in enumerate(WHEN):
        if w<=t<(WHEN+[HEY])[k+1]: title(f,"Reyhan","I",(230,270,310)[k],540,350,t-w+.15,("gold",CR,"gold")[k])
    return f
def s_hey(t):
    u=t-HEY; i,b=beat(t); f=bg("amethyst",t); mos=np.empty((700,1080,3),np.float32)
    for k in range(6): a=SHOTS[(k*5+i//2)%len(SHOTS)]; x,y=(k%3)*360,(k//3)*350; mos[y:y+350,x:x+360]=cover(fr(a[0],a[1]+(t%1.2)),360,350,1.05,a[2],a[3])
    F=font("P",800); im=Image.new("L",(1080,700)); bb=F.getbbox("90",features=LN); s=min(1000/(bb[2]-bb[0]),1); F=font("P",int(800*s)); bb=F.getbbox("90",features=LN); d=ImageDraw.Draw(im); o=(540-(bb[0]+bb[2])/2,350-(bb[1]+bb[3])/2); d.text(o,"90",features=LN,font=F,fill=255); a=np.asarray(im,np.float32)/255
    im2=Image.new("L",(1080,700)); ImageDraw.Draw(im2).text(o,"90",features=LN,font=F,fill=255,stroke_width=7,stroke_fill=255); e=np.asarray(im2,np.float32)/255; sh=cv2.GaussianBlur(e,(0,0),22)*.7; z=1.05-.05*ease(u/.8)+.012*np.exp(-b*6); p=ease((u+.1)/.35)
    paste(f,(np.float32(INK)*sh[...,None],sh),540,935,z,0,p); paste(f,(mos*1.12*a[...,None]+np.float32(GO)*(e-a).clip(0,1)[...,None],np.maximum(e,a)),540,915,z,0,p)
    title(f,"Aləm sənə","I",190,540,400,u+.1,CR)
    if u>1.2: title(f,"heyran","I",300,540,1400,u-1.2)
    return f
def s_end(t):
    u=t-BD+.1; f=bg("ruby",t); title(f,"90","P",760,540,480,u+.2,mw=980,st=.12); fig(f,"port",900,540,1330,u+.1,1+.012*u,g=(255,170,130),boost=1.25,col=1.,fade=.3)
    v=np.clip((YY[:,:1]-1080)/260,0,1)[...,None]*.6*ease(u/.6); f=f*(1-v)+np.float32((40,2,22))*v
    small(f,"28 DEKABR",540,1270,u-.5,GO,40,12); title(f,"Zeynəb Xanlarova","P",130,540,1365,u-.6,CR,mw=920,st=.02); hair(f,540,1452,300,u-1.1); title(f,"Ad gününüz mübarək!","I",84,540,1520,u-1.5,st=.02)
    paste(f,logo(230),540,1660,1,0,cl((u-.8)/.4)); return f
SC=[(W_(0,24.2),s1a),(W_(0,26.2),s1b),(FS[1]-.06,s1c),(FS[2]-.06,s2),(FS[3]-.06,s3),(FS[4]-.06,s4),(FS[5]-.06,s5),(FS[6]-.06,s6),(QS,s7),(FS[7]-.06,sq),(FS[8]-.06,s8),(R0,s9),(SG-.03,s_reagan),(HEY-.03,s_song),(BD-.1,s_hey),(99,s_end)]
@lru_cache(2)
def logo(w):
    im=Image.open("../../logos/individual/araz-radio_white.png").convert("RGBA"); x=np.asarray(im.resize((w,round(w*im.height/im.width)),Image.LANCZOS),np.float32); a=x[...,3]/255; return x[...,:3]*a[...,None],a
def lab(f,t):   # fact counter; pictures are general archive footage, not the named concerts
    n=[(FS[k],FS[k+1] if k<6 else QS) for k in range(7)]+[(FS[7],SG)]
    for k,(a,b) in enumerate(n):
        if a-.06<=t<b-.06: small(f,f"FAKT {k+1}"+("  ·  ARXİV KADRLARI" if k in(3,4,5,7) and t<R0 else ""),540,1655,1,(255,236,208),28,6)
def caps(f,t):
    for a,b,s in CAP:
        if a-.03<=t<b:
            ws=s.split(); F=font("M",56); L=[ws]
            if F.getlength(s)>900: k=min(range(1,len(ws)),key=lambda q:abs(F.getlength(" ".join(ws[:q]))-F.getlength(" ".join(ws[q:])))); L=[ws[:k],ws[k:]]
            n=sum(len(w)+1 for w in ws); acc=0; y=1545-(len(L)-1)*36; pr=(t-a)/(b-a)*n; o=ease((t-a+.06)/.18)
            v=np.exp(-((YY[1380:1720,:1]-1545)/95)**2)[...,None]*.42*o; f[1380:1720]*=1-v
            for ln in L:
                x=(W-F.getlength(" ".join(ln)))/2
                for w in ln: wl=F.getlength(w); paste(f,txt(w,"M",56,GO if acc-.5<=pr<acc+len(w)+.5 else CR,7,.8),x+wl/2,y,1,0,o); x+=F.getlength(w+" "); acc+=len(w)+1
                y+=74
def comp(i):
    t=i/FPS; prev=0; ps=None
    for e,s in SC:
        if t<e: break
        prev,ps=e,s
    f=s(t).astype(np.float32); d=t-prev
    if ps and d<.2 and t<SG-.1: q=smooth((d+.04)/.24); f=f*q+ps(t).astype(np.float32)*(1-q)      # short dissolve
    if ps and d<.36:                                                                                # warm light leak
        w=np.exp(-((XX/W-(d/.36)*1.3+.1)**2)/.07)[...,None]*(1-d/.36)*.55; f+=(np.float32((255,206,150))-f*.5)*w
    if t<BD-.1: lab(f,t); caps(f,t); paste(f,logo(200),540,170)
    g=cv2.resize(GR[i%6],(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; f+=g*2.4
    return np.clip(f,0,255).astype(np.uint8)
if __name__=="__main__":
    c=sys.argv[1]
    if c=="still":
        im=[cv2.resize(comp(round(float(x)*FPS)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]; Image.fromarray(np.hstack(im)).save(T+f"sh/{sys.argv[2]}.png")
    if c=="seg":
        k,n=int(sys.argv[2]),int(sys.argv[3]); cv2.setNumThreads(1)
        p=sp.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-vf","scale=out_color_matrix=bt709","-c:v","libx264","-threads","1","-preset","fast","-crf","20","-maxrate","10M","-bufsize","16M","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",T+f"seg{k}.mp4"],stdin=sp.PIPE)
        for i in range(NF*k//n,NF*(k+1)//n): p.stdin.write(comp(i).tobytes())
        p.stdin.close(); assert p.wait()==0
