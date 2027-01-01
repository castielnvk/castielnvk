"""render.py scene <name> -> out5/<name>.mp4 | render.py join <out.mp4> (eases the scene changes, adds mix.wav)"""
import sys; from scenes import *
O=f'{B}/out5'; os.makedirs(O,exist_ok=True)
def enc(out,extra=(),crf='14',pre='veryfast'): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-',*extra,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset',pre,'-crf',crf,'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
if sys.argv[1]=='list': print(*[f'{k}:{v:.2f}' for k,v in OFF.items()],f'TOTAL {TOTAL:.2f}')
elif sys.argv[1]=='scene':
    s={s.name:s for s in S}[sys.argv[2]]; p=enc(f'{O}/{s.name}.mp4'); n=0
    for f in (s.render() if isinstance(s,Meme) else eased(s)()): p.stdin.write(f.tobytes()); n+=1
    p.stdin.close(); assert p.wait()==0 and n==round(s.dur*FPS); print(s.name,n,flush=True)
else:
    J={'cinema':'glow','hair':'push','eternity':'zoom','mud':'push','huhcat':'zoom','mud2':'push','horror':'dis','bus':'zoom','glow':'glow','stage':'zoom','midnight':'push','dance':'zoom','ride':'push','floor':'push','leave':'dis','night':'zoom','batt':'dis','kitten':'dis','home':'dis'}   # others stay hard cuts on purpose
    p=enc(sys.argv[2],['-i',f'{B}/mix.wav','-map','0:v','-map','1:a','-c:a','aac','-b:a','256k','-maxrate','6.5M','-bufsize','13M','-movflags','+faststart'],'20','fast'); last=None
    for s in S:
        d=subprocess.Popen(['ffmpeg','-v','error','-i',f'{O}/{s.name}.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=W*H*3); k=J.get(s.name); N=14 if k in('dis','glow') else 11
        for j in range(round(s.dur*FPS)):
            f=np.frombuffer(d.stdout.read(W*H*3),np.uint8).reshape(H,W,3); cur=f
            if k and j<N: f=trans(last,f,k,(j+1)/(N+1))
            p.stdin.write(f.astype(np.uint8).tobytes())
        last=cur; d.wait()
    p.stdin.close(); assert p.wait()==0
