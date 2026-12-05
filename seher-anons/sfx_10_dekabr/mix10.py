# Real CC0 SFX (freesound.org) on the 10 Dec clip (family laughs at an old home video of the kid dancing).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
L=136/24; CUT=3.0
laugh=[ld('family_laughing/462799.mp3',a,2.9,fi=.08,fo=.35) for a in (0.0,3.2,6.3)]
clunk=ld('vhs_tape_insert/639352.mp3',2.85,.5,fo=.1)
static=ld('tv_static/721496.mp3',0,.3,fi=.01,fo=.08)
aww=ld('aww_crowd/124996.mp3',0,1.6,fo=.3)
for k in range(3):
    o=k*L
    if o<D: put(laugh[k],o+0.0,-19,.2)
    if o+CUT<D:
        put(clunk,o+CUT-.35,-18,-.2); put(static,o+CUT-.02,-22,0)
        if k<2: put(aww,o+CUT+1.3,-20,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
