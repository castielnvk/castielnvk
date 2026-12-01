import sys,math,numpy as np,cv2
sys.argv=['x','/dev/null']
src=open('render.py').read().split('# ---------- pipeline')[0]
exec(src)
from burst2 import make_headline,text_layer,fit,track_text,DARK,CRM_T,CRM_B,S as SS,jag_poly
from PIL import Image,ImageDraw,ImageFont
FB='fonts/fira-sans-condensed/package/900Black_Italic/FiraSansCondensed_900Black_Italic.ttf'
bg45=cv2.imread('bg45.png').astype(np.float32); bg75=cv2.imread('bg75.png').astype(np.float32)
def shifted(src,sh):
    fr=np.empty_like(src); fr[:H-sh]=src[sh:]; fr[H-sh:]=src[-1:]; return fr
def finish(fr,At_=At,Ab_=Ab):
    fr=fr*(1-At_)+MAROON*At_; fr=fr*(1-Ab_)+CREAM*Ab_
    m,a=badge(80); fr[BOT:]=fr[BOT:]*(1-a)+m*a
    fr=fr*(1-sh); fr=fr*(1-LOGO_A)+LOGO_RGB*LOGO_A
    return fr
def over(fr,rgba,x=0,y=0):  # rgba float RGB order
    if x<0: rgba=rgba[:,-x:]; x=0
    if y<0: rgba=rgba[-y:]; y=0
    rgba=rgba[:H-y,:W-x]
    h,w=rgba.shape[:2]; a=rgba[...,3:]/255.
    reg=fr[y:y+h,x:x+w]; reg[:]=reg*(1-a)+rgba[...,2::-1]*a
def pil_layer(w,h): return Image.new('RGBA',(w*SS,h*SS),(0,0,0,0))
def down(im): return np.array(im.resize((im.width//SS,im.height//SS),Image.LANCZOS)).astype(np.float32)
def text_block(lines,w,h,rot=0):
    """lines: (txt,maxw,size,fill_grad or None,dark,y) -> RGBA float"""
    im=pil_layer(w,h)
    for txt,maxw,size,fill,dk,y,stroke,ext in lines:
        f,s,tw=fit(txt,maxw,size)
        im.alpha_composite(text_layer(im.size,txt,f,-0.025*s*SS,w*SS/2-tw/2,y*SS,fill,stroke*SS,ext*SS,dark=dk))
    if rot: im=im.rotate(rot,resample=Image.BICUBIC)
    return down(im)
YEL=((255,214,90),(246,160,40)); ORGF=((255,150,80),(228,86,40))
out=[]
# ---- V1 original style
fr=finish(shifted(bg45,170))
hb,_=make_headline('Sükan arxasında','kişilər qadınlara qarşı','aqressivdir? Niyə?')
over(fr,hb,0,1225-380); out.append(fr)
# ---- V2 film poster: dark band with big NİYƏ?
fr=shifted(bg45,60)
gd=smooth((yy-1020)/200)[...,None]; gd=halftone(gd[...,0])[...,None]
fr=fr*(1-gd)+MAROON*gd
gb2=smooth((yy-1600)/90); gb2=np.where(yy>1690,1,gb2); Ab2=halftone(gb2)[...,None]
fr=finish(fr,At,Ab2)
tb=text_block([('SÜKAN ARXASINDA',700,64,ORGF,DARK,0,5,5),
               ('kişilər qadınlara qarşı',820,100,(CRM_T,CRM_B),DARK,62,7,8),
               ('aqressivdir?',820,120,(CRM_T,CRM_B),DARK,170,7,8)],1080,330)
over(fr,tb,0,1110)
ny=text_block([('NİYƏ?',760,230,YEL,DARK,0,10,14)],1080,300,rot=6)
over(fr,ny,0,1365)
out.append(fr)
# ---- V3 comic page with two panels
page=np.zeros((H,W,3),np.float32)+np.array([22,10,70],np.float32)  # dark maroon-red page BGR
hd=halftone(np.clip(1-(yy/1920),0,1)*0.5)[...,None]; page=page*(1-hd*0.5)+np.array([10,2,40])*hd*0.5
def panel(fr,crop,rect,rot):
    x0,y0,x1,y1=crop; X0,Y0,X1,Y1=rect
    c=cv2.resize(bg75[y0:y1,x0:x1],(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA)
    im=np.zeros((Y1-Y0+40,X1-X0+40,4),np.float32)
    im[...,:3]=(20,8,8); im[...,3]=0
    im[8:-8,8:-8,3]=255; im[8:-8,8:-8,:3]=(240,236,252)[::-1] if False else (252,236,240)
    im[20:-20,20:-20,:3]=c[...,::-1]; im[14:-14,14:20,:3]=(20,8,8);im[14:-14,-20:-14,:3]=(20,8,8);im[14:20,14:-14,:3]=(20,8,8);im[-20:-14,14:-14,:3]=(20,8,8)
    h,w=im.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),rot,1.0)
    big=cv2.warpAffine(im,M,(w,h))
    # shadow
    a=big[...,3:]/255.; shp=cv2.GaussianBlur(a,(0,0),8)[...,None] if a.ndim==3 else cv2.GaussianBlur(a,(0,0),8)
    reg=fr[Y0-20+16:Y0-20+16+h,X0-20+14:X0-20+14+w]; reg[:]=reg*(1-0.6*shp.reshape(h,w,1))
    over(fr,big,X0-20,Y0-20)
fr=page.copy()
panel(fr,(230,330,830,760),(50,330,780,850),-2.5)
panel(fr,(420,760,1080,1320),(300,880,1030,1500),2.0)
fr=finish(fr,At,Ab)
cap=pil_layer(720,200); cd=ImageDraw.Draw(cap)
cd.rectangle((8*SS,8*SS,712*SS,192*SS),fill=(255,210,80,255),outline=DARK,width=6*SS)
f=ImageFont.truetype(FB,62*SS)
cd.text((30*SS,22*SS),'Sükan arxasında kişilər',font=f,fill=DARK); cd.text((30*SS,102*SS),'qadınlara qarşı',font=f,fill=DARK)
cap=down(cap.rotate(-2.5,resample=Image.BICUBIC,expand=False)); over(fr,cap,40,300)
hb3,_=make_headline('','aqressivdir?','NİYƏ?',maxw=420,rot=-6)
over(fr,hb3,-170,1340-380)
out.append(fr)
# ---- V4 road sign
fr=finish(shifted(bg45,170))
board=pil_layer(940,430); bd=ImageDraw.Draw(board)
bd.rounded_rectangle((20*SS,26*SS,930*SS,424*SS),radius=36*SS,fill=DARK)
bd.rounded_rectangle((8*SS,8*SS,916*SS,406*SS),radius=36*SS,fill=(228,86,40,255),outline=DARK,width=7*SS)
bd.rounded_rectangle((26*SS,26*SS,898*SS,388*SS),radius=26*SS,outline=(255,236,204,255),width=7*SS)
for txt,maxw,size,y,fill in [('Sükan arxasında',760,104,40,(CRM_T,CRM_B)),('kişilər qadınlara qarşı',760,78,155,(CRM_T,CRM_B)),('aqressivdir? Niyə?',780,104,245,YEL)]:
    ff,s,tw=fit(txt,maxw,size)
    board.alpha_composite(text_layer(board.size,txt,ff,-0.025*s*SS,470*SS-tw/2,y*SS,fill,7*SS,7*SS))
board=down(board.rotate(-3,resample=Image.BICUBIC)); over(fr,board,70,1080)
sg=pil_layer(300,280); sd=ImageDraw.Draw(sg)
tri=[(150*SS,14*SS),(286*SS,256*SS),(14*SS,256*SS)]
sd.polygon([(x+8*SS,y+10*SS) for x,y in tri],fill=DARK)
sd.polygon(tri,fill=(200,40,30,255)); sd.line(tri+[tri[0]],fill=DARK,width=6*SS,joint='curve')
inner=[(150*SS,70*SS),(240*SS,226*SS),(60*SS,226*SS)]; sd.polygon(inner,fill=(255,240,214,255))
fq=ImageFont.truetype(FB,140*SS); b=fq.getbbox('?'); sd.text((150*SS-(b[0]+b[2])/2,170*SS-(b[1]+b[3])/2),'?',font=fq,fill=DARK)
sg=down(sg.rotate(8,resample=Image.BICUBIC)); over(fr,sg,790,840)
out.append(fr)
names=['1_orijinal_uslub','2_film_afisasi','3_komiks_sehifesi','4_yol_nisani']
for n,f in zip(names,out): cv2.imwrite(f'poster_{n}.jpg',np.clip(f,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
sheet=np.hstack([cv2.resize(np.clip(f,0,255).astype(np.uint8),(540,960),interpolation=cv2.INTER_AREA) for f in out])
for i,n in enumerate(['1','2','3','4']): cv2.putText(sheet,n,(i*540+470,940),0,2.2,(255,255,255),6)
cv2.imwrite('poster_variants.jpg',sheet,[cv2.IMWRITE_JPEG_QUALITY,90])
