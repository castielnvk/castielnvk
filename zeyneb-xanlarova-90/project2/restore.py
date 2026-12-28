import torch,torch.nn as nn,numpy as np,cv2
class Net(nn.Module):
    def __init__(s):
        super().__init__(); b=[nn.Conv2d(3,64,3,1,1),nn.PReLU(64)]
        for _ in range(32): b+=[nn.Conv2d(64,64,3,1,1),nn.PReLU(64)]
        s.body=nn.ModuleList(b+[nn.Conv2d(64,48,3,1,1)]); s.up=nn.PixelShuffle(4)
    def forward(s,x):
        y=x
        for l in s.body: y=l(y)
        return s.up(y)+nn.functional.interpolate(x,scale_factor=4,mode="nearest")
net=None
def load():
    global net; net=Net(); d=torch.load("work/sr/g.pth",map_location="cpu",weights_only=True); net.load_state_dict(d.get("params",d)); net.eval().to(memory_format=torch.channels_last)
_fd=None
def facemask(rgb):
    """1 on her face (never touched by the clean-up model), 0 elsewhere"""
    global _fd
    if _fd is None:
        from shots import M; _fd=cv2.FaceDetectorYN.create(M,"",(540,960),.4)
    d=_fd.detect(cv2.resize(rgb,(540,960)).clip(0,255).astype(np.uint8)[...,::-1].copy())[1]; m=np.zeros((480,270),np.float32)
    for q in (d if d is not None else []): x,y,w,h=q[:4]/2; cv2.ellipse(m,(int(x+w/2),int(y+h*.5)),(int(w*.72),int(h*.74)),0,0,360,1.,-1)
    return cv2.resize(cv2.GaussianBlur(m,(0,0),7),(1080,1920))[...,None]
def restore(rgb,mix=.6,inw=270):
    if net is None: load()
    s=cv2.resize(rgb,(inw,round(inw*16/9)),interpolation=cv2.INTER_AREA)
    with torch.inference_mode(): y=net(torch.from_numpy(s.clip(0,255)/255).float().permute(2,0,1)[None].contiguous(memory_format=torch.channels_last))[0].permute(1,2,0).numpy()*255
    k=mix*(1-facemask(rgb)); return y*k+rgb*(1-k)
VG=None
def balance(rgb):
    """per-shot light white balance and luminance points, measured on one frame"""
    q=cv2.resize(rgb,(108,192),interpolation=cv2.INTER_AREA).reshape(-1,3)/255; Y=q@np.float32([.3,.59,.11]); lo,hi=np.percentile(Y,1),np.percentile(Y,99.3)
    sh=q[Y<np.percentile(Y,12)].mean(0); hl=q[Y>np.percentile(Y,93)].mean(0); return float(min(lo,.12)),float(max(hi,.62)),(sh-sh.mean())*.8,(hl.mean()/np.maximum(hl,.2))**.3,float(np.median(Y))
def grade(rgb,b):
    global VG
    if VG is None: yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32); VG=(1-.42*np.clip(np.hypot((xx-540)/760,(yy-800)/1250)-.35,0,1))[...,None]
    lo,hi,sh,wb,md=b; x=rgb/255; x=(x-sh*(1-x).clip(0,1)**4)*wb; Y=(x@np.float32([.3,.59,.11]))[...,None].clip(1e-3,1)
    y=((Y-lo)/(hi-lo)).clip(0,1.15); y=y**(1.12 if md>.42 else 1.); y=np.where(y<.72,y,.72+(1-np.exp(-(y-.72)/.24))*.24); y=y*y*(3-2*y)*.38+y*.62          # shoulder keeps skin and white cloth open
    x=x*(y/Y); m=(x@np.float32([.3,.59,.11]))[...,None]; x=m+(x-m)*.86
    x=x*(1+(m-.35)*np.float32([.05,.0,-.09]))+(1-m).clip(0,1)**5*np.float32([.016,.010,.020]); x=x*VG
    h=cv2.resize(cv2.GaussianBlur(cv2.resize((x-.55).clip(0,1),(270,480)),(0,0),11),(1080,1920)); x=1-(1-x.clip(0,1))*(1-h*np.float32([.30,.19,.12]))
    return (x*255).clip(0,255).astype(np.float32)
