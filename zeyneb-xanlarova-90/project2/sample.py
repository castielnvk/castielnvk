"""17 s style sample: full-bleed archive footage, hard cuts on speech, set type. sample.py still NAME t.. | seg k n"""
import sys,subprocess as sp,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,25; IV=(252,247,238)
# narrator: fact 1 (0.08), fact 2 (5.28), fact 4 (9.98), song from 14.78
a=lambda s:s-22.95+.08; b=lambda s:s-31.72+5.28; c=lambda s:s-55.30+9.98; E0=14.78; DUR=18.0
CUTS=[(0,"cape",0),(a(24.2),"naz",0),(a(24.66),"twirl",0),(a(26.2),"laugh",.1),(a(27.1),"dance",0),
 (b(31.72),"hat",0),(b(32.3),"white",0),(b(32.95),"red",0),(b(33.5),"gold",0),(b(34.1),"blue",0),(b(34.75),"stairs",0),
 (9.93,"sea",0),(c(57.08),"heat",0),(c(58.28),"mic",0),(E0-.02,"end",0)]
@lru_cache(None)
def clip(n):
    r=sp.run(["ffmpeg","-v","error","-i",f"work/c9/{n}.mp4","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout; return [cv2.imencode(".jpg",f[...,::-1],[1,96])[1] for f in np.frombuffer(r,np.uint8).reshape(-1,H,W,3)]
@lru_cache(3)
def fr(n,i): c_=clip(n); return cv2.imdecode(c_[min(i,len(c_)-1)],1)[...,::-1].astype(np.float32)
F_=dict(A="Anton_400Regular",i="Newsreader_400Regular_Italic",m="Newsreader_500Medium_Italic")
@lru_cache(300)
def glyph(s,k,w=None,h=None,size=None):
    """text drawn so its ink fills w (and is stretched to h for the tall display setting)"""
    F=ImageFont.truetype(f"fonts/{F_[k]}.ttf",size or 700); x0,y0,x1,y1=F.getbbox(s); im=Image.new("L",(x1-x0+8,y1-y0+8)); ImageDraw.Draw(im).text((4-x0,4-y0),s,font=F,fill=255)
    if w: im=im.resize((w,h or round(im.height*w/im.width)),Image.LANCZOS)
    return np.asarray(im,np.float32)/255
def put(f,m,x,y,op=1.,col=IV,sh=.28):
    h,w=m.shape; x,y=int(x),int(y); P=50
    if sh:
        q=np.pad(m,P); q=cv2.resize(cv2.GaussianBlur(cv2.resize(q,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),7),(w+2*P,h+2*P))*sh*op; blend(f,q,x-P,y-P+6,(10,6,8))
    blend(f,m*op,x,y,col)
def blend(f,m,x,y,col):
    h,w=m.shape; X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if X1>X0 and Y1>Y0: k=m[Y0-y:Y1-y,X0-x:X1-x,None]; R=f[Y0:Y1,X0:X1]; R+=(np.float32(col)-R)*k
def big(f,s,y,h,w=964,x=58,**k): put(f,glyph(s,"A",w,h),x,y,**k)
def ital(f,s,size,x,y,al="l",k="i",**q):
    F=ImageFont.truetype(f"fonts/{F_[k]}.ttf",size); L=F.getlength(s); as_,de=F.getmetrics(); im=Image.new("L",(int(L)+30,as_+de)); ImageDraw.Draw(im).text((8,0),s,font=F,fill=255); m=np.asarray(im,np.float32)/255
    put(f,m,x if al=="l" else (x-L/2 if al=="c" else x-L),y-as_,sh=.5,**q)       # y = baseline
def shade(f,y0,y1,a_):  # quiet floor for the type, footage stays natural above it
    g=np.clip((np.arange(H)-y0)/(y1-y0),0,1); g=(g*g*(3-2*g)*a_).astype(np.float32)[:,None,None]; f*=1-g
def words(f,t,ws,size,x,y,al="l",k="i"):
    """words appear exactly when they are spoken, no movement"""
    F=ImageFont.truetype(f"fonts/{F_[k]}.ttf",size); L=F.getlength(" ".join(w for w,_ in ws)); x0=x if al=="l" else x-L/2 if al=="c" else x-L
    for w,s in ws:
        if t>=s-.03: ital(f,w,size,x0,y,k=k)
        x0+=F.getlength(w+" ")
def typeset(f,t,n):
    if n=="cape": shade(f,1050,1700,.55); words(f,t,[("O,",0)],150,70,1290); words(f,t,[("Azərbaycan",a(23.08))],150,70,1430); words(f,t,[("səhnəsinə",a(23.56))],150,70,1570)
    if n=="naz": shade(f,900,1500,.35); big(f,"NAZ",1010,560)
    if n=="twirl":
        shade(f,800,1500,.4); words(f,t,[("və",0)],120,64,1010); big(f,"HƏRƏKƏTLİLİK",1050,430)
        if t>=a(25.66): words(f,t,[("gətirən",a(25.66))],150,1016,1600,"r")
    if n in("laugh","dance"):
        shade(f,900,1600,.4); words(f,t,[("rəqs",a(26.2)),("edən",a(26.68))],170,64,1090)
        if t>=a(26.94): big(f,"İLK",1130,500,w=660)
        if t>=a(27.2): words(f,t,[("ifaçı",0)],150,1016,1620,"r")
    if n in("hat","white","red","gold","blue","stairs"):
        shade(f,1000,1600,.5); k=["hat","white","red","gold","blue","stairs"].index(n)
        if t<b(33.28): words(f,t,[("Azərbaycan",0),("səhnəsində",b(32.32))],104,540,1500,"c")
        else:
            words(f,t,[("ən",0)],120,64,1230); big(f,"CƏSARƏTLİ",1265,300)
            if t<b(34.58): words(f,t,[("geyimləri də",b(33.86))],112,1016,1680,"r")
            else: words(f,t,[("ilk",b(34.56)),("olaraq",b(34.88)),("Zeynəb",b(35.36))],88,64,1662); words(f,t,[("xanım",b(35.7)),("geyinib",b(35.94))],88,64,1752) if 0 else words(f,t,[("xanım",b(35.7)),("geyinib",b(35.94))],88,1016,1740,"r")
    if n=="sea": shade(f,900,1600,.4); words(f,t,[("Zeynəb",0),("Xanlarova",c(55.6))],112,64,1120); (big(f,"YƏMƏNDƏ",1165,400) if t>=c(56.12) else None)
    if n=="heat": shade(f,900,1500,.3); big(f,"50°",1000,560); words(f,t,[("dərəcə",c(57.38)),("istidə",c(57.82))],140,540,1700,"c")
    if n=="mic": shade(f,900,1600,.35); words(f,t,[("açıq",0),("havada",c(58.8))],150,64,1190); (big(f,"KONSERT",1230,330) if t>=c(59.1) else None); (words(f,t,[("verib",c(59.68))],150,1016,1700,"r"))
    if n=="end":
        shade(f,1000,1650,.55); u=t-E0; big(f,"90",1040,430,w=720,x=180); 
        if u>.55: ital(f,"Zeynəb Xanlarova",124,540,1600,"c")
        if u>1.2: ital(f,"ad gününüz mübarək",74,540,1690,"c")
@lru_cache(1)
def logo():
    im=Image.open("../../logos/individual/araz-radio_white.png").convert("RGBA"); im=im.resize((190,round(190*im.height/im.width)),Image.LANCZOS); return np.asarray(im,np.float32)[...,3]/255
G=[np.random.default_rng(k).normal(0,3.2,(H//2,W//2)).astype(np.float32) for k in range(5)]
def comp(i):
    t=i/FPS; k=max(j for j,q in enumerate(CUTS) if t>=q[0]-.021); s,n,o=CUTS[k]; f=fr(n,int(round((t-s+o)*FPS))).copy()
    f=128+(f-128)*1.05; q=np.clip(1-np.arange(H)/420,0,1).astype(np.float32)[:,None,None]*.35; f*=1-q
    typeset(f,t,n); put(f,logo(),445,130,sh=.35); f+=cv2.resize(G[i%5],(W,H))[...,None]
    return f.clip(0,255).astype(np.uint8)
if __name__=="__main__":
    if sys.argv[1]=="still": Image.fromarray(np.hstack([cv2.resize(comp(round(float(x)*FPS)),(405,720),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]])).save(f"work/sh/{sys.argv[2]}.png")
    else:
        k,n=int(sys.argv[2]),int(sys.argv[3]); N=round(DUR*FPS); cv2.setNumThreads(1)
        p=sp.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","25","-i","-","-vf","scale=out_color_matrix=bt709","-c:v","libx264","-threads","1","-preset","fast","-crf","19","-maxrate","14M","-bufsize","20M","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",f"work/smp{k}.mp4"],stdin=sp.PIPE)
        for i in range(N*k//n,N*(k+1)//n): p.stdin.write(comp(i).tobytes())
        p.stdin.close(); assert p.wait()==0
