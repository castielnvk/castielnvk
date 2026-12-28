# Bir Axşam ep2 — film-poster style, source 5 s looped 3x with 0.4 s crossfades
import sys,math,numpy as np,cv2,subprocess
OUT2=sys.argv[1]
sys.argv=['x','/dev/null']
exec(open('posters.py').read().split('out=[]')[0])
FPS=25; DUR=15.0; NF=int(FPS*DUR)
# --- load source frames
cap=cv2.VideoCapture('ep19/src.mp4'); SRC=[]
while True:
    ok,f=cap.read()
    if not ok: break
    SRC.append(cv2.resize(f,(1080,round(f.shape[0]*1080/f.shape[1])),interpolation=cv2.INTER_LANCZOS4))
SRC=np.array(SRC); NS=len(SRC); SFPS=24.0
SPEED=1.0; SEGLEN=NS/SFPS/SPEED; XF=0.4; STARTS=[k*(SEGLEN-XF) for k in range(10) if k*(SEGLEN-XF)<15.0]  # loop the clip with crossfades until 15 s
def src_at(u):  # u seconds into segment (output time)
    i=min(int(u*SPEED*SFPS),NS-1); return SRC[i].astype(np.float32)
def bg(t):
    k=max(i for i,s in enumerate(STARTS) if t>=s)
    f=src_at(t-STARTS[k])
    if k+1<len(STARTS) and t>=STARTS[k+1]: pass
    if k>0 and t-STARTS[k]<XF:
        w=(t-STARTS[k])/XF; w=w*w*(3-2*w)
        f=f*w+src_at(t-STARTS[k-1])*(1-w)
    VDN=190  # picture down: the young man stands up to y=130 in the source
    full=np.empty((1920,1080,3),np.float32); full[VDN:]=f[:1920-VDN]; full[:VDN]=f[:1]
    return full
gd=np.zeros((H,W,1),np.float32)  # no dark band behind text (user request)
_SHC={}
def place2(canvas,sp,cx,cy,scale,rot):
    k=id(sp)
    if k not in _SHC:
        a=sp[...,3]; pad=30
        a2=np.pad(a,pad); b=cv2.GaussianBlur(a2,(0,0),10)*0.40
        shs=np.zeros(a2.shape+(4,),np.float32); shs[...,:3]=np.array([8,2,30],np.float32)*b[...,None]; shs[...,3]=b
        _SHC[k]=shs
    canvas=place(canvas,_SHC[k],cx+4,cy+8,scale,rot)
    return place(canvas,sp,cx,cy,scale,rot)

gb2=smooth((yy-1610)/90); gb2=np.where(yy>1690,1,gb2); Ab2=halftone(gb2)[...,None]
gt=np.where(yy<250,1,1-smooth((yy-250)/110)); At=halftone(gt)[...,None]  # shorter top fade than the template
def sprite(spec,canvas_h,rot=0):
    spec=list(spec); spec[5]=spec[5]+60
    blk=text_block([tuple(spec)],1080,canvas_h+120,rot=rot)  # pad: avoid clipping tops
    a=blk[...,3]; ys,xs=np.where(a>2); y0,y1,x0,x1=max(ys.min()-4,0),ys.max()+5,max(xs.min()-4,0),xs.max()+5
    return prem(blk[y0:y1,x0:x1]),((x0+x1)/2,(y0+y1)/2-60)
# (txt,maxw,size,fill,dark,y,stroke,ext)
TAG,c_tag=sprite(('YENİ İL TƏTİLİNDƏ UZAQ SƏFƏR:',900,66,ORGF,DARK,0,5,5),200)
L2,c_l2=sprite(('Avtomobillə yola çıxmazdan əvvəl',930,90,(CRM_T,CRM_B),DARK,0,7,9),220)
Y1,c_y1=sprite(('nələrə diqqət etməliyik?',950,130,YEL,DARK,0,9,12),280,rot=3)
Y2=None
# guest ribbon
def ribbon(txt,txt2=None):
    f,s,tw=fit(txt,900,52)
    if txt2:
        f2,s2,tw2=fit(txt2,900,38)
        w=int(max(tw,tw2)/SS)+90; h=128
    else:
        w=int(tw/SS)+90; h=86
    im=pil_layer(w+20,h+20); d=ImageDraw.Draw(im); sk=18
    poly=[(sk*SS,6*SS),((w)*SS,6*SS),((w-sk)*SS,(h-4)*SS),(4*SS,(h-4)*SS)]
    d.polygon([(x+7*SS,y+9*SS) for x,y in poly],fill=DARK)
    d.polygon(poly,fill=(228,86,40,255),outline=DARK,width=5*SS)
    if txt2:
        b=f.getbbox(txt); b2=f2.getbbox(txt2)
        im.alpha_composite(text_layer(im.size,txt,f,-0.02*s*SS,(w/2+4)*SS-tw/2,44*SS-(b[1]+b[3])/2,(CRM_T,CRM_B),4*SS,4*SS))
        im.alpha_composite(text_layer(im.size,txt2,f2,-0.01*s2*SS,(w/2+4)*SS-tw2/2,94*SS-(b2[1]+b2[3])/2,(CRM_T,CRM_B),3*SS,3*SS))
    else:
        im.alpha_composite(text_layer(im.size,txt,f,-0.02*s*SS,(w/2+4)*SS-tw/2,(h/2+1)*SS-(f.getbbox(txt)[1]+f.getbbox(txt)[3])/2,(CRM_T,CRM_B),4*SS,4*SS))
    sp=down(im.rotate(2,resample=Image.BICUBIC,expand=False)); return prem(sp)
GB=None
# vertical layout (centres)
Y_TAG=1365; Y_L2=1452; Y_Y1=1562; Y_Y2=0; Y_GB=-999
def ease_out(x): x=min(max(x,0),1); return 1-(1-x)**3
def pop(t,t0,dur=0.35,s=2.2): return back_out((t-t0)/dur,s) if t>=t0 else 0
def slam(t,t0):
    p=(t-t0)/0.3
    if p<0: return 0
    if p<1: return 2.0-1.0*ease_out(p)
    return 1+0.06*math.exp(-(t-t0-0.3)*10)*math.sin((t-t0-0.3)*40)
BEATS=STARTS[1:]
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(FPS),'-i','-',
  '-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',OUT2],stdin=subprocess.PIPE)
import os
for n in range(int(os.environ.get('N0',0)),int(os.environ.get('N1',NF))):
    t=n/FPS
    fr=bg(t)
    fr=fr*(1-gd)+MAROON*gd
    fr=fr*(1-At)+MAROON*At; fr=fr*(1-Ab2)+CREAM*Ab2
    m,a=badge(n); fr[BOT:]=fr[BOT:]*(1-a)+m*a
    fr=fr*(1-sh); fr=fr*(1-LOGO_A)+LOGO_RGB*LOGO_A
    if t>=0.25:
        p=ease_out((t-0.25)/0.4)
        if p>0.02: fr=place2(fr,TAG,540-260*(1-p),Y_TAG,1.0,0)
    sc=pop(t,0.55)
    if L2 is not None and sc>0.02: fr=place2(fr,L2,540,Y_L2,sc,0)
    breath=1+0.012*math.sin(2*math.pi*0.7*(t-2))*min(1,max(0,t-2))
    punch=1
    for tp in BEATS:
        dt=t-tp
        if 0<=dt<0.5: punch*=1+0.07*math.exp(-dt*9)*math.sin(dt*math.pi/0.5*3)
    s1=slam(t,1.1); s2=slam(t,1.3)
    if s1>0.02: fr=place2(fr,Y1,540,Y_Y1,s1*breath*punch,0)
    if Y2 is not None and s2>0.02: fr=place2(fr,Y2,540,Y_Y2,s2*breath*punch,0)
    if GB is not None and t>=1.9:
        p=ease_out((t-1.9)/0.45)
        fr=place2(fr,GB,540+600*(1-p),Y_GB,1.0,0)
    enc.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('done',STARTS,SEGLEN)
