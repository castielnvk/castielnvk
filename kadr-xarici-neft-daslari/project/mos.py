import sys,os,json,numpy as np,cv2; sys.path.insert(0,'../sat'); os.chdir('../sat'); from fetch import get,win; os.chdir('../neft')
print(get(('sentinel-2-l2a','S2B_MSIL2A_20260723T072619_R049_T39TVE_20260723T094118',win(50.853,40.243,.075),1080,1920,('B04','B03','B02'),'950,6800','sat/nc.png')))
def rd(f):
    a=cv2.imread(f,-1).astype(np.float32); a=a[...,:3][...,::-1],(a[...,3:]/255 if a.shape[2]==4 else np.ones(a.shape[:2]+(1,),np.float32)); return a[0]/255,a[1]
T=[]
for j in range(2):
    r=[]
    for i in range(3):
        c,a=rd(f'sat/m{i}{j}_E.png'); 
        if i==0: d,b=rd(f'sat/m{i}{j}_F.png'); a=cv2.erode(a,np.ones((9,9)))[...,None]; c=c*a+d*(1-a)
        r.append(c)
    T.append(np.hstack(r))
M=np.vstack(T); np.save('sat/mos.npy',(M*65535).astype(np.uint16)); print(M.shape,[np.percentile(M[...,k],(2,50,98)).round(3) for k in range(3)])
c,_=rd('sat/nc.png'); print([np.percentile(c[...,k],(2,50,98,99.9)).round(3) for k in range(3)])
g=np.clip((c-np.array([.03,.045,.06]))*2.6,0,1)**.8; cv2.imwrite('qc/nc.jpg',(g[...,::-1]*255).astype(np.uint8))
