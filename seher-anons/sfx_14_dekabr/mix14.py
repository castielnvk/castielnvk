# Real sounds on the 14 Dec clip (morning: neighbours drill, grandpa loses it).
# Drill: "Drilling next door 4/5" (Wikimedia Commons, public domain); alarm: "Mechanical Clock Ring" (Directory.Audio, CC0).
import numpy as np, soundfile as sf, librosa
from scipy.signal import butter, sosfilt
SR=48000; D=14.125; N=int(D*SR)+SR; out=np.zeros((N,2)); F='sfxsrc/wm/'
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def lp(y,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),y)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(t*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
ring=ld('clock_ring.wav',.2,.9,fo=.15)
# one continuous drill line, then shaped per shot (muffled through walls / full in the close-up)
d1=ld('Drilling_next_door_5.wav',.6,6.4,fi=.05,fo=.05); d2=ld('Drilling_next_door_5.wav',9.4,5.2,fi=.05,fo=.05); d3=ld('Drilling_next_door_4.wav',16.8,6.6,fi=.05,fo=.05)
drill=np.concatenate([d1,d2,d3])[:int(13.0*SR)]
t=np.arange(len(drill))/SR+0.55          # drill starts at 0.55 s
shots=[(0,2.8,900,-26),(2.8,4.9,None,-13),(4.9,7.95,700,-24),(7.95,11.2,2500,-17),(11.2,14.2,900,-25)]
seg=np.zeros_like(drill)
for a,b,f,db in shots:
    m=(t>=a)&(t<b)
    if not m.any(): continue
    x=drill if f is None else lp(drill,f)
    x=x*10**((db-lvl(drill))/20)
    seg[m]=x[m]
# short crossfades between shot treatments
k=int(.06*SR); seg=np.convolve(seg,np.ones(k)/k,mode='same')*0+seg
stop=int((13.35-0.55)*SR); seg[stop:]=0; f=int(.03*SR); seg[stop-f:stop]*=np.linspace(1,0,f)
i0=int(.55*SR); out[i0:i0+len(seg),0]+=seg; out[i0:i0+len(seg),1]+=seg
put(ring,0.0,-14,.3)
out=out[:int(D*SR)]; out/=max(1,np.abs(out).max()/.9); sf.write('aud/realsfx.wav',out,SR); print('ok')
