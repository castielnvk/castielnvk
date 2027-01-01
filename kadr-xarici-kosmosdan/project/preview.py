"""Two before/after stills from real Landsat 5 (30 m) and Sentinel-2 (10 m) scenes; same map window, colours matched on land only."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from concurrent.futures import ThreadPoolExecutor
from crop import get
K='/tmp/claude-0/s/270487048275/scratchpad/king/fonts/package/500Medium/CormorantGaramond_500Medium.ttf'; IN='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
W,H=1080,956; LS=('red','green','blue'); SS=('B04','B03','B02')
V={'baki':('49.775,40.285,49.965,40.4132',('1988','LT05_L2SP_166032_19881011_02_T1'),'S2C_MSIL2A_20260916T072611_R049_T39TUE_20260916T105811','BAKI'),
   'pir':('50.262,40.392,50.418,40.4972',('1996','LT05_L2SP_166032_19960627_02_T1'),'S2C_MSIL2A_20260916T072611_R049_T39TVE_20260916T105811','PİRALLAHI')}
J=[]
for n,(bb,(y,i),s,_) in V.items(): J+=[('landsat-c2-l2',i,bb,W,H,LS,'7000,19000',f'{n}_old.png'),('sentinel-2-l2a',s,bb,W,H,SS,'900,5200',f'{n}_new.png')]
with ThreadPoolExecutor(4) as e:
    for r in e.map(get,J): print(*r)
print(*get(('sentinel-2-l2a','S2C_MSIL2A_20260916T072611_R049_T39TVE_20260916T105811',V['baki'][0],W,H,SS,'900,5200','baki_e.png')))
_a=np.asarray(Image.open('baki_new.png').convert('RGB')).copy(); _b=np.asarray(Image.open('baki_e.png').convert('RGB')); _h=np.asarray(Image.fromarray((_a.max(2)<4).astype(np.uint8)*255).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MaxFilter(7)))>0
_a[_h]=_b[_h]; Image.fromarray(_a).save('baki_new.png')
def grade(p):
    a=np.asarray(Image.open(p).convert('RGB'),np.float32)/255; l=a.mean(2); land=(a[...,0]>a[...,2]*1.02)&(l>.12)
    m=np.array([np.percentile(a[...,c][land],60) for c in range(3)]); a=a*(np.array([.50,.445,.37])/m); l=a@np.array([.3,.59,.11]); a=l[...,None]+(a-l[...,None])*.9
    sea=~land; w=np.asarray(Image.fromarray((sea*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)),np.float32)[...,None]/255
    s=l[...,None]*np.array([.42,.78,.92])+np.array([.006,.03,.05]); a=a*(1-w*.75)+s*w*.75; a=np.clip(a,0,1.3); a=a/(1+.18*a)*1.1
    return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2,70,2))
for n,(bb,(y,i),s,name) in V.items():
    im=Image.new('RGB',(1080,1920)); im.paste(grade(f'{n}_old.png'),(0,0)); im.paste(grade(f'{n}_new.png'),(0,964))
    sh=Image.new('L',im.size); t=Image.new('L',im.size); d=ImageDraw.Draw(t); f=ImageFont.truetype(K,170); g=ImageFont.truetype(IN,26)
    for yy,b in ((y,900),('2026',1680)): d.text((60,b),yy,font=f,fill=255,anchor='ls')
    d.text((1020,70),' '.join(name),font=g,fill=255,anchor='rs')
    sh=t.filter(ImageFilter.GaussianBlur(16)).point(lambda q:min(255,int(q*1.5))); im.paste((0,0,0),(0,0),sh); im.paste((244,238,226),(0,0),t); im.save(f'Baki_kosmosdan_numune_{n}.jpg',quality=95)
a=Image.new('RGB',(1640,1440))
for k,n in enumerate(V): a.paste(Image.open(f'Baki_kosmosdan_numune_{n}.jpg').resize((810,1440)),(k*830,0))
a.save('pv.jpg',quality=92)
