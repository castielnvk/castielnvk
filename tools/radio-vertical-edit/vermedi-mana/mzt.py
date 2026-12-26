import sys; sys.path.insert(0,'/tmp/claude-0/s/567811861160/scratchpad')
import numpy as np,cv2,subprocess
from mz_grade import grade
cv2.setNumThreads(2)
h,ss,dur=sys.argv[1],sys.argv[2],sys.argv[3]
z=np.load(f'{h}_wm.npz'); M=z['M']; D=z['D']; n=1206*1206*3
B=[]
for x in (271,740):
    for y in (265,734):
        s=np.s_[y-24:y+206,x-24:x+234]; m=M[s][...,None]; core=(M[s]>.012).astype(np.float32)
        w=np.clip(cv2.GaussianBlur(M[s],(0,0),1.2)/.08,0,1)[...,None]*.7; nc=cv2.GaussianBlur(1-core,(0,0),5)[...,None]+1e-4
        B.append((s,m,D[s],core[...,None],w,nc))
rd=subprocess.Popen(['ffmpeg','-v','error','-ss',ss,'-t',dur,'-i',f'/workspace/castielnvk/src_dl8/{h}.mp4','-vf','fps=30,crop=1206:1206:0:708','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
en=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1206x1206','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-threads','2',f'mz_{h}.mp4'],stdin=subprocess.PIPE)
c=0
while True:
    b=rd.stdout.read(n)
    if len(b)<n: break
    f=np.frombuffer(b,np.uint8).reshape(1206,1206,3).copy()
    for s,m,d,core,w,nc in B:
        q=(f[s].astype(np.float32)-255*m)/(1-m)-d
        q=q*(1-w)+cv2.GaussianBlur(q*(1-core),(0,0),5)/nc*w
        f[s]=np.clip(q,0,255).astype(np.uint8)
    en.stdin.write(grade(f).tobytes()); c+=1
en.stdin.close(); en.wait(); print('frames',c)
