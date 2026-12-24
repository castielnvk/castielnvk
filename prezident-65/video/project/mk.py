import sys,cv2,numpy as np
from sg import seg
from tl import *
for i in map(int,sys.argv[1:]):
    c=cv2.VideoCapture(f"z/{i:02d}.mkv");k=0
    lim=9999 if i==10 else N
    while k<lim:
        ok,f=c.read()
        if not ok:break
        cv2.imwrite(f"ms/{i:02d}_{k:03d}.png",(seg(cv2.resize(f,(540,750)))*255).astype(np.uint8));k+=1
