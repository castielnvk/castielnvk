# Real CC0 SFX (freesound.org) on the 9 Dec clip (guys hide a cracked TV behind a wreath; it falls).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
fire=ld('fireplace_crackle/512685.mp3',1.5,D+.2,fi=.3,fo=.5)
rustle=ld('gift_wrapping_paper/481820.mp3',2.7,.7,fi=.02,fo=.2)
sting=ld('dramatic_sting/879280.mp3',0,2.6,fo=.6)
crack=ld('glass_crack/418194.mp3')
uhoh=ld('uh_oh/504654.mp3',0,.75,fo=.12)
ouch=ld('uh_oh/854501.mp3',0,1.6,fo=.3)
put(fire,0,-32)
put(rustle,2.85,-18,0); put(crack,3.0,-16,.1); put(sting,3.0,-13,0)
put(rustle,3.35,-22,-.3)
put(uhoh,4.0,-15,.2)
put(ouch,9.45,-16,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
