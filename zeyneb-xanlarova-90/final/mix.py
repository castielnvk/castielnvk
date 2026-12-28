"""voice in front; bed = the instrumental part of her own songs; her voice opens and closes; music rests for the January line"""
import numpy as np,subprocess as sp,soundfile as sf
SR=48000; OV=1.6; VD=69.32; D=OV+VD+2.3; n=int(round(D*SR))
ld=lambda f,s,d: np.frombuffer(sp.run(["ffmpeg","-v","error","-ss",str(s),"-i",f,"-t",str(d),"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
def act(x): e=np.sqrt((x**2).mean(1)[:len(x)//2400*2400].reshape(-1,2400).mean(1)); return np.sqrt((e[e>e.max()*.15]**2).mean())
def fd(x,a,b): p,q=int(a*SR),int(b*SR); x=x.copy(); x[:p]*=np.sin(np.linspace(0,np.pi/2,p))[:,None]; x[-q:]*=np.cos(np.linspace(0,np.pi/2,q))[:,None]; return x
def put(M,x,t,g): i=int(round(t*SR)); x=x[:n-i]; M[i:i+len(x)]+=x*g
S="work/sc/113918403.m4a"; V=np.zeros((n,2)); M=V.copy(); B=V.copy()
sp.run(["ffmpeg","-v","error","-y","-i","diktor.mp3","-af","highpass=f=75,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=.9:g=3,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=1","-ar","48000","work/dik.wav"],check=True)
v=ld("work/dik.wav",0,VD); put(V,v,OV,.20/act(v))
x=fd(ld(S,50.2+.12,2.05),.02,.6); put(M,x,0,.19/act(x))                                  # in sync with the opening picture
b=ld("work/bed/sq.wav",.25,63); g=.20*.115/act(b); put(B,fd(b[:int(57.9*SR)],.9,1.4),OV-.35,g)
b2=ld("work/bed/bn.wav",.3,11); put(B,fd(b2,1.0,.7),OV+57.3,.20*.115/act(b2))               # «Bes ne deyim» under its own mention
t=np.arange(n)/SR; B*=np.interp(t,[0,OV+43.0,OV+43.9,OV+46.4,OV+47.1,D],[1,1,.12,.12,1,1])[:,None]
z=99.6+(VD+OV-.15)-(66.94+OV)+.12; x=fd(ld(S,z,D-(VD+OV-.15)),.06,1.1); put(M,x,VD+OV-.15,.19/act(x))    # in sync with the closing picture
from scipy.signal import butter,sosfiltfilt
B-=.55*sosfiltfilt(butter(2,[900,4500],"band",fs=SR,output="sos"),B,axis=0)      # leave the speech range to the narrator
X=V+M+B; sf.write("work/reel.wav",np.tanh(X*1.05)/1.05,SR); print(D,z,20*np.log10(act(V)/act(B)))
