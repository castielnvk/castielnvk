import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;DUR=15.04;BP=60/122;OFF=0.5
def ld(f):
    x,_=sf.read(f);return x[int(OFF*SR):][:int(DUR*SR)]
dr,ba,ky=ld('drums.wav'),ld('bass.wav'),ld('keys.wav')
n=int(DUR*SR);pad=lambda x:np.pad(x,((0,n-len(x)),(0,0)))
dr,ba,ky=pad(dr),pad(ba),pad(ky)
t=np.arange(n)/SR
# intro filter sweep on keys: low-passed until the drop at 5.6 s, opening over the build
lpk=sosfilt(butter(2,650,fs=SR,output='sos'),ky,axis=0)
w=np.clip((t-3.6)/2.0,0,1)**2;w[t>=5.6]=1
ky=lpk*(1-w)[:,None]+ky*w[:,None]
# sidechain pump on bass and keys from the drop (kick every beat)
sc=np.ones(n)
for k in range(40):
    kt=5.6+k*BP
    if kt>=DUR:break
    i=int(kt*SR);L=int(.22*SR);sc[i:i+L]=np.minimum(sc[i:i+L],1-0.55*np.exp(-np.arange(min(L,n-i))/(SR*.06)))
ba*=sc[:,None];ky*=(0.6+0.4*sc)[:,None]
# white-noise riser into the drop (3.6–5.6 s), band-passed and rising
rng=np.random.default_rng(1);nz=rng.standard_normal((n,2))*0.05
env=np.clip((t-3.6)/2.0,0,1)**3;env[t>=5.6]=0
riser=sosfilt(butter(2,[2000,9000],'bandpass',fs=SR,output='sos'),nz,axis=0)*env[:,None]
mix=dr*1.0+ba*0.9+ky*0.85+riser
# short room on the whole bed
rngi=np.random.default_rng(3);L=int(1.4*SR);ir=rngi.standard_normal((L,2))*np.exp(-np.arange(L)/SR*4.5)[:,None];ir[:int(.01*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(sosfilt(butter(2,300,'hp',fs=SR,output='sos'),mix[:,c]),ir[:,c])[:n] for c in range(2)],1)
mix=mix+wet*0.18
mix*=10**(-14/20)/np.sqrt((mix[int(6*SR):int(11*SR)]**2).mean())
mix*=min(1,0.89/np.abs(mix).max())
f=int(0.5*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
sf.write('bed.wav',mix,SR,subtype='PCM_24')
