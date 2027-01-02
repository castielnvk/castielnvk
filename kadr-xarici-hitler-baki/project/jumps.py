import cv2,numpy as np,sys
from render import SH,CUTS,WHITE,HITS as SHOTS
B=[x for s in SH for x in (s['t0'],s['t1'])]+CUTS+[w[0] for w in WHITE]+SHOTS
c=cv2.VideoCapture(sys.argv[1]);p=None;i=0
while 1:
    k,x=c.read()
    if not k: break
    g=cv2.resize(x[330:1150],(54,41),interpolation=cv2.INTER_AREA).astype(float).mean(2)
    if p is not None and abs(g-p).mean()>7 and min(abs(i/24-b) for b in B)>.13: print(f'{i/24:.2f}',round(abs(g-p).mean(),1))
    p=g;i+=1
