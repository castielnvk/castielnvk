# Real sounds on the 24 Dec clip (grandpa leaves the "Qohumlar" WhatsApp group; the relatives call at once).
# All from Mixkit (Mixkit Sound Effects Free License, no credit required).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/mk/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
pings=[ld('2354.mp3',0,.3,fo=.05),ld('2357.mp3',0,.35,fo=.05),ld('2356.mp3',0,.3,fo=.05)]
tap=ld('2573.mp3',0,.6,fo=.15); ring=ld('1354.mp3',0,7.9,fi=.01,fo=.5)
gasp=ld('966.mp3',0,.6,fo=.1); laugh=ld('460.mp3',.3,3.0,fi=.05,fo=.6)
room=ld('2981.mp3',2,D+.2,fi=.3,fo=.5)
put(room,0,-33)
for k,t in enumerate([0.35,0.8,1.2,1.7,2.05,2.5,2.9,3.3,4.2,4.6]): put(pings[k%3],t,-20 if t<3.6 else -18,(-.3,.3,0)[k%3])
put(tap,5.05,-15,0)
put(ring,6.45,-17,0); put(gasp,6.6,-15,0)
put(laugh,12.2,-21,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
