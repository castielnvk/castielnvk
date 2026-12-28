import render as R,numpy as np,cv2
from PIL import Image
f=R.bg("ruby",1.2); R.title(f,"90","P",860,540,640,9,mw=1000); R.fig(f,"port",960,540,1420,9,g=(255,170,130),boost=1.25,col=1.,fade=.3)
v=np.clip((R.YY[:,:1]-1180)/240,0,1)[...,None]*.6; f=f*(1-v)+np.float32((40,2,22))*v
R.title(f,"Zeynəb Xanlarova","P",134,540,1440,9,R.CR,mw=940); R.hair(f,540,1530,300,9); R.title(f,"Ad gününüz mübarək!","I",84,540,1596,9); R.paste(f,R.logo(210),540,305)
im=Image.fromarray(np.clip(f,0,255).astype(np.uint8)); im.save("../zeyneb-xanlarova-90_cover.png"); im.crop((0,240,1080,1680)).resize((540,720)).save("work/sh/cov34.png"); im.resize((405,720)).save("work/sh/cov.png")
