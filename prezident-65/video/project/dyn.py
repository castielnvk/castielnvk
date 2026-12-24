import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
B=60/130;F=30
N,S,Z,V='new/xbvdyxi','new/xbutju6_a','new/xbv4ony','new/xbvolfe';H,A,D,C,T='src/x8ouyur','src/x7xoicn','src/x7xdpsb','src/x7xdh2x','src/x9tf86c'
# src,in,beats,speed,cx,croph,punch
L=[(N,57.95,2,1.35,1000,1080,1),(N,59.52,1,2,900,1080,0),(N,61.3,2,1.45,1250,1080,0),(N,33.4,1,2.5,960,1080,0),
(S,101.69,3,1,925,796,0),(N,113.12,2,1.2,700,1080,1),(C,22.5,1,1.3,800,1080,0),(C,180.0,2,1.2,1000,1080,0),(D,136.4,3,1.1,980,1080,1),(C,185.0,2,1.2,1060,1080,0),
(N,78.8,2,1.9,870,1080,0),(S,110.34,4,1,925,796,0),(N,68.52,2,1.5,1160,1080,0),(N,90.2,2,1.2,720,1080,0),(N,80.9,1,1.4,960,1080,0),(H,10.0,2,1.1,880,1080,0),
(H,18.0,2,1.5,960,1080,2),(H,22.05,2,1.1,1130,1080,2),(A,54.0,2,1.5,760,1080,2),(N,123.9,1,1.5,1000,1080,2),(N,114.56,1,1.5,1050,1080,2),
(N,44.6,2,2.2,1060,1080,1),(N,32.56,1,1.5,960,1080,0),(V,29.45,2,1.9,960,796,0),(N,87.4,2,1.1,900,1080,0),(Z,78.9,3,1.15,830,1080,1),
(C,26.0,1,1.3,900,1080,2),(D,180.6,1,1.2,880,1080,2),(H,29.6,2,1.4,880,1080,2),(S,994.95,6,1,1080,796,1)]
def go(i):
    f,a,bt,sp,cx,h,p=L[i];s0=sum(x[2] for x in L[:i]);n=round((s0+bt)*B*F)-round(s0*B*F)
    w=int(h*1080/1500)//2*2;x=max(0,min(1920-w,int(cx-w/2)))
    z=["1+0.035*t","1+0.09*exp(-t*9)+0.03*t","1+0.16*exp(-t*10)+0.03*t"][p]
    sh=.45 if h>900 else .8
    vf=f"setpts=(PTS-STARTPTS)/{sp},fps={F},crop={w}:{h}:{x}:0,scale=w='2*trunc(540*({z}))':h='2*trunc(750*({z}))':eval=frame:flags=lanczos,crop=1080:1500,unsharp=5:5:{sh},eq=contrast=1.12:brightness=-0.02:saturation=1.14,colorbalance=rs=-0.02:bs=0.03:rh=0.03:bh=-0.03,setsar=1,format=yuv420p"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(n/F*sp+.4),"-i",f+".mp4","-an","-vf",vf,"-frames:v",str(n),"-r",str(F),"-c:v","libx264","-crf","11","-preset","veryfast","-threads","1",f"d/{i:02d}.mp4"],check=True);return n
with ThreadPoolExecutor(3) as e: ns=list(e.map(go,[int(x) for x in sys.argv[1:]] or range(len(L))))
print(sum(x[2] for x in L),"beats",sum(ns)/F)
