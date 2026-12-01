# Variant 2 "film afişası" — 15 s animated
import sys,math,numpy as np,cv2,subprocess
OUT2=sys.argv[1]
sys.argv=['x','/dev/null']
exec(open('posters.py').read().split('out=[]')[0])   # helpers + render.py base (gradients, badge, logos)
FPS=25; DUR=15.0; NF=int(FPS*DUR); SH=60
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

gb2=smooth((yy-1560)/130); gb2=np.where(yy>1690,1,gb2); Ab2=halftone(gb2)[...,None]
def sprite(spec,canvas_h,rot=0):
    blk=text_block([spec],1080,canvas_h,rot=rot)
    a=blk[...,3]; ys,xs=np.where(a>2); y0,y1,x0,x1=max(ys.min()-4,0),ys.max()+5,max(xs.min()-4,0),xs.max()+5
    sp=blk[y0:y1,x0:x1]; return prem(sp),((x0+x1)/2,(y0+y1)/2)
# (txt,maxw,size,fill,dark,y,stroke,ext) — same as poster
TAG,c_tag=sprite(('SÜKAN ARXASINDA',700,64,ORGF,DARK,0,5,5),330)
L2,c_l2=sprite(('kişilər qadınlara qarşı',820,100,(CRM_T,CRM_B),DARK,62,7,8),330)
L3,c_l3=sprite(('aqressivdir?',820,120,(CRM_T,CRM_B),DARK,170,7,8),330)
NY,c_ny=sprite(('NİYƏ?',700,205,YEL,DARK,0,10,14),300,rot=6)
TB_Y=1095; NY_Y=1392
HONK=3.42*1.5
def ease_out(x): x=min(max(x,0),1); return 1-(1-x)**3
def pop(t,t0,dur=0.35,s=2.2): return back_out((t-t0)/dur,s) if t>=t0 else 0
dec=subprocess.Popen(['ffmpeg','-v','error','-i','slow.mp4','-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:0.4','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(FPS),'-i','-',
  '-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',OUT2],stdin=subprocess.PIPE)
last=None
for n in range(NF):
    t=n/FPS
    raw=dec.stdout.read(W*H*3)
    if len(raw)==W*H*3: last=np.frombuffer(raw,np.uint8).reshape(H,W,3)
    fr=shifted(last.astype(np.float32),SH)
    fr=fr*(1-gd)+MAROON*gd
    fr=fr*(1-At)+MAROON*At; fr=fr*(1-Ab2)+CREAM*Ab2
    m,a=badge(n); fr[BOT:]=fr[BOT:]*(1-a)+m*a
    fr=fr*(1-sh); fr=fr*(1-LOGO_A)+LOGO_RGB*LOGO_A
    # tag: slide in from left
    if t>=0.25:
        p=ease_out((t-0.25)/0.4)
        fr=place2(fr,TAG,c_tag[0]-260*(1-p),TB_Y+c_tag[1],1.0,0) if p>0.02 else fr
    # l2, l3 pop
    for sp,c,t0 in ((L2,c_l2,0.55),(L3,c_l3,0.85)):
        sc=pop(t,t0)
        if sc>0.02: fr=place2(fr,sp,c[0],TB_Y+c[1],sc,0)
    # NİYƏ slam
    if t>=1.35:
        p=(t-1.35)/0.32
        sc=(2.2-1.2*ease_out(p)) if p<1 else 1.0
        if p>=1: sc*=1+0.06*math.exp(-(t-1.67)*10)*math.sin((t-1.67)*40)
        sc*=1+0.015*math.sin(2*math.pi*0.7*(t-2))*min(1,max(0,t-2))
        for tp in (HONK,10.2):
            dt=t-tp
            if 0<=dt<0.5: sc*=1+0.08*math.exp(-dt*9)*math.sin(dt*math.pi/0.5*3)
        jx,jr=jolt(t)
        fr=place2(fr,NY,c_ny[0]+jx,NY_Y+c_ny[1],sc,jr*1.5)
    enc.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); dec.kill(); print('done')
