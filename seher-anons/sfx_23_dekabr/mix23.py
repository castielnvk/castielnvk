# Real sounds on the 23 Dec clip (grandpa sings karaoke badly; the guys clap, plug their ears, then fake-praise him).
# All from Mixkit (Mixkit Sound Effects Free License, no credit required).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/mk/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
room=ld('2981.mp3',2,D+.2,fi=.3,fo=.5)
throat=ld('2226.mp3',0,1.0,fo=.2); clap=ld('512.mp3',.5,2.6,fi=.05,fo=.5); cheer=ld('518.mp3',.45,2.8,fi=.05,fo=.6)
fb=ld('2594.mp3',0,.3,fo=.08); scratch=ld('704.mp3',0,.3,fo=.1); ow=ld('2204.mp3',0,.45,fo=.08)
L=8.55
put(room,0,-30)
put(throat,0.0,-17,0); put(clap,0.3,-21,0)
put(fb,3.0,-19,0)
put(scratch,4.95,-14,0); put(ow,5.25,-16,-.3)
put(clap,6.9,-22,0)
put(cheer,L+0.2,-22,0); put(fb,L+3.0,-21,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
