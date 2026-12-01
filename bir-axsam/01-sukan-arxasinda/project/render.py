import numpy as np,cv2,subprocess,math,sys
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,DUR=1080,1920,25,10.0
NF=int(FPS*DUR)
G='/root/.claude/uploads/eb31f317-2567-5b2e-8e7f-2731aa23448e/aea70695-gemini_generated_video_68C57817.mp4'
FD='fonts/package/'
F_XB='fonts/n/package/900Black_Italic/Nunito_900Black_Italic.ttf'
F_BL='fonts/n/package/900Black_Italic/Nunito_900Black_Italic.ttf'
MAROON=np.array([5,1,38],np.float32)      # BGR
CREAM=np.array([153,209,248],np.float32)
SHIFT=int(sys.argv[2]) if len(sys.argv)>2 else 170
OUT=sys.argv[1] if len(sys.argv)>1 else 'video.mp4'

# ---------- gradients with halftone ----------
def smooth(x): x=np.clip(x,0,1); return x*x*(3-2*x)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def halftone(g,cell=10.0):
    u=(xx+yy)/math.sqrt(2)/cell; v=(xx-yy)/math.sqrt(2)/cell
    du=(u-np.round(u)); dv=(v-np.round(v)); d=np.sqrt(du*du+dv*dv)
    r=np.sqrt(np.clip(g,0,1))*0.72
    dot=np.clip((r-d)*cell/1.2+0.5,0,1)
    return np.clip(0.45*g+0.55*dot,0,1)
gt=1-smooth((yy-250)/260); gt=np.where(yy<250,1,gt)
gb=smooth((yy-1440)/250); gb=np.where(yy>1690,1,gb)
At=halftone(gt)[...,None]; Ab=halftone(gb)[...,None]

# ---------- template (clock badge) ----------
d=np.load('tmpl.npz'); BOT=1540
bot=d['bot'].astype(np.float32); botd=d['botd'].astype(np.float32)
def badge(n):
    n=min(n,80)
    m=bot[n]; dev=botd[n]
    agree=np.clip((24-dev)/10,0,1)
    diff=np.abs(m-CREAM).max(-1)
    a=agree*np.clip((diff-8)/14,0,1)
    a[:120]=0; a[:, :260]=0; a[:, 830:]=0
    a=cv2.GaussianBlur(a,(3,3),0)
    return m,a[...,None]

# ---------- logos ----------
LB=cv2.imread('bir_axsam_rgba_full.png',-1).astype(np.float32)
AW=cv2.imread('logos_in/araz_white_1080sq.png',-1)
ys,xs=np.where(AW[:,:,3]>8); AW=AW[ys.min():ys.max()+1,xs.min():xs.max()+1]
AW=cv2.resize(AW,(166,66),interpolation=cv2.INTER_AREA).astype(np.float32)
logo=np.zeros((H,W,4),np.float32); logo+=LB
la=logo[...,3:]/255.
sub=logo[183:249,838:1004]; aa=AW[...,3:]/255.
sub[...,:3]=AW[...,:3]*aa+sub[...,:3]*(1-aa); sub[...,3:]=255*(aa+sub[...,3:]/255*(1-aa))
LOGO_RGB=logo[...,:3]; LOGO_A=logo[...,3:]/255.
# soft shadow under logos
sh=cv2.GaussianBlur(LOGO_A[...,0],(0,0),6)[...,None]*0.45

# ---------- burst sprite (PIL, 2x supersample) ----------
S=2
def font(p,s): return ImageFont.truetype(p,s*S)
def text_w(f,t): b=f.getbbox(t); return b[2]-b[0]
def make_burst():
    w,h=1080,640; cx,cy=w//2,h//2
    im=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); dr=ImageDraw.Draw(im)
    rng=np.random.default_rng(7); N=30; pts=[]
    for i in range(N*2):
        ang=2*math.pi*i/(N*2)
        if i%2==0: k=1.0+rng.uniform(0.02,0.16)
        else: k=0.88+rng.uniform(-0.02,0.02)
        pts.append((cx+math.cos(ang)*470*k, cy+math.sin(ang)*235*k))
    P=[(x*S,y*S) for x,y in pts]; Ps=[(x+11*S,y+13*S) for x,y in P]
    dr.polygon(Ps,fill=(45,10,8,235))
    dr.polygon(P,fill=(230,88,42,255),outline=(45,10,8,255),width=8*S)
    # halftone dots inside burst
    mask=Image.new('L',im.size,0); ImageDraw.Draw(mask).polygon(P,fill=255)
    dots=Image.new('RGBA',im.size,(0,0,0,0)); dd=ImageDraw.Draw(dots)
    step=13*S
    for y in range(0,h*S,step):
        for x in range((y//step%2)*step//2,w*S,step):
            r=2.6*S; dd.ellipse((x-r,y-r,x+r,y+r),fill=(150,40,20,150))
    dots.putalpha(Image.fromarray(np.minimum(np.array(dots.split()[3]),np.array(mask))))
    im.alpha_composite(dots)
    dr.polygon(P,outline=(45,10,8,255),width=8*S)
    # text (separate layer, sheared for italic)
    base=im; im=Image.new('RGBA',base.size,(0,0,0,0)); dr=ImageDraw.Draw(im)
    DARK=(48,12,10,255); CRM=(255,236,204,255)
    f1=font(F_XB,104); f3=font(F_BL,130); f2=font(F_XB,64)
    l1,l2,l3='Sükan arxasında','kişilər qadınlara qarşı','aqressivdir?'
    def big(t,f,y,maxw=880):
        tw=text_w(f,t); x=cx*S-tw/2
        for o in [(7,9)]:
            dr.text((x+o[0]*S,y+o[1]*S),t,font=f,fill=DARK,stroke_width=8*S,stroke_fill=DARK)
        dr.text((x,y),t,font=f,fill=CRM,stroke_width=8*S,stroke_fill=DARK)
        return tw
    big(l1,f1,(cy-222)*S)
    # banner
    tw=text_w(f2,l2); bw=tw+70*S; by=(cy-70)*S; bh=92*S; bx=cx*S-bw/2; sk=16*S
    poly=[(bx+sk,by),(bx+bw+sk,by),(bx+bw-sk,by+bh),(bx-sk,by+bh)]
    dr.polygon([(x+6*S,y+8*S) for x,y in poly],fill=DARK)
    dr.polygon(poly,fill=CRM,outline=DARK,width=6*S)
    bb=f2.getbbox(l2); dr.text((cx*S-tw/2-bb[0],by+bh/2-(bb[1]+bb[3])/2),l2,font=f2,fill=DARK)
    big(l3,f3,(cy+8)*S)
    sh_=0.0
    im=im.transform(im.size,Image.AFFINE,(1,sh_,-sh_*cy*S,0,1,0),resample=Image.BICUBIC)
    base.alpha_composite(im); im=base
    im=im.resize((w,h),Image.LANCZOS)
    return np.array(im).astype(np.float32)
def make_niye():
    w,h=420,240; im=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); dr=ImageDraw.Draw(im)
    f=font(F_BL,100); t='NİYƏ?'; b=f.getbbox(t); tw=b[2]-b[0]; th=b[3]-b[1]
    bw=tw+70*S; bh=th+56*S; x0=(w*S-bw)/2; y0=(h*S-bh)/2
    dr.rounded_rectangle((x0+9*S,y0+11*S,x0+bw+9*S,y0+bh+11*S),radius=26*S,fill=(45,10,8,255))
    dr.rounded_rectangle((x0,y0,x0+bw,y0+bh),radius=26*S,fill=(255,196,64,255),outline=(45,10,8,255),width=7*S)
    dr.text(((w*S-tw)/2-b[0],(h*S-th)/2-b[1]),t,font=f,fill=(60,14,10,255))
    return np.array(im.resize((w,h),Image.LANCZOS)).astype(np.float32)
BURST=make_burst(); NIYE=make_niye()
cv2.imwrite('burst_sprite.png',cv2.cvtColor(BURST.astype(np.uint8),cv2.COLOR_RGBA2BGRA))
cv2.imwrite('niye_sprite.png',cv2.cvtColor(NIYE.astype(np.uint8),cv2.COLOR_RGBA2BGRA))
def prem(sp):
    a=sp[...,3:]/255.; return np.dstack([sp[...,2::-1]*a,a])  # BGR premult + a
BP=prem(BURST); NP=prem(NIYE)
def place(canvas,sp,cx,cy,scale,rot):
    h,w=sp.shape[:2]
    M=cv2.getRotationMatrix2D((w/2,h/2),rot,scale); M[0,2]+=cx-w/2; M[1,2]+=cy-h/2
    o=cv2.warpAffine(sp,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=0)
    a=o[...,3:]; return canvas*(1-a)+o[...,:3]
def back_out(x,s=1.9):
    x=np.clip(x,0,1); x-=1; return x*x*((s+1)*x+s)+1
HONK=3.42
def jolt(t):
    dt=t-HONK
    if dt<0 or dt>0.6: return 0,0
    e=math.exp(-dt*7); return 12*e*math.sin(dt*2*math.pi*9), 3.5*e*math.sin(dt*2*math.pi*7)

# ---------- pipeline ----------
dec=subprocess.Popen(['ffmpeg','-v','error','-i',G,'-vf',f'fps={FPS},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4','-frames:v',str(NF),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
last=None
for n in range(NF):
    t=n/FPS
    raw=dec.stdout.read(W*H*3)
    if len(raw)==W*H*3: last=np.frombuffer(raw,np.uint8).reshape(H,W,3)
    src=last.astype(np.float32)
    fr=np.empty_like(src); fr[:H-SHIFT]=src[SHIFT:]; fr[H-SHIFT:]=src[-1:]
    fr=fr*(1-At)+MAROON*At
    fr=fr*(1-Ab)+CREAM*Ab
    m,a=badge(n); fr[BOT:]=fr[BOT:]*(1-a)+m*a
    fr=fr*(1-sh); fr=fr*(1-LOGO_A)+LOGO_RGB*LOGO_A
    # burst
    if t>=0.12:
        p=(t-0.12)/0.45; sc=0.25+0.75*back_out(p); rot=-7*(1-min(p,1))
        sc*=1+0.012*math.sin(2*math.pi*0.8*(t-0.6))*min(1,max(0,(t-0.6)*2))
        jx,jr=jolt(t)
        fr=place(fr,BP,540+jx,1185,sc,rot+jr)
    if t>=1.25:
        p=(t-1.25)/0.4; sc=back_out(p,2.4); rot=-8-22*(1-min(p,1))
        jx,jr=jolt(t-0.08)
        bob=4*math.sin(2*math.pi*0.6*(t-1.25))
        rot+= 2.0*math.sin(2*math.pi*0.9*(t-1.6))*min(1,max(0,t-1.6))
        fr=place(fr,NP,800+jx*0.8,1450+bob,sc,rot-jr*2)
    enc.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); dec.kill()
print('done',OUT)
