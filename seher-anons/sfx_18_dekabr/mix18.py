# Real sounds on the 18 Dec clip (grandpa's spa day: massage chair, fruit, tea, cucumber slices; the guys serve him).
# All from Mixkit (Mixkit Sound Effects Free License, no credit required).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/mk/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
crystal=ld('3108.mp3',.05,1.6,fo=.3); bell=ld('3109.mp3',0,1.6,fo=.3)
pour=ld('2826.mp3',.85,1.4,fi=.05,fo=.3)
humm=ld('129.mp3',.05,.8,fo=.15); slurp=ld('3207.mp3',.3,.9,fo=.15)
breath=ld('2236.mp3',.1,2.3,fi=.05,fo=.4); aah=ld('2832.mp3',0,.55,fo=.12)
put(crystal,0.1,-18,0); put(pour,0.9,-22,.4)
put(humm,5.3,-16,0); put(slurp,6.1,-18,.2)
put(bell,7.7,-17,0); put(breath,8.4,-22,0)
put(crystal,11.0,-20,0); put(aah,11.5,-17,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
