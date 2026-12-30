import cv2, numpy as np, time
from pymatting import estimate_alpha_cf, estimate_foreground_ml
from rembg import remove,new_session
from PIL import Image
im=cv2.imread('/root/.claude/uploads/ec5f275d-da94-50ad-a0ee-043af89095f8/0d72567a-image.jpg')
a=cv2.imread('cut.png',-1)[...,3];g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
bh=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,np.ones((27,27),np.uint8))
n,l,st,ce=cv2.connectedComponentsWithStats((bh>45).astype(np.uint8))
core=cv2.erode((a>245).astype(np.uint8),np.ones((13,13)))
pts=[tuple(ce[i]) for i in range(1,n) if 7<=st[i][2]<=26 and 7<=st[i][3]<=26 and st[i][4]>.5*st[i][2]*st[i][3] and core[l==i].mean()<.2]
seed=len(pts)
def ok(x,y):
    x,y=int(round(x)),int(round(y))
    if not(20<x<g.shape[1]-20 and 20<y<g.shape[0]-20) or core[y,x]: return None
    best=None
    for dy in range(-4,5):
        for dx in range(-4,5):
            c=g[y+dy-5:y+dy+6,x+dx-5:x+dx+6].mean()
            if best is None or c<best[0]: best=(c,x+dx,y+dy)
    c,X,Y=best;w=g[Y-15:Y+16,X-15:X+16]
    return (X,Y) if c<125 and (w>150).mean()>.22 else None
q=list(pts);P=np.array(pts)
while q:
    x,y=q.pop()
    d=P-np.array([x,y])
    for ux,uy in((1,0),(-1,0),(0,1),(0,-1)):
        opp=d[(np.abs(d@np.array([-ux,-uy])-30)<6)&(np.abs(d@np.array([uy,ux]))<5)]
        if not len(opp): continue
        nx,ny=x-opp[0][0],y-opp[0][1]
        if np.min(np.hypot(*(P-np.array([nx,ny])).T))<9: continue
        r=ok(nx,ny)
        if r: P=np.vstack([P,r]);q.append(r)
print('dots',seed,'->',len(P))
np.save('dots.npy',P)
m=np.zeros_like(g)
for x,y in P: cv2.rectangle(m,(int(x)-10,int(y)-10),(int(x)+10,int(y)+10),255,-1)
W=((g>165)&(a<8)&(m==0)).astype(np.float32)          # təmiz divar
den=cv2.GaussianBlur(W,(0,0),30)[...,None]+1e-4
wall=cv2.GaussianBlur(im.astype(np.float32)*W[...,None],(0,0),30)/den
k=(m>0).astype(np.float32)*np.clip((225-a.astype(np.float32))/40,0,1)
k=cv2.GaussianBlur(k,(0,0),1.0)[...,None]
nd=(im*(1-k)+wall*k).clip(0,255).astype(np.uint8);cv2.imwrite('nodots.png',nd)
rgb=cv2.cvtColor(nd,cv2.COLOR_BGR2RGB);c=a.copy()
t=time.time();y1=1500;R=rgb[700:y1,340:1400]/255.;A=c[700:y1,340:1400]
E=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
fg=cv2.erode((A>240).astype(np.uint8),E(15));bg=1-cv2.dilate((A>20).astype(np.uint8),E(41))
tri=np.full(A.shape,.5);tri[fg>0]=1;tri[bg>0]=0
al=estimate_alpha_cf(R,tri);al=np.clip((al-.10)/.82,0,1)
nn,ll,ss,_=cv2.connectedComponentsWithStats((al>.12).astype(np.uint8));big=1+np.argmax(ss[1:,4]);al=al*cv2.dilate((ll==big).astype(np.uint8),E(3))
full=c/255.;full[700:y1,340:1400]=np.where(np.arange(700,y1)[:,None]<1190,al,al*np.clip((1260-np.arange(700,y1)[:,None])/70,0,1)+A/255.*np.clip((np.arange(700,y1)[:,None]-1190)/70,0,1))
F=estimate_foreground_ml(rgb/255.,full)
Image.fromarray((np.dstack([F,full])*255).clip(0,255).astype(np.uint8),'RGBA').save('fine.png');print('matte',time.time()-t)
o=Image.open('fine.png');b=Image.new('RGBA',o.size,(141,176,152,255));b.alpha_composite(o);b=b.convert('RGB')
z=Image.new('RGB',(1400,700));z.paste(Image.fromarray(rgb).crop((620,730,1320,1430)),(0,0));z.paste(b.crop((620,730,1320,1430)),(700,0));z.save('cmp.png')
b.crop((340,1250,1320,2150)).save('low.png')
