import sys,math,os; os.chdir('../sat'); sys.path.insert(0,'.'); from fetch import get,win; os.chdir('../sq')
from concurrent.futures import ThreadPoolExecutor
import json,cv2,numpy as np
R='950,6800';C=('B04','B03','B02'); m=lambda la: math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2))); im=lambda y: math.degrees(2*math.atan(math.exp(math.radians(y)))-math.pi/2)
E='S2C_MSIL2A_20260916T072611_R049_T39%s_20260916T105811'
X=[49.40,49.73,50.06]; Y=[m(40.25),m(40.50),m(40.75)]; J=[]
for t in('TUE','TUF','TVE','TVF'):
    for i in range(2):
        for j in range(2):
            a,b=Y[j],Y[j+1]; J.append(('sentinel-2-l2a',E%t,f'{X[i]},{im(a)},{X[i+1]},{im(b)}',1400,round(1400*(b-a)/.33),C,R,f'sat/{t}{i}{j}.png'))
with ThreadPoolExecutor(8) as e: print([(r[0] if isinstance(r,tuple) else r)and r[1] for r in e.map(get,J)])
def rd(f):
    a=cv2.imread(f,-1)
    if a is None: return None
    a=a.astype(np.float32); return a[...,2::-1]/255,(a[...,3:]/255 if a.shape[2]==4 else np.ones(a.shape[:2]+(1,),np.float32))
rows=[]
for j in(1,0):
    r=[]
    for i in range(2):
        o=None
        for t in('TUE','TVE','TUF','TVF'):
            q=rd(f'sat/{t}{i}{j}.png')
            if q is None: print('missing',t,i,j); continue
            c,a=q; o=c*a if o is None else np.where(a>.5,np.where(o.sum(2,keepdims=True)>0,o,c),o)
        r.append(o)
    h=min(x.shape[0] for x in r); rows.append(np.hstack([x[:h] for x in r]))
M=np.vstack(rows); np.save('sat/mos.npy',(M*65535).astype(np.uint16)); print(M.shape,(M.sum(2)==0).mean())
cv2.imwrite('qc/sat.jpg',cv2.resize((np.clip((M-[.02,.035,.045])*2.5,0,1)**.8*255).astype(np.uint8)[...,::-1],None,fx=.4,fy=.4))
