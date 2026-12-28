"""Cuts each shot, follows her face and writes a face-centred 1080x1920 clip: python3 shots.py [names]"""
import subprocess as sp,numpy as np,cv2,sys,os
from concurrent.futures import ThreadPoolExecutor
S=dict(A="ok/3482830573824.mp4",P="n2/P.mp4",R="n2/9778786800119.mp4",T="n2/15329726898.mp4",V="n2/14915998006.mp4",S="n2/13063688567.mp4",F="ok/9734928861696.mp4",J="ok/1973028118.mp4",G="dm/x4x43ou.mp4",B="ok/2710177237.mp4",H="dm/xdqp9h.mp4",D="ok/5142547017.mp4")
# name: source, start, length, zoom, start guess of face x, wanted face height (fraction of 1920) or None
L=dict(cape=("P",166.9,1.35,1.3,.5,.30),naz=("R",109.1,1.2,1.06,.5,.3),twirl=("P",185.0,1.5,1.12,.5,.36),laugh=("V",219.3,1.6,1.06,.45,.33),dance=("P",96.6,1.2,1.0,.8,.35),
 hat=("H",172.35,1.0,1.14,.42,.36),red=("D",43.2,1.2,1.05,.5,.34),white=("S",153.0,1.2,1.25,.5,.3),gold=("F",24.0,1.2,1.3,.33,.3),stairs=("A",167.75,1.2,1.35,.5,.32),blue=("R",150.0,1.4,1.06,.45,.33),
 h0=('A', 50.12, 3.14, 1.0, 0.47, 0.38),h1=('F', 168.8, 2.7, 1.12, 0.42, 0.33),h2=('B', 107.0, 2.0, 1.1, 0.55, 0.36),h3=('J', 140.6, 2.7, 1.12, 0.5, 0.36),h4=('A', 99.6, 3.0, 1.0, 0.5, 0.36),
 z01=('H', 172.35, 4.0, 1.14, 0.42, 0.36),z02=('F', 168.8, 3.2, 1.12, 0.42, 0.33),z03=('P', 185.0, 4.4, 1.0, 0.5, 0.36),z04=('R', 150.0, 4.0, 1.06, 0.5, 0.36),z05=('J', 126.0, 4.0, 1.12, 0.5, 0.36),z06=('P', 66.0, 4.2, 1.0, 0.5, 0.36),z07=('A', 167.75, 3.4, 1.0, 0.5, 0.2),z08=('G', 269.8, 3.6, 1.12, 0.55, 0.36),z09=('R', 109.1, 4.2, 1.06, 0.5, 0.33),z10=('S', 153.0, 3.6, 1.0, 0.5, 0.2),z11=('B', 107.0, 3.0, 1.1, 0.55, 0.36),z12=('J', 150.0, 3.8, 1.12, 0.5, 0.36),z13=('D', 43.2, 3.0, 1.05, 0.5, 0.34),z14=('J', 250.0, 2.8, 1.12, 0.5, 0.36),z15=('F', 24.0, 3.0, 1.0, 0.5, 0.24),z16=('J', 331.0, 3.9, 1.12, 0.5, 0.36),z18=('G', 256.4, 3.8, 1.12, 0.4, 0.36),z19=('A', 99.6, 6.4, 1.0, 0.5, 0.36),z20=('P', 143.6, 4.2, 1.1, 0.52, 0.36),z21=('A', 106.5, 5.0, 1.0, 0.5, 0.36),z22=('P', 203.0, 4.2, 1.0, 0.5, 0.36),z23=('V', 203.0, 4.0, 1.06, 0.5, 0.33),z24=('T', 24.0, 4.0, 1.06, 0.5, 0.33),z25=('P', 112.0, 4.0, 1.0, 0.5, 0.36),
 w21=("R",60.0,6.4,1.06,.5,.36),w08=("R",180.0,4.0,1.06,.5,.36),w20=("V",66.0,4.0,1.06,.5,.33),
 i1=('T', 424.0, 5.4, 1.06, 0.5, 0.33),i2=('P', 132.0, 4.0, 1.0, 0.5, 0.36),i3=('V', 124.0, 5.4, 1.06, 0.5, 0.33),i4=('S', 226.0, 3.4, 1.0, 0.5, 0.3),i5=('J', 280.0, 4.6, 1.12, 0.5, 0.36),i6=('R', 300.0, 4.0, 1.06, 0.5, 0.33),i7=('P', 218.0, 4.6, 1.0, 0.5, 0.36),i8=('V', 8.0, 5.0, 1.06, 0.5, 0.33),i9=('R', 392.0, 5.0, 1.06, 0.5, 0.36),ia=('J', 168.0, 4.0, 1.12, 0.5, 0.36),ib=('T', 108.0, 5.0, 1.06, 0.5, 0.33),ic=('S', 246.0, 4.0, 1.0, 0.5, 0.3),
 mirror=("A",99.6,2.0,1.0,.5,.36),close=("A",50.2,1.8,1.0,.47,.38),seventy=("F",168.8,2.0,1.12,.42,.33),night=("G",269.8,2.0,1.12,.55,.36),smile=("G",256.4,2.0,1.12,.4,.36),
 sea=("B",56.8,2.0,1.12,.6,.32),heat=("B",107.0,2.0,1.1,.55,.36),mic=("J",140.6,2.0,1.12,.5,.36),fin=("P",222.2,.1,1,.5,.36),end=("P",143.6,3.6,1.1,.52,.36),lights=("P",66.0,2.0,1.0,.45,.36))
def yn():
    from huggingface_hub import hf_hub_download
    return hf_hub_download("opencv/face_detection_yunet","face_detection_yunet_2023mar.onnx")
M=yn()
def go(n):
    s,t,d,z,gx,gy=L[n]; p="work/"+S[s]
    w,h=map(int,sp.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().split("\n")[0].strip(",").split(",")[:2])
    H=720; W=2*round(w*H/h/2)
    F=np.frombuffer(sp.run(["ffmpeg","-v","error","-ss",str(t),"-t",str(d),"-i",p,"-vf",f"hqdn3d=1.5:1.5:4:4,fps=25,scale={W}:{H}:flags=lanczos","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout,np.uint8).reshape(-1,H,W,3)
    D=cv2.FaceDetectorYN.create(M,"",(W,H),.5); px=gx*W; X=[];Y=[];Sz=[];hit=0
    for f in F:
        r=D.detect(f)[1]; c=None
        if r is not None:
            q=[(a[0]+a[2]/2,a[1]+a[3]/2,a[3]) for a in r if abs(a[0]+a[2]/2-px)<W*.22]
            if q: c=max(q,key=lambda a:a[2]-abs(a[0]-px)*.3)
        if c: hit+=1; px=c[0]; X.append(c[0]);Y.append(c[1]);Sz.append(c[2])
        else: X.append(np.nan);Y.append(np.nan);Sz.append(np.nan)
    def sm(v,dflt,k):
        v=np.array(v,float); i=np.arange(len(v)); ok=~np.isnan(v); v=np.interp(i,i[ok],v[ok]) if ok.any() else np.full(len(v),dflt); r=int(3*k); e=np.pad(v,r,mode="edge"); g=np.exp(-.5*(np.arange(-r,r+1)/k)**2); return np.convolve(e,g/g.sum(),"valid")
    X,Y=sm(X,gx*W,4),sm(Y,.33*H,9)
    # enough zoom so the face can sit dead centre even near the picture edge
    need=max(1.,max((W/2>0)*(H*9/16/2)/max(1,min(x,W-x)) for x in X)); z=max(z,min(need,1.9)); ch=H/z; cw=ch*9/16
    o=sp.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","25","-i","-","-c:v","libx264","-crf","12","-preset","veryfast","-pix_fmt","yuv420p",f"work/c9/{n}.mp4"],stdin=sp.PIPE)
    off=[]
    for f,x,y in zip(F,X,Y):
        x0=np.clip(x-cw/2,0,W-cw); y0=np.clip(y-gy*ch,0,H-ch); off.append((x-x0)/cw); k=1920/ch
        g=cv2.warpAffine(f,np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        g+=(g-cv2.GaussianBlur(g,(0,0),3.2))*.55; o.stdin.write(g.clip(0,255).astype(np.uint8).tobytes())
    o.stdin.close(); o.wait(); return f"{n:7s} frames {len(F)} face found {hit} zoom {z:.2f} face x min/max {min(off):.2f}/{max(off):.2f} size {np.nanmedian(Sz) if hit else 0:.0f}"
if __name__=="__main__":
    with ThreadPoolExecutor(3) as e:
        for r in e.map(go,sys.argv[1:] or [k for k in L if k!="fin"]): print(r,flush=True)
