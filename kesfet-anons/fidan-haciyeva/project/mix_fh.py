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
sfx=lambda n,**k:load(S+'sfx/'+n+'.wav',**k)
m=load(S+'fsong/fhab.wav',0.0,DUR)                                       # Fidan Hacıyeva — Habanera (official audio)
g=np.ones(m.shape[1]);tt=np.arange(m.shape[1])/SR
g*=np.interp(tt,[0,6.6,6.95,15.1],[10**(9/20),10**(9/20),1,1])          # lift the quiet cello intro under the visuals
g*=np.interp(tt,[0,14.2,15.04],[1,1,0.0])                                  # fade in the breath after "apprivoiser"
put(m*g,0,-4)
G=-4
put(fade(sfx('whoosh5'),0.0,0.1),0.15,-17+G)                               # fan flick
put(fade(lp(sfx('cloth',off=0.1,dur=1.8),8000),0.2,0.5),1.95,-13+G)       # curtain opens
# heels: single hits cut from Heels #3, placed on the visible steps
h=sfx('heels3');mono=librosa.to_mono(h)
on=librosa.onset.onset_detect(y=mono,sr=SR,units='samples',backtrack=True)
st=librosa.onset.onset_strength(y=mono,sr=SR);ot=librosa.onset.onset_detect(onset_envelope=st,sr=SR)
best=sorted(zip(st[ot],on),reverse=True)[:8]
hits=[h[:,s:s+int(.32*SR)] for _,s in best]
for k,t in enumerate([4.20,4.76,5.20,5.80,6.27]):
    put(fade(hits[k%len(hits)],0.002,0.08),t,-6-(k%2)*1.5+G)
put(fade(sfx('whoosh3'),0.0,0.15),8.8-0.30,-18+G)                           # fan opens in the dance
put(fade(sfx('applause600',off=4.0,dur=4.0),0.8,1.6),11.6,-40)          # distant opera applause
mix=np.tanh(mix*0.9)/0.9
sf.write(S+'fh/out/a_hab.wav',mix.T,SR,subtype='PCM_24')
