"""audio for the two previews: song (Zeyneb Xanlarova), narrator"""
import numpy as np,subprocess as sp,soundfile as sf
SR=48000; ld=lambda f,s,d: np.frombuffer(sp.run(["ffmpeg","-v","error","-ss",str(s),"-i",f,"-t",str(d),"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def act(x): e=np.sqrt((x**2).mean(1)[:len(x)//2400*2400].reshape(-1,2400).mean(1)); return np.sqrt((e[e>e.max()*.15]**2).mean())
def fd(x,a,b): n,m=int(a*SR),int(b*SR); x[:n]*=np.linspace(0,1,n)[:,None]; x[-m:]*=np.linspace(1,0,m)[:,None]; return x
def put(M,x,t,g): i=int(t*SR); x=x[:len(M)-i]; M[i:i+len(x)]+=x*g
S1="work/sc/113918403.m4a"; import glob; S2=[f for f in glob.glob("work/sc/511253886*") if not f.endswith(("part","jpg"))][0]
def out(n,X): sf.write(f"work/pv{n}.wav",np.tanh(X*1.1)/1.1,SR)
D=9.2; M=np.zeros((int(D*SR),2)); x=fd(ld(S1,50.2+.12,2.0),.03,.45); put(M,x,0,.18/act(x)); y=fd(ld(S1,8.,5.3),.4,.3); put(M,y,1.7,.05/act(y)); v=fd(ld("../project/narrator/voc1.flac",55.27-54,60.05-55.27),.01,.03); put(M,v,1.97,.17/act(v)); x=fd(ld(S1,99.6+.12,D-6.95),.03,.7); put(M,x,6.95,.18/act(x)); out(2,M)
D=8.; x=fd(ld(S2,2.,D),.05,.8); M=np.zeros((int(D*SR),2)); put(M,x,0,.17/act(x)); out(3,M)
