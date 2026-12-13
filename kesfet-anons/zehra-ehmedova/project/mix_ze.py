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
put(load(S+'arr_ze/bed.wav',0,DUR),0,-1)                      # own fashion-house bed (arr_ze/compose.py)
G=-6
for t in (3.45,3.98,4.62): put(lp(sfx('trigger1'),9000),t-0.07,-8+G)   # a few press cameras on the red carpet
put(fade(sfx('whoosh4'),0.01,0.2),5.6-0.30,-10+G)                       # into «MAQAZİN HÖKMÜ»
mix=np.tanh(mix*0.9)/0.9
sf.write(S+'ze/a.wav',mix.T,SR,subtype='PCM_24')
