import sys,numpy as np,cv2,subprocess,json
h=sys.argv[1]; Y0=708
p=subprocess.run(['ffmpeg','-v','error','-ss','6','-t','34','-i',f'/workspace/castielnvk/src_dl8/{h}.mp4','-vf',f'fps=2,crop=1206:1206:0:{Y0}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
F=np.frombuffer(p,np.uint8).reshape(-1,1206,1206,3).astype(np.float32)
t=np.load('../w14/alpha_clean.npy').astype(np.float32); th,tw=t.shape; tt=t-cv2.GaussianBlur(t,(0,0),6)
g=F.mean(3); hp=np.stack([x-cv2.GaussianBlur(x,(0,0),6) for x in g[::2]]).mean(0)
r=cv2.matchTemplate(hp,tt,cv2.TM_CCOEFF_NORMED); locs=[]
for i in range(4):
    _,mx,_,(x,y)=cv2.minMaxLoc(r); locs.append((x,y)); print(h,round(mx,3),(x,y)); r[max(0,y-80):y+80,max(0,x-80):x+80]=-1
gm=(t>.02).astype(np.float32); pad=14; res=[]; Fs=F[::9]
for x0,y0 in locs:
    best=None; sub=Fs[:,max(0,y0-pad):y0+th+pad,x0-pad:x0+tw+pad]
    for dx in (-.25,0,.25):
        for dy in (-.25,0,.25):
            A=np.float32([[1,0,dx+pad],[0,1,dy+pad]]); sz=(sub.shape[2],sub.shape[1])
            a1=cv2.warpAffine(t,A,sz); m=cv2.warpAffine(gm,A,sz)>.3; w=(~m).astype(np.float32); den=cv2.GaussianBlur(w,(0,0),6)[...,None]+1e-6
            for k in np.arange(.65,1.16,.05):
                a=(a1*k)[None,...,None]; cl=(sub-255*a)/(1-a)
                e=float(np.mean([((c-cv2.GaussianBlur(c*w[...,None],(0,0),6)/den)[m]**2).mean() for c in cl]))
                if best is None or e<best[0]: best=(e,dx,dy,float(k))
    res.append((x0,y0)+best[1:]); print('  ',res[-1])
M=np.zeros((1206,1206),np.float32)
for x0,y0,dx,dy,k in res: M=np.maximum(M,cv2.warpAffine(t*k,np.float32([[1,0,x0+dx],[0,1,y0+dy]]),(1206,1206)))
mean=((F-255*M[None,...,None])/(1-M[None,...,None])).mean(0); hpm=mean-cv2.GaussianBlur(mean,(0,0),5); q=8
R=np.stack([hpm[y0-q:y0+th+q,x0-q:x0+tw+q] for x0,y0,*_ in res]); C=np.median(R,0)
g2=cv2.GaussianBlur(np.pad(cv2.dilate((t>.01).astype(np.uint8),np.ones((7,7))),q).astype(np.float32),(0,0),2)[...,None]
D=cv2.medianBlur((np.clip(C,-25,25)*g2).astype(np.float32),3); Df=np.zeros_like(mean)
for x0,y0,*_ in res: Df[y0-q:y0+th+q,x0-q:x0+tw+q]+=D
np.savez(f'{h}_wm.npz',M=M,D=Df); f=F[28]; cv2.imwrite(f'{h}_o.png',f)
