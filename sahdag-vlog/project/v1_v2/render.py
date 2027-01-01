"""python3 render.py <scene|all> | still <out.jpg> (one frame at ~80% of each ~1 s step)"""
import sys; from scenes import *
def go(s,out):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    n=0
    for f in s.render(): p.stdin.write(f.tobytes()); n+=1
    p.stdin.close(); p.wait(); print(s.name,n,round(s.dur*30),flush=True)
if __name__=='__main__':
    D={s.name:s for s in S}
    if sys.argv[1]=='list': print(*[f'{k}:{v:.2f}' for k,v in OFF.items()],f'TOTAL {TOTAL:.2f}')
    else:
        for n in sys.argv[1:]: go(D[n],f'{B}/out/{n}.mp4')
