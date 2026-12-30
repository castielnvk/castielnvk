import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,label
im=np.array(Image.open('fine.png')).astype(float);al=im[...,3];H,W=al.shape
Y,X=np.mgrid[:H,:W];E=np.zeros((H,W))
for x,y,r in [(808,791,10),(822,776,10),(695,1031,11),(702,990,8),(694,1120,10),(1046,825,10),(1158,1061,9)]: E[(X-x)**2+(Y-y)**2<r*r]=1
for a,b,c,d in [(1092,892,1122,910),(1112,924,1142,942),(1139,951,1168,969)]: E[b:d,a:c]=1
rg=im[...,0]-im[...,1]
E[(X>1210)&(Y>1160)&(Y<1310)&(gaussian_filter(rg,2)<38)]=1    # sağdakı qarışıq buruq
al*=1-np.clip(gaussian_filter(E,1.6)*1.3,0,1)
mn=im[...,:3].min(-1)
for a,b,c,d in [(738,1075,771,1224),(1118,1065,1210,1135),(1133,1200,1180,1232),(655,1210,705,1238),(712,1060,738,1092),(615,1225,655,1262),(1190,1215,1225,1275)]:
    s=np.s_[b:d,a:c];k=np.clip((mn[s]-45)/60,0,1);al[s]*=1-k;im[s][...,:3]*=(1-.6*k)[...,None]
l,n=label(al>40);keep=l==1+np.argmax(np.bincount(l.ravel())[1:]);al*=np.clip(gaussian_filter(keep.astype(float),1.5)*2,0,1)
im[...,3]=al;im[...,:3]=255*(im[...,:3]/255)**.86
o=Image.fromarray(im.clip(0,255).astype(np.uint8),'RGBA');o.save('final.png')
b=Image.new('RGBA',o.size,(141,176,152,255));b.alpha_composite(o);b.convert('RGB').crop((620,730,1320,1430)).resize((1050,1050)).save('cmp.png')
