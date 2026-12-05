# Real CC0 SFX (freesound.org) on the 7 Dec clip (grandpa "loves" the ugly reindeer sweater gift).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
fire=ld('fireplace_crackle/512685.mp3',1.5,D+.2,fi=.3,fo=.5)
bells=ld('sleigh_bells/261006.mp3',1.45,.85,fo=.25)
paper=ld('gift_wrapping_paper/481820.mp3',2.7,.6,fi=.02,fo=.15)
h1=ld('man_hmm/170778.mp3',.45,.7,fo=.12); h2=ld('man_hmm/170778.mp3',2.7,.7,fo=.12); h3=ld('man_hmm/170778.mp3',4.45,.7,fo=.12)
sn1=ld('snicker/351600.mp3',.4,1.0,fo=.2); sn2=ld('snicker/351600.mp3',3.45,.8,fo=.2); sn3=ld('snicker/351600.mp3',7.0,.8,fo=.2)
put(fire,0,-30)
L=121/24
put(bells,0.1,-17,0); put(paper,0.2,-22,-.45); put(h1,2.2,-15,0)
put(bells,L+0.1,-19,0); put(sn1,L+0.2,-20,.45); put(h2,L+2.2,-15,0)
put(bells,2*L+0.1,-18,0); put(sn2,2*L+0.2,-18,.45); put(sn3,2*L+1.2,-20,.45); put(h3,2*L+2.2,-16,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
