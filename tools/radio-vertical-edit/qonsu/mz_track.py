import sys; sys.path.insert(0,'/tmp/claude-0/s/567811861160/scratchpad')
import numpy as np, cv2, subprocess
from mz_grade import grade
W_,H_=1206,1152; N=int(round((157.71-138.3333)*30))+2
M=np.load('M2.npy')[...,None]; D=np.load('D2.npy')
rd=subprocess.Popen(['ffmpeg','-v','error','-ss','0.0007','-i','/workspace/castielnvk/src_dl7/sr.mov','-vf','fps=30','-frames:v',str(N),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W_}x1030','-r','30','-i','-','-c:v','libx264','-preset','slow','-crf','12','-pix_fmt','yuv444p','mz.mp4'],stdin=subprocess.PIPE)
n=0
while True:
    b=rd.stdout.read(W_*H_*3)
    if len(b)<W_*H_*3: break
    f=np.frombuffer(b,np.uint8).reshape(H_,W_,3).astype(np.float32)
    c=np.clip((f-255*M)/(1-M)-D,0,255).astype(np.uint8)[:1030]
    enc.stdin.write(np.ascontiguousarray(grade(c)).tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n)
