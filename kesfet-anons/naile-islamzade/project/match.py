import subprocess,numpy as np,glob,sys
from scipy.signal import fftconvolve
def rd(f,t=300):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-t',str(t),'-ac','1','-ar','4000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def best(x,p):
    b=(0,0)
    for s in (6,16):
        q=p[4000*s:4000*(s+2)];q=(q-q.mean())/np.linalg.norm(q)
        c=fftconvolve(x,q[::-1],'valid');e=np.sqrt(np.maximum(fftconvolve(x**2,np.ones(len(q)),'valid'),1e-4));n=np.abs(c/e);b=max(b,(round(float(n.max()),2),round(n.argmax()/4000-s,1)))
    return b
for pre,files in (('ab',glob.glob('s1*.m4a')),('wh',glob.glob('w1.*')+glob.glob('w2.*'))):
    for f in files:
        x=rd(f);print(f,round(len(x)/4000),[ (p,best(x,rd(p))) for p in sorted(glob.glob(f'pv_{pre}*.m4a'))])
