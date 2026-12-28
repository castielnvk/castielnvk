import numpy as np,soundfile as sf,subprocess as sp
from scipy.signal import butter,sosfilt,sosfiltfilt
from edl import *
SR=44100; N=int(DUR*SR); T=np.arange(N)/SR
def load(p,a,d): return np.frombuffer(sp.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(d),"-i",p,"-f","f32le","-ac","2","-ar",str(SR),"-"],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def fade(x,a=.012,b=.012):
    x=x.copy(); n,m=int(a*SR),int(b*SR); x[:n]*=np.linspace(0,1,n)[:,None]; x[-m:]*=np.linspace(1,0,m)[:,None]; return x
def put(o,x,t,g=1.): i=int(round(t*SR)); x=x[:N-i]; o[i:i+len(x)]+=x*g
rms=lambda x:np.sqrt((x**2).mean())
def act(x): h=2048; r=np.array([rms(x[i:i+h]) for i in range(0,len(x)-h,h)]); return np.sqrt((r[r>r.max()*.1]**2).mean())
V=np.zeros((N,2)); env=np.zeros(N)
for n,a,b,t in P:
    x,_=sf.read(f"work/sep/voc{n}.wav"); x=x[int((a-OFF[n])*SR):int((b-OFF[n])*SR)]; x=sosfiltfilt(butter(2,75,"hp",fs=SR,output="sos"),x,axis=0); x=x*(.16/act(x)); put(V,fade(x),t); env[int(t*SR):int((t+b-a)*SR)]=1
k=int(.18*SR); env=np.convolve(env,np.hanning(k)/np.hanning(k).sum(),"same")
M=np.zeros((N,2)); S="work/sc/113918403.m4a"; import glob; B=glob.glob("work/sc/511253886*")[0]
def bed(p,a,t0,t1,g=.15,fi=.02,fo=.1): x=load(p,a,t1-t0); put(M,fade(x,fi,fo),t0,g/act(x))
bed(S,.25,0,FS[3]); bed(B,.6,FS[3]-.03,FS[6]-.02); bed(S,16.1,FS[6]-.04,QS+.02)
put(M,fade(load(S,45.89,QL+.1),.01,.12),QS,.2/act(load(S,45.89,QL)))
bed(B,15.4,FS[7]-.05,FS[8]+.1,fo=.45)                       # music falls away before the translator's line
bed(S,2,R0,SG+.02)
s1=load("work/vo/v2.mp3",S1[0],S1[1]-S1[0]+.02); s2=load("work/vo/v2.mp3",S2[0]-.02,DUR-HEY+.02); s2=s2[:int((57.2-S2[0])*SR)]; gs=.2/act(s1); put(M,fade(s1,.01,.02),SG,gs); put(M,fade(s2,.02,.7),HEY-.02,gs)
duck=1-env*np.where(T>SG,.80,.72); M*=duck[:,None]
R=np.random.default_rng(3); F=np.zeros((N,2))
def whoosh(d=.32):
    n=int(d*SR); e=np.sin(np.pi*np.linspace(0,1,n)**1.7)**2; x=R.normal(size=(n,2)); return sosfilt(butter(2,[500,5000],"bp",fs=SR,output="sos"),x,axis=0)*e[:,None]
for t in FS[1:]: put(F,whoosh(),max(0,t-.24),.022)
n=int(.7*SR); q=np.arange(n)/SR; hit=np.sin(2*np.pi*(52*q+14*(1-np.exp(-q*22))/2.2))*np.exp(-q*6)
for t,g in((QS,.2),(R0,.3),(SG,.28),(BD-.1,.25)): put(F,np.stack([hit,hit],1),t,g)
X=V+M+F; pk=np.abs(X).max(); X=np.tanh(X*1.15)/1.15; sf.write("work/mix.wav",X,SR); print("peak",pk)
for a,b in((0,5),(FS[3],FS[6]),(FS[7],FS[8]+1),(BD,BD+2.4)): print(a,"voice-bed dB",round(20*np.log10(rms(V[int(a*SR):int(b*SR)])/rms((M+F)[int(a*SR):int(b*SR)])),1))
