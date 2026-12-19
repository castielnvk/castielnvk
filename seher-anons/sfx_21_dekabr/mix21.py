# Real sounds on the 21 Dec clip (grandpa's wish came true: he is on a giant billboard).
# All from Mixkit (Mixkit Sound Effects Free License, no credit required).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/mk/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
fair=ld('368.mp3',0,D+.2,fi=.3,fo=.5)
reveal=ld('2988.mp3',0,1.8,fo=.4); paps=ld('432.mp3',1.0,2.3,fi=.15,fo=.5); click=ld('1133.mp3',0,.35,fo=.05)
cheer=ld('975.mp3',.2,3.3,fi=.05,fo=.6); humm=ld('129.mp3',.05,.8,fo=.15)
put(fair,0,-30)
put(reveal,4.6,-16,0); put(paps,4.8,-22,0)
for t,p in [(4.95,-.3),(5.4,.3),(5.85,-.1),(6.3,.2)]: put(click,t,-16,p)
put(cheer,7.9,-20,0)
put(click,11.7,-17,.3); put(click,12.3,-17,-.2); put(humm,12.8,-18,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
