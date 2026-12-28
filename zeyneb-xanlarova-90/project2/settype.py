import numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; IV=(250,243,232)
FN=dict(L="NotoSerifDisplay_300Light",I="NotoSerifDisplay_300Light_Italic",M="NotoSerifDisplay_500Medium",s="Montserrat_600SemiBold")
@lru_cache(200)
def mask(s,k,size,tr=0):
    F=ImageFont.truetype(f"fonts/{FN[k]}.ttf",size); a,d=F.getmetrics(); w=[F.getlength(c)+tr for c in s] if tr else None
    L=sum(w)-tr if tr else F.getlength(s); P=size//3; im=Image.new("L",(int(L)+2*P,a+d)); D=ImageDraw.Draw(im)
    if tr:
        x=P
        for c,q in zip(s,w): D.text((x,0),c,font=F,fill=255); x+=q
    else: D.text((P,0),s,font=F,fill=255)
    return np.asarray(im,np.float32)/255,L,a,P
def put(f,s,k,size,x,y,al="c",tr=0,op=1.,col=IV,sh=.38):
    """x by alignment, y = baseline; soft wide shadow only"""
    m,L,a,P=mask(s,k,size,tr); X=int((x-L/2 if al=="c" else x if al=="l" else x-L)-P); Y=int(y-a); h,w=m.shape
    X0,Y0,X1,Y1=max(0,X),max(0,Y),min(W,X+w),min(H,Y+h)
    if X1<=X0 or Y1<=Y0: return
    m=m[Y0-Y:Y1-Y,X0-X:X1-X,None]*op; R=f[Y0:Y1,X0:X1]; sh=cv2.GaussianBlur(m[...,0],(0,0),max(5,size/22))[...,None]*sh; R*=1-sh; R+=(np.float32(col)-R)*m
def floor(f,y0=1050,a=.62):
    g=np.clip((np.arange(H)-y0)/(H-250-y0),0,1); g=(g*g*(3-2*g)*a).astype(np.float32)[:,None,None]; f*=1-g; f+=np.float32([10,6,9])*g
@lru_cache(2)
def logo(v="white"):
    im=Image.open(f"../../logos/individual/araz-radio_{v}.png").convert("RGBA"); return np.asarray(im.resize((170,round(170*im.height/im.width)),Image.LANCZOS),np.float32)
def mark(f,v="white"):
    """the supplied logo in its own colours; teal on light grounds"""
    m=logo(v); h,w=m.shape[:2]; R=f[130:130+h,540-w//2:540-w//2+w]; R+=(m[...,:3]-R)*m[...,3:]/255
