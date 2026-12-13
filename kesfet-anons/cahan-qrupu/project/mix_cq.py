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
# Cahan qrupu — «Sən varsan»: the song's own instrumental intro, 0:00.7–0:15.74 (vocals start at 0:17)
put(fade(load(S+'cq/song.wav',0.7,DUR),0.4,0.8),0,-3)
# footsteps of the three members walking to their mics (3.6–7.2 s): single shoe hits, low-passed, varied
h=sfx('heels3');mono=librosa.to_mono(h)
st=librosa.onset.onset_strength(y=mono,sr=SR);ot=librosa.onset.onset_detect(onset_envelope=st,sr=SR,units='samples',backtrack=True)
best=[s for _,s in sorted(zip(st[librosa.samples_to_frames(ot)],ot),reverse=True)[:6]]
steps=[3.62,3.98,4.30,4.66,4.95,5.31,5.62,5.97,6.28,6.62,6.95]
for k,t in enumerate(steps):
    s0=best[k%len(best)];hit=fade(lp(h[:,s0:s0+int(.3*SR)],2400),0.002,0.08)
    pan=np.array([[1.0-0.25*(k%3==0)],[1.0-0.25*(k%3==2)]])
    putn(hit*pan,t,-25-(k%3))
mix=np.tanh(mix*0.9)/0.9
sf.write(S+'cq/a.wav',mix.T,SR,subtype='PCM_24')
