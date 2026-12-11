# Real sounds on the 15 Dec clip (the phone on the table rings: "Borc istəyən").
# All from Mixkit (Mixkit Sound Effects Free License, no credit required).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/mk/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
amb=ld('444.mp3',0,D+.2,fi=.3,fo=.5)
ring=ld('1359.mp3',0,12.2,fi=.01,fo=.4)       # marimba ringtone, phone on the table
clink=ld('154.mp3',0,1.2,fo=.2)
gasp=ld('966.mp3',0,.6,fo=.1)
laugh=ld('422.mp3',.5,4.4,fi=.1,fo=.8)
put(amb,0,-31)
put(ring,0.0,-19,0)
put(gasp,1.95,-16,.4); put(clink,3.1,-19,-.1); put(clink,8.2,-21,-.1)
put(laugh,10.6,-22,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
