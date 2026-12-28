"""1080x1920 cover: a paper wall ripped open, layer by layer, to the portrait.  Everything that matters sits in the 3:4 grid crop (y 240-1680).  cover2.py"""
from reel import *
from PIL import Image,ImageDraw
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
WHITE=np.float32([253,249,241]); TEAL=np.float32([9,93,106]); PALE=np.float32([160,196,196]); R=np.random.default_rng(11)
def wob(n,seed,am): return am*np.interp(np.arange(W)/W*n,np.arange(n+2),np.random.default_rng(seed).normal(0,1,n+2)).astype(np.float32)[None]
def paper(c,seed,a=9): r=np.random.default_rng(seed); g=cv2.GaussianBlur(r.normal(0,1,(H//5,W//5)).astype(np.float32),(0,0),3); return c+cv2.resize(g,(W,H))[...,None]*a+GR[...,None]*.7
# portrait
im=p4.frames(p4.PH,196,1,"scale=720:720")[0][:712].astype(np.float32); top=cv2.GaussianBlur(im[3:4],(61,1),0); im[:2]=top; SC_,X0,Y0=1.5,0,430
f=cv2.warpAffine(im,np.float32([[SC_,0,X0],[0,SC_,Y0]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); f=np.clip(f+(f-cv2.GaussianBlur(f,(0,0),2.2))*.45,0,255); f=np.clip((f-128)*1.05+134,0,255)
x_=np.arange(W,dtype=np.float32)[None]/W
g=ground("turban","r"); L=[(paper(PALE,1),0,3),(paper(np.float32([246,236,219]),2),1,5),(paper(PALE*.72+TEAL*.28,3),2,8),(g*.5+paper(TEAL,4)*.5,3,13)]
def edge_(y0,sl,amp,sd): return y0+sl*(x_-.5)+wob(5,sd,amp)+wob(16,sd+1,amp*.45)+wob(70,sd+2,4.5)+wob(300,sd+3,2.2)
for P_,k,sd in L:
    t_=edge_(434-8*k,-8,3.5,sd*10); b_=edge_(1254+19*k,14,4.5,sd*10+5); d=np.maximum(t_-yy,yy-b_); wt=8+6*np.abs(wob(40,sd+77,1))+2*wob(300,sd+78,1); b=d-wt
    a=np.clip(d+.5,0,1); m=np.clip(b+.5,0,1)[...,None]; sh=cv2.GaussianBlur(np.roll(a,(12,4),(0,1)),(0,0),15)*.6; f=f*(1-(sh*(1-a))[...,None])
    lit=1+.10*np.exp(-np.clip(b,0,None)/22)[...,None]; f=f*(1-a[...,None])+(P_*lit*m+WHITE*(1-m))*a[...,None]
f=f.astype(np.float32)
# her earlier years, pasted along the top of the wall
def pr(n,tn,b,r,s,fh=.44): x0,y0,x1,y1=b; w,h=x1-x0,y1-y0; a_,b_=poly(w,h,Q[s%3],500+s); a=still(n,tn,w,h,fh)*b_+WHITE*(1-b_); lay(f,a.astype(np.float32),a_,(x0+x1)/2,(y0+y1)/2,r,.4)
pr("turban","b",(-50,-70,360,212),-2.,1,.62); pr("asli","b",(700,-70,1130,190),1.8,3,.62); pr("opera","r",(335,-60,735,196),.7,4,.62)
pr("leyli","c",(-50,1742,372,1990),1.6,5,.55); pr("goldp","c",(706,1742,1130,1990),-1.6,6,.5); pr("teal","c",(345,1758,735,1990),-.6,7,.6)
# the name, printed on the wall
def text(s,z,y,c,x=540):
    global f
    F=FT(z); m=Image.new("L",(W,H)); b=F.getbbox(s); ImageDraw.Draw(m).text((x-(b[2]+b[0])/2,y-F.getbbox("x")[3]),s,font=F,fill=255); a=np.asarray(m,np.float32)[...,None]/255; s_=cv2.GaussianBlur(np.roll(a[...,0],(5,2),(0,1)),(0,0),6)[...,None]*.38; f=f*(1-s_*(1-a)); f=f*(1-a)+c*a
def wd(s,z): b=FT(z).getbbox(s); return b[2]-b[0]
z=400
while wd("Xanlarova",z)>930: z-=2
CREAM=np.float32([250,241,226]); f=f.astype(np.float32); z=158; text("Zeynəb",z,1460,CREAM,586); text("Xanlarova",z,1584,CREAM); f=f.astype(np.float32)
a,al=p4.sheet("Yubileyiniz mübarək!","C",760,104,77); lay(f,a,al,540,1638,-1.,.42)
from p4 import torn
a,b=torn(330,268,31,"tblr"); b=b[...,None]; lay(f,np.float32([246,236,219])*b+WHITE*(1-b),a,900,590,0,.5)
def flat(t,z,y,x): global f; F=FT(z); m=Image.new("L",(W,H)); q=F.getbbox(t); ImageDraw.Draw(m).text((x-(q[2]+q[0])/2,y-F.getbbox("x")[3]),t,font=F,fill=255); q=np.asarray(m,np.float32)[...,None]/255; f=(f*(1-q)+TEAL*q).astype(np.float32)
flat("90",192,630,902); flat("illik",70,700,902)
# the white logo in the middle of the wall (exact PNG, only ever scaled down)
l=Image.open("../../logos/individual/araz-radio_white.png").convert("RGBA"); lw=240; l=l.resize((lw,round(l.height*lw/l.width)),Image.LANCZOS); l=np.asarray(l,np.float32); x0,y0=540-lw//2,316-l.shape[0]//2
q=f[y0:y0+l.shape[0],x0:x0+lw]; q+=(l[...,:3]-q)*l[...,3:]/255
g=np.clip(f,0,255).astype(np.uint8)[...,::-1]; cv2.imwrite("work/sh/cover.png",g); cv2.imwrite("work/sh/c2.png",np.hstack([cv2.resize(g,(630,1120),interpolation=3),np.vstack([cv2.resize(g[240:1680],(630,840),interpolation=3),np.zeros((280,630,3),np.uint8)])]))
