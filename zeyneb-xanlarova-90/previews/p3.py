"""Idea 3: photographs as printed magazine pages, one slow upward glide"""
from common import *
SRC="work/ok/492460642724.mp4"; INK=(38,30,27); N=200; rng=np.random.default_rng(3)
def ph(t,x0,y0,x1,y1,w,mono=None):
    a=frames(SRC,t,1,"scale=720:720")[0].astype(np.float32); a=a[int(y0*720):int(y1*720),int(x0*720):int(x1*720)]; h=round(w*a.shape[0]/a.shape[1]); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_LANCZOS4)
    if mono: g=a@np.float32([.3,.59,.11]); g=np.clip((g-np.percentile(g,1))/(np.percentile(g,99.3)-np.percentile(g,1)),0,1)[...,None]; a=np.float32(mono[0])*(1-g)+np.float32(mono[1])*g
    return a.clip(0,255)
BW=((24,20,20),(240,232,220))
def paper():
    p=np.zeros((H,W,3),np.float32)+np.float32([238,231,219]); n=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),1.1)*5+cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(H//8,W//8)).astype(np.float32),(0,0),6),(W,H))*16; return p+n[...,None]
def place(p,a,x,y): h,w=a.shape[:2]; m=p[y:y+h,x:x+w]/238; p[y:y+h,x:x+w]=a*(.12+.88*m)+2
def page(k):
    p=paper(); I=dict(col=INK,sh=0)
    def tx(*a,**q): T.put(p,*a,sh=0,col=INK,**q)
    if k==0: a=ph(29.4,.14,.125,.86,.775,860,BW); place(p,a,110,560); tx("Zeynəb","I",270,540,480); tx("28 DEKABR","s",28,540,1440,tr=14); 
    if k==1: a=ph(25.3,.05,.0,.735,.99,640,BW); place(p,a,330,400); tx("«Çahargah»","I",170,110,1580,al="l")
    if k==2: a=ph(70.6,.27,.0,1.,.775,1080); place(p,a,0,330); tx("Reyhan","I",210,970,1690,al="r")
    if k==3: a=ph(58.9,.10,.0,.735,.755,700,BW); place(p,a,190,390); tx("90","L",330,540,1530); tx("Zeynəb Xanlarova","I",72,540,1640)
    T.mark(p,'teal'); return p
P=[page(k) for k in range(4)]; TR=[1.85,3.65,5.45]
def comp(i):
    t=i/25; o=sum(ease((t-a)/.62)**1. for a in TR); k=min(int(o),3); u=o-k; y=int(round(u*(H+0)))
    f=P[k].copy()
    if y: f=np.vstack([P[k][y:],P[min(k+1,3)][:y]]).copy(); c=H-y; g=np.exp(-abs(np.arange(H)-c)/26.)[:,None,None]*.20; f*=1-g
    z=1+.018*((t%1.8)/1.8 if 0 else t/8); f=cv2.warpAffine(f,cv2.getRotationMatrix2D((540,960),0,z),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return f.clip(0,255).astype(np.uint8)
if __name__=="__main__": main(comp,N,"pv3_")
