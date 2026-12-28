import numpy as np,soundfile as sf,subprocess as sp
from scipy.signal import butter,sosfilt,sosfiltfilt
OFF={5:22.4,55:31,1:54}; DUR=18.0; E0=14.78; P=[(5,22.95,28.03,.08),(55,31.72,36.30,5.28),(1,55.30,60.03,9.98)]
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
M=np.zeros((N,2)); S="work/sc/113918403.m4a"
x=load(S,.25,E0); put(M,fade(x,.02,.03),0,.15/act(x)); y=load(S,49.9,DUR-E0); put(M,fade(y,.012,.6),E0,.2/act(y))
X=V+M*(1-env*.72)[:,None]; X=np.tanh(X*1.15)/1.15; sf.write("work/smp.wav",X,SR)
