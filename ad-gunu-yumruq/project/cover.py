"""1080x1920 Reel cover; everything important sits inside the centred 3:4 grid crop (y 240-1680)."""
import cv2,numpy as np,subprocess as sp,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920
def fr(t): return np.frombuffer(sp.run(["ffmpeg","-v","error","-ss",str(t),"-i","source_clip.mp4","-frames:v","1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout,np.uint8).reshape(1280,720,3)
def place(f,s,cx,top,Y=345):
    o=cv2.warpAffine(f,np.float32([[s,0,540-s*cx],[0,s,Y-s*top]]),(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(o,1.6,cv2.GaussianBlur(o,(0,0),2.6),-.6,0).astype(np.float32)
baby,iron=place(fr(3.3),2.02,356,356),place(fr(9.9),2.1,372,420)
iron=np.clip((iron/255)**.86*255*1.06,0,255)
# jagged golden crack as the seam
rng=np.random.default_rng(11); ys=np.r_[0,np.arange(60,1900,62)+rng.uniform(-18,18,30),H]; xs=540+rng.uniform(-19,19,len(ys)); seam=np.interp(np.arange(H),ys,xs)
X=np.arange(W)[None,:]; m=np.clip((X-seam[:,None])/2+.5,0,1)[...,None]; f=baby*(1-m)+iron*m
line=Image.new("L",(W,H)); d=ImageDraw.Draw(line); d.line(list(zip(xs,ys)),fill=255,width=7,joint="curve")
L=np.asarray(line,np.float32)[...,None]/255; L=L*np.clip((1130-np.arange(H))/130,0,1)[:,None,None]; g=lambda r:cv2.GaussianBlur(L,(0,0),r)[...,None]
f+=g(45)*np.array([255,150,40])*3.0+g(12)*np.array([255,170,60])*1.6; f=f*(1-L)+L*np.array([255,236,180])
y=np.arange(H)[:,None,None]; f*=1-.90*np.clip((y-960)/330,0,1)**1.2
im=Image.fromarray(f.clip(0,255).astype(np.uint8))
R=lambda z:ImageFont.truetype("fonts/PlayfairDisplay-normal-600.ttf",z); I=lambda z:ImageFont.truetype("fonts/PlayfairDisplay-italic-400.ttf",z)
def text(y,s,font,top,bot):
    M=Image.new("L",(W,H)); ImageDraw.Draw(M).text((540,y),s,font=font,fill=255,anchor="ms")
    sh=M.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.85)); im.paste((0,0,0),(0,0),sh)
    k=np.clip((np.arange(H)-(y-font.size*.75))/(font.size*.8),0,1)[:,None,None]; c=np.array(top)*(1-k)+np.array(bot)*k
    im.paste(Image.fromarray(np.broadcast_to(c,(H,W,3)).astype(np.uint8)),(0,0),M)
text(1212,"Bir gün həyata açılan",I(84),(255,248,232),(250,238,214)); text(1304,"yumruq zamanla",I(84),(255,248,232),(250,238,214))
text(1482,"tarix yazdı.",R(188),(255,218,138),(214,152,62))
logo=Image.open("../../logos/individual/araz-radio_white.png").convert("RGBA"); logo=logo.resize((200,80),Image.LANCZOS); im.paste(logo,(440,1556),logo)
im.save("../Bir_Gun_Yumruq_cover.jpg",quality=95,subsampling=0)
if len(sys.argv)>1:   # grid preview: full crop + real phone size
    c=im.crop((0,240,W,1680)); p=Image.new("RGB",(1080+400,1440),"white"); p.paste(c,(0,0)); p.paste(c.resize((360,480),Image.LANCZOS),(1100,0)); p.save(sys.argv[1])
