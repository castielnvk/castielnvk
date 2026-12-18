import numpy as np,librosa,soundfile as sf,sys,os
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
MUS=sys.argv[1] if len(sys.argv)>1 else None          # music: path, offset
if MUS: put(fade(load(MUS,float(sys.argv[2]),DUR),0.3,0.8),0,float(sys.argv[3]) if len(sys.argv)>3 else -4)
# footsteps: walking out of the door (0–4.5 s), then the close-up steps onto his mark (5.9, 6.5 s)
h=sfx('heels3');mono=librosa.to_mono(h)
st=librosa.onset.onset_strength(y=mono,sr=SR);ot=librosa.onset.onset_detect(onset_envelope=st,sr=SR,units='samples',backtrack=True)
best=[s for _,s in sorted(zip(st[librosa.samples_to_frames(ot)],ot),reverse=True)[:6]]
steps=[(0.42,-47),(0.98,-47),(1.53,-46),(2.08,-46),(2.63,-45),(3.18,-45),(3.73,-44),(4.28,-44),(5.9,-40),(6.5,-42)]
for k,(t,db) in enumerate(steps):
    s0=best[k%len(best)];putn(fade(lp(h[:,s0:s0+int(.3*SR)],2200),0.002,0.08),t,db)
mix=np.tanh(mix*0.9)/0.9
sf.write(S+'ic/a.wav',mix.T,SR,subtype='PCM_24')
