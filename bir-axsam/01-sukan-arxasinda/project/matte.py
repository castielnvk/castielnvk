import numpy as np,cv2
W=cv2.imread('logos_in/bir_axsam_overlay_flat.png').astype(np.float32)
d=np.load('tmpl.npz');T=d['top'][60].astype(np.float32)
x0,x1,y0,y1=50,280,120,300
Ow=W[y0:y1,x0:x1];Od=T[y0:y1,x0:x1]
bg=(Ow.min(2)>252).astype(np.uint8)
bg=cv2.erode(bg,np.ones((7,7),np.uint8)).astype(np.float32)
k=(61,61)
D=cv2.blur(Od*bg[...,None],k)/(cv2.blur(bg,k)[...,None]+1e-6)
Wb=np.full_like(Ow,255.)
a=1-((Ow-Od)/(Wb-D+1e-6)).mean(2)
a=np.clip(a,0,1)
C=(Ow-(1-a[...,None])*Wb)/np.maximum(a[...,None],1e-3)
C=np.clip(C,0,255)
a[a<0.03]=0
out=np.dstack([C,a*255]).astype(np.uint8)
full=np.zeros((1920,1080,4),np.uint8);full[y0:y1,x0:x1]=out
cv2.imwrite('bir_axsam_rgba_full.png',full)
# check: composite on dark and on white vs originals
cd=(C*a[...,None]+D*(1-a[...,None]));cw=(C*a[...,None]+255*(1-a[...,None]))
print('err dark',np.abs(cd-Od).mean(),'err white',np.abs(cw-Ow).mean())
chk=np.vstack([np.hstack([Od,cd]),np.hstack([Ow,cw]),np.hstack([C*a[...,None]+np.array([60,200,60])*(1-a[...,None])]*2)])
cv2.imwrite('matte_chk.png',cv2.resize(chk.astype(np.uint8),None,fx=2,fy=2))
