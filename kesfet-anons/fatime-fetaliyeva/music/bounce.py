import numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt
SR=48000
p,_=sf.read('piano.wav');o,_=sf.read('orch.wav')
n=max(len(p),len(o));p=np.pad(p,((0,n-len(p)),(0,0)));o=np.pad(o,((0,n-len(o)),(0,0)))
dry=p*1.0+o*0.85
# synthetic hall IR (2.6 s, darkened, decorrelated L/R)
rng=np.random.default_rng(3);L=int(2.6*SR);t=np.arange(L)/SR
ir=np.stack([rng.standard_normal(L),rng.standard_normal(L)],1)*np.exp(-t*2.7)[:,None]
ir=sosfilt(butter(2,5500,fs=SR,output='sos'),ir,axis=0);ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
send=sosfilt(butter(2,250,'hp',fs=SR,output='sos'),dry,axis=0)
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:n] for c in range(2)],1)
mix=dry+wet*0.42
mix=mix[int(0.5*SR):][:int(15.04*SR)]
ref=mix[int(11*SR):int(14.5*SR)];mix*=10**(-14/20)/np.sqrt((ref**2).mean())
f=int(0.8*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]**1.5
mix*=min(1,0.89/np.abs(mix).max())
print('peak',20*np.log10(np.abs(mix).max()))
mix=np.tanh(mix*0.95)/0.95
sf.write('cinematic.wav',mix,SR,subtype='PCM_24')
