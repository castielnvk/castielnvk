"""Cover: the couple cut out of two photos ($VLOG/cut/*.png, rembg), expectation vs reality"""
from engine import *
C=f'{B}/cut/'; P='/root/.claude/uploads/2faea4ff-dda2-5fa1-adc6-d5f3847da593/'
from PIL import ImageOps
def poly(a,pts,v):
    m=np.zeros(a.shape,np.uint8); cv2.fillPoly(m,[(np.array(pts)*1.008).astype(np.int32)],255,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),1.2)
    return np.maximum(a,m) if v else np.minimum(a,255-m)
def cut(mask,photo,adds,subs):
    rgb=np.array(ImageOps.exif_transpose(Image.open(P+photo)).convert('RGB')); a=np.array(Image.open(C+mask))[...,3]; a=np.where(a>110,a,0).astype(np.uint8)
    for p in subs: a=poly(a,p,0)
    n,l,st,_=cv2.connectedComponentsWithStats((a>0).astype(np.uint8)); a=np.where(l==1+np.argmax(st[1:,4]),a,0).astype(np.uint8)
    for p in adds: a=poly(a,p,1)
    return np.dstack([rgb,a])
def sticker(s,sc,w=11):
    s=cv2.resize(s,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); s=cv2.copyMakeBorder(s,40,0,40,40,cv2.BORDER_CONSTANT,value=(0,0,0,0)); a=s[...,3]
    o=cv2.GaussianBlur(cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*w+1,)*2)),(0,0),1.2); q=a[...,None]/255.
    return np.dstack([(s[...,:3]*q+255*(1-q)).astype(np.uint8),o])
def shadow(s): g=cv2.GaussianBlur(s[...,3],(0,0),22); return np.dstack([np.zeros_like(s[...,:3]),(g*.6).astype(np.uint8)])
A=cut('birefnet-portrait_0.png','7ad2c8ec-image.jpg',[[(1088,905),(1138,905),(1122,1210),(1106,2000),(1055,2000),(1075,1210)],[(1085,850),(1120,808),(1150,850),(1145,912),(1088,912)]],[])
R=cut('isnet-general-use_1.png','ea06472d-image.jpg',[[(1138,503),(1163,605),(1225,600),(1190,685),(1200,782),(1158,752),(1140,745),(1105,815),(1102,710),(1057,635),(1115,625)],[(1148,792),(1170,790),(1189,850),(1190,880),(1131,880),(1134,838)]],[[(300,990),(368,990),(362,1120),(345,1220),(326,1352),(300,1352)]])
if __name__=='__main__':
    ice=next(frames('IMG_9178',.2,.04,freeze=True)); ice=grade(zoom(ice,1.3,.5,.5,dy=-250),'bright')
    red=next(frames('IMG_9213',3.3,.04,freeze=True)); red=grade(zoom(red,1.25,.6,.5),'party'); red=cv2.GaussianBlur(red,(0,0),5); red=(red*.8).astype(np.uint8)
    # Instagram's 3:4 profile grid shows only y 240-1680: all text stays inside 290-1640
    m=(yy>1060-xx*160/W)[...,None]; fr=np.where(m,red,ice).astype(np.uint8)
    top=(fr*np.linspace(.72,1.0,H)[:,None,None]).astype(np.uint8); fr=top.copy()
    blit(fr,text('ŞAHDAĞ','play',180,'white',tr=12),540,385)
    a=sticker(A,.9); ly=fr.copy(); x,y=600,1122; blit(ly,shadow(a),x+8,y+14); blit(ly,a,x,y)
    fr=np.where(m,fr,ly).astype(np.uint8); cv2.line(fr,(0,1060),(W,900),(255,255,255),12,cv2.LINE_AA)
    b=sticker(R,.98); x,y=520,1523; blit(fr,shadow(b),x+8,y+14); blit(fr,b,x,y)
    g=np.ones((H,1,1),np.float32); g[1500:,0,0]=np.linspace(1,.45,H-1500); fr=(fr*g).astype(np.uint8)
    blit(fr,text('GÖZLƏNTİ','anton',100,'white',stroke=8),225,885,1,5)
    blit(fr,text('REALLIQ','anton',165,'#F6C453',stroke=10),540,1475,1,4)
    blit(fr,text('yeni il vlogu 2027','playi',60,'white'),540,1600)
    Image.fromarray(fr).save('../Sahdag_Vlog_2027_cover.jpg',quality=94,subsampling=0)
