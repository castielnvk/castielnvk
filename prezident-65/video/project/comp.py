import sys,cv2,numpy as np,subprocess
from tl import *
cv2.setNumThreads(1)
part,parts=int(sys.argv[1]),int(sys.argv[2]);T=S[-1];f0,f1=T*part//parts,T*(part+1)//parts
cl=lambda x:min(1,max(0,x))
ease=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(cl(x))       # smootherstep: no hard start or stop
out3=lambda x:1-(1-cl(x))**3
def zoom(f,z,dx=0,dy=0,bv=None):
    M=np.float32([[z,0,W/2*(1-z)+dx],[0,z,H/2*(1-z)+dy]])
    return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT if bv is None else cv2.BORDER_CONSTANT)
def mix(a,b,m):
    if np.ndim(m)==2:m=m[...,None]
    return a.astype(np.float32)*(1-m)+b.astype(np.float32)*m
def soft(f,s):                                               # cheap lens blur
    if s<.6:return f
    return cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//2,H//2),interpolation=cv2.INTER_AREA),(0,0),s/2),(W,H),interpolation=cv2.INTER_LINEAR)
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
    o,_=get(i,n)
    o=np.clip(o,0,255).astype(np.uint8)
    if len(sys.argv)>3:cv2.imwrite(f"t/{n:04d}.jpg",cv2.resize(o,(180,225),interpolation=cv2.INTER_AREA))
    else:pr.stdin.write(o.tobytes())
pr.stdin.close();pr.wait()
