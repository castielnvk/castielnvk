from render import *
b=[]
for s in SH:
    if s['sp']==0: continue
    c=CL[s['c']]; i0=int(s['src']*c.fps); i1=int((s['src']+(s['t1']-s['t0'])*s['sp'])*c.fps)+1; p=None; ds=[]
    for i in range(i0,i1+1):
        g=cv2.resize(cv2.cvtColor(c.get(i),cv2.COLOR_RGB2GRAY),(64,36),interpolation=cv2.INTER_AREA).astype(float)
        if p is not None: ds.append((np.abs(g-p).mean(),i/c.fps))
        p=g
    m=np.median([d for d,_ in ds]); k=[(round(d),round(t,2)) for d,t in ds if d>14 and d>4*m]
    if k: print(s['c'],s['src'],'->',round(i1/c.fps,2),'t',round(s['t0'],2),k)
print('scanned')
