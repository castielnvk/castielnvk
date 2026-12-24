import sys,cv2,numpy as np,subprocess
from tl import *
cv2.setNumThreads(1)
part,parts=int(sys.argv[1]),int(sys.argv[2]);T=S[-1];f0,f1=T*part//parts,T*(part+1)//parts
cl=lambda x:min(1,max(0,x))
ease=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(cl(x))       # smootherstep: no hard start or stop
out3=lambda x:1-(1-cl(x))**3
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
GOLD=np.array([110,200,245],np.float32)
def zoom(f,z,dx=0,dy=0,bv=None):
    M=np.float32([[z,0,W/2*(1-z)+dx],[0,z,H/2*(1-z)+dy]])
    return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT if bv is None else cv2.BORDER_CONSTANT)
def mix(a,b,m):
    if np.ndim(m)==2:m=m[...,None]
    return a.astype(np.float32)*(1-m)+b.astype(np.float32)*m
def soft(f,s):                                               # cheap lens blur
    if s<.6:return f
    return cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//2,H//2),interpolation=cv2.INTER_AREA),(0,0),s/2),(W,H),interpolation=cv2.INTER_LINEAR)
def mask(i,k):
    m=cv2.imread(f"ms/{i:02d}_{k:03d}.png",0);m=cv2.GaussianBlur(cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),1.8).astype(np.float32)/255;return np.clip((m-.14)/.74,0,1)
def shadow(o,m,a):
    s=cv2.GaussianBlur(cv2.resize(m,(270,337)),(0,0),10);return o*(1-cv2.resize(s,(W,H))[...,None]*a)
diag=xx/W*.5+(1-yy/H)*.5
def sweep(a,b,p,w=.30,gl=.35):                               # wide feathered diagonal light sweep
    d=(ease(p)*(1+2*w)-w-diag)/w;m=np.clip(d+.5,0,1);m=m*m*(3-2*m);return mix(a,b,m)+GOLD*(np.exp(-(d*2.4)**2)*gl*np.sin(np.pi*cl(p))*.45)[...,None]
ang=np.arctan2(yy-H*.64,xx-W/2);rad=np.hypot(yy-H*.64,xx-W/2)
word=cv2.imread("word.png",0)[::2,::2];wh,ww=word.shape;K0=ww/W
dt=cv2.distanceTransform((word>127).astype(np.uint8),cv2.DIST_L2,5);dt[:,:int(ww*.40)]=0;dt[:,int(ww*.62):]=0
_,_,_,(wx,wy)=cv2.minMaxLoc(dt)                              # widest stroke near the middle
def trans(t,a,b,p,ia,ka,ib,kb):
    if t in("subj","subjR"):                                  # new subject arrives first, his scene follows
        q=ease(p/.72);q=.5*q+.5*out3(p/.72);z=1.22-.22*q;dx,dy=((1-q)*W*.95,0) if t=="subjR" else (0,(1-q)*H*.72)
        B2=zoom(b,z,dx,dy);m=zoom(mask(ib,kb),z,dx,dy,0)
        A=soft(zoom(a,1+.10*ease(p)),9*ease(p*1.6));bg=sweep(A,soft(zoom(b,1.12-.12*ease(p)),7*(1-ease(p*1.1))),(p-.28)/.72)
        return mix(shadow(bg,m,.45*(1-ease(p))),B2,m)
    if t=="hold":                                             # old subject stays while the world behind him changes, then leaves
        g=ease((p-.42)/.58);z=1+.05*ease(p)+.22*g;m=zoom(mask(ia,ka),z,0,g*H*1.12,0);A2=zoom(a,z,0,g*H*1.12)
        bg=sweep(soft(zoom(a,1+.05*ease(p)),8*ease(p*2.2)),soft(zoom(b,1.14-.14*ease(p)),8*(1-ease((p-.25)/.7))),p/.62)
        s=ease(p/.10)
        return mix(shadow(bg,m,.4*s*(1-g)),A2,m)
    if t=="slats":                                            # seven slanted slats, staggered, each with its own parallax
        n=7;u=np.clip((xx+.26*yy)/(W+.26*H),0,.9999)*n;j=np.floor(u);v=u-j;q=np.clip(p*1.75-j*.115,0,1);q=q*q*q*(q*(6*q-15)+10)
        d=(q*1.16-.08-v)/.08;m=np.clip(d+.5,0,1)
        o=mix(zoom(a,1+.08*ease(p),-70*ease(p)),zoom(b,1.12-.12*ease(p),90*(1-ease(p))),m)
        e=np.exp(-(d*1.5)**2)*((q>.01)&(q<.99));return o+GOLD*(e*.28)[...,None]
    if t=="star":                                             # rotating eight-pointed star iris with an echo
        def fld(rot,r):
            ph=np.abs(((ang+rot+np.pi/2)/(np.pi/4)+.5)%1-.5)*2;return (r-rad*(1+.55*ph))
        e=ease(p);r=e**1.5*1950;d1=fld(.55*(1-e),r*1.0)/26;d2=fld(.55*(1-e)+.10,r*1.22+30*np.sin(np.pi*p))/60
        A=zoom(a,1+.14*e);Bz=zoom(b,1.32-.32*out3(p))
        o=mix(A,soft(Bz,14),np.clip(d2+.5,0,1)*.42*(p>.02));o=mix(o,Bz,np.clip(d1+.5,0,1));return o+GOLD*(np.exp(-(d1*1.3)**2)*.5*np.sin(np.pi*p))[...,None]
    if t=="word":                                             # new scene inside the letters, then the camera flies through one
        z=np.exp(ease((p-.30)/.70)**1.25*np.log(95));c=ease((p-.30)/.45);cx=W/2+(wx/K0-W/2)*(1-c);cy=H/2+(wy/K0-H/2)*(1-c)
        cy+= (1-c)*110;s=z/K0*(1-.05*(1-ease(p/.3)))
        m=cv2.warpAffine(word,np.float32([[s,0,cx-wx*s],[0,s,cy-wy*s]]),(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR).astype(np.float32)/255
        k=ease(p/.26);A=soft(zoom(a,1+.16*ease(p)),12*k)*(1-.62*k);Bz=zoom(b,1.25-.25*ease(p))
        if p>.97:m=np.maximum(m,(p-.97)/.03)
        return mix(A,Bz.astype(np.float32)*1.0+18*(1-c)*k,m*k)
pr=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(F),"-i","-","-c:v","libx264","-crf","9","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"c{part}.mp4"],stdin=subprocess.PIPE)
class Clip:
    def __init__(s,i):s.c=cv2.VideoCapture(f"z/{i:02d}.mkv");s.k=-1;s.f=None
    def at(s,k):
        while s.k<k:
            ok,f=s.c.read();s.k+=1
            if not ok:break
            s.f=f
        return s.f
clips={}
def get(i,n):
    if i not in clips:clips[i]=Clip(i)
    k=ck(i,n-S[i]+HD);f=clips[i].at(k);fh=fade(i)
    if fh:
        g=np.clip((fh-6-np.arange(H,dtype=np.float32))/230,0,1);g=(g*g*(3-2*g))[:,None,None];f=(f*g+np.array([13,10,6],np.float32)*(1-g)).astype(np.uint8)
    return f,k
FR=map(int,sys.argv[3].split(",")) if len(sys.argv)>3 else range(f0,f1)
for n in FR:
    i=max(j for j in range(len(L)) if S[j]<=n);t=None
    for b in (i,i+1):
        if 0<b<len(L) and abs(n+.5-S[b])<tn(L[b][4])/2:t=L[b][4];break
    if t:
        fa,ka=get(b-1,n);fb,kb=get(b,n);N=tn(t);o=trans(t,fa,fb,(n-(S[b]-N//2)+.5)/N,b-1,ka,b,kb)
    else:o,_=get(i,n)
    o=np.clip(o,0,255).astype(np.uint8)
    if len(sys.argv)>3:cv2.imwrite(f"t/{n:04d}.jpg",cv2.resize(o,(180,225),interpolation=cv2.INTER_AREA))
    else:pr.stdin.write(o.tobytes())
pr.stdin.close();pr.wait()
