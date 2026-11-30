import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfilt
sr=44100; TOTAL=105.77
v,_=sf.read("work/cut.wav"); m,_=sf.read("work/music.wav")
N=int(TOTAL*sr); V=np.zeros((N,2)); V[:len(v)]=v[:N]; M=m[:N]
V=sosfilt(butter(2,75,'high',fs=sr,output='sos'),V,axis=0)
meter=pyln.Meter(sr)
V*=10**((-15.0-meter.integrated_loudness(V[:len(v)]))/20)
M*=10**((-33.0-meter.integrated_loudness(M))/20)
# gentle duck by voice envelope (keeps bed ~18 dB under speech), lift after last word
e=np.abs(V).mean(1); k=int(.3*sr); c=np.cumsum(np.r_[0,e]); env=np.convolve(e,[1],'same')*0+np.interp(np.arange(len(e)),np.arange(len(e)),(c[np.minimum(np.arange(len(e))+k//2,len(e))]-c[np.maximum(np.arange(len(e))-k//2,0)])/k); env/=env.max()
g=10**(-4*np.clip(env*6,0,1)/20)
SP=len(v)/sr; t=np.arange(N)/sr
lift=10**((8*np.clip((t-SP-0.2)/1.2,0,1))/20)
fade=np.clip((TOTAL-t)/1.8,0,1)**1.5; fin=np.clip(t/1.0,0,1)
out=V+M*(g*lift*fade*fin)[:,None]
out*=10**((-14.0-meter.integrated_loudness(out))/20)
pk=np.abs(out).max(); lim=10**(-1.5/20)
if pk>lim: out=np.tanh(out/lim*0.9)/np.tanh(0.9)*lim*0.999 if pk>lim*1.4 else out*lim/pk
print("LUFS",round(meter.integrated_loudness(out),2),"peak dB",round(20*np.log10(np.abs(out).max()),2))
sf.write("work/mix.wav",out,sr,subtype="PCM_24")
