# Real sounds on the 29 Dec clip (car breaks down in the snow; friends call grandpa; he pushes, they ride).
# All from Mixkit (Mixkit Sound Effects Free License, no credit required).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/mk/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
wind=ld('2658.mp3',1.5,2.3,fi=.2,fo=.4); wind2=ld('2658.mp3',4.0,4.2,fi=.3,fo=.5)
crank=ld('1535.mp3',1.0,1.3,fi=.02,fo=.25); ring=ld('1354.mp3',0,1.0,fo=.2)
fire=ld('1330.mp3',2.5,4.2,fi=.3,fo=.4); slurp=ld('3207.mp3',.3,.9,fo=.15); humm=ld('129.mp3',.05,.8,fo=.15)
effort=ld('379.mp3',.2,3.7,fi=.05,fo=.4); steps=ld('539.mp3',.9,3.6,fi=.05,fo=.4)
engine=ld('1536.mp3',4.6,3.4,fi=.3,fo=.6); laugh=ld('422.mp3',.5,4.0,fi=.1,fo=.8)
put(wind,0,-21); put(crank,0.15,-17,.2); put(ring,1.4,-19,0)
put(fire,2.2,-26,0); put(slurp,3.2,-18,0); put(humm,4.7,-17,0)
put(wind2,6.4,-24); put(effort,6.6,-17,0); put(steps,6.7,-20,0)
put(engine,10.5,-24,0); put(laugh,11.0,-20,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
