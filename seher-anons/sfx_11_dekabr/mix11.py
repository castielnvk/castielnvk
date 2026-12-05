# Real CC0 SFX (freesound.org) on the 11 Dec clip (kitchen falls apart when the old chef leaves).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
sizzle=ld('frying_sizzle/239639.mp3',0,2.0,fi=.08,fo=.15)
alarm=ld('smoke_alarm_beep/882929.mp3',0,1.6,fo=.1)
boil=ld('boiling_bubbling_pot/828971.mp3',0,3.6,fi=.1,fo=.2)
roll=ld('suitcase_wheels/423707.mp3',2.35,1.0,fi=.03,fo=.2)
door=ld('chair_drag/406705.mp3',.6,.6,fo=.15)
clatter=ld('pots_pans_clatter/209002.mp3',1.1,1.5,fo=.3)
gasp=ld('people_gasp/353924.mp3',0,1.2,fo=.2); gasp2=ld('people_gasp/437667.mp3',0,1.0,fo=.2)
put(sizzle,0.25,-18,-.1); put(alarm,0.5,-22,.3)
put(boil,2.0,-19,0)
put(roll,5.9,-17,-.2); put(roll,6.8,-18,-.1)
put(gasp,7.85,-15,-.3); put(gasp2,8.1,-15,.3); put(clatter,8.6,-16,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
