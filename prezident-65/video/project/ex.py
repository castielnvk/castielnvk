import subprocess,sys
from tl import *
from concurrent.futures import ThreadPoolExecutor
assert S[-1]==round(60*B*F),S
def go(i):
    f,a,b,(x,y,w,h),t=L[i];n=S[i+1]-S[i]+2*HD;e=S[i+1]-S[i]+HD if i==len(L)-1 else n;hh=round(h*W/w/2)*2
    up=W/w;sh=.35 if up<1.3 else .5
    fit=f"scale={W}:{hh}:flags=lanczos,"+(f"pad={W}:{H}:0:0" if hh<H-20 else f"scale={W}:{H}:flags=lanczos" if abs(hh-H)<20 else f"crop={W}:{H}:0:0")
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{a-HD/F:.3f}","-t",f"{e/F+(.1 if e==n else -.02):.3f}","-i",G+f+".mp4","-an","-vf",f"fps={F},crop={w}:{h}:{x}:{y},unsharp=5:5:{sh},{fit},eq=contrast=1.06:brightness=0.012:saturation=1.10,tpad=stop_mode=clone:stop=40,format=bgr24","-frames:v",str(n),"-c:v","libx264rgb","-crf","6","-preset","ultrafast","-threads","1",f"z/{i:02d}.mkv"],check=True)
with ThreadPoolExecutor(4) as e:list(e.map(go,[int(v) for v in sys.argv[1:]] or range(len(L))))
