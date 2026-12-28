"""1080x1920 cover, key content inside the centred 3:4 grid crop (y 240-1680)"""
from reel import *
f=ground("crown","r").copy()
def pr(n,tn,b,r,s,fh=.44): x0,y0,x1,y1=b; w,h=x1-x0,y1-y0; a_,b_=poly(w,h,Q[s%3],500+s); a=still(n,tn,w,h,fh)*b_+np.float32([253,249,241])*(1-b_); lay(f,a,a_,(x0+x1)/2,(y0+y1)/2,r,.4)
pr("turban","b",(-70,-60,480,560),-1.8,1); pr("goldp","c",(600,-60,1150,560),1.6,2); pr("asli","r",(-90,520,330,1130),1.4,3); pr("opera","b",(770,520,1170,1130),-1.6,4); pr("leyli","c",(-70,1470,520,1990),1.5,5); pr("stage","r",(560,1470,1150,1990),-1.6,6); pr("teal","c",(170,330,910,1250),-1.,7,.42)
def st(s,g,b,r,sd): x0,y0,x1,y1=b; a,al=p4.sheet(s,g,x1-x0,y1-y0,sd); lay(f,a,al,(x0+x1)/2,(y0+y1)/2,r,.42)
st("Zeynəb|Xanlarova","C",(40,1080,1040,1480),1.,11); st("Doğum gününüz mübarək!","R",(70,1450,1010,1620),-1.,12)
a,al=p4.tag(); lay(f,cv2.resize(a,(324,154)),cv2.resize(al,(324,154)),540,325,0,.35); f+=GR[...,None]
cv2.imwrite("../zeyneb-xanlarova-90_cover.png",f.clip(0,255).astype(np.uint8)[...,::-1]); g=f.clip(0,255).astype(np.uint8)[...,::-1]; cv2.imwrite("work/sh/cov.png",np.hstack([cv2.resize(g,(540,960)),cv2.resize(g[240:1680],(540,720)) if 0 else np.vstack([cv2.resize(g[240:1680],(540,720)),np.zeros((240,540,3),np.uint8)])]))
