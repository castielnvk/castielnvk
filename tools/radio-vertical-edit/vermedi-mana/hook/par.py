import sys; i=int(sys.argv[1]); n=1; sys.argv=['x']
import cv2; cv2.setNumThreads(1)
import subprocess,os
import glass_render, compose as C, rec
from engine import *
NF=C.NF
if False:
    C.build_audio(); subprocess.run(['ffmpeg','-v','error','-y','-i','mix_raw.wav','-af','acompressor=threshold=-22dB:ratio=3:attack=6:release=180:makeup=2,lowpass=f=15000,loudnorm=I=-14:TP=-1.5:LRA=8','-ar','48000','mix.wav'],check=True)
f0,f1=NF*i//n,NF*(i+1)//n
e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','17','-threads','1','-pix_fmt','yuv420p','-profile:v','high','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',f'hook.mp4'],stdin=subprocess.PIPE)
r=None;cur=None
for f in range(f0,f1):
    ci,st=C.o2s(f/FPS); c=C.clips[ci]
    if ci!=cur:
        if r: r.close()
        cur=ci; r=Reader(c['a']+(f/FPS-c['o0']),c['b'])
    fr=C.render_frame(f,r.next())
    k=f-(f1-7)
    if k>=0: fr=(fr*(1-(k+1)/7)+np.array([139,43,226])*((k+1)/7)).astype(np.uint8)
    e.stdin.write(fr.tobytes())
    if (f-f0)%100==0: print(i,f-f0,f1-f0,flush=True)
e.stdin.close(); e.wait(); print('DONE',i,e.returncode,flush=True)
