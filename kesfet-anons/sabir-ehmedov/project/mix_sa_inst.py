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
# Sabir Əhmədov — «Bakı adamları»: 0:52.0–1:07.04 («Gecələri yuxuma gəlir…» at 4.6 s, «…Bakı adamları» ends ~14.0 s)
put(load(S+'arr_sa/cinematic.wav',0,DUR),0,0)   # own instrumental arrangement of the chorus
G=-6
put(fade(sfx('greatpage'),0.01,0.3),3.25,-12+G)                 # lyric sheet
put(fade(sfx('calc1',off=0.1,dur=1.0),0.0,0.1),7.0,-8+G)         # calculator keys
put(fade(sfx('calc1',off=2.0,dur=1.2),0.0,0.1),8.15,-9+G)
put(lp(sfx('trigger1'),9000),9.55-0.07,-6+G)                     # photographer's shutter (PR)
put(fade(sfx('whoosh4'),0.01,0.2),12.5-0.30,-14+G)                # cut to the studio
mix=np.tanh(mix*0.9)/0.9
sf.write(S+'sa/a_inst.wav',mix.T,SR,subtype='PCM_24')
