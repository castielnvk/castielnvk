import os; os.environ["OPENCV_IO_ENABLE_OPENEXR"]="1"
import sys,subprocess as sp,numpy as np,cv2; sys.path.insert(0,"../project2"); import settype as T
W,H,FPS=1080,1920,25
def ease(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def frames(src,t,n,vf="null"):
    r=sp.run(["ffmpeg","-v","error","-ss",str(t),"-i",src,"-frames:v",str(n),"-vf","fps=25,"+vf,"-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    w,h=[int(q) for q in vf.split("scale=")[1].split(",")[0].split(":")[:2]]; return np.frombuffer(r,np.uint8).reshape(-1,h,w,3)
def main(comp,N,name):
    if sys.argv[1]=="still": cv2.imwrite(f"work/sh/{name}.png",np.hstack([cv2.resize(comp(int(float(x)*25)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]])[...,::-1]); return
    k,n=int(sys.argv[2]),int(sys.argv[3]); cv2.setNumThreads(1)
    p=sp.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","25","-i","-","-vf","scale=out_color_matrix=bt709","-c:v","libx264","-threads","1","-preset","fast","-crf","17","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",f"work/{name}{k}.mp4"],stdin=sp.PIPE)
    for i in range(N*k//n,N*(k+1)//n): p.stdin.write(comp(i).tobytes())
    p.stdin.close(); assert p.wait()==0
