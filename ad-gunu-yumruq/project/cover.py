import cv2,numpy as np,subprocess as sp
from PIL import Image,ImageDraw,ImageFont,ImageFilter
def fr(t): return np.frombuffer(sp.run(["ffmpeg","-v","error","-ss",str(t),"-i","source_clip.mp4","-frames:v","1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout,np.uint8).reshape(1280,720,3)
def place(f,s,cx,top,X=540,Y=500):
    return cv2.warpAffine(f,np.float32([[s,0,X-s*cx],[0,s,Y-s*top]]),(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
baby=place(fr(3.0),1.5*340/345*1.0,366,365); iron=place(fr(9.9),1.5,360,420)
m=np.clip((np.arange(1080)-538)/4,0,1)[None,:,None]
f=(baby*(1-m)+iron*m)
y=np.arange(1920)[:,None,None]; f=f*(1-.82*np.clip((y-1000)/260,0,1))
im=Image.fromarray(f.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
d.rectangle((538,0,541,1090),fill=(246,200,112))
R=lambda z:ImageFont.truetype("fonts/PlayfairDisplay-normal-600.ttf",z); I=lambda z:ImageFont.truetype("fonts/PlayfairDisplay-italic-400.ttf",z)
d.text((540,1200),"Bir gün həyata açılan yumruq zamanla",font=I(56),fill=(255,246,228),anchor="ms")
d.text((540,1345),"tarix yazdı.",font=R(150),fill=(246,200,112),anchor="ms")
d.text((540,1440),"24 dekabr",font=R(44),fill=(255,246,228),anchor="ms")
L=Image.open("../../logos/individual/araz-radio_white.png").convert("RGBA"); L=L.resize((210,84),Image.LANCZOS); im.paste(L,(435,1500),L)
im.save("../Bir_Gun_Yumruq_cover.jpg",quality=94)
