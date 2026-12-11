# Real sounds on the 16 Dec clip (birthday grandpa gets a metre-long bill; the guys show empty wallets).
# All from Mixkit (Mixkit Sound Effects Free License, no credit required).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/mk/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
amb=ld('444.mp3',0,D+.2,fi=.3,fo=.5)
horn=ld('530.mp3',.05,1.8,fo=.3); cheer=ld('974.mp3',.2,2.4,fi=.05,fo=.6)
unroll=ld('2379.mp3',.8,2.6,fi=.05,fo=.3); crinkle=ld('2385.mp3',.4,2.0,fi=.05,fo=.4)
sad=ld('529.mp3',.05,1.35,fo=.15); gasp=ld('966.mp3',0,.6,fo=.1); lose=ld('2030.mp3',0,2.2,fo=.4)
put(amb,0,-32)
put(horn,0.0,-16,.2); put(cheer,0.15,-23,0)
put(unroll,0.4,-20,-.3); put(crinkle,2.9,-23,0); put(crinkle,4.6,-25,0)
put(gasp,8.4,-15,0); put(sad,8.55,-15,0)
put(lose,10.95,-17,0)
put(unroll,12.9,-24,-.3)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
