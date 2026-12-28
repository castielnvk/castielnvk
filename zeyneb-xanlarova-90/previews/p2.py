"""Idea 2: warm light ground, voice, small type, short windows of archive"""
from common import *; from functools import lru_cache
A=lambda s:s-55.30+2.0; E=6.95; N=round(9.2*25); GW,GH=600,750
CL=[(0.,1.75,"close",0),(4.02,4.62,"heat",0),(E,9.2,"mirror",0)]
@lru_cache(None)
def cl(n): return frames(f"work/c9/{n}.mp4",0,60,f"crop=1080:1350:0:120,scale={GW}:{GH}:flags=area")
def comp(i):
    t=i/25; f=np.zeros((H,W,3),np.float32)+np.float32([246,214,186])
    for a,b,n,o in CL:
        if a<=t<b: q=cl(n); g=q[min(int((t-a)*25),len(q)-1)].astype(np.float32); f[470:470+GH,240:240+GW]=g
    def w(s,a,b,k="I",size=104,y=960,**z):
        if a-.02<=t<b: T.put(f,s,k,size,540,y,sh=0,col=(134,22,34),op=float(ease((t-a+.08)/.22)),**z)
    w("Zeynəb",.25,1.75,size=92,y=1370)
    w("Zeynəb Xanlarova",A(55.30),A(56.10)); w("Yəməndə",A(56.12),A(57.02))
    w("50°",A(57.08),4.62,k="L",size=150,y=1400); w("istidə",4.62,A(58.25)); w("açıq havada",A(58.28),A(59.08)); w("konsert verib",A(59.1),E)
    w("90",E+.35,99,k="L",size=230,y=1450); w("ad gününüz mübarək",E+.9,99,size=56,y=1545); T.mark(f,'teal')
    f+=np.random.default_rng(i).normal(0,.8,(H,W,1)); return f.clip(0,255).astype(np.uint8)
if __name__=="__main__": main(comp,N,"pv2_")
