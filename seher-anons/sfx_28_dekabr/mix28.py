# Real sounds on the 28 Dec clip (two men trudge to work in the snow; retired grandpa lounges with tea and waves from the window).
# All from Mixkit (Mixkit Sound Effects Free License, no credit required).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/mk/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
wind1=ld('2658.mp3',1.5,4.1,fi=.2,fo=.5); wind2=ld('2658.mp3',5.0,2.7,fi=.4,fo=.4)
steps=ld('539.mp3',0,3.9,fi=.05,fo=.4); swoosh=ld('1474.mp3',.3,1.6,fo=.3)
fire=ld('1330.mp3',2.5,5.0,fi=.3,fo=.5)
slurp=ld('3207.mp3',.3,.9,fo=.15); crunch=ld('2244.mp3',0,.5,fo=.1); aah=ld('2832.mp3',0,.55,fo=.12)
window=ld('195.mp3',0,1.6,fo=.3); humm=ld('129.mp3',.05,.8,fo=.15); breath=ld('2232.mp3',.2,2.3,fi=.05,fo=.4)
put(wind1,0,-20); put(steps,0,-19,0)
put(fire,3.9,-27,0); put(slurp,5.0,-18,0); put(crunch,6.3,-17,0); put(aah,7.3,-18,0)
put(window,9.0,-19,.2); put(humm,9.9,-18,0)
put(swoosh,11.15,-21,0); put(wind2,11.5,-22,0); put(breath,11.9,-21,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
