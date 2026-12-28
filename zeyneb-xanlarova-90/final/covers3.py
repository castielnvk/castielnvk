"""covers in the language of the film: torn prints, teal and cream strips.  Everything sits in the 3:4 grid crop (y 240-1680)"""
from reel import *
from PIL import Image,ImageDraw
from p4 import torn
WHITE=np.float32([253,249,241]); TEAL=np.float32([9,93,106]); CREAM=np.float32([246,236,219])
def full(t,x0,y0,x1,y1): return p4.frames(p4.PH,t,1,"scale=720:720")[0][y0:y1,x0:x1].astype(np.float32)
CR=full(196,60,0,530,712); AS=full(180.5,190,0,720,560)      # clean parts of the two portraits, tiara and veil included
def tn(a,k): return p4.tone(a,k)
def put(f,src,k,b,r,s,fx=.5,fy=.5,z=1.,sh=.42):
    """torn print of any picture; fx,fy the point of the picture that sits in the middle, z zoom above 'cover'"""
    x0,y0,x1,y1=b; w,h=x1-x0,y1-y0; H_,W_=src.shape[:2]; q=max(w/W_,h/H_)*z; cw,ch=w/q,h/q; X=np.clip(fx*W_-cw/2,0,W_-cw); Y=np.clip(fy*H_-ch/2,0,H_-ch)
    im=cv2.warpAffine(src,np.float32([[q,0,-X*q],[0,q,-Y*q]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); im=np.clip(im+(im-cv2.GaussianBlur(im,(0,0),2))*.4,0,255); a_,b_=poly(w,h,Q[s%3],600+s); lay(f,(tn(im,k)*b_+WHITE*(1-b_)).astype(np.float32),a_,(x0+x1)/2,(y0+y1)/2,r,sh)
def pr(f,n,k,b,r,s): im=p4.raw(n)[0].astype(np.float32); x,y,q=p4.face(im); h,w=im.shape[:2]; bw,bh=b[2]-b[0],b[3]-b[1]; z=max(1.,(.5*bh/q)/max(bw/w,bh/h)); put(f,im,k,b,r,s,x/w,y/h+.02,z,.36)
def flat(f,t,F_,z,x,y,c):
    F=FT(z); m=Image.new("L",(W,H)); q=F.getbbox(t); ImageDraw.Draw(m).text((x-(q[2]+q[0])/2,y-F.getbbox("x")[3]),t,font=F,fill=255); a=np.asarray(m,np.float32)[...,None]/255; f+=(np.float32(c)-f)*a
def strip(f,t,g,b,r,s): x0,y0,x1,y1=b; a,al=p4.sheet(t,g,x1-x0,y1-y0,s); lay(f,a,al,(x0+x1)/2,(y0+y1)/2,r,.42)
def tag(f,b,g,sd,*tx):
    """torn strip with hand-placed lines: (text, size, x, baseline)"""
    x0,y0,x1,y1=b; w,h=x1-x0,y1-y0; a,m=torn(w,h,sd,"tblr"); m=m[...,None]; c=CREAM if g=="C" else TEAL; r=np.random.default_rng(sd); p=c+cv2.resize(cv2.GaussianBlur(r.normal(0,1,(h//5+1,w//5+1)).astype(np.float32),(0,0),3),(w,h))[...,None]*9
    lay(f,(p*m+WHITE*(1-m)).astype(np.float32),a,(x0+x1)/2,(y0+y1)/2,0,.42); [flat(f,t,"",z,x,y,TEAL if g=="C" else CREAM) for t,z,x,y in tx]
name=lambda f,b,g,sd,z,y,lh: tag(f,b,g,sd,("Zeynəb",z,586,y),("Xanlarova",z,540,y+lh))
GRT="Doğum gününüz mübarək!"
def logo(f,y=318):
    w,h=330,150; a,b=torn(w,h,9,"tblr"); b=b[...,None]; im=TEAL*b+WHITE*(1-b); l=Image.open("../../logos/individual/araz-radio_white.png").convert("RGBA"); l=np.asarray(l.resize((224,round(l.height*224/l.width)),Image.LANCZOS),np.float32); q=im[(h-l.shape[0])//2:][:l.shape[0],(w-224)//2:][:,:224]; q+=(l[...,:3]-q)*l[...,3:]/255; lay(f,im.astype(np.float32),a,540,y,0,.36)
def cutout(f,mask,c,sd,sh=.5):
    """any shape cut from paper by hand: ragged edge, white core showing"""
    r=np.random.default_rng(sd); n=lambda s,a: a*cv2.resize(cv2.GaussianBlur(r.normal(0,1,(H//s+2,W//s+2)).astype(np.float32),(0,0),1),(W,H),interpolation=cv2.INTER_CUBIC)*2.2
    d=cv2.distanceTransform(mask,cv2.DIST_L2,5)-cv2.distanceTransform(255-mask,cv2.DIST_L2,5)+n(26,4.)+n(9,2.6)+n(3,1.1); a=np.clip(d+.5,0,1); b=np.clip(d-9-np.abs(n(14,4.))+.5,0,1)[...,None]
    s=cv2.GaussianBlur(np.roll(a,(16,5),(0,1)),(0,0),15)*sh; f*=1-(s*(1-a))[...,None]; p=c+cv2.resize(cv2.GaussianBlur(r.normal(0,1,(H//5,W//5)).astype(np.float32),(0,0),3),(W,H))[...,None]*8; f+=((p*b+WHITE*(1-b))-f)*a[...,None]
def save(f,i): f=f+GR[...,None]; cv2.imwrite(f"work/cv/v{i}.png",f.clip(0,255).astype(np.uint8)[...,::-1])
def nine(cx,cy,s,c0x):
    m=np.zeros((H,W),np.uint8); E=lambda x,y,a,b,v: cv2.ellipse(m,(int(x),int(y)),(int(a),int(b)),0,0,360,v,-1,cv2.LINE_AA)
    # tail of the nine, then both rings
    t=np.linspace(0,1,60)[:,None]; A=np.float32([[cx+240*s,cy+10*s],[cx+240*s,cy+300*s],[cx+110*s,cy+460*s],[cx-68*s,cy+482*s]]); o=(1-t)**3*A[0]+3*(1-t)**2*t*A[1]+3*(1-t)*t*t*A[2]+t**3*A[3]; B=np.float32([[cx-92*s,cy+402*s],[cx+20*s,cy+372*s],[cx+85*s,cy+310*s],[cx+100*s,cy+200*s]]); i=(1-t)**3*B[0]+3*(1-t)**2*t*B[1]+3*(1-t)*t*t*B[2]+t**3*B[3]
    cv2.fillPoly(m,[np.int32(np.vstack([o,i,[[cx,cy]]]))],255,cv2.LINE_AA); E(cx,cy,240*s,262*s,255); E(c0x,cy+112*s,240*s,374*s,255); E(cx,cy,166*s,190*s,0); E(c0x,cy+112*s,166*s,304*s,0); return m
def foot(f): pr(f,"leyli","c",(-70,1700,400,2010),1.4,5); pr(f,"beige","r",(330,1715,760,2010),-.6,8); pr(f,"naz","b",(690,1700,1150,2010),-1.4,6)
def v1():
    f=ground("turban","r").copy(); foot(f); pr(f,"crown","c",(-60,-60,380,170),1.4,21); pr(f,"asli","b",(330,-70,760,165),-.8,22); pr(f,"opera","r",(700,-60,1150,170),-1.4,23); pr(f,"leyli","r",(-70,192,400,500),-1.6,1); pr(f,"goldp","c",(690,192,1150,500),1.6,2)
    put(f,p4.raw("turban")[0].astype(np.float32),"b",(96,440,470,870),0,8,.42,.45,1.02); put(f,p4.raw("teal")[0].astype(np.float32),"c",(590,440,980,1110),0,9,.35,.5,1.0)
    cutout(f,nine(282,655,1.,790),CREAM,5); flat(f,"il","",130,486,1128,CREAM)
    tag(f,(64,1494,1016,1650),"R",12,(GRT,62,540,1590)); name(f,(44,1178,1036,1522),"C",11,164,1336,142); logo(f); save(f,1)
def v2():
    f=ground("crown","r").copy(); foot(f); pr(f,"turban","b",(-60,60,420,600),-1.8,1); pr(f,"goldp","c",(680,130,1150,630),1.6,2); pr(f,"asli","r",(-90,640,330,1120),1.4,3); pr(f,"opera","b",(760,640,1160,1120),-1.6,4)
    put(f,CR,"c",(215,350,865,1210),-1.,7,1.,.44,1.14); tag(f,(400,1452,1050,1650),"R",12,("Doğum gününüz",62,738,1542),("mübarək!",62,738,1608)); name(f,(44,1140,1036,1474),"C",11,160,1294,138); tag(f,(24,1440,424,1662),"C",14,("90 il",150,224,1598)); logo(f,312); save(f,2)
def v3():
    f=ground("opera","p").copy(); foot(f); pr(f,"teal","c",(-60,60,400,560),-1.8,1); pr(f,"opera","r",(690,60,1150,560),1.6,2)
    put(f,AS,"b",(120,336,960,1130),1.,7,.5,.5,1.); tag(f,(110,1540,970,1668),"C",23,(GRT,56,540,1620)); name(f,(36,1236,1044,1562),"R",22,156,1384,136); tag(f,(300,1050,780,1262),"C",21,("90 il",170,540,1208)); logo(f,306); save(f,3)
if __name__=="__main__": globals()[sys.argv[1]]()
