"""Real scenes -> one look: surface reflectance, land tone matched, water (MNDWI) in one teal. Shapes are never altered."""
import numpy as np,glob,os,sys
from PIL import Image
import cv2
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1)
def refl(p,s2):
    v=cv2.imread(p)[...,::-1].astype(np.float32)/255; return v*.585 if s2 else v*.44-.0075
TG=np.array([.235,.200,.155],np.float32)
def load(tag,s2,parts):
    c=w=None
    for k in parts:
        a=refl(f'w/{tag}_{k}_c.png',s2); b=refl(f'w/{tag}_{k}_w.png',s2); bad=(cv2.imread(f'w/{tag}_{k}_c.png').max(2)<3)
        bad=cv2.dilate(bad.astype(np.uint8),np.ones((3,3)))>0
        if c is None: c,w,hole=a.copy(),b.copy(),bad
        else:
            u=hole&~bad
            if u.any() and (~hole&~bad).any(): m=~hole&~bad; a=a*(np.median(c[m],0)/np.maximum(np.median(a[m],0),1e-3))
            c[u]=a[u]; w[u]=b[u]; hole&=bad
    if hole.any() and hole.mean()<.25:
        r=cv2.inpaint((np.clip(c/.6,0,1)*255).astype(np.uint8),hole.astype(np.uint8),3,cv2.INPAINT_TELEA).astype(np.float32)/255*.6; c[hole]=r[hole]
        r=cv2.inpaint((np.clip(w/.6,0,1)*255).astype(np.uint8),hole.astype(np.uint8),3,cv2.INPAINT_TELEA).astype(np.float32)/255*.6; w[hole]=r[hole]
    return c,w
def grade(c,w,sharp,green=False,tg=TG,k=.75):
    swir,nir,gr=w[...,0],w[...,1],w[...,2]; wat=((gr-swir)/(np.abs(gr+swir)+1e-3)>.05)&(swir<.075)&(nir<.13); wat=cv2.morphologyEx(wat.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))
    land=wat==0; l0=c[land] if land.sum()>1000 else c.reshape(-1,3); md=np.median(l0[::7],0); c=c*(((tg/md)**k) if not green else np.float32((tg.mean()/md.mean())**k)*np.array([1.03,1,.95],np.float32))
    x=np.clip((c-.045)/.42,0,1.6); x=x**.80; x=x/(1+.35*x)*1.32; l=(x@np.array([.3,.59,.11],np.float32))[...,None]; x=l+(x-l)*1.18
    m=cv2.GaussianBlur(wat.astype(np.float32),(0,0),1.0)[...,None]; s=cv2.GaussianBlur(np.clip(c.mean(2),0,.12),(0,0),2.5); s=np.clip((s-.02)/.10,0,1)[...,None]
    x=x*(1-m)+m*(np.array([.020,.070,.098],np.float32)+s*np.array([.05,.13,.15],np.float32)); b=cv2.GaussianBlur(x,(0,0),sharp); x=x+(x-b)*.8*(1-m*.8)
    return np.clip(x,0,1),wat
def job(a):
    out,tag,s2,parts=a[:4]; c,w=load(tag,s2,parts); x,wat=grade(c,w,1.6 if not s2 else 1.3,tag[:3] in('sek','sus','lan','gan','fuz','agd')); cv2.imwrite(f'g/{out}.png',(x[...,::-1]*255+.5).astype(np.uint8)); return out,round(float(wat.mean()),3)
def jobs():
    J=[]
    for y in range(1988,2027):
        for W in('A','P'):
            s2=W=='P' and y>=2017
            f=sorted(glob.glob(f'w/{W}{y}_*_c.png'))
            if f: J.append((f'{W}{y}',f'{W}{y}',s2,range(len(f))))
    for k in('sum','gan','nax','min','lan','sek','agd','fuz','sus','bul','ags','sta'):
        for y in(1988,2020,2026):
            f=glob.glob(f'w/{k}{y}_*_c.png')
            if f: J.append((f'{k}{y}',f'{k}{y}',y>2000,range(len(f))))
    J+=[('B2026','B2026',True,range(2)),('agd2026b','agd2026b',True,range(1))]; return J
if __name__=='__main__':
    J=[j for j in jobs() if len(sys.argv)<2 or j[0].startswith(tuple(sys.argv[1:]))]
    with ProcessPoolExecutor(4) as e: R=list(e.map(job,J))
    print(len(R),' '.join(f'{a}:{b}' for a,b in R if a[0] in 'P'))
