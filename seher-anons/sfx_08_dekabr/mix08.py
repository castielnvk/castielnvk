# Real CC0 SFX (freesound.org) on the 8 Dec clip (tea house: two men squeeze grandpa, he drifts off to sit alone).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
cafe=ld('cafe_ambience/516435.mp3',0,13.6,fi=.3,fo=.5)
creak=ld('leather_creak/501015.mp3',.3,1.0,fo=.15)
grunt=ld('effort_grunt_man/714591.mp3',0,.6,fo=.15)
drag1=ld('chair_drag/637357.mp3',1.15,1.5,fi=.05,fo=.3); drag2=ld('chair_drag/637357.mp3',4.0,.7,fi=.03,fo=.2)
stir=ld('spoon_glass_stir/665189.mp3',3.2,1.0,fi=.02,fo=.2)
sl1=ld('slurp_tea/528195.mp3',.2,.5,fo=.12); sl2=ld('slurp_tea/528195.mp3',4.15,.5,fo=.12)
put(cafe,0,-31); put(cafe[:int(.6*SR)],13.5,-31)
put(creak,0.5,-17,0); put(creak,1.7,-18,.2); put(grunt,2.3,-16,0)
put(drag1,3.1,-17,0); put(drag2,4.7,-19,0)
put(stir,7.4,-20,0); put(sl1,9.6,-16,0); put(sl2,12.3,-16,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
