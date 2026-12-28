"""Idea 2 as a full collage: every phrase lands on a new wall of prints and moving pictures.  p4.py still t.. | seg k n"""
from common import *; from functools import lru_cache
import glob
PH="work/ok/492460642724.mp4"; N=round(9.2*25); A=lambda s:s-55.30+2.0
RED,PEACH,CREAM=np.float32([140,24,36]),np.float32([246,206,172]),np.float32([246,236,219])
M="work/yunet.onnx"   # opencv/face_detection_yunet
FD=cv2.FaceDetectorYN.create(M,"",(320,320),.4)
# stills: time in the profile film, clean area (x0,y0,x1,y1)
PIC=dict(turban=(29.4,.0,.125,1,.77),stage=(25.3,.0,.0,.735,.99),teal=(70.6,.27,0,1,.775),opera=(58.9,0,0,.735,.755),leyli=(176,0,.13,1,.76),asli=(180.5,.0,.13,1,.76),crown=(196,0,.12,.95,.79),beige=(17,.06,.13,1,.76),goldp=(151,0,.13,1,.76))
def face(im):
    h,w=im.shape[:2]; FD.setInputSize((w,h)); d=FD.detect(im[...,::-1].copy())[1]
    if d is None: return w/2,h*.36,h*.3
    q=max(d,key=lambda z:z[2]*z[3]*z[-1]); return q[0]+q[2]/2,q[1]+q[3]/2,q[3]
def tone(a,k):
    if k=="c": return np.clip((a-128)*1.06+134,0,255)
    g=a@np.float32([.3,.59,.11]); lo,hi=np.percentile(g[::4,::4],[1,99]); g=np.clip((g-lo)/(hi-lo+1),0,1); g=g[...,None]
    d,l=((26,20,20),(247,237,222)) if k=="b" else ((112,10,28),(250,214,184)); return np.float32(d)*(1-g)+np.float32(l)*g
@lru_cache(None)
def raw(n):
    if n in PIC: t,a,b,c,d=PIC[n]; f=frames(PH,t,1,"scale=720:720")[0]; return f[int(b*720):int(d*720),int(a*720):int(c*720)][None]
    return frames(f"work/c9/{n}.mp4",0,62,"scale=1080:1920")[:,14:-14,10:-10]
@lru_cache(None)
def crop(n,w,h,fh):
    """face in the centre of the print, face height = fh of the print, always inside the source"""
    im=raw(n)[0]; H_,W_=im.shape[:2]; s=540/W_; x,y,q=[z/s for z in face(cv2.resize(im,None,fx=s,fy=s))]
    ch=min(q/fh,H_,W_*h/w); cw=ch*w/h; cw2=min(cw,2*x,2*(W_-x)); cw2=max(cw2,cw*.8); ch*=cw2/cw; cw=cw2
    X=np.clip(x-cw/2,0,W_-cw); Y=np.clip(y-ch*.46,0,H_-ch); return int(X),int(Y),int(X+cw),int(Y+ch)
def noise1(n,s,r): x=np.interp(np.linspace(0,1,n),np.linspace(0,1,max(4,n//s)),r.normal(0,1,max(4,n//s))); return x
@lru_cache(None)
def torn(w,h,seed,edges="tb"):
    """alpha + fibre rim of a hand-torn sheet"""
    r=np.random.default_rng(seed); X,Y=np.meshgrid(np.arange(w),np.arange(h)); d=np.full((h,w),99.,np.float32); e2=d.copy()
    for e in edges:
        n=w if e in"tb" else h; a=9+5*noise1(n,70,r)+2.2*noise1(n,14,r)+1.*noise1(n,4,r); b=a+5+3*abs(noise1(n,30,r))+1.2*noise1(n,5,r)
        p={"t":Y,"b":h-1-Y,"l":X,"r":w-1-X}[e]; A_,B_=(a[None],b[None]) if e in"tb" else (a[:,None],b[:,None]); d=np.minimum(d,p-A_); e2=np.minimum(e2,p-B_)
    return np.clip(d+.5,0,1).astype(np.float32),np.clip(e2+.5,0,1).astype(np.float32)
GR=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(H,W)).astype(np.float32),(0,0),.9)*7
def lay(f,im,al,cx,cy,rot,sh=.34):
    h,w=im.shape[:2]; m=cv2.getRotationMatrix2D((w/2,h/2),rot,1); m[:,2]+=[cx-w/2,cy-h/2]; R=int(np.hypot(w,h)/2)+30; x0,x1,y0,y1=max(0,int(cx-R)),min(W,int(cx+R)),max(0,int(cy-R)),min(H,int(cy+R)); m[:,2]-=[x0,y0]; S=(x1-x0,y1-y0)
    if min(S)<8: return
    a=cv2.warpAffine(al,m,S,flags=cv2.INTER_LINEAR); q=cv2.warpAffine(im.astype(np.float32),m,S,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); r=f[y0:y1,x0:x1]
    s=cv2.resize(cv2.GaussianBlur(cv2.resize(a,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),4.5),S); s=cv2.warpAffine(s,np.float32([[1,0,4],[0,1,10]]),S,borderMode=cv2.BORDER_REPLICATE)[...,None]*sh; r*=1-s; r+=(q-r)*a[...,None]
# ---- pieces: ("p",name,tone,x0,y0,x1,y1,rot,face height) | ("t",text lines,ground,ink,x0,y0,x1,y1,rot) ; back to front
P=lambda n,k,x0,y0,x1,y1,r=0.,fh=.36:("p",n,k,x0,y0,x1,y1,r,fh)
X=lambda s,g,x0,y0,x1,y1,r=0.:("t",s,g,x0,y0,x1,y1,r)
SC=[
 (0.,[P("turban","b",-30,-30,620,640,-.6,.5),P("teal","c",560,-30,1110,720,.8,.4),P("stage","r",-30,560,330,1250,.5,.24),P("leyli","c",-30,1490,590,1950,.6,.42),P("mic","c",540,1490,1110,1950,-.8,.42),P("close","c",250,480,1010,1370,-1.2,.42),X("Zeynəb","R",-30,1240,860,1560,1.2)]),
 (A(55.30),[P("gold","c",-30,-30,560,760,.7,.22),P("opera","r",500,-30,1110,490,-.6,.5),P("asli","b",-30,1490,560,1950,-.7,.5),P("smile","c",380,430,1110,1240,.9,.44),P("hat","c",500,1490,1110,1950,.5,.4),P("crown","c",-30,640,440,1240,-1.,.42),X("Zeynəb|Xanlarova","C",120,1170,1110,1580,-1.)]),
 (A(56.12),[P("sea","c",-30,-30,1110,900,.4,.24),P("goldp","r",-30,820,450,1290,-.8,.46),P("blue","c",400,760,1110,1330,.8,.42),P("mic","c",-30,1490,520,1950,.8,.44),P("turban","b",480,1490,1110,1950,-.7,.5),X("Yəməndə","R",-30,1210,960,1530,-1.2)]),
 (A(57.08),[P("beige","c",-30,-30,520,600,-.6,.38),P("gold","r",470,-30,1110,560,.7,.24),P("heat","c",60,440,1110,1330,-.7,.34),P("teal","c",-30,1490,560,1950,.6,.42),P("stage","b",520,1490,1110,1950,-.6,.26),X("50°|istidə","C",-30,1110,800,1590,1.1)]),
 (A(58.28),[P("white","c",-30,-30,700,1000,.5,.13),P("red","c",640,-30,1110,600,-.7,.42),P("leyli","r",600,540,1110,1130,.8,.44),P("smile","b",-30,1490,500,1950,-.6,.5),P("naz","c",450,1490,1110,1950,.7,.34),P("stairs","c",-30,800,680,1400,-.8,.24),X("açıq havada","R",60,1190,1110,1500,-1.)]),
 (A(59.10),[P("mic","c",300,-30,1110,900,-.6,.42),P("stage","b",-30,-30,360,700,.7,.24),P("opera","r",-30,650,420,1230,-.8,.46),P("seventy","c",380,740,1110,1330,.8,.42),P("blue","c",-30,1490,560,1950,.6,.42),P("goldp","c",510,1490,1110,1950,-.6,.44),X("konsert|verib","C",-30,1130,860,1560,-1.1)]),
 (6.95,[P("asli","b",-30,-30,480,530,-.7,.5),P("crown","c",430,-30,1110,450,.6,.56),P("turban","r",-30,500,300,1100,.6,.46),P("teal","c",800,540,1110,1130,-.8,.34),P("hat","c",-30,1560,440,1950,.6,.44),P("leyli","c",390,1560,1110,1950,-.6,.5),P("mirror","c",190,410,900,1200,-1.,.42),X("90","R",-30,1050,1110,1490,.9),X("ad gününüz mübarək","C",60,1470,1040,1640,-1.1)])]
for (_,pc),b in zip(SC,['asli', 'turban', 'opera', 'leyli', 'stage', 'crown', 'stage']): pc.insert(0,P(b,'r',-30,-30,1110,1950,0,.3))
@lru_cache(None)
def sheet(s,g,w,h,seed):
    G=RED if g=="R" else CREAM; ink=CREAM if g=="R" else RED; a,b=torn(w,h,seed,"tblr" if g=="C" else "tb"); im=np.zeros((h,w,3),np.float32)+G; r=np.random.default_rng(seed); im+=cv2.resize(cv2.GaussianBlur(r.normal(0,1,(h//6+1,w//6+1)).astype(np.float32),(0,0),5),(w,h))[...,None]*14
    rim=np.float32([252,246,236]) if g=="R" else np.float32([255,252,245]); im=im*b[...,None]+rim*(1-b[...,None]); L=s.split("|"); from PIL import Image,ImageDraw,ImageFont
    vis=w-60*(1 if g=="C" else 0)-150; z=min(900,int(h*1.5)); 
    while True:
        F=ImageFont.truetype("fonts/NotoSerifDisplay_500Medium.ttf",z); B=[F.getbbox(q) for q in L]; ww=max(q[2]-q[0] for q in B); lh=z*(.90 if len(L)>1 else 1); hh=(len(L)-1)*lh+(B[-1][3]-F.getbbox("x")[3])+(F.getbbox("x")[3]-B[0][1])
        if ww<=vis and hh<=h*.74: break
        z-=2
    m=Image.new("L",(w,h)); D=ImageDraw.Draw(m); y=(h-hh)/2-B[0][1]
    for q,bb in zip(L,B): D.text(((w-(bb[2]-bb[0]))/2-bb[0],y),q,font=F,fill=255); y+=lh
    m=(np.asarray(m,np.float32)/255)[...,None]; return im*(1-m)+ink*m,a
@lru_cache(None)
def edge(w,h): a=np.ones((h,w),np.float32); a[[0,1,-1,-2]]=0; a[:,[0,1,-1,-2]]=0; return a
@lru_cache(64)
def pic(n,k,w,h,fh,j): x0,y0,x1,y1=crop(n,w,h,fh); return tone(cv2.resize(raw(n)[j][y0:y1,x0:x1].astype(np.float32),(w,h),interpolation=cv2.INTER_LANCZOS4 if x1-x0<w else cv2.INTER_AREA),k)
def wall(f,k,t):
    t0,pc=SC[k]; dt=t-t0; txt=[q for q in pc if q[0]=="t"]; im=[q for q in pc if q[0]=="p"]
    order={id(q):(0 if k==0 else (0 if q is txt[0] else j//2*.04 if q[0]=="p" else .5)) for j,q in enumerate(pc)}  # the word is there with the voice; prints land under it
    for j,q in enumerate(im+txt):
        if dt<order[id(q)]-.001: continue
        x0,y0,x1,y1,r=q[3:8]; w,h=x1-x0,y1-y0; cx,cy=(x0+x1)/2,(y0+y1)/2; wob=.22*np.sin(1.7*j+int(t*25)//7*2.1) # stop-motion breath
        if q[0]=="p": S=raw(q[1]); lay(f,pic(q[1],q[2],w,h,q[8],min(int(dt*25+1e-3),len(S)-1)),edge(w,h),cx,cy,r+wob)
        else: a,b=sheet(q[1],q[2],w,h,31*k+j); lay(f,a,b,cx,cy,r+wob*.6,.42)
@lru_cache(1)
def tag():
    a,b=torn(270,128,9,"tblr"); im=np.zeros((128,270,3),np.float32)+CREAM; m=T.logo("teal"); h,w=m.shape[:2]; y,x=(128-h)//2,(270-w)//2; q=im[y:y+h,x:x+w]; q+=(m[...,:3]-q)*m[...,3:]/255; return im,a
def comp(i):
    t=i/25; k=max(j for j,s in enumerate(SC) if t>=s[0]-.021); f=np.zeros((H,W,3),np.float32)+PEACH
    if k and t-SC[k][0]<.2: wall(f,k-1,t)
    wall(f,k,max(t,SC[k][0])); lay(f,*tag(),540,176,0,.3); f+=GR[...,None]; return f.clip(0,255).astype(np.uint8)
if __name__=="__main__": main(comp,N,"pv4_")
