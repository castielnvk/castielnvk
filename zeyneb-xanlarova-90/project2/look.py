import sys,time,cv2,numpy as np; import restore as R; from PIL import Image
import torch; torch.set_num_threads(4); out=[]
for q in sys.argv[2:]:
    n,i=q.split(":"); c=cv2.VideoCapture(f"work/c9/{n}.mp4"); c.set(1,int(i)); f=c.read()[1][...,::-1].astype(np.float32); t=time.time(); r=R.restore(f); dt=time.time()-t; g=R.grade(r,R.balance(r)); np.save(f"work/sr/{n}.npy",g.astype(np.uint8)); print(n,round(dt,2)); out.append(np.vstack([cv2.resize(a,(400,711),interpolation=cv2.INTER_AREA) for a in (f,g)]))
Image.fromarray(np.hstack(out).clip(0,255).astype(np.uint8)).save(f"work/sh/{sys.argv[1]}.png")
