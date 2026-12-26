# joins the two clips: the theatre picture shrinks into the monitor on the TV set
import subprocess,numpy as np,sys
from PIL import Image,ImageFilter
W,H=1080,1920
def rd(f,vf='',a=0,b=9999):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-map','0:v:0','-vf',(vf+',' if vf else '')+f'trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos','-r','24','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
A=rd('a.mp4',a=212);ST=rd('set.mp4')       # A[0] is frame 212 of clip a
T0=215                                      # output frame where the shrink starts
n0=T0;SH=30;HOLD=10;DIS=8
S=lambda x:(lambda c:c*c*(3-2*c))(min(max(x,0),1))
L=lambda i:1.5*np.interp(120+i/1.36,[120,129,138,147,156,166],[591,600,600,600,612,626])
out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','10','-preset','fast','-pix_fmt','yuv420p','trans.mp4'],stdin=subprocess.PIPE)
for i in range(len(ST)):
    bg=ST[i]
    if i<SH+HOLD+DIS:
        p=S(i/(SH-1));p=1-(1-p)**1.25
        src=Image.fromarray(A[min(n0+i-212,len(A)-1)])
        x1,y1,w1,h1=L(i)+3,1146,276,152
        w=W*(w1/W)**p;q=p**1.15;h=H*(h1/H)**p
        cx=W/2+(x1+w1/2-W/2)*S(p)*1.0;cy=H/2+(y1+h1/2-H/2)*S(p)
        # keep the monitor corner exact at the end
        ch=min(H,W*h/w);cy0=H/2+(0.47*H-H/2)*S(p);top=min(max(cy0-ch/2,0),H-ch)
        im=src.crop((0,int(top),W,int(top+ch))).resize((max(2,round(w)),max(2,round(h))),Image.LANCZOS)
        if p>.75:
            k=(p-.75)/.25;im=im.filter(ImageFilter.GaussianBlur(1.5*k))
            a=np.asarray(im).astype(float);a=a*(1-.22*k)+np.array([20,30,44])*.42*k;im=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
        fr=Image.fromarray(bg);x,y=round(cx-w/2),round(cy-h/2)
        if 0<p<.995:                          # soft shadow around the flying picture
            m=Image.new('L',(W//4,H//4),0);m.paste(150,(x//4-6,y//4-6,(x+im.width)//4+6,(y+im.height)//4+6));m=m.filter(ImageFilter.GaussianBlur(9)).resize((W,H));m=m.point(lambda v:int(v*(1-p)**.5));fr.paste((0,0,0),(0,0),m)
        al=1-S((i-SH-HOLD)/DIS)
        fr.paste(im,(x,y),Image.new('L',im.size,int(255*al)))
        bg=np.asarray(fr)
    out.stdin.write(np.ascontiguousarray(bg).tobytes())
out.stdin.close();out.wait();print('set frames',len(ST),'A',len(A))
