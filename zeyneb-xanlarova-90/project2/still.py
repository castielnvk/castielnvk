import numpy as np,cv2,restore as R,settype as T
from PIL import Image
def base(n,i):
    c=cv2.VideoCapture(f"work/c9/{n}.mp4"); c.set(1,i); f=c.read()[1][...,::-1].astype(np.float32); r=R.restore(f); return R.grade(r,R.balance(r))
GR=np.random.default_rng(1).normal(0,4.5,(1920,1080,1)).astype(np.float32); GR=cv2.GaussianBlur(GR,(0,0),.8)[...,None]*1.7
o=[]
def S(n,i,*L):
    f=base(n,i); T.floor(f); f+=GR; [T.put(f,*a[:-1],**a[-1]) for a in L]; T.mark(f); o.append(f)
k=dict(tr=18); z={}
S("close",12,("Zeynəb","I",300,540,1460,z),("28 DEKABR","s",32,540,1640,k))
S("hat",10,("ən cəsarətli","I",186,540,1500,z),("GEYİMLƏR","s",32,540,1595,k))
S("mic",20,("50°","L",430,560,1490,z),("YƏMƏN","s",32,540,1595,k))
S("seventy",30,("rəqs edən","I",196,540,1370,z),("ilk ifaçı","I",196,540,1580,z))
S("stairs",10,("Sənə qurban","I",166,540,1500,z),("FRANSA","s",32,540,1595,k))
S("mirror",20,("90","L",470,540,1440,z),("Zeynəb Xanlarova","I",112,540,1590,z))
o=[x.clip(0,255).astype(np.uint8) for x in o]; [Image.fromarray(x).save(f"work/sh/P{i}.png") for i,x in enumerate(o)]
Image.fromarray(np.hstack([cv2.resize(x,(540,960),interpolation=cv2.INTER_AREA) for x in o])).resize((2000,593)).save("../uslub-kadrlari.png")
Image.fromarray(np.vstack([np.hstack([cv2.resize(x,(640,1138),interpolation=cv2.INTER_AREA) for x in o[k:k+3]]) for k in(0,3)])).save("../uslub-kadrlari.png")
