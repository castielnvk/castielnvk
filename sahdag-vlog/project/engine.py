"""Small frame engine: ffmpeg -> numpy -> overlays -> ffmpeg. Scratch dir (sources, fonts, memes) = $VLOG."""
import os, subprocess, math, re, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)
B=os.environ.get('VLOG','.'); W,H,FPS=1080,1920,30
F={'anton':'Anton_400Regular','inter':'Inter_700Bold','interx':'Inter_800ExtraBold','play':'PlayfairDisplay_700Bold','playi':'PlayfairDisplay_700Bold_Italic','mono':'SpaceMono_700Bold','osw':'Oswald_700Bold'}
@functools.lru_cache(None)
def font(n,s): return ImageFont.truetype(f'{B}/fonts/{F[n]}.ttf',s)
EMO=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
ER=re.compile('([\U0001F000-\U0001FAFF\u2600-\u27BF\u2B50\u231A-\u23FF][\uFE0F\U0001F3FB-\U0001F3FF]?(?:\u200D[\U0001F000-\U0001FAFF\u2600-\u27BF]\uFE0F?)*)')
@functools.lru_cache(None)
def emoji(e,s):
    im=Image.new('RGBA',(150,150),(0,0,0,0)); ImageDraw.Draw(im).text((6,10),e,font=EMO,embedded_color=True)
    b=im.getbbox(); im=im.crop(b); return im.resize((int(im.width*s/im.height),s),Image.LANCZOS)
def runs(t): return [(p,bool(ER.fullmatch(p))) for p in ER.split(t) if p]
def tw(t,f,tr=0):
    w=0
    for p,e in runs(t):
        w+= emoji(p,int(f.size*.98)).width+8 if e else sum(f.getlength(c)+tr for c in p) if tr else f.getlength(p)
    return w
def text(t,fn='anton',size=90,col='white',stroke=0,scol='black',box=None,tr=0,lh=1.18,align='c',pad=(34,20),rad=22,shadow=True):
    """Return an RGBA sprite (numpy) for multi-line text with colour emoji."""
    f=font(fn,size); L=t.split('\n'); ws=[tw(l,f,tr) for l in L]; h=int(size*lh); m=stroke+30
    px,py=pad if box else (0,0)
    WW=int(max(ws)+2*m+2*px); HH=int(h*len(L)+2*m+2*py+size*.1); im=Image.new('RGBA',(WW,HH),(0,0,0,0)); d=ImageDraw.Draw(im)
    if box: d.rounded_rectangle((m,m,WW-m,HH-m),rad,fill=box)
    a,de=f.getmetrics()
    for i,l in enumerate(L):
        x=(WW-ws[i])/2 if align=='c' else m+px; y=m+py+i*h+h/2
        for p,e in runs(l):
            if e:
                g=emoji(p,int(size*.98)); im.alpha_composite(g,(int(x)+4,int(y-g.height/2+size*.04))); x+=g.width+8
            elif tr:
                for c in p: d.text((x,y),c,font=f,fill=col,anchor='lm',stroke_width=stroke,stroke_fill=scol); x+=f.getlength(c)+tr
            else: d.text((x,y),p,font=f,fill=col,anchor='lm',stroke_width=stroke,stroke_fill=scol); x+=f.getlength(p)
    s=np.array(im)
    if shadow and not box:
        al=cv2.GaussianBlur(s[...,3],(0,0),9).astype(np.float32)*.75; al=np.roll(al,5,0)
        a0=s[...,3:].astype(np.float32)/255; sh=np.zeros_like(s,np.float32); sh[...,3]=al
        out=s.astype(np.float32); A=a0[...,0]+al/255*(1-a0[...,0]); out[...,:3]=out[...,:3]*a0/np.maximum(A,1e-4)[...,None]; out[...,3]=A*255; s=out.clip(0,255).astype(np.uint8)
    return s
def load(p,w,crop=None,border=0,round_=0):
    im=Image.open(f'{B}/memes/{p}').convert('RGBA')
    if crop: im=im.crop(crop)
    im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    if border:
        o=Image.new('RGBA',(im.width+2*border,im.height+2*border),'white'); o.paste(im,(border,border)); im=o
    return np.array(im)
def blit(fr,s,cx,cy,sc=1,rot=0,al=1):
    """Composite RGBA sprite centred on (cx,cy)."""
    if al<=0 or sc<=0.01: return fr
    h,w=s.shape[:2]; r=math.hypot(w,h)*sc/2+2 if rot else None
    hw,hh=(r,r) if rot else (w*sc/2+1,h*sc/2+1)
    x0,y0,x1,y1=max(0,int(cx-hw)),max(0,int(cy-hh)),min(W,int(cx+hw)+1),min(H,int(cy+hh)+1)
    if x1<=x0 or y1<=y0: return fr
    M=cv2.getRotationMatrix2D((w/2,h/2),rot,sc); M[0,2]+=cx-w/2-x0; M[1,2]+=cy-h/2-y0
    p=s.astype(np.float32); p[...,:3]*=p[...,3:]/255
    q=cv2.warpAffine(p,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if sc<.6 else cv2.INTER_LINEAR)
    roi=fr[y0:y1,x0:x1].astype(np.float32); A=q[...,3:]/255*al
    fr[y0:y1,x0:x1]=(roi*(1-A)+q[...,:3]*al).clip(0,255).astype(np.uint8); return fr
def eo(x): x=min(1,max(0,x)); return 1-(1-x)**3
def back(x):
    x=min(1,max(0,x)); return 1+2.2*(x-1)**3+1.2*(x-1)**2
def spr(s,x,y,t0,t1=99,anim='pop',rot=0,d=.22,out=.1,wob=0,sc=1):
    def f(fr,t):
        if t<t0 or t>=t1: return fr
        u=(t-t0)/d; a=min(1,(t1-t)/out); k=sc; xx,yy=x,y; r=rot+(wob*math.sin((t-t0)*7) if wob else 0)
        if anim=='pop': k*=max(.01,back(u)); a*=min(1,u*3)
        elif anim=='slam': k*=1+1.1*(1-eo(u)); a*=min(1,u*2)
        elif anim=='fade': a*=min(1,u)
        elif anim=='up': yy+=(1-eo(u))*420
        elif anim=='left': xx-=(1-eo(u))*1000
        elif anim=='right': xx+=(1-eo(u))*1000
        elif anim=='drift': a*=min(1,u); k*=1+.03*(t-t0)
        return blit(fr,s,xx,yy,k,r,a)
    return f
def flash(t0,d=.22,col=255,peak=1.):
    def f(fr,t):
        if t0<=t<t0+d: a=peak*(1-(t-t0)/d); return cv2.addWeighted(fr,1-a,np.full_like(fr,col),a,0)
        return fr
    return f
def bars(h=230,t0=0,d=.5,t1=99):
    def f(fr,t):
        if t0<=t<t1: k=int(h*eo((t-t0)/d)); fr[:k]=0; fr[H-k:]=0
        return fr
    return f
def bar_scrim(y0,y1,a=.55,t0=0,t1=99):
    g=np.ones((H,1,1),np.float32); n=y1-y0
    g[y0:y1,0,0]=1-a*np.sin(np.linspace(0,np.pi,n))**.8
    def f(fr,t): return (fr*g).astype(np.uint8) if t0<=t<t1 else fr
    return f
yy,xx=np.mgrid[0:H,0:W]; VIG=(1-.30*np.clip((((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.68))**2),0,1)**1.4).astype(np.float32)[...,None]
def lut(c=.25,g=1.,lift=0,bal=(1,1,1),top=1.):
    x=np.linspace(0,1,256)**g; x=x*(1-c)+c*(x*x*(3-2*x)); x=lift+x*(top-lift)
    return np.stack([(x*b).clip(0,1)*255 for b in bal],1).astype(np.uint8).reshape(1,256,3)
def teal(c,g=1.):
    x=np.linspace(0,1,256)**g; x=x*(1-c)+c*(x*x*(3-2*x)); r=x*(.93+.09*x); gg=x*.985+.006; b=x*(1.03-.05*x)+.018
    return (np.stack([r,gg,b],1).clip(0,1)*255).astype(np.uint8).reshape(1,256,3)
GR={'nat':(lut(.18,.94),1.08),'bright':(lut(.15,.84),1.08),'cine':(teal(.35,.9),1.05),'party':(lut(.2,.9),1.0),'dark':(lut(.12,.72),1.0),'night':(teal(.3,.74),1.12),'horror':(lut(.25,.72,bal=(.95,1,1.04)),.9),'face':(lut(.75,.56),.85),'none':(None,1)}
def grade(fr,g,vig=True):
    L,s=GR[g]
    if L is not None: fr=cv2.LUT(fr,L)
    if s!=1:
        y=cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_RGB2GRAY),cv2.COLOR_GRAY2RGB); fr=cv2.addWeighted(fr,s,y,1-s,0)
    return (fr*VIG).astype(np.uint8) if vig else fr
def frames(src,ss,dur,speed=1,rev=False,freeze=False,mi=False):
    n=round(dur*FPS)
    if freeze:
        r=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss}','-i',f'{B}/sdr/{src}.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        x=np.frombuffer(r,np.uint8).reshape(H,W,3)
        for _ in range(n): yield x.copy()
        return
    vf=f'setpts=(PTS-STARTPTS)/{speed},fps={FPS}'+(',reverse' if rev else '')
    p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-ss',f'{ss}','-t',f'{dur*speed+.1}','-i',f'{B}/sdr/{src}.mp4','-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=W*H*3)
    x=None
    for _ in range(n):
        r=p.stdout.read(W*H*3)
        if len(r)==W*H*3: x=np.frombuffer(r,np.uint8).reshape(H,W,3)
        elif x is None: raise SystemExit(f'no frames {src} {ss}')
        yield x.copy()
    p.stdout.close(); p.kill(); p.wait()
def zoom(fr,z,cx=.5,cy=.5,dx=0,dy=0,rot=0):
    if z==1 and not dx and not dy and not rot: return fr
    M=cv2.getRotationMatrix2D((cx*W,cy*H),rot,z); M[0,2]+=dx; M[1,2]+=dy
    return cv2.warpAffine(fr,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
class Shot:
    def __init__(s,src,ss,dur,speed=1,z=(1,1),c=(.5,.5),g='nat',tr=None,**k): s.__dict__.update(src=src,ss=ss,dur=dur,speed=speed,z=z,c=c,g=g,tr=tr,k=k)
    def render(s):
        n=round(s.dur*FPS)
        for i,fr in enumerate(frames(s.src,s.ss,s.dur,s.speed,**s.k)):
            u=i/max(1,n-1); z=s.z[0]+(s.z[1]-s.z[0])*u
            fr=grade(fr,s.g)
            if s.tr=='whip' and i<5:
                fr=zoom(fr,1.12,dx=(5-i)*55); fr=cv2.blur(fr,(int((5-i)*46)|1,1))
            elif s.tr=='punch' and i<5: fr=zoom(fr,z+.16*(1-i/5),*s.c)
            else: fr=zoom(fr,z,*s.c)
            yield fr
class Scene:
    def __init__(s,name,shots,ov,post=None): s.name=name;s.shots=shots;s.ov=ov;s.post=post; s.dur=sum(round(x.dur*FPS) for x in shots)/FPS
    def render(s,only=None):
        i=0
        for sh in s.shots:
            for fr in sh.render():
                if only is None or i in only:
                    for o in s.ov: fr=o(fr,i/FPS)
                    yield fr
                i+=1
