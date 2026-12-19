# Real sounds on the 25 Dec clip (kids sell eggs at a winter market, count their first coins, a hen knocks the eggs over).
# All from Mixkit (Mixkit Sound Effects Free License, no credit required).
import numpy as np, soundfile as sf, librosa
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/mk/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
fair=ld('368.mp3',0,D+.2,fi=.3,fo=.5)
clink=ld('1993.mp3',0,.75,fo=.1); coin=ld('2003.mp3',0,.4,fo=.05); handle=ld('1939.mp3',0,.45,fo=.05); win=ld('1936.mp3',0,1.8,fo=.4)
hens=ld('1769.mp3',.25,1.8,fi=.03,fo=.3); cluck=ld('1772.mp3',1.4,.9,fo=.15)
eggs=ld('3143.mp3',.2,2.6,fo=.2); over=ld('959.mp3',0,1.7,fo=.3)
kids=ld('2261.mp3',.3,2.2,fi=.03,fo=.4); kids2=ld('427.mp3',3.4,2.0,fi=.1,fo=.5)
put(fair,0,-31)
put(clink,0.4,-17,.3); put(coin,1.5,-19,0); put(win,2.6,-20,0)
for k,t in enumerate([4.6,5.3,6.0,6.7]): put(handle if k%2==0 else coin,t,-18,(-.2,.2)[k%2])
put(hens,8.0,-17,0); put(cluck,9.1,-18,.2); put(eggs,9.55,-14,0); put(over,10.1,-17,0)
put(kids,11.6,-19,0); put(cluck,12.1,-20,0); put(kids2,12.6,-24,0)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
