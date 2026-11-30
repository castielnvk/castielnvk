# original soft felt-piano + warm pad bed (self-composed, no samples)
import numpy as np, soundfile as sf, json
sr=44100; DUR=105.77+0.5; BPM=68; beat=60/BPM
n=int(DUR*sr); L=np.zeros(n); R=np.zeros(n)
def mf(m): return 440*2**((m-69)/12)
rng=np.random.default_rng(7)
def piano(m,t0,vel=.5,dur=3.0,pan=0):
    i0=int(t0*sr); ln=int(dur*sr)
    if i0>=n: return
    ln=min(ln,n-i0); t=np.arange(ln)/sr; f=mf(m); s=np.zeros(ln)
    for h,a in [(1,1),(2,.35),(3,.12),(4,.05)]:
        s+=a*np.sin(2*np.pi*f*h*t*(1+0.0004*h*h))*np.exp(-t*(1.2+0.9*h))
    s*=np.minimum(1,t/0.006)*vel; s*=np.minimum(1,(ln/sr-t)/0.3)
    L[i0:i0+ln]+=s*(1-pan)/1.5; R[i0:i0+ln]+=s*(1+pan)/1.5
def pad(ms,t0,dur):
    i0=int(t0*sr); ln=min(int(dur*sr),n-i0); t=np.arange(ln)/sr; s=np.zeros(ln)
    for m in ms:
        for d in (-0.06,0.06):
            ph=rng.uniform(0,6.28); s+=np.sin(2*np.pi*mf(m)*(1+d/100)*t+ph)+0.25*np.sin(4*np.pi*mf(m)*t+ph)
    env=np.minimum(1,t/1.5)*np.minimum(1,(dur-t)/1.5); s*=env*0.05
    L[i0:i0+ln]+=s; R[i0:i0+ln]+=np.roll(s,300)
# D major: D - Bm - G - A  / D - F#m - G - A
prog=[(50,[62,66,69]),(47,[62,66,71]),(43,[62,67,71]),(45,[61,64,69]),
      (50,[62,66,69]),(42,[61,66,69]),(43,[62,67,71]),(45,[61,64,69])]
bar=4*beat; t=0.0; k=0
mel=[[74,73,69,None],[71,None,69,66],[67,None,71,74],[73,None,None,None],
     [74,76,78,None],[78,76,73,None],[74,None,71,67],[69,None,None,None]]
while t<DUR:
    b,ch=prog[k%8]
    piano(b-12,t,.42,bar*1.2,0); piano(b,t+beat*2,.25,bar,0)
    pad(ch,t,bar+1.4)
    for j,m in enumerate([ch[0],ch[1],ch[2],ch[1]]):
        piano(m,t+j*beat+0.5*beat,.14,2.5,pan=.3*(-1)**j)
    if k>=4 and (k//8)%2==1:
        for j,m in enumerate(mel[k%8]):
            if m: piano(m,t+j*beat,.22,3,pan=.15)
    t+=bar; k+=1
x=np.stack([L,R],1)
# soft lowpass (one-pole) to keep it warm
y=np.zeros_like(x); a=0.35
for i in range(1,len(x)): pass
from scipy.signal import butter, sosfilt
x=sosfilt(butter(2,4500,'low',fs=sr,output='sos'),x,axis=0)
x/=np.abs(x).max()*1.1
sf.write("work/music.wav",x,sr)
print("ok",len(x)/sr)
