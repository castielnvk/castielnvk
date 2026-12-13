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
MUSIC=fade(load(S+'ff/halay.wav',5.85,DUR),0.3,0.6)*10**(-4/20)      # original instrumental of «Halay – Xına mahnısı», 0:05.85–0:20.89 (no vocals)
# SFX are normalised to a target RMS (dBFS) so that they read clearly over the dense halay mix
def putn(y,t,rms_db):
    r=np.sqrt(np.mean(y**2))+1e-9; put(y*(10**(rms_db/20)/r),t,0)
duck=np.ones(N)
def dip(t0,t1,db=-3.5):
    i0,i1=int(t0*SR),int(t1*SR);r=int(.15*SR);g=10**(db/20)
    env=np.ones(N);env[i0:i1]=g;env[max(0,i0-r):i0]=np.linspace(1,g,i0-max(0,i0-r));env[i1:min(N,i1+r)]=np.linspace(g,1,min(N,i1+r)-i1)
    global duck;duck=np.minimum(duck,env)
putn(fade(sfx('applause600',off=6.0,dur=5.0),0.4,1.2),0.0,-19)                 # theatre audience while she dances on stage
putn(fade(lp(sfx('cloth',off=0.3,dur=1.5),9000),0.05,0.4),5.55,-17); dip(5.5,7.1)   # dress rustle walking backstage
putn(fade(lp(sfx('flag2',off=1.0,dur=1.6),8000),0.1,0.5),8.6,-19);  dip(8.55,10.2)  # skirt swirl on the turn
putn(fade(lp(sfx('flag2',off=4.0,dur=1.8),8000),0.1,0.6),9.35,-18)                  # big twirl in the gold costume
putn(fade(sfx('whoosh3'),0.0,0.15),11.8-0.34,-17); dip(11.4,12.0)                  # into the close-up
putn(fade(sfx('applause600',off=12.0,dur=3.2),0.6,0.9),11.9,-19)                  # warm applause on the smile
MUSIC=np.pad(MUSIC,((0,0),(0,max(0,N-MUSIC.shape[1]))))[:,:N]; mix=mix+MUSIC*duck[None,:]
mix=np.tanh(mix*0.9)/0.9
sf.write(S+'ff/a_orig.wav',mix.T,SR,subtype='PCM_24')
