"""Birthday Reel: baby fist -> iron fist, type rising from BEHIND the hand.
1) matte.py i   2) build.py prep   3) build.py still | build.py seg K N (parallel)   4) build.py join N"""
import subprocess as sp, sys, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.signal import fftconvolve, butter, sosfilt
W,H,FPS,DUR=1080,1920,24,13.5; NF=int(FPS*DUR)
T=os.environ["TMPD"]; OUT="../Bir_Gun_Yumruq_9x16.mp4"; SR=48000; TS=8.0
O1,O2=0.55,0.90   # voice offsets of the two phrases
def raw(c): return sp.run(c,capture_output=True,check=True).stdout
def prep():
    for n,vf in(("main","null"),("tail","trim=start=7.9,setpts=PTS-STARTPTS,minterpolate=fps=120:mi_mode=mci:mc_mode=aobmc:me_mode=bidir")):
        np.save(f"{T}/{n}.npy",np.frombuffer(raw(["ffmpeg","-v","error","-i","source_clip.mp4","-vf",vf,"-f","rawvideo","-pix_fmt","rgb24","-"]),np.uint8).reshape(-1,1280,720,3))
def load():
    global main,tail,matte
    main,tail,matte=[np.load(f"{T}/{n}.npy",mmap_mode="r") for n in("main","tail","matte")]
def src(t):
    u=t-TS; s=t if u<0 else TS+0.27*u+0.7*0.61*(1-np.exp(-u/0.61))
    f=main[min(round(s*24),len(main)-1)] if u<0 else tail[min(round((s-7.9)*120),len(tail)-1)]
    p=min(s*24,len(matte)-1.001); i=int(p); k=p-i
    if u<0: i,k=min(round(p),len(matte)-2),0
    return np.asarray(f),cv2.addWeighted(np.asarray(matte[i]),1-k,np.asarray(matte[i+1]),k,0)
R=lambda z:ImageFont.truetype("fonts/PlayfairDisplay-normal-600.ttf",z)
I=lambda z:ImageFont.truetype("fonts/PlayfairDisplay-italic-400.ttf",z)
INK=(62,34,16);IV=(255,246,228);GO=(250,203,116)
# (baseline y, [(word, font, colour, start)], end, rise px, behind the hand?)
ROWS=[(330,[("Bir",I(84),INK,.18+O1),("gün",I(84),INK,.50+O1),("həyata",I(84),INK,1.0+O1),("açılan",I(84),INK,1.5+O1)],3.75,150,1),
 (570,[("yumruq",R(250),INK,1.92+O1)],3.95,260,1),
 (356,[("zamanla",I(124),IV,3.82+O2)],7.75,170,1),
 (574,[("tarix",R(196),GO,5.18+O2),("yazdı.",R(196),GO,5.72+O2)],7.8,260,1),
 (300,[("24 DEKABR",R(50),GO,8.85)],99,40,1),
 (432,[("Ad",R(94),IV,8.25),("gününüz",R(94),IV,8.32),("mübarək,",R(94),IV,8.42)],99,240,1),
 (548,[("cənab",I(92),IV,8.8),("Prezident!",I(92),IV,8.9)],99,200,1)]
def sprite(w,f,c,tr=0):
    wd=int(sum(f.getlength(ch)+tr for ch in w)-tr) if tr else int(f.getlength(w))
    P=70; base=int(f.size*1.05)+P; im=Image.new("L",(wd+2*P,base+int(f.size*.4)+P)); d=ImageDraw.Draw(im)
    if tr:
        x=P
        for ch in w: d.text((x,base),ch,font=f,fill=255,anchor="ls"); x+=f.getlength(ch)+tr
    else: d.text((P,base),w,font=f,fill=255,anchor="ls")
    a=np.asarray(im,np.float32)/255; s=np.asarray(im.filter(ImageFilter.GaussianBlur(20)),np.float32)/255
    c=np.array(c,np.float32); y=np.arange(a.shape[0],dtype=np.float32)
    g=np.clip((y-(base-f.size*.75))/(f.size*.8),0,1)[:,None,None]
    col=np.broadcast_to(c*(1.0-.30*g) if tuple(c)==GO else c*(1-.06*g),(*a.shape,3)).copy()
    return a,s,base,wd,P,col
items=[]
for y,ws,end,rise,beh in ROWS:
    S=[(sprite(w,f,c,10 if w[0]=="2" else 0),f,c,st) for w,f,c,st in ws]
    gap=S[0][1].size*.25; tot=sum(s[0][3] for s in S)+gap*(len(S)-1); x=(W-tot)/2
    assert tot<W-60,(ws[0][0],tot)
    for (a,s,base,wd,P,col),f,c,st in S:
        items.append((a,s,col,x-P,y-base,c,st,end,rise)); x+=wd+gap
def logo(p):
    im=Image.open(p).convert("RGBA"); im=im.resize((210,round(210*im.height/im.width)),Image.LANCZOS)
    return np.asarray(im,np.float32)
LT,LW=logo("../../logos/individual/araz-radio_teal.png"),logo("../../logos/individual/araz-radio_white.png")
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
vig=(1-.30*np.clip(np.hypot((X-540)/800,(Y-900)/1250)-.45,0,1)**1.4)[...,None]
top=np.clip(1-(Y-480)/420,0,1)[...,None]
cl=lambda p:float(np.clip(p,0,1)); ease=lambda p:1-(1-cl(p))**4; sm=lambda p:cl(p)**2*(3-2*cl(p))
def cam(im,z): return cv2.warpAffine(im,np.float32([[z*1.5,0,540*(1-z)],[0,z*1.5,760*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def comp(i):
    t=i/FPS; f0,m0=src(t); z=1.0+.055*sm(t/4.6) if t<4.6 else 1.055-.035*sm((t-4.6)/3.4) if t<8 else 1.02+.045*sm((t-8)/7)
    f=cam(f0,z); f=cv2.addWeighted(f,1.35,cv2.GaussianBlur(f,(0,0),1.7),-.35,0).astype(np.float32)
    m=cam(m0,z).astype(np.float32)/255; m=np.clip((m-.12)/.76,0,1)
    day=1-sm((t-4.1)/.8)
    f+=(255-f)*.20*top*day; f*=1-.42*top*(1-day)
    # soft contact shadow of the hand on the type
    sh=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(270,480)),(0,0),7),(W,H))
    hold=1-m
    for a,s,col,x,y,c,st,end,rise in items:
        if t<st-.10 or t>end+.4: continue
        p=(t-st+.10); o=cl(p/.22)*cl((end+.4-t)/.4); y2=y+rise*(1-ease(p/.75))-14*sm((t-end)/.4)
        if x<-60: continue
        xi,yi=int(np.floor(x)),int(np.floor(y2)); M=np.float32([[1,0,x-xi],[0,1,y2-yi]]); sz=(a.shape[1],a.shape[0])
        A=cv2.warpAffine(a,M,sz)*o; B=cv2.warpAffine(s,M,sz)*o
        bl=(1-ease(p/.5))*14          # vertical motion blur while rising
        if bl>1: A=cv2.blur(A,(1,int(bl)*2+1))
        ys,xs=max(0,yi),max(0,xi); ye,xe=min(H,yi+sz[1]),min(W,xi+sz[0]); q=np.s_[ys-yi:ye-yi,xs-xi:xe-xi]; Q=np.s_[ys:ye,xs:xe]
        h=hold[Q][...,None]; A=A[q][...,None]*h; B=B[q][...,None]*h; k=1-(.35 if c==INK else .6)*sh[Q][...,None]
        r=f[Q]
        if c!=INK: r*=1-.55*B
        r*=1-A; r+=A*col[q]*k
        if c==GO: r+=B*np.array([60,36,8],np.float32)*(1-A)
    # bloom + one breath of sunrise light on the final musical hit
    hit=np.exp(-(t-8.25)/.45) if t>=8.25 else sm((t-8.05)/.2)*.6
    sml=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA); br=np.clip(sml-(238 if t<4.3 else 165),0,255)
    f+=cv2.resize(cv2.GaussianBlur(br,(0,0),12),(W,H))*(.35+.9*hit)
    if hit>.01: f+=np.exp(-(((X-330)/520)**2+((Y-1010)/420)**2))[...,None]*np.array([92,62,28],np.float32)*hit
    f*=vig; g=np.clip(f/255,0,1); g=g*.86+(g*g*(3-2*g))*.14; f=g*255
    n=np.random.default_rng(i).standard_normal((H//2,W//2),dtype=np.float32)
    f+=cv2.resize(n,(W,H))[...,None]*2.0
    a=cl((t-.1)/.5)
    for L,k in((LT,day),(LW,1-day)):
        h,w=L.shape[:2]; A=L[...,3:]/255*k*a; r=f[128:128+h,540-w//2:540-w//2+w]; r*=1-A; r+=A*L[...,:3]
    return np.clip(f*cl((DUR-t)/.45),0,255).astype(np.uint8)
def audio():
    g=lambda p,ch:np.frombuffer(raw(["ffmpeg","-v","error","-i",p,"-ar",str(SR),"-ac",str(ch),"-f","f32le","-"]),np.float32).reshape(-1,ch).astype(np.float64)
    n=int(DUR*SR); t=np.arange(n)/SR; bed=np.zeros((n,2)); b=g("source_clip.mp4",2)[:10*SR]; rng=np.random.default_rng(3)
    def verb(x,dec,L): 
        k=np.arange(int(L*SR))/SR; ir=rng.standard_normal((len(k),2))*np.exp(-k*dec)[:,None]
        ir=sosfilt(butter(2,[180,4500],"band",fs=SR,output="sos"),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))
        return np.stack([fftconvolve(x[:,c],ir[:,c]) for c in(0,1)],1)
    # one piece throughout: "Long Road Ahead" - its quiet folk opening, then its major-key finale.
    # finale hit 117.82 s lands on the iron fist (4.70 s); the next one, 121.37 s, on the greeting (8.25 s)
    mu=g("music_long_road_ahead.mp3",2); F=int(.5*SR); r=np.sqrt(np.linspace(0,1,F))[:,None]; SH=117.82-4.70
    def put(a,b,at,fi,fo,gain=1):
        x=mu[int(a*SR):int(b*SR)].copy()*gain; k=np.arange(len(x))/SR
        x*=(np.sqrt(np.clip(k/fi,0,1))*np.sqrt(np.clip((b-a-k)/fo,0,1)))[:,None]; i=int(at*SR); x=x[:n-i]; bed[i:i+len(x)]+=x
    put(1.42,5.9,.03,.01,.7,1.35)              # intro: 0.03 - 4.5
    put(3.9+SH,11.45+SH,3.9,.6,.12)            # finale: 3.9 - 11.45, ends on the phrase's own breath
    x=mu[int((10.5+SH)*SR):int((11.45+SH)*SR)].copy(); k=np.arange(len(x))/SR; x*=(np.clip(k/.5,0,1)*np.clip((.95-k)/.1,0,1))[:,None]
    wet=verb(x,1.6,3.0); q=int(.95*SR); wet*=np.sqrt((x[q//2:]**2).mean()/(wet[q-9600:q+2400]**2).mean())*.75
    ramp=np.clip((np.arange(len(wet))/SR-.55)/.4,0,1)[:,None]; i=int(10.5*SR); w=(wet*ramp)[:n-i]; bed[i:i+len(w)]+=w
    # keep only the heartbeat (lows) of the clip's own sound under the baby shot
    hb=sosfilt(butter(4,110,fs=SR,output="sos"),b,axis=0); k=np.arange(len(b))/SR; bed[:len(b)]+=hb*np.clip((3.6-k)/.8,0,1)[:,None]*.6
    v=g("voiceover.mp3",1)[:,0]; cut=int(3.4*SR); vo=np.zeros(n)
    # gentle level-matching: the last two words are spoken more quietly
    for x,o,db in((v[:cut],O1,2.0),(v[cut:],3.4+O2,2.0)):
        i=int(o*SR); vo[i:i+len(x)]+=x*10**(db/20)
    vo*=10**(6.0*np.clip((t-(5.0+O2))/.15,0,1)/20)
    room=verb(np.stack([vo,vo],1),3.2,1.6)[:n]
    env=np.zeros(n)
    for a,e in((.18+O1,2.75+O1),(3.85+O2,6.2+O2)): env=np.maximum(env,np.clip((t-a+.2)/.2,0,1)*np.clip((e+.5-t)/.5,0,1))
    env+=.25*np.clip((t-5.9)/.2,0,1)*np.clip((7.5-t)/.4,0,1)   # extra room for "tarix yazdı"
    # low cinematic booms: gold word and final hit
    boom=np.zeros(n)
    for at,lv in((4.70,.10),(8.25,.13)):
        k=t-at; k=np.where(k<0,0,k); ph=2*np.pi*(38*k+28*.12*(1-np.exp(-k/.12)))
        boom+=(t>=at)*lv*np.sin(ph)*np.exp(-k*2.6)*np.clip(k/.006,0,1)
    mix=(vo*1.3+boom)[:,None]+room*.16+bed*(10**(-np.where(t<4,4.5,7.5)*env/20))[:,None]*1.15
    mix*=np.clip((DUR-t)/.9,0,1)[:,None]; mix.astype(np.float32).tofile(T+"/mix.f32")
cmd=sys.argv[1]
if cmd=="prep": prep()
elif cmd=="still":
    load(); im=[cv2.resize(comp(round(x*24)),(405,720),interpolation=cv2.INTER_AREA) for x in map(float,sys.argv[3:])]
    Image.fromarray(np.hstack(im)).save(f"{T}/{sys.argv[2]}.png")
elif cmd=="seg":
    k,n=int(sys.argv[2]),int(sys.argv[3]); load(); cv2.setNumThreads(1)
    p=sp.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-vf","scale=out_color_matrix=bt709","-c:v","libx264","-threads","2","-preset","medium","-crf","18","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",f"{T}/seg{k}.mp4"],stdin=sp.PIPE)
    for i in range(NF*k//n,NF*(k+1)//n): p.stdin.write(comp(i).tobytes())
    p.stdin.close(); assert p.wait()==0
elif cmd=="join":
    n=int(sys.argv[2]); audio(); open(T+"/l.txt","w").writelines(f"file '{T}/seg{k}.mp4'\n" for k in range(n))
    sp.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",T+"/l.txt","-f","f32le","-ar",str(SR),"-ac","2","-i",T+"/mix.f32","-af","loudnorm=I=-14:TP=-1.5:LRA=20","-ar","48000","-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",OUT],check=True)
