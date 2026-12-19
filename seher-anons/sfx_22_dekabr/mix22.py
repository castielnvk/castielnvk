# Real sounds on the 22 Dec clip (shy grandpa with roses; grandma takes the first step and brings him a rose).
# All from Mixkit (Mixkit Sound Effects Free License, no credit required).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/mk/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
cafe=ld('444.mp3',0,D+.2,fi=.3,fo=.5)
heart=ld('495.mp3',.2,3.9,fi=.05,fo=.5)            # nervous grandpa
gulp=ld('150.mp3',.2,.5,fo=.1)
creak=ld('337.mp3',0,.45,fo=.1)                    # her chair as she stands up
heels=ld('542.mp3',1.3,2.8,fi=.05,fo=.3)           # she walks over
spark=ld('871.mp3',.1,1.1,fo=.3)                   # the rose
laugh=ld('422.mp3',.5,4.0,fi=.1,fo=.8); humm=ld('129.mp3',.05,.8,fo=.15)
put(cafe,0,-31)
put(heart,0.0,-20,0); put(gulp,2.6,-16,0)
put(creak,6.0,-17,.3); put(heels,6.6,-20,.2)
put(spark,8.6,-16,0); put(heart,9.0,-24,0)
put(laugh,10.6,-20,0); put(humm,12.2,-19,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
