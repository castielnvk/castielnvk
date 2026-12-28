"""narrator warm and in the room; between her sentences a real sung phrase from the ARAZVARI episodes, whose own music then carries on underneath"""
import numpy as np,subprocess as sp,soundfile as sf
from scipy.signal import butter,sosfiltfilt,fftconvolve
from tl import *
SR=48000; n=int(round(TOTAL*SR)); S="work/sc/113918403.m4a"; J=v
ld=lambda f,s,d: np.frombuffer(sp.run(["ffmpeg","-v","error","-ss",str(s),"-i",f,"-t",str(d),"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
def act(x): e=np.sqrt((x**2).mean(1)[:len(x)//2400*2400].reshape(-1,2400).mean(1)); return np.sqrt((e[e>e.max()*.15]**2).mean())
def fd(x,a,b): p,q=int(a*SR),int(b*SR); x=x.copy(); x[:p]*=np.sin(np.linspace(0,np.pi/2,p))[:,None]; x[-q:]*=np.cos(np.linspace(0,np.pi/2,q))[:,None]; return x
def put(M,x,t,g): i=int(round(t*SR)); x=x[:n-i]; M[i:i+len(x)]+=x*g
V,M,B=np.zeros((3,n,2))
# narrator: low-mid body back, sibilance softened, light compression; dry, no room (the user heard it as an echo)
sp.run(["ffmpeg","-v","error","-y","-i","diktor.mp3","-af","highpass=f=70,equalizer=f=170:t=q:w=.9:g=2,equalizer=f=3400:t=q:w=1:g=-1.5,deesser=i=.35,treble=g=-2:f=8000,acompressor=threshold=-22dB:ratio=2:attack=15:release=200","-ar","48000","work/dik.wav"],check=True)
d=ld("work/dik.wav",0,VD); gv=.17/act(d); cuts=[0]+[q[0] for q in INS]+[VD]
for a,b in zip(cuts,cuts[1:]): put(V,d[int(a*SR):int(b*SR)],J(a) if a else OV,gv)
r=np.random.default_rng(4)
# sung phrases, original recordings
for q in INS: x=fd(ld(f"work/bed/{q[2]}_x.wav",q[4]-q[3],dur(q)+.35),.05,.42); put(M,x,INAT[q[1]]-.02,.165/act(x))
# beds: a different song under every chapter
P={q[1]:q for q in INS}; e=lambda k: INAT[k]+dur(P[k])
def bed(f,s,a,b,fi=.5,fo=.5): x=ld(f"work/bed/{f}.wav",s,b-a); print(f,"needs",round(b-a,2),"has",round(len(x)/SR,2)); put(B,fd(x,fi,fo),a,.17*10**(BED/20)/act(x))
BED=-13
# opening: one whole sung line in sync with the first picture; its own music never stops, it only steps down under the narrator
q=INAT["xos"]+.25; a=ld("work/bed/op_v.wav",.24,3.62); b=ld("work/bed/op_b.wav",.24,q); g=.165/act(a+b[:len(a)]); put(M,fd(a,.02,.12),0,g)
t=np.arange(len(b))/SR; lo=.17*10**(BED/20)/act(b[4*SR:]); w=np.exp(np.interp(t,[0,3.42,3.72],[np.log(g),np.log(g),np.log(lo*.6)]))+lo*.4*np.interp(t,[4.6,6],[0,1]); put(B,fd(b*w[:,None],.02,.5),0,1); print("op",len(b)/SR,q,20*np.log10(g/lo))
for k,nx in (("xos","sq"),("sq","rey"),("rey","yem")): q=P[k]; bed(q[2]+"_b",q[5]-q[3],e(k)-.12,INAT[nx]+.25)
bed("v1b_b",0,e("yem")-.2,J(43.45),.5,1.1)
bed("v8_b",P["yasa"][4]-47-(INAT["yasa"]-J(45.9)),J(45.9),INAT["yasa"]+.3,1.0,.3)       # runs straight into the sung line
bed("bn",.3,e("yasa")-.2,INAT["bes"]+.25)
bed("v5_b",P["bes"][5]-28,e("bes")-.12,END+.2,.4,.6)
B-=.35*np.clip((np.arange(n)/SR-3.4)/.4,0,1)[:,None]*sosfiltfilt(butter(2,[900,4000],"band",fs=SR,output="sos"),B,axis=0)
z=99.6+(END-.15)-J(66.94)+.12; x=fd(ld(S,z,TOTAL-END+.15),.06,1.1); put(M,x,END-.15,.165/act(x))
import json
for k,t0 in enumerate(json.load(open("work/cuts.json"))[1:]):                                 # a soft breath of air as the camera moves to the next collage
    m_=int(.62*SR); w=sosfiltfilt(butter(2,[350,2600],"band",fs=SR,output="sos"),r.standard_normal((m_,2)),axis=0)*(np.sin(np.linspace(0,np.pi,m_))**3)[:,None]; put(M,w,t0-.04,.028/np.sqrt((w**2).mean()))
X=V+M+B; sf.write("work/reel.wav",np.tanh(X*1.05)/1.05,SR); print(TOTAL,20*np.log10(act(V)/act(B)))
