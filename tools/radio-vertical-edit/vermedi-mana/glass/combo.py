import subprocess,concurrent.futures as cf
S='/tmp/claude-0/s/567811861160/scratchpad/w23/'; V='/workspace/castielnvk/src_dl8/new.mp4'
Lc='fps=30,crop=1599:1515:179:262,scale=1200:1138'; Rc='crop=1430:1356:1430:0,scale=1200:1138'; Mc='crop=1206:1143:0:8,scale=1200:1138'
cuts=[(0,360,None,'m'),(360,432,86.0,'m'),(432,822,None,'m'),(822,912,88.0,'m'),(912,1230,None,'m'),(1230,1314,90.6,'m'),(1314,2073,None,'m'),(2073,2202,93.9,'m'),(2202,2247,None,'m'),
 (2247,2535,None,'r'),(2535,2801,84.5,'r'),(2801,3023,2801/30,'m'),(3023,3213,3023/30,'r')]
def mk(i):
    a,b,l,k=cuts[i]; n=b-a; inp=['-ss',f'{a/30:.4f}','-i',S+('mz.mp4' if k=='m' else 'main2.mp4')]
    if l is None: L='color=black:s=1200x1138:r=30[L]'
    else: inp+=['-ss',f'{l:.4f}','-t',f'{n/30+.3:.3f}','-i',V]; L='[1:v]'+Lc+'[L]'
    o=f'c{i}.mp4'; subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',f'{L};[0:v]{Mc if k=="m" else Rc}[R];[L][R]hstack=2,format=yuv420p[o]','-map','[o]','-frames:v',str(n),'-r','30','-c:v','libx264','-preset','veryfast','-crf','12','-g','30',o],check=True); return o
with cf.ThreadPoolExecutor(3) as ex: o=list(ex.map(mk,range(len(cuts))))
open('c.txt','w').write(''.join(f"file '{x}'\n" for x in o)); subprocess.run('ffmpeg -v error -y -f concat -i c.txt -i '+V+' -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -t 107.1 combo.mov',shell=True,check=True)
import cv2,json
casc=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml'); p=subprocess.Popen(['ffmpeg','-v','error','-i','combo.mov','-vf','fps=2,scale=1200:569','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE)
import numpy as np
r=[];i=0
while True:
    b=p.stdout.read(1200*569)
    if len(b)<1200*569: break
    g=np.frombuffer(b,np.uint8).reshape(569,1200); q={'t':i/2}
    for k,x0 in (('L',0),('R',600)):
        d=casc.detectMultiScale(g[:,x0:x0+600],1.1,5,minSize=(110,110)); q[k]=[int(v)*2 for v in max(d,key=lambda z:z[2])] if len(d) else None
    r.append(q); i+=1
json.dump(r,open('faces.json','w')); print('done',len(r),sum(1 for x in r if x['R']))
