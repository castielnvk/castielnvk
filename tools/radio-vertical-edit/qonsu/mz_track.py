import sys; sys.path.insert(0,'/tmp/claude-0/s/567811861160/scratchpad')
import numpy as np, cv2, subprocess
from mz_grade import grade
W_,H_=1206,1152; N=int(round((157.71-138.3333)*30))+2
M=np.load('M3.npy')[...,None]; D=np.load('D3.npy')
rd=subprocess.Popen(['ffmpeg','-v','error','-ss','0.0007','-i','/workspace/castielnvk/src_dl7/sr.mov','-vf','fps=30','-frames:v',str(N),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W_}x1030','-r','30','-i','-','-c:v','libx264','-preset','slow','-crf','12','-pix_fmt','yuv444p','mz.mp4'],stdin=subprocess.PIPE)
core=(M[...,0]>0.012).astype(np.float32)
wsoft=np.clip(cv2.GaussianBlur(M[...,0],(0,0),1.2)/0.08,0,1)[...,None]*0.7
notc=cv2.GaussianBlur(1-core,(0,0),5)[...,None]+1e-4
n=0
while True:
    b=rd.stdout.read(W_*H_*3)
    if len(b)<W_*H_*3: break
    f=np.frombuffer(b,np.uint8).reshape(H_,W_,3).astype(np.float32)
    c=(f-255*M)/(1-M)-D
    bg=np.stack([cv2.GaussianBlur(c[...,k]*(1-core),(0,0),5) for k in range(3)],-1)/notc
    c=c*(1-wsoft)+bg*wsoft
    c=np.clip(c,0,255).astype(np.uint8)[:1030]
    enc.stdin.write(np.ascontiguousarray(grade(c)).tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n)
