# Real sounds on the 17 Dec clip (two men argue over a parking spot, grandpa's old car takes it, all become friends).
# All from Mixkit (Mixkit Sound Effects Free License, no credit required).
import numpy as np, soundfile as sf, librosa
from scipy.signal import butter, sosfilt
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/mk/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def lp(y,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),y)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
street=ld('369.mp3',0.5,D+.2,fi=.3,fo=.5)
eng1=ld('1536.mp3',2.7,1.9,fi=.05,fo=.35); eng_in=lp(ld('1536.mp3',6.8,2.2,fi=.15,fo=.4),700); eng2=ld('1536.mp3',4.5,2.6,fi=.2,fo=.6)
splash=ld('1311.mp3',.1,1.2,fo=.2); horn=ld('719.mp3',0,.85,fo=.1); door=ld('1564.mp3',0,.6,fo=.1)
laugh=ld('422.mp3',.5,4.4,fi=.1,fo=.8)
put(street,0,-30)
put(eng1,0.0,-18,0); put(eng1,1.6,-22,0); put(splash,0.75,-14,0)
put(eng_in,2.3,-23,0); put(eng_in,3.9,-25,0)
put(eng2,5.2,-24,0); put(horn,5.6,-15,0); put(door,8.4,-18,.1)
put(laugh,9.1,-20,0); put(splash,12.45,-18,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
