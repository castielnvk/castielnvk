import sys,os,cv2,numpy as np,subprocess
from tl import *
cv2.setNumThreads(1)
part,parts=int(sys.argv[1]),int(sys.argv[2]);T=S[-1];f0,f1=T*part//parts,T*(part+1)//parts
class Clip:
    def __init__(s,i):s.c=cv2.VideoCapture(f"z/{i:02d}.mkv");s.k=-1;s.f=None;s.i=i
    def at(s,k):
        while s.k<k:
            ok,f=s.c.read();s.k+=1
            if ok:s.f=f
            else:break
        return s.f
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
out3=lambda x:1-(1-min(1,max(0,x)))**3
def zoom(f,z,dx=0,dy=0):
    M=np.float32([[z,0,W/2*(1-z)+dx],[0,z,H/2*(1-z)+dy]]);return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def mix(a,b,m):
    if np.ndim(m)==2:m=m[...,None]
    return (a.astype(np.float32)*(1-m)+b.astype(np.float32)*m)
GOLD=np.array([110,200,245],np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
rng=np.random.default_rng(3)
def nz(s):return cv2.resize(rng.random((s,int(s*.72)+1)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
ink=.6*nz(5)+.3*nz(11)+.1*nz(26);ink=(ink-ink.min())/(ink.max()-ink.min());ink=.55*ink+.45*(xx/W*.5+(1-yy/H)*.5);ink=(ink-ink.min())/(ink.max()-ink.min())
ang=np.arctan2(yy-H*.45,xx-W/2);rad=np.hypot(yy-H*.45,xx-W/2);ph=np.abs(((ang+np.pi/2)/(np.pi/4)+.5)%1-.5)*2
star=rad*(1+.75*ph)  # eight points
def mask(i,k):
    m=cv2.imread(f"ms/{i:02d}_{k:03d}.png",0);m=cv2.GaussianBlur(cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),1.6).astype(np.float32)/255;return np.clip((m-.12)/.76,0,1)
def edge(a,b,d,w,gl=.9):   # d: signed distance-like field (>0 = B)
    m=np.clip(d/w+.5,0,1);o=mix(a,b,m);g=np.exp(-(d/(w*1.6))**2)[...,None]*gl;return np.clip(o*(1-g*.75)+GOLD*g*.95,0,255)
def trans(t,a,b,p,i,k):
    if t=="whip":
        e=ease(p);v=np.sin(np.pi*p);bl=int(150*v)|1;s=int(e*W);o=np.empty_like(a);
        o[:,:W-s]=a[:,s:];o[:,W-s:]=b[:,:s] if s else o[:,W-s:]
        return cv2.blur(o,(bl,1)) if bl>3 else o
    if t=="zoom":
        A=zoom(a,1+1.1*ease(p)**1.5);Bz=zoom(b,1.55-.55*out3(p));m=ease((p-.3)/.4);o=mix(A,Bz,m)
        s=.10*np.sin(np.pi*p)
        if s>.012:
            u=np.clip(o,0,255).astype(np.uint8);ac=u.astype(np.float32)
            for j in range(1,6):ac+=zoom(u,1+s*j/5)
            o=ac/6
        return o
    if t=="blade":   # diagonal glass blade with parallax and a thin gold edge
        e=ease(p);A=zoom(a,1.06,-150*e,0);B2=zoom(b,1.14-.14*e,170*(1-e),0);u=(xx+.42*yy)/(W+.42*H);d=(1-u)-(1.12-1.24*e)
        lead=mix(A,B2,np.clip((d+.085)/.004,0,1)*.45);o=mix(lead,B2,np.clip(d/.004+.5,0,1));g=np.exp(-(d/.0028)**2)[...,None];return o*(1-g*.8)+GOLD*g*.9
    if t=="star":
        r=ease(p)**1.25*2500;return edge(zoom(a,1+.12*p),zoom(b,1.25-.25*out3(p)),(r-star)/600,.05)
    if t=="subj":
        q=out3(p/.75);z=1.28-.28*q;dy=(1-q)*620;B2=zoom(b,z,0,dy);m=zoom(mask(i,k),z,0,dy)
        g=ease((p-.38)/.5);bg=edge(zoom(a,1+.10*p),zoom(b,1.12-.12*out3(p)),(g*1.5-.25-(xx/W*.55+(1-yy/H)*.45)),.10,.55 if 0<g<1 else 0)
        sh=cv2.GaussianBlur(cv2.resize(m,(270,375)),(0,0),9);sh=cv2.resize(sh,(W,H))*(1-g)*.45
        return mix(bg*(1-sh[...,None]),B2,m)
t65=cv2.imread('t65.png',-1).astype(np.float32)
def depth(f,k):
    x=(k-P-3)/14;
    if x<=0:return f
    e=out3(x);z=.82+.18*e+.0009*k;M=np.float32([[z,0,W/2*(1-z)],[0,z,560*(1-z)+(1-e)*260]]);t=cv2.warpAffine(t65,M,(W,H));al=t[...,3:]/255*min(1,x*2.2)
    fa=max(0,min(1,(S[11]-S[10]+P-k+3)/9)) ;al=al*fa
    m=mask(10,k);n_,lb,st,_=cv2.connectedComponentsWithStats((m>.55).astype(np.uint8));j=1+int(np.argmax(st[1:,4]));kp=cv2.GaussianBlur(cv2.dilate((lb==j).astype(np.uint8),np.ones((9,9),np.uint8)).astype(np.float32),(0,0),2);m=(m*kp)[...,None];o=f.astype(np.float32);dk=cv2.GaussianBlur(al[...,0],(0,0),18)[...,None]*.35
    o2=o*(1-dk);o2=o2*(1-al)+t[...,:3]*al;return o2*(1-m)+o*m
pr=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(F),"-i","-","-c:v","libx264","-crf","11","-preset","veryfast","-threads","2","-pix_fmt","yuv420p",f"c{part}.mp4"],stdin=subprocess.PIPE)
clips={}
def get(i,n):
    if i not in clips:clips[i]=Clip(i)
    k=n-S[i]+P;f=clips[i].at(k)
    if i==10:f=np.clip(depth(f,k),0,255).astype(np.uint8)
    return f,k
for n in range(f0,f1):
    i=max(j for j in range(len(L)) if S[j]<=n);t=None
    if i+1<len(L) and n>=S[i+1]-P:a,b,t=i,i+1,L[i+1][5]
    elif i>0 and n<S[i]+P:a,b,t=i-1,i,L[i][5]
    if t:
        fa,_=get(a,n);fb,kb=get(b,n);p=(n-(S[b]-P)+.5)/N;o=trans(t,fa,fb,p,b,kb)
    else:
        o,k=get(i,n);
    pr.stdin.write(np.clip(o,0,255).astype(np.uint8).tobytes())
pr.stdin.close();pr.wait()
