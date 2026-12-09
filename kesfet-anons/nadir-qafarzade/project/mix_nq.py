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
# «Darıxmışam sənin üçün» — instrumental intro of the song itself, 0:10.5–0:25.54 (vocals start ~0:30); groove opens at 7.0 s
put(fade(load(S+'nq/song.wav',10.5,DUR),0.3,0.8),0,-2)
G=-5
put(fade(sfx('applause600',off=6.0,dur=3.2),0.3,1.0),0.0,-24+G)        # wedding crowd under the opening shot
put(fade(sfx('greatpage'),0.01,0.3),0.45,-12+G)                         # receipt slides in
put(fade(sfx('casspause',dur=0.6),0.0,0.1),3.35,-8+G)                   # mic case latch
put(fade(sfx('calc1',off=0.1,dur=1.0),0.0,0.1),7.3,-8+G)                # calculator keys
put(fade(sfx('calc1',off=2.0,dur=1.2),0.0,0.1),8.4,-10+G)
put(fade(sfx('torn2'),0.0,0.15),9.4,-14+G)                              # price blacked out
put(fade(sfx('greatpage'),0.01,0.3),11.0,-10+G)                         # envelope handed over
put(fade(sfx('applause600',off=6.0,dur=3.0),0.6,1.2),12.6,-24+G)       # back on stage
mix=np.tanh(mix*0.9)/0.9
sf.write(S+'nq/a.wav',mix.T,SR,subtype='PCM_24')
