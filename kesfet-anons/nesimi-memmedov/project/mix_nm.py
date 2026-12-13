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
# Nəsimi Məmmədov — «Darıxma»: the song's own instrumental break, 1:35.9–1:50.94 (no vocals there)
put(fade(load(S+'nm/song.wav',95.9,DUR),0.6,0.7),0,-3)
G=-6
tape=[fade(sfx('tape3',off=o,dur=.34),0.003,0.08) for o in (0.05,0.36,0.6,1.2)]
for k,(t,db) in enumerate([(0.5,-12),(2.0,-9),(2.7,-13),(4.2,-8),(10.05,-10)]):
    put(tape[k%len(tape)],t-0.03,db+G)                                      # gaffer-tape strips slapped on
h=sfx('heels3');mono=librosa.to_mono(h)
st=librosa.onset.onset_strength(y=mono,sr=SR);ot=librosa.onset.onset_detect(onset_envelope=st,sr=SR,units='samples',backtrack=True)
s0=ot[int(np.argmax(st[librosa.samples_to_frames(ot)]))]
put(fade(lp(h[:,s0:s0+int(.35*SR)],2500),0.002,0.1),1.95,-2+G)            # the shoe lands on the X mark
put(fade(sfx('switch',dur=1.2),0.0,0.4),9.98,-6+G)                         # spotlight switches on
mix=np.tanh(mix*0.9)/0.9
sf.write(S+'nm/a.wav',mix.T,SR,subtype='PCM_24')
