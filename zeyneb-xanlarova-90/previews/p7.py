"""Calmer torn-paper collage: one moving picture, one print, one phrase per scene; sheets slide over each other.  p5.py still t.. | seg k n"""
import p4; from p4 import *
from PIL import Image,ImageDraw,ImageFont
# Araz palette: the teal of the supplied logo, a deeper and a paler step of it, warm paper
TEAL=np.float32([9, 93, 106]); p4.RED=TEAL*.80
@lru_cache(None)
def clip(n): return frames(f"work/c9/{n}.mp4",0,76,"scale=1080:1920")[:,14:-14,10:-10]
_r=p4.raw.__wrapped__; p4.raw=lru_cache(None)(lambda n: clip(n) if n[0]=="h" and n[1:].isdigit() else _r(n)); raw=p4.raw
@lru_cache(None)
def poly(w,h,pts,seed,rim=15):
    """hand-torn outline of any convex shape: (paper alpha, picture alpha)"""
    r=np.random.default_rng(seed); Y,Xx=np.mgrid[0:h,0:w].astype(np.float32); A_=np.full((h,w),99.,np.float32); B_=A_.copy(); q=[(a*w,b*h) for a,b in pts]
    for (x0,y0),(x1,y1) in zip(q,q[1:]+q[:1]):
        l=np.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/l,(y1-y0)/l; d=(Xx-x0)*-uy+(Y-y0)*ux; s=np.clip((Xx-x0)*ux+(Y-y0)*uy,0,l-1).astype(int); n=int(l)+1
        a=7*noise1(n,150,r)+4*noise1(n,38,r)+1.8*noise1(n,11,r)+.9*noise1(n,3,r); b=a+rim*.55+rim*.55*abs(noise1(n,60,r))+1.6*noise1(n,7,r); A_=np.minimum(A_,d-14-a[s]); B_=np.minimum(B_,d-14-b[s])
    return np.clip(A_+.5,0,1),np.clip(B_+.5,0,1)[...,None]
def print_(n,k,w,h,fh,j,pts,seed): a,b=poly(w,h,pts,seed); return p4.pic(n,k,w,h,fh,j)*b+np.float32([253,249,241])*(1-b),a
Q=[((0,.03),(.97,0),(1,.96),(.03,1)),((.03,0),(1,.03),(.97,1),(0,.97)),((0,0),(1,.04),(.98,1),(.02,.96))]
# start of the sheet, direction, ground (print, tone), moving picture box, small print, phrases (text, ground, second, box)
TL,TR=(-60,-50,470,520),(610,-60,1140,510); BL=lambda y:(-60,y,520,y+500); BR=lambda y:(560,y,1140,y+500); HB=(150,350,930,1290)
_t=p4.tone
def tone(a,k):      # "r" = print in the Araz teal
    if k!="r": return _t(a,k)
    g=_t(a,"b")@np.float32([.3,.59,.11])/245; g=g.clip(0,1)[...,None]; return TEAL*.55*(1-g)+np.float32([214,232,228])*g
p4.tone=tone
SC5=[(0.,None,("turban","r"),("h0",HB,-1.2,.38),[("turban","b",TL,-2.),("teal","c",TR,1.6),("goldp","r",BL(1470),1.5),("leyli","c",BR(1400),-1.6)],[("Zeynəb","C",0.,(-30,1190,800,1500),1.2)]),
 (1.50,"r",("teal","p"),("h1",HB,1.,.38),[("goldp","c",TL,1.6),("opera","b",TR,-1.8),("asli","b",BL(1430),-1.5),("beige","c",BR(1590),1.6)],[("Zeynəb|Xanlarova","R",A(55.30),(290,1090,1110,1460),-1.),("Yəməndə","C",A(56.12),(380,1430,1060,1650),1.3)]),
 (3.38,"b",("stage","r"),("h2",HB,-1.,.36),[("stage","b",TL,-1.6),("crown","r",TR,1.8),("opera","b",BL(1470),1.6),("leyli","c",BR(1600),-1.4)],[("50°","C",A(57.08),(-30,1110,700,1520),-1.2),("istidə","R",A(57.60),(430,1430,1060,1670),1.2)]),
 (4.55,"l",("goldp","p"),("h3",HB,1.1,.38),[("asli","r",TL,1.8),("teal","c",TR,-1.6),("turban","b",BL(1590),-1.6),("stage","b",BR(1440),1.8)],[("açıq havada","R",A(58.28),(-30,1140,1000,1420),-1.),("konsert verib","C",A(59.10),(-30,1395,900,1640),1.1)]),
 (6.40,"b",("crown","r"),("h4",HB,-1.,.38),[("leyli","r",TL,-1.8),("turban","b",TR,1.6),("beige","c",BL(1600),1.5),("crown","c",BR(1590),-1.6)],[("90","C",7.0,(-30,1090,1110,1530),.9),("ad gününüz mübarək","R",7.5,(50,1500,1030,1690),-1.1)])]
@lru_cache(None)
def ground(n,k):
    a=p4.pic(n,"r" if k=="r" else "b",W,H,.42,0); g=(a@np.float32([.3,.59,.11]))[...,None]/255; g=cv2.GaussianBlur(g,(0,0),1.5)[...,None]
    return (TEAL*.62*(1-g)+TEAL*1.12*g) if k=="r" else ((TEAL*.45+np.float32([244,238,224])*.55)*(1-g)+(TEAL*.10+np.float32([244,238,224])*.90)*g)   # quiet, low contrast
back=lambda x: 1-(1-np.clip(x,0,1))**3
@lru_cache(4)
def scene(k,i):
    t=i/25; t0,_,g,(n,b,r,fh),sm,ph=SC5[k]; f=ground(*g).copy(); u=max(0,t-t0); z=1+.012*u
    for q,(nm,tn,(x0,y0,x1,y1),ro) in enumerate(sm):
        at=(-1,-1,.50,.64)[q] if k else -1.       # the lower prints are laid down after the sheet has landed
        if u<at: continue
        a,al=print_(nm,tn,x1-x0,y1-y0,.44,0,Q[(k+q)%3],70+10*k+q); c=1+.14*(1-back((u-at)/.16)) if at>0 else 1.
        if c>1.004: m=(int((x1-x0)*c),int((y1-y0)*c)); a,al=cv2.resize(a,m),cv2.resize(al,m)
        lay(f,a,al,(x0+x1)/2,(y0+y1)/2-5*u*(1 if q>1 else -1),ro+.3*u,.36)
    x0,y0,x1,y1=b; w,h=x1-x0,y1-y0; S=raw(n); a,al=print_(n,"c",w,h,fh,min(int(u*25+1e-3),len(S)-1),Q[(k+1)%3],40+k); a=(a*np.float32([1.17,.98,1.03])+np.float32([4,0,3])).clip(0,255) if n=="h2" else a; m=(int(w*z)//2*2,int(h*z)//2*2); lay(f,cv2.resize(a,m),cv2.resize(al,m),540,(y0+y1)/2,r,.42)
    for j,(s,gr,ts,(x0,y0,x1,y1),r) in enumerate(ph):
        e=back((t-ts+.10)/.30) if ts else 1.
        if t<ts-.10: continue
        a,al=p4.sheet(s,gr,x1-x0,y1-y0,31*k+j+3); side=-1 if (x0+x1)/2<=540 else 1; lay(f,a,al,(x0+x1)/2+side*(1-e)*1150,(y0+y1)/2,r+side*(1-e)*5,.42)
    return f
@lru_cache(None)
def lead(d,seed):
    """torn leading edge of a sheet: how far the paper / the picture reaches, along the edge"""
    n=H if d in "rl" else W; r=np.random.default_rng(seed); a=16*noise1(n,240,r)+8*noise1(n,60,r)+3*noise1(n,16,r)+1.2*noise1(n,4,r); return a,a+16+12*abs(noise1(n,70,r))+2*noise1(n,8,r)
def slide(f,g,d,u,seed):
    """sheet g travels in from side d; u 0..1"""
    n=W if d in "rl" else H; off=(1-u)*(n+140)-70; p,q=lead(d,seed); L=np.arange(n)[None]-off if d in "rl" else np.arange(n)[None]-off     # distance behind the leading edge
    A_=np.clip(L-p[:,None]+.5,0,1); B_=np.clip(L-q[:,None]+.5,0,1); s=1/(1+np.exp(-np.clip((L-p[:,None]+16)/11,-30,30)))*.42
    if d=="l": A_,B_,s=[x[:,::-1] for x in (A_,B_,s)]
    if d=="b": A_,B_,s=[x.T for x in (A_,B_,s)]
    sh=int(max(0,off)*.999); M_=np.float32([[1,0,sh if d=="r" else -sh if d=="l" else 0],[0,1,sh if d=="b" else 0]]); G=cv2.warpAffine(g.astype(np.float32),M_,(W,H),borderMode=cv2.BORDER_REPLICATE)
    A_,B_,s=[x[...,None].astype(np.float32) for x in (A_,B_,s)]; f=f*(1-s); return f*(1-A_)+(G*B_+np.float32([253,249,241])*(1-B_))*A_
sm_=lambda x: (lambda c:c*c*c*(c*(6*c-15)+10))(np.clip(x,0,1))
@lru_cache(2)
def blank(c): b=np.zeros((H,W,3),np.float32)+(CREAM if c=="C" else (TEAL*.35+np.float32([244,238,224])*.65)); return b+cv2.resize(cv2.GaussianBlur(np.random.default_rng(8).normal(0,1,(H//6,W//6)).astype(np.float32),(0,0),5),(W,H))[...,None]*14
def comp(i):
    t=i/25; k=max(j for j,s in enumerate(SC5) if t>=s[0]-1e-3); t0,d=SC5[k][:2]; u=(t-t0)/.44; v=(t-t0-.12)/.46
    if k and v<1: f=scene(k-1,i).copy(); f=slide(f,blank("P" if k%2 else "C"),d,sm_(u),200+k); f=slide(f,scene(k,i),d,sm_(v),300+k)
    else: f=scene(k,i).copy()
    lay(f,*p4.tag(),540,176,0,.3); f+=GR[...,None]; return f.clip(0,255).astype(np.uint8)
if __name__=="__main__": main(comp,N,"pv7_")
