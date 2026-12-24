import subprocess
from tl import *
from concurrent.futures import ThreadPoolExecutor
assert S[-1]==round(60*B*F),S
def go(i):
    f,a,b,cx,h,t=L[i];n=S[i+1]-S[i]+N;w=int(h*W/H)//2*2;x=max(0,min(1920-w,cx-w//2));sh=.45 if h>900 else .75
    e=S[i+1]-S[i]+P if i==len(L)-1 else n
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{a-P/F:.3f}","-t",f"{e/F+.1 if e==n else e/F-.02:.3f}","-i",G+f+".mp4","-an","-vf",f"fps={F},crop={w}:{h}:{x}:0,scale={W}:{H}:flags=lanczos,unsharp=5:5:{sh},eq=contrast=1.09:brightness=0.01:saturation=1.13,colorbalance=rs=-0.02:bs=0.03:rh=0.03:bh=-0.03,tpad=stop_mode=clone:stop=20,format=bgr24","-frames:v",str(n),"-c:v","libx264rgb","-crf","8","-preset","ultrafast","-threads","1",f"z/{i:02d}.mkv"],check=True)
with ThreadPoolExecutor(4) as e:list(e.map(go,[int(x) for x in __import__('sys').argv[1:]] or range(len(L))))
