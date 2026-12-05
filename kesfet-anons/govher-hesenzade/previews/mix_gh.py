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
import sys
MUS=sys.argv[1] if len(sys.argv)>1 else 'song/pb.wav'
put(fade(load(S+MUS,0.0,DUR),0.01,0.3),0,-6 if MUS.endswith('pb.wav') else -1)
put(fade(sfx('cassplay',dur=0.6),0.0,0.1),0.0,-8)            # tape machine starts
put(fade(lp(sfx('proj8',off=3.0,dur=3.0),6000),0.3,0.8),0.0,-17)  # reels turning
put(fade(sfx('sign1',dur=1.4),0.01,0.2),0.92,-14)             # name written
put(fade(sfx('greatpage'),0.01,0.3),2.6,-13)                  # page lifted
put(sfx('whoosh3'),3.5-0.34,-19)                              # topic
put(lp(sfx('trigger1'),9000),4.8-0.07,-13)                    # date
put(fade(sfx('casspause',dur=0.6),0.0,0.1),6.45,-11)          # hand on mixer
put(fade(sfx('whoosh4'),0.01,0.2),9.0-0.30,-15)
put(fade(lp(sfx('paparazzi2',dur=1.9),9000),0.0,0.3),8.93,-10) # flash burst
put(fade(lp(sfx('pencil1',off=3.0,dur=4.6),7000),0.4,0.6),10.4,-16) # writing
mix=np.tanh(mix*0.9)/0.9
sf.write(S+('gh/out/a.wav' if MUS.endswith('pb.wav') else 'gh/out/a_cin.wav'),mix.T,SR,subtype='PCM_24')
