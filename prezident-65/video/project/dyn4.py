import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
B=60/130;F=30
K,M,U='new/xbdj2m6','new/march','new/xaa2wry';N,S,Z,V='new/xbvdyxi','new/xbutju6_a','new/xbv4ony','new/xbvolfe';H,A,D,C,T='src/x8ouyur','src/x7xoicn','src/x7xdpsb','src/x7xdh2x','src/x9tf86c'
# src,in,beats,speed,cx,croph,punch
L=[(N,57.85,3,1,1000,1080,0),(N,61.3,3,1,1250,1080,0),(S,102.14,3,1,925,796,0),(N,113.09,3,1,700,1080,0),(M,41.0,3,1,865,1080,0),(K,69.0,5,1,820,836,0),
(N,79.3,2,1,870,1080,0),(S,109.52,4,1,925,796,0),(N,68.5,3,1,1160,1080,0),(N,90.2,2,1,690,1080,0),(N,80.95,1,1,960,1080,0),
(U,73.5,3,1,722,796,1),(K,61.3,2,1,1370,836,1),(M,56.3,3,1,870,1080,1),(N,45.15,4,1,1060,1080,0),(N,33.35,3,1,960,1080,0),(M,103.0,3,1,1080,1080,0),(Z,78.9,4,1,890,1080,0),(S,994.95,6,1,1080,796,0)]
def go(i):
    f,a,bt,sp,cx,h,p=L[i];s0=sum(x[2] for x in L[:i]);n=round((s0+bt)*B*F)-round(s0*B*F)
    w=int(h*1080/1500)//2*2;x=max(0,min(1920-w,int(cx-w/2)))
    z=["1+0.02*t","1+0.06*exp(-t*8)+0.02*t","1+0.16*exp(-t*10)+0.03*t"][p]
    sh=.45 if h>900 else .8
    vf=f"setpts=(PTS-STARTPTS)/{sp},fps={F},crop={w}:{h}:{x}:0,scale=w='2*trunc(540*({z}))':h='2*trunc(750*({z}))':eval=frame:flags=lanczos,crop=1080:1500,unsharp=5:5:{sh},eq=contrast=1.12:brightness=-0.02:saturation=1.14,colorbalance=rs=-0.02:bs=0.03:rh=0.03:bh=-0.03,setsar=1,format=yuv420p"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(n/F*sp+.4),"-i",f+".mp4","-an","-vf",vf,"-frames:v",str(n),"-r",str(F),"-c:v","libx264","-crf","11","-preset","veryfast","-threads","1",f"d4/{i:02d}.mp4"],check=True);return n
with ThreadPoolExecutor(3) as e: ns=list(e.map(go,[int(x) for x in sys.argv[1:]] or range(len(L))))
print(sum(x[2] for x in L),"beats",sum(ns)/F)
