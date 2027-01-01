import sys,os; os.chdir('../sat'); sys.path.insert(0,'.'); from fetch import get,win; os.chdir('../sq')
import cv2,numpy as np
o=None
for t in('TUE','TUF','TVE','TVF'):
    f=f'sat/n_{t}.png'; print(get(('sentinel-2-l2a',f'S2C_MSIL2A_20260916T072611_R049_T39{t}_20260916T105811',win(49.635,40.590,.125),1080,1920,('B04','B03','B02'),'950,6800',f))[1],end=' ')
    a=cv2.imread(f,-1)
    if a is None: continue
    c=a[...,2::-1].astype(np.float32); o=c if o is None else np.where(o.sum(2,keepdims=True)>0,o,c)
cv2.imwrite('sat/near.png',o[...,::-1].astype(np.uint8)); print((o.sum(2)==0).mean())
