import numpy as np,librosa,soundfile as sf
from scipy.signal import butter,sosfilt
S='/tmp/claude-0/-workspace-castielnvk/43561772-53c0-5d88-b8db-71dfa03327a8/scratchpad/'
SR=48000;DUR=15.04;N=int(SR*DUR)
def load(f,off=0,dur=None):
    y,_=librosa.load(f,sr=SR,mono=False,offset=off,duration=dur)
    return np.stack([y,y]) if y.ndim==1 else y
lp=lambda y,fc:sosfilt(butter(4,fc,fs=SR,output='sos'),y,axis=1)
def fade(y,fi=0.01,fo=0.05):
    n=y.shape[1];a=np.ones(n);i=int(fi*SR);o=int(fo*SR)
    if i:a[:i]=np.linspace(0,1,i)
    if o:a[-o:]=np.minimum(a[-o:],np.linspace(1,0,o))
    return y*a
mix=np.zeros((2,N))
def put(y,t,db):
    s=int(t*SR);y=y[:,:max(0,N-s)];mix[:,s:s+y.shape[1]]+=y*10**(db/20)
def putn(y,t,rms):
    r=np.sqrt(np.mean(y**2))+1e-9; put(y*(10**(rms/20)/r),t,0)
sfx=lambda n,**k:load(S+'sfx/'+n+'.wav',**k)
# The White Stripes — «Seven Nation Army», 0:00.5–0:15.0: the riff alone, drums hit at 7.95 s,
# faded out before the vocal enters at 0:15.5
m=load(S+'ph/mus/sna.wav',0.5,14.45);m=fade(m,0.05,0.6);put(m,0,-3)
# someone walks out of the studio (1–4 s): soft steps; the comment box locks (5.6 s): a small click
h=sfx('heels3');mono=librosa.to_mono(h)
st=librosa.onset.onset_strength(y=mono,sr=SR);ot=librosa.onset.onset_detect(onset_envelope=st,sr=SR,units='samples',backtrack=True)
best=[s for _,s in sorted(zip(st[librosa.samples_to_frames(ot)],ot),reverse=True)[:5]]
for k,t in enumerate([1.15,1.7,2.25,2.8,3.35]):
    s0=best[k%len(best)];putn(fade(lp(h[:,s0:s0+int(.3*SR)],2200),0.002,0.08),t,-36)
putn(fade(sfx('casspause',dur=0.25),0.0,0.05),5.6,-27)
mix=np.tanh(mix*0.9)/0.9
sf.write(S+'ph/a.wav',mix.T,SR,subtype='PCM_24')
